import os,sys,time,json,pathlib,torch
sys.path.insert(0,"/kaggle/temp/VidDub")
assert torch.cuda.device_count()==2
for i in range(2): print("GPU",i,torch.cuda.get_device_name(i),torch.cuda.get_device_capability(i),flush=True)
torch.backends.cuda.enable_flash_sdp(False);torch.backends.cuda.enable_mem_efficient_sdp(True);torch.backends.cuda.enable_math_sdp(True)
from scripts import infer as runner
runner.import_runtime()
from viddub.full_context import runtime as rt
from viddub.foundation.models import wan_video_dit as attn
from viddub.causal import model as cm
attn.FLASH_ATTN_3_AVAILABLE=False;attn.FLASH_ATTN_2_AVAILABLE=False;attn.SAGE_ATTN_AVAILABLE=False
# Exact, noncausal unmasked attention: only partition independent queries to cap T4 math memory.
import torch.nn.functional as F
sdpa=F.scaled_dot_product_attention
chunks=[0]
def bounded(q,k,v,attn_mask=None,dropout_p=0.0,is_causal=False,**kw):
 if attn_mask is None and dropout_p==0.0 and not is_causal and q.ndim==4 and q.shape[-2]>1024 and k.shape[-2]>4096:
  chunks[0]+=1
  if chunks[0]==1: print("BOUNDED EXACT SDPA",list(q.shape),list(k.shape),"queries=512",flush=True)
  return torch.cat([sdpa(piece,k,v,attn_mask=None,dropout_p=0.0,is_causal=False,**kw) for piece in q.split(512,dim=-2)],dim=-2)
 return sdpa(q,k,v,attn_mask=attn_mask,dropout_p=dropout_p,is_causal=is_causal,**kw)
F.scaled_dot_product_attention=bounded
original=rt.encode_empty_text_context
def empty_on_second(device,torch_dtype=torch.bfloat16):
 print("T5 GPU1 START",flush=True); start=time.monotonic(); out=original(torch.device("cuda:1"),torch_dtype); assert out.device.type=="cpu" and torch.isfinite(out).all();print("T5 GPU1 DONE",list(out.shape),time.monotonic()-start,flush=True);return out
rt.encode_empty_text_context=empty_on_second
w=pathlib.Path("/kaggle/temp/viddub-weights"); print("MODEL LOAD START",flush=True);t=time.monotonic()
model=runner.load_inference_runtime(w/"VidDub-SFT",w,device="cuda:0",sft_steps=48,sft_audio_cfg=2.0);assert model["steps"]==48 and model["audio_cfg"]==2.0
pipe,whisper,adapter,zero=model["models"]
vae=pipe.vae;vae.to(torch.device("cuda:1"))
# The publisher VAE already stages tensors on CPU then transfers to its device.
# Return the full latent/decoded tensor to the requested generator device, unmodified.
def offload_vae(fn):
 def call(videos,device,*args,**kwargs):
  target=torch.device(device)
  with torch.cuda.device(1): result=fn(videos,torch.device("cuda:1"),*args,**kwargs)
  return result.to(target)
 return call
vae.encode=offload_vae(vae.encode);vae.decode=offload_vae(vae.decode)
for i in range(2):
 with torch.cuda.device(i): torch.cuda.empty_cache()
print("VAE GPU1",next(vae.parameters()).device,"DIT GPU0",next(pipe.dit.parameters()).device,flush=True)
print("MODEL LOAD DONE",time.monotonic()-t,"steps",model["steps"],"CFG",model["audio_cfg"],flush=True)

import hashlib,subprocess,threading,traceback,contextlib,zipfile,numpy as np
import inspect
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
old_loop="        for t in pipe.scheduler.timesteps:\n"
new_loop="        start_step, latents = state_begin(x0, vace_context, context, tok, tok_null, latents, pipe.scheduler.timesteps, steps, audio_cfg, seed)\n        for step_index, t in enumerate(pipe.scheduler.timesteps[start_step:], start=start_step):\n"
old_step="            latents = pipe.scheduler.step(pred, t, latents)\n"
new_step=old_step+"            state_save(step_index + 1, latents)\n"
assert source_sample.count(old_loop)==source_sample.count(old_step)==1
source_sample=source_sample.replace(old_loop,new_loop).replace(old_step,new_step)
sample_scope=dict(rt.sample.__globals__,state_begin=state_begin,state_save=state_save)
exec(compile(source_sample,"<pinned-teacher-sample-with-checkpoints>","exec"),sample_scope)
full_inference.sample=sample_scope["sample"]
print("LOSSLESS TEACHER STEP CHECKPOINT HOOK READY",flush=True)
casefile=pathlib.Path(sys.argv[1]);base=casefile.parent;work=pathlib.Path(sys.argv[2]);cases=json.loads(casefile.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def atomic_json(p,x):
 tmp=p.with_suffix(".tmp");tmp.write_text(json.dumps(x,indent=2));tmp.replace(p)
def checkpoint():
 z=work.parent/"viddub-teacher-results.zip";tmp=z.with_suffix(".tmp")
 with zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED) as f:
  for d in sorted(work.glob("D[0-9][0-9]")):
   for p in sorted(d.iterdir()):
    if p.is_file():f.write(p,p.relative_to(work))
  for name in ("run_batch.py","summary.json"):
   p=work/name
   if p.exists():f.write(p,name)
 tmp.replace(z)
class Tee:
 def __init__(self,outer,fp):self.outer=outer;self.fp=fp
 def write(self,s):self.fp.write(s);self.fp.flush();return self.outer.write(s)
 def flush(self):self.fp.flush();self.outer.flush()
def raw(p):
 data=subprocess.check_output(["ffmpeg","-v","error","-i",str(p),"-map","0:v:0","-pix_fmt","rgb24","-f","rawvideo","-"])
 return np.frombuffer(data,np.uint8).reshape(-1,512,512,3)
rows=[]
for c in cases:
 d=work/c["case"];d.mkdir(exist_ok=True);out=d/"output.mp4";rp=d/"receipt.json";cl=d/"case.log"
 if rp.exists() and out.exists():
  rec=json.loads(rp.read_text())
  if rec.get("exit")==0 and rec.get("sha256")==digest(out):rows.append(rec);print("CASE VERIFIED SKIP",c["case"],flush=True);continue
 inp=base/c["source_video"];aud=base/c["audio"];assert digest(inp)==c["video_sha256"] and digest(aud)==c["audio_sha256"]
 if out.exists():out.rename(d/("prior-output-"+str(int(time.time()))+".mp4"))
 for i in range(2):
  with torch.cuda.device(i):torch.cuda.empty_cache();torch.cuda.reset_peak_memory_stats(i)
 started=time.monotonic();samples=[];stop=threading.Event();count0=chunks[0]
 step_state.clear();step_state.update(case=c,path=d/"step-checkpoint.safetensors",start=started,carried=0.0,resumed_from=0,completed_step=0,calls=0)
 for prior in (cl,d/"gpu-samples.jsonl",rp):
  if prior.exists():prior.rename(prior.with_name(prior.stem+"-prior-"+str(time.time_ns())+prior.suffix))
 def watch():
  with (d/"gpu-samples.jsonl").open("w") as f:
   while not stop.is_set():
    try:
     x={"elapsed":time.monotonic()-started,"smi":subprocess.check_output(["nvidia-smi","--query-gpu=index,memory.used,utilization.gpu","--format=csv,noheader,nounits"],text=True).strip()};samples.append(x);f.write(json.dumps(x)+chr(10));f.flush()
    except Exception as e:print("SMI WARNING",str(e),flush=True)
    stop.wait(2)
 thread=threading.Thread(target=watch,daemon=True);thread.start();err=None
 print("CASE START",c["case"],c["scenario"],flush=True)
 try:
  with cl.open("w") as f,contextlib.redirect_stdout(Tee(sys.stdout,f)),contextlib.redirect_stderr(Tee(sys.stderr,f)):
   runner.infer_file(model,str(inp),str(aud),str(out),seed=0)
   for i in range(2):torch.cuda.synchronize(i)
 except Exception as e:err=traceback.format_exc();print("CASE ERROR",c["case"],type(e).__name__,str(e),flush=True);cl.open("a").write(err)
 finally:stop.set();thread.join()
 elapsed=time.monotonic()-started+step_state["carried"];rec={"exit":1 if err else 0,"seconds":elapsed,"case":c,"gpu_samples":samples,"chunked_attention_calls":chunks[0]-count0,"torch_peak_allocated":[torch.cuda.max_memory_allocated(i) for i in range(2)],"torch_peak_reserved":[torch.cuda.max_memory_reserved(i) for i in range(2)],"model":"VidDub-SFT teacher 48 steps CFG2 BF16; T5 and VAE cuda:1, DiT/VACE/Whisper/adapter cuda:0; bounded unmasked queries512; expandable segments","timing_scope":"per-case inference, shared model loaded once","error":err}
 rec["step_checkpoint"]={"next_step":step_state["completed_step"] or step_state["resumed_from"],"resumed_from_step":step_state["resumed_from"],"prior_elapsed_seconds":step_state["carried"],"current_elapsed_seconds":time.monotonic()-started,"path":str(step_state["path"].name)}
 rec["timing_scope"]="case elapsed including previously checkpointed work on resume, excludes separate model loads; restart preprocessing included"
 try:
  if err:raise RuntimeError("inference failed")
  assert rec["step_checkpoint"]["next_step"]==48,"Teacher has not reached all 48 steps"
  rec["sha256"]=digest(out);rec["bytes"]=out.stat().st_size;rec["ffprobe"]=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-show_format","-of","json",str(out)],text=True));v=next(x for x in rec["ffprobe"]["streams"] if x["codec_type"]=="video");assert (v["width"],v["height"],v["nb_read_frames"],v["r_frame_rate"])==(512,512,"81","24/1");assert any(x["codec_type"]=="audio" for x in rec["ffprobe"]["streams"])
  x=raw(inp);y=raw(out);assert x.shape==y.shape==(81,512,512,3);delta=np.abs(x.astype(np.int16)-y.astype(np.int16));rec["pixel_mae"]=float(delta.mean());rec["pixel_changed_gt10_fraction"]=float((delta.max(-1)>10).mean());rec["window_logged"]="window 0:" in cl.read_text();assert rec["window_logged"] or rec["chunked_attention_calls"]>0,"No actual generative window observed"
 except Exception as e:rec["exit"]=1;rec["validation_error"]=str(e)
 atomic_json(rp,rec);rows.append(rec);atomic_json(work/"summary.json",{"completed":sum(x["exit"]==0 for x in rows),"rows":[{"case":x["case"]["case"],"exit":x["exit"],"seconds":x["seconds"],"sha256":x.get("sha256")} for x in rows]});checkpoint()
 print("CASE RESULT",c["case"],rec["exit"],elapsed, rec.get("sha256"),flush=True)
 if rec["exit"]!=0:break
 if os.environ.get("VIDDUB_ONE_CASE")=="1":break
print("TEACHER CASES VERIFIED",sum(x["exit"]==0 for x in rows),"/10",flush=True)
