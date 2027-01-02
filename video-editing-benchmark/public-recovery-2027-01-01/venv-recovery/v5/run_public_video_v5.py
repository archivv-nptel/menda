"""Sequential, fail-closed public video benchmark. Run ONLY in allocated Kaggle GPU T4 x2.
Exact pinned checkpoints; no Hugging Face token. No gated models, no repeated outputs.
Full stdout and per-case receipts persist in /kaggle/working until Dot exports them.
"""
import argparse, hashlib, json, os, pathlib, shutil, subprocess, sys, time, traceback, urllib.request, zipfile
from fractions import Fraction
from pathlib import Path
ROOT=Path('/kaggle/temp/remaining_public_video')
OUT=Path('/kaggle/working/remaining_public_video')
HERE=Path(__file__).resolve().parent
MANIFEST=HERE/'checkpoint-manifest.json'
INPUTS=HERE/'input-manifest.json'
SOURCE={
 'grn':('Foxerity/GRNEdit','25835faed7d7a94477b70a01d1c873e2abd10999'),
 'dream':('bytedance/DreamID-V','9b589940577559c91481fb3a13bae000a55f97a1'),
 'kiwi':('showlab/Kiwi-Edit','178f3f4f8221d7598fcc21875c847d6cf6323c4e')
}
CASES={
 'grn':[
 ('G01','V05.mp4','Change the orange clay robot to blue and the flowerpot to gold; maintain the actions, scene and camera.','A blue clay robot waters a green plant in a gold flowerpot in a pastel studio.'),
 ('G02','V07.mp4','Remove the copper kettle. Reconstruct the emerald silk consistently through the camera motion.','Emerald silk with warm directional light, no kettle.'),
 ('G03','V02.mp4','Replace the background with a sunny library while preserving the fictional adult, her mug and her motion.','A woman in a teal sweater with a ceramic mug in a sunny library.')],
 'dream':[
 ('D01','H01.mp4','woman-b.png','Static frontal synthetic adult'),
 ('D02','V02.mp4','woman-b.png','Synthetic adult sipping and moving her head; actual motion to be reviewed'),
 ('D03','H06.mp4','man-b.png','Synthetic adult with alternating lighting and blur')],
 'kiwi':[
 ('K01','V02.mp4','woman-b.png','Replace the subject with the fictional adult in the reference portrait; preserve the mug, actions, framing and background.'),
 ('K02','V02.mp4','V07.mp4','Replace the mug with the copper kettle from the reference. Preserve the person, camera, and motion as closely as possible.'),
 ('K03','V02.mp4','V04.mp4','Replace the background with the coastal lighthouse scenery in the reference, preserving the fictional adult and mug.')]}
os.environ.update(HF_HUB_DISABLE_XET='1',HF_HUB_DISABLE_IMPLICIT_TOKEN='1',TOKENIZERS_PARALLELISM='false',HF_HUB_VERBOSITY='warning')
# Ming child may have set offline flags; make public downloads explicitly online, then lock imports offline per adapter.
for k in ('HF_HUB_OFFLINE','TRANSFORMERS_OFFLINE','HF_DATASETS_OFFLINE'):
 os.environ.pop(k,None)
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
def save(obj,p):
 p=Path(p); p.parent.mkdir(parents=True,exist_ok=True)
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n');os.replace(t,p)
def run(cmd,**kw):
 print('EXEC',list(map(str,cmd)),flush=True); completed=subprocess.run(list(map(str,cmd)),**kw)
 if completed.returncode==75:raise SystemExit(75)
 completed.check_returncode()
def hw():
 return subprocess.check_output(['nvidia-smi','--query-gpu=index,name,memory.total,memory.used,utilization.gpu,driver_version','--format=csv,noheader,nounits'],text=True).splitlines()
def fetch_inputs():
 dest=OUT/'inputs';dest.mkdir(parents=True,exist_ok=True)
 for x in json.loads(INPUTS.read_text()):
  p=dest/x['name']
  if not p.exists():
   with urllib.request.urlopen(x['url'],timeout=90) as f,p.open('wb') as w: shutil.copyfileobj(f,w)
  assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256'],p
 return dest
def manifest():
 return {r['id']:r for r in json.loads(MANIFEST.read_text())}
def dl(repo, select, dest, receipt):
 from huggingface_hub import hf_hub_download
 row=manifest()[repo];assert row['gated'] is False
 dest.mkdir(parents=True,exist_ok=True)
 files=[x for x in row['files'] if select(x['path'])]
 assert files,repo
 for x in files:
  path=Path(hf_hub_download(repo_id=repo,filename=x['path'],revision=row['revision'],local_dir=str(dest),token=False))
  assert path.resolve().is_relative_to(dest.resolve())
  assert path.stat().st_size==x['size'],x['path']
  digest=sha(path)
  if x['sha256']:assert digest==x['sha256'],x['path']
  receipt.append({'repo':repo,'revision':row['revision'],'path':x['path'],'bytes':x['size'],'sha256':digest,'publisher_sha256':x['sha256']})
  print('VERIFIED_ASSET',repo,x['path'],x['size'],flush=True)
 return dest
def fetch_code(stage,base):
 repo,rev=SOURCE[stage];p=base/'src'
 if not p.exists():run(['git','clone','--filter=blob:none','--no-checkout',f'https://github.com/{repo}.git',p],timeout=300)
 run(['git','-C',p,'checkout','--detach',rev],timeout=300)
 assert subprocess.check_output(['git','-C',p,'rev-parse','HEAD'],text=True).strip()==rev
 return p
def venv(base,packages):
 p=base.parent/'env'; exe=p/'bin/python'
 if not exe.exists():run([sys.executable,'-m','venv','--without-pip','--system-site-packages',p],timeout=120)
 if packages:
  signature=hashlib.sha256(json.dumps(packages).encode()).hexdigest()
  marker=p/('deps-'+signature+'.ok')
  if not marker.exists():
   links=[]
   for wheel_dir in sorted(Path('/kaggle/input').glob('**/wheels')):
    if wheel_dir.is_dir():links+=['--find-links',str(wheel_dir)]
   run([exe,'-m','pip','install','--disable-pip-version-check',*links,*packages],timeout=1800)
   marker.write_text(signature)
 run([exe,'-c','import torch; print("RUNTIME_CUDA",torch.__version__,torch.cuda.device_count());assert torch.cuda.device_count()==2'],timeout=120)
 return exe
def ffinfo(p):
 x=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_type,width,height,r_frame_rate,nb_read_frames,duration','-of','json',p],text=True))
 v=next(y for y in x['streams'] if y['codec_type']=='video');assert int(v['nb_read_frames'])>0 and int(v['width'])>0 and int(v['height'])>0
 return v
def result(stage,cid,path,started,fields):
 path=Path(path);meta=ffinfo(str(path))
 record={'model':stage,'case':cid,'status':'ok','file':str(path.relative_to(OUT)),'sha256':sha(path),'bytes':path.stat().st_size,'video':meta,'wall_s':time.monotonic()-started,'hardware':hw(),**fields}
 receipt=OUT/stage/cid/'receipt.json'
 save(record,receipt)
 ready=OUT/'ready';ready.mkdir(exist_ok=True)
 bundle=ready/f'{stage}-{cid}.zip';tmp=bundle.with_suffix('.tmp')
 with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_STORED) as z:
  z.write(path,path.name);z.write(receipt,'receipt.json')
  log=Path('/tmp')/f'remaining_public_{stage}.log'
  if log.exists():z.write(log,'log-through-case.txt')
  for prepared in path.parent.glob('reference-frame.png'):z.write(prepared,prepared.name)
  for prepared in path.parent.glob('input-12fps-2s.mp4'):z.write(prepared,prepared.name)
 with zipfile.ZipFile(tmp) as z:assert z.testzip() is None
 os.replace(tmp,bundle);save({'sha256':sha(bundle),'bytes':bundle.stat().st_size},bundle.with_suffix('.json'))
 # Export immediately to top-level Kaggle UI where nested artifact download can be unreliable.
 shutil.copyfile(bundle,OUT.parent/('ready-'+bundle.name));shutil.copyfile(bundle.with_suffix('.json'),OUT.parent/('ready-'+bundle.with_suffix('.json').name))
 print('CASE_VERIFIED',stage,cid,record['sha256'],'READY_FOR_OFF_VM_BACKUP',bundle,flush=True)
 return record
def case_ok(stage,cid):
 p=OUT/stage/cid/'receipt.json'
 if not p.is_file():return False
 x=json.loads(p.read_text());f=OUT/x['file']
 return x['status']=='ok' and f.is_file() and sha(f)==x['sha256'] and int(ffinfo(str(f))['nb_read_frames'])>0
def strict_replace(code,old,new):
 assert code.count(old)==1,old[:100];return code.replace(old,new,1)
def stage_grn(base,inp,assets):
 exe=venv(base,['decord==0.6.0','einops==0.8.1','ftfy==6.3.1','imageio==2.37.0','imageio-ffmpeg==0.6.0','opencv-python==4.11.0.86','sentencepiece==0.2.2','timm==0.9.12','transformers==4.49.0','typed-argument-parser==1.10.1','wandb==0.19.8','peft==0.19.1','accelerate==1.15.0','safetensors==0.8.0'])
 src=fetch_code('grn',base)
 ckpt=dl('debugg/GRNEdit',lambda p:p=='GRNEdit-2B-Stage-LoRA.pth',base/'checkpoints',assets)/'GRNEdit-2B-Stage-LoRA.pth'
 weights=dl('bytedance-research/GRN',lambda p:p=='HBQ_image_video_tokenizer_64dim_M4_20260626.ckpt' or p.startswith('umt5-xxl/'),base/'weights',assets)
 save(assets,OUT/'grn'/'assets.json')
 pending=[c for c in CASES['grn'] if not case_ok('grn',c[0])]
 if not pending:return
 cfg={'cases':pending,'checkpoint':str(ckpt),'weights':str(weights),'inputs':str(inp),'base':str(base),'out':str(OUT/'grn')}
 pp=base/'grn_config.json';save(cfg,pp)
 env={**os.environ,'PYTHONPATH':str(HERE)+os.pathsep+str(src),'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'}
 # Separate text encoder subprocess on GPU1; exact checkpoint-derived conditioning.
 run([exe,HERE/'grn_preencode_v4.py',pp],cwd=src,env=env,timeout=1800)
 script=src/'scripts/official_edit/infer_stage_lora.py'; code=script.read_text()
 code=strict_replace(code,'    text_encoder = _load_text_encoder(args, device)','    text_encoder = None  # Pre-encoded in a separate GPU1 subprocess')
 start=code.index('    condition = encode_stage_lora_text_with_edit_context(')
 end=code.index('    if cli.guidance_mode == "none":',start)
 code=code[:start]+'''    import hashlib
    key = hashlib.sha256(json.dumps([prompt, reprompt],ensure_ascii=False).encode()).hexdigest()
    cached = torch.load(Path(os.environ["GRN_TEXT_CACHE"]) / (key+".pt"),map_location="cpu",weights_only=True)
    from grn.official_edit_stage_lora.text_conditioning import StageLoRATextCondition
    backbone = list(cached["backbone"]); backbone[0] = backbone[0].to(device)
    condition = StageLoRATextCondition(tuple(backbone), cached["edit_context"].to(device))
'''+code[end:]
 compile(code,str(script),'exec'); script.write_text(code)
 env['GRN_TEXT_CACHE']=str(base/'text_cache')
 from patch_grn_v5 import patch
 backbone=src/'grn/official_edit_stage_lora/backbone.py'
 backbone.write_text(patch(backbone.read_text()))
 launcher=HERE/'exact_worker.py'
 env['CUDA_VISIBLE_DEVICES']='0'
 for cid,video,prompt,reprompt in pending:
  if soft_limit():raise SystemExit(75)
  env['BENCH_GRN_CASE_JSON']=json.dumps({'case':cid,'input_sha256':sha(inp/video),'prompt':prompt,'reprompt':reprompt,'seed':1234,'steps':50,'source_commit':SOURCE['grn'][1],'checkpoint_sha256':sha(ckpt)},sort_keys=True)
  case_dir=OUT/'grn'/cid;case_dir.mkdir(parents=True,exist_ok=True)
  metadata=base/'metadata'/cid;metadata.mkdir(parents=True,exist_ok=True)
  source=base/'prepared_metadata'/f'{cid}.jsonl';shutil.copyfile(source,metadata/'cases.jsonl')
  t=time.monotonic()
  run([exe,launcher,script,'--checkpoint_path',ckpt,'--weights_dir',weights,'--vae_path',weights/'HBQ_image_video_tokenizer_64dim_M4_20260626.ckpt','--t5_path',weights/'umt5-xxl','--official_meta_root',metadata,'--output_dir',case_dir,'--GPUS','1','--num_samples_per_dataset','0','--shuffle','0','--seed','1234','--skip_existing','0','--guidance_mode','none','--max_infer_steps','50','--use_slow_attn','1'],cwd=src,env=env,timeout=10800)
  outputs=list(case_dir.glob('sample_*.mp4'));assert len(outputs)==1,outputs
  result('grn',cid,outputs[0],t,{'input':video,'prompt':prompt,'reprompt':reprompt,'checkpoint':str(ckpt.name),'precision':'publisher BF16, preencoded GPU1 then GPU0 editor','seed':1234,'steps':50,'source_commit':SOURCE['grn'][1]})
def stage_dream(base,inp,assets):
 exe=venv(base,['opencv-python>=4.9.0.80','diffusers==0.35.2','transformers==4.49.0','tokenizers==0.21.4','accelerate==1.11.0','tqdm','imageio','onnxruntime','easydict','ftfy','dashscope','imageio-ffmpeg','numpy>=2.1,<3','sentencepiece==0.2.2','decord==0.6.0'])
 src=fetch_code('dream',base)
 check=subprocess.run(['git','-C',str(src),'grep','-nE',r'^\s*(import mediapipe|from mediapipe)', '--','generate_dreamidv_dwpose.py','dreamidv_wan','pose'],capture_output=True,text=True)
 if check.returncode not in (0,1) or check.stdout.strip():raise RuntimeError('DWPose MediaPipe dependency check: '+check.stdout+check.stderr)
 print('DWPose audited: no MediaPipe imports in selected path',flush=True)
 ckpt=dl('XuGuo699/DreamID-V',lambda p:p in ('dreamidv.pth','dw-ll_ucoco_384.onnx','yolox_l.onnx'),base/'checkpoints',assets)
 wan=dl('Wan-AI/Wan2.1-T2V-1.3B',lambda p:p in ('Wan2.1_VAE.pth','models_t5_umt5-xxl-enc-bf16.pth','config.json') or p.startswith('google/umt5-xxl/'),base/'wan',assets)
 save(assets,OUT/'dream'/'assets.json')
 pose=src/'pose/models';pose.mkdir(parents=True,exist_ok=True)
 for f in ('dw-ll_ucoco_384.onnx','yolox_l.onnx'):
  target=pose/f
  if not target.exists():os.symlink(ckpt/f,target)
 env={**os.environ,'PYTHONPATH':str(HERE)+os.pathsep+str(src),'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'}
 # Use exact publisher generation script. Override unsupported fused attention with length-aware chunked SDPA.
 attention=src/'dreamidv_wan/modules/attention.py'
 with attention.open('a') as f:f.write('\n'+(HERE/'dream_sdpa_tail.py').read_text())
 compile(attention.read_text(),str(attention),'exec')
 # Exact common prompt is produced by separate preencoder on physical GPU1.
 from patch_dream_v5 import patch
 mod=src/'dreamidv_wan/wan_swapface.py'
 mod.write_text(patch(mod.read_text()))
 ctx=base/'shared-context.pt'
 remote=GitHubSync()
 if remote.restore('dream/shared-context',ctx) is None:
  run([exe,HERE/'dream_preencode_v5.py',wan,ctx],cwd=src,env={**env,'CUDA_VISIBLE_DEVICES':'1'},timeout=1800)
 env.update(BENCH_DREAM_CONTEXT=str(ctx),BENCH_DREAM_CONTEXT_SHA256=sha(ctx),CUDA_VISIBLE_DEVICES='0')
 launcher=HERE/'exact_worker.py'
 for cid,video,ref,description in CASES['dream']:
  if case_ok('dream',cid):continue
  case_dir=OUT/'dream'/cid;case_dir.mkdir(parents=True,exist_ok=True)
  prepared=case_dir/'input-12fps-2s.mp4'
  run(['ffmpeg','-nostdin','-y','-v','error','-i',inp/video,'-t','2','-vf','fps=12','-an','-c:v','libx264','-pix_fmt','yuv420p',prepared],timeout=120)
  target=case_dir/'output.mp4';t=time.monotonic()
  if soft_limit():raise SystemExit(75)
  env['BENCH_DREAM_CASE_JSON']=json.dumps({'case':cid,'input_sha256':sha(prepared),'reference_sha256':sha(inp/ref),'context_sha256':sha(ctx),'prompt':'chang face','seed':42,'steps':20,'frame_num':21,'sample_fps':12,'requested_size':'832*480','source_commit':SOURCE['dream'][1],'checkpoint_sha256':sha(ckpt/'dreamidv.pth')},sort_keys=True)
  run([exe,launcher,src/'generate_dreamidv_dwpose.py','--size','832*480','--ckpt_dir',wan,'--dreamidv_ckpt',ckpt/'dreamidv.pth','--ref_image',inp/ref,'--ref_video',prepared,'--sample_steps','20','--base_seed','42','--frame_num','21','--sample_fps','12','--offload_model','true','--save_file',target],cwd=src,env=env,timeout=10800)
  result('dream',cid,target,t,{'input':video,'prepared_input_sha256':sha(prepared),'reference':ref,'scenario':description,'steps':20,'seed':42,'frame_num':21,'sample_fps':12,'source_commit':SOURCE['dream'][1],'precision':'publisher checkpoint; isolated T5 GPU1 subprocess, DiT/VAE physical GPU0; length-aware chunked SDPA fallback'})
def stage_kiwi(base,inp,assets):
 exe=venv(base,['diffusers','decord','einops','accelerate','transformers==4.57.0','opencv-python','av'])
 src=fetch_code('kiwi',base)
 repo='linyq/kiwi-edit-5b-instruct-reference-diffusers'
 local=dl(repo,lambda p:not p.startswith('.') and p!='README.md',base/'model',assets)
 save(assets,OUT/'kiwi'/'assets.json')
 f=local/'pipeline_kiwi_edit.py';code=f.read_text()
 # Preserve publisher computation; only place Qwen and VAE on GPU1 and transfer boundary tensors.
 for old,new in [
 ('        device = self._execution_device','        device = next(self.transformer.parameters()).device'),
 ('        context_nega = None','        context_nega = None\n        if context is not None: context = context.to(device)'),
 ('self.vae.encode(src_tensor).latent_dist.sample()','self.vae.encode(src_tensor.to("cuda:1")).latent_dist.sample().to(device)'),
 ('self.vae.encode(ref_tensor).latent_dist.sample()','self.vae.encode(ref_tensor.to("cuda:1")).latent_dist.sample().to(device)'),
 ('self.vae.encode(input_tensor).latent_dist.sample()','self.vae.encode(input_tensor.to("cuda:1")).latent_dist.sample().to(device)'),
 ('self.vae.decode(latents).sample','self.vae.decode(latents.to("cuda:1")).sample')]:
  code=strict_replace(code,old,new)
 from patch_kiwi_v5 import patch
 code=patch(code)
 compile(code,str(f),'exec');f.write_text(code)
 env={**os.environ,'PYTHONPATH':str(HERE)+os.pathsep+str(local)+os.pathsep+str(src),'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'}
 pending=[c for c in CASES['kiwi'] if not case_ok('kiwi',c[0])]
 cfg={'cases':pending,'inputs':str(inp),'model':str(local),'out':str(OUT/'kiwi')}
 save(cfg,base/'kiwi_config.json')
 t=time.monotonic();run([exe,HERE/'kiwi_adapter_v5.py',base/'kiwi_config.json'],cwd=src,env=env,timeout=32400)
 for cid,video,ref,prompt in pending:
  target=OUT/'kiwi'/cid/'output.mp4'
  # Adapter writes exact per-case timing and verified receipt; no aggregate timing substitution.
  assert case_ok('kiwi',cid),cid
def stage(name):
 assert name in SOURCE
 base=ROOT/name/CASES[name][0][0]; base.mkdir(parents=True,exist_ok=True)
 assert base.resolve().is_relative_to(ROOT.resolve())
 inp=fetch_inputs();assets=[]
 try:
  args={'grn':stage_grn,'dream':stage_dream,'kiwi':stage_kiwi}
  args[name](base,inp,assets)
 except Exception as e:
  save({'model':name,'status':'error','exception':type(e).__name__,'message':str(e),'traceback':traceback.format_exc(),'assets_verified':len(assets)},OUT/name/'failure.json')
  raise

from offvm_sync import GitHubSync,soft_limit
from cached_assets import install_cache_lookup
from session_guard import install_result_sync
def restore_result(stage_name,cid):
 sync=GitHubSync()
 data=sync.get(f'{stage_name}/{cid}/receipt.json')
 if data is None:return False
 record=json.loads(data)
 assert record['model']==stage_name and record['case']==cid and record['status']=='ok'
 target=(OUT/record['file']).resolve()
 assert target.is_relative_to((OUT/stage_name/cid).resolve())
 recovered=sync.restore(f'{stage_name}/{cid}/output.mp4',target)
 if recovered is None or recovered['sha256']!=record['sha256'] or sha(target)!=record['sha256']:raise RuntimeError('remote output receipt mismatch')
 save(record,OUT/stage_name/cid/'receipt.json')
 assert case_ok(stage_name,cid)
 print('RESTORED_COMPLETED_CASE',stage_name,cid,record['sha256'],flush=True)
 return True

def main():
 p=argparse.ArgumentParser();p.add_argument('--stage',required=True,choices=tuple(SOURCE));p.add_argument('--case',required=True);p.add_argument('--cache-root',action='append',required=True);args=p.parse_args()
 # D01 already fully verified; only the 8 unfinished public tests are eligible.
 pending=[c for c in CASES[args.stage] if c[0]==args.case and c[0]!='D01']
 if len(pending)!=1:raise RuntimeError('not a pending eligible case')
 CASES[args.stage]=pending
 if len(hw())!=2 or not all('T4' in x for x in hw()):raise RuntimeError('dual T4 required')
 if restore_result(args.stage,args.case):return
 ROOT.mkdir(parents=True,exist_ok=True);OUT.mkdir(parents=True,exist_ok=True)
 install_cache_lookup(sys.modules[__name__],args.cache_root)
 if args.stage!='kiwi':install_result_sync(sys.modules[__name__])
 if soft_limit():raise SystemExit(75)
 stage(args.stage)
 assert case_ok(args.stage,args.case)
if __name__=='__main__':main()
