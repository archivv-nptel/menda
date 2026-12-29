# VidDub student — actual D05 dual-T4 inference

**Verified:** 5/10 student cases cumulatively; 0/10 teacher. Exact two-step BF16 release, audio CFG 1, seed 0. Scenario: Spanish, prior MMS voice, mild occlusion; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D05-source.mp4](D05-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `41a42184dc5076a51f4013cdc73482100f514969b73907bf45def373175f0837` |
| Target audio | [D05-target.wav](D05-target.wav), es, MMS-TTS es: “Explícame cómo se forma la lluvia.”; SHA-256 `3dce122afe43b341866596eedf4210fa2392b6f811409c97ded0c36894ee9a81` |
| Original output | [D05-student.mp4](D05-student.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 144,748 bytes |
| Output SHA-256 | `03a0bc8602bcaac07c7c92caa4a2137d746cceb4d4981e5e59565932204086f2` |
| Case inference/validation | 678.589670942 s, excludes model load; separate load 67.048115150 s, T5 GPU1 17.256747286 s. |
| Dual T4 | GPU0/GPU1 peak 9,605/8,507 MiB, max utilization 100%/100%, 333 samples, active 160/167. 90 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 1.58032792/255; 1.148539% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99995568; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

The dark rectangular moving occluder is retained in the same relative position in all four sampled source/output frames, while the mouth closes noticeably at frame 25 and opens again at frame 50. The mug, hands, clothing, portrait identity and window background remain visually stable. The occluder obscures part of the lower face and some lip texture is soft; no claim of reliable occluded-phoneme synchronization is made.

![Matched source and original VidDub output](contact.png)

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality, and no teacher comparison yet. Original checkpoint ZIP 1,391,902 bytes, SHA-256 `8b8ddc09b444660de73a102f95be8692bf7abc8f8f991c3e448b66aebead9aa3`, CRC and all success output hashes checked. No weights published.
