import json, pathlib, hashlib, os, requests, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse
root=Path(__file__).resolve().parent; os.chdir(root)
tag=sys.argv[1]; assert tag in ('1b-turbo','2b-base','2b-turbo')
models=json.loads(Path('sefi-release-meta.json').read_text()); m=next(x for x in models if x['repo'].lower().endswith(tag)); name=m['repo'].split('/')[-1]
listing=next(x for x in json.loads(Path('modelscope-sefi-file-list.json').read_text()) if x['host']=='modelscope.cn' and x['model']==name and x['kind']=='files'); bypath={f['Path']:f for f in listing['files']}
files=[f for f in m['files'] if f['path'].startswith(('Qwen3-VL-2B-Instruct/','transformer/','vae/','scheduler/')) and not f['path'].endswith(('.gitattributes','README.md')) or f['path'] in ('README.md','model_index.json','sefi_config.yaml')]
for f in files:
 ms=bypath[f['path']]; assert ms['Size']==f['bytes'] and (not f['sha256'] or ms['Sha256']==f['sha256']), f['path']; assert len(ms['Sha256'])==64
 dest=Path('sefi-'+tag); dest.mkdir(exist_ok=True)

def download(f):
 ms=bypath[f['path']]; size=f['bytes']; sha=ms['Sha256']; p=dest/f['path']; p.parent.mkdir(parents=True,exist_ok=True)
 def verified(q): return q.is_file() and q.stat().st_size==size and hashlib.file_digest(q.open('rb'),'sha256').hexdigest()==sha
 if verified(p): print('EXISTING VERIFIED',f['path'],size,flush=True); return
 shared=Path('sefi-1b-base')/f['path']
 if p!=shared and verified(shared):
  if p.exists():p.unlink()
  os.link(shared,p);print('SHARED VERIFIED',f['path'],size,flush=True);return
 tmp=p.with_suffix(p.suffix+'.part'); offset=tmp.stat().st_size if tmp.exists() else 0
 if offset>size:raise RuntimeError('Invalid partial size')
 url=f'https://modelscope.cn/api/v1/models/SeFi-Image/{name}/repo'; params={'Revision':'master','FilePath':f['path']}; chunk=32<<20; start=time.monotonic()
 while offset<size:
  end=min(offset+chunk,size)-1; attempt=0
  while True:
   try:
    with requests.get(url,params=params,headers={'Range':f'bytes={offset}-{end}'},allow_redirects=False,stream=True,timeout=(30,90)) as r:
     if r.is_redirect: raise RuntimeError(f'Unexpected redirect to {urlparse(r.headers.get("Location", "")).hostname}; not followed')
     if r.status_code in (429,502,503,504) and attempt<3: attempt+=1;time.sleep(5*attempt);continue
     if r.status_code==206:
      assert r.headers.get('Content-Range')==f'bytes {offset}-{end}/{size}', f'Unexpected content range {r.headers.get("Content-Range")}'
     elif r.status_code==200 and offset==0 and (r.headers.get('Content-Length') is None or int(r.headers['Content-Length'])==size): end=size-1
     else: raise RuntimeError(f'HTTP {r.status_code} for {f["path"]}')
     count=0
     with tmp.open('ab') as w:
      for b in r.iter_content(1<<20):
       if count+len(b)>end-offset+1:raise RuntimeError('Oversized response')
       w.write(b);count+=len(b)
     if count!=end-offset+1:raise RuntimeError('Incomplete range')
    break
   except requests.RequestException as e:
    # Keep only previous completed ranges; retry permitted same official endpoint.
    if tmp.exists():
     with tmp.open('r+b') as w:w.truncate(offset)
    attempt+=1
    if attempt>3:raise RuntimeError(type(e).__name__) from None
    time.sleep(5*attempt)
  offset=end+1
  if offset==size or offset%(256<<20)==0:print('DOWNLOAD',f['path'],offset,'/',size,flush=True)
 if not verified(tmp):raise RuntimeError(f'SHA mismatch {f["path"]}')
 tmp.replace(p); print('VERIFIED MODELSCOPE',f['path'],size,round(time.monotonic()-start,2),flush=True)
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(download,files))
print('ALL REQUIRED FILES VERIFIED',name,flush=True)
