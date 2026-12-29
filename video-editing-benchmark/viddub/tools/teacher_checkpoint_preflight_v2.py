"""Verify checkpoint mechanics on actual Kaggle torch runtime, not model inference."""
import sys, hashlib, pathlib, tempfile, inspect, json, torch
from safetensors import safe_open
from safetensors.torch import save_file
sys.path.insert(0,'/kaggle/temp/VidDub')
from viddub.foundation.diffusion import flow_match
from viddub.full_context import runtime as rt,inference
assert torch.cuda.device_count()==2 and inference.sample is rt.sample
assert hashlib.sha256(pathlib.Path(flow_match.__file__).read_bytes()).hexdigest()=='32ad0849ce6b5477608f82f041cd778958785c9ecd3c33934d266198fe3dc2c1'
assert hashlib.sha256(pathlib.Path(rt.__file__).read_bytes()).hexdigest()=='da3aca8d20d052db07bcfc1a22698c880308a1a3bc31c1e3a80407607af88dc2'
assert hashlib.sha256(pathlib.Path(inference.__file__).read_bytes()).hexdigest()=='e1d72aaab6920dbf4aaecd5f255f073afbd423c5fc03cf8560b6cf29cb005f07'
s=inspect.getsource(rt.sample)
assert s.count('        for t in pipe.scheduler.timesteps:\n')==s.count('            latents = pipe.scheduler.step(pred, t, latents)\n')==1
for i in range(2):
 device=torch.device(f'cuda:{i}'); initial=torch.randn((1,16,22,8,8),generator=torch.Generator().manual_seed(0)).to(device,torch.bfloat16)
 def evolve(l,start,end):
  sched=flow_match.FlowMatchScheduler('Wan');sched.set_timesteps(48,shift=5.0)
  for t in sched.timesteps[start:end]:
   # Deterministic dummy predictor only; the scheduler and dtype are publisher-native.
   p=l*0.375+0.125;l=sched.step(p,t,l)
  return l
 uninterrupted=evolve(initial.clone(),0,48);partial=evolve(initial.clone(),0,17); cpu=partial.detach().cpu().contiguous(); sha=hashlib.sha256(cpu.view(torch.uint8).numpy().tobytes()).hexdigest()
 with tempfile.TemporaryDirectory() as d:
  p=pathlib.Path(d)/'checkpoint.safetensors';save_file({'latents':cpu},str(p),metadata={'next_step':'17','sha256':sha})
  with safe_open(str(p),framework='pt',device='cpu') as f:
   rec=f.get_tensor('latents');md=f.metadata();assert md=={'next_step':'17','sha256':sha} and torch.equal(rec,cpu)
  assert hashlib.sha256(rec.view(torch.uint8).numpy().tobytes()).hexdigest()==sha
  resumed=evolve(rec.to(device,torch.bfloat16),int(md['next_step']),48);torch.cuda.synchronize(i)
  assert torch.equal(uninterrupted,resumed), 'Dummy publisher scheduler resume not bit exact'
 print('CHECKPOINT PREFLIGHT',i,torch.cuda.get_device_name(i),'BF16 serialized exact; publisher scheduler 17+31==48',sha,flush=True)
print('TEACHER CHECKPOINT PREFLIGHT PASSED; NO MODEL INFERENCE',flush=True)
