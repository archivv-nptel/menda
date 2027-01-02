"""Pinned public Kiwi pipeline with explicit component placement and per-case evidence."""
import os,json,sys,subprocess,time,hashlib,gc
from pathlib import Path
import torch
from PIL import Image
from diffusers import DiffusionPipeline
from diffusers.utils import export_to_video
from run_public_video_v4 import OUT, result, sha
from offvm_sync import GitHubSync, soft_limit
from kiwi_exact_checkpoint import SoftExit
import av

def load_video_frames(video_path,max_frames=81,max_pixels=720*1280):
    # torchvision 0.26 removed read_video; legacy read_video used PyAV RGB24 decoding.
    # Preserve the publisher's first-N frame selection and LANCZOS resize, no resampling.
    frames=[]
    with av.open(video_path) as container:
        stream=container.streams.video[0]
        for frame in container.decode(stream):
            img=Image.fromarray(frame.to_ndarray(format="rgb24"))
            w,h=img.size;scale=min(1.0,(max_pixels/(w*h))**0.5)
            if scale<1.0:
                img=img.resize((int(w*scale)//16*16,int(h*scale)//16*16),Image.LANCZOS)
            frames.append(img)
            if len(frames)==max_frames:break
    return frames
cfg=json.loads(Path(sys.argv[1]).read_text()); root=Path(cfg['model']); inputs=Path(cfg['inputs'])
sync=GitHubSync()
assert torch.cuda.device_count()==2
torch.backends.cuda.enable_flash_sdp(False)
for cid,video,ref,prompt in cfg['cases']:
    frames=load_video_frames(str(inputs/video),max_frames=33,max_pixels=384*640);assert len(frames)==33
    print('PYAV_INPUT_VERIFIED',cid, len(frames), frames[0].size,hashlib.sha256(b''.join(f.tobytes() for f in frames)).hexdigest(),flush=True)
pipe=DiffusionPipeline.from_pretrained(str(root),trust_remote_code=True,local_files_only=True,torch_dtype=torch.bfloat16,low_cpu_mem_usage=True)
pipe.transformer.to('cuda:0',dtype=torch.bfloat16)
pipe.source_embedder.to('cuda:0',dtype=torch.bfloat16)
pipe.ref_embedder.to('cuda:0',dtype=torch.bfloat16)
pipe.mllm_encoder.to('cuda:1',dtype=torch.bfloat16)
pipe.vae.to('cuda:1',dtype=torch.bfloat16)
# Ensure lazy Qwen loader sees exact bundled local weights, not a different remote model.
pipe.mllm_encoder._mllm_model_path=str(root/'mllm_encoder')
pipe.mllm_encoder._ensure_qwen_loaded()
assert next(pipe.transformer.parameters()).device.index == 0 and next(pipe.mllm_encoder.parameters()).device.index == 1
assert next(pipe.vae.parameters()).device.index == 1
assert next(pipe.ref_embedder.parameters()).device == torch.device('cuda:0')
for cid,video,ref,prompt in cfg['cases']:
 case=Path(cfg['out'])/cid;case.mkdir(parents=True,exist_ok=True)
 source=inputs/video; reference=inputs/ref
 if reference.suffix=='.mp4':
  ref_png=case/'reference-frame.png'
  subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',str(reference),'-frames:v','1',str(ref_png)],check=True)
  reference=ref_png
 frames=load_video_frames(str(source),max_frames=33,max_pixels=384*640)
 assert len(frames)==33
 h,w=frames[0].height,frames[0].width
 image=Image.open(reference).convert('RGB')
 torch.cuda.reset_peak_memory_stats(0);torch.cuda.reset_peak_memory_stats(1)
 s=time.monotonic()
 # Publisher supports output_type=latent; preserve all denoising settings and use
 # the same VAE and conversion as its native final two lines. Checkpoint before decode.
 latent_file=case/'latents-before-decode.pt'
 latent_receipt=case/'latents-before-decode.json'
 with torch.inference_mode():
  if latent_file.is_file() and latent_receipt.is_file():
   lr=json.loads(latent_receipt.read_text())
   assert lr['sha256']==sha(latent_file) and lr['prompt']==prompt and lr['seed']==42 and lr['steps']==50
   assert lr['input_sha256']==sha(source) and lr['reference_sha256']==sha(reference)
   latents=torch.load(latent_file,map_location='cpu',weights_only=True)
   assert list(latents.shape)==lr['shape'] and torch.isfinite(latents).all()
   print('LATENT_RESTORED',cid,lr['sha256'],flush=True)
  else:
   pipe.mllm_encoder._ensure_qwen_loaded()
   os.environ['BENCH_KIWI_CASE_JSON']=json.dumps({'case':cid,'prompt':prompt,'seed':42,'steps':50,'frames':33,'height':h,'width':w,'guidance_scale':5.,'sigma_shift':5.0,'tiled':True,'revision':'2760d8197b6bdb49181bce8cceb2da781568b766','input_sha256':sha(source),'reference_sha256':sha(reference)},sort_keys=True)
   try:
    latents=pipe(prompt=prompt,source_video=frames,ref_image=[image],height=h,width=w,num_frames=33,num_inference_steps=50,guidance_scale=5.,seed=42,tiled=True,output_type='latent',progress_bar=lambda x:x).detach().cpu()
   except SoftExit:
    print('SOFT_EXIT_CHECKPOINT_UPLOADED',cid,flush=True)
    sys.exit(75)
   assert torch.isfinite(latents).all()
   temp=latent_file.with_suffix('.tmp');torch.save(latents,temp);os.replace(temp,latent_file)
   lr={'case':cid,'sha256':sha(latent_file),'shape':list(latents.shape),'dtype':str(latents.dtype),'prompt':prompt,'seed':42,'steps':50,'input_sha256':sha(source),'reference_sha256':sha(reference),'generation_s':time.monotonic()-s}
   latent_receipt.write_text(json.dumps(lr,indent=2))
   shutil_copy=__import__('shutil').copyfile
   shutil_copy(latent_file,OUT.parent/f'ready-kiwi-{cid}-latents.pt')
   shutil_copy(latent_receipt,OUT.parent/f'ready-kiwi-{cid}-latents.json')
   sync.upload(f'kiwi/{cid}/before-decode',latent_file)
   sync.put(f'kiwi/{cid}/before-decode.receipt.json',latent_receipt.read_bytes())
   print('LATENT_CHECKPOINT_VERIFIED',cid,lr['sha256'],flush=True)
  # The Qwen encoder is no longer needed after denoising; discard it before full native decode,
  # reloading exact local checkpoint for the next case. No precision/settings changes.
  before=torch.cuda.memory_allocated(1)
  pipe.mllm_encoder.qwen_model=None
  gc.collect();torch.cuda.synchronize(1)
  with torch.cuda.device(1): torch.cuda.empty_cache()
  free,total=torch.cuda.mem_get_info(1)
  print('VAE_DECODE_MEMORY',cid,'allocated-before',before,'allocated-after',torch.cuda.memory_allocated(1),'free',free,'total',total,flush=True)
  outcome=pipe._vae_output_to_video(pipe.vae.decode(latents.to('cuda:1')).sample)
 output=case/'output.mp4';export_to_video(outcome,str(output),fps=15)
 result('kiwi',cid,output,s,{'input':video,'input_sha256':sha(source),'reference':ref,'reference_frame_sha256':sha(reference),'prompt':prompt,'steps':50,'seed':42,'requested_frames':33,'max_source_pixels':384*640,'placement':'pinned transformer and embeds GPU0; Qwen and VAE GPU1; explicit tensor transfers','latent_sha256':lr['sha256'],'latent_generation_s':lr['generation_s'],'vae_decoding':'native publisher decode after releasing Qwen','peak_allocated_bytes':[torch.cuda.max_memory_allocated(i) for i in (0,1)]})

 receipt=case/'receipt.json'
 recovered=sync.upload(f'kiwi/{cid}/output.mp4',output)
 if recovered['sha256']!=sha(output):raise RuntimeError('published output hash mismatch')
 sync.put(f'kiwi/{cid}/receipt.json',receipt.read_bytes())
 sync.status('kiwi',cid,50,50,'complete',sha256=recovered['sha256'])
 if soft_limit():
  print('SOFT_EXIT_AFTER_COMPLETED_CASE',cid,flush=True)
  sys.exit(75)
