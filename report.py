import json,csv,hashlib,zipfile,datetime,statistics,os
from pathlib import Path
R=Path(__file__).resolve().parent
prompts=json.loads((R/'prompts.json').read_text())
if (R/'sit-classes.json').exists():prompts+=json.loads((R/'sit-classes.json').read_text())
queue=json.loads((R/'benchmark-queue.json').read_text()) if (R/'benchmark-queue.json').exists() else []
all_rows=[];models=[]
for p in sorted((R/'results').glob('*/model.json')):
 m=json.loads(p.read_text());models.append(m)
 rp=p.parent/'results.jsonl'
 if rp.exists():
  for line in rp.read_text().splitlines():
   r=json.loads(line);im=R/r['image']
   assert im.exists() and hashlib.file_digest(im.open('rb'),'sha256').hexdigest()==r['sha256'],im
   all_rows.append(r)
md=['# GenFirst — fixed image-generation benchmark', '',f'Updated {datetime.datetime.now(datetime.timezone.utc).isoformat()} UTC.','', '## Method','', 'The original 50 text prompts and 50 class IDs remain unchanged. Three completed EiT variants used all 50; on Dec 28 the user shortened VLM-NLL and every remaining checkpoint to the first 20 fixed cases. Compare P01–P20 within text models and S01–S20 within class models. Additional already-generated outputs are retained as supplemental results. Seed 42, target 512×512 where supported, original PNG, no prompt rewriting, no upscaling. SiT native resolution is 256 or 512 depending on checkpoint. Each architecture uses its published sampler settings; measured setup/load time is separated from inference. CPU results are **not** publisher GPU benchmarks. Kaggle results explicitly use Tesla T4 FP16, synchronized generation timing; never treat GPU and CPU timings as same hardware. Original GPU rows and pinned verification metadata are preserved per checkpoint. GenFirst SiT is class-conditional and must be reported separately, not as a text-to-image model.','', '## Official release','', '- [GenFirst publisher model card](https://huggingface.co/ByteDance-Seed/GenFirst), pinned revision `5a2fdd943c444e2b019cab922e0391bf8f9163c3`.','- [Publisher code](https://github.com/ByteDance-Seed/GenFirst), pinned commit `138509545c1adcec14da7638c0fe3539ff962821`.','- Weight license CC BY-NC 4.0; code MIT. Raw prior+optimizer checkpoints are 21.368 GB (EiT T2I A/B), 23.684 GB (Joint SFT). The CPU evaluation extracts EMA tensor records only via HTTP ranges, verifies selected records with PyTorch ZIP CRC32, converts float weights to BF16. This does not verify the whole 21–24 GB archive SHA-256.','- Published GenEval/DPG (not local scores): A 0.8987/82.60; B 0.8920/82.06; Joint SFT 86.57/72.68 on publisher scale.','', '## Measured CPU and Kaggle GPU results','', '| Model | Device | Images | Total generation seconds | Median seconds/image | Peak RSS MiB | Peak allocated GPU MiB |','|---|---|---:|---:|---:|---:|---:|']
for m in models:
 rows=[r for r in all_rows if r['tag']==m['tag']]
 device=m.get('hardware',{}).get('device','CPU')
 peak_gpu=max((r.get('peak_vram_allocated_mib',0) for r in rows),default=0)
 gpu=f'{peak_gpu:.1f}' if peak_gpu else 'N/A'
 md.append(f"| {m['tag']} | {device} | {len(rows)} | {sum(r['total_seconds'] for r in rows):.2f} | {statistics.median(r['total_seconds'] for r in rows):.2f} | {max(r['peak_rss_mib'] for r in rows):.1f} | {gpu} |" if rows else f"| {m['tag']} | {device} | 0 | N/A | N/A | N/A | N/A |")
if not models:md.append('| No completed model load yet | 0 | N/A | N/A | N/A |')
if queue:
 md += ['','## Planned coverage (actual completed / expected)','', '| Checkpoint | Conditioning | Native / target side | Generated | Status |','|---|---|---:|---:|---|']
 for q in queue:
  n=sum(r['tag']==q['tag'] for r in all_rows)
  status='complete' if n>=q['expected_count'] else ('in progress' if n else 'pending')
  if q.get('deferred'):status='deferred by user (download blocked; no inference)'
  if q['tag'].startswith('sefi-') and n==0:
   status='gated at initial access probe; pending authorized access'
   if (R/'sefi-access-probe.json').exists():
    probes=json.loads((R/'sefi-access-probe.json').read_text())
    if any(x['repo'].lower()==q['repo'].lower() and x['access_granted'] for x in probes):status='authorized weight request; inference not yet completed'
  if q['tag'] in ('sefi-1b-turbo','sefi-2b-base','sefi-2b-turbo') and n==0 and (R/'sefi-download-blockers.json').exists():
   status='blocked: official weights redirect to user-prohibited CDN; no inference'
  if q['tag'] in ('sefi-1b-turbo','sefi-2b-base','sefi-2b-turbo') and n==0 and (R/'modelscope-sefi-delivery.json').exists():
   status='ModelScope original weight range verified; download/inference pending'
  md.append(f"| {q['tag']} | {q['condition']} | {q['native_resolution']} | {min(n,q['expected_count'])}/{q['expected_count']}{' (+%d supplemental)' % (n-q['expected_count']) if n>q['expected_count'] else ''} | {status} |")
 md+=['',f"Planned coverage: {sum(min(sum(r['tag']==q['tag'] for r in all_rows),q['expected_count']) for q in queue)}/{sum(q['expected_count'] for q in queue)}. Total verified originals (including supplemental): {len(all_rows)}. Active scope excludes {sum(q['expected_count'] for q in queue if q.get('deferred'))} temporarily deferred cases; active coverage {sum(min(sum(r['tag']==q['tag'] for r in all_rows),q['expected_count']) for q in queue if not q.get('deferred'))}/{sum(q['expected_count'] for q in queue if not q.get('deferred'))}.", '', 'The revised shared comparison uses exactly P01–P20 for text models and S01–S20 for class-only SiT. All original P21–P50 results from completed runs are preserved. These two groups are not conflated. SeFi official Base checkpoints use 50 steps and CFG 4; Turbo uses four steps and CFG 1. Initial protected file probes returned HTTP 401 for all four; later authorized read-only checks returned HTTP 302 for all four. No result is counted without a verified native output. Sources: https://huggingface.co/SeFi-Image and https://github.com/jmliu206/SeFi-Image.'] 
if (R/'modelscope-sefi-delivery.json').exists():
 md += ['', '## Official ModelScope delivery recheck', '', 'The user revoked both Hugging Face tokens and forbids using that service and its CDN. Both ModelScope endpoints list all six original/Diffusers variants; the native checkpoint SHA-256 metadata matches the previously recorded releases. ModelScope.cn returned HTTP 206 and valid safetensors header bytes for every original transformer file with no redirects. ModelScope.ai redirects to its own cdn-lfs-ap-1.modelscope.ai, one actual range verified HTTP206. No HF or blocked host contacted. Full-file hash verification is mandatory before inference. Local 1B Turbo download and Kaggle 2B GPU runs are separate from prior CPU results. [ModelScope delivery evidence](modelscope-sefi-delivery.json).']
if (R/'setup-validation.md').exists():md+=['','## Verified setup','',(R/'setup-validation.md').read_text()]
md+=['','## Fixed prompts and original outputs','']
for p in prompts:
 md += [f"### {p['id']} — {p['category']}", '',f"**Exact input:** {p['prompt']}",'', '**Inspect:** '+', '.join(p['checks'])+'.','']
 rows=[r for r in all_rows if r['id']==p['id']]
 for r in rows:md += [f"- **{r['tag']}** — {r['total_seconds']:.2f} seconds, seed {r['seed']}, {r['steps']} steps, {r['bytes']:,} bytes, SHA-256 `{r['sha256']}`. [Original PNG]({r['image']}).",f"![{p['id']} {r['tag']}]({r['image']})",'']
 if not rows:md+=['- Pending actual inference; no image artificially supplied.','']
md+=['','## Limitations','', 'This is a fixed-prompt qualitative and latency benchmark; it is not the official GenEval/DPG detector-driven suite. Automated prompt-adherence and human visual judgments must be separately labeled. Exact generated outputs will be appended as completed.','']
if (R/'scores.md').exists():md += ['## Visual observations','',(R/'scores.md').read_text()]
(R/'GenFirst-comparison.md').write_text('\n'.join(md))
fields=['tag','id','category','prompt','seed','steps','cfg','resolution','total_seconds','encode_seconds','denoise_seconds','decode_save_seconds','peak_rss_mib','peak_vram_allocated_mib','peak_vram_reserved_mib','precision','image','sha256','bytes']
with (R/'GenFirst-results.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(all_rows)
with zipfile.ZipFile(R/'GenFirst-checkpoint.zip','w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for name in ['modelscope-sefi-probe.json','modelscope-sefi-file-list.json','modelscope-sefi-delivery.json','modelscope-ai-cdn-check.json','download_sefi_modelscope.py','SeFi-2B-native-GPU-20-each.ipynb','SeFi-1B-Base-vs-Turbo-P01-P06.jpg','SeFi-1B-Base-vs-Turbo-P08-P11.jpg','SeFi-1B-Base-vs-Turbo-P13-P16.jpg','SeFi-1B-Base-vs-Turbo-P17-P20.jpg','modelscope-kaggle-delivery-check.json','sefi_kaggle_modelscope_cn_delivery.py','sefi-download-blockers.json','sefi-diffusers-access-probe.json','sefi-eviction-manifest.json','genfirst-final-weight-evictions.json','SeFi-1B-Base-P06-P10.jpg','SeFi-1B-Base-P11-P15.jpg','SeFi-1B-Base-P16-P20.jpg','import_kaggle.py','GenFirst-GPU-remaining-20-each.ipynb','GPU-SiT-S01-S10.jpg','GPU-SiT-S11-S20.jpg','GPU-Joint-P01-P10.jpg','GPU-Joint-P11-P20.jpg','prompts.json','model-cache/GenFirst-EiT-A-inference-manifest.json','extend_prompts.py','pack_inference_checkpoint.sh','benchmark-queue.json','sefi-release-meta.json','sefi-access-probe.json','download_sefi.py','run_sefi.py','run_sefi_queue.sh','setup-validation.md','sit-classes.json','imagenet_classes.txt','run_sit.py','run_sit_queue.sh','run_joint.py','cola-meta.json','sit-meta.log','joint-meta.log','GenFirst-comparison.md','GenFirst-results.csv','eviction-manifest.json','release-meta.json','clip-meta.json','remote_meta.py','extract_ema.py','download_components.py','run_eit.py','run_eit_b.sh','run_shared.sh','download_verified_file.py','extract-b.log','components-b.log','run-eit-b.log','wait_and_run.sh','report.py','scores.md','extract-a.log','components.log','run-eit-a.log']:
  if (R/name).is_file():z.write(R/name,name)
 for p in (R/'results').rglob('*'):
  if p.is_file() and not p.name.endswith(('.resume.pt','.resume.tmp')):z.write(p,p.relative_to(R))
 for p in (R/'weights').glob('*.json'):
  z.write(p,p.relative_to(R))
with zipfile.ZipFile(R/'GenFirst-checkpoint.zip') as z:assert z.testzip() is None
print('Verified rows',len(all_rows),'checkpoint bytes',(R/'GenFirst-checkpoint.zip').stat().st_size)
