import sys,os,json,time,hashlib,resource,gc,argparse,math
from pathlib import Path
import torch,numpy as np
from PIL import Image
from tokenizers import Tokenizer
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'source'))
from models.autoencoder import FluxVAE
from models.joint_mmdit import JointMMDiT_models
from models.text_vae import ColaTextVAE
from samplers_joint import t2i_sample
p=argparse.ArgumentParser();p.add_argument('--checkpoint',default='weights/joint-sft-bf16.pt');p.add_argument('--vae',default='weights/e2e-joint-gan-l2-330k.pt');p.add_argument('--tag',default='joint-sft');p.add_argument('--steps',type=int,default=50);p.add_argument('--limit',type=int,default=50);p.add_argument('--seed',type=int,default=42);p.add_argument('--threads',type=int,default=8);a=p.parse_args()
torch.set_num_threads(a.threads);torch.set_num_interop_threads(1)
load_start=time.perf_counter()
ck=torch.load(R/a.checkpoint,map_location='cpu',mmap=True,weights_only=True);cfg=ck['args'];assert cfg['cond_dropout']>0
with torch.device('meta'):
 text=ColaTextVAE(config_path=str(R/'weights/cola/config'),train_trunk=False)
 model=JointMMDiT_models[cfg['model']](input_size=cfg['resolution']//8,image_channels=16,text_channels=text.latent_dim,text_block_size=cfg['text_block_size'],max_text_tokens=cfg['max_text_tokens'],path_type=cfg['path_type'],z_dims=cfg.get('z_dims') or (),encoder_depth=cfg['encoder_depth'])
print('text',text.load_state_dict(ck['text_vae'],strict=True,assign=True),'prior',model.load_state_dict(ck['ema'],strict=True,assign=True),flush=True)
text.eval().requires_grad_(False);model.eval().requires_grad_(False);del ck;gc.collect()
vae=FluxVAE(pretrained_path=None);vs=torch.load(R/a.vae,map_location='cpu',weights_only=True);vs=vs['vae'] if 'vae' in vs else vs
print('image VAE',vae.load_state_dict(vs,strict=True),flush=True);del vs;vae.eval().requires_grad_(False)
tok=Tokenizer.from_file(str(R/'weights/cola/tokenizer.json'))
out=R/'results'/a.tag;out.mkdir(parents=True,exist_ok=True)
meta=dict(tag=a.tag,checkpoint=a.checkpoint,vae=a.vae,steps=a.steps,cfg=4.0,sampler='Euler t2i_sample',seed=a.seed,precision='BF16 prior/text VAE and CPU autocast; FP32 image VAE weights',resolution=512,device='CPU',torch=torch.__version__,threads=a.threads,load_seconds=time.perf_counter()-load_start,prior_params=sum(p.numel() for p in model.parameters()),prior_buffers=sum(b.numel() for b in model.buffers()),text_vae_params=sum(p.numel() for p in text.parameters()),vae_params=sum(p.numel() for p in vae.parameters()))
(out/'model.json').write_text(json.dumps(meta,indent=2));print('READY',meta,flush=True)
rp=out/'results.jsonl';done={json.loads(l)['id'] for l in rp.read_text().splitlines()} if rp.exists() else set()
@torch.inference_mode()
def generate(c):
 t0=time.perf_counter()
 ids=tok.encode(c['prompt']).ids[:cfg['max_text_tokens']-1]+[100257];bs=cfg['text_block_size'];ids += [100257]*((-len(ids))%bs)
 with torch.autocast('cpu',dtype=torch.bfloat16):
  posterior,shape=text.encode([torch.tensor(ids,dtype=torch.long)])
  ztxt=posterior.mode().float().reshape(1,len(ids),text.latent_dim)
 valid=torch.ones((1,len(ids)),dtype=torch.bool)
 t1=time.perf_counter()
 noise=torch.randn((1,16,64,64),generator=torch.Generator().manual_seed(a.seed))
 times=[];orig=model.denoise
 def denoise(*args,**kwargs):
  start=time.perf_counter();r=orig(*args,**kwargs);times.append(time.perf_counter()-start)
  if len(times)==1 or len(times)%5==0:print(c['id'],len(times),round(sum(times),2),flush=True)
  return r
 model.denoise=denoise
 with torch.autocast('cpu',dtype=torch.bfloat16):
  z=t2i_sample(model,ztxt,valid,num_steps=a.steps,cfg_scale=4.0,heun=False,x_init=noise)
 model.denoise=orig;t2=time.perf_counter();assert torch.isfinite(z).all()
 with torch.autocast('cpu',dtype=torch.bfloat16):im=vae.decode(z.to(torch.bfloat16)).sample
 arr=(((im.float()+1)/2).clamp(0,1)[0].permute(1,2,0)*255).round().byte().cpu().numpy();assert arr.shape==(512,512,3)
 fp=out/(c['id']+'.png');Image.fromarray(arr).save(fp);t3=time.perf_counter()
 with Image.open(fp) as i:i.verify()
 row={**c,'tag':a.tag,'seed':a.seed,'steps':a.steps,'cfg':4.0,'image':str(fp.relative_to(R)),'sha256':hashlib.file_digest(fp.open('rb'),'sha256').hexdigest(),'bytes':fp.stat().st_size,'resolution':[512,512],'encode_seconds':t1-t0,'denoise_seconds':t2-t1,'decode_save_seconds':t3-t2,'total_seconds':t3-t0,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,'step_seconds':times}
 with rp.open('a') as f:f.write(json.dumps(row)+'\n');f.flush();os.fsync(f.fileno())
 print('COMPLETED',c['id'],row['total_seconds'],flush=True)
for c in json.loads((R/'prompts.json').read_text())[:a.limit]:
 if c['id'] not in done:generate(c)
