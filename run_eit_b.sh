#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/deps" OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
# Must have complete evidence for A before switching.
python3 - <<'PY'
import json
from pathlib import Path
rows=[json.loads(x) for x in Path('results/eit-a/results.jsonl').read_text().splitlines()]
assert len(rows)==50 and len({x['id'] for x in rows})==50
PY
# Local A prior can be evicted after archive; the private cached parts already exist.
python3 - <<'PY'
import json,hashlib
from pathlib import Path
p=Path('weights/eit-a-bf16.pt')
if p.exists():
 m=json.load(open('weights/eit-a-bf16.json'))
 assert p.stat().st_size==m['output_bytes'] and hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==m['sha256']
 p.unlink()
PY
../asr-benchmark/.venv/bin/python -u extract_ema.py text-to-image/variant-b/eit-t2i-variant-b-512.pt weights/eit-b-bf16.pt >extract-b.log 2>&1 &
p1=$!
../asr-benchmark/.venv/bin/python -u download_verified_file.py vae/e2e-flux-vae-mmdit-l2-t2i-s2/e2e-flux-vae-mmdit-l2-t2i-s2.pt vae/e2e-flux-vae-mmdit-l2-t2i-s2/e2e-flux-vae-mmdit-l2-t2i-s2-latents-stats.pt >components-b.log 2>&1 &
p2=$!
wait "$p1";wait "$p2"
../asr-benchmark/.venv/bin/python -u run_eit.py --checkpoint weights/eit-b-bf16.pt --vae weights/e2e-flux-vae-mmdit-l2-t2i-s2.pt --stats weights/e2e-flux-vae-mmdit-l2-t2i-s2-latents-stats.pt --tag eit-b --limit 50 --steps 50 >run-eit-b.log 2>&1
python3 report.py
