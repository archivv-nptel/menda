"""MatAnyone-E background-replacement benchmark. 10 fixed cases, publisher model and matting logic; composite externally using its alpha mask. No network."""
import os, pathlib, json, hashlib, sys, time, argparse, resource, statistics, random, subprocess, zipfile
from pathlib import Path
import cv2, torch, numpy as np, torch.nn.functional as F
from PIL import Image
from hydra import initialize_config_dir, compose
from omegaconf import open_dict
from matanyone_e.model.matanyone_e import MatAnyoneE
from matanyone_e.inference.inference_core import InferenceCore
from matanyone_e.utils.fuse_encoders import fuse_encoders
from matanyone_e.utils.inference_utils import read_frame_from_videos, gen_dilate, gen_erosion
ROOT=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=10);p.add_argument('--max-short-side',type=int,default=480);p.add_argument('--threads',type=int,default=8);p.add_argument('--fp32',action='store_true');a=p.parse_args()
os.environ['HF_HUB_OFFLINE']='1';os.environ['TRANSFORMERS_OFFLINE']='1'; torch.set_num_threads(a.threads);torch.set_num_interop_threads(1);random.seed(42);torch.manual_seed(42)
source=ROOT/'publisher-source'; ckpt=source/'pretrained_models/matanyone_e.pth';expected='196faa531f16065e1033e2a1b68996cbda10e9543f891e870d77b0d3a7055c8f'
def sha(p):return hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
assert ckpt.stat().st_size==125662094 and sha(ckpt)==expected
assert subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD'],text=True).strip()=='25b0562ffb199fda1579ec272386ac99ece29ed7'
D=torch.device('cuda' if torch.cuda.is_available() else 'cpu');sync=torch.cuda.synchronize if D.type=='cuda' else (lambda:None)
with initialize_config_dir(version_base='1.3.2',config_dir=str(source/'matanyone_e/config')):
 cfg=compose(config_name='eval_matanyone_config')
with open_dict(cfg):
 cfg.weights=str(ckpt);cfg.model.pretrained_resnet=False # strict full checkpoint supersedes initialization; no redundant network download
T=time.perf_counter();model=MatAnyoneE(cfg,single_object=True).to(D).eval();state=torch.load(ckpt,map_location='cpu',weights_only=True);status=model.load_state_dict(state,strict=True);assert not status.missing_keys and not status.unexpected_keys
params=sum(x.numel() for x in model.parameters());del state;fuse_encoders(model);sync();meta=dict(checkpoint_sha256=expected,source_revision='25b0562ffb199fda1579ec272386ac99ece29ed7',params=params,torch=torch.__version__,device=str(D),precision='FP32' if a.fp32 else ('FP16 autocast' if D.type=='cuda' else 'BF16 autocast'),runtime='eager, strict official publisher weight load, pretrained encoder download disabled because full weights loaded',load_seconds=time.perf_counter()-T,max_short_side=a.max_short_side,threads=a.threads,warmup=10,erode=10,dilate=10)
print('STRICT LOAD',meta,flush=True);OUT=ROOT/'results';OUT.mkdir(exist_ok=True);(OUT/'model.json').write_text(json.dumps(meta,indent=2));manifest=json.loads((ROOT/'benchmark-cases.json').read_text());

def vid_writer(path,w,h,fps):
 return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','18',str(path)],stdin=subprocess.PIPE)

def bg_for(w,h,index):
 # Known synthetic gradient background, deliberately distinct from the original.
 colors=[(45,95,145),(112,68,128),(185,100,57),(44,132,112),(95,73,51),(45,58,93),(129,40,75),(60,123,150),(130,98,50),(72,60,111)]
 x=(np.linspace(0,1,w)[None,:,None]);y=np.linspace(0,1,h)[:,None,None];c=np.array(colors[index],np.float32)[None,None,:];return np.uint8(np.clip(c*(.68+.40*x+.32*y)+24.,0,255)).astype(np.float32)/255
for i,c in enumerate(manifest[:a.limit]):
 out=OUT/c['case'];done=out/'result.json'
 if done.exists():
  rr=json.loads(done.read_text());assert all(sha(out/f['name'])==f['sha256'] for f in rr['artifacts']);print('SKIP VERIFIED',c['case'],flush=True);continue
 out.mkdir(exist_ok=True);alpha_dir=out/'alpha';alpha_dir.mkdir(exist_ok=True)
 src=ROOT/c['source']; maskpath=ROOT/c['mask'];assert sha(maskpath)==c['mask_sha256'];assert not ('source_sha256' in c) or sha(src)==c['source_sha256']
 frames,fps,n,name=read_frame_from_videos(str(src));oh,ow=frames.shape[-2:];h,w=oh,ow
 if min(h,w)>a.max_short_side:
  h=round(h*a.max_short_side/min(h,w));w=round(w*a.max_short_side/min(oh,ow))
 # Ensure valid H264 dimensions; explicit label if changed.
 h-=h%2;w-=w%2
 if (h,w)!=(oh,ow):frames=F.interpolate(frames.float(),size=(h,w),mode='area').round().clamp(0,255).to(torch.uint8)
 m=np.array(Image.open(maskpath).convert('L').resize((w,h),Image.Resampling.NEAREST));m=gen_erosion(gen_dilate(m,10,10),10,10);m=torch.tensor(m,dtype=torch.float32,device=D)
 bg=bg_for(w,h,i);Image.fromarray(np.uint8(np.round(bg*255))).save(out/'replacement-background.png')
 processor=InferenceCore(model,cfg=model.cfg);t0=time.perf_counter();times=[];alpha_mean=[];alpha_nonfinite=[];writers={key:vid_writer(out/(key+'.mp4'),w,h,fps) for key in ['alpha-preview','foreground-green','replacement']}
 print('START',c['case'],n,(ow,oh),'->',(w,h),'fps',fps,flush=True)
 try:
  with torch.inference_mode(),torch.amp.autocast(device_type=D.type,enabled=not a.fp32):
   first=frames[0].to(D).float()/255;sync();warm=time.perf_counter();v=processor.step(first,m,objects=[1]);v=processor.step(first,first_frame_pred=True)
   for _ in range(9):v=processor.step(first,first_frame_pred=True)
   sync();warmup_seconds=time.perf_counter()-warm
   for j in range(n):
    im=frames[j].to(D).float()/255;sync();start=time.perf_counter();v=processor.step(im,first_frame_pred=True) if j==0 else processor.step(im);sync();times.append(time.perf_counter()-start)
    m_out=processor.output_prob_to_mask(v).float();assert torch.isfinite(m_out).all().item();assert tuple(m_out.shape)==(h,w),m_out.shape
    aa=m_out.clamp(0,1).cpu().numpy();alpha_mean.append(float(aa.mean()));rgb=frames[j].permute(1,2,0).numpy().astype(np.float32)/255;alpha=aa[...,None];a8=np.uint8(np.round(aa*255));Image.fromarray(a8).save(alpha_dir/f'{j:05d}.png')
    green=np.array([120,255,155],np.float32)/255;composites={'alpha-preview':np.repeat(a8[...,None],3,axis=2),'foreground-green':np.uint8(np.round(np.clip(rgb*alpha+green*(1-alpha),0,1)*255)),'replacement':np.uint8(np.round(np.clip(rgb*alpha+bg*(1-alpha),0,1)*255))}
    for key,arr in composites.items():writers[key].stdin.write(np.ascontiguousarray(arr).tobytes())
    if (j+1)%10==0 or j+1==n:print('FRAMES',c['case'],j+1,'/',n,'median_ms',round(statistics.median(times)*1000,2),flush=True)
 finally:
  for proc in writers.values():proc.stdin.close();assert proc.wait()==0
 with zipfile.ZipFile(out/'alpha-frames.zip','w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
  for af in sorted(alpha_dir.glob('*.png')):z.write(af,af.name)
 with zipfile.ZipFile(out/'alpha-frames.zip') as z:assert len(z.namelist())==n and z.testzip() is None
 files=[out/f for f in ['replacement-background.png','foreground-green.mp4','alpha-preview.mp4','replacement.mp4','alpha-frames.zip']];art=[dict(name=f.name,bytes=f.stat().st_size,sha256=sha(f)) for f in files]
 rr={**c,'frame_count':n,'source_resolution':[ow,oh],'processed_resolution':[w,h],'fps':fps,'duration_seconds':n/fps,'warmup_seconds':warmup_seconds,'model_frame_seconds':times,'model_median_ms':statistics.median(times)*1000,'model_total_seconds':sum(times),'model_fps':n/sum(times),'end_to_end_seconds':time.perf_counter()-t0,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,'alpha_coverage_avg':sum(alpha_mean)/len(alpha_mean),'artifacts':art,'compositing':'Actual publisher alpha with original input RGB, foreground color not separately decontaminated; synthetic gradient replacement'}
 temp=done.with_suffix('.tmp');temp.write_text(json.dumps(rr,indent=2));temp.replace(done);print('COMPLETE',c['case'],rr['model_fps'],rr['end_to_end_seconds'],flush=True)
 del processor,frames
