import sys,os,json,time,hashlib,resource,gc,argparse
from pathlib import Path
import torch,numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'source/Prior_only'))
from e2e_vae import load_e2e_vae,latents_stats_to_repa
from models.sit import SiT_models
from samplers import euler_sampler,euler_maruyama_sampler
p=argparse.ArgumentParser();p.add_argument('--checkpoint',default='weights/sit-512-bf16.pt');p.add_argument('--vae',default='weights/e2e-f16d32-nodecft.pt');p.add_argument('--stats',default='weights/e2e-f16d32-nodecft-latents-stats.pt');p.add_argument('--tag',default='sit-512-ode50');p.add_argument('--steps',type=int,default=50);p.add_argument('--mode',default='ode',choices=['ode','sde']);p.add_argument('--limit',type=int,default=50);p.add_argument('--seed',type=int,default=42);p.add_argument('--threads',type=int,default=8);a=p.parse_args()
torch.set_num_threads(a.threads);torch.set_num_interop_threads(1)
load_start=time.perf_counter()
ck=torch.load(ROOT/a.checkpoint,map_location='cpu',mmap=True,weights_only=True);cfg=ck['args']
res=cfg['resolution'];cfg_scale=1.5 if res==256 else 2.5;g_high=.7 if res==256 else .8
with torch.device('meta'):m=SiT_models[cfg['model']](input_size=res//16,in_channels=32,num_classes=1000,use_cfg=True,z_dims=[768],encoder_depth=cfg['encoder_depth'],fused_attn=cfg['fused_attn'],qk_norm=cfg['qk_norm'])
print(m.load_state_dict(ck['ema'],strict=True,assign=True),flush=True);m.eval().requires_grad_(False)
del ck;gc.collect()
vae=load_e2e_vae('f16d32',str(ROOT/a.vae),device='cpu')
st=torch.load(ROOT/a.stats,map_location='cpu',weights_only=True);scale,bias=latents_stats_to_repa(st);scale=scale.reshape(1,32,1,1);bias=bias.reshape(1,32,1,1)
out=ROOT/'results'/a.tag;out.mkdir(parents=True,exist_ok=True)
meta=dict(tag=a.tag,model='SiT-XL/1',checkpoint=a.checkpoint,vae=a.vae,stats=a.stats,condition='ImageNet class ID; NOT text',steps=a.steps,cfg=cfg_scale,guidance_interval=[.2,g_high],sampler=a.mode,seed=a.seed,resolution=res,precision='BF16 prior and CPU autocast; FP64 sampler update',device='CPU',torch=torch.__version__,threads=a.threads,load_seconds=time.perf_counter()-load_start,prior_params=sum(p.numel() for p in m.parameters()),prior_buffers=sum(b.numel() for b in m.buffers()),vae_params=sum(p.numel() for p in vae.parameters()))
(out/'model.json').write_text(json.dumps(meta,indent=2));print('READY',meta,flush=True)
cases=json.loads((ROOT/'sit-classes.json').read_text())[:a.limit];rp=out/'results.jsonl';done={json.loads(l)['id'] for l in rp.read_text().splitlines()} if rp.exists() else set()
@torch.inference_mode()
def generate(case):
 t0=time.perf_counter();torch.manual_seed(a.seed);x=torch.randn((1,32,res//16,res//16),generator=torch.Generator().manual_seed(a.seed));y=torch.tensor([case['class_id']])
 ts=[]
 def f(*args,**kwargs):
  start=time.perf_counter()
  with torch.autocast('cpu',dtype=torch.bfloat16):r=m(*args,**kwargs)
  ts.append(time.perf_counter()-start)
  if len(ts)==1 or len(ts)%10==0:print(case['id'],len(ts),round(sum(ts),2),flush=True)
  return r
 sampler=euler_sampler if a.mode=='ode' else euler_maruyama_sampler
 z=sampler(f,x,y,num_steps=a.steps,cfg_scale=cfg_scale,guidance_low=.2,guidance_high=g_high,path_type=cfg['path_type'],heun=False).float();t1=time.perf_counter()
 assert torch.isfinite(z).all()
 with torch.autocast('cpu',dtype=torch.bfloat16):im=vae.decode((z-bias)/scale).sample
 arr=(((im.float()+1)/2).clamp(0,1)[0].permute(1,2,0)*255).round().byte().cpu().numpy();assert arr.shape==(res,res,3)
 fpath=out/(case['id']+'.png');Image.fromarray(arr).save(fpath);t2=time.perf_counter()
 with Image.open(fpath) as i:i.verify()
 row={**case,'tag':a.tag,'seed':a.seed,'steps':a.steps,'cfg':cfg_scale,'image':str(fpath.relative_to(ROOT)),'sha256':hashlib.file_digest(fpath.open('rb'),'sha256').hexdigest(),'bytes':fpath.stat().st_size,'resolution':[res,res],'encode_seconds':0,'denoise_seconds':t1-t0,'decode_save_seconds':t2-t1,'total_seconds':t2-t0,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,'step_seconds':ts}
 with rp.open('a') as f:f.write(json.dumps(row)+'\n');f.flush();os.fsync(f.fileno())
 print('COMPLETED',case['id'],row['total_seconds'],flush=True)
for c in cases:
 if c['id'] not in done:generate(c)
