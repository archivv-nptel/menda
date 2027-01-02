"""Pinned GRN Stage-LoRA single-scale bit-refinement state.
The publisher uses full streams, not a KV-cache recurrence. Capture sampled bits,
initial noise, mixed bits, next_pt, global RNG and fixed conditioning.
"""
import os,pathlib,torch,random
from offvm_sync import GitHubSync,soft_limit
from kiwi_exact_checkpoint import SoftExit
from dream_exact_checkpoint import convert
class ExactGRN:
 def __init__(self,info,device,model):
  self.info=info;self.device=device;self.model=model;self.sync=GitHubSync()
  self.base='grn/'+info['case'];self.root=pathlib.Path('/kaggle/temp/grn-checkpoints')/info['case']
  self.root.mkdir(parents=True,exist_ok=True)
 def put(self,key,state):
  p=self.root/(key+'.pt');q=p.with_suffix('.tmp');torch.save(state,q);os.replace(q,p)
  return self.sync.upload(self.base+'/'+key,p)
 def read(self,key):
  p=self.root/(key+'.pt')
  if self.sync.restore(self.base+'/'+key,p) is None:return None
  state=torch.load(p,map_location='cpu',weights_only=True)
  if state['info']!=self.info:raise RuntimeError('GRN checkpoint settings mismatch')
  return state
 def begin(self,initial_noise,mixed,next_pt,prefix,rope_caches):
  state=self.read('latest-state')
  if state is not None:
   cond=self.read('conditioning')
   if cond is None:raise RuntimeError('GRN conditioning absent')
   self.model._stage_lora_source_residuals=convert(cond['source_residuals'],self.device)
   torch.set_rng_state(state['rng_cpu'])
   if len(state['rng_cuda'])!=torch.cuda.device_count():raise RuntimeError('GRN GPU count mismatch')
   torch.cuda.set_rng_state_all(state['rng_cuda']);random.setstate(state['rng_python'])
   return state['next_step'],convert(state['initial_noise'],self.device),convert(state['mixed'],self.device),state['next_pt'],convert(state['sampled'],self.device),state['finished'],convert(cond['prefix'],self.device),convert(cond['rope_caches'],self.device)
  self.put('conditioning',{'info':self.info,'prefix':convert(prefix),'rope_caches':convert(rope_caches),'source_residuals':convert(self.model._stage_lora_source_residuals)})
  self.save(0,initial_noise,mixed,next_pt,None,False,'conditioned')
  return 0,initial_noise,mixed,next_pt,None,False,prefix,rope_caches
 def save(self,step,initial_noise,mixed,next_pt,sampled,finished,phase):
  state={'info':self.info,'next_step':step,'initial_noise':convert(initial_noise),'mixed':convert(mixed),'next_pt':next_pt,'sampled':convert(sampled),'finished':finished,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state_all(),'rng_python':random.getstate()}
  r=self.put('latest-state',state)
  self.sync.status('grn',self.info['case'],step,self.info['steps'],phase,sha256=r['sha256'])
 def after(self,step,initial_noise,mixed,next_pt,sampled,finished):
  stop=soft_limit()
  if step%5==0 or finished or stop:self.save(step,initial_noise,mixed,next_pt,sampled,finished,'soft_exit' if stop else 'refinement')
  if stop:raise SoftExit('GRN continuation durably saved')
