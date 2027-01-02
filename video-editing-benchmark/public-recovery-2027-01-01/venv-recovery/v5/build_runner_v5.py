"""Construct integration from pinned V4 source; fail on any anchor change."""
from pathlib import Path
import hashlib, sys
p=Path(sys.argv[1]);s=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='e129a45c05ad682061859a96645ec097addc6b40e9e1190db3724cee9d895e63'
s=s[:s.index('def main():')]
def sub(old,new):
 global s
 if s.count(old)!=1:raise ValueError('anchor mismatch: '+repr(old[:120]))
 s=s.replace(old,new,1)
sub("print('EXEC',list(map(str,cmd)),flush=True); subprocess.run(list(map(str,cmd)),check=True,**kw)","print('EXEC',list(map(str,cmd)),flush=True); completed=subprocess.run(list(map(str,cmd)),**kw)\n if completed.returncode==75:raise SystemExit(75)\n completed.check_returncode()")
# GRN exact stage hooks + per-case metadata, single GPU worker.
sub(" env={**os.environ,'PYTHONPATH':str(src),'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'}\n # Separate text encoder subprocess on GPU1; exact checkpoint-derived conditioning."," env={**os.environ,'PYTHONPATH':str(HERE)+os.pathsep+str(src),'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'}\n # Separate text encoder subprocess on GPU1; exact checkpoint-derived conditioning.")
sub(" env['GRN_TEXT_CACHE']=str(base/'text_cache')\n for cid,video,prompt,reprompt in pending:",""" env['GRN_TEXT_CACHE']=str(base/'text_cache')
 from patch_grn_v5 import patch
 backbone=src/'grn/official_edit_stage_lora/backbone.py'
 backbone.write_text(patch(backbone.read_text()))
 launcher=HERE/'exact_worker.py'
 env['CUDA_VISIBLE_DEVICES']='0'
 for cid,video,prompt,reprompt in pending:
  if soft_limit():raise SystemExit(75)
  env['BENCH_GRN_CASE_JSON']=json.dumps({'case':cid,'input_sha256':sha(inp/video),'prompt':prompt,'reprompt':reprompt,'seed':1234,'steps':50,'source_commit':SOURCE['grn'][1],'checkpoint_sha256':sha(ckpt)},sort_keys=True)""")
sub("run([exe,script,'--checkpoint_path',ckpt","run([exe,launcher,script,'--checkpoint_path',ckpt")
# Dream common fixed prompt text encode and one-GPU isolated worker.
sub(" env={**os.environ,'PYTHONPATH':str(src),'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'}\n # Use exact publisher generation script."," env={**os.environ,'PYTHONPATH':str(HERE)+os.pathsep+str(src),'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'}\n # Use exact publisher generation script.")
start=s.index(' # Device split: T5 uses GPU1;')
end=s.index(" for cid,video,ref,description in CASES['dream']:",start)
s=s[:start]+""" # Exact common prompt is produced by separate preencoder on physical GPU1.
 from patch_dream_v5 import patch
 mod=src/'dreamidv_wan/wan_swapface.py'
 mod.write_text(patch(mod.read_text()))
 ctx=base/'shared-context.pt'
 remote=GitHubSync()
 if remote.restore('dream/shared-context',ctx) is None:
  run([exe,HERE/'dream_preencode_v5.py',wan,ctx],cwd=src,env={**env,'CUDA_VISIBLE_DEVICES':'1'},timeout=1800)
 env.update(BENCH_DREAM_CONTEXT=str(ctx),BENCH_DREAM_CONTEXT_SHA256=sha(ctx),CUDA_VISIBLE_DEVICES='0')
 launcher=HERE/'exact_worker.py'
"""+s[end:]
sub("  target=case_dir/'output.mp4';t=time.monotonic()\n  run([exe,launcher,src/'generate_dreamidv_dwpose.py'","""  target=case_dir/'output.mp4';t=time.monotonic()
  if soft_limit():raise SystemExit(75)
  env['BENCH_DREAM_CASE_JSON']=json.dumps({'case':cid,'input_sha256':sha(prepared),'reference_sha256':sha(inp/ref),'context_sha256':sha(ctx),'prompt':'chang face','seed':42,'steps':20,'frame_num':21,'sample_fps':12,'requested_size':'832*480','source_commit':SOURCE['dream'][1],'checkpoint_sha256':sha(ckpt/'dreamidv.pth')},sort_keys=True)
  run([exe,launcher,src/'generate_dreamidv_dwpose.py'""")
sub("publisher checkpoint; T5 GPU1, DiT/VAE GPU0; length-aware chunked SDPA fallback","publisher checkpoint; isolated T5 GPU1 subprocess, DiT/VAE physical GPU0; length-aware chunked SDPA fallback")
# Kiwi uses exact V5 adapter, with source hook appended after V4 device patch.
sub(" compile(code,str(f),'exec');f.write_text(code)\n env={**os.environ,'PYTHONPATH':str(local)+':'+str(src)"," from patch_kiwi_v5 import patch\n code=patch(code)\n compile(code,str(f),'exec');f.write_text(code)\n env={**os.environ,'PYTHONPATH':str(HERE)+os.pathsep+str(local)+os.pathsep+str(src)")
sub("HERE/'kiwi_adapter_v4.py'","HERE/'kiwi_adapter_v5.py'")
# Give each case a fresh mutable source tree; reuse a stage-specific environment.
sub("base=ROOT/name; base.mkdir(parents=True,exist_ok=True)", "base=ROOT/name/CASES[name][0][0]; base.mkdir(parents=True,exist_ok=True)")
sub("p=base/'env'; exe=p/'bin/python'", "p=base.parent/'env'; exe=p/'bin/python'")
sub("if packages:run([exe,'-m','pip','install','--disable-pip-version-check',*packages],timeout=1800)", """if packages:
  signature=hashlib.sha256(json.dumps(packages).encode()).hexdigest()
  marker=p/('deps-'+signature+'.ok')
  if not marker.exists():
   links=[]
   for wheel_dir in sorted(Path('/kaggle/input').glob('**/wheels')):
    if wheel_dir.is_dir():links+=['--find-links',str(wheel_dir)]
   run([exe,'-m','pip','install','--disable-pip-version-check',*links,*packages],timeout=1800)
   marker.write_text(signature)""")

# Preserve a validated remote final result so re-entry doesn't rerun work.
s+='''
from offvm_sync import GitHubSync,soft_limit
from cached_assets import install_cache_lookup
from session_guard import install_result_sync
def restore_result(stage_name,cid):
 sync=GitHubSync()
 data=sync.get(f'{stage_name}/{cid}/receipt.json')
 if data is None:return False
 record=json.loads(data)
 assert record['model']==stage_name and record['case']==cid and record['status']=='ok'
 target=(OUT/record['file']).resolve()
 assert target.is_relative_to((OUT/stage_name/cid).resolve())
 recovered=sync.restore(f'{stage_name}/{cid}/output.mp4',target)
 if recovered is None or recovered['sha256']!=record['sha256'] or sha(target)!=record['sha256']:raise RuntimeError('remote output receipt mismatch')
 save(record,OUT/stage_name/cid/'receipt.json')
 assert case_ok(stage_name,cid)
 print('RESTORED_COMPLETED_CASE',stage_name,cid,record['sha256'],flush=True)
 return True

def main():
 p=argparse.ArgumentParser();p.add_argument('--stage',required=True,choices=tuple(SOURCE));p.add_argument('--case',required=True);p.add_argument('--cache-root',action='append',required=True);args=p.parse_args()
 # D01 already fully verified; only the 8 unfinished public tests are eligible.
 pending=[c for c in CASES[args.stage] if c[0]==args.case and c[0]!='D01']
 if len(pending)!=1:raise RuntimeError('not a pending eligible case')
 CASES[args.stage]=pending
 if len(hw())!=2 or not all('T4' in x for x in hw()):raise RuntimeError('dual T4 required')
 if restore_result(args.stage,args.case):return
 ROOT.mkdir(parents=True,exist_ok=True);OUT.mkdir(parents=True,exist_ok=True)
 install_cache_lookup(sys.modules[__name__],args.cache_root)
 if args.stage!='kiwi':install_result_sync(sys.modules[__name__])
 if soft_limit():raise SystemExit(75)
 stage(args.stage)
 assert case_ok(args.stage,args.case)
if __name__=='__main__':main()
'''
compile(s,'run_public_video_v5.py','exec')
Path('run_public_video_v5.py').write_text(s)
