"""Resume the exact two failed v3 stages on their already verified Kaggle staging.
Do not run concurrently with another GPU process. Fresh runtime uses normal v4 stage.
"""
import hashlib, json, os, subprocess, sys
from pathlib import Path
import run_public_video_v4 as v4
STAGES={'kiwi':('linyq/kiwi-edit-5b-instruct-reference-diffusers',),'grn':('debugg/GRNEdit','bytedance-research/GRN')}
PATCHED_KIWI='14129f15997658e98f38654e1b7e566f1a1790afe890c01a27ddb9ab7153b630'
name=sys.argv[1];assert name in STAGES
base=v4.ROOT/name;src=base/'src';out=v4.OUT/name
assert base.is_dir() and src.is_dir()
exe=base/'env/bin/python';assert exe.is_file()
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip()==v4.SOURCE[name][1]
originals=json.loads((out/'assets.json').read_text())
assert len(originals)=={'kiwi':35,'grn':6}[name]
for row in originals:
    dest=base/('model' if name=='kiwi' else ('checkpoints' if row['repo']=='debugg/GRNEdit' else 'weights'))
    p=dest/row['path'];assert p.is_file(),str(p)
    digest=v4.sha(p)
    if name=='kiwi' and row['path']=='pipeline_kiwi_edit.py':
        assert digest==PATCHED_KIWI,digest
    else:
        assert digest==row['sha256'] and p.stat().st_size==row['bytes'],str(p)
    print('STAGED_ASSET_VERIFIED',row['path'],flush=True)
if name=='kiwi':
    cfg=json.loads((base/'kiwi_config.json').read_text())
    cfg['cases']=[c for c in v4.CASES['kiwi'] if not v4.case_ok('kiwi',c[0])]
    config=base/'kiwi_config_v4.json';v4.save(cfg,config)
    env={**os.environ,'PYTHONPATH':str(base/'model')+':'+str(src),'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1','PYTORCH_CUDA_ALLOC_CONF':'expandable_segments:True'}
    if cfg['cases']:v4.run([exe,v4.HERE/'kiwi_adapter_v4.py',config],cwd=src,env=env,timeout=32400)
else:
    # Only restore our previously patched task-owned file, if already modified.
    script=src/'scripts/official_edit/infer_stage_lora.py'
    original=subprocess.check_output(['git','-C',str(src),'show',v4.SOURCE['grn'][1]+':scripts/official_edit/infer_stage_lora.py'])
    if script.read_bytes()!=original:
        assert 'Pre-encoded in a separate GPU1 subprocess' in script.read_text()
        script.write_bytes(original)
    def cached_venv(*args):
        v4.run([exe,'-c','import torch; assert torch.cuda.device_count()==2'],timeout=120)
        return exe
    def cached_dl(repo,select,dest,receipt):
        files=[x for x in originals if x['repo']==repo and select(x['path'])]
        assert files
        receipt.extend(files)
        return dest
    v4.venv=cached_venv;v4.fetch_code=lambda *args:src;v4.dl=cached_dl
    v4.stage_grn(base,v4.fetch_inputs(),[])
