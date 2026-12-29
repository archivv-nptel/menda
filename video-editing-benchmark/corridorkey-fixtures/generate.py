#!/usr/bin/env python3
"""Deterministic synthetic green/blue screen fixtures; no trained model used."""
import hashlib,json,math,subprocess,time
from pathlib import Path
import numpy as np
W,H,FPS,N=512,288,24,48
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
CASES=[('CK01','solid foreground, uniform green'),('CK02','fine strands and fractional edges, green'),('CK03','rapid motion blur, green'),('CK04','translucent glass and reflection, green'),('CK05','blurred depth-of-field edges, green'),('CK06','blue screen, moving subject'),('CK07','uneven green lighting and cast shadow'),('CK08','foreground edges with simulated green spill'),('CK09','two intersecting moving subjects on blue'),('CK10','mixed fine strands, fabric detail, green')]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ellipse(x,y,cx,cy,rx,ry,soft=1.3):
 d=np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2);return np.clip((1-d)*min(rx,ry)/soft+.5,0,1)
def body(cx,cy,soft=1.3):
 head=ellipse(X,Y,cx,cy-39,43,48,soft);torso=ellipse(X,Y,cx,cy+74,83,78,soft);neck=ellipse(X,Y,cx,cy+7,20,25,soft);return np.maximum.reduce([head,torso,neck])
def hair(cx,cy):
 a=np.zeros((H,W),np.float32)
 for k in range(34):
  angle=math.pi+(k/33)*math.pi; x0=cx+39*math.cos(angle);y0=cy-39+46*math.sin(angle)
  length=18+(k%7)*2; x1=x0+length*math.cos(angle)+9*math.sin(k);y1=y0+length*math.sin(angle)
  dx=x1-x0;dy=y1-y0;u=np.clip(((X-x0)*dx+(Y-y0)*dy)/(dx*dx+dy*dy+1e-6),0,1)
  d=np.sqrt((X-x0-u*dx)**2+(Y-y0-u*dy)**2);a=np.maximum(a,np.clip(1.1-d,0,1)*(0.65+0.35*(k%2)))
 return a

def frame(i,t):
 s=2*math.pi*t/N;cx=256+24*math.sin(s);cy=139+4*math.cos(s)
 if i==2:cx=256+100*math.sin(s)
 if i==5:cx,cy=256+62*math.sin(s),140
 bg=np.broadcast_to(np.array([29,199,72] if i not in [5,8] else [35,76,210],np.float32),(H,W,3)).copy()
 fg=np.stack([np.full_like(X,215),np.full_like(X,84),np.full_like(X,75)],2)
 a=body(cx,cy)
 # Different source pixels for head and shirt, fixed foreground texture.
 h=ellipse(X,Y,cx,cy-39,43,48)
 skin=np.array([225,165,120],np.float32);fg=fg*(1-h[...,None])+skin*h[...,None]
 if i in [1,9]:
  strands=hair(cx,cy);a=np.maximum(a,strands);fg=fg*(1-strands[...,None])+np.array([48,35,25])*strands[...,None]
 if i==2:
  vel=26*math.cos(s);a=sum(body(cx+vel*k,cy) for k in np.linspace(-1,1,9))/9
  fg[:]=np.array([215,84,75])
 if i==3:
  shell=ellipse(X,Y,cx,cy,71,104,2.0);inner=ellipse(X,Y,cx,cy,61,93,2.0);rim=np.clip(shell-inner,0,1);a=np.clip(inner*.30+rim*.86,0,1)
  reflect=np.clip(1-np.abs((X-cx)+.27*(Y-cy)-20)/8,0,1)*inner;fg=np.stack([120+115*reflect,190+60*reflect,239+12*reflect],2)
 if i==4:a=body(cx,cy,soft=14)
 if i==7:a=body(cx,cy,soft=6)
 if i==5:a=body(256+62*math.sin(s),140,soft=2)
 if i==6:
  grad=(.65+.35*(X/W))*(.85+.15*np.cos(Y/H*math.pi));shadow=np.exp(-((X-cx-20)/105)**2-((Y-cy-78)/43)**2)*.37;bg*=((grad-shadow).clip(.35,1.0))[...,None]
 if i==8:
  a1=body(185+37*math.sin(s),144);a2=body(327-37*math.sin(s),144);a=np.maximum(a1,a2);fg=fg*(1-a2[...,None])+np.array([230,176,78])*a2[...,None]
 if i==9:fg*= (0.78+0.22*(np.sin(X*.43+Y*.32)>0))[...,None]
 clean=np.clip(fg,0,255).astype(np.uint8); alpha=np.rint(np.clip(a,0,1)*255).astype(np.uint8); a=alpha.astype(np.float32)/255
 visible=clean.astype(np.float32)
 if i==7:
  spill=(4*a*(1-a))*0.65;visible=visible*(1-spill[...,None])+bg*spill[...,None]
 comp=np.rint(visible*a[...,None]+bg*(1-a[...,None])).clip(0,255).astype(np.uint8)
 return comp,alpha,clean

def encoder(path,pix):
 return subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format',pix,'-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-an','-c:v','ffv1','-level','3','-pix_fmt','gray' if pix=='gray' else 'bgr0',str(path)],stdin=subprocess.PIPE)
def decode_hash(path,pix):
 p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-i',str(path),'-f','rawvideo','-pix_fmt',pix,'-'],stdout=subprocess.PIPE);h=hashlib.sha256();size=0
 while b:=p.stdout.read(1<<20):h.update(b);size+=len(b)
 assert p.wait()==0
 assert size==W*H*N*(1 if pix=='gray' else 3),size
 return h.hexdigest()
def main():
 root=Path(__file__).resolve().parent; result=[]
 for i,(case,scenario) in enumerate(CASES):
  d=root/case;d.mkdir(exist_ok=True); start=time.perf_counter();paths=[d/'input.mkv',d/'alpha-ground-truth.mkv',d/'foreground-ground-truth.mkv'];pix=['rgb24','gray','rgb24'];ps=[encoder(p,f) for p,f in zip(paths,pix)];hs=[hashlib.sha256() for p in paths];fraction=[]
  for t in range(N):
   arrays=frame(i,t);fraction.append(float(((arrays[1]>0)&(arrays[1]<255)).mean()))
   for arr,p,h in zip(arrays,ps,hs):b=arr.tobytes();h.update(b);p.stdin.write(b)
  for p in ps:p.stdin.close();assert p.wait()==0
  files={}
  for path,fmt,h in zip(paths,pix,hs):
   decoded=decode_hash(path,fmt);assert decoded==h.hexdigest(),(case,path,decoded,h.hexdigest());files[path.name]={'sha256':sha(path),'decoded_raw_sha256':decoded,'bytes':path.stat().st_size,'pixel_format':fmt}
  result.append({'id':case,'scenario':scenario,'width':W,'height':H,'frames':N,'fps':FPS,'seconds':N/FPS,'fractional_alpha_fraction':float(np.mean(fraction)),'fixture_generation_and_verification_seconds':time.perf_counter()-start,'files':files,'model_inference':'NOT_RUN'});print(case,'OK',flush=True)
 (root/'manifest.json').write_text(json.dumps({'type':'synthetic deterministic compositing fixture, not a trained-model result','cases':result},indent=2)+'\n')
if __name__=='__main__':main()
