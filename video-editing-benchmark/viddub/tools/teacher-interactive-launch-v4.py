# Execute exactly one missing 48-step teacher case after verified student 10/10.
import pathlib,os,subprocess,json,time,hashlib,urllib.request
student=pathlib.Path('/kaggle/working/viddub-student');ss=json.loads((student/'summary.json').read_text());assert ss['completed']==10 and len(ss['rows'])==10
for row in ss['rows']:
 assert row['exit']==0 and hashlib.sha256((student/row['case']/'output.mp4').read_bytes()).hexdigest()==row['sha256']
work=pathlib.Path('/kaggle/working/viddub-teacher');work.mkdir(exist_ok=True)
root='https://raw.githubusercontent.com/archivv-nptel/menda/ae44a4864ee5c60d67e35614376fdaceb37cfefa/video-editing-benchmark/viddub/tools/'
for remote,local,expected in [('teacher_runner_checkpointed.py','run_batch-before-source-hash-fix.py','369e194b2396c0ca78c36cc37d80ba365ecd4daf87786be1ac28e4a666eaab1c'),('teacher_checkpoint_preflight.py','checkpoint_preflight.py','31eb75448b4c95f4b9a4ea051dea89c627bbade2ab875a41153efe9c7b7ab4e1')]:
 dst=work/local
 if not dst.exists():
  with urllib.request.urlopen(root+remote,timeout=30) as response: data=response.read()
  assert hashlib.sha256(data).hexdigest()==expected
  tmp=dst.with_suffix('.tmp');tmp.write_bytes(data);tmp.replace(dst)
 assert hashlib.sha256(dst.read_bytes()).hexdigest()==expected
 compile(dst.read_text(),str(dst),'exec')
# Correct the same verified hash typo in the model runner; no model math or settings changed.
original=work/'run_batch-before-source-hash-fix.py';src=original.read_bytes();assert hashlib.sha256(src).hexdigest()=='369e194b2396c0ca78c36cc37d80ba365ecd4daf87786be1ac28e4a666eaab1c'
a=b'32ad0849ce6b5477608f82f041cd778785c9ecd3c33934d266198fe3dc2c1';b=b'32ad0849ce6b5477608f82f041cd778958785c9ecd3c33934d266198fe3dc2c1';assert src.count(a)==1
v3=src.replace(a,b);assert hashlib.sha256(v3).hexdigest()=='23f0f346f573fe2898cf64240d0f3a137c1c3c24efe927d6412fd08e3b41707d'
old_scope=b'sample_scope=dict(rt.sample.__globals__,state_begin=state_begin,state_save=state_save)';new_scope=b'sample_scope=dict(vars(rt),state_begin=state_begin,state_save=state_save)';assert v3.count(old_scope)==1
corrected=v3.replace(old_scope,new_scope);assert hashlib.sha256(corrected).hexdigest()=='26cb9cc2fa01f984eea5ca9911f4df29510c63ef1be421974e3a5e4f3224f277'
p=work/'run_batch.py'
if p.exists():assert hashlib.sha256(p.read_bytes()).hexdigest() in ('369e194b2396c0ca78c36cc37d80ba365ecd4daf87786be1ac28e4a666eaab1c','23f0f346f573fe2898cf64240d0f3a137c1c3c24efe927d6412fd08e3b41707d','26cb9cc2fa01f984eea5ca9911f4df29510c63ef1be421974e3a5e4f3224f277')
if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()=='23f0f346f573fe2898cf64240d0f3a137c1c3c24efe927d6412fd08e3b41707d':
 prior=work/'run_batch-v3-namespace-failure.py'
 if not prior.exists():prior.write_bytes(p.read_bytes())
if not p.exists() or p.read_bytes()!=corrected:
 tmp=p.with_suffix('.tmp');tmp.write_bytes(corrected);tmp.replace(p)
assert p.read_bytes()==corrected;compile(corrected,str(p),'exec')
# Correct only the transcribed publisher flow_match SHA; preserve original failed preflight and log.
old=work/'checkpoint_preflight.py';src=old.read_bytes();assert hashlib.sha256(src).hexdigest()=='31eb75448b4c95f4b9a4ea051dea89c627bbade2ab875a41153efe9c7b7ab4e1'
a=b'32ad0849ce6b5477608f82f041cd778785c9ecd3c33934d266198fe3dc2c1';b=b'32ad0849ce6b5477608f82f041cd778958785c9ecd3c33934d266198fe3dc2c1';assert src.count(a)==1
fixed=src.replace(a,b);assert hashlib.sha256(fixed).hexdigest()=='717d4613bdc7e5600863425f38b7ce1ed35a11dc6520fa1b0f05a20b183e6c2e'
p=work/'checkpoint_preflight_v2.py'
if not p.exists():p.write_bytes(fixed)
assert p.read_bytes()==fixed;compile(fixed,str(p),'exec')
casefile=next(pathlib.Path('/kaggle/input').rglob('cases.json'));env=dict(os.environ,MPLBACKEND='Agg',HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_IMPLICIT_TOKEN='1',PYTHONUNBUFFERED='1',OMP_NUM_THREADS='4',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True',VIDDUB_ONE_CASE='1')
py='/kaggle/temp/viddub-env/bin/python';preflight=work/'checkpoint_preflight-v2.log'
if not preflight.exists() or 'TEACHER CHECKPOINT PREFLIGHT PASSED; NO MODEL INFERENCE' not in preflight.read_text():
 with preflight.open('w') as log:
  proc=subprocess.Popen([py,'-u',str(work/'checkpoint_preflight_v2.py')],cwd='/kaggle/temp/VidDub',env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
  for line in proc.stdout:log.write(line);log.flush();print(line,end='',flush=True)
  assert proc.wait()==0
else:print('Verified existing teacher checkpoint mechanics preflight. No model inference in preflight.',flush=True)
assert 'TEACHER CHECKPOINT PREFLIGHT PASSED; NO MODEL INFERENCE' in preflight.read_text()
# Validate decorated sampler source compiles with its real module globals BEFORE model loading.
probe="""import sys,inspect;sys.path.insert(0,'/kaggle/temp/VidDub');from viddub.full_context import runtime as rt; assert 'torch' in vars(rt);scope=dict(vars(rt),state_begin=lambda *a:None,state_save=lambda *a:None);src=inspect.getsource(rt.sample);exec(compile(src,'<verified-decorated-publisher-sample>','exec'),scope);assert callable(scope['sample']);print('TEACHER SAMPLER NAMESPACE PREFLIGHT PASSED; NO MODEL INFERENCE',flush=True)"""
with (work/'sampler_namespace_preflight.log').open('w') as log:
 proc=subprocess.Popen([py,'-u','-c',probe],cwd='/kaggle/temp/VidDub',env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
 for line in proc.stdout:log.write(line);log.flush();print(line,end='',flush=True)
 assert proc.wait()==0
logpath=work/('teacher-batch-'+str(int(time.time()))+'.log')
with logpath.open('w') as log:
 proc=subprocess.Popen([py,'-u',str(work/'run_batch.py'),str(casefile),str(work)],cwd='/kaggle/temp/VidDub',env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
 for line in proc.stdout:log.write(line);log.flush();print(line,end='',flush=True)
 rc=proc.wait();print('TEACHER SINGLE CASE BATCH EXIT',rc,flush=True);assert rc==0
assert (work.parent/'viddub-teacher-results.zip').exists();print('TEACHER CHECKPOINT READY',str(work.parent/'viddub-teacher-results.zip'),flush=True)
