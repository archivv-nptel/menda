# VidDub-SFT teacher — actual D03 dual-T4 inference

**Verified:** 3/10 teacher cases cumulatively; 10/10 student. Exact 48-step BF16 release, audio CFG 2, seed 0. Scenario: Hindi, natural prior Phonon voice; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D03-source.mp4](../D03/D03-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `52fbf8ff34e7696b0cb490d76f1f9b8180106ae3da809c952dd4cfccad32e6ef` |
| Target audio | [D03-target.wav](../D03/D03-target.wav), hi, Phonon 40M Hindi Q8: “समझाइए कि बारिश कैसे होती है।”; SHA-256 `9eab10b3be12d8bb0df1f1b210cbd1e5d0299dbb1ae019aa9f35bfaff9224abc` |
| Original output | [D03-teacher.mp4](D03-teacher.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 291,898 bytes |
| Output SHA-256 | `f44ba6d195f13055246eec9e87b0a277f993ae1d89018918a6dfcb6dc0c375c4` |
| Case inference/validation | 16221.848265771 s, excludes model load; separate load 75.736678933 s, T5 GPU1 31.769016939 s. |
| Dual T4 | GPU0/GPU1 peak 9,565/8,507 MiB, max utilization 100%/100%, 823 samples, active 663/145. 450 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 1.76545830/255; 1.244105% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99970821; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

Four sampled frames show both native outputs preserving the fictional adult, green sweater, cup and warm window-lit table. Teacher has slightly more distinct mouth opening at frame 25; both are similarly closed at frames 50 and 80. No defensible lip-sync quality winner from still frames; source RGB difference and waveform alignment are not semantic mouth-sync scores. Cumulative wall time includes exact recovery segments; final invocation resumed checkpoint 43 and completed 44–48 plus decoding, and the reported GPU samples cover only that final invocation.

![Matched source, original student and teacher outputs](paired-contact.png)

## Paired measured comparison

| Metric | Student (2 steps, CFG1) | Teacher (48 steps, CFG2) |
|---|---:|---:|
| Case inference seconds | 675.276787 | 16221.848266 |
| Source RGB MAE/255 | 1.752936 | 1.765458 |
| Pixels any-channel change >10 | 1.209791% | 1.244105% |

Teacher/student wall ratio 24.0225×. Student original [here](../D03/D03-student.mp4); SHA `f3bdc93bd29fbde3b40ab76c644e502a611ca00c4c779c0bba95ab5d9552c082`. Teacher vs student RGB MAE 1.148547/255. Lower global pixel change is not necessarily better mouth sync. Measured speed winner: student. D01 historical student timing measures inference alone; subsequent cases include validation. Lip-sync quality winner remains unranked without validated phoneme alignment or blind assessment.

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality; paired comparison measures timing and decoded frame differences, not lip-sync accuracy. Original checkpoint ZIP 7,525,506 bytes, SHA-256 `03d81d24d5eda9f86f61a3dd77e3fdecc00c589ffa8bbc9c6e3c8f13ca2d3c22`, CRC and all success output hashes checked. No weights published.
