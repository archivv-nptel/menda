# Video benchmark: FastFrames-S vs Kandinsky 6.0 Lite

**Completed 20/20 original videos (10 each).** All independently hash-verified. Visual comparison: FastFrames-S **7–3** Kandinsky across the ten actual unequal-resolution pairs. Observed elapsed-time winner: FastFrames-S on every prompt. Both completed all ten cases.

## Final aggregate measurements (all ten cases per model)

| Metric | FastFrames-S | Kandinsky 6.0 Lite reduced |
|---|---:|---:|
| Independently verified original outputs | 10/10 | 10/10 |
| Subjective visual wins (observed unequal-resolution pairs) | 7/10 | 3/10 |
| Measured generation + MP4 encode faster cases | 10/10 | 0/10 |
| Native per-clip resolution | 832×480 | 352×192 |
| Frames / FPS / clip duration | 81 / 16 / 5.0625 s | 121 / 24 / 5.041667 s |
| Total original playback duration | 50.625 s | 50.41667 s |
| Generation-only total (excludes file encode and cold load) | 1420.153645 s | 3773.505578 s |
| Generation-only median | 141.682461 s | 370.588567 s |
| Generation + file encode total | 1439.513951 s | 3778.491823 s |
| Generation + file encode median | 143.938322 s | 371.103876 s |
| Generation + file encode mean | 143.951395 s | 377.849182 s |
| Peak GPU0 / GPU1 allocated (MiB) | 10273.65 / 1903.05 | 6492.27 / 9.125 (post staging) |

**Observed speed:** FastFrames-S median combined elapsed time was 2.578× faster (lower duration) and was faster on all ten cases in these actual configurations, despite its larger output dimensions. The models, frame counts, precision/offload paths, and sampling differ; the earlier 864×480 Kandinsky attempts did not complete a clip. Therefore this is an observed configuration comparison, not a controlled same-resolution benchmark or claim that the native-quality Kandinsky model is inferior. Allocation peaks likewise reflect different execution stages.

**Visual judgement:** FastFrames-S 7–3 Kandinsky on sampled observed pairs. FastFrames wins V01, V03, V04, V06, V07, V08, V09; Kandinsky wins V02, V05, V10. The visual preference is a task-adherence opinion (not calibrated VBench or blind human evaluation), not an assertion of superior native model quality. Both models completed all ten requested prompts and neither is penalized for the earlier unretained runs when evaluating this final set.


## Detailed evidence

- [Complete cross-model report](COMPARISON.md): ten exact prompts, seeds, each actual original, full measured timing, per-prompt weaknesses, visual and speed verdicts.
- [FastFrames prompt review](fastframes-s/FASTFRAMES_REPORT.md) and [original JSONL](fastframes-s/fastframes-s.jsonl).
- [Kandinsky attempt history and final completion](KANDINSKY_ATTEMPTS.md) and [original JSONL](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl).
- [Original interactive notebook](FastFrames-S-vs-Kandinsky-Lite.ipynb), [Kandinsky T4 reduced configuration notebook](Kandinsky-Lite-reduced-T4.ipynb), and [executed V03–V10 continuation notebook](Kandinsky-Lite-V03-V10-continuation.ipynb).

## Original paired clips

| Case | FastFrames-S original | Kandinsky original (reduced) | Visual winner | Observed time winner |
|---|---|---|---|---|
| V01 | [MP4](fastframes-s/V01.mp4) | [MP4](kandinsky-6-lite-reduced/V01.mp4) | FastFrames-S | FastFrames-S |
| V02 | [MP4](fastframes-s/V02.mp4) | [MP4](kandinsky-6-lite-reduced/V02.mp4) | Kandinsky | FastFrames-S |
| V03 | [MP4](fastframes-s/V03.mp4) | [MP4](kandinsky-6-lite-reduced/V03.mp4) | FastFrames-S | FastFrames-S |
| V04 | [MP4](fastframes-s/V04.mp4) | [MP4](kandinsky-6-lite-reduced/V04.mp4) | FastFrames-S | FastFrames-S |
| V05 | [MP4](fastframes-s/V05.mp4) | [MP4](kandinsky-6-lite-reduced/V05.mp4) | Kandinsky | FastFrames-S |
| V06 | [MP4](fastframes-s/V06.mp4) | [MP4](kandinsky-6-lite-reduced/V06.mp4) | FastFrames-S | FastFrames-S |
| V07 | [MP4](fastframes-s/V07.mp4) | [MP4](kandinsky-6-lite-reduced/V07.mp4) | FastFrames-S | FastFrames-S |
| V08 | [MP4](fastframes-s/V08.mp4) | [MP4](kandinsky-6-lite-reduced/V08.mp4) | FastFrames-S | FastFrames-S |
| V09 | [MP4](fastframes-s/V09.mp4) | [MP4](kandinsky-6-lite-reduced/V09.mp4) | FastFrames-S | FastFrames-S |
| V10 | [MP4](fastframes-s/V10.mp4) | [MP4](kandinsky-6-lite-reduced/V10.mp4) | Kandinsky | FastFrames-S |

## Sampled frames

Manual visual assessment uses samples at 0, 1.5, 3 and 4.9 seconds, not an independent calibrated metric. Original MP4s are unmodified.

![FastFrames V01–V05](fastframes-s/FastFrames-V01-V05.png)

![FastFrames V06–V10](fastframes-s/FastFrames-V06-V10.png)

![Kandinsky / paired V01 sampled frames](kandinsky-6-lite-reduced/V01-contact.jpg)

![Kandinsky / paired V02 sampled frames](kandinsky-6-lite-reduced/V02-contact.jpg)

![Kandinsky / paired V03 sampled frames](kandinsky-6-lite-reduced/V03-contact.jpg)

![Kandinsky / paired V04 sampled frames](kandinsky-6-lite-reduced/V04-contact.jpg)

![Kandinsky / paired V05 sampled frames](kandinsky-6-lite-reduced/V05-contact.jpg)

![Kandinsky / paired V06 sampled frames](kandinsky-6-lite-reduced/V06-contact.jpg)

![Kandinsky / paired V07 sampled frames](kandinsky-6-lite-reduced/V07-contact.jpg)

![Kandinsky / paired V08 sampled frames](kandinsky-6-lite-reduced/V08-contact.jpg)

![Kandinsky / paired V09 sampled frames](kandinsky-6-lite-reduced/V09-contact.jpg)

![Kandinsky / paired V10 sampled frames](kandinsky-6-lite-reduced/V10-contact.jpg)
