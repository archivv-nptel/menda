# Quick review — all model tests completed and remaining

**Evidence snapshot: 31 December 2026, evening IST.** See the [complete updated year-end benchmark status](FINAL-BENCHMARK-STATUS-2026-12-31.md) for all model rows, exact pending assets, separate world cases and live GPU/TPU quota. This is a start-to-date review index, **not an assertion that every requested test is finished**. All results below are from actual preserved outputs or explicitly identified failures. The complete case-level benchmark remains in [ALL-MODELS-BENCHMARK.md](ALL-MODELS-BENCHMARK.md), and the [57-row scorecard](MODEL-SCORECARD.csv) contains exact measurements and evidence links.

## Dashboard

| Group | State | Review |
|---|---|---|
| Speech recognition, TTS, LLM, translation | 1,580 archived rows, 1,343 audio paths / 1,155 unique byte streams; overlapping suites | [Master](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) · [Cases](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/CASE_INDEX.md) · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md) |
| Additional Libra/Phonon | 143 recorded, 142 real outputs + 1 unsupported probe | [Report](speech-benchmark/Libra-Phonon-143-cases.md) |
| Image generation | 370/370 primary; 372 PNGs; 14/14 checkpoints | [Gallery](README.md) · [SeFi comparison](SeFi-four-way-comparison.md) |
| Text-to-video | 20/20 original outputs | [Comparison](video-benchmark/COMPARISON.md) |
| Video editing | 43/55 verified, 12 left under revised scope | [Evidence](video-editing-benchmark/README.md) |
| Image/world-model benchmark (separate) | 91/101 verified; only Seoul 0/10 remains | [World-model evidence](https://github.com/darksarkar28-boop/new-order/blob/main/reports/image-world-benchmark/README.md) |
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
| Ming 3.0 larger Tiny MoE | Blocked | 0 verified | Hardware unavailable | [Open evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) |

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

**43/55 actual (78.2%); 12 remain under the revised target.** Original scope was 90; 43 actual completed outputs are preserved. MatAnyone-E, HyperSwap, CorridorKey and VidDub student complete 10/10 each. VidDub-SFT teacher D01–D03 complete (3/3 revised); D04 Bengali checkpoint 8/48 preserved privately, D04–D10 deferred, not counted as outputs. MatAnyone-E media retained privately; only allowed evidence published. CorridorKey controlled alpha mean IoU 97.80%, not a real-world 4K benchmark. VidDub student and teacher results look similar; no formal lip-sync winner yet.

**Original VidDub student cases:** [D01](video-editing-benchmark/viddub/D01/README.md) · [D02](video-editing-benchmark/viddub/D02/README.md) · [D03](video-editing-benchmark/viddub/D03/README.md) · [D04](video-editing-benchmark/viddub/D04/README.md) · [D05](video-editing-benchmark/viddub/D05/README.md) · [D06](video-editing-benchmark/viddub/D06/README.md) · [D07](video-editing-benchmark/viddub/D07/README.md) · [D08](video-editing-benchmark/viddub/D08/README.md) · [D09](video-editing-benchmark/viddub/D09/README.md) · [D10](video-editing-benchmark/viddub/D10/README.md).

| Model / checkpoint | Status | Verified scope | Measured result or blocker | Evidence |
|---|---|---|---|---|
| MatAnyone-E | Complete | 10/10 | 774 frames; 1.83 FPS model CPU, 514.03s end-to-end. 5 good, 4 partial, 1 poor. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| GRNEdit-2B Stage-LoRA | Weight source blocked | 0/3 | Exact official full Stage-LoRA checkpoint, matching HBQ tokenizer and UMT5-XXL resources required. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| DreamID-V 1.3B DWPose | Weight source blocked | 0/3 | DreamID-V exact checkpoint + Wan2.1 VAE/T5 + DWPose. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| DirectSwap VACE / JoyAI | Weight source blocked | 0/3 | Research NC weights (VACE or JoyAI adaptation with matching base); do not substitute generic VACE. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| HyperSwap 1C 256 | Complete | 10/10 | 240 frames, 489.407s end-to-end, 0.490 FPS on CPU. 7 good, 3 partial. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| CorridorKey 2.0 | Complete | 10/10 actual; 20 output streams | 54.69s median / 48 frames, dual T4, mean IoU 97.80% | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/corridorkey/README.md) |
| Kiwi-Edit 5B | Weight source blocked | 0/3 | Exact reference-trained checkpoint and matching dependencies. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| VidDub 2-step | Complete | 10/10 | 10 exact BF16 outputs verified; latest D10 682.69 s; 0 pending. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |
| VidDub-SFT 48-step | Complete revised scope | 3/3 | Three exact 48-step BF16 outputs; D03 16221.85 s; D04 checkpoint preserved, remaining teacher cases deferred. | [Open evidence](https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md) |

## What remains — exact queue

| Model | Remaining | Current gate |
|---|---:|---|
| VidDub-SFT 48-step teacher | 0 required | D01–D03 complete under revised scope; D04–D10 deferred. D04 exact 8/48 checkpoint retained privately. |
| GRNEdit-2B Stage-LoRA | 3 | Need authorized exact Stage-LoRA and HBQ/UMT5 dependencies. |
| DreamID-V 1.3B DWPose | 3 | Need authorized dreamidv.pth, matching Wan2.1 VAE/T5 and DWPose. |
| DirectSwap 1.3B VACE / JoyAI | 3 | Research-gated weights require official access; no generic substitute counted. |
| Kiwi-Edit 5B | 3 | Need authorized reference-conditioned exact checkpoint and dependencies. |
| **Total video editing** | **12/55 remaining** | **43 actually completed; 12 blocked across four models**. |
| Seoul World Model v1 (separate benchmark) | 10 of 10 | 91/101 combined world cases complete (MOSS 58, SeFi 23, FlashWorld 10); no native Seoul output. TPU compatibility retry canceled at the 13:15 IST deadline after no allocation. An independent empty TPU notebook showed queue position #1,933; it was also stopped, with 20 TPU hours unused. Dual-T4 measured 527.82s per scheduler step; projected denoising alone ~10h16m/case. |
| Ming larger Tiny MoE | Full suite not yet run | Memory/weights needed, distinct from verified dense 0.5B. |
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
