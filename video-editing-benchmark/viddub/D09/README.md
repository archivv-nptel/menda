# VidDub student — actual D09 dual-T4 inference

**Verified:** 9/10 student cases cumulatively; 0/10 teacher. Exact two-step BF16 release, audio CFG 1, seed 0. Scenario: English multiple synthetic faces; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D09-source.mp4](D09-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `29a1a2b97b44384df509ac496e2dd55eae11aa198631ba8a5d76fedd65426329` |
| Target audio | [D09-target.wav](D09-target.wav), en, flite: “One person should be speaking.”; SHA-256 `81d510bad2e0ef5428edb230b0b837628526f6a179dab0867732bbd22f07a497` |
| Original output | [D09-student.mp4](D09-student.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 96,667 bytes |
| Output SHA-256 | `90990c72f0b863a74b75a56e4fbda35b00b5fb033ec2d4d1a326f15239ac82ad` |
| Case inference/validation | 681.723059022 s, excludes model load; separate load 49.462133700 s, T5 GPU1 15.316234219 s. |
| Dual T4 | GPU0/GPU1 peak 9,605/8,507 MiB, max utilization 100%/100%, 334 samples, active 158/169. 90 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 1.34775290/255; 0.623223% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99989404; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

The larger woman portrait changes mouth shape at sampled frames, notably frame 25, and the small inset older male portrait appears visually static; the grey backdrop, mug and framing remain intact. There is some lower-face softness. This suggests the larger face was edited in this composite, not a validated guarantee of speaker selection in arbitrary multi-face footage or formal lip-sync accuracy.

![Matched source and original VidDub output](contact.png)

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality, and no teacher comparison yet. Original checkpoint ZIP 2,134,747 bytes, SHA-256 `82d4836e1be3aea551e3caf780933740ce3ec0770e3497ef9c4186273d2d01fb`, CRC and all success output hashes checked. No weights published.
