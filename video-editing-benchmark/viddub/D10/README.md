# VidDub student — actual D10 dual-T4 inference

**Verified:** 10/10 student cases cumulatively; 0/10 teacher. Exact two-step BF16 release, audio CFG 1, seed 0. Scenario: Silence negative control, static; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D10-source.mp4](D10-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `e91650bd7bae6c8031f7436f950513181657de702722eb8e4d1e3144fa0f6f74` |
| Target audio | [D10-target.wav](D10-target.wav), none, silence: “(silence)”; SHA-256 `c1e6c6f584daa00a7f266fee038298524971cd4bce6991def30219c4d87f5b4e` |
| Original output | [D10-student.mp4](D10-student.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 115,171 bytes |
| Output SHA-256 | `cec7f1be48b2c88e93883703444a30a83da860cbb8a0e45d694589174b29464f` |
| Case inference/validation | 682.692063869 s, excludes model load; separate load 74.488472896 s, T5 GPU1 40.878913317 s. |
| Dual T4 | GPU0/GPU1 peak 9,605/8,507 MiB, max utilization 100%/100%, 335 samples, active 160/169. 90 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 1.88776534/255; 2.852160% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Audio correlation N/A (zero variance or silence). Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

Both decoded target and generated audio are exactly zero (54,000 and 53,931 mono 16 kHz samples respectively), so correlation is undefined. The synthetic older male portrait retains glasses and scene; lips appear nearly closed throughout sampled frames, with small changes to the lower face and some softness despite the silent target. This is not proof of complete suppression of lip movements; all 81 decoded output frames differ and there is measurable pixel drift. No formal phoneme or lip-sync score.

![Matched source and original VidDub output](contact.png)

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality, and no teacher comparison yet. Original checkpoint ZIP 2,257,038 bytes, SHA-256 `4a9df08a43872abc6ac9d0ff7f11ae0d86d0ca66cd9b67ba11f5e7af78339a20`, CRC and all success output hashes checked. No weights published.
