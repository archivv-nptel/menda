# VidDub student — actual D08 dual-T4 inference

**Verified:** 8/10 student cases cumulatively; 0/10 teacher. Exact two-step BF16 release, audio CFG 1, seed 0. Scenario: English additive noise, camera pan; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D08-source.mp4](D08-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `16a81998b8ea88701c1f7e83ac7c624fc9851a6e8607c3b1ca493120c40af2c1` |
| Target audio | [D08-target.wav](D08-target.wav), en, flite: “The test signal is clear and strong.”; SHA-256 `a1c2e3306863656774bbfb6d1281a468293f5b67492a5b9fd15bf9b8d9cc99f3` |
| Original output | [D08-student.mp4](D08-student.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 339,724 bytes |
| Output SHA-256 | `ccdabc4454db484ad7ca3e2e129df41d1648f2f3bcc98b38b23bcda10fa4f5d1` |
| Case inference/validation | 679.810320691 s, excludes model load; separate load 60.466643402 s, T5 GPU1 18.430293080 s. |
| Dual T4 | GPU0/GPU1 peak 9,605/8,507 MiB, max utilization 100%/100%, 333 samples, active 162/167. 90 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 1.90350356/255; 1.872715% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99958054; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

The original synthetic older male portrait has a hand near the cheek, with a controlled lateral pan. Sampled output frames retain the moving crop, hand, hair, sweater and plain background. The mouth opens in frame 25 and returns toward a closed expression by frame 80, with slight lower-face softness. The noisy target audio is retained, but no formal lip-sync or noise robustness score is available.

![Matched source and original VidDub output](contact.png)

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality, and no teacher comparison yet. Original checkpoint ZIP 2,031,914 bytes, SHA-256 `8911299d84780b2567720a0037a039e07522381cbb4538d48e25256cb8d87fbc`, CRC and all success output hashes checked. No weights published.
