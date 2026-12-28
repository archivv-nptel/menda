#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
variant="${1:?siglip or vlm-nll}"
case "$variant" in
 siglip) prev=eit-b; prior=shared-latents/siglip/eit-qwenvit-siglip-t2i-512.pt; vaebase=qwenvit-siglip-b256-s2;;
 vlm-nll) prev=eit-shared-siglip; prior=shared-latents/vlm-nll/eit-qwenvit-vlm-nll-t2i-512.pt; vaebase=qwenvit-nlltrunk-s2;;
 *) exit 2;;
esac
tag="eit-shared-$variant"
export PYTHONPATH="$PWD/deps" OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
PREV="$prev" python3 - <<'PY'
import json,os,hashlib
from pathlib import Path
prev=os.environ['PREV']
rows=[json.loads(x) for x in Path(f'results/{prev}/results.jsonl').read_text().splitlines()]
assert len(rows)==50 and len({x['id'] for x in rows})==50
p=Path(f'weights/{prev}-bf16.pt')
if p.exists():
 m=json.load(open(p.with_suffix('.json')))
 assert p.stat().st_size==m['output_bytes'] and hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==m['sha256']
 p.unlink()
PY
# Official checkpoint contains the decoder and unused vision encoder.
# T2I uses only decoder.forward(z); extract precisely its 155 stored tensors.
if [ ! -s "weights/$tag-bf16.pt" ]; then
 ../asr-benchmark/.venv/bin/python -u extract_ema.py "$prior" "weights/$tag-bf16.pt" >"extract-$tag.log" 2>&1
fi
if [ ! -s "weights/$vaebase-decoder.pt" ]; then
 ../asr-benchmark/.venv/bin/python -u extract_ema.py "vae/$vaebase/$vaebase.pt" "weights/$vaebase-decoder.pt" decoder-only >"extract-$vaebase.log" 2>&1
fi
../asr-benchmark/.venv/bin/python -u download_verified_file.py "vae/$vaebase/$vaebase-latents-stats.pt" >>"components-$tag.log" 2>&1
../asr-benchmark/.venv/bin/python -u run_eit.py --checkpoint "weights/$tag-bf16.pt" --vae "weights/$vaebase-decoder.pt" --stats "weights/$vaebase-latents-stats.pt" --tag "$tag" --limit 50 --steps 50 >>"run-$tag.log" 2>&1
python3 report.py
