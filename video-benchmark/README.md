# Video benchmark: FastFrames-S vs Kandinsky 6.0 Lite

**Interim checkpoint — 10 FastFrames-S originals verified; Kandinsky V01 reports SUCCESS in the reduced-resolution notebook log, but the original file and JSONL are not yet retrieved or independently verified.** No paired winner can be determined yet. This folder is independent of the image benchmark in the repository root.

## Matched protocol

Both requested models use the same ten fixed prompts (V01–V10) and seeds (42–51). We preserve actual model output, exact prompts, measured timings, native clip format and visual observations. Both are run on Kaggle interactive notebooks; not a batch version run. Native video lengths/resolutions and generation settings may differ. Timing includes model-specific setup exclusions; comparisons must explicitly identify those differences. The clips are silent for the visual comparison.

- [Apple FastFrames-S official weights](https://huggingface.co/apple/FastFrames-S) — [publisher source](https://github.com/apple-aiml-research/ml-fastframes).
- [Kandinsky 6.0 Lite 5s official weights](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers) — [publisher source](https://github.com/kandinskylab/kandinsky-6).

## Actual FastFrames-S measurements

| Metric | Measured |
|---|---:|
| Successful clips | 10/10 |
| Native output | 832×480, 81 frames, 16 FPS, 5.0625 seconds |
| Accelerator | Kaggle dual NVIDIA T4, FP16; BF16 CPU text encoding |
| Median generation including CPU text encode | 141.682 s |
| Median generation plus MP4 encoding | 143.938 s |
| Median CPU text encoding | 105.157 s |
| Median GPU rollout, refinement, decoding and transfer | 36.567 s |
| Total generation for all ten | 1,420.154 s |
| Peak GPU0 / GPU1 | 10,273.65 / 1,903.05 MiB |

The metrics above are medians calculated separately from the ten measured rows (they need not sum). Generation excludes the cold load and MP4 file encoding; the generation-plus-encoding measure includes the latter but not the cold load.

- [Detailed cross-model per-prompt comparison](COMPARISON.md) — all ten prompts, original verified videos, timings, failure observations and evidence-qualified winners.
- [Detailed prompt-by-prompt report](fastframes-s/FASTFRAMES_REPORT.md) — exact input, output link, measured time, failure observations and SHA-256 for each of the ten clips.
- [Raw benchmark evidence (JSONL)](fastframes-s/fastframes-s.jsonl)
- [Reproducible Kaggle notebook (8 cells)](FastFrames-S-vs-Kandinsky-Lite.ipynb)

## All original clips and sampled frames

| Case | Original FastFrames-S MP4 |
|---|---|
| V01 | [Play/download original MP4](fastframes-s/V01.mp4) |
| V02 | [Play/download original MP4](fastframes-s/V02.mp4) |
| V03 | [Play/download original MP4](fastframes-s/V03.mp4) |
| V04 | [Play/download original MP4](fastframes-s/V04.mp4) |
| V05 | [Play/download original MP4](fastframes-s/V05.mp4) |
| V06 | [Play/download original MP4](fastframes-s/V06.mp4) |
| V07 | [Play/download original MP4](fastframes-s/V07.mp4) |
| V08 | [Play/download original MP4](fastframes-s/V08.mp4) |
| V09 | [Play/download original MP4](fastframes-s/V09.mp4) |
| V10 | [Play/download original MP4](fastframes-s/V10.mp4) |

Sampled at 0.0, 1.5, 3.0 and 4.9 seconds; this is qualitative visual inspection, not a calibrated motion-quality score. The MP4s are the unmodified model outputs.

![V01–V05 sampled frames](fastframes-s/FastFrames-V01-V05.png)

![V06–V10 sampled frames](fastframes-s/FastFrames-V06-V10.png)

## Kandinsky 6.0 Lite

The original native-resolution attempts did not complete a clip. A reduced-resolution 352×192, 121-frame, FP16 run logged V01 SUCCESS: 365.3845 seconds generation including text encoding and 0.8970 seconds MP4 encoding, 366.2815 seconds combined. V02 was last observed at 28/50 denoise steps. The V01 original MP4 and JSONL are not yet retrieved or independently verified, so this is a provisional notebook-log measurement, not a verified output or quality assessment. Lower resolution and different frame count also preclude a fair native-quality comparison.

- [Observed Kandinsky attempt evidence](KANDINSKY_ATTEMPTS.md)
- [Reduced-resolution T4 feasibility notebook](Kandinsky-Lite-reduced-T4.ipynb)

The paired ranking will be based on independently verified comparable outputs, not publisher claims.
