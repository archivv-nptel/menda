# VidDub-SFT D01 — verified checkpoint 37/48

**Partial inference; no completed teacher video yet.** The fourth interactive session ended and persisted nine additional steps since [checkpoint 28](../D01-teacher-step28/README.md). Original model and settings are unchanged: BF16, 48 steps, CFG 2, seed 0, 81 frames 512 × 512 at 24 fps, actual model parallel on two Tesla T4 cards.

| Metric | Measured |
|---|---:|
| Verified steps | 37/48 |
| Cumulative case time | 12160.152s |
| Session GPU sampling elapsed | 2869.565s |
| GPU0 peak memory / utilization | 9565 MiB / 100% |
| GPU1 peak memory / utilization | 7927 MiB / 100% |
| Last measured step interval | 290.381s |
| Checkpoint bytes | 2883992 |

Tensor BF16 [1,16,22,64,64] hash matches the actual logged step and metadata. Private recovery archive validated. File SHA-256: `d3e21f93ec6adaf7c40863095de7ea3d857585b7fa90b7f39148f8c08f4a02f8`. Raw tensor SHA-256: `aa72766362ad2869d01ae8fdc2d6c2f42023a826786d0d6a5c2e911e55478c2f`.

[Verification receipt](verification.json) · [Actual fourth-session batch log](teacher-batch.log) · [Actual GPU samples](gpu-samples.jsonl)

Student 10/10 already complete. Overall video editing remains 40/90, no quality claim for teacher until completed. Resume exact checkpoint 37.
