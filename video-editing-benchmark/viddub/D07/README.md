# VidDub student — actual D07 dual-T4 inference

**Verified:** 7/10 student cases cumulatively; 0/10 teacher. Exact two-step BF16 release, audio CFG 1, seed 0. Scenario: English pause and low lighting; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D07-source.mp4](D07-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `4db8121b9a2fcbda04008f5831bae8bc41c224c2f6ef15c09155b1c3791c9907` |
| Target audio | [D07-target.wav](D07-target.wav), en, flite: “Stop. Now, please continue.”; SHA-256 `256f72677fa076942b2f2cb3691a1edcff89ecb82c3c3b90e10ec65560dc682a` |
| Original output | [D07-student.mp4](D07-student.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 100,055 bytes |
| Output SHA-256 | `57bc8abb622ece67604bb5be8dda4d11aaa604aec7738d21e0a7236da323a32d` |
| Case inference/validation | 683.537762844 s, excludes model load; separate load 65.894503953 s, T5 GPU1 28.523135705 s. |
| Dual T4 | GPU0/GPU1 peak 9,605/8,507 MiB, max utilization 100%/100%, 335 samples, active 161/170. 90 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 1.27107178/255; 0.743758% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99988200; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

The darker scene, window, teal sweater, hands, mug and static framing remain stable in the sampled frames. The original broad smile changes to a more closed mouth at frames 25 and 80, with an opening at frame 50; lower-face texture is slightly smoothed. Still frames do not establish whether the pauses align to the words; no formal lip-sync score.

![Matched source and original VidDub output](contact.png)

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality, and no teacher comparison yet. Original checkpoint ZIP 1,685,660 bytes, SHA-256 `ff731636cb7181117f4edf22b7fdc4b175376b3f7e597e2ef7d0f69ad4ef7930`, CRC and all success output hashes checked. No weights published.
