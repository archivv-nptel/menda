# VidDub student — actual D02 dual-T4 inference

**Verified:** 2/10 student cases cumulatively; 0/10 teacher. Exact two-step release BF16, audio CFG 1, seed 0, identical input duration, resolution and model weights to D01. D02 isolates fast English consonants under a camera zoom using a fictional synthetic adult portrait.

| Item | Measured or verified |
|---|---|
| Input video | [D02-source.mp4](D02-source.mp4), 81 frames, 512×512, 24 fps, 3.375 s; SHA-256 `522dc7f6aed44367fc610ec466eda2a62960805c14815436ac57bb981ffe3019` |
| Input audio | [D02-target.wav](D02-target.wav), original Flite speech: “Quick bright birds fly over blue fields.” SHA-256 `2bd36d319f2f347b4ab24503f43776ff81e7f5ebdeca027e4b9328779095e24c` |
| Original model output | [D02-student.mp4](D02-student.mp4), 81 H.264 frames, 512×512, 24 fps, 3.375 s, AAC 48 kHz / 3.370667 s, 364,831 bytes |
| Output SHA-256 | `05acde83dbed5220dc0f3aabd8e7c81b24741e28f548ac72f671b918805cce7e` |
| Measured case inference | 692.55340264 s (per-case inference and validation, excludes model load); 0.00487× real-time for a 3.375 s clip. Actual separate model load 76.334408615 s including T5 GPU1 19.763696050 s. |
| Dual GPU evidence | GPU0 peak 9,605 MiB, GPU1 peak 8,507 MiB; both reached 100% utilization, 340 samples; GPU0/1 active in 159/165 samples. 90 bounded unmasked SDPA calls, generative window logged. |
| Pixel differences | Decoded RGB MAE 2.1320713/255; 2.511884% of pixels had any channel difference >10; all 81 frames differed. Independently re-decoded to confirm the receipt. |
| Audio check | Target and output decoded to mono 16 kHz, 54,000 and 53,931 samples; zero-lag Pearson correlation 0.9996135; cross-correlation peak lag 0 ms. This verifies preserved audio signal, not phoneme-level lip-sync. |
| Reproducibility | [Original receipt](receipt.json), [execution log](case.log), [340-sample GPU telemetry](gpu-samples.jsonl), [contact sheet](contact.png), [case runner](run_batch.py), [full batch run log](batch.log), [two-case summary](summary.json). |

## Visual assessment

Mouth opens and changes from the static source at frames 0, 25 and 50, while the zoom, surrounding scene, gaze and identity remain visually consistent in these sampled frames. Some small lower-face texture differences remain. This is a 3.375 s synthetic control, not natural recorded speech; no formal SyncNet/lip-sync score, long-video validation, or teacher comparison is claimed.

![Matched source and original VidDub output contact sheet](contact.png)

## Session recovery and exact configuration

The earlier interactive session ended after the original D01 result was published. A new T4×2 session established that its transient paths were empty; all 39 original official weight/resource files (30,920,561,438 bytes) were restored with the same checksum receipt, and the isolated Python 3.12.3 / Torch 2.7.1+cu126 runtime and actual video decoder, MediaPipe and both-device BF16 SDPA tests passed. D01 was restored from the immutable GitHub output and verified by SHA, **not regenerated**. Then only D02 ran; each new case is retrieved and archived before the next.

Original publisher revision `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`. T5 and VAE GPU1, DiT/VACE/Whisper/adapter GPU0, BF16 emulation with exact independent 512-query chunks for large noncausal unmasked PyTorch SDPA. No model/step/seed/input changes and no duplicate model copies. See [D01](../D01/README.md) and [verified official weight receipt](../../viddub-weight-verification.json). The 2-case original checkpoint ZIP was 518,781 bytes, SHA-256 `5415e4edfd0d809dd5e74bc7f1be1b8d179437b5acb895eb62f94b38112afdd5`; CRC and both outputs checked. No model weights published.
