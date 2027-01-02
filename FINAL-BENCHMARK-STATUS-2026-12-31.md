# Final start-to-date AI benchmark status — 31 December 2026

**2 January 2027 live update (13:08 IST): DreamID-V 3/3 completed; 46/55 video-editing outputs verified (83.6%), nine remaining.** D03 completed 20/20 without checkpoint interruption, 1,166.23 s case wall; 512×512 H.264, 21 frames at 12 fps, 1.75 s. Independent SHA-256, full decode and frame count verified. [D03 video, exact input, receipt and visual comparison](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D03). D02 exact prepared input also retrieved and verified. D03 visibly transfers reference face/hair, but alters glasses, expression and lighting (not an identity/lighting fidelity pass). GRNEdit G01 launched on the same interactive dual T4s; GRN 0/3, Kiwi 0/3, DirectSwap 0/3 gated. **51/57 model/checkpoint rows fully complete.** Earlier updates are historical. No TPU/Seoul run.

**2 January 2027 live update (12:41 IST): 45/55 verified editing cases (81.8%), 10 remaining.** DreamID-V D02 completed by resuming the durable step-18/20 checkpoint on the same interactive dual Tesla T4 session. Independent SHA-256, full FFmpeg decode and frame count verified: 832×480 H.264, 21 frames at 12 fps, 1.75 s. [D02 original video and receipt](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D02). DreamID 2/3; D03 running; GRNEdit 0/3, Kiwi 0/3, DirectSwap 0/3 gated. Overall scorecard 50/57 fully complete. Earlier updates are historical. No TPU/Seoul run.

**2 January 2027 live update (02:31 IST): Kaggle V4 session cancelled; no new verified output.** The fourth interactive dual-T4 session was Running at 02:03 IST with Kiwi elapsed 1,778 s, GPU0 11,265/15,360 MiB and 100% utilization, GPU1 12,859/15,360 MiB and 0% instantaneous utilization. At 02:31 the dashboard showed Cancelled, 0 active events and Draft Session off; no reason was displayed. No downloadable new output/latent/log could be recovered through the editor's refreshed output listing. No persistence was enabled. Quota was 43h03m used of 45h (1h57m remaining), 42m more than the previous session. No additional retry launched without new evidence or a specific fix. **44/55 verified editing cases**: DreamID-V 1/3 (D01 preserved), GRNEdit 0/3, Kiwi-Edit 0/3, DirectSwap 0/3 gated. D02/D03 are not running. Scorecard remains 50/57 fully complete. Earlier OOM diagnostics and V4 patches remain [archived here](https://github.com/archivv-nptel/menda/tree/a17d9d92fb836380d8f3919b2521d4323561ae15/video-editing-benchmark/public-recovery-2027-01-01/venv-recovery/v4). Colab fallback was not authenticated; no alternative GPU session has been verified. Older live updates below are historical. No TPU/Seoul launch.

**2 January 2027 live update (00:02 IST): 44/55 video-editing cases verified (80.0%), 11 remaining.** DreamID-V now 1/3: exact D01 generated a 512×512, 21-frame, 12 FPS, 1.75 s clip in 1,375.22 s (20-step denoising 17m09s). [Original clip and receipt](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D01). D02 is running; D03 pending. Official public GRNEdit/Kiwi weights were verified in earlier attempts but no outputs yet; both 0/3. DirectSwap 0/3 gated; scorecard remains 50/57 fully complete, with DreamID now partial. Prior dated figures below are historical. No TPU/Seoul run.

**Snapshot: 31 December 2026, evening IST.** Reconciled the published benchmark reports, model scorecard, case and audio indexes, VidDub teacher receipts, separate world-model report and latest live Kaggle account check. This is an evidence-based status report, not a claim that all requested work is complete. The source media and checkpoint receipts already archived remain unchanged. The 57-row scorecard covers the speech, image, video generation and video-editing project; the separate 101-case world benchmark is tracked independently.

## Later evening update — GPU-only continuation

A newly signed-in Kaggle account showed 45 hours available. User directed video editing first, scorecard next, and deferred Seoul/world-model work. TPU remains unused. A bounded interactive GPU preflight on two physical Tesla T4s (15,360 MiB/device, driver 580.178.04, CUDA capability 7.5) completed the two-stage cross-device tensor test. This demonstrates hardware availability, not model inference. All 15 approved metadata probes returned the same blockers: 5 GitHub release checks HTTP 200 with no assets; 10 exact ModelScope file-list checks HTTP 404. [Original downloaded receipt](video-editing-benchmark/dual-t4-preflight-2026-12-31.json), 3,745 bytes, SHA-256 `0303a34773d21821892ddff58d28a6517bc443f00241685dacb0591ef4042a4f`. This completed preflight was stopped to preserve GPU quota. Editing remains **43/55**, with 12 cases awaiting weights.

For the remaining scorecard, official **Ming-3.0-tts-tiny** previously ran on two physical Tesla T4 GPUs in the interactive notebook. All 67 official file blobs (18,006,965,456 bytes) and pinned source were restored and rehashed. [Checkpoint receipt](https://github.com/archivv-nptel/metest/blob/main/ming-tiny-2026-12-31/checkpoint-receipt.json). The native BF16 fused KDA kernel fails on T4 (`Unsupported conversion from bf16 to f16`); the exact official FLA PyTorch mathematical reference path passed eight GPU parity checks (max output absolute error 9.54e-7). The original 8,980,997,932-parameter model was split 4,498,726,284 / 4,482,271,648 across GPU0/1, with peak allocation 9,450,865,664 / 9,231,468,032 bytes. An initial unguarded attempt generated nonfinite latents and was stopped; the guarded reference backend produced a verified 3.12-second mono 44.1 kHz WAV in 33.2277 s, and the full suite independently reproduced the first case. [Original diagnostic audio](https://github.com/archivv-nptel/metest/blob/main/ming-tiny-2026-12-31/diagnostic/quick-en.wav), [exact receipt and input](https://github.com/archivv-nptel/metest/blob/main/ming-tiny-2026-12-31/diagnostic/diagnostic-results.json). The first 22-case suite finished with **13/22 waveform files** independently downloaded, decoded, SHA-verified and published: 88.4 s native audio in 715.236 s synthesis (0.124× real time), plus nine failed cases (GPU1 KDA nonfinite). [All original WAVs and complete first-run receipt](https://github.com/archivv-nptel/metest/tree/main/ming-tiny-2026-12-31/benchmark). Semantic readback is not yet scored. Both numerical normalization paths generated finite outputs in all 16 synthetic tests; 14/16 met the predeclared strict parity threshold, two T=64 state comparisons differed by 5.70044e-5. [Numerical receipt](https://github.com/archivv-nptel/metest/blob/main/ming-tiny-2026-12-31/benchmark/reference-v2-preflight.json). Therefore the next attempt retains original FLA normalization and only adds explicit device context and intermediate finite checks. Actual publisher layer prefill/cached decode passed 6/6 on both T4s at lengths 118, 120, 150. [Publisher-layer receipt](https://github.com/archivv-nptel/metest/blob/main/ming-tiny-2026-12-31/benchmark/publisher-layer-device-guard.json). **1 January update:** eight failed inputs recovered; 21/22 original WAVs independently decoded and SHA-verified (310.08 s native audio / 2,483.96 s successful synthesis; 0.125× realtime). The prior session stopped before the remaining 10-long-horror-explainer row was updated, so its original failure receipt remains unchanged. Original 13 WAVs preserved. [Updated inputs, timings and all 21 native WAVs](https://github.com/archivv-nptel/metest/tree/515ea7a22427e4a6011fb001171f4d69ba673b88/ming-tiny-2026-12-31/benchmark). This was compatibility-reference timing, not native fused-kernel performance. **1 January 2027, 22:04 IST follow-up:** final exact FP32 KDA case completed: 116.32 s native mono 44.1 kHz audio in 982.95 s; all 21 earlier successful receipt rows unchanged; waveform SHA-256 checked and non-silence verified. **22/22** original waveform cases done (426.40 s native audio / 3,466.91 s generation). The semantic readback is still unscored. [Final case and receipt](https://github.com/archivv-nptel/metest/blob/f4e7d81e15db04d0e32eaf10f51070a1ca576fe8/ming-tiny-2026-12-31/benchmark/FINAL-CASE-RECOVERY.md). Both LIVoice ModelScope.cn exact listings returned HTTP 404. No TPU or Seoul run.

The earlier dashboard below records the pre-continuation snapshot, not current quota/session state. 1 January 2027, 13:02 IST live check: CPU startup succeeded with No persistence; the consolidated GPU T4×2 interactive Run All is queued for capacity, not executing. Last displayed queue position was #1,014 at submission; no new position is visible. TPU is off. All 21 existing Ming WAVs are preserved; the final exact guarded long case has not rerun yet. The unchanged last-case error is `FloatingPointError: FIRST_NONFINITE KDA output` after 298.3035 s from the original run; neither a queued session nor a green notebook cell proves a successful guarded retry. Check the final status receipt and actual new WAV/hash before marking 22/22.

## Executive status and decisions

| Workstream | Completed / evidence | Outstanding |
|---|---|---|
| Model/checkpoint scorecard | **51/57 rows complete** (50 complete + 1 complete under revised scope) | 5 incomplete/blocked model rows; 1 explicitly unsupported |
| Speech / STT / TTS / LLM / translation | 1,580 recorded rows across overlapping suites; 1,343 indexed audio paths, 1,155 unique audio streams; supplemental 143 Libra/Phonon records | Two model variants blocked; Ming Tiny 22/22 waveform cases complete; wider language and production acceptance still needed |
| Image generation | **370/370 planned**; 372 original PNGs incl. 2 supplemental; 14/14 checkpoints | No required image-generation case remaining |
| Text-to-video generation | **20/20**; 10 matched inputs per model | No required case remaining at tested resolution; equal-native-resolution comparison optional |
| Video editing | **46/55 (83.6%)** revised retained-output target | **9** tests across three model variants |
| Separate world benchmark | **91/101 (90.1%)** | **10** Seoul cases |
| Production multilingual voice assistant | Prototype tested | Real-device acceptance and dependable Bengali conversation not completed |

Speech rows include reused evidence and are not a count of unique calls. The 57 scorecard rows sometimes group multiple language checkpoints. The separate world report has six model/checkpoint rows and different inputs; its cases are not added to the image/video totals as unique generations.

### Current Kaggle and local execution status

| Resource | Live status | Quota / condition |
|---|---|---|
| GPU T4 ×2 | Session off | Kaggle dialog: **0 hours remaining of 45**; weekly reset, minimum 30-hour allowance, no exact reset time shown |
| TPU v5e-8 | Session off | **00:00 used / 20 hours**; no compute allocated or TPU inference |
| Active events | **0** | No queued or running notebook at evening account check |
| Local CPU | Previously benchmarked speech, images, matting and face replacement | Not a suitable substitute for large CUDA editing/world checkpoints without compatibility and memory validation |

The old Seoul interactive session was stuck at “Waiting for previous session to upload results.” After the agreed retry cutoff, it was stopped. A fresh private attachment-free TPU control returned “You are #1933 in the queue”; this confirmed congestion for the control, not the cause of the old upload-wait message. The control was also stopped, not left queued. Do not treat 1,933 as a current position or an estimated wait. No new sessions were started during the evening read-only status check. No accelerator quota is promised or simulated.

### Best verified model by job

| Goal | Best measured in the available tests | Limits |
|---|---|---|
| English STT speed / accuracy | Cohere Nano 450M / Cohere 2B | 3.63× speed tradeoff; matched 24 clips |
| Hindi/Bengali STT | OmniASR 300M | Matched Indic readback; noisy multilingual acceptance still needed |
| Very fast CPU TTS | sano heart-nano 104K | Speed, not voice-quality score |
| Small neural TTS | Phonon 31M/40M | Separate EN/HI checkpoints; Bengali unsupported |
| Larger English TTS | Breeze TTS 2 (readback accuracy), Ming 0.5B (speed) | Qwen 1.7B practical alternative; no human MOS ranking |
| Bengali/Punjabi TTS | Libra-TTS | Slow on CPU; Urdu and number-heavy errors |
| Conversational LLM | Mythos 0.8B (latency), LFM3 1.7B (reliability) | Not general benchmark supremacy; Bengali and reasoning gaps |
| Direct CPU S2ST | SeamlessM4T-v2 (throughput), SeamlessStreaming (earlier audio chunk) | Translation, not question answering |
| Matched SeFi image quality/speed | SeFi 2B Base (15/20 preference), 2B Turbo (~26.76× faster median wall time) | 512×512 single seed, subjective visual review |
| Text-to-video | FastFrames-S (7/10 visual, 10/10 speed wins) | Unequal output resolution; Kandinsky reduced configuration |
| Background/keying | CorridorKey 2.0 (controlled alpha IoU 97.80%); MatAnyone-E for CPU matting | Different task/input types; not an absolute cross-model winner |
| Lip editing | VidDub 2-step for speed | 48-step teacher ~24–25× slower on three matched cases; no calibrated lip-sync winner |
| World-model speed (MOSS paired cases) | MOSS community merged 4-step | 9.049 vs 96.394s median incl. model load; quality winner not established |

## Exact remaining work and gates

| Priority | Model | Required work | Exact asset / compute gate |
|---|---|---|---|
| P1 | GRNEdit-2B Stage-LoRA | 0/3: color/style, object removal, background replacement | `GRNEdit-2B-Stage-LoRA.pth`, `HBQ_image_video_tokenizer_64dim_M4_20260626.ckpt`, matching UMT5-XXL encoder/tokenizer. Prior official release list empty and ModelScope probes 404. Validated source/weights and sufficient runtime required. |
| P1 | DreamID-V 1.3B DWPose | 3/3: D01–D03 verified | Exact official checkpoint and compatible DWPose path now verified. |
| P1 | DirectSwap 1.3B VACE / JoyAI | 0/3: head/hair, profile, occlusion on fictional adult fixtures | Authorized `vace-1.3b-ft/dit.pt` plus Wan2.1-VACE-1.3B, or `joyai-ft/lora.pt` plus matching JoyAI base; research-gated weights. Generic substitute does not count. |
| P1 | Kiwi-Edit 5B | 0/3: subject, object, background using reference photos | `kiwi-edit-5b-reference-only-diffusers` or `kiwi-edit-5b-instruct-reference-diffusers` plus matching 3B encoder and other components; prior ModelScope 404 and memory requirement. |
| P1 | Seoul World Model v1 | 0/10 street-camera trajectories, original fixed prompts/settings | Exact authorized inputs, weights and mandatory guardrail assets; viable native BF16 GPU or verified genuine TPU port. Official code is CUDA/NCCL/Transformer Engine oriented. TPU compatibility diagnostic is not actual model inference. |
| P2 | LIVoice-Simul 4B | Full translation suite | Approx. 14 GB full system, authorized checkpoint and compatible GPU. Publisher-documented 4B directions: zh↔en/ja/ko and en↔ja/ko (10 directions); no Hindi or Bengali. [Tencent release](https://github.com/Tencent/LIVoice-Simul). This is release documentation, not an inference result. |
| P2 | LIVoice-Simul 0.6B | Actual English↔Chinese tests | Exact repository previously HTTP 404/API 401; official checkpoint needed. Do not claim unsupported Hindi/Bengali based on tests that did not run. |
| P2 | Larger Ming 3.0 Tiny MoE | Matched long-form, multilingual TTS tests | 22/22 original waveforms; final FP32 KDA recovery verified. Semantic scoring remains. [Evidence](https://github.com/archivv-nptel/metest/blob/f4e7d81e15db04d0e32eaf10f51070a1ca576fe8/ming-tiny-2026-12-31/benchmark/FINAL-CASE-RECOVERY.md). |
| Separate | Phonon Bengali | Unsupported probe established | No matching native Bengali checkpoint established. Use tested Libra/MMS alternative. |
| Deferred | VidDub-SFT D04–D10 | **0 required** under 3-case revised teacher scope | D04 exact 8/48 checkpoint retained privately; do not resume unless scope explicitly expands. D01–D03 complete. |

For new asset delivery, provide official exact model files with publisher version, license, revision and checksums via an authorized private dataset or local upload. No revoked access tokens, disallowed hosts or checkpoint substitution. Do not include private credentials or licensed weights in the public report. Complete tests are not restarted. Future model results must store exact input, original output, settings, timing, actual hardware, checksum and failures; no claimed output until it exists and decodes.

### Separate 101-case world benchmark

| Model | Verified | Remaining |
|---|---:|---:|
| MOSS community merged 4-step | 35/35 | 0 |
| MOSS Base UD-Q4_K_XL | 23/23 | 0 |
| SeFi 1B Turbo | 11/11 | 0 |
| SeFi 1B Base | 12/12 | 0 |
| FlashWorld | 10/10 | 0 |
| Seoul World Model | 0/10 | 10 |

See [original world benchmark](https://github.com/darksarkar28-boop/new-order/blob/main/reports/image-world-benchmark/README.md), including original images, native scene video/view manifests, and exact prompts. Sixth dual-T4 Seoul compatibility attempt measured 527.82 seconds for a scheduler step, projecting ~10 h 16 min per case for denoising alone. TPU preflight remains unexecuted; a genuine accelerator port and authorized exact inputs/weights are required. No actual Seoul output is counted.

## Evidence audit and review

The following source documents were fetched from GitHub main and reconciled for this snapshot (blob SHA identifies the exact text version read; this is a document/receipt audit, not a rerun or rehash of every binary).

| Source document | Git blob SHA |
|---|---|
| [menda/QUICK-REVIEW-INDEX-2026-12-30.md](https://github.com/archivv-nptel/menda/blob/main/QUICK-REVIEW-INDEX-2026-12-30.md) | `ca004a0861694cee22ec1fd1cac5c235f3c0189c` |
| [menda/ALL-MODELS-BENCHMARK.md](https://github.com/archivv-nptel/menda/blob/main/ALL-MODELS-BENCHMARK.md) | `ce855b06eb38145aa7b0281b8294be952ff91392` |
| [menda/MODEL-SCORECARD.csv](https://github.com/archivv-nptel/menda/blob/main/MODEL-SCORECARD.csv) | `a2681beb14c17598965999008247199542ba250b` |
| [menda/REMAINING-MODELS.md](https://github.com/archivv-nptel/menda/blob/main/REMAINING-MODELS.md) | `63f72319df88ec584c2e05516d350b274ff64b4d` |
| [menda/video-editing-benchmark/README.md](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) | `5d606d8f492e82d6de44287ba789659a51bebad4` |
| [metest/MASTER_REPORT.md](https://github.com/archivv-nptel/metest/blob/main/MASTER_REPORT.md) | `db4ccc128e0ab0adcd5e03a6497e88db578721b9` |
| [metest/CASE_INDEX.md](https://github.com/archivv-nptel/metest/blob/main/CASE_INDEX.md) | `9630776a8f6f9c8f1cb6b1b159ee5d81a717ec9f` |
| [metest/AUDIO_INDEX.md](https://github.com/archivv-nptel/metest/blob/main/AUDIO_INDEX.md) | `1d096935e802b197d4614609d870518f5a63cd7d` |
| [menda/README.md](README.md) | `9c5dd53a885b411d9ff2b90bc8daf6d31b2551c6` |
| [menda/SeFi-four-way-comparison.md](SeFi-four-way-comparison.md) | `3cfae7ba4f97f74eed111e78072f977339a447b9` |
| [menda/video-benchmark/COMPARISON.md](video-benchmark/COMPARISON.md) | `8fb1ed10745fe5213033709aff68d35361b4781b` |
| [menda/speech-benchmark/Libra-Phonon-143-cases.md](speech-benchmark/Libra-Phonon-143-cases.md) | `1aa5ef2eefdbf96178c2b567560366fae3e204b3` |
| [menda/video-editing-benchmark/corridorkey/README.md](video-editing-benchmark/corridorkey/README.md) | `2371940df964fa1dd1c7501bd2dcb15fa2eea14d` |
| [menda/video-editing-benchmark/viddub/D01-teacher/README.md](video-editing-benchmark/viddub/D01-teacher/README.md) | `321f83f13efa9c1c98fa8ec91e3bba6f3b7c3ba1` |
| [menda/video-editing-benchmark/viddub/D02-teacher/README.md](video-editing-benchmark/viddub/D02-teacher/README.md) | `10d394740c9a3051ba8f49168a9a476fef42558d` |
| [menda/video-editing-benchmark/viddub/D03-teacher/README.md](video-editing-benchmark/viddub/D03-teacher/README.md) | `e3f306c5e6436138da58b02ab2791cb3a31b386c` |
| [Separate world report](https://github.com/darksarkar28-boop/new-order/blob/main/reports/image-world-benchmark/README.md) | `184db406e487882885edbb66ba9823cfb6c98dd0` |

The linked case-level sources link the precise prompts, input/output audio, original images and MP4s, comparison sheets, failure records, timing and hashes. Private MatAnyone-E media and deferred checkpoint artifacts remain private. The index below retains every existing model/status row, and the detailed reports retain full per-case material.

## Dashboard

| Group | State | Review |
|---|---|---|
| Speech recognition, TTS, LLM, translation | 1,580 archived rows, 1,343 audio paths / 1,155 unique byte streams; overlapping suites | [Master](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) · [Cases](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/CASE_INDEX.md) · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md) |
| Additional Libra/Phonon | 143 recorded, 142 real outputs + 1 unsupported probe | [Report](speech-benchmark/Libra-Phonon-143-cases.md) |
| Image generation | 370/370 primary; 372 PNGs; 14/14 checkpoints | [Gallery](README.md) · [SeFi comparison](SeFi-four-way-comparison.md) |
| Text-to-video | 20/20 original outputs | [Comparison](video-benchmark/COMPARISON.md) |
| Video editing | 46/55 verified, 9 left under revised scope | [Evidence](video-editing-benchmark/README.md) |
| Image/world-model benchmark (separate) | 91/101 verified; only Seoul 0/9 remains | [World-model evidence](https://github.com/darksarkar28-boop/new-order/blob/main/reports/image-world-benchmark/README.md) |
| Production voice assistant | prototype tested, not production-ready | [Complete speech report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) |

## Model-by-model results

### 1. Speech recognition (STT / ASR)

[All speech evidence and original recordings](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) · [Exact case inputs, outputs and timing](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/CASE_INDEX.md) · [Audio catalog](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md).

**Best measured:** English CPU live STT: Cohere Nano 450M (3.63× faster than 2B); English accuracy: Cohere 2B; Hindi/Bengali: OmniASR 300M (6.00% CER in the matched Indic suite).

| Model / checkpoint | Status | Verified scope | Measured result or blocker | Evidence |
|---|---|---|---|---|
| Cohere Transcribe 2 2B | Complete | 24 matched / 75 initial / 14 long | 24-pair 2282.20 s; EN WER 3.71% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/cohere-nano-vs-2b-comparison.csv) |
| Cohere Transcribe 2 Nano 450M | Complete | 24 matched | 628.62 s; EN WER 4.04% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/cohere-nano-vs-2b-comparison.csv) |
| OmniASR CTC 300M | Complete | 10-scenario suite | Hindi/Bengali CER 6.00%; median 4.70 s | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/ten-scenario-comparison.csv) |
| Whisper Small INT8 | Complete | 10-scenario suite | Hindi/Bengali CER 52.67%; median 9.14 s | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/ten-scenario-comparison.csv) |

### 2. Text-to-speech (TTS)

[All 14 two-minute listening samples and timing](ALL-MODELS-BENCHMARK.md#3-tts--14-actual-full-story-listening-versions) · [143-case Libra vs Phonon](speech-benchmark/Libra-Phonon-143-cases.md) · [Every audio file](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md).

**Best measured:** sano heart-nano 104K for CPU synthesis speed, Phonon 31M/40M for compact neural voice, Breeze TTS 2 for English readback WER (3.38% among five larger models), Ming 0.5B for larger-model speed, Qwen3-TTS 1.7B for accuracy/speed compromise. Phonon Hindi is a separate checkpoint. Libra is the tested shared multilingual choice for Bengali/Punjabi: 9.08%/9.19% CER, but slower than real time. Urdu is not reliable. The supplemental 143-case suite has 142 outputs and one unsupported Phonon Bengali rejection; its original seven 2-minute conversations were already delivered privately. No human MOS winner claimed.

| Model / checkpoint | Status | Verified scope | Measured result or blocker | Evidence |
|---|---|---|---|---|
| sano heart-nano 104K | Complete | 120s equivalent + scenarios | 0.619 s / 193.72x | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/sano-heart-nano-104k-120s-time-adjusted.wav) |
| sano 26K | Complete | 120s equivalent + scenarios | 0.638 s / 188.09x | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/sano-26k-120s-time-adjusted.wav) |
| sano heart 888K | Complete | 120s equivalent + scenarios | 0.959 s / 125.12x | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/sano-heart-888k-120s-time-adjusted.wav) |
| Tiny-Voca 4.5M | Complete | 120s equivalent + scenarios | 1.872 s / 64.11x | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Tiny-Voca-4.5M-120s-time-adjusted.wav) |
| Flite SLT | Complete | 120s equivalent + scenarios | 1.935 s / 62.01x | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Flite-slt-120s-time-adjusted.wav) |
| MMS-VITS Bengali | Complete | 120s equivalent + scenarios | 23.494 s / 5.11x; CER 19.87% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/MMS-VITS-Bengali-120s-time-adjusted.wav) |
| MMS-VITS Hindi / Spanish / French | Complete | Short scenarios | See case index | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/CASE_INDEX.md) |
| sano native Hindi / Bengali / Mandarin | Complete | Short scenarios | See compact cases | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/compact-tts-results.csv) |
| Phonon 31M English Q8 | Complete | 10 complex cases | 45.885 s / 2.62x | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Phonon-31M-Q8-120s-time-adjusted.wav) |
| Phonon 40M English Q8 | Complete | 10 complex + 18 dialogue turns | 46.792 s equivalent; dialogue 17.06 s / 109.45 s | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/speech-benchmark/Libra-Phonon-143-cases.md) |
| Phonon 40M Hindi Q8 | Complete | 18 dialogue turns | 15.64 s for 107.61 s audio; 15.13% CER | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/speech-benchmark/Libra-Phonon-143-cases.md) |
| Phonon 40M Bengali | Unsupported verified | 1 rejected probe | No output | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/speech-benchmark/Libra-Phonon-143-cases.md) |
| Libra-TTS 0.3B | Complete | 5x18 dialogues + 16 short; prior story | English 345.259 s equiv; Bengali CER 9.08% | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/speech-benchmark/Libra-Phonon-143-cases.md) |
| Ming 3.0 TTS 0.5B | Complete | 22 cases | 0.678x aggregate; EN WER 7.16% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-final-summary.csv) |
| Qwen3-TTS 0.6B | Complete | 25 cases | 0.616x aggregate; long WER 62.06% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-final-summary.csv) |
| Qwen3-TTS 1.7B | Complete | 25 cases | 0.524x; English WER 3.58% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-final-summary.csv) |
| Breeze TTS 2 Q4_K | Complete | 17 cases | 0.362x; English WER 3.38% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-final-summary.csv) |
| OmniVoice Q8 | Complete | 31 cases | 0.142x; English WER 3.88% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-final-summary.csv) |
| Ming 3.0 larger Tiny MoE | Complete | 22/22 original waveforms; 21 prior rows unchanged | 426.40 s audio / 3,466.91 s generation; final case 116.32 s / 982.95 s | [Open evidence](https://github.com/archivv-nptel/metest/blob/f4e7d81e15db04d0e32eaf10f51070a1ca576fe8/ming-tiny-2026-12-31/benchmark/FINAL-CASE-RECOVERY.md) |

### 3. Conversation and language models

[All conversation scenarios](ALL-MODELS-BENCHMARK.md#4-conversation-llm-and-pipeline-performance) · [Mythos WSP detailed report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Mythos-WSP-final-report.html).

**Best measured:** Mythos 0.8B median 2.12s first audio in optimized prototype; LFM3 1.7B better tested conversational retention/reliability. Mythos math pilot 3/7 vs original Qwen 0/7; 2.31× faster, not a full MATH-500 reproduction. Real-time production is not complete.

| Model / checkpoint | Status | Verified scope | Measured result or blocker | Evidence |
|---|---|---|---|---|
| Mythos-WSP Qwen3.5 0.8B | Complete | 44 general; paired 20 math calls | 2.12 s median first audio; 3/7 math | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Mythos-WSP-final-report.html) |
| Original Qwen3.5 0.8B | Complete | Matched 20 math calls | 0/7 math; 32768 cap on all seven | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Mythos-WSP-final-report.html) |
| LiquidAI LFM3 1.7B | Complete | Multilingual scenarios / prototype | 9.83 s original stack median first audio | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/ten-scenario-comparison.csv) |

### 4. Direct speech-to-speech translation

[All translation evidence and tested target languages](ALL-MODELS-BENCHMARK.md#5-speech-to-speech-translation) · [Exact outputs/readback](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-final-exact-output-and-readback.csv) · [Audio files](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md).

**Best measured:** SeamlessM4T v2 for completed utterances (1.41× short-case realtime; 120s English→English 67.71s, Hindi 105.29s, Bengali 100.86s). SeamlessStreaming for earlier first chunk (median 1.49s), but only 0.54× overall; 120s English→English 550.79s, Hindi 538.17s, Bengali 567.45s. Hibiki 2B faster than Zero for same French source (402.97 vs 535.33s), both inaccurate on certain facts. Direct translators are not general conversational LLMs.

| Model / checkpoint | Status | Verified scope | Measured result or blocker | Evidence |
|---|---|---|---|---|
| SeamlessM4T-v2-Large 2.3B | Complete | 84 matched; 36 short target languages | 1.410x; EN→EN 67.71s / HI 105.29s / BN 100.86s | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-final-exact-output-and-readback.csv) |
| SeamlessStreaming 2.5B | Complete | 100 actual incl 84 matched | 0.542x; early speech 78/84 | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-final-exact-output-and-readback.csv) |
| Hibiki-Zero 3B | Complete | 4 two-minute inputs | 530–551 s CPU | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Hibiki-Zero-full-comparison.csv) |
| Hibiki 2B | Complete | 1 matched French input | 402.97 s CPU; CER 24.17% | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Hibiki-matched-French-comparison.csv) |
| LIVoice-Simul 4B | Blocked | 0 verified | Full system approx 14GB; inaccessible local weights/runtime | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) |
| LIVoice-Simul 0.6B | Blocked | 0 verified | Exact repository previously 404 / API 401 | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) |

### 5. Image generation

[Prompt-by-prompt gallery with original PNGs](README.md) · [Four-way SeFi comparison, all 20 prompts](SeFi-four-way-comparison.md).

**370/370 planned cases; 372 original PNGs including 2 supplements.** 14 checkpoints complete. SeFi 2B Base preferred on 15/20 compared SeFi prompts (1B Base 3, 2B Turbo 2, 1B Turbo 0). 2B Turbo 9.27s generation-only median on dual T4 vs 2B Base 251.03s, ~27× faster under same GPU allocation but reduced quality. SiT is class-only, not directly compared with text-conditioned models.

| Model / checkpoint | Status | Verified scope | Measured result or blocker | Evidence |
|---|---|---|---|---|
| eit-a | Complete | 50 actual originals | 149.64 s median / CPU | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| eit-b | Complete | 50 actual originals | 166.18 s median / CPU | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| eit-shared-siglip | Complete | 50 actual originals | 188.64 s median / CPU | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| eit-shared-vlm-nll | Complete | 22 actual originals | 213.47 s median / CPU | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| joint-sft | Complete | 20 actual originals | 12.09 s median / Tesla T4 | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sefi-1b-base | Complete | 20 actual originals | 759.11 s median / CPU | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sefi-1b-turbo | Complete | 20 actual originals | 41.89 s median / CPU | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sefi-2b-turbo | Complete | 20 actual originals | 9.27 s median / dual Tesla T4 | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sit-256-480ep | Complete | 20 actual originals | 40.47 s median / CPU | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sit-256-800ep | Complete | 20 actual originals | 1.59 s median / Tesla T4 | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sit-256-80ep | Complete | 20 actual originals | 45.03 s median / CPU | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sit-512-400ep | Complete | 20 actual originals | 7.36 s median / Tesla T4 | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sit-512-80ep | Complete | 20 actual originals | 7.26 s median / Tesla T4 | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/README.md) |
| sefi-2b-base | Complete | 20 actual originals | 251.03 s median generation / dual Tesla T4 | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/SeFi-four-way-comparison.md) |

### 6. Text-to-video generation

[Ten exact prompt pairs, 20 original MP4s, timings and visual winners](video-benchmark/COMPARISON.md).

**20/20 complete.** FastFrames-S wins 7–3 visual assessments and 10–0 observed elapsed-time cases; median 143.94s versus Kandinsky 371.10s (2.58×). Different resolution/frame configurations: 832×480 vs reduced 352×192, so not a controlled native-quality comparison.

| Model / checkpoint | Status | Verified scope | Measured result or blocker | Evidence |
|---|---|---|---|---|
| FastFrames-S | Complete | 10/10 | 143.938s median combined; 7/10 visual | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-benchmark/COMPARISON.md) |
| Kandinsky 6.0 Lite | Complete | 10/10 | 371.104s median combined; 3/10 visual | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-benchmark/COMPARISON.md) |

### 7. Video editing

[All nine variants and case evidence](video-editing-benchmark/README.md). [CorridorKey originals](video-editing-benchmark/corridorkey/README.md). [Teacher D01](video-editing-benchmark/viddub/D01-teacher/README.md), [D02](video-editing-benchmark/viddub/D02-teacher/README.md), [D03](video-editing-benchmark/viddub/D03-teacher/README.md).

**46/55 actual (83.6%); 9 remain under the revised target.** Original scope was 90; 43 actual completed outputs are preserved. MatAnyone-E, HyperSwap, CorridorKey and VidDub student complete 10/10 each. VidDub-SFT teacher D01–D03 complete (3/3 revised); D04 Bengali checkpoint 8/48 preserved privately, D04–D10 deferred, not counted as outputs. MatAnyone-E media retained privately; only allowed evidence published. CorridorKey controlled alpha mean IoU 97.80%, not a real-world 4K benchmark. VidDub student and teacher results look similar; no formal lip-sync winner yet.

**Original VidDub student cases:** [D01](video-editing-benchmark/viddub/D01/README.md) · [D02](video-editing-benchmark/viddub/D02/README.md) · [D03](video-editing-benchmark/viddub/D03/README.md) · [D04](video-editing-benchmark/viddub/D04/README.md) · [D05](video-editing-benchmark/viddub/D05/README.md) · [D06](video-editing-benchmark/viddub/D06/README.md) · [D07](video-editing-benchmark/viddub/D07/README.md) · [D08](video-editing-benchmark/viddub/D08/README.md) · [D09](video-editing-benchmark/viddub/D09/README.md) · [D10](video-editing-benchmark/viddub/D10/README.md).

| Model / checkpoint | Status | Verified scope | Measured result or blocker | Evidence |
|---|---|---|---|---|
| MatAnyone-E | Complete | 10/10 | 774 frames; 1.83 FPS model CPU, 514.03s end-to-end. 5 good, 4 partial, 1 poor. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| GRNEdit-2B Stage-LoRA | Cached weights; G01 running | 0/3 | Exact official full Stage-LoRA checkpoint, matching HBQ tokenizer and UMT5-XXL resources required. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| DreamID-V 1.3B DWPose | Complete | 3/3 | D01–D03 verified; D03 lighting/facial expression drift. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| DirectSwap VACE / JoyAI | Weight source blocked | 0/3 | Research NC weights (VACE or JoyAI adaptation with matching base); do not substitute generic VACE. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| HyperSwap 1C 256 | Complete | 10/10 | 240 frames, 489.407s end-to-end, 0.490 FPS on CPU. 7 good, 3 partial. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| CorridorKey 2.0 | Complete | 10/10 actual; 20 output streams | 54.69s median / 48 frames, dual T4, mean IoU 97.80% | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/corridorkey/README.md) |
| Kiwi-Edit 5B | Cached weights; inference pending | 0/3 | Exact reference-trained checkpoint and matching dependencies. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| VidDub 2-step | Complete | 10/10 | 10 exact BF16 outputs verified; latest D10 682.69 s; 0 pending. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| VidDub-SFT 48-step | Complete revised scope | 3/3 | Three exact 48-step BF16 outputs; D03 16221.85 s; D04 checkpoint preserved, remaining teacher cases deferred. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |

## What remains — exact queue

| Model | Remaining | Current gate |
|---|---:|---|
| VidDub-SFT 48-step teacher | 0 required | D01–D03 complete under revised scope; D04–D10 deferred. D04 exact 8/48 checkpoint retained privately. |
| GRNEdit-2B Stage-LoRA | 3 | Need authorized exact Stage-LoRA and HBQ/UMT5 dependencies. |
| DreamID-V 1.3B DWPose | 0 | D01–D03 verified; no remaining cases. |
| DirectSwap 1.3B VACE / JoyAI | 3 | Research-gated weights require official access; no generic substitute counted. |
| Kiwi-Edit 5B | 3 | Need authorized reference-conditioned exact checkpoint and dependencies. |
| **Total video editing** | **11/55 remaining** | **44 actually completed; 9 outstanding across four models**. |
| Seoul World Model v1 (separate benchmark) | 10 of 10 | 91/101 combined world cases complete (MOSS 58, SeFi 23, FlashWorld 10); no native Seoul output. TPU compatibility retry canceled at the 13:15 IST deadline after no allocation. Evening live check still showed no active events and both sessions off. An independent empty TPU notebook showed queue position #1,933; it was also stopped, with 20 TPU hours unused. Dual-T4 measured 527.82s per scheduler step; projected denoising alone ~10h16m/case. |
| Ming larger Tiny MoE | 22/22 valid WAVs | 67/67 files SHA-verified; all 22 completed; semantic scoring remains, distinct from dense 0.5B. |
| LIVoice-Simul 4B | Full suite not yet run | Full-system weights/runtime and sufficient GPU/RAM. |
| LIVoice-Simul 0.6B | English↔Chinese tests not yet run | Exact checkpoint previously unavailable. |
| Phonon Bengali | Unsupported, not counted as model failure queue | No native Bengali checkpoint established; use tested Libra or MMS for Bengali. |

**Further validation, separate from completed scope:** real microphone/speaker 30–60 minute English/Hindi/Bengali calls, 1/5/10 concurrent calls, noisy input, reconnects and native-speaker quality; two-minute bidirectional translation in all 36 spoken target languages; larger math sample with identical settings; blind TTS naturalness/MOS; image matched 3-seed native-resolution OCR/count/anatomy; native comparable resolution longer videos; higher-resolution longer editing and calibrated lip-sync/temporal metrics. See [complete remaining register](REMAINING-MODELS.md).

## How to review

- [All 57 model/status rows (CSV)](MODEL-SCORECARD.csv)
- [Exact speech cases](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/CASE_INDEX.md) and [playable audio catalog](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md)
- [All 372 image outputs, prompt-level evidence](README.md) and [SeFi side-by-side results](SeFi-four-way-comparison.md)
- [All 20 matched text-to-video outputs](video-benchmark/COMPARISON.md)
- [All completed video-edit results](video-editing-benchmark/README.md)

Do not add archived rows to image/video counts as a unique generation total. Normalized 120-second TTS copies are distinct from native recordings, ASR readback is not human speech quality, and blocked tests have no invented results. Model weights and credentials are excluded. No existing image, audio, video or result is altered by this index.

## 31 December, 22:41 IST — Ming Tiny checkpoint recovered

- Successfully recovered 38 complete publisher files from the earlier CPU interactive Kaggle session and independently verified all 38 SHA-256 digests. Completed the remaining 29 in isolated storage, verified their SHA-256 digests and atomically copied the new files into persistent Kaggle working storage. **67/67 official files, 18,006,965,456 bytes, zero digest mismatches.** The private notebook was still in CPU interactive mode; Quick Save #2 remained pending. No TPU was used.
- [Exact 67-file checkpoint receipt](https://github.com/archivv-nptel/metest/blob/main/ming-tiny-2026-12-31/checkpoint-receipt.json) (SHA-256 `8d5b77d6e0f08d61cc0157b6cb66bf613b7165164f3967b5f25d4d6e7314c7b5`) and pinned publisher inference source `c88c023ea6ccc08fd1e7a1d289cb6246c21deff1` verified. The remaining GPU gate is actual BF16 chunk-KDA and whole-layer model parallel inference on both T4s. **No Ming Tiny waveform, speed measurement or benchmark result is claimed yet.** Existing completed counts and winners are unchanged. No model weights or credentials are published.
