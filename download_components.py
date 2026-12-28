import requests,json,hashlib,os,struct,concurrent.futures
from pathlib import Path
from remote_meta import RangeReader
root=Path('weights');root.mkdir(exist_ok=True)
meta=json.load(open('release-meta.json'))
def download_file(owner,rev,path,out,expected=None):
 u=f'https://huggingface.co/{owner}/resolve/{rev}/{path}'
 out.parent.mkdir(parents=True,exist_ok=True)
 with requests.get(u,stream=True,timeout=(20,180)) as r:
  r.raise_for_status()
  with out.open('wb') as f:
   for c in r.iter_content(2**20): f.write(c)
 h=hashlib.file_digest(out.open('rb'),'sha256').hexdigest()
 if expected:assert h==expected
 print(out,out.stat().st_size,h,flush=True)
 return dict(path=path,bytes=out.stat().st_size,sha256=h)
base='vae/e2e-flux-vae-sit-imagenet-s2/'
paths=[base+'e2e-flux-vae-sit-imagenet-s2.pt',base+'e2e-flux-vae-sit-imagenet-s2-latents-stats.pt']
report=[]
for path in paths:
 item=next(x for x in meta['siblings'] if x['rfilename']==path)
 report.append(download_file('ByteDance-Seed/GenFirst',meta['sha'],path,root/Path(path).name,item.get('lfs',{}).get('sha256')))
cm=json.load(open('clip-meta.json'));clip=root/'clip';clip.mkdir(exist_ok=True)
for name in ['config.json','merges.txt','vocab.json','tokenizer_config.json','special_tokens_map.json','tokenizer.json']:
 report.append(download_file('openai/clip-vit-large-patch14',cm['sha'],name,clip/name))
path='model.safetensors';item=next(x for x in cm['siblings'] if x['rfilename']==path)
rr=RangeReader('https://huggingface.co/openai/clip-vit-large-patch14/resolve/'+cm['sha']+'/'+path,item['size'])
n=struct.unpack('<Q',rr.get(0,8))[0];h=json.loads(rr.get(8,8+n))
prefix=8+n
tensors=sorted([(k,v) for k,v in h.items() if k.startswith('text_model.')],key=lambda kv:kv[1]['data_offsets'][0])
print('CLIP text tensors',len(tensors),tensors[0][0],tensors[-1][0],flush=True)
header={};cursor=0
for k,v in tensors:
 a,b=v['data_offsets'];header[k]={**v,'data_offsets':[cursor,cursor+b-a]};cursor+=b-a
blob=json.dumps(header,separators=(',',':')).encode();blob+=b' '*((-len(blob))%8)
dst=clip/'model.safetensors'; data_start=8+len(blob)
groups=[]
for k,v in tensors:
 a,b=v['data_offsets'];off=header[k]['data_offsets'][0]
 if groups and a==groups[-1][1]:groups[-1][1]=b
 else:groups.append([a,b,off])
with dst.open('wb') as f:f.write(struct.pack('<Q',len(blob)));f.write(blob);f.truncate(data_start+cursor)
def fetch(seg):
 a,b,off=seg
 r=rr.get(prefix+a,prefix+b)
 with dst.open('r+b') as f:f.seek(data_start+off);f.write(r)
 print('clip range',a,b,flush=True)
segs=[]
for a,b,off in groups:
 for x in range(a,b,32*2**20):segs.append((x,min(b,x+32*2**20),off+x-a))
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:list(p.map(fetch,segs))
report.append(dict(path='CLIP selected text-only tensor data',revision=cm['sha'],tensor_count=len(tensors),bytes=dst.stat().st_size,sha256=hashlib.file_digest(dst.open('rb'),'sha256').hexdigest()))
(root/'components.json').write_text(json.dumps(report,indent=2));print('components ready',flush=True)
