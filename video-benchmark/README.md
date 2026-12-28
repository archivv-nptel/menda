# Video benchmark: FastFrames-S vs Kandinsky 6.0 Lite

**Interim checkpoint — 10 FastFrames-S originals and nine actual reduced-resolution Kandinsky originals are verified.** FastFrames-S visually wins V01, V03, V04, V06, V07, V08 and V09; Kandinsky visually wins V02 and V05. Only V10 has no verified pair yet. This folder is independent of the image benchmark in the repository root.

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

The original native-resolution attempts did not complete a clip. A reduced-resolution 352×192, 121-frame, FP16 rerun of V01 was recovered via Quick Save and independently SHA-256 and FFprobe verified. Actual measured generation 402.993 s (includes 6.720 s text encoding), MP4 encoding 0.873 s, combined 403.866 s. The prior 365.3845 s generation log is from a separate unretained attempt; the original file below is from the measured rerun. FastFrames retains the fox through four sampled frames, while Kandinsky loses it after the initial frame; FastFrames wins V01 visually (unequal resolution). V02 was last observed at 28/50 steps in the earlier attempt; a subsequent completed V02 now has an independently verified original at 352×192, 121 frames, 24 FPS, 5.041667 seconds. Generation 401.467s plus file encoding 0.435s = 401.902s. Kandinsky better matches teal sweater and mug lift-to-mouth action, although upper face is cropped; it visually wins the observed V02 pair. V03 from the new targeted continuation has a verified original at 352×192, 121 frames / 24 FPS and 5.041667 seconds, with generation 375.368s plus file encode 0.703s = 376.071s combined. FastFrames retains more correctly counted fruit and better framing; Kandinsky displays greater camera motion but heavy close cropping. FastFrames wins the observed V03 pair, though both fail exact count. The prior V03 SUCCESS log (399.782925474s generation + 0.488939027s encode) referred to a distinct unrecovered file after the earlier session was listed Cancelled at 17:34 IST, and is not the time for this original. V04 is now verified at 352×192, 121 frames / 24 FPS, 5.041667 seconds: generation 372.175s + MP4 encoding 0.333s = 372.507s. FastFrames shows clearer full lighthouse, geography and waves; Kandinsky crops the lighthouse top and shows a vertical rather than sweeping beam. Neither fulfills the horizontal sweep, FastFrames wins observed V04. V05 is now verified at 352×192, 121 frames / 24 FPS, 5.041667 seconds: generation 370.585s + MP4 encoding 0.539s = 371.124s. Kandinsky water pours directly into the soil without the increasing spill/leakage in FastFrames, although its robot framing is more cropped. Kandinsky wins the observed interaction comparison. V06 is now verified at 352×192, 121 frames / 24 FPS, 5.041667 seconds: generation 370.052s + MP4 encoding 0.529s = 370.581s. FastFrames has the clearer train, stable wide shot, roof and traveler structure (but entering motion is unclear); Kandinsky crops the cars and suffers morphing windows. FastFrames wins this observed pair. V07 is now verified at 352×192, 121 frames / 24 FPS, 5.041667 seconds: generation 370.171s + MP4 encoding 0.390s = 370.561s. FastFrames shows the full polished copper kettle, silk folds, and stable reflections; Kandinsky crops the kettle and misses full framing. FastFrames visually wins, though precise dolly is unclear. V08 is now verified at 352×192, 121 frames / 24 FPS, 5.041667 seconds: generation 370.592s + MP4 encoding 0.491s = 371.084s. FastFrames matches clean anime, rooftop and flowing scarf with stable character and instrument; Kandinsky bow motion stronger but live-action-looking cropped player and cape-like cloth miss requested style. FastFrames visually wins observed V08. V09 is now verified at 352×192, 121 frames / 24 FPS, 5.041667 seconds: generation 369.830s + MP4 encoding 0.253s = 370.084s. FastFrames shows an animated seaside with lighthouse, water and single moving boat (not the requested sailboat); Kandinsky shows a live-action-looking aerial town without these key elements. FastFrames wins observed V09; only V10 remains pending.

- [Kandinsky V01 original reduced MP4](kandinsky-6-lite-reduced/V01.mp4)
- [Kandinsky V02 original reduced MP4](kandinsky-6-lite-reduced/V02.mp4)
- [Kandinsky V03 original reduced MP4](kandinsky-6-lite-reduced/V03.mp4)
- [Kandinsky V04 original reduced MP4](kandinsky-6-lite-reduced/V04.mp4)
- [Kandinsky V05 original reduced MP4](kandinsky-6-lite-reduced/V05.mp4)
- [Kandinsky V06 original reduced MP4](kandinsky-6-lite-reduced/V06.mp4)
- [Kandinsky V07 original reduced MP4](kandinsky-6-lite-reduced/V07.mp4)
- [Kandinsky V08 original reduced MP4](kandinsky-6-lite-reduced/V08.mp4)
- [Kandinsky V09 original reduced MP4](kandinsky-6-lite-reduced/V09.mp4)
- [Verified output JSONL and hash](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- [Observed Kandinsky attempt history and rerun](KANDINSKY_ATTEMPTS.md)
- [Reduced-resolution T4 feasibility notebook](Kandinsky-Lite-reduced-T4.ipynb)

![Kandinsky V01 sampled frames](kandinsky-6-lite-reduced/V01-contact.jpg)

![Kandinsky V02 sampled frames](kandinsky-6-lite-reduced/V02-contact.jpg)

![V03 paired sampled frames](kandinsky-6-lite-reduced/V03-contact.jpg)

![V04 paired sampled frames](kandinsky-6-lite-reduced/V04-contact.jpg)

![V05 paired sampled frames](kandinsky-6-lite-reduced/V05-contact.jpg)

![V06 paired sampled frames](kandinsky-6-lite-reduced/V06-contact.jpg)

![V07 paired sampled frames](kandinsky-6-lite-reduced/V07-contact.jpg)

![V08 paired sampled frames](kandinsky-6-lite-reduced/V08-contact.jpg)

![V09 paired sampled frames](kandinsky-6-lite-reduced/V09-contact.jpg)

See [detailed comparison](COMPARISON.md) for the observed visual score (FastFrames 7–2 Kandinsky); V10 requires verified output. 

## Continuation notebook

The [targeted V03–V10 continuation notebook](Kandinsky-Lite-V03-V10-continuation.ipynb) was prepared and statically validated, and a targeted interactive run has now started. The V03–V09 continuation originals have now been independently verified. Remaining V10 is not yet verified; the notebook alone is not evidence of output.
