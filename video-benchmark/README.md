# Video benchmark: FastFrames-S vs Kandinsky 6.0 Lite

**Interim checkpoint — 10 FastFrames-S originals verified; Kandinsky evaluation underway.** No paired winner can be determined yet. This folder is independent of the image benchmark in the repository root.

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

The matched Kandinsky benchmark is in progress. No verified results or performance figures are reported here yet. The paired ranking will be based on actual completed cases, not publisher claims.
