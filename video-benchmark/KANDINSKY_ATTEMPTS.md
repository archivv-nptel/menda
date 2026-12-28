# Kandinsky 6.0 Lite: observed T4 execution attempts

Checkpoint: `kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers`, revision `8ec017692475fd8e7908d8e75442bba0737649af`. Diffusers commit `0fe91f0368fa636e43701120873fd4270a2e0915`. Kaggle GPU T4 ×2, FP16, same ten original prompts as FastFrames-S, no prompt expansion, no audio/SR.

| Attempt | Configuration | Observed result |
|---|---|---|
| Original sequential offload | 480×864, 121f, 24fps, 50 steps, CFG5 | All components loaded, stopped at 0/50; no completed video. |
| Staged text encoder/video generator | 480×864, same settings | All ten embeddings computed, first clip reached 9/50 after 22m. Draft stopped before first MP4. |
| Staged reduced spatial feasibility | 192×352, 121f, 24fps, 50 steps, CFG5 | V01 reported SUCCESS; V02 last visible 28/50. Session reconnecting when checked; original V01 file/JSONL not yet retrieved. |

## V01 observed output log

Prompt: Photorealistic red fox trots through fresh snow in a pine forest at sunrise. The camera tracks sideways smoothly, snow sprays under paws, golden light.

Notebook: https://www.kaggle.com/code/rejoankawakaze/kandinsky-6-lite-reduced-t4/edit

Exact relevant observed output:

```
DENOISE V01 50 /50 335.675796089
100%|██████████| 50/50 [05:35<00:00, 6.71s/it] Encoding video chunks: 100%|██████████| 1/1 [00:00<00:00, 2.06it/s]
SUCCESS V01 365.38448185299995 0.8970372139999654 352 192
```

The notebook's record() prints SUCCESS only after FFprobe parses video metadata, SHA-256 is calculated and a JSONL record is written and fsynced. The log is actual positive evidence of notebook completion, but the original MP4 and JSONL have not yet been downloaded or independently hash-verified. No visual-quality score or complete output claim is made.

Recorded generation including text encoding: 365.3845s; MP4 encoding 0.8970s; total 366.2815s. This setting's resolution and frame count differ from FastFrames-S native 832×480 / 81 frames, so it is only a reduced-resolution feasibility result, not a fair native-quality benchmark. The next clip was last observed 28/50. No inferred OOM or quota reason.

Checked at 15:59 IST; draft session reconnecting.
