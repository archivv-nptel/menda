# VidDub student — actual D04 dual-T4 inference

**Verified:** 4/10 student cases cumulatively; 0/10 teacher. Exact two-step BF16 release, audio CFG 1, seed 0. Scenario: Bengali, prior MMS voice; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D04-source.mp4](D04-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `282fc0f12593c4ef33baa9fb149016dd8fb397fd5c421dfeb6fb93f7d1881e0c` |
| Target audio | [D04-target.wav](D04-target.wav), bn, MMS-TTS bn: “আমার নাম আর প্রিয় রং কী ছিল?”; SHA-256 `b85fee4549335856db17ba8491a371ac881612cf05879bcf00a0038395aea6a6` |
| Original output | [D04-student.mp4](D04-student.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 415,826 bytes |
| Output SHA-256 | `fb08997d490aa3a85baf6ff1c5e92c45a0e7f0a812b92b16c2f6e320b7579513` |
| Case inference/validation | 679.416805127 s, excludes model load; separate load 75.497653844 s, T5 GPU1 22.364542993 s. |
| Dual T4 | GPU0/GPU1 peak 9,605/8,507 MiB, max utilization 100%/100%, 333 samples, active 160/167. 90 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 2.12386801/255; 2.322463% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99963604; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

The mouth opens at frame 0, narrows at frame 25, and visibly rounds at frame 50 before returning closer to the source at frame 80. The head roll and hand pose, facial identity, clothing, and background remain consistent in the four matched samples. Subtle lower-face texture and jaw contour differences remain; Bengali phoneme-level timing and naturalness have not been formally scored.

![Matched source and original VidDub output](contact.png)

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality, and no teacher comparison yet. Original checkpoint ZIP 1,242,026 bytes, SHA-256 `81af608792fa679f35d6c6241a2b8e9593373420e843ac8af26cab7a3d721d5c`, CRC and all success output hashes checked. No weights published.
