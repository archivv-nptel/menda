"""Pinned public Kiwi pipeline with explicit component placement and per-case evidence."""
import os,json,sys,subprocess,time,hashlib
from pathlib import Path
import torch
from PIL import Image
from diffusers import DiffusionPipeline
from diffusers.utils import export_to_video
from diffusers_demo import load_video_frames
from run_public_video import OUT, result, sha
cfg=json.loads(Path(sys.argv[1]).read_text()); root=Path(cfg['model']); inputs=Path(cfg['inputs'])
assert torch.cuda.device_count()==2
torch.backends.cuda.enable_flash_sdp(False)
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
 with torch.inference_mode():
  outcome=pipe(prompt=prompt,source_video=frames,ref_image=[image],height=h,width=w,num_frames=33,num_inference_steps=50,guidance_scale=5.,seed=42,tiled=True)
 output=case/'output.mp4';export_to_video(outcome,str(output),fps=15)
 result('kiwi',cid,output,s,{'input':video,'input_sha256':sha(source),'reference':ref,'reference_frame_sha256':sha(reference),'prompt':prompt,'steps':50,'seed':42,'requested_frames':33,'max_source_pixels':384*640,'placement':'pinned transformer and embeds GPU0; Qwen and VAE GPU1; explicit tensor transfers','peak_allocated_bytes':[torch.cuda.max_memory_allocated(i) for i in (0,1)]})
