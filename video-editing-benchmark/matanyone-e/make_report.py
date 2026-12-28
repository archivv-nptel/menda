from pathlib import Path
from statistics import median
import json,hashlib,zipfile
r=Path('.')
rows=[json.loads(p.read_text()) for p in sorted(Path('results').glob('M*/result.json'))]
assert len(rows)==10
model=json.loads(Path('results/model.json').read_text())
notes={
'M01':('Good','Seated person and wind-blown hair remain largely intact; fine hair strand edges are soft.'),
'M02':('Good','Fast breakdance motion stays tracked; a little blur around hands/hair and subtle edge loss.'),
'M03':('Good','Fox remains tracked during approach; small paw and fur edge losses, snow occlusion remains natural.'),
'M04':('Good','Hands/cup and torso retained across sampled frames; hair has soft edges, cup cutout remains coherent.'),
'M05':('Partial','Robot isolated; watering-can spout fragmented, can body lost and stream disappears.'),
'M06':('Partial','Receding train remains tracked; unwanted platform, people and track/foreground slivers survive.'),
'M07':('Partial','Copper kettle body retained; thin handle partially deleted at top, original green reflection remains.'),
'M08':('Partial','Character/cape retained; violin neck, bow and hair have missing segments and some rail/background carryover.'),
'M09':('Good','Small moving boat tracked with minimal sea leakage; canopy supports intermittently simplified.'),
'M10':('Poor','Main jellyfish body tracked; fine translucent tentacles mostly lost, artifacts and old colors remain.')}
labels={'M01':'Publisher demo: seated person, variable wind-blown hair','M02':'Publisher demo: dancer, fast rotation and limb motion'}
n=sum(x['frame_count'] for x in rows);t=sum(x['model_total_seconds'] for x in rows);e=sum(x['end_to_end_seconds'] for x in rows);d=sum(x['duration_seconds'] for x in rows);fps=n/t
lines=['# MatAnyone-E — video background replacement benchmark','',f'**10/10 scenarios completed**, {n} actual processed frames, {d:.2f}s source footage. All artifact hashes, alpha ZIP CRC/count and video frame counts verified. Model-only {t:.2f}s, end-to-end {e:.2f}s, aggregate model throughput {fps:.2f} fps, peak observed RSS {max(x["peak_rss_mib"] for x in rows):.2f} MiB. No GPU.','',
'## Official model and method','',f'- Publisher: [MatAnyone-E pinned source](https://github.com/Shuyun-Wang/MatAnyone-E/tree/{model["source_revision"]}), official release asset [matanyone_e.pth](https://github.com/Shuyun-Wang/MatAnyone-E/releases/tag/v1.0.0).','- Weight bytes: 125,662,094. SHA-256: `'+model['checkpoint_sha256']+'`; matched official GitHub release digest. Strict load succeeded.',f'- Actual model parameters: {model["params"]:,}. PyTorch {model["torch"]}; CPU BF16 autocast, 8 threads. Short side capped at 480 pixels, exact native timestamps/fps preserved; 10 first-frame warmups. No external model service.','- First-frame mask is the control input; no text prompt. Eight synthetic videos use manual coarse polygon masks, not ground truth. The two official demos use publisher masks.','- Alpha is model-derived; background replacement is conventional compositing from the source RGB and actual alpha, using a fixed distinct gradient. No foreground color decontamination or generated background.','- NTU S-Lab noncommercial research license; do not redistribute weights. The two publisher demo inputs are referenced by pinned source paths; derived outputs and comparison sheets are retained in the private evidence archive, not redistributed publicly.','- Quality labels are visual judgments from first, middle and final frames, not GT-based SAD/MSE or independent human scores. All output videos are silent; no new music was added.','','## Timing and visual results','','| Case | Scenario | Processed resolution | Frames / source s | Model s | E2E s | Model FPS | Quality | Main finding |','|---|---|---|---:|---:|---:|---:|---|---|']
for x in rows:
 c=x['case'];q,obs=notes[c];sub=x.get('subject',labels.get(c,''))
 lines.append(f"| {c} | {sub} | {'×'.join(map(str,x['processed_resolution']))} | {x['frame_count']} / {x['duration_seconds']:.2f} | {x['model_total_seconds']:.2f} | {x['end_to_end_seconds']:.2f} | {x['model_fps']:.2f} | {q} | {obs} |")
lines+=['','## Detailed evidence for each case','']
for x in rows:
 c=x['case'];q,obs=notes[c]
 lines+=[f'### {c} — {x.get("subject",labels.get(c,""))}',f'- Source: `{x["source"]}`; mask: `{x["mask"]}` (SHA-256 `{x["mask_sha256"]}`).',f'- Model-only median frame latency {x["model_median_ms"]:.2f}ms; warmup {x["warmup_seconds"]:.2f}s; average alpha coverage {x["alpha_coverage_avg"]*100:.2f}%.',f'- **{q}.** {obs}',f'- [Measured per-frame timings and artifact hashes](results/{c}/result.json).']
 if c in ['M01','M02']:lines+=['- Publisher example (derived videos retained privately; original inputs available from the pinned official source above).']
 else:lines+=[f'- [Original input]({x["source"]}) · [Exact input mask]({x["mask"]}) · [Model alpha video](results/{c}/alpha-preview.mp4) · [Replacement video](results/{c}/replacement.mp4) · [Green composite](results/{c}/foreground-green.mp4) · [All alpha PNGs](results/{c}/alpha-frames.zip)',f'![Source / alpha / replacement](results/{c}/comparison.jpg)']
 lines+=['']
lines+=['## Verdict','',f'CPU model throughput {fps:.2f} fps is {fps/16:.3f}× a 16 fps source rate, not real-time at this 480p protocol. Strongest in regular opaque subjects (person/fox/boat), weakest in thin detached objects, transparent elements, complex motion and incomplete first-frame masks. Model outputs cannot support a real-time or 4K claim. Subsequent comparisons should use the same inputs and mask conditions where compatible.','', '## Reproduce','','`run_matanyone_cases.py` contains the measured procedure, with exact source revision and checkpoint hash. `benchmark-cases.json` lists all inputs and masks. `contact_report.py` verifies artifact bytes and builds contact sheets from actual representative frames.']
Path('MATANYONE-E-REPORT.md').write_text('\n'.join(lines)+'\n')
# Full private artifact archive with no model weights and without repackaging publisher source inputs.
files=[Path(x) for x in ['MATANYONE-E-REPORT.md','benchmark-cases.json','synthetic-case-manifest.json','publisher-weight-verification.json','run_matanyone_cases.py','contact_report.py','make_report.py','run-cpu.log','restore-install.log','first-frames-contact.jpg','first-mask-contact.jpg','results/model.json']]
for folder in ['input-videos','first-frames','first-masks']:files+=list(Path(folder).glob('*'))
for p in sorted(Path('results').glob('M*')):
 files+=[f for f in p.iterdir() if f.is_file()]
with zipfile.ZipFile('MatAnyone-E-10-scenarios-complete.zip','w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for f in files:z.write(f,f.as_posix())
with zipfile.ZipFile('MatAnyone-E-10-scenarios-complete.zip') as z:assert z.testzip() is None
print('actual',len(rows),n,d,t,e,fps,max(x['peak_rss_mib'] for x in rows));print('archive',Path('MatAnyone-E-10-scenarios-complete.zip').stat().st_size)
