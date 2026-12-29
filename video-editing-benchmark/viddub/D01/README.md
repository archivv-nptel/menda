# VidDub student — actual D01 dual-T4 inference

**Status: 1/10 student; 0/10 teacher.** Original two-step release BF16, audio CFG 1, seed 0. The teacher is staged, not yet tested. This is a synthetic adult fixture, not a natural recorded speaker or a verified lip-sync score.

| Item | Verified |
|---|---|
| Source | [D01-source.mp4](D01-source.mp4) (81 frames, 512×512, 24 fps, 3.375 s) |
| Target audio | [D01-target.wav](D01-target.wav), original synthetic speech: “Welcome back. This is a speech test.” |
| Output | [D01-student.mp4](D01-student.mp4), 81 frames H.264, 512×512 at 24 fps, 3.375 s, AAC 48 kHz |
| Inference / total wall | 637.94208937 s / 720.36860089 s (includes model loading and validation) |
| GPU0 / GPU1 peak | 9,605 / 11,295 MiB; both reached 100% GPU utilization |
| Original bytes/SHA | 137,018 bytes, `ba6be09bc3acdd4c7fbf110f17201f8d0571820634519f95b69368e38309d74a` |
| Pixel comparison | decoded RGB MAE 1.5778046/255; 1.351999% of image pixels had a channel difference >10; all 81 frames differed |
| Evidence | [original receipt and 692 GPU samples](smoke-receipt.json), [execution log](smoke.log), [contact sheet](contact.png) |

## Configuration and limits

Kaggle interactive, two Tesla T4 GPUs (15,360 MiB each), Python 3.12.3, Torch 2.7.1+cu126, MediaPipe 0.10.21, original code revision `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`. The 39 model/dependency files (30.92 GB) were downloaded from the authorized publisher sources and independently checksum-verified: [receipt](../../viddub-weight-verification.json). No model weights redistributed.

First attempt failed at VAE conv3d, requesting 5.06 GiB on GPU0 with 1.55 GiB free. In the successful run, empty T5 context and VAE ran on GPU1, while DiT/VACE/Whisper/adapter ran on GPU0. Exact full-frame latent transfers, no weight/step/duration changes; PyTorch native BF16 SDPA with 512-query chunks for large unmasked noncausal attention (90 calls), rather than native FA2. BF16 is not native on T4. Both devices had real workloads; their memory is not pooled. The compatibility backend may produce different numerical results from the publisher's FA2 path.

Visual inspection: lower-face shape changes across frames while the original portrait, mug and surrounding scene remain visually stable; some mouth softness is visible. No formal SyncNet score, phoneme-level timing or natural-speaking quality is claimed. The native output, not a preview or reconstructed clip, is linked above.
