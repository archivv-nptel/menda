import json, pathlib, hashlib, os, requests, concurrent.futures, sys
from urllib.parse import urlsplit,urljoin
from pathlib import Path
tag=sys.argv[1]
models=json.loads(Path('sefi-release-meta.json').read_text())
m=next(x for x in models if x['repo'].lower().endswith(tag.lower()))
dest=Path('sefi-'+tag.lower()); dest.mkdir(exist_ok=True)
token=os.environ['HF_TOKEN'].strip()  # Provide your own authorized HF read token at runtime.
files=[f for f in m['files'] if f['path'].startswith(('Qwen3-VL-2B-Instruct/','transformer/','vae/','scheduler/')) and not f['path'].endswith(('.gitattributes','README.md')) or f['path'] in ('README.md','model_index.json','sefi_config.yaml')]
def download(f):
 p=dest/f['path']; p.parent.mkdir(exist_ok=True,parents=True)
 def verified(p):
  return p.is_file() and p.stat().st_size==f['bytes'] and (not f['sha256'] or hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==f['sha256'])
 if verified(p): print('EXISTING',f['path'],f['bytes'],flush=True);return
 shared=Path('sefi-1b-base')/f['path']
 if p!=shared and f['sha256'] and verified(shared):
  os.link(shared,p); print('SHARED SHA VERIFIED',f['path'],flush=True); return
 try:
  url=f"https://huggingface.co/{m['repo']}/resolve/{m['revision']}/{f['path']}"
  # User requested no calls to this CDN; inspect and honor immediate redirect host.
  for i in range(10):
   host=urlsplit(url).hostname
   if host=='us.aws.cdn.hf.co':raise RuntimeError('Publisher redirect to disallowed CDN; stopped')
   if urlsplit(url).scheme!='https':raise RuntimeError('Non-HTTPS redirect rejected')
   headers={'Authorization':'Bearer '+token} if host=='huggingface.co' else {}
   r=requests.get(url,headers=headers,stream=True,timeout=(30,120),allow_redirects=False)
   if not r.is_redirect: break
   url=urljoin(url,r.headers['Location']);r.close()
  else:raise RuntimeError('Too many redirects')
  with r:
   if r.status_code!=200: raise RuntimeError('HTTP '+str(r.status_code))
   tmp=p.with_suffix(p.suffix+'.part')
   with tmp.open('wb') as w:
    for b in r.iter_content(1<<20): w.write(b)
   if not verified(tmp): raise RuntimeError('file size or hash mismatch')
   tmp.rename(p); print('VERIFIED',f['path'],f['bytes'],flush=True)
 except requests.RequestException as e:
  raise RuntimeError('Network error '+type(e).__name__+' for '+f['path']) from None
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:
 list(e.map(download,files))
print('ALL REQUIRED FILES VERIFIED',m['repo'],flush=True)
