"""Exact state for pinned FlowUniPCMultistepScheduler (solver_p=None)."""
import json, os, pathlib, random, torch
from offvm_sync import GitHubSync, soft_limit
from kiwi_exact_checkpoint import SoftExit
FIELDS=('model_outputs','timestep_list','lower_order_nums','last_sample','_step_index','_begin_index','this_order')
def convert(x,device=None):
 if torch.is_tensor(x):return x.detach().cpu() if device is None else x.to(device)
 if isinstance(x,dict):return {k:convert(v,device) for k,v in x.items()}
 if isinstance(x,list):return [convert(v,device) for v in x]
 if isinstance(x,tuple):return tuple(convert(v,device) for v in x)
 if x is None or isinstance(x,(str,int,float,bool)):return x
 raise TypeError(type(x).__name__)
class ExactDream:
 def __init__(self,info,device,scheduler,seed_g):
  self.info=info;self.device=device;self.scheduler=scheduler;self.generator=seed_g
  if scheduler.solver_p is not None:raise RuntimeError('unsupported non-default predictor scheduler')
  self.sync=GitHubSync()
  self.path=pathlib.Path('/kaggle/temp/dream-checkpoints')/(info['case']+'.pt')
  self.path.parent.mkdir(parents=True,exist_ok=True)
  self.remote='dream/'+info['case']+'/latest-state'
 def begin(self,latents,arg_tiv,arg_tv):
  if self.sync.restore(self.remote,self.path):
   s=torch.load(self.path,map_location='cpu',weights_only=True)
   if s['info']!=self.info:raise RuntimeError('Dream checkpoint metadata mismatch')
   if not torch.equal(s['sigmas'],self.scheduler.sigmas.cpu()) or not torch.equal(s['timesteps'],self.scheduler.timesteps.cpu()):raise RuntimeError('Dream scheduler schedule differs')
   for k,v in s['scheduler'].items():setattr(self.scheduler,k,convert(v,self.device))
   self.generator.set_state(s['seed_generator'])
   torch.set_rng_state(s['rng_cpu'])
   if len(s['rng_cuda'])!=torch.cuda.device_count():raise RuntimeError('Dream logical GPU count mismatch')
   torch.cuda.set_rng_state_all(s['rng_cuda']);random.setstate(s['rng_python'])
   return s['next_step'],convert(s['latents'],self.device),convert(s['arg_tiv'],self.device),convert(s['arg_tv'],self.device)
  self.save(0,latents,arg_tiv,arg_tv,'conditioned')
  return 0,latents,arg_tiv,arg_tv
 def save(self,step,latents,arg_tiv,arg_tv,phase):
  if not all(torch.isfinite(x).all() for x in latents):raise RuntimeError('Dream nonfinite latent')
  scheduler={k:convert(getattr(self.scheduler,k,None)) for k in FIELDS}
  x={'info':self.info,'next_step':step,'latents':convert(latents),'arg_tiv':convert(arg_tiv),'arg_tv':convert(arg_tv),'scheduler':scheduler,'sigmas':self.scheduler.sigmas.cpu(),'timesteps':self.scheduler.timesteps.cpu(),'seed_generator':self.generator.get_state().cpu(),'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state_all(),'rng_python':random.getstate()}
  t=self.path.with_suffix('.tmp');torch.save(x,t);os.replace(t,self.path)
  r=self.sync.upload(self.remote,self.path)
  self.sync.status('dream',self.info['case'],step,self.info['steps'],phase,sha256=r['sha256'])
 def after(self,step,latents,arg_tiv,arg_tv):
  stop=soft_limit()
  if step%5==0 or step==self.info['steps'] or stop:self.save(step,latents,arg_tiv,arg_tv,'soft_exit' if stop else 'denoising')
  if stop:raise SoftExit('Dream continuation durably saved')
