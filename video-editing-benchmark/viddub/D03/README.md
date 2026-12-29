# VidDub student — actual D03 dual-T4 Hindi inference

**Verified:** 3/10 student cases cumulatively; 0/10 teacher. Exact two-step BF16 release, audio CFG 1, seed 0, same 81-frame/512×512 protocol. Fictional synthetic adult portrait with camera pan; natural prior Phonon 40M Hindi Q8 voice.

| Item | Verified / measured |
|---|---|
| Source | [D03-source.mp4](D03-source.mp4), 81 frames, 512×512, 24 fps, 3.375 s; SHA-256 `52fbf8ff34e7696b0cb490d76f1f9b8180106ae3da809c952dd4cfccad32e6ef` |
| Target audio | [D03-target.wav](D03-target.wav), Hindi: “समझाइए कि बारिश कैसे होती है।” (Explain how rain happens.) Original Phonon 40M Hindi Q8 audio; SHA-256 `9eab10b3be12d8bb0df1f1b210cbd1e5d0299dbb1ae019aa9f35bfaff9224abc` |
| Original model output | [D03-student.mp4](D03-student.mp4), 81 H.264 frames, 512×512, 24 fps, 3.375 s, AAC 48 kHz / 3.370667 s, 293,486 bytes |
| Output SHA-256 | `f3bdc93bd29fbde3b40ab76c644e502a611ca00c4c779c0bba95ab5d9552c082` |
| Measured case wall | 675.276787062 s (per-case inference/validation, excludes load); separate model load 70.023789 s, T5 GPU1 18.102368582 s. |
| Dual T4 evidence | GPU0/GPU1 peak 9,605/8,507 MiB; both reached 100%; 331 actual GPU samples, active 160/165; 90 bounded SDPA calls, generative window logged. |
| Pixel differences | RGB MAE 1.75293619/255; 1.209791% pixels any-channel difference >10; all 81 frames differ (independent decoded readback). |
| Audio check | Mono 16 kHz target/output 54,000/53,931 samples, zero-lag Pearson 0.99970821, peak lag 0 ms; verifies preserved signal, not mouth-to-phoneme sync. |
| Evidence | [Receipt](receipt.json), [case log](case.log), [full model/run log](batch.log), [GPU telemetry](gpu-samples.jsonl), [contact sheet](contact.png), [case runner](run_batch.py), [checkpoint summary](summary.json). |

## Visual assessment

Mouth and expression change visibly from the fixed broad source smile: mouth is more closed at frames 0, 50 and 80, with a speaking shape at frame 25. Face identity, sweater, mug, hands and background/pan remain visually consistent in these sampled frames. Some softened mouth detail and changed smile geometry remain. No formal lip-sync accuracy, human-rated Hindi pronunciation, natural-speaker or long-video claim is established by this control.

![Matched source and original VidDub output](contact.png)

## Reproducibility

Kaggle interactive two Tesla T4 (15,360 MiB each), Python 3.12.3, Torch 2.7.1+cu126, original publisher revision `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 official verified files](../../viddub-weight-verification.json). T5 and VAE on GPU1, DiT/VACE/Whisper/adapter on GPU0, original BF16 weights and exact noncausal 512-query partitions where necessary. D01 and D02 were skipped by verified hash before D03. The 3-case atomic checkpoint ZIP was 819,239 bytes, SHA-256 `268ede95838dd81d730ba0a0395e75f2452b7dc499b25ffa27fe08bff670d509`; CRC, all three output hashes, exact paired inputs, frame count and audio verified. No weights published.
