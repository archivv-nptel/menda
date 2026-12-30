# VidDub-SFT teacher — actual D02 dual-T4 inference

**Verified:** 2/10 teacher cases cumulatively; 10/10 student. Exact 48-step BF16 release, audio CFG 2, seed 0. Scenario: English fast consonants, zoom; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D02-source.mp4](../D02/D02-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `522dc7f6aed44367fc610ec466eda2a62960805c14815436ac57bb981ffe3019` |
| Target audio | [D02-target.wav](../D02/D02-target.wav), en, flite: “Quick bright birds fly over blue fields.”; SHA-256 `2bd36d319f2f347b4ab24503f43776ff81e7f5ebdeca027e4b9328779095e24c` |
| Original output | [D02-teacher.mp4](D02-teacher.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 363,063 bytes |
| Output SHA-256 | `607db73f6b8ba6ec0fc57a2b230dac3049845a0e279128297bea32d800b95d35` |
| Case inference/validation | 16912.745521547 s, excludes model load; separate load 81.270904824 s, T5 GPU1 34.814077225 s. |
| Dual T4 | GPU0/GPU1 peak 9,565/8,507 MiB, max utilization 100%/100%, 341 samples, active 152/175. 90 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 2.19635603/255; 2.732049% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99961351; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

At four matched frames the fictional adult face, hand, hair, and background remain recognizable in both outputs. The teacher shows a slightly wider mouth opening around frame 50 and visibly alters the closed-mouth end frame more than the student, but both show broadly similar editing. The sampled frames cannot establish which model aligns fast consonants more accurately. The teacher elapsed time is cumulative across exact checkpoint resumes (including repeated conditioning); telemetry and attention counts report the final resumed batch only, not the whole multi-session run.

![Matched source, original student and teacher outputs](paired-contact.png)

## Paired measured comparison

| Metric | Student (2 steps, CFG1) | Teacher (48 steps, CFG2) |
|---|---:|---:|
| Case inference seconds | 692.553403 | 16912.745522 |
| Source RGB MAE/255 | 2.132071 | 2.196356 |
| Pixels any-channel change >10 | 2.511884% | 2.732049% |

Teacher/student wall ratio 24.4209×. Student original [here](../D02/D02-student.mp4); SHA `05acde83dbed5220dc0f3aabd8e7c81b24741e28f548ac72f671b918805cce7e`. Teacher vs student RGB MAE 1.455387/255. Lower global pixel change is not necessarily better mouth sync. Measured speed winner: student. D01 historical student timing measures inference alone; subsequent cases include validation. Lip-sync quality winner remains unranked without validated phoneme alignment or blind assessment.

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality; paired comparison measures timing and decoded frame differences, not lip-sync accuracy. Original checkpoint ZIP 4,987,026 bytes, SHA-256 `773d6beed01d69bac8841d498c4178bdc0d3fa0ee9171f4d532db784dffef65a`, CRC and all success output hashes checked. No weights published.
