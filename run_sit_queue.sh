#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tag="${1:?sit-256-80ep, sit-256-480ep, sit-256-800ep, sit-512-80ep, sit-512-400ep}"
case "$tag" in
 sit-256-80ep|sit-256-480ep|sit-256-800ep) res=256; vae=e2e-f16d32;;
 sit-512-80ep|sit-512-400ep) res=512; vae=e2e-f16d32-nodecft;;
 *) exit 2;;
esac
epoch="${tag#sit-$res-}"
path="class-conditional/imagenet${res}/eit-imagenet${res}-${epoch}.pt"
export PYTHONPATH="$PWD/deps" OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
PY=../asr-benchmark/.venv/bin/python
if [ ! -s "weights/$tag-bf16.pt" ]; then
 "$PY" -u extract_ema.py "$path" "weights/$tag-bf16.pt" >"extract-$tag.log" 2>&1
fi
"$PY" -u download_verified_file.py "vae/$vae/$vae.pt" "vae/$vae/$vae-latents-stats.pt" >>"components-$tag.log" 2>&1
"$PY" -u run_sit.py --checkpoint "weights/$tag-bf16.pt" --vae "weights/$vae.pt" --stats "weights/$vae-latents-stats.pt" --tag "$tag" --limit 20 --steps 50 --mode ode >>"run-$tag.log" 2>&1
python3 report.py
