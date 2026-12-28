import json,requests,hashlib,os,sys
from pathlib import Path
meta=json.load(open('release-meta.json'))
for path in sys.argv[1:]:
 item=next(x for x in meta['siblings'] if x['rfilename']==path);expected=item.get('lfs',{}).get('sha256')
 dest=Path('weights')/Path(path).name;dest.parent.mkdir(exist_ok=True)
 if dest.exists():
  h=hashlib.file_digest(dest.open('rb'),'sha256').hexdigest()
  if dest.stat().st_size==item['size'] and (not expected or h==expected):
   print('verified existing',dest,h,flush=True);continue
 tmp=dest.with_suffix(dest.suffix+'.partial')
 url='https://huggingface.co/ByteDance-Seed/GenFirst/resolve/'+meta['sha']+'/'+path
 with requests.get(url,timeout=(30,180),stream=True) as r:
  r.raise_for_status()
  with tmp.open('wb') as f:
   for chunk in r.iter_content(2**20):f.write(chunk)
 h=hashlib.file_digest(tmp.open('rb'),'sha256').hexdigest()
 assert tmp.stat().st_size==item['size']
 if expected:assert h==expected
 os.replace(tmp,dest);print('verified',dest,dest.stat().st_size,h,flush=True)
