#!/usr/bin/env python3
"""Independent local verifier for VidDub 48-step teacher benchmark. Never invokes inference.
Usage: python verify_teacher_case.py CHECKPOINT.zip D04 NEW_EMPTY_FOLDER
Requires Python, numpy, scipy, pillow, ffmpeg and ffprobe. Downloads only the
already-published matched inputs and four benchmark status files from GitHub.
"""
import argparse, hashlib, json, pathlib, re, shutil, subprocess, time, urllib.request, zipfile
import numpy as np
from scipy.signal import correlate, correlation_lags
from PIL import Image, ImageDraw

def digest(b): return hashlib.sha256(b).hexdigest()
def fetch(url):
    req=urllib.request.Request(url,headers={'Cache-Control':'no-cache','User-Agent':'viddub-verified-benchmark'})
    with urllib.request.urlopen(req,timeout=40) as r:return r.read()
def pixels(f):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:v:0','-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(-1,512,512,3)
def pcm(f):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-vn','-ac','1','-ar','16000','-f','f32le','-']),np.float32)
def verify(archive,case,out,repo='archivv-nptel/menda'):
    assert re.fullmatch(r'D(?:0[1-9]|10)',case);out.mkdir(parents=True,exist_ok=False);shutil.copy2(archive,out/'checkpoint.zip')
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        summary=json.loads(z.read('summary.json'));row=next(r for r in summary['rows'] if r['case']==case);r=json.loads(z.read(case+'/receipt.json'))
        assert row['exit']==r['exit']==0 and r['case']['case']==case and summary['completed']==sum(rr['exit']==0 for rr in summary['rows'])
        for rr in summary['rows']:
            if rr['exit']==0:assert digest(z.read(rr['case']+'/output.mp4'))==rr['sha256']
        assert r.get('model','').startswith('VidDub-SFT teacher 48 steps CFG2 BF16'), 'Not an actual teacher receipt'
        for rr in summary['rows']:
            if rr['exit']==0:
                assert json.loads(z.read(rr['case']+'/receipt.json')).get('model','').startswith('VidDub-SFT teacher 48 steps CFG2 BF16')
        assert r['sha256']==row['sha256'] and len(z.read(case+'/output.mp4'))==r['bytes'] and (r['window_logged'] or r['chunked_attention_calls']>0)
        for f in ('output.mp4','receipt.json','case.log','gpu-samples.jsonl'):(out/f).write_bytes(z.read(case+'/'+f))
        for f in ('run_batch.py','summary.json'):(out/f).write_bytes(z.read(f))
    c=r['case'];api='https://api.github.com/repos/'+repo;head=json.loads(fetch(api+'/git/ref/heads/main?time='+str(int(time.time()))))['object']['sha'];tree=json.loads(fetch(api+'/git/commits/'+head))['tree']['sha'];raw='https://raw.githubusercontent.com/'+repo+'/'+head+'/';remote='video-editing-benchmark/viddub/'+case+'/'
    for name,key in ((case+'-source.mp4','video_sha256'),(case+'-target.wav','audio_sha256')):
        b=fetch(raw+remote+name);assert digest(b)==c[key];(out/name).write_bytes(b)
    source=out/(case+'-source.mp4');target=out/(case+'-target.wav');video=out/'output.mp4';ff=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(video)]));v=next(s for s in ff['streams'] if s['codec_type']=='video');a=next(s for s in ff['streams'] if s['codec_type']=='audio');assert (v['width'],v['height'],v['nb_read_frames'],v['r_frame_rate'])==(512,512,'81','24/1')
    x,y=pixels(source),pixels(video);assert x.shape==y.shape==(81,512,512,3);d=np.abs(x.astype(np.int16)-y.astype(np.int16));mae=float(d.mean());frac=float((d.max(-1)>10).mean());assert abs(mae-r['pixel_mae'])<1e-10 and abs(frac-r['pixel_changed_gt10_fraction'])<1e-10
    sheet=Image.new('RGB',(1024,580),'white');draw=ImageDraw.Draw(sheet);draw.text((9,8),case+': matched source / native VidDub-SFT teacher result',fill='black')
    for k,i in enumerate((0,25,50,80)):
        for j,arr,label in ((0,x,'Source'),(1,y,'Output')):
            yy=28+j*276;sheet.paste(Image.fromarray(arr[i]).resize((256,256)),(k*256,yy));draw.text((k*256+7,yy+257),f'{label} frame {i:02d} ({i/24:.2f}s)',fill='black')
    sheet.save(out/'contact.png');a1,b1=pcm(target),pcm(video);n=min(len(a1),len(b1));a2,b2=a1[:n],b1[:n];corr=None;lag=None
    if a2.std()>0 and b2.std()>0:
        corr=float(np.corrcoef(a2,b2)[0,1]);z=correlate(b2,a2,mode='full',method='fft');lag=int(correlation_lags(n,n)[int(np.argmax(z))])/16
    gpu={}
    for sample in r['gpu_samples']:
        for line in sample['smi'].splitlines():
            i,m,u=map(int,line.split(','));gpu.setdefault(i,[]).append((m,u))
    gpu={i:{'peak_mib':max(m for m,u in rows),'max_util':max(u for m,u in rows),'active':sum(u>0 for m,u in rows)} for i,rows in gpu.items()}
    metrics={'variant':'VidDub-SFT 48-step CFG2 BF16','case':case,'fixture':c,'seconds':r['seconds'],'bytes':r['bytes'],'sha256':r['sha256'],'frames_differed':int(np.any(d,axis=(1,2,3)).sum()),'pixel_mae':mae,'pixel_changed_gt10_fraction':frac,'gpu':gpu,'gpu_samples':len(r['gpu_samples']),'attention_calls':r['chunked_attention_calls'],'audio_pearson_zero_lag':corr,'audio_peak_lag_ms':lag,'audio_samples':[len(a1),len(b1)],'video':{k:v.get(k) for k in ('codec_name','width','height','nb_read_frames','r_frame_rate','duration')},'audio':{k:a.get(k) for k in ('codec_name','sample_rate','duration')},'checkpoint_bytes':archive.stat().st_size,'checkpoint_sha256':digest(archive.read_bytes()),'completed':summary['completed'],'head':head,'tree':tree}
    # Compare to an already-published exact student clip; never generate a substitute.
    student=out/'student.mp4';st=fetch(raw+remote+case+'-student.mp4');student.write_bytes(st)
    student_receipt=json.loads(fetch(raw+remote+('smoke-receipt.json' if case=='D01' else 'receipt.json')))
    assert student_receipt['exit']==0 and student_receipt['model'].startswith('VidDub student 2 steps CFG1 BF16')
    expected=student_receipt['sha256'];student_seconds=student_receipt['seconds']
    assert student_receipt['case']['video_sha256']==c['video_sha256'] and student_receipt['case']['audio_sha256']==c['audio_sha256']
    if case=='D01':
        report=fetch(raw+remote+'README.md').decode();match=re.search(r'Inference / total wall \| ([\d.]+) s / ([\d.]+) s',report);assert match and abs(float(match[2])-student_seconds)<1e-6;student_seconds=float(match[1])
    assert digest(st)==expected;xs=pixels(student);assert xs.shape==x.shape;ds=np.abs(x.astype(np.int16)-xs.astype(np.int16));dt=np.abs(xs.astype(np.int16)-y.astype(np.int16));metrics['paired_student']={'sha256':expected,'seconds':student_seconds,'rgb_mae_to_source':float(ds.mean()),'changed_gt10_fraction':float((ds.max(-1)>10).mean()),'teacher_student_rgb_mae':float(dt.mean()),'teacher_over_student_wall_ratio':r['seconds']/student_seconds}
    pair=Image.new('RGB',(1024,856),'white');draw=ImageDraw.Draw(pair);draw.text((9,8),case+': source / student 2-step / teacher 48-step',fill='black')
    for k,i in enumerate((0,25,50,80)):
        for j,arr,label in ((0,x,'Source'),(1,xs,'Student'),(2,y,'Teacher')):
            yy=28+j*276;pair.paste(Image.fromarray(arr[i]).resize((256,256)),(k*256,yy));draw.text((k*256+7,yy+257),f'{label} frame {i:02d} ({i/24:.2f}s)',fill='black')
    pair.save(out/'paired-contact.png')
    (out/'metrics.json').write_text(json.dumps(metrics,indent=2,ensure_ascii=False));(out/'base.json').write_text(json.dumps({'head':head,'tree':tree}))
    for i,f in enumerate(('video-editing-benchmark/README.md','ALL-MODELS-BENCHMARK.md','REMAINING-MODELS.md','MODEL-SCORECARD.csv')):(out/f'prior-{i}-{pathlib.Path(f).name}').write_bytes(fetch(raw+f))
    return metrics
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive',type=pathlib.Path);p.add_argument('case');p.add_argument('out',type=pathlib.Path);a=p.parse_args();print(json.dumps(verify(a.archive,a.case,a.out),indent=2,ensure_ascii=False))
