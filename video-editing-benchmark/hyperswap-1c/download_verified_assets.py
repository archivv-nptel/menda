import requests,json,hashlib,urllib.parse,concurrent.futures,time,zlib
from pathlib import Path
target=Path('publisher-source/.assets/models');target.mkdir(parents=True,exist_ok=True)
needed={'models-3.3.0':['nsfw_1','nsfw_2','nsfw_3','hyperswap_1c_256'],'models-3.0.0':['fairface','scrfd_2.5g','2dfan4','fan_68_5','bisenet_resnet_34','arcface_w600k_r50','kim_vocal_2'],'models-3.1.0':['xseg_1']}
rows=[]
for tag, names in needed.items():
 r=requests.get('https://api.github.com/repos/facefusion/facefusion-assets/releases/tags/'+tag,timeout=30,allow_redirects=False);r.raise_for_status()
 assets={a['name']:a for a in r.json()['assets']}
 for n in names:
  for ext in ['.hash','.onnx']:
   a=assets[n+ext];rows.append({k:a[k] for k in ('name','size','digest','browser_download_url')})
Path('required-assets.json').write_text(json.dumps(rows,indent=2));print('total bytes',sum(a['size'] for a in rows),flush=True)
def dl(row):
 p=target/row['name'];ex=row['digest'].split(':')[1] if row['digest'] else None
 if p.exists() and p.stat().st_size==row['size'] and (ex is None or hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==ex):print('existing verified',p.name,flush=True);return
 url=row['browser_download_url'];s=requests.Session()
 for _ in range(4):
  u=urllib.parse.urlsplit(url);assert u.scheme=='https' and u.hostname in ('github.com','release-assets.githubusercontent.com')
  r=s.get(url,stream=True,allow_redirects=False,timeout=(30,120))
  if r.is_redirect:url=urllib.parse.urljoin(url,r.headers['Location']);r.close();continue
  break
 r.raise_for_status();assert r.status_code==200
 h=hashlib.sha256();tmp=p.with_suffix(p.suffix+'.part')
 with tmp.open('wb') as f:
  for b in r.iter_content(1048576):f.write(b);h.update(b)
 assert tmp.stat().st_size==row['size'] and (ex is None or h.hexdigest()==ex),row
 tmp.replace(p);print('download verified',p.name,p.stat().st_size,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:
 list(e.map(dl,rows))
verified=[]
for row in rows:
 p=target/row['name'];assert p.stat().st_size==row['size']
 h=hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
 if row['digest']:assert h==row['digest'].split(':')[1]
 if p.suffix=='.onnx':
  crc=0
  with p.open('rb') as f:
   for b in iter(lambda:f.read(1048576),b''):crc=zlib.crc32(b,crc)
  assert format(crc,'08x')==p.with_suffix('.hash').read_text(),p
 verified.append({**row,'verified_sha256':h,'publisher_verification':'SHA256 + CRC32' if row['digest'] else 'publisher exact bytes and CRC32 (older release no SHA256 metadata)'})
Path('verified-assets.json').write_text(json.dumps(verified,indent=2))
print('All required assets verified',flush=True)
