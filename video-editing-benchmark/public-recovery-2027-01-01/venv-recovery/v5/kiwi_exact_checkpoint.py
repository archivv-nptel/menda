"""Exact continuation for the pinned Kiwi custom Euler loop.
Checkpoint includes original stochastic conditioning, sigmas/timesteps, latent, RNG.
"""
import os, json, pathlib, time, torch
from offvm_sync import GitHubSync, soft_limit
class SoftExit(Exception): pass
def cpu(x):
    if torch.is_tensor(x):return x.detach().cpu()
    if isinstance(x,list):return [cpu(v) for v in x]
    if isinstance(x,tuple):return tuple(cpu(v) for v in x)
    if x is None or isinstance(x,(str,int,float,bool)):return x
    raise TypeError(type(x).__name__)
def on(x,device):
    if torch.is_tensor(x):return x.to(device)
    if isinstance(x,list):return [on(v,device) for v in x]
    if isinstance(x,tuple):return tuple(on(v,device) for v in x)
    return x
class ExactKiwi:
    def __init__(self,info,device):
        self.info=info; self.device=device;self.case=info['case']
        self.sync=GitHubSync()
        self.local=pathlib.Path('/kaggle/temp/kiwi-checkpoints')/(self.case+'.pt')
        self.local.parent.mkdir(parents=True,exist_ok=True)
        self.remote='kiwi/'+self.case+'/latest-state'
        self.state=None
    def begin(self,latents,context,source,ref,sigmas,timesteps):
        if self.sync.restore(self.remote,self.local):
            x=torch.load(self.local,map_location='cpu',weights_only=True)
            if x['info']!=self.info:raise RuntimeError('exact Kiwi checkpoint settings or input hash mismatch')
            if not torch.equal(x['sigmas'],cpu(sigmas)) or not torch.equal(x['timesteps'],cpu(timesteps)):
                raise RuntimeError('scheduler mismatch')
            if x['latents'].shape!=latents.shape or x['latents'].dtype!=latents.dtype:
                raise RuntimeError('latent shape/dtype mismatch')
            torch.set_rng_state(x['rng_cpu'])
            if len(x['rng_cuda'])!=torch.cuda.device_count():raise RuntimeError('GPU count differs from checkpoint')
            torch.cuda.set_rng_state_all(x['rng_cuda'])
            self.state=x
            return x['next_step'],on(x['latents'],self.device),on(x['context'],self.device),on(x['source'],self.device),on(x['ref'],self.device)
        self.save(0,latents,context,source,ref,sigmas,timesteps,'conditioned')
        return 0,latents,context,source,ref
    def save(self,step,latents,context,source,ref,sigmas,timesteps,phase='denoising'):
        if not torch.isfinite(latents).all():raise RuntimeError('nonfinite latent; not saving corruption')
        x={'info':self.info,'next_step':step,'latents':cpu(latents),'context':cpu(context),'source':cpu(source),'ref':cpu(ref),'sigmas':cpu(sigmas),'timesteps':cpu(timesteps),'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state_all()}
        t=self.local.with_suffix('.tmp');torch.save(x,t);os.replace(t,self.local)
        rec=self.sync.upload(self.remote,self.local)
        self.sync.status('kiwi',self.case,step,self.info['steps'],phase,sha256=rec['sha256'])
        self.state=x
    def after(self,step,latents,context,source,ref,sigmas,timesteps):
        stop=soft_limit()
        if step%5==0 or step==self.info['steps'] or stop:
            self.save(step,latents,context,source,ref,sigmas,timesteps,'soft_exit' if stop else 'denoising')
        if stop:raise SoftExit('verified checkpoint uploaded before 34-minute soft limit')
