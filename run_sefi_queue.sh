#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tag="${1:?1b-base|1b-turbo|2b-base|2b-turbo}"
export PYTHONPATH="$PWD/deps:$PWD/sefi-source" OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
PY=../asr-benchmark/.venv/bin/python
"$PY" -u download_sefi.py "$tag" >> "download-sefi-$tag.log" 2>&1
"$PY" -u run_sefi.py --tag "sefi-$tag" --limit 20 >> "run-sefi-$tag.log" 2>&1
python report.py
