# VidDub-SFT teacher D01: first real denoising checkpoint (partial only)

2026-12-30 05:32 IST. The previous interactive session ended with no recoverable teacher output. No completed student case was rerun. Files-only persistence was enabled. All 39 official checkpoint/dependency files (30,920,561,438 bytes) were restored and hash-verified in 597.151 s; exact isolated Python 3.12.3 / PyTorch 2.7.1+cu126 environment restored. Both original Tesla T4s (15,360 MiB reported each) passed BF16 SDPA and the scheduler round-trip probe. All ten existing student output files were recovered from pinned repository commit `60ad687c2ebe5be034a0f1709f2f713b2a593989` and verified against the original summary SHA-256 `d4ca23dcf570b478bf621e45801f68c815fe17dbf84b72a8375960a217009cb4`, without inference.

The official teacher D01 English static case then ran the pinned 48-step, CFG 2.0, BF16 model (not a student or reduced-step approximation). The same native 81-frame 512x512 input and target speech are in [D01](../D01/README.md). Model load 63.147126 s; T5 on GPU1 26.464859 s; VAE GPU1 and DiT GPU0. Real bounded exact SDPA used 512-query chunks at Q/K shape `[1,12,22528,128]`. 

## Independently verified checkpoint

| Field | Actual result |
| --- | --- |
| Completed step | 1 / 48 |
| Cumulative case time, includes conditioning | 535.743348 s |
| Latent tensor | BF16 `[1,16,22,64,64]` |
| File size | 2,883,992 bytes |
| File SHA-256 | `bbfafd88c775cce1745bb3bf5cb5654063d8c842f0ca0c9fecaf706555aa5930` |
| Raw tensor SHA-256, identical to logged hash | `2ab07fac89ff58f0965f6272ecf23d2ee47283e433ecd729378a3765350f5928` |
| GPU0 peak usage / utilization | 9,565 MiB / 100% |
| GPU1 peak usage / utilization | 7,927 MiB / 100% |
| GPU log samples | 329 per GPU, 669.566327 s observed |

Independent verification parsed the safetensors header and checked raw BF16 payload length, shape, tensor hash, and step/time in the saved inference log. The intermediate latent itself is retained privately for recovery; this repository includes only the non-weight evidence. See [verification](verification.json), [actual teacher log](teacher-batch.log), and [actual GPU samples](gpu-samples.jsonl). Neither a complete teacher video nor lip-sync score exists at this checkpoint. The previous student baseline remains 10/10; editing suite is still 40/90 complete, 50 actual cases outstanding.
