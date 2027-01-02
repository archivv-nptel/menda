"""Bounded controller for one interactive GPU window.
Worker checkpoints are published before soft exit; controller reports actual code.
"""
import os,time,json,subprocess,pathlib,re
from offvm_sync import GitHubSync
def hardware():
 return subprocess.check_output(['nvidia-smi','--query-gpu=index,name,memory.total,memory.used,utilization.gpu','--format=csv,noheader,nounits'],text=True).splitlines()
def run(cmd,model,case,logpath):
 from IPython.display import clear_output
 start=float(os.environ.setdefault('BENCH_SESSION_T0',str(time.monotonic())))
 gpu=hardware()
 if len(gpu)!=2 or not all('Tesla T4' in x for x in gpu):raise RuntimeError('two T4 GPUs required')
 sync=GitHubSync()
 # Real write/read preflight before model startup; no token sent to stdout.
 probe={'utc_epoch':time.time(),'model':model,'case':case,'scope':'Kaggle benchmark only'}
 raw=json.dumps(probe,sort_keys=True).encode()
 sync.put('status/preflight.json',raw)
 if sync.get('status/preflight.json')!=raw:raise RuntimeError('off-VM preflight round-trip mismatch')
 env={**os.environ,'TQDM_DISABLE':'1','HF_HUB_DISABLE_PROGRESS_BARS':'1','PYTHONUNBUFFERED':'1','PYTORCH_CUDA_ALLOC_CONF':'expandable_segments:True'}
 path=pathlib.Path(logpath);path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('ab') as f:
  p=subprocess.Popen(cmd,stdout=f,stderr=subprocess.STDOUT,env=env)
  while p.poll() is None:
   payload={'model':model,'case':case,'elapsed_s':round(time.monotonic()-start,1),'gpus':hardware(),'phase':'worker running; per-case checkpoint status authoritative','updated_epoch':time.time()}
   try:
    sync.put(f'status/controller/{model}-{case}.json',json.dumps(payload,sort_keys=True).encode())
    phase='off-VM telemetry saved'
   except RuntimeError as exc:
    phase='telemetry failed; worker checkpoint remains authoritative'
   clear_output(wait=True)
   print(f'{model}/{case} {payload["elapsed_s"]:.0f}s; {phase}',flush=True)
   print(' | '.join(payload['gpus']),flush=True)
   # Do not kill a running checkpoint transaction. Worker tests soft_limit after each exact step.
   try:p.wait(timeout=60)
   except subprocess.TimeoutExpired:pass
 status={'model':model,'case':case,'elapsed_s':round(time.monotonic()-start,1),'returncode':p.returncode}
 sync.upload(f'diagnostics/{model}/{case}/full.log',path)
 sync.put(f'status/controller/{model}-{case}.json',json.dumps(status).encode())
 if p.returncode==75:
  print('Worker stopped at a durably uploaded checkpoint; no new completion claimed.')
  return 'checkpointed'
 if p.returncode!=0:raise RuntimeError(f'exact worker exit {p.returncode}; diagnostic uploaded')
 print('Worker returned success; verify case receipts before counting.')
 return 'worker_success'
def install_result_sync(runner):
 original=runner.result;sync=GitHubSync()
 def result(stage,cid,path,started,fields):
  record=original(stage,cid,path,started,fields)
  p=pathlib.Path(path)
  rec=sync.upload(f'{stage}/{cid}/output.mp4',p)
  if rec['sha256']!=record['sha256']:raise RuntimeError('output upload digest mismatch')
  receipt=runner.OUT/stage/cid/'receipt.json'
  sync.put(f'{stage}/{cid}/receipt.json',receipt.read_bytes())
  sync.status(stage,cid,record.get('steps',0),record.get('steps',0),'complete',sha256=record['sha256'])
  return record
 runner.result=result
