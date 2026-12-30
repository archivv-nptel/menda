# VidDub-SFT D01 — 19/48 denoising steps verified

Partial teacher inference only: no completed teacher video. The previous exact step-11 state was restored on a fresh interactive Kaggle dual-T4 runtime. The new execution log records steps 12–19, and the final persisted state was recovered after the session ended. The checkpoint tensor, its SHA-256, raw BF16 shape, sampler identity and actual execution log agree. The prior verified state and evidence remain unchanged.

| Measurement | Actual |
|---|---:|
| Steps completed | 19/48 |
| Cumulative case inference | 6,554.636004122 s |
| Step 19 incremental | 339.274 s (rounded log) |
| Checkpoint size | 2,883,992 bytes |
| GPU0 peak memory | 9,565 MiB |
| GPU1 peak memory | 7,927 MiB |
| Peak GPU utilization | 100% on each |
| Telemetry observations per card, resumed session | 1,458 |
| Completed teacher video | No |

Exact original settings: 81 frames, 512×512, 24 fps, seed 0, CFG 2.0, 48 steps, BF16. T5 and VAE run on GPU1; DiT on GPU0. Step 12 includes reconditioning after session restart; later measured steps 13–19 are approximately 339–340.5 seconds each. No completed teacher output or formal lip-sync score is yet available.

[Step 11 report](../D01-teacher-step11/README.md) · [Matched D01 student output](../D01/README.md) · [Verification](verification.json) · [Execution log](teacher-batch.log) · [GPU telemetry](gpu-samples.jsonl). The raw recovery latent remains privately backed up.
