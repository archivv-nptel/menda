import os,json,hashlib,subprocess,time,sys,resource,statistics,pathlib
from pathlib import Path
import numpy as np,cv2
ROOT=Path(__file__).resolve().parent; src=ROOT/'publisher-source'
def sha(p):return hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
assets=json.loads((ROOT/'verified-assets.json').read_text())
for a in assets:
 p=src/'.assets/models'/a['name'];assert p.stat().st_size==a['size'] and sha(p)==a['verified_sha256']
meta=dict(model='hyperswap_1c_256',release='FaceFusion models-3.3.0',source_revision=subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip(),model_bytes=402742682,model_sha='5528c2d76fe9986c99d829278987ef9f3a630cb606db7628d02b57b330f406a5',assets_total_bytes=sum(a['size'] for a in assets),runtime='publisher FaceFusion CLI, CPUExecutionProvider, 4 execution threads, full safety analyser and other official dependencies retained',license='ResearchRAIL (publisher source metadata); research benchmark only')
out=ROOT/'results';out.mkdir(exist_ok=True);(out/'model.json').write_text(json.dumps(meta,indent=2))
env=os.environ.copy();env.update(PYTHONPATH=f'{ROOT}/deps:{ROOT.parent}/genfirst-benchmark/deps',HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4')
for row in json.loads((ROOT/'cases.json').read_text()):
 case=row['case'];d=out/case;d.mkdir(exist_ok=True);result=d/'result.json';output=d/'output.mp4';ref=ROOT/row['reference'];target=ROOT/row['target'];assert sha(ref)==row['reference_sha256'] and sha(target)==row['target_sha256']
 if result.exists():
  rr=json.loads(result.read_text())
  if rr.get('success') and output.exists() and sha(output)==rr['output_sha256']: print('skip verified',case,flush=True);continue
 cmd=[sys.executable,'-u','facefusion.py','headless-run','--source-paths',str(ref),'--target-path',str(target),'--output-path',str(output),'--processors','face_swapper','--face-swapper-model','hyperswap_1c_256','--face-swapper-pixel-boost','256x256','--face-detector-model','scrfd','--face-landmarker-model','2dfan4','--face-mask-types','box','--face-selector-mode','one','--face-selector-order','large-small','--execution-providers','cpu','--execution-thread-count','4','--download-providers','github','--output-video-fps','12','--output-video-encoder','libx264','--temp-frame-format','png','--log-level','info']
 start=time.perf_counter();print('START',case,flush=True)
 with (d/'run.log').open('w') as f:
  try:p=subprocess.run(cmd,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=240);rc=p.returncode
  except subprocess.TimeoutExpired:rc=124
 dt=time.perf_counter()-start;rr={**row,'wall_seconds':dt,'returncode':rc,'success':False,'command':cmd[1:]}
 if rc==0 and output.exists():
  c1=cv2.VideoCapture(str(target));c2=cv2.VideoCapture(str(output));n=0;deltas=[]
  while 1:
   b1,i1=c1.read();b2,i2=c2.read()
   if not (b1 and b2):assert b1==b2;break
   assert i1.shape==i2.shape;deltas.append(float(np.abs(i1.astype(np.int16)-i2.astype(np.int16)).mean()));n+=1
  c1.release();c2.release();assert n==row['frames']
  rr.update(success=True,output_sha256=sha(output),output_bytes=output.stat().st_size,actual_frames=n,throughput_fps=n/dt,full_frame_abs_change_mean=statistics.mean(deltas),full_frame_abs_change_per_frame=deltas,peak_child_rss_mib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1024)
 else:rr['error_tail']=(d/'run.log').read_text(errors='replace')[-3500:]
 result.write_text(json.dumps(rr,indent=2));print('END',case,rr['success'],round(dt,2),rr.get('throughput_fps'),rr.get('full_frame_abs_change_mean'),flush=True)
 if not rr['success'] and case=='H01':break
