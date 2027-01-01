"""Restore previously independently verified D01 instead of regenerating it."""
import hashlib, json, pathlib, urllib.request
ROOT=pathlib.Path('/kaggle/working/remaining_public_video')
URL='https://raw.githubusercontent.com/archivv-nptel/menda/8e5abef74929ddc2ad7b2e1fb494f70e782d79df/video-editing-benchmark/dreamid-v/D01/'
EXPECTED={'output.mp4':'21eea755f6d15f7fa45f8c4b32502758cb3369576c71ea2b9e7d8163021c1a50','input-12fps-2s.mp4':'42584cadab99624537f38e6c0b025382c6a22d5da01cf3af0ea1a6a71f016052'}
CASE=ROOT/'dream'/'D01'
CASE.mkdir(parents=True,exist_ok=True)
for filename,digest in EXPECTED.items():
    data=urllib.request.urlopen(URL+filename,timeout=90).read()
    assert hashlib.sha256(data).hexdigest()==digest,filename
    (CASE/filename).write_bytes(data)
rec=urllib.request.urlopen(URL+'receipt.json',timeout=90).read()
r=json.loads(rec)
assert r['status']=='ok' and r['case']=='D01' and r['sha256']==EXPECTED['output.mp4'] and r['prepared_input_sha256']==EXPECTED['input-12fps-2s.mp4']
(CASE/'receipt.json').write_bytes(rec)
print('RESTORED_VERIFIED_D01_WITHOUT_INFERENCE',r['sha256'],flush=True)
