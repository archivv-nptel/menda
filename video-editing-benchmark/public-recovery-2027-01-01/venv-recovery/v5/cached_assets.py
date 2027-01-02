"""Mount a verified private Kaggle cache in a GPU run, with hash-verified links.
No fallback to cold downloads: fail closed if the expected cache is missing.
"""
import pathlib, hashlib, shutil, json, os
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
def install_cache_lookup(runner, roots):
 roots=[pathlib.Path(x) for x in roots]
 known={}
 for root in roots:
  if not (root/'CACHE_COMPLETE.json').is_file():raise RuntimeError('cache completeness marker missing: '+str(root))
  rows=json.loads((root/'receipts.json').read_text())
  meta=json.loads((root/'CACHE_COMPLETE.json').read_text())
  if len(rows)!=meta['files'] or sum(x['bytes'] for x in rows)!=meta['bytes']:raise RuntimeError('cache receipt mismatch')
  for x in rows:
   p=root/x['repo'].replace('/','--')/x['path']
   if p.stat().st_size!=x['bytes']:raise RuntimeError('cache file size mismatch')
   known[(x['repo'],x['revision'],x['path'])]=(p,x)
 def dl(repo,select,dest,receipt):
  row=runner.manifest()[repo];assert row['gated'] is False
  files=[x for x in row['files'] if select(x['path'])];assert files
  dest.mkdir(parents=True,exist_ok=True)
  for x in files:
   key=(repo,row['revision'],x['path'])
   if key not in known:
    # Official shared T5 binary is byte-identical across Wan and GRN.
    aliases=[(p,v) for p,v in known.values() if x['sha256'] and x['sha256']==v['sha256'] and x['size']==v['bytes']]
    if not aliases:raise RuntimeError('pinned file missing in mounted private caches: '+repo+'/'+x['path'])
    p,v=aliases[0]
   else:p,v=known[key]
   target=dest/x['path'];target.parent.mkdir(parents=True,exist_ok=True)
   h=sha(p)
   if h!=v['sha256'] or (x['sha256'] and h!=x['sha256']):raise RuntimeError('cache SHA-256 mismatch')
   if target.exists():
    if sha(target)!=h:raise RuntimeError('existing staged file differs')
   elif x['path'].endswith('.py'):
    shutil.copyfile(p,target) # exact publisher source must remain writable for guarded patches.
   else:os.symlink(p,target)
   receipt.append({'repo':repo,'revision':row['revision'],'path':x['path'],'bytes':x['size'],'sha256':h,'publisher_sha256':x['sha256'],'cache_verified':True})
   print('VERIFIED_CACHED_ASSET',repo,x['path'],x['size'],flush=True)
  return dest
 runner.dl=dl
