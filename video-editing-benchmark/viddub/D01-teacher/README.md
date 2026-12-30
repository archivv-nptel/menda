# VidDub-SFT teacher — actual D01 dual-T4 inference

**Verified:** 1/10 teacher cases cumulatively; 10/10 student. Exact 48-step BF16 release, audio CFG 2, seed 0. Scenario: English clear, static; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [D01-source.mp4](../D01/D01-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `bf63d58375cf24803a57ae2c5c469c7dcbcac34020c89b167c0fff04052ea8be` |
| Target audio | [D01-target.wav](../D01/D01-target.wav), en, flite: “Welcome back. This is a speech test.”; SHA-256 `1e5e17ef9add9aa9b86e289645f3df0aa737283e32936912567d5e4c303fcc33` |
| Original output | [D01-teacher.mp4](D01-teacher.mp4), h264, 81 frames, 512×512, 24fps, 3.375000 s; aac 48000 Hz, 3.370667 s; 135,914 bytes |
| Output SHA-256 | `300907bb44dff4acb25e9de49fe7c53dc1d8b252b5898214c996e1d8807e1278` |
| Case inference/validation | 16257.831472744 s, excludes model load; separate load 64.554524115 s, T5 GPU1 27.872743887 s. |
| Dual T4 | GPU0/GPU1 peak 9,565/8,507 MiB, max utilization 100%/100%, 789 samples, active 595/179. 360 bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE 1.55247289/255; 1.172511% of pixels any-channel change >10; 81/81 frames differ. |
| Audio check | Zero-lag decoded mono 16 kHz Pearson 0.99988962; best lag 0 ms. This measures audio alignment, not lip sync. Target/output samples 54000/53931. |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

Both teacher and student alter the fictional subject’s mouth while visually retaining the same mug, hands, sweater, hair, and window background across the four sampled frames. Both results look very similar; no defensible quality winner for this single case. Full-frame change is slightly smaller for the teacher, but neither sampled frames nor audio-track alignment establishes phoneme-level lip-sync accuracy. No human listening or formal lip-sync metric was performed.

![Matched source, original student and teacher outputs](paired-contact.png)

## Paired measured comparison

| Metric | Student (2 steps, CFG1) | Teacher (48 steps, CFG2) |
|---|---:|---:|
| Case inference seconds | 637.942089 | 16257.831473 |
| Source RGB MAE/255 | 1.577805 | 1.552473 |
| Pixels any-channel change >10 | 1.351999% | 1.172511% |

Observed case timer ratio 25.4848×; it includes resumed teacher conditioning and validation across sessions, unlike the original student inference-only timer. This is not a pure matched steady-state speed ratio. Student original [here](../D01/D01-student.mp4); SHA `ba6be09bc3acdd4c7fbf110f17201f8d0571820634519f95b69368e38309d74a`. Teacher vs student RGB MAE 0.411607/255. Lower global pixel change is not necessarily better mouth sync. Measured speed winner: student. D01 historical student timing measures inference alone; subsequent cases include validation. Lip-sync quality winner remains unranked without validated phoneme alignment or blind assessment.

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality; paired comparison measures timing and decoded frame differences, not lip-sync accuracy. The final lossless latent checkpoint independently verified all 48 steps, cumulative 16,117.055 s before final decoding; the case receipt ended at 16,257.831 s (140.777 s after the final step). Multiple Kaggle interruptions required model restoration; none of the 48 completed steps was repeated. The four final denoising steps were recovered from step 44. Peak telemetry reflects the final session, not aggregate utilization across all recoveries. Original checkpoint ZIP 2,372,157 bytes, SHA-256 `dc527b8454712b6d2e6c6d059e83c4f3f492af9446cc3284eb8a95814c0ad619`, CRC and all success output hashes checked. No weights published.
