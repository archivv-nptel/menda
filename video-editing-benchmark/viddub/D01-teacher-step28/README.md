# VidDub-SFT D01 — independently verified checkpoint 28/48

Status: **partial inference, not a completed video**. The third interactive session ended, but its exact checkpoint and logs persisted. The latest step is 28/48; nine additional denoising steps were recovered since [step 19](../D01-teacher-step19/README.md). All previous student output files remain intact. Original settings remain BF16, 48 steps, CFG 2, seed 0, 81 frames, 512 × 512, 24 fps, dual Tesla T4 model parallel.

| Measurement | Verified value |
|---|---:|
| Saved step | 28 / 48 |
| Cumulative case time | 9311.623s |
| Session GPU sampling elapsed | 2931.058s |
| GPU0 peak memory / utilization | 9565 MiB / 100% |
| GPU1 peak memory / utilization | 7927 MiB / 100% |
| Latest step interval | 283.104 s |
| Checkpoint bytes | 2883992 |

The latent file's BF16 [1,16,22,64,64] tensor hash matches the actual logged step and metadata; exact private recovery archive retained. Checkpoint file SHA-256: `dce0b0504a5cbcd40f2fcf9c8fbaeaa5bfc073a8ac07a711403c610d4cfc9e47`. Tensor SHA-256: `e89e5b6d1ece6229803f5f5a1a301ba37c7dd4556c6dae11553f1d0171829e05`.

- [Verification receipt](verification.json)
- [Actual third-session batch log](teacher-batch.log)
- [Actual per-GPU telemetry](gpu-samples.jsonl)

No lip-sync quality or completed video is claimed. Student D01 is already complete; editing remains 40/90. Resume from step 28 after restoring exact dependencies and weights.
