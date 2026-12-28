import os,sys,time,resource,hashlib,json,argparse,gc,functools,subprocess,inspect,textwrap
from pathlib import Path
import torch
from PIL import Image
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'sefi-source'))
from sefi import SEFIInferencePipeline
from sefi import builder,runner
a=argparse.ArgumentParser()
a.add_argument('--tag',required=True);a.add_argument('--limit',type=int,default=20);a.add_argument('--threads',type=int,default=8);a.add_argument('--seed',type=int,default=42);a=a.parse_args()
torch.set_num_threads(a.threads);torch.set_num_interop_threads(1)
tag=a.tag;assert tag in ('sefi-1b-base','sefi-1b-turbo','sefi-2b-base','sefi-2b-turbo')
root=ROOT/tag
steps=4 if tag.endswith('turbo') else 50
cfg=1.0 if tag.endswith('turbo') else 4.0
# Allocate initial transformer parameters directly in BF16, avoid a full FP32 temporary.
# Then strict assign exact verified source tensors (no quantization). All forward code is unchanged.
orig_build=builder.build_lightweight_transformer
def bf16_build(*args,**kwargs):
 old=torch.get_default_dtype()
 try:
  torch.set_default_dtype(torch.bfloat16)
  return orig_build(*args,**kwargs)
 finally:torch.set_default_dtype(old)
builder.build_lightweight_transformer=bf16_build
def strict_load(self,checkpoint_path,*,label='checkpoint'):
 f=runner._resolve_checkpoint_file(checkpoint_path)
 raw=runner._load_checkpoint_payload(f)
 state=runner._strip_prefix_if_needed(runner._extract_state_dict(raw),'module.')
 # Match publisher inference BF16 dtype (source usually BF16), strict keys/shapes mandatory.
 state={k:(v.to(self.weight_dtype) if v.is_floating_point() and v.dtype!=self.weight_dtype else v) for k,v in state.items()}
 v=self.transformer.load_state_dict(state,strict=True,assign=True)
 self.transformer.requires_grad_(False).eval()
 print('STRICT',v,'tensors',len(state),flush=True)
 del raw,state;gc.collect()
runner.SEFIInferenceRunner.load_checkpoint=strict_load
# Preserve exact publisher math, add only restart checkpoint hook before/after scheduler loop.
src=textwrap.dedent(inspect.getsource(runner.SEFIInferenceRunner.generate_batch))
needle='    for step in range(num_inference_steps):'
assert src.count(needle)==1
src=src.replace(needle,'''    start_step = 0
    if getattr(self, "_resume_latents", None) is not None:
        saved = self._resume_latents
        if saved["latents"].shape != latents.shape or saved["latents"].dtype != latents.dtype:
            raise ValueError("Resume latent shape/dtype mismatch")
        latents = saved["latents"].to(self.device)
        start_step = int(saved["next_step"])
        assert 0 <= start_step <= num_inference_steps
    for step in range(start_step, num_inference_steps):''')
needle='        latents = torch.cat([lat_sem, lat_tex], dim=1)'
assert src.count(needle)==1
src=src.replace(needle,needle+'\n        if getattr(self, "_save_step", None):\n            self._save_step(step + 1, latents)')
scope=dict(runner.__dict__)
exec(src,scope)
runner.SEFIInferenceRunner.generate_batch=scope["generate_batch"]
out=ROOT/'results'/tag;out.mkdir(exist_ok=True,parents=True)
load_t=time.perf_counter()
pipe=SEFIInferencePipeline.from_pretrained(str(root),device='cpu',dtype='bf16')
r=pipe.runner
print('LOADED after',time.perf_counter()-load_t,flush=True)
meta=dict(tag=tag,checkpoint=str(root.relative_to(ROOT)),source_commit=subprocess.check_output(['git','-C',str(ROOT/'sefi-source'),'rev-parse','HEAD'],text=True).strip(),steps=steps,cfg=cfg,seed=a.seed,resolution=512,precision='BF16 exact publisher weights (BF16 initial allocation and strict assign only)',device='CPU',torch=torch.__version__,threads=a.threads,load_seconds=time.perf_counter()-load_t,prior_params=sum(p.numel() for p in r.transformer.parameters()),text_params=sum(p.numel() for p in r.text_encoder.parameters()),vae_params=sum(p.numel() for p in r.texture_codec.parameters()),text_vision_tower='removed by publisher wrapper',max_length=r.text_encoder.max_length)
if tag!='sefi-1b-base' and (ROOT/'modelscope-sefi-file-list.json').exists():
 meta['weight_source']='ModelScope.cn official native release; full SHA256 verified against ModelScope listing and prior release manifest'; meta['weight_source_evidence']='modelscope-sefi-file-list.json'
(out/'model.json').write_text(json.dumps(meta,indent=2));print('READY',meta,flush=True)
measure={'encode':[],'denoise':[],'decode':[]}
def wrap(obj,name,part):
 orig=getattr(obj,name)
 @functools.wraps(orig)
 def wrapped(*args,**kwargs):
  start=time.perf_counter();v=orig(*args,**kwargs);measure[part].append(time.perf_counter()-start)
  if part=='denoise' and (len(measure[part])==1 or len(measure[part])%10==0):
   print('DENOISE',len(measure[part]),round(sum(measure[part]),2),flush=True)
  return v
 setattr(obj,name,wrapped)
wrap(r.text_encoder,'encode','encode');wrap(r,'_predict_velocity','denoise');wrap(r.texture_codec,'decode_texture','decode')
rp=out/'results.jsonl';done={}
if rp.exists():
 for l in rp.read_text().splitlines():
  v=json.loads(l);p=ROOT/v['image'];assert p.is_file() and hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==v['sha256'];done[v['id']]=v
cases=json.loads((ROOT/'prompts.json').read_text())[:a.limit]
for c in cases:
 if c['id'] in done:continue
 for v in measure.values():v.clear()
 print('START',c['id'],flush=True)
 checkpoint=out/(c['id']+'.resume.pt')
 identity={'tag':tag,'id':c['id'],'prompt_sha256':hashlib.sha256(c['prompt'].encode()).hexdigest(),'seed':a.seed,'steps':steps,'cfg':cfg,'resolution':512}
 prior_total=0.0;segments=1
 r._resume_latents=None
 if checkpoint.is_file():
  saved=torch.load(checkpoint,map_location='cpu',weights_only=True)
  assert saved['identity']==identity
  r._resume_latents=saved
  for k in measure:measure[k].extend(saved['measure'][k])
  prior_total=saved['measured_wall_seconds']
  segments=saved['segments']+1
  print('RESUME',c['id'],saved['next_step'],'of',steps,flush=True)
 start=time.perf_counter()
 def save_step(step, latents):
  temp=checkpoint.with_suffix('.tmp')
  torch.save({'identity':identity,'next_step':step,'latents':latents.detach().cpu().clone(),'measured_wall_seconds':prior_total+time.perf_counter()-start,'measure':{k:v[:] for k,v in measure.items()},'segments':segments},temp)
  os.replace(temp,checkpoint)
 r._save_step=save_step
 with torch.inference_mode():
  img=pipe(c['prompt'],num_inference_steps=steps,guidance_scale=cfg,height=512,width=512,seed=a.seed)[0]
 save_start=time.perf_counter();p=out/(c['id']+'.png');assert img.size==(512,512);img.save(p)
 with Image.open(p) as im:im.verify()
 save_seconds=time.perf_counter()-save_start
 total=prior_total+time.perf_counter()-start
 row={**c,'tag':tag,'seed':a.seed,'steps':steps,'cfg':cfg,'image':str(p.relative_to(ROOT)),'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),'bytes':p.stat().st_size,'resolution':[512,512],'encode_seconds':sum(measure['encode']),'denoise_seconds':sum(measure['denoise']),'decode_save_seconds':sum(measure['decode'])+save_seconds,'other_overhead_seconds':total-sum(sum(v) for v in measure.values())-save_seconds,'total_seconds':total,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,'step_seconds':measure['denoise'][:],'resumed_segments':segments,'timing_scope':'completed-checkpoint segments; interrupted partial step not counted'}
 with rp.open('a') as f:f.write(json.dumps(row)+'\n');f.flush();os.fsync(f.fileno())
 checkpoint.unlink(missing_ok=True)
 r._resume_latents=None;r._save_step=None
 print('COMPLETED',c['id'],total,row['sha256'],flush=True)
