# VidDub-SFT D01 — 44/48 verified denoising steps

30 December 2026, 12:35 IST. The first teacher scenario (clear English, static fictional adult) has progressed from the previously preserved step 37 to step 44. **This is not a finished video**; four denoising steps and decoding remain. The benchmark remains 40/90 completed video-editing cases.

- Same pinned official checkpoint and BF16, 48 steps, audio CFG 2.0, seed 0, 81 frames, 512×512, 24 fps. DiT on T4 GPU0; T5/VAE on T4 GPU1; both cards reached 100% utilization, peaks 9,565 and 7,927 MiB.
- Seven additional actual completed steps (38–44); cumulative case time 14,647.729 seconds. Last full step interval 327.334 seconds. Exact resume from step 37 was verified before the new steps.
- Checkpoint shape [1,16,22,64,64], BF16. File SHA-256 `041c2d2d39f85d2fb90968a60d8022f1887d6020a0f9f0543fb4f719697f22fe`. Raw tensor SHA-256 `9e99329494160f1f95f284672be3fb61fa5ff3ed54f574c468ee364c5be2f78c`. Verified actual bytes, header, tensor, identity and matching sampler log; raw state backed up privately, not published here.
- Kaggle's viewer disconnected; its files-only persistence retained this checkpoint. New interactive session: four hours of T4×2 weekly quota displayed. Restore only missing weights/runtime, then resume from step 44 without regenerating previous denoising steps or the ten already verified student videos.
- The earlier restored-weight receipt format mismatch was resolved by comparing all 39 canonical weight hashes, preserving the new receipt, and restoring the pinned original representation; no model or sampler settings changed.

Evidence: [verification.json](verification.json), [teacher-batch.log](teacher-batch.log), [GPU telemetry](gpu-samples.jsonl). See [step 37](../D01-teacher-step37/README.md) and the [10 completed student cases](../STUDENT-COMPLETE.md).
