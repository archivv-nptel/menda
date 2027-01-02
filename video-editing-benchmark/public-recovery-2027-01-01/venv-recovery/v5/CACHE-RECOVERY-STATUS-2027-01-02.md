# Video editing benchmark recovery — January 2, 2027

## Verified CPU model cache (all four succeeded, private)

| Notebook output version | Model subset | Verified files | Exact bytes | CPU execution time |
|---|---|---:|---:|---:|
| [391685982](https://www.kaggle.com/code/rejoansardar/notebookdb2e1be96d?scriptVersionId=391685982) | DreamID-V, Wan VAE and UMT5 | 10 | 19,097,913,106 | 144.1 s file verification (additional notebook output upload time excluded) |
| [391687989](https://www.kaggle.com/code/rejoansardar/private-video-benchmark-cache-grn-editor?scriptVersionId=391687989) | GRN Stage-LoRA, HBQ, tokenizer | 5 | 12,366,879,976 | 116.7 s |
| [391693341](https://www.kaggle.com/code/rejoansardar/private-video-benchmark-cache-kiwi-transformer?scriptVersionId=391693341) | Kiwi 5B transformer | 2 | 9,999,660,456 | 87.6 s |
| [391695013](https://www.kaggle.com/code/rejoansardar/private-video-benchmark-cache-kiwi-remaining?scriptVersionId=391695013) | Kiwi Qwen, VAE, processor, scheduler, remaining files | 33 | 10,416,048,859 | 99.5 s |
| **Total** | All public recovery checkpoints | **50** | **51,880,502,397** | Separate CPU versions |

Each version was verified successful and its private output has `verified-cache/CACHE_COMPLETE.json` and `receipts.json`. The GRN output includes 14/14 downloaded direct dependency wheels with a separate wheel receipt. The GRN and Wan T5 checkpoints share identical SHA-256 `7cace0da2b446bbbbc57d031ab6cf163a3d59b366da94e5afe36745b746fd81d` and the cache lookup permits this alias only after verifying SHA-256 and byte length. All four private outputs are attached to the benchmark notebook; no GPU quota was used for caching. The model cache is not a benchmark result and does not add to the completed-case count.

## V5 runner verification

Source commit `65ab4542287d0b2c53dcd150bc2ad96a63431fb2`, all 16 pinned files checked against Git blob SHA. Guarded Dream, GRN and Kiwi hooks compile against pinned publisher source. Offline mock tested chunked, index-last upload and restore of a 9 MiB payload and corrupt chunk rejection; cache test confirms identical shared checkpoint alias and rejects content tampering. Single-case runner separates text encoder/synthesis for Dream and GRN; exact checkpoint state and metadata are retained, with the 34-minute soft-exit and 60-second telemetry guards. This is not a claim of measured GPU correctness, parity, or parallel throughput. The first GPU run must prove the new path's runtime.

## Status as of 08:32 IST

- Video editing: **44/55** verified; 8 unfinished public tests (Dream 2, GRN 3, Kiwi 3) plus 3 gated DirectSwap.
- Model scorecard: 50/57 fully complete; no new completed case during recovery preparation.
- Next: authenticated CPU off-VM roundtrip from Kaggle, then exactly one D02 GPU worker, only parallel after empirical safe-memory and resume checks.
- CPU/GPU cells prepared and notebook session off; the dedicated Kaggle secret entry is still pending. No credentials are embedded in code or in this report.
