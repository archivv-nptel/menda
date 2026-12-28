import os,sys,json,time,hashlib,resource,gc,argparse
from pathlib import Path
import torch,numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'source/Prior_only'))
from e2e_vae import FluxVAE,latents_stats_to_repa
from models.mmdit import MMDiT
from models.text_encoder import FrozenTextEncoder
from samplers_t2i import euler_sampler
p=argparse.ArgumentParser();p.add_argument('--checkpoint',default='weights/eit-a-bf16.pt');p.add_argument('--vae',default='weights/e2e-flux-vae-sit-imagenet-s2.pt');p.add_argument('--stats',default='weights/e2e-flux-vae-sit-imagenet-s2-latents-stats.pt');p.add_argument('--tag',default='eit-a');p.add_argument('--steps',type=int,default=50);p.add_argument('--limit',type=int,default=50);p.add_argument('--seed',type=int,default=42);p.add_argument('--threads',type=int,default=8);a=p.parse_args()
torch.set_num_threads(a.threads);torch.set_num_interop_threads(1)
torch.manual_seed(a.seed)
load_start=time.perf_counter()
def say(*s): print(*s,flush=True)
ckpt=torch.load(ROOT/a.checkpoint,map_location='cpu',mmap=True,weights_only=True)
cfg=ckpt['args'];say('checkpoint loaded metadata',cfg['resolution'],cfg['depth'])
with torch.device('meta'):
 model=MMDiT(input_size=cfg['resolution']//8,in_channels=16,depth=cfg['depth'],hidden_size=cfg['hidden_size'],num_heads=cfg['num_heads'],encoder_depth=cfg['encoder_depth'])
sd={k.removeprefix('module.'):v for k,v in ckpt['ema'].items()}
bad=model.load_state_dict(sd,strict=True,assign=True);say('EMA strict load',bad)
model.eval().requires_grad_(False)
counts={'prior_params':sum(p.numel() for p in model.parameters()),'prior_buffers':sum(p.numel() for p in model.buffers())}
del ckpt,sd;gc.collect()
vs=torch.load(ROOT/a.vae,map_location='cpu',weights_only=True,mmap=True)
if cfg.get('vae_arch')=='qwenvit':
 import importlib,types
 from types import SimpleNamespace
 package='_genfirst_parent_models'
 module=types.ModuleType(package);module.__path__=[str(ROOT/'source/models')];module.__package__=package;sys.modules[package]=module
 ViTDecoder=importlib.import_module(f'{package}.qwen_vit_ae').ViTDecoder
 class DecoderOnly(torch.nn.Module):
  def __init__(self):
   super().__init__()
   self.decoder=ViTDecoder(latent_channels=16,merge=2,patch=16,width=cfg.get('vae_decoder_width',1024),depth=cfg.get('vae_decoder_depth',12),num_heads=cfg.get('vae_decoder_heads',16),grid=16,conv_refine=True)
  def decode(self,z):return SimpleNamespace(sample=self.decoder(z))
 vae=DecoderOnly()
 say('QwenViT decode-only checkpoint strict load',vae.decoder.load_state_dict(vs['decoder'],strict=True))
else:
 vae=FluxVAE(pretrained_path=None)
 if 'vae' in vs:vs=vs['vae']
 say('VAE strict load',vae.load_state_dict(vs,strict=True))
del vs;vae.eval().requires_grad_(False)
counts['vae_params']=sum(p.numel() for p in vae.parameters())
if cfg.get('vae_arch')=='qwenvit':counts['decoder_only']=True
stats=torch.load(ROOT/a.stats,map_location='cpu',weights_only=True)
scale,bias=latents_stats_to_repa(stats);scale=scale.reshape(1,16,1,1);bias=bias.reshape(1,16,1,1)
clip=FrozenTextEncoder(encoder_type='clip',model_name=str(ROOT/'weights/clip'),max_length=77,device='cpu')
counts['clip_params']=sum(p.numel() for p in clip.parameters())
out=ROOT/'results'/a.tag;out.mkdir(parents=True,exist_ok=True)
cases=json.loads((ROOT/'prompts.json').read_text())[:a.limit]
metadata=dict(tag=a.tag,checkpoint=a.checkpoint,vae=a.vae,stats=a.stats,steps=a.steps,cfg=7.0,guidance_interval=[.35,1.0],sampler='Euler',seed=a.seed,precision='BF16 prior and CPU autocast, FP32 VAE and CLIP; FP64 Euler update',resolution=512,device='CPU',torch=torch.__version__,threads=a.threads,load_seconds=time.perf_counter()-load_start,**counts)
(out/'model.json').write_text(json.dumps(metadata,indent=2));say('READY',metadata)
rows_path=out/'results.jsonl'
done={json.loads(l)['id'] for l in rows_path.read_text().splitlines()} if rows_path.exists() else set()
@torch.inference_mode()
def generate(case):
  t0=time.perf_counter()
  with torch.no_grad():
   ctx,_,_=clip.encode([case['prompt']]);nctx,_,_=clip.encode([''])
  t1=time.perf_counter()
  generator=torch.Generator(device='cpu').manual_seed(a.seed)
  x=torch.randn((1,16,64,64),generator=generator)
  timings=[]
  def run(x,t,**kw):
   st=time.perf_counter()
   with torch.autocast('cpu',dtype=torch.bfloat16):y=model(x,t,**kw)
   timings.append(time.perf_counter()-st)
   if len(timings)==1 or len(timings)%5==0: say(case['id'],'step',len(timings),'/',a.steps,round(sum(timings),3),'seconds')
   return y
  samples=euler_sampler(run,x,ctx,y_null=nctx,num_steps=a.steps,cfg_scale=7.0,guidance_low=.35,guidance_high=1.,path_type=cfg['path_type'],heun=False).float()
  t2=time.perf_counter()
  if not torch.isfinite(samples).all():raise RuntimeError('nonfinite latent')
  with torch.autocast('cpu',dtype=torch.bfloat16):decoded=vae.decode((samples-bias)/scale).sample
  img=((decoded.float()+1)/2).clamp(0,1)
  if not torch.isfinite(img).all():raise RuntimeError('nonfinite image')
  arr=(img[0].permute(1,2,0)*255).round().byte().cpu().numpy()
  assert arr.shape==(512,512,3),arr.shape
  path=out/(case['id']+'.png');tmp=path.with_suffix('.png.tmp')
  Image.fromarray(arr).save(tmp,format='PNG');os.replace(tmp,path)
  t3=time.perf_counter()
  with Image.open(path) as im:im.verify()
  row={**case,'tag':a.tag,'seed':a.seed,'steps':a.steps,'cfg':7.0,'image':str(path.relative_to(ROOT)),'sha256':hashlib.file_digest(path.open('rb'),'sha256').hexdigest(),'bytes':path.stat().st_size,'resolution':[512,512],'encode_seconds':t1-t0,'denoise_seconds':t2-t1,'decode_save_seconds':t3-t2,'total_seconds':t3-t0,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,'step_seconds':timings,'pixel_std':float(arr.std())}
  with rows_path.open('a') as f:f.write(json.dumps(row)+'\n');f.flush();os.fsync(f.fileno())
  say('COMPLETED',case['id'],round(t3-t0,3),'seconds',row['sha256'])
for case in cases:
 if case['id'] in done:continue
 generate(case)
