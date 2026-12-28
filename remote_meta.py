import io,os,zipfile,pickle,collections,argparse,requests,sys,json
from dataclasses import dataclass
class RangeReader(io.RawIOBase):
 def __init__(self,url,n): self.url=url;self.n=n;self.pos=0;self.s=requests.Session();self.cache={}
 def seekable(self):return True
 def tell(self):return self.pos
 def seek(self,offset,whence=0):
  self.pos=offset if whence==0 else self.pos+offset if whence==1 else self.n+offset
  return self.pos
 def get(self,a,b):
  for i in range(3):
   try:
    r=self.s.get(self.url,headers={'Range':f'bytes={a}-{b-1}'},timeout=(30,180),stream=True)
    if r.status_code!=206 or r.headers.get('Content-Range','').split('/')[0]!=f'bytes {a}-{b-1}':raise RuntimeError((r.status_code,r.headers.get('Content-Range')))
    v=r.content
    if len(v)!=b-a:raise RuntimeError(('length',len(v),b-a))
    return v
   except Exception as e:
    if i==2:raise
 def read(self,n=-1):
  if n<0:n=self.n-self.pos
  start=self.pos;end=min(self.n,start+n);self.pos=end
  if end<=start:return b''
  # small metadata reads cached in aligned 1MB pieces
  if end-start>2**20:return self.get(start,end)
  k=start//2**20
  z=(end-1)//2**20
  for x in range(k,z+1):
   if x not in self.cache:self.cache[x]=self.get(x*2**20,min(self.n,(x+1)*2**20))
  return b''.join(self.cache[x] for x in range(k,z+1))[start-k*2**20:end-k*2**20]
@dataclass
class Storage:
 key:str; dtype:str; n:int
@dataclass
class Tensor:
 storage:Storage; offset:int; shape:tuple; stride:tuple
def tensor(s,o,sh,st,*args):return Tensor(s,o,tuple(sh),tuple(st))
def parameter(t,*args):return t
class Reader(pickle.Unpickler):
 def persistent_load(self,id):
  assert id[0]=='storage',id[0]
  return Storage(str(id[2]),id[1],id[4])
 def find_class(self,m,n):
  if m=='torch' and n.endswith('Storage'):return n
  if m=='torch._utils' and n.startswith('_rebuild_tensor'):return tensor
  if m=='torch._utils' and n.startswith('_rebuild_parameter'):return parameter
  if (m,n)==('collections','OrderedDict'):return collections.OrderedDict
  if (m,n)==('argparse','Namespace'):return argparse.Namespace
  if (m,n)==('builtins','set') or (m,n)==('__builtin__','set'):return set
  raise ValueError((m,n))
def open_remote(path):
 meta=json.load(open('release-meta.json')); file=next(x for x in meta['siblings'] if x['rfilename']==path)
 url='https://huggingface.co/ByteDance-Seed/GenFirst/resolve/'+meta['sha']+'/'+path
 rr=RangeReader(url,file['size']);z=zipfile.ZipFile(rr)
 pk=next(n for n in z.namelist() if n.endswith('/data.pkl'))
 model=Reader(io.BytesIO(z.read(pk))).load()
 return rr,z,pk,model
if __name__=='__main__':
 path=sys.argv[1]
 rr,z,pk,model=open_remote(path)
 print('archive',len(z.infolist()),'keys',list(model), 'prefix',pk,flush=True)
 for k,v in model.items():
  if isinstance(v,dict):
   tensors=[x for x in v.values() if isinstance(x,Tensor)]
   if tensors:
    print(k,len(tensors),sum(__import__('math').prod(t.shape) for t in tensors),min(int(t.storage.key) for t in tensors),max(int(t.storage.key) for t in tensors),flush=True)
  elif isinstance(v,argparse.Namespace): print(k,vars(v),flush=True)
