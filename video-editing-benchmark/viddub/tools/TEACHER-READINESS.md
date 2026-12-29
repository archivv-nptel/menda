# VidDub-SFT teacher runner — prepared only

The requested 48-step, audio CFG 2.0 teacher runner is generated from the original verified two-step student runner, preserving its exact input cases, 81 frames, 512×512, seed 0, unmasked native SDPA query partition, BF16 dtype and split T5/VAE vs DiT/adapter placement. The checkpoint/log goes to `viddub-teacher-results.zip` and a fresh `viddub-teacher` work directory, never the student folder. Teacher must start from D01; do not copy student receipts.

Publisher source revision `175ec80a7b02292c0d374f2c9cdc4374cc1efea8` declares the `sft_steps` and `sft_audio_cfg` runtime overrides. The prepared script asserts exact 48 steps and CFG 2.0 and compiles locally. **No teacher weights were loaded or inference performed by this preparation.** The actual teacher may require additional memory or time, and any failure must be preserved and reported rather than claimed as completion.

```sh
python prepare_teacher_runner.py ../D04/run_batch.py ./teacher_runner.py
```

The checked-in `teacher_runner_prepared.py` is the exact generated file, SHA-256 `da2aefea8db0634a59018391ef114eab0efcc7d6d1fd7afe146b0c86085aacbb`. Use only after the student suite completes and the currently active GPU case is archived. Run a single case in the existing interactive notebook, preserving each real original output and receipt before starting the next. No teacher speed estimate is presented as measurement.
