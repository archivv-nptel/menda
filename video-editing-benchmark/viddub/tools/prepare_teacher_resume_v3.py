"""Prepare exact publisher SFT loop with lossless step-state checkpointing (no inference)."""
import hashlib, pathlib, sys
P=pathlib.Path(sys.argv[1]); output=pathlib.Path(sys.argv[2]); source=P.read_text()
assert hashlib.sha256(P.read_bytes()).hexdigest()=='da2aefea8db0634a59018391ef114eab0efcc7d6d1fd7afe146b0c86085aacbb'
required='import hashlib,subprocess,threading,traceback,contextlib,zipfile,numpy as np\n';assert source.count(required)==1
injection='''import inspect
from safetensors import safe_open
from safetensors.torch import save_file, load_file
from viddub.full_context import inference as full_inference
from viddub.foundation.diffusion import flow_match
assert hashlib.sha256(pathlib.Path(rt.__file__).read_bytes()).hexdigest()=="da3aca8d20d052db07bcfc1a22698c880308a1a3bc31c1e3a80407607af88dc2"
assert hashlib.sha256(pathlib.Path(flow_match.__file__).read_bytes()).hexdigest()=="32ad0849ce6b5477608f82f041cd778958785c9ecd3c33934d266198fe3dc2c1"
assert hashlib.sha256(pathlib.Path(full_inference.__file__).read_bytes()).hexdigest()=="e1d72aaab6920dbf4aaecd5f255f073afbd423c5fc03cf8560b6cf29cb005f07"
assert full_inference.sample is rt.sample and model["sample_fn"] is None
assert hashlib.sha256(pathlib.Path("/kaggle/working/viddub-weight-verification.json").read_bytes()).hexdigest()=="5e41192ab3cc1dd9c45bd7775c5ffa5455ce6afb10a898afa2a8747676330db4"
step_state={}
def tensor_identity(x):
 x=x.detach().cpu().contiguous()
 return {"shape":list(x.shape),"dtype":str(x.dtype),"sha256":hashlib.sha256(x.view(torch.uint8).numpy().tobytes()).hexdigest()}
def state_begin(x0,vace_context,context,tok,tok_null,latents,timesteps,steps,audio_cfg,seed):
 assert steps==48 and audio_cfg==2.0 and seed==0 and len(timesteps)==48
 assert step_state["calls"]==0,"Only one 81-frame publisher clip per case is supported"
 step_state["calls"]+=1
 identity={"case":step_state["case"]["case"],"source":step_state["case"]["video_sha256"],"audio":step_state["case"]["audio_sha256"],"steps":steps,"cfg":audio_cfg,"seed":seed,"runtime":hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),"weights_receipt":hashlib.sha256(pathlib.Path("/kaggle/working/viddub-weight-verification.json").read_bytes()).hexdigest(),"torch":str(torch.__version__),"cuda":str(torch.version.cuda),"devices":[torch.cuda.get_device_name(i) for i in range(2)],"tensors":{name:tensor_identity(x) for name,x in (("x0",x0),("vace",vace_context),("context",context),("tok",tok),("tok_null",tok_null),("initial",latents),("timesteps",timesteps))}}
 key=hashlib.sha256(json.dumps(identity,sort_keys=True,separators=(",",":")).encode()).hexdigest();step_state["key"]=key
 if not step_state["path"].exists():return 0,latents
 with safe_open(str(step_state["path"]),framework="pt",device="cpu") as f:
  md=f.metadata();assert set(f.keys())=={"latents"};saved=f.get_tensor("latents")
 assert md["identity"]==key,"Checkpoint conditioning/runtime differs; refusing to resume"
 assert json.loads(md["tensor"])==tensor_identity(saved),"Checkpoint tensor hash mismatch"
 index=int(md["next_step"]);assert 1<=index<=48 and saved.shape==latents.shape and saved.dtype==latents.dtype
 step_state["carried"]=float(md["cumulative_case_seconds"]);assert step_state["carried"]>=0 and np.isfinite(step_state["carried"])
 step_state["resumed_from"]=index
 print("TEACHER EXACT RESUME",step_state["case"]["case"],index,"/48",md["tensor"],"prior elapsed",step_state["carried"],flush=True)
 return index,saved.to(latents.device,latents.dtype)
def state_save(index,latents):
 assert 1<=index<=48
 torch.cuda.synchronize(latents.device);tensor=latents.detach().cpu().contiguous();check=tensor_identity(tensor)
 elapsed=step_state["carried"]+time.monotonic()-step_state["start"]
 metadata={"identity":step_state["key"],"next_step":str(index),"tensor":json.dumps(check,sort_keys=True),"cumulative_case_seconds":repr(elapsed)}
 path=step_state["path"];tmp=path.with_suffix(".safetensors.tmp")
 save_file({"latents":tensor},str(tmp),metadata=metadata)
 with safe_open(str(tmp),framework="pt",device="cpu") as f:
  assert f.metadata()==metadata and tensor_identity(f.get_tensor("latents"))==check
 tmp.replace(path);step_state["completed_step"]=index
 print("TEACHER STEP VERIFIED",step_state["case"]["case"],index,"/48",round(elapsed,3),check["sha256"],flush=True)
source_sample=inspect.getsource(rt.sample)
old_loop="        for t in pipe.scheduler.timesteps:\\n"
new_loop="        start_step, latents = state_begin(x0, vace_context, context, tok, tok_null, latents, pipe.scheduler.timesteps, steps, audio_cfg, seed)\\n        for step_index, t in enumerate(pipe.scheduler.timesteps[start_step:], start=start_step):\\n"
old_step="            latents = pipe.scheduler.step(pred, t, latents)\\n"
new_step=old_step+"            state_save(step_index + 1, latents)\\n"
assert source_sample.count(old_loop)==source_sample.count(old_step)==1
source_sample=source_sample.replace(old_loop,new_loop).replace(old_step,new_step)
sample_scope=dict(rt.sample.__globals__,state_begin=state_begin,state_save=state_save)
exec(compile(source_sample,"<pinned-teacher-sample-with-checkpoints>","exec"),sample_scope)
full_inference.sample=sample_scope["sample"]
print("LOSSLESS TEACHER STEP CHECKPOINT HOOK READY",flush=True)
'''
source=source.replace(required,required+injection)
old=' started=time.monotonic();samples=[];stop=threading.Event();count0=chunks[0]\n'; assert source.count(old)==1
source=source.replace(old,old+' step_state.clear();step_state.update(case=c,path=d/"step-checkpoint.safetensors",start=started,carried=0.0,resumed_from=0,completed_step=0,calls=0)\n for prior in (cl,d/"gpu-samples.jsonl",rp):\n  if prior.exists():prior.rename(prior.with_name(prior.stem+"-prior-"+str(time.time_ns())+prior.suffix))\n')
old=' elapsed=time.monotonic()-started;rec=';assert source.count(old)==1
source=source.replace(old,' elapsed=time.monotonic()-started+step_state["carried"];rec=')
old=' try:\n  if err:raise RuntimeError("inference failed")\n';assert source.count(old)==1
source=source.replace(old,' rec["step_checkpoint"]={"next_step":step_state["completed_step"] or step_state["resumed_from"],"resumed_from_step":step_state["resumed_from"],"prior_elapsed_seconds":step_state["carried"],"current_elapsed_seconds":time.monotonic()-started,"path":str(step_state["path"].name)}\n rec["timing_scope"]="case elapsed including previously checkpointed work on resume, excludes separate model loads; restart preprocessing included"\n'+old+'  assert rec["step_checkpoint"]["next_step"]==48,"Teacher has not reached all 48 steps"\n')
compile(source,str(output),'exec');output.write_text(source);print(hashlib.sha256(output.read_bytes()).hexdigest())
