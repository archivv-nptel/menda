#!/usr/bin/env python3
"""Compare decoded model matte to exact ground truth; no resizing or frame guessing."""
import argparse, json, subprocess
from pathlib import Path
import numpy as np

def probe(p):
 q=subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=width,height,nb_read_frames,avg_frame_rate','-of','json',str(p)])
 d=json.loads(q)['streams'][0];return int(d['width']),int(d['height']),int(d['nb_read_frames']),d['avg_frame_rate']
def decode(p):
 w,h,n,fps=probe(p);b=subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-f','rawvideo','-pix_fmt','gray','-']);assert len(b)==w*h*n
 return np.frombuffer(b,np.uint8).reshape(n,h,w).astype(np.float32)/255,(w,h,n,fps)
def score(gt,pred):
 assert gt.shape==pred.shape and gt.shape[0]>1
 d=pred-gt; frac=(gt>0)&(gt<1);fg=gt>=.5;pf=pred>=.5;valid=np.logical_or(fg,pf).sum()
 bg=gt==0; opaque=gt==1
 return {'alpha_mae':float(abs(d).mean()),'alpha_mse':float((d*d).mean()),'fractional_alpha_mae':float(abs(d[frac]).mean()) if frac.any() else None,'background_false_opacity_mean':float(pred[bg].mean()) if bg.any() else None,'foreground_missing_opacity_mean':float((1-pred[opaque]).mean()) if opaque.any() else None,'threshold_iou_0_5':float(np.logical_and(fg,pf).sum()/valid) if valid else 1.0,'temporal_delta_mae':float(abs(np.diff(pred,axis=0)-np.diff(gt,axis=0)).mean())}
def main():
 p=argparse.ArgumentParser();p.add_argument('ground_truth',type=Path);p.add_argument('predicted',type=Path);a=p.parse_args();gt,g=decode(a.ground_truth);pred,p=decode(a.predicted);assert g==p,(g,p); print(json.dumps({'shape':g,'metrics':score(gt,pred)},indent=2))
if __name__=='__main__':main()
