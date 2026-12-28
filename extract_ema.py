import os,sys,json,struct,math,time,zlib,hashlib,concurrent.futures,mmap
from pathlib import Path
from remote_meta import open_remote,Tensor
import torch
torch.set_num_threads(4)
path=sys.argv[1]; out=Path(sys.argv[2]); keys=sys.argv[3:] or ['ema']
out.parent.mkdir(parents=True,exist_ok=True)
rr,z,pk,model=open_remote(path)
decoder_only=keys==['decoder-only']
selected={'decoder':{k.removeprefix('decoder.'):v for k,v in model.get('vae',model).items() if k.startswith('decoder.')}} if decoder_only else {k:model[k] for k in keys}
if decoder_only:keys=['decoder'];assert selected['decoder']
prefix=pk.rsplit('/',1)[0]+'/data/'
infos={t.storage.key:z.getinfo(prefix+t.storage.key) for sd in selected.values() for t in sd.values() if isinstance(t,Tensor)}
ordered=sorted(infos.values(),key=lambda x:x.header_offset)
a=ordered[0].header_offset;b=ordered[-1].header_offset+ordered[-1].compress_size+4096
print('range',a,b,'bytes',b-a,'storage records',len(infos),flush=True)
assert all(i.compress_type==0 for i in ordered)
# group into contiguous intervals, avoid downloading optimizer gaps
groups=[]
for i in ordered:
 start=i.header_offset;end=start+i.compress_size+4096
 if groups and start-groups[-1][1]<2**20:groups[-1][1]=max(groups[-1][1],end)
 else:groups.append([start,end])
print('groups',groups,flush=True)
def plan_group(group):
 start,end=group;end=min(end,rr.n);name=out.parent/(out.stem+f'.range-{start}.part');size=end-start
 marker=name.with_suffix(name.suffix+'.complete')
 jobs=[]
 if not (marker.exists() and name.exists() and name.stat().st_size==size):
  if not name.exists() or name.stat().st_size!=size:
   with open(name,'wb') as f:f.truncate(size)
  step=64*2**20
  jobs=[(name,start,x,min(end,x+step)) for x in range(start,end,step)]
 return (start,name,marker,size,jobs)
def fetch(seg):
 name,start,x,y=seg
 mark=name.with_name(name.name+f'.{x}-{y}.ok')
 if mark.exists() and name.stat().st_size>=y-start:return
 import requests
 for retry in range(4):
  try:
   with requests.get(rr.url,headers={'Range':f'bytes={x}-{y-1}'},timeout=(30,180),stream=True) as r:
    assert r.status_code==206 and r.headers['Content-Range'].split('/')[0]==f'bytes {x}-{y-1}',(r.status_code,r.headers.get('Content-Range'))
    got=0
    with open(name,'r+b',buffering=0) as f:
     f.seek(x-start)
     for chunk in r.iter_content(2**20):f.write(chunk);got+=len(chunk)
    assert got==y-x,(got,y-x)
   mark.write_text(str(got));print('downloaded',x,y,flush=True);return
  except Exception as e:
   print('retry',str(e)[:200],flush=True)
   if retry==3:raise
planned=[plan_group(g) for g in groups]
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:list(pool.map(fetch,[j for p in planned for j in p[-1]]))
for start,name,marker,size,jobs in planned:marker.write_text(str(size))
files=[(p[0],p[1]) for p in planned]
mapped=[(s,open(p,'r+b'),p) for s,p in files]; maps=[(s,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_COPY)) for s,f,p in mapped]
dtype={'FloatStorage':torch.float32,'HalfStorage':torch.float16,'BFloat16Storage':torch.bfloat16,'LongStorage':torch.int64,'IntStorage':torch.int32,'BoolStorage':torch.bool,'ByteStorage':torch.uint8,'DoubleStorage':torch.float64}
result={'args':vars(model['args']) if hasattr(model.get('args'),'__dict__') else model.get('args'), 'steps':model.get('steps')}
checked=set(); sizes=0
for key,sd in selected.items():
 target={}
 for k,t in sd.items():
  if not isinstance(t,Tensor):target[k]=t;continue
  i=infos[t.storage.key];s,m=next((s,m) for s,m in maps if s<=i.header_offset<s+len(m))
  pos=i.header_offset-s
  hdr=struct.unpack_from('<4s5H3I2H',m,pos); assert hdr[0]==b'PK\x03\x04'
  data_offset=pos+30+hdr[-2]+hdr[-1]
  v=memoryview(m)[data_offset:data_offset+i.file_size]
  if t.storage.key not in checked:
   assert zlib.crc32(v)==i.CRC,(k,t.storage.key)
   checked.add(t.storage.key);sizes+=len(v)
  ten=torch.frombuffer(v,dtype=dtype[t.storage.dtype],count=t.storage.n)
  ten=torch.as_strided(ten,t.shape,t.stride,t.offset)
  target[k]=ten.clone() if decoder_only else (ten.to(torch.bfloat16,copy=True) if ten.is_floating_point() else ten.clone())
  del ten,v
 result[key]=target
print('verified CRC32',len(checked),'records',sizes,'bytes',flush=True)
torch.save(result,out)
print('saved',out,out.stat().st_size,flush=True)
for s,f,p in mapped:
 f.close();p.unlink();p.with_suffix(p.suffix+'.complete').unlink(missing_ok=True)
 for m in p.parent.glob(p.name+'.*.ok'):m.unlink()
manifest={'source':path,'publisher_revision':json.load(open('release-meta.json'))['sha'],'records_crc_verified':len(checked),'source_selected_bytes':sizes,'dtype':'Original decoder tensor dtypes; no conversion' if decoder_only else 'BF16; nonfloat unchanged','output_bytes':out.stat().st_size,'sha256':hashlib.file_digest(out.open('rb'),'sha256').hexdigest(),'tensor_counts':{k:sum(v.numel() for v in result[k].values() if isinstance(v,torch.Tensor)) for k in keys}}
out.with_suffix('.json').write_text(json.dumps(manifest,indent=2));print(manifest,flush=True)
