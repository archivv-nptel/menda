# Remaining models and test queue

**2 January 2027 live update (13:08 IST): DreamID-V 3/3 completed; 46/55 video-editing outputs verified (83.6%), nine remaining.** D03 completed 20/20 without checkpoint interruption, 1,166.23 s case wall; 512×512 H.264, 21 frames at 12 fps, 1.75 s. Independent SHA-256, full decode and frame count verified. [D03 video, exact input, receipt and visual comparison](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D03). D02 exact prepared input also retrieved and verified. D03 visibly transfers reference face/hair, but alters glasses, expression and lighting (not an identity/lighting fidelity pass). GRNEdit G01 launched on the same interactive dual T4s; GRN 0/3, Kiwi 0/3, DirectSwap 0/3 gated. **51/57 model/checkpoint rows fully complete.** Earlier updates are historical. No TPU/Seoul run.

**2 January 2027 live update (12:41 IST): 45/55 verified editing cases (81.8%), 10 remaining.** DreamID-V D02 completed by resuming the durable step-18/20 checkpoint on the same interactive dual Tesla T4 session. Independent SHA-256, full FFmpeg decode and frame count verified: 832×480 H.264, 21 frames at 12 fps, 1.75 s. [D02 original video and receipt](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D02). DreamID 2/3; D03 running; GRNEdit 0/3, Kiwi 0/3, DirectSwap 0/3 gated. Overall scorecard 50/57 fully complete. Earlier updates are historical. No TPU/Seoul run.

**2 January 2027 live update (02:31 IST): Kaggle V4 session cancelled; no new verified output.** The fourth interactive dual-T4 session was Running at 02:03 IST with Kiwi elapsed 1,778 s, GPU0 11,265/15,360 MiB and 100% utilization, GPU1 12,859/15,360 MiB and 0% instantaneous utilization. At 02:31 the dashboard showed Cancelled, 0 active events and Draft Session off; no reason was displayed. No downloadable new output/latent/log could be recovered through the editor's refreshed output listing. No persistence was enabled. Quota was 43h03m used of 45h (1h57m remaining), 42m more than the previous session. No additional retry launched without new evidence or a specific fix. **44/55 verified editing cases**: DreamID-V 1/3 (D01 preserved), GRNEdit 0/3, Kiwi-Edit 0/3, DirectSwap 0/3 gated. D02/D03 are not running. Scorecard remains 50/57 fully complete. Earlier OOM diagnostics and V4 patches remain [archived here](https://github.com/archivv-nptel/menda/tree/a17d9d92fb836380d8f3919b2521d4323561ae15/video-editing-benchmark/public-recovery-2027-01-01/venv-recovery/v4). Colab fallback was not authenticated; no alternative GPU session has been verified. Older live updates below are historical. No TPU/Seoul launch.

**2 January 2027 live update (00:02 IST): 44/55 video-editing cases verified (80.0%), 11 remaining.** DreamID-V now 1/3: exact D01 generated a 512×512, 21-frame, 12 FPS, 1.75 s clip in 1,375.22 s (20-step denoising 17m09s). [Original clip and receipt](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D01). D02 is running; D03 pending. Official public GRNEdit/Kiwi weights were verified in earlier attempts but no outputs yet; both 0/3. DirectSwap 0/3 gated; scorecard remains 50/57 fully complete, with DreamID now partial. Prior dated figures below are historical. No TPU/Seoul run.

**31 December 2026 scope revision (11:59 IST): 43/55 retained output targets verified; 12 tests remain.** At the owner's request, each of the four unfinished video-editing models now requires three distinct scenarios rather than ten. Existing 40 outputs from MatAnyone-E, HyperSwap, CorridorKey and VidDub student remain intact, and VidDub-SFT D01–D03 fulfill its revised three-case target. D04's exact 8/48-step checkpoint is preserved privately, with no completed output claimed; D04–D10 are deferred, not counted as completed. The earlier 43/90 figures below are historical, not the current target. 1 January 2027, 13:02 IST live check: CPU startup succeeded with No persistence; the consolidated GPU T4×2 interactive Run All is queued for capacity, not executing. Last displayed queue position was #1,014 at submission; no new position is visible. TPU is off. All 21 existing Ming WAVs are preserved; the final exact guarded long case has not rerun yet. Video-editing weights remain unavailable. Ming Tiny final exact case recovered Jan 1, 22:04 IST; 22/22 WAVs complete, 21 earlier successful rows unchanged. [Verified final case](https://github.com/archivv-nptel/metest/blob/f4e7d81e15db04d0e32eaf10f51070a1ca576fe8/ming-tiny-2026-12-31/benchmark/FINAL-CASE-RECOVERY.md). Seoul remains 0/10 in the separate world benchmark. See [updated comprehensive status](FINAL-BENCHMARK-STATUS-2026-12-31.md).

| Remaining model | Three test scenarios (planned, not run) | Exact blocker |
|---|---|---|
| GRNEdit-2B Stage-LoRA | Color/style instruction; object removal; background replacement | Verified official weights cached privately; inference pending. |
| DreamID-V 1.3B DWPose | Frontal, head-turn, variable-light face replacement on fictional adults | Official dreamidv.pth, matching Wan2.1 VAE/T5 and DWPose compatibility. |
| DirectSwap VACE/JoyAI | Hair/head swap, profile, occlusion on fictional adults | Exact research VACE adaptation or JoyAI LoRA plus matching base weights inaccessible. |
| Kiwi-Edit 5B | Reference subject replacement; object replacement; background replacement | Verified official weights cached privately; inference pending. |


Snapshot: 29 December 2026. This file is the explicit outstanding model register; the results and exact input/output evidence are in [ALL-MODELS-BENCHMARK.md](ALL-MODELS-BENCHMARK.md) and [the complete 57-row scorecard](MODEL-SCORECARD.csv).

| Area | Started model/checkpoint | Status | Verified scope | Result or blocker | Next step |
|---|---|---|---|---|---|
| TTS | Phonon 40M Bengali | Unsupported verified | 1 rejected probe | No output | No native Bengali checkpoint established |
| TTS | Ming 3.0 larger Tiny MoE | Complete | 22/22 verified waveforms | Final FP32 KDA case 116.32 s / 982.95 s; total 426.40 s / 3,466.91 s | Semantic quality/readback remains unscored; [receipts and output](https://github.com/archivv-nptel/metest/blob/f4e7d81e15db04d0e32eaf10f51070a1ca576fe8/ming-tiny-2026-12-31/benchmark/FINAL-CASE-RECOVERY.md) |
| S2ST | LIVoice-Simul 4B | Blocked | 0 verified | Full system approx 14 GB; inaccessible local weights/runtime | Need authorized files and compatible GPU; Publisher-documented 4B directions: zh↔en/ja/ko and en↔ja/ko (10 directions); no Hindi or Bengali. [Tencent release](https://github.com/Tencent/LIVoice-Simul). This is release documentation, not an inference result. |
| S2ST | LIVoice-Simul 0.6B | Blocked | 0 verified | Exact repository previously 404 / API 401 | English↔Chinese only; obtain official checkpoint |
| Video editing | GRNEdit-2B Stage-LoRA | Cached weights; G01 running | 0/3 | Exact official full Stage-LoRA checkpoint, matching HBQ tokenizer and UMT5-XXL resources required. | Instruction-guided video editing |
| Video editing | DreamID-V 1.3B DWPose | Complete | 3/3 | D01–D03 verified; D03 lighting/facial expression drift. | Face replacement |
| Video editing | DirectSwap VACE / JoyAI | Weight source blocked | 0/3 | Research NC weights (VACE or JoyAI adaptation with matching base); do not substitute generic VACE. | Head replacement |
| Video editing | Kiwi-Edit 5B | Cached weights; inference pending | 0/3 | Exact reference-trained checkpoint and matching dependencies. | Reference-guided video editing |
| Video editing | VidDub 2-step | Complete | 10/10 | 10 exact BF16 outputs verified; 0 student cases remain. | Audio-driven mouth edit |
| Video editing | VidDub-SFT 48-step | Complete revised scope | 3/3 | Three exact 48-step BF16 outputs; D04–D10 deferred. | Audio-driven mouth edit |

**Overall image:** 370/370 primary (372 originals with 2 supplemental). **Text-to-video:** 20/20. **Video editing:** 46/55 current; 9 outstanding, no further VidDub teacher cases required. **Speech:** 1,580 archived measured rows across overlapping suites, 1,343 audio paths; additional 143 TTS cases recorded. No untested model is ranked as a winner. Owner authorized public token-free official CorridorKey and VidDub dependencies only; separately prohibited CDN remains excluded.

## 7. All outstanding tests and dependency register (start-to-finish)

| Priority | Model or system | Remaining concrete work | Acceptance / gating |
|---|---|---|---|
| P1 | GRNEdit-2B Stage-LoRA | 3 instruction editing tests | Publisher official full stage checkpoint or verified split, HBQ tokenizer and UMT5-XXL; source unavailable through approved hosts. |
| Done | DreamID-V 1.3B DWPose | All 3 face-replacement cases verified | Exact dreamidv.pth + Wan2.1 VAE/T5, DWPose, viable GPU. |
| P1 | DirectSwap 1.3B VACE / JoyAI | 3 full head/hair cases | Exact VACE adaptation or JoyAI LoRA/base from authorized source, research license. |
| P1 | Kiwi-Edit 5B | 3 reference-guided V2V cases | Exact reference-trained model dependencies, authorized weights, sufficient VRAM. |
| P1 | VidDub 2-step / VidDub-SFT 48-step | Three teacher pairs completed; seven teacher pairs deferred; ten student outputs retained | Official pinned publisher manifests and checksums verified, download exact matching VAE/T5/Whisper and validate T4 runtime; no unauthorized mirror substitutions. |
| P2 | LIVoice-Simul 4B | Full speech translation tests | Official accessible full system and more RAM/GPU. |
| P2 | LIVoice-Simul 0.6B | English↔Chinese real tests | Exact checkpoint unavailable, not Hindi/Bengali; no output. |
| P2 | Ming larger Tiny MoE | Long-form matched suite complete | 22/22 originals published; semantic scoring remains. |
| P2 | Phonon untested language checkpoints / Libra remaining native languages | Verify availability, same-language actual 120s and 10 scenario suite | Separate Phonon checkpoints where designated; no Bengali synthesis claim. Test remaining Libra native languages. |
| P2 | Seamless v2 and Streaming | Two-minute dialogues in all 36 spoken outputs, bidirectional | Current 36-language evidence short; only selected 120s directions verified. Measure semantic accuracy and first audible PCM. |
| P2 | Speech S2S production | English, Hindi, Bengali 30–60 min real microphone/speaker; 1/5/10 concurrent calls; interruption and reconnect | Human native-speaker check, p50/p95 first-audio/response latency, stable recall, accurate numbers/dates, reconnect and no stale audio. |
| P2 | Mythos vs original Qwen / LFM | Full MATH-500 or preregistered statistically meaningful sample, functional tools, JSON, reasoning, multilingual dialogue | Same prompts, contexts, decode parameters, seeds and hardware; score final answers, not private reasoning. |
| P2 | Speech quality | Blind listening, MOS, speaker identity, 0.003 vs 0.03, names, time, code-switching, -5/0/5/10/20dB | Separate ASR/readback error from actual TTS delivery and translation semantics. |
| P2 | Image quality fair comparison | Shared 20 prompts, at least 3 seeds, matched hardware/resolution; 1024 where model designed | OCR accuracy for signs/numbers, object count, spatial relation, hands, identity, native resolution, GPU/CPU timing, blind human score; keep class-only separate. |
| P2 | Text-to-video fair comparison | 10 prompts × 3 seeds at comparable resolution, fps, duration; native output and longer clips | No substitute clip; benchmark temporal consistency, prompt adherence and motion/occlusion; separate loading vs compute/encode. |
| P2 | Video-edit quality | 3 cases for unfinished variants; completed suites retained, then repeat at 720p/1080p and long duration if hardware permits | Matting alpha metrics, temporal stability, background preservation, synthetic consented subjects, lip-sync timing and multilingual phonemes, real measured FPS and VRAM. |



See the [complete report](ALL-MODELS-BENCHMARK.md) for completed models, exact prompts, all original outputs available in GitHub, winners, per-case shortcomings and prioritization. This is a status snapshot; update it as verified evidence arrives.

Image queue complete: [final four-way comparison](SeFi-four-way-comparison.md). Further fairness tests are separate research.

**CorridorKey 2.0 is complete: 10/10** actual full synthetic cases; [all original inputs and outputs](video-editing-benchmark/corridorkey/README.md). Historical video-editing queue before scope reduction **47 remaining (40 blocked + 7 VidDub)**. Official VidDub source manifests [verified here](video-editing-benchmark/viddub-official-source-manifests.json).


### VidDub student D01 actual result (30 December, 00:09 IST)

[Original D01 source, audio, output, contact sheet and execution receipts](video-editing-benchmark/viddub/D01/README.md). Exact 2-step BF16 CFG1, seed0; 512×512, 81 frames, 24fps, 637.942s inference, 720.369s total, T4 peaks 9,605/11,295 MiB. First VAE OOM repaired with actual VAE offload to GPU1 while generator remains GPU0. No formal lip-sync score. At that D01 checkpoint: 1/10 student complete, 9 student and 10 teacher pending; 31/90 actual editing cases, 59 remaining (40 other cases blocked). All 39 exact official downloads verified. Remaining student batch started.


### VidDub student D02 actual result (30 December, 01:30 IST)

[Original D02 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D02/README.md). Same native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 692.553s plus separately recorded load 76.334s; GPU0/1 peaks 9,605/8,507 MiB, both reached 100%. Original output SHA `05acde83dbed5220dc0f3aabd8e7c81b24741e28f548ac72f671b918805cce7e`; all 81 frames differed, RGB MAE 2.1321/255; no formal lip-sync score. The prior session ended; all model files were restored, D01 was read from GitHub (no regeneration), and D02 completed independently. **2/10 student, 0/10 teacher; 32/90 actual video editing cases, 58 remaining (40 blocked + 18 VidDub).** Subsequent cases run one at a time and are archived before continuing.


### VidDub student D03 actual result (30 December, 01:50 IST)

[Original D03 Hindi source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D03/README.md). Same native 2-step BF16 CFG1 seed0, 81 frames at 512×512/24 fps. Verified inference 675.277s, separate model load 70.024s. GPU0/1 peaks 9,605/8,507 MiB, both reached 100%; output SHA `f3bdc93bd29fbde3b40ab76c644e502a611ca00c4c779c0bba95ab5d9552c082`; RGB MAE 1.7529/255, all 81 frames differed. No formal lip-sync score. D01/D02 were skipped by hash. **3/10 student, 0/10 teacher; 33/90 actual video editing cases, 57 remaining (40 blocked + 17 VidDub).**


### VidDub student D04 actual result (30 December, 02:08 IST)

[Original D04 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D04/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 679.417s, separate model load 75.498s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `fb08997d490aa3a85baf6ff1c5e92c45a0e7f0a812b92b16c2f6e320b7579513`; RGB MAE 2.1239/255; no formal lip-sync score. **4/10 student, 0/10 teacher; 34/90 actual video editing cases, 56 remaining (40 blocked + 16 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D05 actual result (30 December, 02:24 IST)

[Original D05 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D05/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 678.590s, separate model load 67.048s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `03a0bc8602bcaac07c7c92caa4a2137d746cceb4d4981e5e59565932204086f2`; RGB MAE 1.5803/255; no formal lip-sync score. **5/10 student, 0/10 teacher; 35/90 actual video editing cases, 55 remaining (40 blocked + 15 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D06 actual result (30 December, 02:39 IST)

[Original D06 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D06/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 681.629s, separate model load 64.974s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `e9b1b07b51ed33a65c33eda18a093ac4d04575d8a49e17ec88b65ed5397be4d2`; RGB MAE 2.4041/255; no formal lip-sync score. **6/10 student, 0/10 teacher; 36/90 actual video editing cases, 54 remaining (40 blocked + 14 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D07 actual result (30 December, 02:56 IST)

[Original D07 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D07/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 683.538s, separate model load 65.895s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `57bc8abb622ece67604bb5be8dda4d11aaa604aec7738d21e0a7236da323a32d`; RGB MAE 1.2711/255; no formal lip-sync score. **7/10 student, 0/10 teacher; 37/90 actual video editing cases, 53 remaining (40 blocked + 13 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D08 actual result (30 December, 03:11 IST)

[Original D08 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D08/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 679.810s, separate model load 60.467s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `ccdabc4454db484ad7ca3e2e129df41d1648f2f3bcc98b38b23bcda10fa4f5d1`; RGB MAE 1.9035/255; no formal lip-sync score. **8/10 student, 0/10 teacher; 38/90 actual video editing cases, 52 remaining (40 blocked + 12 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D09 actual result (30 December, 03:25 IST)

[Original D09 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D09/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 681.723s, separate model load 49.462s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `90990c72f0b863a74b75a56e4fbda35b00b5fb033ec2d4d1a326f15239ac82ad`; RGB MAE 1.3478/255; no formal lip-sync score. **9/10 student, 0/10 teacher; 39/90 actual video editing cases, 51 remaining (40 blocked + 11 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D10 actual result (30 December, 03:41 IST)

[Original D10 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D10/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 682.692s, separate model load 74.488s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `cec7f1be48b2c88e93883703444a30a83da860cbb8a0e45d694589174b29464f`; RGB MAE 1.8878/255; no formal lip-sync score. **10/10 student, 0/10 teacher; 40/90 actual video editing cases, 50 remaining (40 blocked + 10 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub-SFT teacher D01 actual result (30 December 2026, 13:20 IST)

[Original D01 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D01-teacher/README.md). Exact native 48-step BF16 CFG2, seed0, 81 frames at 512×512/24 fps. Verified case inference 16257.831s, separate model load 64.555s; GPU0/1 peaks 9,565/8,507 MiB, max utilization 100%/100%. Output SHA `300907bb44dff4acb25e9de49fe7c53dc1d8b252b5898214c996e1d8807e1278`; RGB MAE 1.5525/255; no formal lip-sync score. **10/10 student, 1/10 teacher; 41/90 actual video editing cases, 49 remaining (40 blocked + 9 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub-SFT teacher D02 actual result (2026-12-30 23:34 IST)

[Original D02 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D02-teacher/README.md). Exact native 48-step BF16 CFG2, seed0, 81 frames at 512×512/24 fps. Verified case inference 16912.746s, separate model load 81.271s; GPU0/1 peaks 9,565/8,507 MiB, max utilization 100%/100%. Output SHA `607db73f6b8ba6ec0fc57a2b230dac3049845a0e279128297bea32d800b95d35`; RGB MAE 2.1964/255; no formal lip-sync score. **10/10 student, 2/10 teacher; 42/90 actual video editing cases, 48 remaining (40 blocked + 8 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub-SFT teacher D03 actual result (31 December 2026, 09:33 IST)

[Original D03 source, target audio, output, contact sheet and exact telemetry](video-editing-benchmark/viddub/D03-teacher/README.md). Exact native 48-step BF16 CFG2, seed0, 81 frames at 512×512/24 fps. Verified case inference 16221.848s, separate model load 75.737s; GPU0/1 peaks 9,565/8,507 MiB, max utilization 100%/100%. Output SHA `f44ba6d195f13055246eec9e87b0a277f993ae1d89018918a6dfcb6dc0c375c4`; RGB MAE 1.7655/255; no formal lip-sync score. **10/10 student, 3/10 teacher; 43/90 actual video editing cases, 47 remaining (40 blocked + 7 VidDub).** Original verified checkpoint retrieved before next case.
