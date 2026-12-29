# VidDub student — actual D06 dual-T4 inference

**Verified:** 6/10 student cases cumulatively; 0/10 teacher. Exact two-step BF16 release, audio CFG 1, seed 0. Scenario: French, prior MMS voice, glasses; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D06-source.mp4](D06-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `e91650bd7bae6c8031f7436f950513181657de702722eb8e4d1e3144fa0f6f74` |
| Target audio | [D06-target.wav](D06-target.wav), fr, MMS-TTS fr: “Explique-moi comment se forme la pluie.”; SHA-256 `8d2f93c6782039430df9c546943608295ee29c05064fbf297104bb56eb09beab` |
| Original output | [D06-student.mp4](D06-student.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 181,688 bytes |
| Output SHA-256 | `e9b1b07b51ed33a65c33eda18a093ac4d04575d8a49e17ec88b65ed5397be4d2` |
| Case inference/validation | 681.629221838 s, excludes model load; separate load 64.973674716 s, T5 GPU1 17.405374900 s. |
| Dual T4 | GPU0/GPU1 peak 9,605/8,507 MiB, max utilization 100%/100%, 334 samples, active 159/168. 90 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 2.40407121/255; 4.369373% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99984330; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

The synthetic older male portrait retains the round glasses, hair, clothing and static background at the sampled frames. Lower-face motion changes from a closed/mildly open mouth to pursed lips at frame 25 and a wider opening at frame 50; the lips and chin appear slightly softened. Sampled stills do not validate timing against French phonemes; no formal lip-sync score.

![Matched source and original VidDub output](contact.png)

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality, and no teacher comparison yet. Original checkpoint ZIP 1,580,008 bytes, SHA-256 `51ab7ed96b578161fb637daaba5992146a2d12bb24f1dd9532df363f4214a9be`, CRC and all success output hashes checked. No weights published.
