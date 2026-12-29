# CorridorKey 2.0 — controlled matte benchmark fixtures (29 December 2026)

**Status: input preparation only; 0/10 CorridorKey inferences.** Do not count these as edited clips or compare model quality yet. The ten original synthetic input videos and exact ground-truth alpha and clean foreground streams were generated and decoded locally: 480 frames per stream, 1,440 decoded frames in total, 512×288, 24 FPS, 2 s each, lossless FFV1. All 30 streams matched their pre-encode raw byte SHA-256 and the [manifest](manifest.json). Source generation plus decode verification took 16.96 s on the local CPU (not model runtime). Full 35-member archive preserved privately for the owner: `corridorkey-10-synthetic-fixtures.zip` (10,896,064 bytes), SHA-256 `7bd9d3b2df8cd6ffb7a6cea659c2fe7492f5df08eecb4047da971cf29caf2a4d`. No real likeness or external media used. These are intentionally simple geometric stress fixtures, not a substitute for natural-motion 4K subject testing.

| ID | Input stress | Ground-truth scoring focus |
|---|---|---|
| CK01 | Moving solid silhouette on green | False opacity, missing opacity, IoU |
| CK02 | Fine radial strands | Fractional alpha MAE |
| CK03 | Rapid motion blur | Fractional alpha and temporal delta error |
| CK04 | Translucent glass-like elliptical foreground | Partial transparency and clean reflection |
| CK05 | Defocused edges | Fractional alpha error |
| CK06 | Moving silhouette on blue | Background leakage and subject stability |
| CK07 | Uneven screen illumination and cast shadow | Background false opacity |
| CK08 | Synthetic green spill on soft edge | Alpha plus clean foreground comparison |
| CK09 | Two intersecting moving subjects on blue | Both-subject retention; no-hint ambiguity |
| CK10 | Mixed fine strands and high-frequency fabric texture | Fine-alpha and texture preservation |

[Generator](generate.py) regenerates lossless source/ground truth; [scorer](score_alpha.py) requires exact matching dimensions, frame count and FPS, and computes normalized alpha MAE/MSE, fractional-edge MAE, background leakage, foreground missing opacity, threshold IoU, and temporal delta MAE. [Identity positive control](scorer-positive-control.json) returned zero errors and IoU=1; separate inverted synthetic alpha negative control yielded MAE 0.625, IoU 0.25 and temporal delta MAE 1.25. These verify the scorer, not the model. To run the source generator from a clean directory, use Python 3 with NumPy, FFmpeg and FFprobe installed.

## Verified remaining source/hardware blockers

- Publisher's [CK2.0 development runtime](https://github.com/nikopueringer/CK2.0_Dev) offers a local-only load path, but its GitHub releases endpoint returned HTTP 200 with zero release assets. Its README describes `weights_and_vfms.tar.gz` (~5.2 GB), excluded from Git; it supplies no permitted downloadable file URL. Required extracted paths include `weights/corridorkey_v2.pt`, `weights/foundation_stats.pt`, and complete `vfms/cradio/`, `vfms/moge/`, and `vfms/rvm/` assets. Confirm the exact checkpoint variant and SHA-256 receipts before loading. The released main [CorridorKey 2.0 repo](https://github.com/nikopueringer/CorridorKey2.0) also requires an RTX 30-series or newer CUDA GPU; Tesla T4 is not supported under that documented requirement.
- [VidDub official manifest](https://github.com/LAW1223/VidDub/blob/175ec80a7b02292c0d374f2c9cdc4374cc1efea8/weights/manifest.json) confirms exact stage/selection but says checksums are distributed in the separate release assets; GitHub release endpoint returned HTTP 200 and zero releases. Matching mirror checksums alone do not independently establish publisher parity. Official release asset hashes or owner-provided authorized model files still needed. The publisher requires 16–20 GB+ CUDA VRAM and the current T4 cards do not have native BF16; a two-device FP16 adaptation would be a new test configuration requiring explicit validation, not equivalent hardware.
- No Hugging Face access or revoked credentials used. No weights downloaded or published. Local computer verified no `nvidia-smi`, 9,967 MiB RAM, ~766 MiB writable workspace free before fixtures. No replacement model claimed.

Next run: place verified licensed weights on compatible GPU; run CK01 first with stock no-hint inference, record model version, precision, time, peak VRAM, model output matte and foreground; validate frame count and exact alpha scoring before running CK02–CK10. Keep native-quality natural-video tests separate. The overall video editing benchmark remains **20/90 actual**; these ten test inputs are prepared, not completed.
