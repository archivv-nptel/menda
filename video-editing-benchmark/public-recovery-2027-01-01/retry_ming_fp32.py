"""Run only after pinned exact recovery returns; skip completed case."""
import hashlib,json,os,pathlib,shutil,subprocess,time
from pathlib import Path
B=Path('/kaggle/working/ming_tiny_benchmark'); HERE=Path(__file__).resolve().parent
PY=Path('/tmp/ming-tiny-env/bin/python')
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for v in iter(lambda:f.read(8*1024*1024),b''):h.update(v)
 return h.hexdigest()
def save(o,p):
 t=p.with_suffix('.tmp');t.write_text(json.dumps(o,indent=2));os.replace(t,p)
rows=json.loads((B/'results.json').read_text());good=[r for r in rows if r['status']=='ok']
assert all(sha(B/r['file'])==r['sha256'] for r in good)
last=next(r for r in rows if r['id']=='10-long-horror-explainer')
if len(good)==22:
 print('MING_ALREADY_VERIFIED_22');raise SystemExit(0)
assert len(good)==21 and last['status']=='error' and PY.is_file()
record=json.loads((B/'checkpoint-receipt.json').read_text())
root=Path('/tmp/ming_tiny_weights')
assert len(record['files'])==67
for item in record['files']:
 p=root/item['path'];assert p.is_file() and p.stat().st_size==item['bytes'] and sha(p)==item['sha256'],item['path']
source=B/'run_benchmark_device_guard.py'
assert sha(source)=='0f480acb342dce658ba04f8892d9b82133bf56f98187a2134f0aa513a4461657'
shutil.copyfile(B/'results.json',B/'results-pre-fp32.json')
code=source.read_text()
for old,new in [
 ('import torch\n','import torch\ntorch.backends.cuda.enable_flash_sdp(False)\n'),
 ('/kaggle/working/ming-tiny-source','/tmp/ming-tiny-source'),
 ('/kaggle/working/ming_tiny_weights','/tmp/ming_tiny_weights'),
 ('from reference_kda_device_guard import reference_kda','from reference_kda_fp32 import reference_kda'),
 ('log_every_n_steps=10','log_every_n_steps=50'),
 ('official FLA FP32 recurrence and original FLA L2-normalization with explicit CUDA device context and finite-value guards; native BF16 fused chunk failed on T4','FP32 KDA inputs, normalization, gate and recurrent state; autocast disabled; BF16 model weights and output boundary; flash SDP disabled')]:
 assert code.count(old)==1,old; code=code.replace(old,new)
compile(code,'run_final_fp32.py','exec')
shutil.copyfile(HERE/'reference_kda_fp32.py',B/'reference_kda_fp32.py')
script=B/'run_final_fp32.py';script.write_text(code)
log=Path('/tmp/ming-final-fp32.log')
env={**os.environ,'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1','HF_DATASETS_OFFLINE':'1','BAILING_KDA_FUSED_RECURRENT':'0','PYTHONUNBUFFERED':'1'}
pre=B/'preflight_ming_fp32.py';shutil.copyfile(HERE/pre.name,pre)
with log.open('wb') as f:
 subprocess.run([PY,'-u',pre],env=env,stdout=f,stderr=subprocess.STDOUT,check=True,timeout=900)
 p=subprocess.run([PY,'-u',script],env=env,stdout=f,stderr=subprocess.STDOUT,timeout=21600)

shutil.copyfile(log,B/'ming-final-fp32.log')
after=json.loads((B/'results.json').read_text());new=next(r for r in after if r['id']==last['id'])
assert all(r in after and sha(B/r['file'])==r['sha256'] for r in good)
save({'returncode':p.returncode,'case':new,'verified_ok_count':sum(r['status']=='ok' for r in after)},B/'ming-final-fp32-status.json')
assert p.returncode==0 and new['status']=='ok' and sha(B/new['file'])==new['sha256'],'Exact FP32 retry did not produce verified WAV'
print('MING_VERIFIED_22',new['sha256'],new['duration_s'])
