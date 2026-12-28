import sys, pathlib, zipfile, json, hashlib, io, statistics
from PIL import Image
R=pathlib.Path(__file__).resolve().parent
for x in sys.argv[1:]:
 z=zipfile.ZipFile(x)
 assert z.testzip() is None
 tags={n.split('/')[0] for n in z.namelist()}
 assert len(tags)==1
 tag=tags.pop()
 out=R/'results'/tag
 model=json.loads(z.read(f'{tag}/model.json'));rows=[json.loads(s) for s in z.read(f'{tag}/results.jsonl').decode().splitlines()]
 summary=json.loads(z.read(f'{tag}/run-summary.json'));verify=json.loads(z.read(f'{tag}/verification.json'))
 assert model['tag']==tag and model['strict_load'] and model['hardware']['device']=='Tesla T4'
 assert model['publisher_revision']=='5a2fdd943c444e2b019cab922e0391bf8f9163c3' and model['publisher_source_commit']=='138509545c1adcec14da7638c0fe3539ff962821'
 fixtures=json.loads((R/('sit-classes.json' if tag.startswith('sit-') else 'prompts.json')).read_text())[:20]
 ref={r['id']:r for r in fixtures}
 assert len(rows)==20==summary['completed'] and set(ref)=={r['id'] for r in rows}
 assert abs(statistics.median(r['total_seconds'] for r in rows)-summary['median_generation_seconds'])<.00001
 payload=[]
 for r in rows:
  case=ref[r['id']];assert r['tag']==tag and r['seed']==42 and r['steps']==50 and r['prompt']==case['prompt']
  imname=r['image'];assert imname==f"{tag}/{r['id']}.png"
  data=z.read(imname)
  assert hashlib.sha256(data).hexdigest()==r['sha256'] and len(data)==r['bytes']
  with Image.open(io.BytesIO(data)) as im:
   assert im.format=='PNG' and list(im.size)==r['resolution']
   im.verify()
  r['image']=f"results/{tag}/{r['id']}.png"
  payload.append((r,data))
 out.mkdir(parents=True,exist_ok=True)
 for n in ('model.json','verification.json','run-summary.json','cases.json'):
  (out/n).write_bytes(z.read(f'{tag}/{n}'))
 (out/'kaggle-original.jsonl').write_bytes(z.read(f'{tag}/results.jsonl'))
 for r,d in payload: (R/r['image']).write_bytes(d)
 (out/'results.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r,d in payload))
 print(tag,len(rows),summary['median_generation_seconds'],summary['sum_generation_seconds'],max(r['peak_vram_allocated_mib'] for r in rows), 'verified')
