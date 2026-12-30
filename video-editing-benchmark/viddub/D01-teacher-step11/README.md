# VidDub-SFT D01 — 11 of 48 denoising steps preserved

**Status: partial inference, not a completed video.** This is the exact 48-step BF16 teacher run for the same D01 input and target audio as the verified 2-step student. Original input and student output are [here](../D01/README.md).

The original session disconnected after progressing to step 11; a new interactive dual-T4 session recovered the actual on-disk checkpoint using Kaggle's Files-only persistence. We downloaded the actual state, execution log and GPU telemetry and independently checked the BF16 tensor shape, raw tensor SHA-256, complete checkpoint SHA-256, sampler identity and agreement with the execution log. The private recovery archive is not published.

| Measurement | Observed |
|---|---:|
| Completed denoising steps | 11/48 |
| Cumulative case inference | 3609.375528491 s |
| Last step incremental | 307.659 s (rounded log) |
| Step checkpoint size | 2,883,992 bytes |
| GPU0 Tesla T4 peak VRAM | 9,565 MiB |
| GPU1 Tesla T4 peak VRAM | 7,927 MiB |
| Peak observed utilization | 100% on each |
| Telemetry samples per GPU | 1,892 |
| Successful teacher video | No |

The same model-parallel pipeline places the DiT on GPU0, and T5/VAE on GPU1; the second GPU is not expected to participate in every denoising step. The student finished in 637.94 s inference, but a completed teacher latency/quality comparison is not yet available. No claims about final teacher lip sync are made. The remainder will resume from the saved state, with exact original settings unchanged (81 frames, 512×512, 24 fps, seed 0, CFG 2.0, 48 steps), without rerunning student inference.

Evidence: [verification](verification.json), [actual execution log](teacher-batch.log), [GPU telemetry](gpu-samples.jsonl). The raw latent is intentionally retained privately.
