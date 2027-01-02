"""Durable benchmark-only GitHub sync. Never logs token, never force-pushes.
A step checkpoint is committed only after all its immutable chunks upload.
"""
import os, json, time, hashlib, base64, threading, pathlib
try:
    import requests
except ImportError:
    requests=None
from datetime import datetime, timezone
from urllib.parse import quote
ROOT='video-editing-benchmark/recovery-sync-v5'
REPO='archivv-nptel/menda'
BRANCH='main'
LOCK=threading.RLock()
T0=float(os.environ.get('BENCH_SESSION_T0',time.monotonic()))
SOFT_LIMIT_SEC=34*60
CHUNK=8*1024*1024
def digest(b): return hashlib.sha256(b).hexdigest()
def safe_path(p):
    p=pathlib.PurePosixPath(p)
    if p.is_absolute() or '..' in p.parts or not p.parts:raise ValueError('bad benchmark relative path')
    return str(p)
class GitHubSync:
    def __init__(self, token=None, session=None):
        if token is None:
            from kaggle_secrets import UserSecretsClient
            token=UserSecretsClient().get_secret('BENCH_GITHUB_TOKEN')
        if not isinstance(token,str) or not token.strip():raise RuntimeError('BENCH_GITHUB_TOKEN unavailable')
        if session is None and requests is None:raise RuntimeError('requests dependency unavailable')
        self.session=session or requests.Session()
        self.session.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'})
    def _req(self,method,endpoint,**kwargs):
        url='https://api.github.com/repos/'+REPO+'/'+endpoint
        for attempt in range(5):
            try:r=self.session.request(method,url,timeout=(10,90),**kwargs)
            except requests.RequestException:
                if attempt==4:raise RuntimeError('GitHub connection failed') from None
                time.sleep(2**attempt);continue
            if r.status_code in (429,502,503,504) or (r.status_code==403 and ('Retry-After' in r.headers or r.headers.get('X-RateLimit-Remaining')=='0')):
                if attempt==4:raise RuntimeError(f'GitHub transient HTTP {r.status_code}')
                delay=float(r.headers.get('Retry-After',2**attempt))
                if r.headers.get('X-RateLimit-Remaining')=='0':
                    delay=max(delay,float(r.headers.get('X-RateLimit-Reset','0'))-time.time()+2)
                if delay>120:raise RuntimeError('GitHub rate limit exceeds safe checkpoint window')
                time.sleep(max(1,delay));continue
            return r
        raise RuntimeError('request attempts exceeded')
    def _endpoint(self,relative):
        return 'contents/'+quote(ROOT+'/'+safe_path(relative),safe='/')
    def get(self,relative):
        r=self._req('GET',self._endpoint(relative),params={'ref':BRANCH},headers={'Accept':'application/vnd.github.raw+json'})
        if r.status_code==404:return None
        if r.status_code!=200:raise RuntimeError(f'GitHub read HTTP {r.status_code}')
        return r.content
    def put(self,relative,data):
        data=bytes(data)
        if len(data)>CHUNK:raise ValueError('direct data exceeds safe chunk size')
        with LOCK:
            for _ in range(3):
                old=self._req('GET',self._endpoint(relative),params={'ref':BRANCH})
                args={'message':'benchmark sync: '+safe_path(relative)[:160], 'content':base64.b64encode(data).decode(),'branch':BRANCH}
                if old.status_code==200:
                    sha1=old.json()['sha']
                    if sha1==hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest():return
                    args['sha']=sha1
                elif old.status_code!=404:raise RuntimeError(f'GitHub metadata HTTP {old.status_code}')
                r=self._req('PUT',self._endpoint(relative),json=args)
                if r.status_code in (200,201):return
                if r.status_code not in (409,422):raise RuntimeError(f'GitHub write HTTP {r.status_code}')
                time.sleep(2)
        raise RuntimeError('GitHub write conflict: no overwrite attempted')
    def upload(self,relative,path):
        path=pathlib.Path(path); relative=safe_path(relative)
        full=hashlib.sha256(); chunks=[];total=0
        with path.open('rb') as f:
            for idx,part in enumerate(iter(lambda:f.read(CHUNK),b'')):
                full.update(part);total+=len(part)
                h=digest(part); remote=f'objects/{h[:2]}/{h}'
                self.put(remote,part);chunks.append({'sha256':h,'bytes':len(part),'path':remote})
        manifest={'sha256':full.hexdigest(),'bytes':total,'chunks':chunks}
        # index is published last; readers never see partial checkpoints.
        data=json.dumps(manifest,sort_keys=True).encode()
        self.put(relative+'.index.json',data)
        return manifest
    def restore(self,relative,path):
        content=self.get(relative+'.index.json')
        if content is None:return None
        m=json.loads(content);path=pathlib.Path(path);path.parent.mkdir(parents=True,exist_ok=True)
        temp=path.with_suffix(path.suffix+'.tmp');h=hashlib.sha256();n=0
        try:
            with temp.open('wb') as f:
                for ch in m['chunks']:
                    b=self.get(ch['path'])
                    if b is None or len(b)!=ch['bytes'] or digest(b)!=ch['sha256']:raise RuntimeError('checkpoint chunk mismatch')
                    f.write(b);h.update(b);n+=len(b)
            if n!=m['bytes'] or h.hexdigest()!=m['sha256']:raise RuntimeError('checkpoint hash mismatch')
            os.replace(temp,path)
        finally:
            if temp.exists():temp.unlink()
        return m
    def status(self,model,case,step,total,phase,**more):
        payload={'model':model,'case':case,'step':step,'total_steps':total,'phase':phase,'elapsed_s':round(time.monotonic()-T0,2),'utc':datetime.now(timezone.utc).isoformat(),**more}
        self.put(f'status/{model}/{case}.json',json.dumps(payload,sort_keys=True).encode())
        return payload
def soft_limit():return time.monotonic()-T0>=SOFT_LIMIT_SEC
