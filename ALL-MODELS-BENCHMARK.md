# AI model benchmark — complete start-to-date comparison and remaining-test register

**2 January 2027 live update (00:02 IST): 44/55 video-editing cases verified (80.0%), 11 remaining.** DreamID-V now 1/3: exact D01 generated a 512×512, 21-frame, 12 FPS, 1.75 s clip in 1,375.22 s (20-step denoising 17m09s). [Original clip and receipt](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D01). D02 is running; D03 pending. Official public GRNEdit/Kiwi weights were verified in earlier attempts but no outputs yet; both 0/3. DirectSwap 0/3 gated; scorecard remains 50/57 fully complete, with DreamID now partial. Prior dated figures below are historical. No TPU/Seoul run.

**31 December 2026 scope revision (11:59 IST): 43/55 retained output targets verified; 12 tests remain.** At the owner's request, each of the four unfinished video-editing models now requires three distinct scenarios rather than ten. Existing 40 outputs from MatAnyone-E, HyperSwap, CorridorKey and VidDub student remain intact, and VidDub-SFT D01–D03 fulfill its revised three-case target. D04's exact 8/48-step checkpoint is preserved privately, with no completed output claimed; D04–D10 are deferred, not counted as completed. The earlier 43/90 figures below are historical, not the current target. Evening live Kaggle check: GPU T4×2 has 0/45 hours remaining; TPU v5e-8 has its full 20 hours unused. Both sessions are off, no active events, no queue position. Seoul remains 0/10 in the separate world benchmark. See [updated comprehensive status](FINAL-BENCHMARK-STATUS-2026-12-31.md).

| Remaining model | Three test scenarios (planned, not run) | Exact blocker |
|---|---|---|
| GRNEdit-2B Stage-LoRA | Color/style instruction; object removal; background replacement | Full official Stage-LoRA checkpoint, HBQ video tokenizer and UMT5-XXL weights missing on authorized hosts. |
| DreamID-V 1.3B DWPose | Frontal, head-turn, variable-light face replacement on fictional adults | Official dreamidv.pth, matching Wan2.1 VAE/T5 and DWPose compatibility. |
| DirectSwap VACE/JoyAI | Hair/head swap, profile, occlusion on fictional adults | Exact research VACE adaptation or JoyAI LoRA plus matching base weights inaccessible. |
| Kiwi-Edit 5B | Reference subject replacement; object replacement; background replacement | Exact reference-trained Diffusers checkpoint and matching dependencies inaccessible; adequate memory required. |


**Evidence cutoff: 29 December 2026, 23:13 IST for completed CorridorKey verification; SeFi 2B Base verified at 19:36 IST.** Speech and video reports reflect their verified original runs. This report is a navigable consolidated index, not a rerun. All model names, exact inputs, actual outputs, settings, timings, failures, and remaining work are grouped by task, with original evidence in the two connected repositories.

## 1. Executive dashboard

| Track | Verified evidence | Completion / current state | Original evidence |
|---|---|---|---|
| Speech (STT, TTS, LLM, translation, pipeline) | 1,343 archived audio paths, 1,155 unique byte streams, 1,580 recorded rows across 25 tables | Published; rows overlap, not 1,580 unique calls | [Master speech report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) · [Exact cases](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/CASE_INDEX.md) · [Audio catalog](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md) |
| Additional Libra vs Phonon multilingual suite | 143 recorded cases = 142 actual outputs + 1 unsupported-language rejection; seven 120-second dialogues | Exact transcript and timing supplement published; originals retained in owner-held evidence archive | [All 143 cases](speech-benchmark/Libra-Phonon-143-cases.md) |
| Text / class image generation | 372 original PNGs (370 of 370 planned primary + 2 supplemental) | 100% primary; 14 of 14 checkpoints complete | [Every prompt and original](README.md) · [2B Turbo](SeFi-2B-Turbo-comparison.md) |
| Text-to-video generation | 20 original MP4s, 10 matched prompts × two models | 20/20 complete | [Complete comparison](video-benchmark/COMPARISON.md) |
| Video editing | 44 actual cases, 11 remaining; revised 55 target | 44/55 actual; no claim of inference for blocked/prepared cases | [Editing benchmark](video-editing-benchmark/README.md) |
| Production voice assistant | Real prototype turns, ten scenarios, classroom and interpreter | Prototype only; real-device sustained and multilingual validation remains | [Prototype evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/prototype-v2/) |

**Important:** speech counts are archived inventory, not a sum of independent model calls. Supplemental Libra audio is not counted in the baseline archive total. MatAnyone-E demo media is owner-held, not publicly redistributed; reports and allowable evidence are published. No model weights, secrets or private source files are part of the GitHub report. [Machine-readable scorecard](MODEL-SCORECARD.csv).

## 2. Winners by use case — based on actual tests

| Need | Best measured choice / shortlist | Evidence and limitation |
|---|---|---|
| English live STT on CPU | **Cohere Nano 450M** | 3.63× faster than 2B matched aggregate; 4.04% vs 3.71% English WER. |
| English STT accuracy first | **Cohere 2B** | Lower WER, 5.11 GiB peak vs Nano 2.02 GiB; precision and noise errors. |
| Hindi / Bengali STT | **OmniASR CTC 300M** | 6.00% CER in matched Indic suite vs Whisper 52.67% and Cohere around 100%; test dialects. |
| Fastest English TTS | **sano heart-nano 104K** | 193.72× realtime; 0.619 s normalized 2-minute equivalent. Not a naturalness ranking. |
| Small precision-oriented TTS | **Tiny-Voca 4.5M** | 64.11× long story, decimal preserved in matched invoice; compact and fast. |
| Small neural English voice | **Phonon 31M/40M** | 31M practical size/licensing; 40M English dialogue 17.06 s for 109.45 s audio. Number errors remain. |
| Larger English TTS accuracy | **Breeze TTS 2** | Lowest WER 3.38% in matched five-model suite. Libra tied Breeze at 1.76% on long story only. |
| Large TTS speed / quality trade-off | **Ming 0.5B for speed**, **Qwen3-TTS 1.7B for accuracy/speed** | Ming 0.678× overall, Qwen 1.7B 0.524× and 3.58% WER; both below realtime CPU. |
| Hindi fast voice | **Phonon 40M Hindi** | 15.64 s for 107.61 s dialogue; Libra lower CER 9.56% vs Phonon 15.13% but much slower. |
| Bengali / Punjabi shared multilingual voice | **Libra-TTS** | Bengali dialogue CER 9.08%, Punjabi 9.19%; 350.94/360.02 s CPU. MMS Bengali is faster but different suite. Urdu CER 47.40% means no reliable Urdu winner. |
| English low-latency conversation | **Mythos-WSP 0.8B** | Optimized prototype median first audio 2.12 s; small reasoning model makes errors. |
| Conversational memory/reliability | **LFM3 1.7B** | Best measured memory in tested scenarios; multilingual arithmetic still weak. |
| Math vs original 0.8B | **Mythos-WSP** | 3/7 vs 0/7; 2.31× faster paired reasoning, not a reproduction of full MATH-500 and not reliable for live reasoning. |
| Completed utterance speech translation | **SeamlessM4T-v2-Large** | 1.41× across 84 short paired cases; 67.71 s English→English for 120 s input. |
| Earliest incremental spoken translation | **SeamlessStreaming** | Audio before end of source on 78/84; 0.542× overall CPU, unsuitable for sustained realtime without improvements. |
| French→English Hibiki | **Hibiki 2B** | 402.97 vs 535.33 s for exact same 120 s French input; neither reliably preserved dates/names. |
| Fastest observed text-conditioned image run | **SeFi 2B Turbo** | 9.27 s median generation-only dual T4; Joint SFT 12.09 s single T4; different GPU allocation, steps, and quality. |
| Fastest tested CPU text image | **SeFi 1B Turbo** | 41.89 s median, but major quality failures; EiT-A 149.64 s is fastest tested CPU EiT. |
| Text image quality | **EiT-A / Joint-SFT / SeFi 1B Base are candidates** | Detailed per-prompt visual evidence, not a calibrated aggregate ranking. 1B Base stronger than 1B Turbo; 2B Turbo improved over 1B Turbo. 2B Base preferred in 15/20 four-way SeFi single-seed visual assessments; calibrated overall ranking remains outstanding. |
| Class-only image generation | **SiT-256-800ep** (observed GPU speed) | 1.59 s median; compare only class models, not direct text images. Higher native 512 resolution variants assessed separately. |
| Text-to-video | **FastFrames-S** | 7/10 qualitative visual wins, 10/10 observed elapsed-time wins; 2.58× median faster in mismatched-res configurations. |
| Background replacement | **MatAnyone-E** (only verified candidate) | 10/10 completed, 5 good/4 partial/1 poor; no comparable rival yet. |
| Localized synthetic face replacement | **HyperSwap 1C 256** (only verified candidate) | 10/10 completed, 7 good/3 partial; not a full-head or multi-model GPU winner. |
| Green/blue-screen keying | **CorridorKey 2.0 (only tested candidate)** | 10/10 synthetic matched cases, IoU97.80%, median54.69s, 16/8 Hann windows on T4. |
| Full-head replacement / V2V instruction editing / lip sync | **No tested winner yet** | Exact authorized weights/hardware pending; do not treat publisher claims as local results. |

Hardware differences, model parameter naming vs total loaded parameters, durations and output settings prevent an overall universal champion. Timing is real observed wall time; normalized 120-second TTS estimates are calculated from native speech duration. WER/CER is ASR readback, not human MOS. Video and image observations are sampled qualitative judgments, not blinded or standardized benchmark scores.

## 3. Full speech model inventory, exact inputs and outputs

All public audio files, exact input texts, final output transcripts, case timings and errors are in the following pinned archive. Every measured source row has its own readable Markdown detail page. Original WAVs/MP3s and exact 120-second listening copies are distinct.

## 2. STT / ASR

### Cohere paired 24 clips

| Measurement | 2B BF16 | Nano 450M BF16 |
| --- | --- | --- |
| Weights | 4.29 GB | 0.91 GB |
| Peak RAM | 5.11 GiB | 2.02 GiB |
| Total processing | 2,282.20 s | 628.62 s |
| Complex English WER | 3.71% | 4.04% |
| 11 language WER | 7.87% | 9.50% |
| ZH/JA/KO CER | 17.04% | 18.41% |
| 120s complex English | 113.16 s | 28.03 s |
| Winner on 24 paired recordings | 11 strict wins; 10 ties | 3 strict wins; 10 ties (matched/beat on 13/24) |

Both models confused 0.003 mm with 0.03 mm in a precision case. Both struggled with difficult names, fast speech and repetitions; the initial 2B benchmark missed speech at 0/−5 dB and had one unexpectedly expensive empty-waveform case. The 75-call original benchmark includes normal/invalid tests, clean/male/female samples, word-time alignment, short/long, mixed language, codecs, noise and all 14 supported languages.

- [24-pair exact input, both transcripts, errors, timing and hashes](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/cohere-nano-vs-2b-comparison.csv)
- [75-call report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/cohere-transcribe-2-local-report.html), [exact rows](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/test-results.csv), [input fixtures](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-2b-initial/)

### All 14 actual 120-second Cohere 2B inputs

| Language | CPU seconds | Input speed | Error | Audio |
| --- | --- | --- | --- | --- |
| English | 101.91 | 1.18× | WER 7.14% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/en.wav) |
| Arabic | 118.89 | 1.01× | WER 7.22% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/ar.wav) |
| German | 99.15 | 1.21× | WER 8.98% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/de.wav) |
| Greek | 151.09 | 0.79× | WER 9.52% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/el.wav) |
| Spanish | 105.83 | 1.13× | WER 2.58% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/es.wav) |
| French | 127.06 | 0.94× | WER 7.53% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/fr.wav) |
| Italian | 136.03 | 0.88× | WER 0.00% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/it.wav) |
| Japanese | 121.75 | 0.99× | CER 2.68% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/ja.wav) |
| Korean | 124.60 | 0.96× | CER 23.96% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/ko.wav) |
| Dutch | 84.54 | 1.42× | WER 2.79% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/nl.wav) |
| Polish | 144.91 | 0.83× | WER 6.70% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/pl.wav) |
| Portuguese | 97.50 | 1.23× | WER 45.83% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/pt.wav) |
| Vietnamese | 76.93 | 1.56× | WER 3.11% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/vi.wav) |
| Chinese (Mandarin) | 140.72 | 0.85× | CER 24.32% | [Input](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-nano-vs-2b/two-minute/zh.wav) |

Input clips are FLEURS-derived and repeated/padded to 120s, not all unique spontaneous speech. Exact transcripts and reference texts are in [results](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-2b-two-minute/) and [paired report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/cohere-nano-vs-2b-report.html).

### Same ten-scenario multilingual comparison

| Model | English/Spanish/French WER | Hindi/Bengali CER | Median seconds per clip |
| --- | --- | --- | --- |
| Cohere 2B BF16 | 10.87% | 100% | 13.62 |
| Cohere Nano BF16 | 11.96% | 106.67% | 5.48 |
| OmniASR CTC 300M | 16.85% | 6.00% | 4.70 |
| Whisper Small INT8 244M | 12.50% | 52.67% | 9.14 |

CER can exceed 100% because insertions count as errors. Separate short conversation tests: OmniASR Hindi average CER 1.45% vs Whisper 18.03%; Bengali 11.31% vs Whisper 101.52%. These are small original scenario sets, not official language-wide scores. Cohere supports 14 tested languages; it did not reliably recognize Hindi/Bengali.

[All 337 scenario rows](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/ten-scenario-comparison.csv) · [All multilingual rows](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/multilingual-results.csv).

## 3. TTS — 14 actual full-story listening versions

The English rows use the same complete horror/science story; the MMS Bengali row uses its Bengali translation and CER. Listen to the pitch-preserving 120-second versions or the original native-duration files. Every link below was matched to the recorded SHA-256.

| Model | Language | Native speech sec | Actual synthesis sec | 120s equivalent sec | Speed × | Readback error | Native | Exact 2:00 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sano-heart-nano-104k | English | 147.77 | 0.763 | 0.619 | 193.72 | WER 2.94% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/sano-nano-long-story.mp3) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/sano-heart-nano-104k-120s-time-adjusted.wav) |
| sano-26k | English | 131.93 | 0.701 | 0.638 | 188.09 | WER 4.71% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/tts-two-minute-extra/previous/sano-26k-long-story.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/sano-26k-120s-time-adjusted.wav) |
| sano-heart-888k | English | 149.27 | 1.193 | 0.959 | 125.12 | WER 2.94% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/sano-heart-long-story.mp3) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/sano-heart-888k-120s-time-adjusted.wav) |
| Tiny-Voca-4.5M | English | 116.09 | 1.811 | 1.872 | 64.11 | WER 3.23% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/tiny-voca-long-story.mp3) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Tiny-Voca-4.5M-120s-time-adjusted.wav) |
| Flite-slt | English | 126.00 | 2.032 | 1.935 | 62.01 | WER 4.71% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/tts-two-minute-extra/previous/flite-long-story.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Flite-slt-120s-time-adjusted.wav) |
| MMS-VITS-Bengali | Bengali | 185.01 | 36.223 | 23.494 | 5.11 | CER 19.87% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/tts-two-minute-extra/previous/mms-bengali-long-story.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/MMS-VITS-Bengali-120s-time-adjusted.wav) |
| Phonon-31M-Q8 | English | 120.40 | 46.038 | 45.885 | 2.62 | WER 2.94% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-complex-english/10-long-horror-explainer.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Phonon-31M-Q8-120s-time-adjusted.wav) |
| Phonon-40M-Q8 | English | 119.76 | 46.698 | 46.792 | 2.56 | WER 2.94% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/phonon-40m/40M/10-long-horror-explainer.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Phonon-40M-Q8-120s-time-adjusted.wav) |
| Ming-0.5B-Q8 | English | 112.30 | 161.383 | 172.448 | 0.70 | WER 10.00% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/major-tts/ming/ming/10-long-horror-explainer.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Ming-0.5B-Q8-120s-time-adjusted.wav) |
| Qwen3-TTS-0.6B-Q8 | English | 138.88 | 221.661 | 191.527 | 0.63 | WER 62.06% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/major-tts/qwen06/qwen06/10-long-horror-explainer.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Qwen3-TTS-0.6B-Q8-120s-time-adjusted.wav) |
| Qwen3-TTS-1.7B-Q8 | English | 108.08 | 208.152 | 231.109 | 0.52 | WER 2.94% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/major-tts/qwen17/qwen17/10-long-horror-explainer.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Qwen3-TTS-1.7B-Q8-120s-time-adjusted.wav) |
| Breeze-TTS2-Q4 | English | 139.94 | 381.523 | 327.160 | 0.37 | WER 1.76% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/major-tts/breeze/breeze/10-long-horror-explainer.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Breeze-TTS2-Q4-120s-time-adjusted.wav) |
| Libra-TTS-0.3B | English | 154.16 | 443.552 | 345.259 | 0.35 | WER 1.76% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/tts-two-minute-extra/previous/libra-long-story.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Libra-TTS-0.3B-120s-time-adjusted.wav) |
| OmniVoice-Q8 | English | 139.64 | 1314.460 | 1129.585 | 0.11 | WER 3.82% | [Native](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/major-tts/omni/omni/10-long-horror-explainer.wav) | [2 min](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/OmniVoice-Q8-120s-time-adjusted.wav) |

[Exact timings, filenames, tempo factors and SHA-256](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/all-tts-120s-final-timings.csv).

### Compact model eight-passage matched English suite

| Model | Measured synthesis | Realtime throughput | Readback WER |
| --- | --- | --- | --- |
| Tiny-Voca 4.5M | 5.19s | 70.89× | 3.78% |
| sano heart 888K | 4.04s | 111.92× | 3.98% |
| sano heart-nano 104K | 2.56s | 175.97× | 3.78% |
| Phonon 40M | 185.59s | 2.13× | 3.48% |

Tiny-Voca and sano preserved the decimal in the matched invoice test; Phonon sometimes mispronounced 0.003 as 0.03. The 56-clip compact suite also covered sano 26K, Hindi/Bengali/Mandarin and Libra adapted local PyTorch. Long Libra generated 154.16 seconds in 443.55 seconds with 1.76% English WER. Phonon 31M and 40M were tested on ten complex English inputs; 40M gave a small accuracy improvement but was about 30% slower in the full original suite. English/Hindi Phonon checkpoints are distinct.

[All 56 readbacks, references and timings](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/compact-tts-results.csv) · [Phonon paired report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/phonon31-vs-40-comparison.csv).

### Complete 120-case larger-model suite

| Model | Package GB | Cases | Audio sec | Synthesis sec | Speed | Full EN WER | Long story WER | Dialogue WER |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OmniVoice Q8 | 1.350 | 31 | 537.43 | 3797.67 | 0.142× | 3.88% (39/1006) | 3.82% (13/340) | 0.00% (0/89) |
| Ming 3.0 TTS 0.5B Q8 | 1.742 | 22 | 418.80 | 618.14 | 0.678× | 7.16% (72/1006) | 10.00% (34/340) | 0.00% (0/89) |
| Qwen3-TTS 0.6B Q8 | 1.991 | 25 | 468.88 | 760.89 | 0.616× | 24.06% (242/1006) | 62.06% (211/340) | 0.00% (0/89) |
| Qwen3-TTS 1.7B Q8 | 2.695 | 25 | 444.16 | 847.78 | 0.524× | 3.58% (36/1006) | 2.94% (10/340) | 0.00% (0/89) |
| Breeze TTS2 Q4_K | 2.539 | 17 | 479.50 | 1325.95 | 0.362× | 3.38% (34/1006) | 1.76% (6/340) | 0.00% (0/89) |

Breeze had the best full English readback among the five, Qwen 1.7B close and faster; Ming 0.5B fastest among this large suite. Qwen 0.6B long-form failure is retained, not hidden. OmniVoice had broader language support but was costly on CPU. The larger Ming Tiny MoE checkpoint ran on dual T4 using an official mathematical reference compatibility backend, initially yielding 21/22 WAVs (310.08 s / 2,483.96 s), with final exact long input failing at 298.3035 s (`FloatingPointError: FIRST_NONFINITE KDA output`). On 1 January 2027, the FP32-KDA recovery produced the original final exact input as a real 116.32 s native 44.1 kHz WAV in 982.95 s. SHA-256, PCM duration and non-silence independently verified; all 21 previous successful receipt rows unchanged. **22/22** cases completed (426.40 s native audio / 3,466.91 s synthesis). [Full exact input, native audio, timings and evidence](https://github.com/archivv-nptel/metest/blob/f4e7d81e15db04d0e32eaf10f51070a1ca576fe8/ming-tiny-2026-12-31/benchmark/FINAL-CASE-RECOVERY.md). Semantic readback is pending and GPU-reference timings are not comparable with earlier CPU tests. **No human voice-quality rankings are claimed.**

[120 actual rows with exact input, output readback, file and hash](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-results%281%29.csv) · [full report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-final-report.html).

### Other TTS checkpoints and engines

Phonon 31M EN Q8, Phonon 40M EN and HI Q8, Flite, MMS Bengali/Hindi/Spanish/French, sano native Hindi/Bengali/Mandarin, Tiny-Voca 4.5M, Libra 0.3B, Breeze TTS 2, OmniVoice Q8, Ming 0.5B Q8, Qwen3-TTS 0.6B and 1.7B Q8 were exercised in at least one actual test. Short and long results are separated in the detailed tables. No Bengali Phonon checkpoint was established.

## 4. Conversation LLM and pipeline performance

- Initial local streaming stack: Cohere Nano Q4 ONNX + LiquidAI LFM3-1.7B Q4_K_M + Phonon40M, 15 real turns, eight unit/transport tests, median voice-to-voice first audio 9.83s, barge-in stop about 215 ms after detection, 0 stale packets after clear.
- Optimized Mythos-WSP 0.8B prototype: 2.12s median first audio in the tested configuration, faster but multilingual regressions; this is not a physical microphone or sustained-network latency measurement.
- In ten-scenario testing, Mythos and LFM answered English arithmetic/precision correctly; original Qwen failed both. All three failed direct Hindi/Bengali arithmetic, improved by English relay. LFM showed the strongest measured memory. The 19:00 French appointment was mistranslated by Seamless into 9 o’clock; subsequent LLM answers inherited the error.
- Hindi prototype OmniASR + LFM + Phonon40 HI: median ASR 0.64s, first TTS PCM 28–209ms, sequential first audio about 6.10s. Bengali I/O worked but reliable Bengali conversation did not. Spanish/French Whisper+LFM+MMS first audio median 9.80/12.78s.
- Mythos 44 general checks: non-thinking 17 pass, 5 partial, 14 fail; thinking 1/8 pass under deliberately short 768-token cap. Not a valid test of the published math claim.

[Original app source](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/prototype-v1/) · [Optimized app source](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/prototype-v2/) · [V1 actual turns](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/s2s-benchmark.csv) · [V2 actual turns](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/mythos-v2-results.csv) · [44 general checks](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/mythos-capability-benchmark.csv).

### Exact BF16 Mythos WSP math pilot

| Subject | Gold | WSP answer | WSP tokens | WSP CPU sec | Original answer | Original tokens | Original CPU sec |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Algebra | -2 | -2 | 13106 | 544.98 | No final box | 32768 | 1850.85 |
| Counting & Probability | \frac{1}{3} | No final box | 32768 | 1885.60 | No final box | 32768 | 1955.87 |
| Geometry | 8 | 48 | 14480 | 668.72 | No final box | 32768 | 2111.47 |
| Intermediate Algebra | 40 | 0 | 11277 | 485.08 | No final box | 32768 | 2000.68 |
| Number Theory | 9 | 9 | 2837 | 101.00 | No final box | 32768 | 2072.13 |
| Prealgebra | 1 | 1 | 4534 | 184.42 | No final box | 32768 | 2241.84 |
| Precalculus | \sqrt{66} | No final box | 32768 | 2433.48 | No final box | 32768 | 2315.52 |

WSP 3/7 correct (42.86%) vs original 0/7, 2/7 vs 7/7 full-cap failures, 15,967 vs 32,768 mean tokens; 6,303.28 vs 14,548.36 seconds aggregate of seven true thinking questions (2.31×). 20 real calls including publisher demonstration and four nonthinking controls took 23,141.48s. Exact publisher BF16 and matched original BF16 converter: 307 of 320 tensors identical, six substantially changed tensors, seven single-FP32-ULP differences. The publisher reported 58.7% vs 7.3% on MATH-500 (2,000 samples); this seven-subject CPU pilot does not reproduce that study. [Publisher model card](https://huggingface.co/keyvan-ai/Mythos-WSP-Qwen3.5-0.8B).

[Full report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Mythos-WSP-final-report.html) · [All 20 exact final outputs and timings](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Mythos-WSP-final-all-20-calls.csv) · [Matched summary](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Mythos-WSP-final-summary.csv) · [Reproducibility / selected dataset questions](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/mythos-wsp-math/). No private reasoning trace is included; final answer, last box, reasoning length/hash and actual runtime are retained.

## 5. Speech-to-speech translation

Direct translators convert spoken content, unlike an interactive dialog LLM.

| Matched 120s source | Model | Native output sec | CPU seconds | Exact listening copy |
| --- | --- | --- | --- | --- |
| English→English | Seamless v2 | 108.94 | 67.71 | [Listen](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/V2-English-to-English-120s.wav) |
| English→English | SeamlessStreaming | 118.78 | 550.79 | [Listen](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Streaming-English-to-English-120s.wav) |
| English→Hindi | Seamless v2 | 123.08 | 105.29 | [Listen](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/V2-English-to-Hindi-120s.wav) |
| English→Hindi | SeamlessStreaming | 133.04 | 538.17 | [Listen](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Streaming-English-to-Hindi-120s.wav) |
| English→Bengali | Seamless v2 (first pass) | 108.16 | 100.86 | [Listen](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/V2-English-to-Bengali-120s.wav) |
| English→Bengali | SeamlessStreaming | 128.02 | 567.45 | [Listen](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Streaming-English-to-Bengali-120s.wav) |
| English→Bengali | Seamless v2 resegmented | 136.00 | 109.63 selected inference | [Native evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-initial/) |
| French→English | Hibiki Zero BF16 | 112.00 | 535.33 | [Listen](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Hibiki-Zero-French-to-English-120s.wav) |
| French→English | Hibiki 2B BF16 | 116.40 | 402.97 | [Listen](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Hibiki-2B-French-to-English-120s.wav) |

V2 English→English 8.13× faster in aggregate, Streaming produced early audio after 1.75s median computation at 2.24s source consumed. Long Bengali resegmentation recovered omitted sentences; all Bengali attempts took 175.64s. English→English readback CER v2 6.10%, Streaming 7.31%; both misheard Fourier. Speaker ID changes do not fix translated text. Bengali speaker IDs 0,1,10,16,38,45,63,72 tested; IDs 1 and 63 lowest readback CER on chosen sample (8.8% each). [ID 1 2:00](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/V2-Bengali-speaker-001-120s.wav) · [ID 63 2:00](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/V2-Bengali-speaker-063-120s.wav) · [Voice evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/V2-Bengali-speaker-comparison.csv).

### All 36 spoken target languages and four cross-directions

V2 completed 84 matched short inference calls (2 English source turns × 36 outputs plus 12 Hindi/Bengali native cross-direction calls) in 241.44s for 340.38s input (1.410×), vs Streaming 628.48s (0.542×). Streaming also completed 16 long chunks. Median short call: V2 2.91s, Streaming 7.27s. Independent ASR readback CER 12.04% vs 15.89%; not semantic translation accuracy. Streaming emitted speech before full input on 78/84 short calls. Each row below links the actual combined output by matching its recorded SHA-256, where the archived file hash exists.

| Language pair | V2 success / seconds / recording | Streaming success / seconds / recording |
| --- | --- | --- |
| ben→eng | 3/3 · 6.04s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/ben-to-eng-dialogue.wav) | 3/3 · 18.20s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-ben-to-eng-conversation.wav) |
| ben→hin | 3/3 · 6.96s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/ben-to-hin-dialogue.wav) | 3/3 · 17.93s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-ben-to-hin-conversation.wav) |
| eng→arb | 2/2 · 5.51s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-arb-dialogue.wav) | 2/2 · 15.41s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-arb-conversation.wav) |
| eng→ben | 2/2 · 6.10s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-ben-dialogue.wav) | 2/2 · 16.25s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ben-conversation.wav) |
| eng→cat | 2/2 · 5.43s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-cat-dialogue.wav) | 2/2 · 14.48s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-cat-conversation.wav) |
| eng→ces | 2/2 · 5.68s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-ces-dialogue.wav) | 2/2 · 14.47s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ces-conversation.wav) |
| eng→cmn | 2/2 · 5.18s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-cmn-dialogue.wav) | 2/2 · 14.16s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-cmn-conversation.wav) |
| eng→cym | 2/2 · 6.00s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-cym-dialogue.wav) | 2/2 · 14.48s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-cym-conversation.wav) |
| eng→dan | 2/2 · 5.18s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-dan-dialogue.wav) | 2/2 · 14.31s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-dan-conversation.wav) |
| eng→deu | 2/2 · 5.15s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-deu-dialogue.wav) | 2/2 · 15.13s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-deu-conversation.wav) |
| eng→eng | 2/2 · 6.55s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-eng-dialogue.wav) | 2/2 · 14.32s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-eng-conversation.wav) |
| eng→est | 2/2 · 6.22s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-est-dialogue.wav) | 2/2 · 16.92s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-est-conversation.wav) |
| eng→fin | 2/2 · 6.03s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-fin-dialogue.wav) | 2/2 · 16.44s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-fin-conversation.wav) |
| eng→fra | 2/2 · 6.29s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-fra-dialogue.wav) | 2/2 · 15.07s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-fra-conversation.wav) |
| eng→hin | 2/2 · 5.89s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-hin-dialogue.wav) | 2/2 · 15.25s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-hin-conversation.wav) |
| eng→ind | 2/2 · 6.39s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-ind-dialogue.wav) | 2/2 · 14.71s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ind-conversation.wav) |
| eng→ita | 2/2 · 6.17s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-ita-dialogue.wav) | 2/2 · 15.16s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ita-conversation.wav) |
| eng→jpn | 2/2 · 5.95s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-jpn-dialogue.wav) | 2/2 · 14.99s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-jpn-conversation.wav) |
| eng→kor | 2/2 · 5.46s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-kor-dialogue.wav) | 2/2 · 14.86s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-kor-conversation.wav) |
| eng→mlt | 2/2 · 5.91s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-mlt-dialogue.wav) | 2/2 · 14.97s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-mlt-conversation.wav) |
| eng→nld | 2/2 · 5.61s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-nld-dialogue.wav) | 2/2 · 17.05s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-nld-conversation.wav) |
| eng→pes | 2/2 · 6.66s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-pes-dialogue.wav) | 2/2 · 18.36s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-pes-conversation.wav) |
| eng→pol | 2/2 · 5.97s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-pol-dialogue.wav) | 2/2 · 16.29s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-pol-conversation.wav) |
| eng→por | 2/2 · 5.68s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-por-dialogue.wav) | 2/2 · 16.94s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-por-conversation.wav) |
| eng→ron | 2/2 · 5.77s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-ron-dialogue.wav) | 2/2 · 17.51s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ron-conversation.wav) |
| eng→rus | 2/2 · 6.16s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-rus-dialogue.wav) | 2/2 · 17.19s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-rus-conversation.wav) |
| eng→slk | 2/2 · 6.02s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-slk-dialogue.wav) | 2/2 · 16.40s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-slk-conversation.wav) |
| eng→spa | 2/2 · 5.51s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-spa-dialogue.wav) | 2/2 · 15.46s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-spa-conversation.wav) |
| eng→swe | 2/2 · 5.97s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-swe-dialogue.wav) | 2/2 · 16.94s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-swe-conversation.wav) |
| eng→swh | 2/2 · 5.92s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-swh-dialogue.wav) | 2/2 · 16.38s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-swh-conversation.wav) |
| eng→tel | 2/2 · 5.84s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-tel-dialogue.wav) | 2/2 · 15.85s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-tel-conversation.wav) |
| eng→tgl | 2/2 · 6.81s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-tgl-dialogue.wav) | 2/2 · 16.74s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-tgl-conversation.wav) |
| eng→tha | 2/2 · 6.80s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-tha-dialogue.wav) | 2/2 · 16.39s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-tha-conversation.wav) |
| eng→tur | 2/2 · 5.96s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-tur-dialogue.wav) | 2/2 · 15.39s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-tur-conversation.wav) |
| eng→ukr | 2/2 · 7.28s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-ukr-dialogue.wav) | 2/2 · 16.99s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ukr-conversation.wav) |
| eng→urd | 2/2 · 6.60s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-urd-dialogue.wav) | 2/2 · 17.17s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-urd-conversation.wav) |
| eng→uzn | 2/2 · 6.82s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-uzn-dialogue.wav) | 2/2 · 16.17s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-uzn-conversation.wav) |
| eng→vie | 2/2 · 5.82s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/eng-to-vie-dialogue.wav) | 2/2 · 15.43s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-eng-to-vie-conversation.wav) |
| hin→ben | 3/3 · 6.12s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/hin-to-ben-dialogue.wav) | 3/3 · 11.36s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-hin-to-ben-conversation.wav) |
| hin→eng | 3/3 · 6.05s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-v2-36/v2/hin-to-eng-dialogue.wav) | 3/3 · 10.95s · [Audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/streaming/streaming-hin-to-eng-conversation.wav) |

[Full paired exact translation, source text, readback and timing](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-final-exact-output-and-readback.csv) · [All language timings](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-final-per-language-timing.csv) · [36 languages report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-v2-36-language-report.html) · [Streaming evidence](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/seamless-streaming-100/). The short suite is not a full two-minute test in every language.

### Hibiki and LIVoice follow-up

| Model | Source→English | Actual CPU seconds | Native output seconds | Readback CER | Original source / two-minute output |
| --- | --- | --- | --- | --- | --- |
| hibiki-zero-3b-pytorch-bf16 | fr→en | 535.33 | 112.00 | 25.89% | [Source](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-2b-two-minute/two-minute/fr.wav) / [Native output](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/hibiki-zero/fr-120s-to-en.wav) |
| hibiki-zero-3b-pytorch-bf16 | es→en | 541.25 | 115.28 | 13.79% | [Source](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-2b-two-minute/two-minute/es.wav) / [Native output](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/hibiki-zero/es-120s-to-en.wav) |
| hibiki-zero-3b-pytorch-bf16 | pt→en | 551.44 | 118.40 | 15.65% | [Source](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-2b-two-minute/two-minute/pt.wav) / [Native output](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/hibiki-zero/pt-120s-to-en.wav) |
| hibiki-zero-3b-pytorch-bf16 | de→en | 530.33 | 116.88 | 3.85% | [Source](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-2b-two-minute/two-minute/de.wav) / [Native output](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/hibiki-zero/de-120s-to-en.wav) |
| hibiki-2b-pytorch-bf16 | fr→en | 402.97 | 116.40 | 24.17% | [Source](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/cohere-2b-two-minute/two-minute/fr.wav) / [Native output](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/hibiki-2b/fr-120s-to-en.wav) |

Hibiki CPU adaptations use verified BF16 official checkpoints and lower-level Moshi runtime; source is actual repeated FLEURS speech. Not a live streaming latency claim (first token ≠ audible PCM). 2B 1.33× faster than Zero on identical French input; neither preserves all dates/names. Zero supports four tested French/Spanish/Portuguese/German→English source languages; 2B tested French only. Tencent LIVoice-Simul 4B weights were inaccessible through local CLI and full runtime requires greater RAM/disk; exact 0.6B checkpoint was unavailable (publisher page 404 / API 401). No audio or timing fabricated. Publisher-documented 4B directions: zh↔en/ja/ko and en↔ja/ko (10 directions); no Hindi or Bengali. [Tencent release](https://github.com/Tencent/LIVoice-Simul). This is release documentation, not an inference result. Keep 0.6B separate: English↔Chinese, not Hindi/Bengali. [Matched French results](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Hibiki-matched-French-comparison.csv).

## 6. End-to-end conversation scenarios

- Ten scenarios, 11 source turns, 4 STT models, 3 LLMs, 9 TTS configurations and Seamless V2; 337 row comparison, 161 audio paths including 52 assembled conversations. [Actual cases and all variants](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/ten-scenario/), [report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/ten-scenario-report.html).
- [English teacher/student 10-minute recording](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/english-classroom-10min.mp3): 16 subjects, 50 turns, Mythos answers after Nano transcription; teacher corrects geometry, seasons, probability. [Verbatim transcript](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/english-classroom-transcript.md).
- [English-Spanish museum interpreter 5-minute recording](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/museum-interpreter-5min.mp3): 20 actual translations, time/ticket errors corrected, [verbatim transcript](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/museum-interpreter-transcript.md).
- [English–Hindi science](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/01-english-hindi-science-2min.wav), [Bengali–English library](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/02-bengali-english-library-2min.wav), [Hindi–Bengali shopping](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/03-hindi-bengali-shop-2min.wav). [All trilingual case transcripts and timing](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/trilingual-conversations-and-test-report.md) and [raw outputs](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/benchmarks/trilingual/).
- [Mythos actual six-turn memory dialogue](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/listening/Mythos-actual-six-turn-memory-dialogue.wav).

Other audio covers horror/science narration, technical explanation, names/homophones, numbers/dates/code, mixed language, silence/noise, 5 dB telephone, fast speech, long-form and multilingual failure diagnostics. See [Audio index](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md) and [case detail index](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/CASE_INDEX.md).

### Additional Libra and Phonon 143-case comparison

The later multilingual test used the same 18-turn teacher/student classroom input per language, alternating voices (Libra Nina/Jon; Phonon Maeve/Easton). [All exact input and actual readback text, output filenames and timing for 143 cases](speech-benchmark/Libra-Phonon-143-cases.md).

| Language | Phonon 40M CPU synthesis / native audio | Libra CPU synthesis / native audio | Independent readback |
|---|---|---|---|
| English | 17.06 / 109.45 s | 329.63 / 130.85 s | WER 6.04% both |
| Hindi | 15.64 / 107.61 s | 358.53 / 136.94 s | CER 15.13% / 9.56% |
| Bengali | Rejected, unsupported bn | 350.94 / 131.17 s | Libra CER 9.08% |
| Punjabi | Not tested / no checkpoint established | 360.02 / 138.64 s | Libra CER 9.19% |
| Urdu | Not tested / no checkpoint established | 367.05 / 139.42 s | Libra CER 47.40% |

Total stored parameters including decoder: Phonon EN or HI 40,234,050 + 10,305,313 = 50,539,363 per separate checkpoint, 74.55MB Q8 each. Libra 307,149,568 + 114,037,953 = 421,187,521, about 987.82MB. Phonon native language list returned by the actual unsupported-code error: en, fr, de, es, pt, ar, hi, ko, pl, sv, fi, no, it, nl, ja (15 codes; not all separately tested). Libra supports 16 according to its release; only five dialogue languages here. Seven native/paced dialogue recordings and all turn WAVs are in the original owner-held `Libra-Phonon-complete-143-tests.zip`, not claimed publicly mirrored.

### All 25 speech evidence tables

1580 source rows across 25 primary data tables; tables intentionally overlap where a later comparison uses earlier evidence. Rows are not a count of unique model calls.

- **Cohere 2B initial 75 calls** — 75 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/test-results.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/test-results/part-01.md)
- **Cohere 2B multilingual 120-second tests** — 14 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/cohere-2minute-results.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/cohere-2minute-results/part-01.md)
- **Cohere Nano vs 2B identical audio** — 24 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/cohere-nano-vs-2b-comparison.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/cohere-nano-vs-2b-comparison/part-01.md)
- **Phonon/Cohere complex English** — 10 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/complex-english-results.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/complex-english-results/part-01.md)
- **Phonon 31M vs 40M** — 10 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/phonon31-vs-40-comparison.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/phonon31-vs-40-comparison/part-01.md)
- **Compact TTS suite** — 56 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/compact-tts-results.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/compact-tts-results/part-01.md)
- **Large TTS complete suite** — 120 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-results%281%29.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/major-tts-results-1/part-01.md), [part-02](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/major-tts-results-1/part-02.md)
- **Large TTS summary** — 5 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/major-tts-final-summary.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/major-tts-final-summary/part-01.md)
- **14 two-minute TTS samples** — 14 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/all-tts-120s-final-timings.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/all-tts-120s-final-timings/part-01.md)
- **Breeze initial suite** — 15 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/breeze-tts-2-comparison.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/breeze-tts-2-comparison/part-01.md)
- **Multilingual STT/LLM/TTS** — 122 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/multilingual-results.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/multilingual-results/part-01.md)
- **Original local streaming prototype** — 5 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/s2s-benchmark.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/s2s-benchmark/part-01.md)
- **Optimized local Mythos prototype** — 144 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/mythos-v2-results.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/mythos-v2-results/part-01.md)
- **10-scenario all-model comparison** — 337 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/ten-scenario-comparison.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/ten-scenario-comparison/part-01.md), [part-02](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/ten-scenario-comparison/part-02.md)
- **Three trilingual conversations** — 154 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/trilingual-results.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/trilingual-results/part-01.md)
- **Seamless v2 full translations and replies** — 37 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-v2-complete-comparison.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/seamless-v2-complete-comparison/part-01.md)
- **Seamless v2 all 36 languages** — 84 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-v2-exact-turns.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/seamless-v2-exact-turns/part-01.md)
- **Both Seamless language comparison** — 184 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-final-exact-output-and-readback.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/seamless-final-exact-output-and-readback/part-01.md), [part-02](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/seamless-final-exact-output-and-readback/part-02.md), [part-03](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/seamless-final-exact-output-and-readback/part-03.md)
- **Both Seamless per-language timing** — 84 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/seamless-final-per-language-timing.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/seamless-final-per-language-timing/part-01.md)
- **Seamless English to English** — 8 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Seamless-English-paired-exact.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/seamless-english-paired-exact/part-01.md)
- **Seamless Bengali speaker IDs** — 8 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/V2-Bengali-speaker-comparison.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/v2-bengali-speaker-comparison/part-01.md)
- **Hibiki Zero four languages** — 4 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Hibiki-Zero-full-comparison.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/hibiki-zero-full-comparison/part-01.md)
- **Hibiki Zero vs Hibiki 2B aligned French** — 2 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Hibiki-matched-French-comparison.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/hibiki-matched-french-comparison/part-01.md)
- **Mythos 44 general capabilities** — 44 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/mythos-capability-benchmark.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/mythos-capability-benchmark/part-01.md)
- **Mythos vs Qwen 20 exact math calls** — 20 rows; [CSV](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/reports/Mythos-WSP-final-all-20-calls.csv); [part-01](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/mythos-wsp-final-all-20-calls/part-01.md), [part-02](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/mythos-wsp-final-all-20-calls/part-02.md), [part-03](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/cases/mythos-wsp-final-all-20-calls/part-03.md)


[All 1,343 audio paths, durations, sample rates and SHA-256](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md) · [Full file manifest](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/index/files.csv) · [Audio manifest](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/index/audio.csv).

## 4. Image benchmark: all 14 checkpoint variants, 372 actual outputs

## Measured CPU and Kaggle GPU results

| Model | Device | Images | Total generation seconds | Median seconds/image | Peak RSS MiB | Peak allocated GPU MiB |
|---|---|---:|---:|---:|---:|---:|
| eit-a | CPU | 50 | 7456.02 | 149.64 | 4437.5 | N/A |
| eit-b | CPU | 50 | 8154.65 | 166.18 | 4406.9 | N/A |
| eit-shared-siglip | CPU | 50 | 9496.81 | 188.64 | 4061.4 | N/A |
| eit-shared-vlm-nll | CPU | 22 | 5207.89 | 213.47 | 4044.7 | N/A |
| joint-sft | Tesla T4 | 20 | 241.70 | 12.09 | 4456.7 | 4792.4 |
| sefi-1b-base | CPU | 20 | 15247.60 | 759.11 | 5984.3 | N/A |
| sefi-1b-turbo | CPU | 20 | 854.36 | 41.89 | 6071.0 | N/A |
| sefi-2b-turbo | dual Tesla T4 | 20 | 190.26 | 9.27 | 9781.4 | 8827.9 / 4067.8 |
| sefi-2b-base | dual Tesla T4 | 20 | 5023.37 | 251.03 | 9784.3 | 8853.0 / 4067.8 |
| sit-256-480ep | CPU | 20 | 824.93 | 40.47 | 2059.8 | N/A |
| sit-256-800ep | Tesla T4 | 20 | 38.05 | 1.59 | 2105.6 | 1717.2 |
| sit-256-80ep | CPU | 20 | 899.21 | 45.03 | 2073.2 | N/A |
| sit-512-400ep | Tesla T4 | 20 | 147.42 | 7.36 | 2102.0 | 2057.0 |
| sit-512-80ep | Tesla T4 | 20 | 144.04 | 7.26 | 2102.0 | 2057.0 |

## Planned coverage (actual completed / expected)

| Checkpoint | Conditioning | Native / target side | Generated | Status |
|---|---|---:|---:|---|
| eit-a | text | 512 | 50/50 | complete |
| eit-b | text | 512 | 50/50 | complete |
| eit-shared-siglip | text | 512 | 50/50 | complete |
| eit-shared-vlm-nll | text | 512 | 20/20 (+2 supplemental) | complete |
| sit-256-80ep | class_id | 256 | 20/20 | complete |
| sit-256-480ep | class_id | 256 | 20/20 | complete |
| sit-256-800ep | class_id | 256 | 20/20 | complete |
| sit-512-80ep | class_id | 512 | 20/20 | complete |
| sit-512-400ep | class_id | 512 | 20/20 | complete |
| joint-sft | text | 512 | 20/20 | complete |
| sefi-1b-base | text | 512 | 20/20 | complete |
| sefi-1b-turbo | text | 512 | 20/20 | complete |
| sefi-2b-base | text | 512 | 20/20 | complete (dual T4) |
| sefi-2b-turbo | text | 512 | 20/20 | complete (dual T4) |

Planned coverage: 370/370. Total verified originals (including supplemental): 372. Active scope excludes 0 temporarily deferred cases; active coverage 370/370.

The revised shared comparison uses exactly P01–P20 for text models and S01–S20 for class-only SiT. All original P21–P50 results from completed runs are preserved. These two groups are not conflated. SeFi official Base checkpoints use 50 steps and CFG 4; Turbo uses four steps and CFG 1. Initial protected file probes returned HTTP 401 for all four; later authorized read-only checks returned HTTP 302 for all four. No result is counted without a verified native output. Sources: https://huggingface.co/SeFi-Image and https://github.com/jmliu206/SeFi-Image.

The original first three EiT models used P01–P50; VLM-NLL completed 20 target + 2 extra; later models use fixed P01–P20, SiT fixed S01–S20. All 10 GenFirst variants complete. Seed42 and 512 where applicable, 256/512 native class models. SeFi Base uses 50 steps CFG4; Turbo 4 steps CFG1. No same-hardware speed ranking across CPU and GPU. [Detailed image report](README.md) provides each visual observation and original SHA. [SeFi 2B Turbo comparison](SeFi-2B-Turbo-comparison.md) includes all 20 prompts and three-way original references.

### Every actual image input and original output (372 links)
Each row below lists the exact original input and every retained model output for that case. Empty/unrun class IDs are not included; they are outside current 20-case scope. Two additional VLM-NLL outputs are retained on P21/P22 if recorded. The detailed report contains individual timing, seed, SHA, original embeds and evaluation.

| Case | Exact input (text or class ID) | All retained original PNGs | Detailed evaluation |
|---|---|---|---|
| P01 | A photorealistic close-up of a red fox standing in fresh snow in a pine forest at sunrise, visible individual fur strands, soft golden rim lighting, natural depth of field. | [eit-a](results/eit-a/P01.png) · [eit-b](results/eit-b/P01.png) · [eit-shared-siglip](results/eit-shared-siglip/P01.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P01.png) · [joint-sft](results/joint-sft/P01.png) · [sefi-1b-base](results/sefi-1b-base/P01.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P01.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P01.png) · [sefi-2b-base](results/sefi-2b-base/P01.png) | [Visual observations, timing & hashes](README.md#p01--photorealism) |
| P02 | Exactly three red apples and exactly two green pears arranged on a plain white table, each fruit fully visible, studio product photography. | [eit-a](results/eit-a/P02.png) · [eit-b](results/eit-b/P02.png) · [eit-shared-siglip](results/eit-shared-siglip/P02.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P02.png) · [joint-sft](results/joint-sft/P02.png) · [sefi-1b-base](results/sefi-1b-base/P02.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P02.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P02.png) · [sefi-2b-base](results/sefi-2b-base/P02.png) | [Visual observations, timing & hashes](README.md#p02--counting) |
| P03 | On a simple pale gray background, a blue cube is to the left of a yellow sphere, a small red cone is on top of the cube, and a green cylinder is behind the sphere. Clean 3D render. | [eit-a](results/eit-a/P03.png) · [eit-b](results/eit-b/P03.png) · [eit-shared-siglip](results/eit-shared-siglip/P03.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P03.png) · [joint-sft](results/joint-sft/P03.png) · [sefi-1b-base](results/sefi-1b-base/P03.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P03.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P03.png) · [sefi-2b-base](results/sefi-2b-base/P03.png) | [Visual observations, timing & hashes](README.md#p03--spatial-relations) |
| P04 | A natural editorial photograph of an adult woman in a teal sweater sitting at a wooden desk, holding a ceramic mug with both hands, smiling gently, window light, realistic hands and eyes. | [eit-a](results/eit-a/P04.png) · [eit-b](results/eit-b/P04.png) · [eit-shared-siglip](results/eit-shared-siglip/P04.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P04.png) · [joint-sft](results/joint-sft/P04.png) · [sefi-1b-base](results/sefi-1b-base/P04.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P04.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P04.png) · [sefi-2b-base](results/sefi-2b-base/P04.png) | [Visual observations, timing & hashes](README.md#p04--portrait-and-hands) |
| P05 | A minimalist blue road sign with a white border against a clear sky. The sign reads exactly 'OPEN TODAY' in large white uppercase letters. No other text. | [eit-a](results/eit-a/P05.png) · [eit-b](results/eit-b/P05.png) · [eit-shared-siglip](results/eit-shared-siglip/P05.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P05.png) · [joint-sft](results/joint-sft/P05.png) · [sefi-1b-base](results/sefi-1b-base/P05.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P05.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P05.png) · [sefi-2b-base](results/sefi-2b-base/P05.png) | [Visual observations, timing & hashes](README.md#p05--text-rendering) |
| P06 | A cinematic wide view of a small stone lighthouse on a rocky ocean cliff at night, storm clouds, breaking waves, a warm lantern beam cutting through sea mist, dramatic realistic lighting. | [eit-a](results/eit-a/P06.png) · [eit-b](results/eit-b/P06.png) · [eit-shared-siglip](results/eit-shared-siglip/P06.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P06.png) · [joint-sft](results/joint-sft/P06.png) · [sefi-1b-base](results/sefi-1b-base/P06.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P06.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P06.png) · [sefi-2b-base](results/sefi-2b-base/P06.png) | [Visual observations, timing & hashes](README.md#p06--complex-landscape) |
| P07 | A whimsical watercolor illustration of a tiny village inside a giant mushroom forest, two small cottages with warm windows, winding path, soft pastel colors, visible paper texture. | [eit-a](results/eit-a/P07.png) · [eit-b](results/eit-b/P07.png) · [eit-shared-siglip](results/eit-shared-siglip/P07.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P07.png) · [joint-sft](results/joint-sft/P07.png) · [sefi-1b-base](results/sefi-1b-base/P07.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P07.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P07.png) · [sefi-2b-base](results/sefi-2b-base/P07.png) | [Visual observations, timing & hashes](README.md#p07--illustration) |
| P08 | A modern minimalist living room with large floor-to-ceiling windows, a cream sofa, a dark walnut coffee table, one olive tree in a terracotta pot, clean architectural photography. | [eit-a](results/eit-a/P08.png) · [eit-b](results/eit-b/P08.png) · [eit-shared-siglip](results/eit-shared-siglip/P08.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P08.png) · [joint-sft](results/joint-sft/P08.png) · [sefi-1b-base](results/sefi-1b-base/P08.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P08.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P08.png) · [sefi-2b-base](results/sefi-2b-base/P08.png) | [Visual observations, timing & hashes](README.md#p08--architecture) |
| P09 | A yellow bicycle parked beside a blue bench on a quiet city street while a small black dog walks past, a person carrying a red umbrella in the background, rainy afternoon. | [eit-a](results/eit-a/P09.png) · [eit-b](results/eit-b/P09.png) · [eit-shared-siglip](results/eit-shared-siglip/P09.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P09.png) · [joint-sft](results/joint-sft/P09.png) · [sefi-1b-base](results/sefi-1b-base/P09.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P09.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P09.png) · [sefi-2b-base](results/sefi-2b-base/P09.png) | [Visual observations, timing & hashes](README.md#p09--multisubject-action) |
| P10 | A detailed overhead food photograph of a bowl of ramen with two halves of a soft-boiled egg, sliced scallions, noodles, shiitake mushrooms and a pair of black chopsticks on the right. | [eit-a](results/eit-a/P10.png) · [eit-b](results/eit-b/P10.png) · [eit-shared-siglip](results/eit-shared-siglip/P10.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P10.png) · [joint-sft](results/joint-sft/P10.png) · [sefi-1b-base](results/sefi-1b-base/P10.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P10.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P10.png) · [sefi-2b-base](results/sefi-2b-base/P10.png) | [Visual observations, timing & hashes](README.md#p10--food-macro) |
| P11 | A clear glass perfume bottle with a silver cap resting on black polished marble, a single pink rose beside it, dramatic side lighting, sharp reflections, premium product photography with no lettering. | [eit-a](results/eit-a/P11.png) · [eit-b](results/eit-b/P11.png) · [eit-shared-siglip](results/eit-shared-siglip/P11.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P11.png) · [joint-sft](results/joint-sft/P11.png) · [sefi-1b-base](results/sefi-1b-base/P11.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P11.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P11.png) · [sefi-2b-base](results/sefi-2b-base/P11.png) | [Visual observations, timing & hashes](README.md#p11--material-and-light) |
| P12 | A clean educational vector diagram of the water cycle, with ocean at bottom, clouds at top, a mountain on the right, blue arrows rising from the ocean and falling from clouds as rain, labels EVAPORATION and PRECIPITATION. | [eit-a](results/eit-a/P12.png) · [eit-b](results/eit-b/P12.png) · [eit-shared-siglip](results/eit-shared-siglip/P12.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P12.png) · [joint-sft](results/joint-sft/P12.png) · [sefi-1b-base](results/sefi-1b-base/P12.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P12.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P12.png) · [sefi-2b-base](results/sefi-2b-base/P12.png) | [Visual observations, timing & hashes](README.md#p12--technical-diagram) |
| P13 | A sharp wildlife photograph of a kingfisher perched on a thin branch above a river, blue and orange feathers, one small fish in its beak, soft forest background. | [eit-a](results/eit-a/P13.png) · [eit-b](results/eit-b/P13.png) · [eit-shared-siglip](results/eit-shared-siglip/P13.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P13.png) · [joint-sft](results/joint-sft/P13.png) · [sefi-1b-base](results/sefi-1b-base/P13.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P13.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P13.png) · [sefi-2b-base](results/sefi-2b-base/P13.png) | [Visual observations, timing & hashes](README.md#p13--animal-anatomy) |
| P14 | An extreme macro photograph of a dew-covered rose petal with a small ladybug near its edge, soft morning light, shallow depth of field. | [eit-a](results/eit-a/P14.png) · [eit-b](results/eit-b/P14.png) · [eit-shared-siglip](results/eit-shared-siglip/P14.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P14.png) · [joint-sft](results/joint-sft/P14.png) · [sefi-1b-base](results/sefi-1b-base/P14.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P14.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P14.png) · [sefi-2b-base](results/sefi-2b-base/P14.png) | [Visual observations, timing & hashes](README.md#p14--macro-nature) |
| P15 | A rainy Tokyo alley at night with glowing neon shop signs, reflections in puddles, two pedestrians with umbrellas, documentary street photography. | [eit-a](results/eit-a/P15.png) · [eit-b](results/eit-b/P15.png) · [eit-shared-siglip](results/eit-shared-siglip/P15.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P15.png) · [joint-sft](results/joint-sft/P15.png) · [sefi-1b-base](results/sefi-1b-base/P15.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P15.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P15.png) · [sefi-2b-base](results/sefi-2b-base/P15.png) | [Visual observations, timing & hashes](README.md#p15--urban-night) |
| P16 | A crowded outdoor vegetable market at midday, stalls of fresh tomatoes and leafy greens, people shopping, natural candid reportage composition. | [eit-a](results/eit-a/P16.png) · [eit-b](results/eit-b/P16.png) · [eit-shared-siglip](results/eit-shared-siglip/P16.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P16.png) · [joint-sft](results/joint-sft/P16.png) · [sefi-1b-base](results/sefi-1b-base/P16.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P16.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P16.png) · [sefi-2b-base](results/sefi-2b-base/P16.png) | [Visual observations, timing & hashes](README.md#p16--daylight-documentary) |
| P17 | A close-up editorial portrait of an elderly man with silver hair and round spectacles, thoughtful expression, soft side lighting, neutral textured backdrop. | [eit-a](results/eit-a/P17.png) · [eit-b](results/eit-b/P17.png) · [eit-shared-siglip](results/eit-shared-siglip/P17.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P17.png) · [joint-sft](results/joint-sft/P17.png) · [sefi-1b-base](results/sefi-1b-base/P17.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P17.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P17.png) · [sefi-2b-base](results/sefi-2b-base/P17.png) | [Visual observations, timing & hashes](README.md#p17--portrait-expression) |
| P18 | A full-length photograph of a ballet dancer balancing on one foot in an empty dance studio, pale blue dress, arms stretched elegantly, mirror on the left. | [eit-a](results/eit-a/P18.png) · [eit-b](results/eit-b/P18.png) · [eit-shared-siglip](results/eit-shared-siglip/P18.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P18.png) · [joint-sft](results/joint-sft/P18.png) · [sefi-1b-base](results/sefi-1b-base/P18.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P18.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P18.png) · [sefi-2b-base](results/sefi-2b-base/P18.png) | [Visual observations, timing & hashes](README.md#p18--full-body-anatomy) |
| P19 | A child's hands carefully folding a bright yellow paper crane on a wooden table, with three sheets of colored origami paper nearby, close-up photography. | [eit-a](results/eit-a/P19.png) · [eit-b](results/eit-b/P19.png) · [eit-shared-siglip](results/eit-shared-siglip/P19.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P19.png) · [joint-sft](results/joint-sft/P19.png) · [sefi-1b-base](results/sefi-1b-base/P19.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P19.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P19.png) · [sefi-2b-base](results/sefi-2b-base/P19.png) | [Visual observations, timing & hashes](README.md#p19--object-interaction) |
| P20 | Exactly four blue coffee mugs arranged in a straight row, and exactly one orange mug at the far right, clean white background, each handle visible. | [eit-a](results/eit-a/P20.png) · [eit-b](results/eit-b/P20.png) · [eit-shared-siglip](results/eit-shared-siglip/P20.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P20.png) · [joint-sft](results/joint-sft/P20.png) · [sefi-1b-base](results/sefi-1b-base/P20.png) · [sefi-1b-turbo](results/sefi-1b-turbo/P20.png) · [sefi-2b-turbo](results/sefi-2b-turbo/P20.png) · [sefi-2b-base](results/sefi-2b-base/P20.png) | [Visual observations, timing & hashes](README.md#p20--counting-and-color) |
| P21 | A green book lies underneath a small red apple on a desk. A yellow pencil sits to the right of the book. A blue vase is behind the apple. | [eit-a](results/eit-a/P21.png) · [eit-b](results/eit-b/P21.png) · [eit-shared-siglip](results/eit-shared-siglip/P21.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P21.png) | [Visual observations, timing & hashes](README.md#p21--nested-spatial-relations) |
| P22 | Two cats sitting side by side: the left cat is white with a red collar, and the right cat is black with a blue collar. Plain background, photographic detail. | [eit-a](results/eit-a/P22.png) · [eit-b](results/eit-b/P22.png) · [eit-shared-siglip](results/eit-shared-siglip/P22.png) · [eit-shared-vlm-nll](results/eit-shared-vlm-nll/P22.png) | [Visual observations, timing & hashes](README.md#p22--attribute-binding) |
| P23 | A clean minimalist breakfast table with a single empty white plate and a stainless steel fork on the left. No food, no cup, no knife. | [eit-a](results/eit-a/P23.png) · [eit-b](results/eit-b/P23.png) · [eit-shared-siglip](results/eit-shared-siglip/P23.png) | [Visual observations, timing & hashes](README.md#p23--negative-constraint) |
| P24 | A bold flat poster with a bright yellow background and black text reading exactly 'MAKE IT SIMPLE'. Large centered lettering, no other text. | [eit-a](results/eit-a/P24.png) · [eit-b](results/eit-b/P24.png) · [eit-shared-siglip](results/eit-shared-siglip/P24.png) | [Visual observations, timing & hashes](README.md#p24--typography-simple) |
| P25 | A red lantern hanging outside a traditional tea shop, with a simple white sign reading exactly '茶馆' in black Chinese characters. No other writing. | [eit-a](results/eit-a/P25.png) · [eit-b](results/eit-b/P25.png) · [eit-shared-siglip](results/eit-shared-siglip/P25.png) | [Visual observations, timing & hashes](README.md#p25--typography-bilingual-chinese) |
| P26 | A clean white cafe sign with large navy Devanagari text reading exactly 'नमस्ते', hanging on a warm wooden wall. No additional text. | [eit-a](results/eit-a/P26.png) · [eit-b](results/eit-b/P26.png) · [eit-shared-siglip](results/eit-shared-siglip/P26.png) | [Visual observations, timing & hashes](README.md#p26--typography-hindi) |
| P27 | A simple blue poster with white Bengali letters reading exactly 'স্বাগতম', centered with a thin border. No other text or icons. | [eit-a](results/eit-a/P27.png) · [eit-b](results/eit-b/P27.png) · [eit-shared-siglip](results/eit-shared-siglip/P27.png) | [Visual observations, timing & hashes](README.md#p27--typography-bengali) |
| P28 | A clean digital alarm clock on a bedside table displaying exactly '07:45' in bright green digits, dim bedroom light. | [eit-a](results/eit-a/P28.png) · [eit-b](results/eit-b/P28.png) · [eit-shared-siglip](results/eit-shared-siglip/P28.png) | [Visual observations, timing & hashes](README.md#p28--typography-numeric) |
| P29 | A minimal book cover on a neutral background with the title 'THE QUIET FOREST' and author line 'MAYA SEN', centered over a green woodland illustration. | [eit-a](results/eit-a/P29.png) · [eit-b](results/eit-b/P29.png) · [eit-shared-siglip](results/eit-shared-siglip/P29.png) | [Visual observations, timing & hashes](README.md#p29--document-layout) |
| P30 | A symmetrical white marble hallway with repeating archways and a checkerboard floor, centered vanishing point, soft natural illumination. | [eit-a](results/eit-a/P30.png) · [eit-b](results/eit-b/P30.png) · [eit-shared-siglip](results/eit-shared-siglip/P30.png) | [Visual observations, timing & hashes](README.md#p30--architectural-geometry) |
| P31 | A cozy reading corner at night with a deep green armchair, a warm floor lamp, a bookshelf and a large rainy window, realistic interior photography. | [eit-a](results/eit-a/P31.png) · [eit-b](results/eit-b/P31.png) · [eit-shared-siglip](results/eit-shared-siglip/P31.png) | [Visual observations, timing & hashes](README.md#p31--interior-night) |
| P32 | A contemporary glass house beside a calm lake, a wooden deck and tall birch trees, reflection in water, bright overcast sky. | [eit-a](results/eit-a/P32.png) · [eit-b](results/eit-b/P32.png) · [eit-shared-siglip](results/eit-shared-siglip/P32.png) | [Visual observations, timing & hashes](README.md#p32--architecture-exterior) |
| P33 | A sweeping alpine landscape with a winding turquoise river, rocky peaks covered in snow, golden autumn trees and distant mist. | [eit-a](results/eit-a/P33.png) · [eit-b](results/eit-b/P33.png) · [eit-shared-siglip](results/eit-shared-siglip/P33.png) | [Visual observations, timing & hashes](README.md#p33--landscape-weather) |
| P34 | A top-down aerial photograph of a lush green tea plantation with curved terraced rows and a narrow path winding through them. | [eit-a](results/eit-a/P34.png) · [eit-b](results/eit-b/P34.png) · [eit-shared-siglip](results/eit-shared-siglip/P34.png) | [Visual observations, timing & hashes](README.md#p34--aerial) |
| P35 | A cinematic futuristic train station on a distant planet with one sleek silver train, high curved glass roof, a violet sky and tiny travelers, realistic scale. | [eit-a](results/eit-a/P35.png) · [eit-b](results/eit-b/P35.png) · [eit-shared-siglip](results/eit-shared-siglip/P35.png) | [Visual observations, timing & hashes](README.md#p35--cinematic-science-fiction) |
| P36 | A painterly fantasy illustration of a floating island with an ancient library and waterfall spilling into clouds, warm magical lanterns, richly detailed. | [eit-a](results/eit-a/P36.png) · [eit-b](results/eit-b/P36.png) · [eit-shared-siglip](results/eit-shared-siglip/P36.png) | [Visual observations, timing & hashes](README.md#p36--fantasy) |
| P37 | An oil painting of a Renaissance-era harbor with wooden sailing ships, stone buildings, and merchants in period clothing under a pale morning sky. | [eit-a](results/eit-a/P37.png) · [eit-b](results/eit-b/P37.png) · [eit-shared-siglip](results/eit-shared-siglip/P37.png) | [Visual observations, timing & hashes](README.md#p37--historical-painting) |
| P38 | An original anime-style illustration of a young adult musician playing a violin on a rooftop at sunset, city skyline, wind moving the scarf, clean expressive line art. | [eit-a](results/eit-a/P38.png) · [eit-b](results/eit-b/P38.png) · [eit-shared-siglip](results/eit-shared-siglip/P38.png) | [Visual observations, timing & hashes](README.md#p38--anime-style) |
| P39 | A crisp pixel-art scene of a little seaside town at dusk with a lighthouse, colorful rooftops and a small sailboat, limited palette, clearly visible square pixels. | [eit-a](results/eit-a/P39.png) · [eit-b](results/eit-b/P39.png) · [eit-shared-siglip](results/eit-shared-siglip/P39.png) | [Visual observations, timing & hashes](README.md#p39--pixel-art) |
| P40 | A playful claymation-style miniature of a small orange robot watering a green plant in a tiny blue pot, pastel studio background. | [eit-a](results/eit-a/P40.png) · [eit-b](results/eit-b/P40.png) · [eit-shared-siglip](results/eit-shared-siglip/P40.png) | [Visual observations, timing & hashes](README.md#p40--clay-render) |
| P41 | A clean isometric illustration of a tiny cafe with four visible tables, a counter, and potted plants, cutaway walls on a pale background. | [eit-a](results/eit-a/P41.png) · [eit-b](results/eit-b/P41.png) · [eit-shared-siglip](results/eit-shared-siglip/P41.png) | [Visual observations, timing & hashes](README.md#p41--isometric-game-art) |
| P42 | A simple black ink botanical illustration of a fern leaf on white paper, fine engraved lines and clear negative space, no lettering. | [eit-a](results/eit-a/P42.png) · [eit-b](results/eit-b/P42.png) · [eit-shared-siglip](results/eit-shared-siglip/P42.png) | [Visual observations, timing & hashes](README.md#p42--line-illustration) |
| P43 | A transparent glass of sparkling water with ice cubes and a thin lemon slice on a blue surface, sunlight passing through the glass, realistic caustic patterns. | [eit-a](results/eit-a/P43.png) · [eit-b](results/eit-b/P43.png) · [eit-shared-siglip](results/eit-shared-siglip/P43.png) | [Visual observations, timing & hashes](README.md#p43--glass-and-refraction) |
| P44 | An elegant still life with a polished copper kettle, a folded emerald silk cloth and a dark wooden table, dramatic directional light, realistic material textures. | [eit-a](results/eit-a/P44.png) · [eit-b](results/eit-b/P44.png) · [eit-shared-siglip](results/eit-shared-siglip/P44.png) | [Visual observations, timing & hashes](README.md#p44--metal-fabric-texture) |
| P45 | A neatly presented sushi plate with exactly six salmon nigiri, a small mound of wasabi on the left, ginger on the right, overhead photograph. | [eit-a](results/eit-a/P45.png) · [eit-b](results/eit-b/P45.png) · [eit-shared-siglip](results/eit-shared-siglip/P45.png) | [Visual observations, timing & hashes](README.md#p45--food-arrangement) |
| P46 | A premium matte white skincare tube standing beside a matching round jar on a pale pink pedestal, soft shadows, minimal product advertising, no text. | [eit-a](results/eit-a/P46.png) · [eit-b](results/eit-b/P46.png) · [eit-shared-siglip](results/eit-shared-siglip/P46.png) | [Visual observations, timing & hashes](README.md#p46--product-packaging) |
| P47 | A clean educational illustration of a human heart cross-section with red and blue vessels, arrows showing circulation, a white background, no labels. | [eit-a](results/eit-a/P47.png) · [eit-b](results/eit-b/P47.png) · [eit-shared-siglip](results/eit-shared-siglip/P47.png) | [Visual observations, timing & hashes](README.md#p47--medical-educational-diagram) |
| P48 | A simplified illustrated island map with a mountain in the north, a village in the south, a beach in the east and a winding river flowing from mountain to sea. | [eit-a](results/eit-a/P48.png) · [eit-b](results/eit-b/P48.png) · [eit-shared-siglip](results/eit-shared-siglip/P48.png) | [Visual observations, timing & hashes](README.md#p48--map-diagram) |
| P49 | A bustling train platform with a red suitcase in the foreground, a woman in a yellow coat reading a book on a bench, a blue train in the background. | [eit-a](results/eit-a/P49.png) · [eit-b](results/eit-b/P49.png) · [eit-shared-siglip](results/eit-shared-siglip/P49.png) | [Visual observations, timing & hashes](README.md#p49--complex-composition) |
| P50 | A surreal realistic photograph of a giant translucent jellyfish floating above a small desert town at twilight, stars visible, warm windows contrasted with cool blue light. | [eit-a](results/eit-a/P50.png) · [eit-b](results/eit-b/P50.png) · [eit-shared-siglip](results/eit-shared-siglip/P50.png) | [Visual observations, timing & hashes](README.md#p50--surreal-composition) |
| S01 | ImageNet class ID 277: red fox | [sit-256-480ep](results/sit-256-480ep/S01.png) · [sit-256-800ep](results/sit-256-800ep/S01.png) · [sit-256-80ep](results/sit-256-80ep/S01.png) · [sit-512-400ep](results/sit-512-400ep/S01.png) · [sit-512-80ep](results/sit-512-80ep/S01.png) | [Visual observations, timing & hashes](README.md#s01--class-conditional) |
| S02 | ImageNet class ID 281: tabby | [sit-256-480ep](results/sit-256-480ep/S02.png) · [sit-256-800ep](results/sit-256-800ep/S02.png) · [sit-256-80ep](results/sit-256-80ep/S02.png) · [sit-512-400ep](results/sit-512-400ep/S02.png) · [sit-512-80ep](results/sit-512-80ep/S02.png) | [Visual observations, timing & hashes](README.md#s02--class-conditional) |
| S03 | ImageNet class ID 207: golden retriever | [sit-256-480ep](results/sit-256-480ep/S03.png) · [sit-256-800ep](results/sit-256-800ep/S03.png) · [sit-256-80ep](results/sit-256-80ep/S03.png) · [sit-512-400ep](results/sit-512-400ep/S03.png) · [sit-512-80ep](results/sit-512-80ep/S03.png) | [Visual observations, timing & hashes](README.md#s03--class-conditional) |
| S04 | ImageNet class ID 388: giant panda | [sit-256-480ep](results/sit-256-480ep/S04.png) · [sit-256-800ep](results/sit-256-800ep/S04.png) · [sit-256-80ep](results/sit-256-80ep/S04.png) · [sit-512-400ep](results/sit-512-400ep/S04.png) · [sit-512-80ep](results/sit-512-80ep/S04.png) | [Visual observations, timing & hashes](README.md#s04--class-conditional) |
| S05 | ImageNet class ID 417: balloon | [sit-256-480ep](results/sit-256-480ep/S05.png) · [sit-256-800ep](results/sit-256-800ep/S05.png) · [sit-256-80ep](results/sit-256-80ep/S05.png) · [sit-512-400ep](results/sit-512-400ep/S05.png) · [sit-512-80ep](results/sit-512-80ep/S05.png) | [Visual observations, timing & hashes](README.md#s05--class-conditional) |
| S06 | ImageNet class ID 470: candle | [sit-256-480ep](results/sit-256-480ep/S06.png) · [sit-256-800ep](results/sit-256-800ep/S06.png) · [sit-256-80ep](results/sit-256-80ep/S06.png) · [sit-512-400ep](results/sit-512-400ep/S06.png) · [sit-512-80ep](results/sit-512-80ep/S06.png) | [Visual observations, timing & hashes](README.md#s06--class-conditional) |
| S07 | ImageNet class ID 483: castle | [sit-256-480ep](results/sit-256-480ep/S07.png) · [sit-256-800ep](results/sit-256-800ep/S07.png) · [sit-256-80ep](results/sit-256-80ep/S07.png) · [sit-512-400ep](results/sit-512-400ep/S07.png) · [sit-512-80ep](results/sit-512-80ep/S07.png) | [Visual observations, timing & hashes](README.md#s07--class-conditional) |
| S08 | ImageNet class ID 559: folding chair | [sit-256-480ep](results/sit-256-480ep/S08.png) · [sit-256-800ep](results/sit-256-800ep/S08.png) · [sit-256-80ep](results/sit-256-80ep/S08.png) · [sit-512-400ep](results/sit-512-400ep/S08.png) · [sit-512-80ep](results/sit-512-80ep/S08.png) | [Visual observations, timing & hashes](README.md#s08--class-conditional) |
| S09 | ImageNet class ID 671: mountain bike | [sit-256-480ep](results/sit-256-480ep/S09.png) · [sit-256-800ep](results/sit-256-800ep/S09.png) · [sit-256-80ep](results/sit-256-80ep/S09.png) · [sit-512-400ep](results/sit-512-400ep/S09.png) · [sit-512-80ep](results/sit-512-80ep/S09.png) | [Visual observations, timing & hashes](README.md#s09--class-conditional) |
| S10 | ImageNet class ID 724: pirate | [sit-256-480ep](results/sit-256-480ep/S10.png) · [sit-256-800ep](results/sit-256-800ep/S10.png) · [sit-256-80ep](results/sit-256-80ep/S10.png) · [sit-512-400ep](results/sit-512-400ep/S10.png) · [sit-512-80ep](results/sit-512-80ep/S10.png) | [Visual observations, timing & hashes](README.md#s10--class-conditional) |
| S11 | ImageNet class ID 948: Granny Smith | [sit-256-480ep](results/sit-256-480ep/S11.png) · [sit-256-800ep](results/sit-256-800ep/S11.png) · [sit-256-80ep](results/sit-256-80ep/S11.png) · [sit-512-400ep](results/sit-512-400ep/S11.png) · [sit-512-80ep](results/sit-512-80ep/S11.png) | [Visual observations, timing & hashes](README.md#s11--class-conditional) |
| S12 | ImageNet class ID 954: banana | [sit-256-480ep](results/sit-256-480ep/S12.png) · [sit-256-800ep](results/sit-256-800ep/S12.png) · [sit-256-80ep](results/sit-256-80ep/S12.png) · [sit-512-400ep](results/sit-512-400ep/S12.png) · [sit-512-80ep](results/sit-512-80ep/S12.png) | [Visual observations, timing & hashes](README.md#s12--class-conditional) |
| S13 | ImageNet class ID 7: cock | [sit-256-480ep](results/sit-256-480ep/S13.png) · [sit-256-800ep](results/sit-256-800ep/S13.png) · [sit-256-80ep](results/sit-256-80ep/S13.png) · [sit-512-400ep](results/sit-512-400ep/S13.png) · [sit-512-80ep](results/sit-512-80ep/S13.png) | [Visual observations, timing & hashes](README.md#s13--class-conditional) |
| S14 | ImageNet class ID 14: indigo bunting | [sit-256-480ep](results/sit-256-480ep/S14.png) · [sit-256-800ep](results/sit-256-800ep/S14.png) · [sit-256-80ep](results/sit-256-80ep/S14.png) · [sit-512-400ep](results/sit-512-400ep/S14.png) · [sit-512-80ep](results/sit-512-80ep/S14.png) | [Visual observations, timing & hashes](README.md#s14--class-conditional) |
| S15 | ImageNet class ID 21: kite | [sit-256-480ep](results/sit-256-480ep/S15.png) · [sit-256-800ep](results/sit-256-800ep/S15.png) · [sit-256-80ep](results/sit-256-80ep/S15.png) · [sit-512-400ep](results/sit-512-400ep/S15.png) · [sit-512-80ep](results/sit-512-80ep/S15.png) | [Visual observations, timing & hashes](README.md#s15--class-conditional) |
| S16 | ImageNet class ID 30: bullfrog | [sit-256-480ep](results/sit-256-480ep/S16.png) · [sit-256-800ep](results/sit-256-800ep/S16.png) · [sit-256-80ep](results/sit-256-80ep/S16.png) · [sit-512-400ep](results/sit-512-400ep/S16.png) · [sit-512-80ep](results/sit-512-80ep/S16.png) | [Visual observations, timing & hashes](README.md#s16--class-conditional) |
| S17 | ImageNet class ID 47: African chameleon | [sit-256-480ep](results/sit-256-480ep/S17.png) · [sit-256-800ep](results/sit-256-800ep/S17.png) · [sit-256-80ep](results/sit-256-80ep/S17.png) · [sit-512-400ep](results/sit-512-400ep/S17.png) · [sit-512-80ep](results/sit-512-80ep/S17.png) | [Visual observations, timing & hashes](README.md#s17--class-conditional) |
| S18 | ImageNet class ID 62: rock python | [sit-256-480ep](results/sit-256-480ep/S18.png) · [sit-256-800ep](results/sit-256-800ep/S18.png) · [sit-256-80ep](results/sit-256-80ep/S18.png) · [sit-512-400ep](results/sit-512-400ep/S18.png) · [sit-512-80ep](results/sit-512-80ep/S18.png) | [Visual observations, timing & hashes](README.md#s18--class-conditional) |
| S19 | ImageNet class ID 77: wolf spider | [sit-256-480ep](results/sit-256-480ep/S19.png) · [sit-256-800ep](results/sit-256-800ep/S19.png) · [sit-256-80ep](results/sit-256-80ep/S19.png) · [sit-512-400ep](results/sit-512-400ep/S19.png) · [sit-512-80ep](results/sit-512-80ep/S19.png) | [Visual observations, timing & hashes](README.md#s19--class-conditional) |
| S20 | ImageNet class ID 88: macaw | [sit-256-480ep](results/sit-256-480ep/S20.png) · [sit-256-800ep](results/sit-256-800ep/S20.png) · [sit-256-80ep](results/sit-256-80ep/S20.png) · [sit-512-400ep](results/sit-512-400ep/S20.png) · [sit-512-80ep](results/sit-512-80ep/S20.png) | [Visual observations, timing & hashes](README.md#s20--class-conditional) |

### Completed final image model: SeFi 2B Base
All 20 actual original PNGs verified including regenerated P01. Dual T4 median wall251.057333s. [Four-way comparison](SeFi-four-way-comparison.md).

## 5. Video generation: all ten matched scenarios, 20 originals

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

## Result matrix: all ten prompts

| Case | Seed | FastFrames generation + encode (s) | FastFrames observed adherence | Kandinsky completion | Availability winner | Visual winner | Observed combined-time winner |
|---|---|---|---|---|---|---|---|
| V01 | 42 | 144.079 | Partial | Verified reduced clip; 403.866 s combined | Both verified | FastFrames-S (observed pair; unequal resolution) | FastFrames-S |
| V02 | 43 | 141.162 | Major | Verified reduced clip; 401.902 s combined | Both verified | Kandinsky (observed pair; unequal resolution) | FastFrames-S |
| V03 | 44 | 142.518 | Major | Verified reduced clip; 376.071 s combined | Both verified | FastFrames-S (observed pair; unequal resolution) | FastFrames-S |
| V04 | 45 | 143.413 | Partial | Verified reduced clip; 372.507 s combined | Both verified | FastFrames-S (observed pair; unequal resolution) | FastFrames-S |
| V05 | 46 | 145.937 | Strong/partial | Verified reduced clip; 371.124 s combined | Both verified | Kandinsky (observed pair; unequal resolution) | FastFrames-S |
| V06 | 47 | 145.500 | Partial | Verified reduced clip; 370.581 s combined | Both verified | FastFrames-S (observed pair; unequal resolution) | FastFrames-S |
| V07 | 48 | 145.072 | Partial | Verified reduced clip; 370.561 s combined | Both verified | FastFrames-S (observed pair; unequal resolution) | FastFrames-S |
| V08 | 49 | 144.583 | Strong | Verified reduced clip; 371.084 s combined | Both verified | FastFrames-S (observed pair; unequal resolution) | FastFrames-S |
| V09 | 50 | 143.454 | Major | Verified reduced clip; 370.084 s combined | Both verified | FastFrames-S (observed pair; unequal resolution) | FastFrames-S |
| V10 | 51 | 143.798 | Partial | Verified reduced clip; 370.713 s combined | Both verified | Kandinsky (observed pair; unequal resolution) | FastFrames-S |

| Case | Exact prompt | Both originals | Observed visual winner | Full failure / timing evidence |
|---|---|---|---|---|
| V01 | Photorealistic red fox trots through fresh snow in a pine forest at sunrise. The camera tracks sideways smoothly, snow sprays under paws, golden light. | [FastFrames](video-benchmark/fastframes-s/V01.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V01.mp4) | FastFrames-S | [Detailed review](video-benchmark/COMPARISON.md#v01--seed-42) |
| V02 | A woman in a teal sweater lifts a ceramic mug from a wooden table with both hands, takes a small sip, and smiles. Warm window light, locked camera. | [FastFrames](video-benchmark/fastframes-s/V02.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V02.mp4) | Kandinsky | [Detailed review](video-benchmark/COMPARISON.md#v02--seed-43) |
| V03 | Exactly three red apples and two green pears on a white tabletop. A slow circular camera orbit reveals all five fruits without changing their number or colors. | [FastFrames](video-benchmark/fastframes-s/V03.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V03.mp4) | FastFrames-S | [Detailed review](video-benchmark/COMPARISON.md#v03--seed-44) |
| V04 | A stone lighthouse on a rocky coast at dusk. Waves crash against rocks while a bright beam sweeps across sea mist. Cinematic wide shot. | [FastFrames](video-benchmark/fastframes-s/V04.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V04.mp4) | FastFrames-S for clearer lighthouse | [Detailed review](video-benchmark/COMPARISON.md#v04--seed-45) |
| V05 | An orange clay robot waters a green plant in a blue flowerpot. Water visibly pours from its watering can into soil. Pastel miniature studio, fixed camera. | [FastFrames](video-benchmark/fastframes-s/V05.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V05.mp4) | Kandinsky for coherent water-to-soil interaction without the growing soil leakage in FastFrames | [Detailed review](video-benchmark/COMPARISON.md#v05--seed-46) |
| V06 | A sleek silver futuristic train moves left to right into a station beneath a curved glass roof and violet sky. Small travelers wait safely on the platform. Wide shot. | [FastFrames](video-benchmark/fastframes-s/V06.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V06.mp4) | FastFrames-S for stable and complete wide scene | [Detailed review](video-benchmark/COMPARISON.md#v06--seed-47) |
| V07 | A polished copper kettle on emerald silk with warm directional light. The camera slowly dollies toward the kettle, reflections and folds remain physically coherent. | [FastFrames](video-benchmark/fastframes-s/V07.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V07.mp4) | FastFrames-S for stable full kettle | [Detailed review](video-benchmark/COMPARISON.md#v07--seed-48) |
| V08 | A young adult violinist on a rooftop at sunset, playing a violin while a red scarf blows in the wind. Original clean anime-style animation with smooth bow motion. | [FastFrames](video-benchmark/fastframes-s/V08.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V08.mp4) | FastFrames-S for requested anime style | [Detailed review](video-benchmark/COMPARISON.md#v08--seed-49) |
| V09 | A small sailboat moves past colorful seaside houses and a lighthouse at twilight. Crisp limited-palette pixel-art animation, camera static. | [FastFrames](video-benchmark/fastframes-s/V09.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V09.mp4) | FastFrames-S for the identifiable seaside environment | [Detailed review](video-benchmark/COMPARISON.md#v09--seed-50) |
| V10 | A giant luminous translucent blue jellyfish floats slowly above a small desert town at twilight. Stars and warm house windows; camera gently tilts upward. | [FastFrames](video-benchmark/fastframes-s/V10.mp4) · [Kandinsky](video-benchmark/kandinsky-6-lite-reduced/V10.mp4) | Kandinsky for a single coherent jellyfish and the visible upward tilt | [Detailed review](video-benchmark/COMPARISON.md#v10--seed-51) |

See [full comparison including FFprobe metadata and SHA-256](video-benchmark/COMPARISON.md). FastFrames at 832×480 81 frames/16 FPS vs reduced Kandinsky 352×192 121 frames/24 FPS; speed/visual observations do not establish native equal-resolution quality. Further test equal resolutions, multiple seeds, longer clips, identity, temporal motion quality, and camera trajectory.

## 6. Video editing: all nine requested variants

| Model / variant | Requested task | Actual tests | Status | Result / next requirement |
|---|---|---:|---|---|
| [MatAnyone-E](matanyone-e/README.md) | Video alpha matting / background replacement | 10/10 | Complete | 774 frames; 1.83 FPS model CPU, 514.03s end-to-end. 5 good, 4 partial, 1 poor. |
| GRNEdit-2B Stage-LoRA | Instruction-guided video editing | 0/3 | Weight source blocked | Exact official full Stage-LoRA checkpoint, matching HBQ tokenizer and UMT5-XXL resources required. |
| DreamID-V 1.3B DWPose | Face replacement | 1/3 | Partial | D01 verified, D02/D03 pending. |
| DirectSwap VACE / JoyAI | Head replacement | 0/3 | Weight source blocked | Research NC weights (VACE or JoyAI adaptation with matching base); do not substitute generic VACE. |
| [HyperSwap 1C 256](hyperswap-1c/README.md) | Localized face replacement | 10/10 | Complete | 240 frames, 489.407s end-to-end, 0.490 FPS on CPU. 7 good, 3 partial. |
| [CorridorKey 2.0](video-editing-benchmark/corridorkey/README.md) | Green/blue screen keying | 10/10 | Complete | Dual T4 54.69s median / 48 frames; mean IoU 97.80%; 16/8 Hann correction. |
| Kiwi-Edit 5B | Reference-guided video editing | 0/3 | Weight source blocked | Exact reference-trained checkpoint and matching dependencies. |
| VidDub 2-step | Audio-driven mouth edit | 10/10 | Complete | 10 exact BF16 outputs verified; latest D10 682.69 s inference. 0 student cases remain. |
| VidDub-SFT 48-step | Audio-driven mouth edit | 3/3 | Complete revised scope | 3 exact 48-step BF16 outputs; D04–D10 deferred, D04 checkpoint saved. |

[MatAnyone-E originals/metrics and source notes](video-editing-benchmark/matanyone-e/README.md) · [HyperSwap actual synthetic test media and metrics](video-editing-benchmark/hyperswap-1c/README.md) · [Exact blockers, VidDub prepared scenarios](video-editing-benchmark/README.md). MatAnyone-E actual 774 frames and 422.002 s model / 514.030 s E2E; original publisher demo material/derived examples are retained privately, not redistributed. HyperSwap 240 frames, 489.407 s E2E, 0.490 FPS CPU. CorridorKey 2.0 also completed ten actual matched cases; [full report and original outputs](video-editing-benchmark/corridorkey/README.md). The student has one verified case, with nine remaining; no inference is claimed for the other five incomplete variants.

## 7. All outstanding tests and dependency register (start-to-finish)

| Priority | Model or system | Remaining concrete work | Acceptance / gating |
|---|---|---|---|
| P1 | GRNEdit-2B Stage-LoRA | 3 instruction editing tests | Publisher official full stage checkpoint or verified split, HBQ tokenizer and UMT5-XXL; source unavailable through approved hosts. |
| P1 | DreamID-V 1.3B DWPose | 3 face-replacement cases using fictional adults | Exact dreamidv.pth + Wan2.1 VAE/T5, DWPose, viable GPU. |
| P1 | DirectSwap 1.3B VACE / JoyAI | 3 full head/hair cases | Exact VACE adaptation or JoyAI LoRA/base from authorized source, research license. |
| P1 | Kiwi-Edit 5B | 3 reference-guided V2V cases | Exact reference-trained model dependencies, authorized weights, sufficient VRAM. |
| P1 | VidDub 2-step / VidDub-SFT 48-step | Three teacher pairs completed; seven teacher pairs deferred; ten student outputs retained | Official pinned publisher manifests and checksums verified; download exact matching VAE/T5/Whisper, validate T4 runtime or compatible GPU; no unauthorized mirror substitutions. |
| P2 | LIVoice-Simul 4B | Full speech translation tests | Official accessible full system and more RAM/GPU. |
| P2 | LIVoice-Simul 0.6B | English↔Chinese real tests | Exact checkpoint unavailable, not Hindi/Bengali; no output. |
| P2 | Ming larger Tiny MoE | Long form, multilingual TTS matched suite complete | 22/22 original WAVs; semantic scoring remains; distinct from dense 0.5B. |
| P2 | Phonon untested language checkpoints / Libra remaining native languages | Verify availability, same-language actual 120s and 10 scenario suite | Separate Phonon checkpoints where designated; no Bengali synthesis claim. Test remaining Libra native languages. |
| P2 | Seamless v2 and Streaming | Two-minute dialogues in all 36 spoken outputs, bidirectional | Current 36-language evidence short; only selected 120s directions verified. Measure semantic accuracy and first audible PCM. |
| P2 | Speech S2S production | English, Hindi, Bengali 30–60 min real microphone/speaker; 1/5/10 concurrent calls; interruption and reconnect | Human native-speaker check, p50/p95 first-audio/response latency, stable recall, accurate numbers/dates, reconnect and no stale audio. |
| P2 | Mythos vs original Qwen / LFM | Full MATH-500 or preregistered statistically meaningful sample, functional tools, JSON, reasoning, multilingual dialogue | Same prompts, contexts, decode parameters, seeds and hardware; score final answers, not private reasoning. |
| P2 | Speech quality | Blind listening, MOS, speaker identity, 0.003 vs 0.03, names, time, code-switching, -5/0/5/10/20dB | Separate ASR/readback error from actual TTS delivery and translation semantics. |
| P2 | Image quality fair comparison | Shared 20 prompts, at least 3 seeds, matched hardware/resolution; 1024 where model designed | OCR accuracy for signs/numbers, object count, spatial relation, hands, identity, native resolution, GPU/CPU timing, blind human score; keep class-only separate. |
| P2 | Text-to-video fair comparison | 10 prompts × 3 seeds at comparable resolution, fps, duration; native output and longer clips | No substitute clip; benchmark temporal consistency, prompt adherence and motion/occlusion; separate loading vs compute/encode. |
| P2 | Video-edit quality | 3 cases for unfinished variants; completed suites retained, then repeat at 720p/1080p and long duration if hardware permits | Matting alpha metrics, temporal stability, background preservation, synthetic consented subjects, lip-sync timing and multilingual phonemes, real measured FPS and VRAM. |

### Scope and preservation
- Do not remove previous original benchmark evidence; append new outputs only when verified. No rerunning already retained outputs merely because a kernel reset.
- Missing checkpoint/HF source is not measured failure. Owner prohibited Hugging Face and its related delivery hosts; use official allowed ModelScope/GitHub sources or supplied authorized files only. Source access reports document historical HTTP results; no credentials are retained here.
- Use output hashes, original inputs, model/runtime revisions, sample settings, file metadata and actual hardware logs. On interrupted jobs restore only validated originals/checkpoints.
- No gated weights, tokens or third-party restricted demo media are included. License and redistribution rights of each model and each source asset are separate from research testing.
- Publish new image/video evidence to `menda` and keep speech evidence in `metest`; this report cross-links rather than duplicates existing media. The owner-held archive supplement identifies exact original filenames not yet mirrored, and is not counted as remote audio.

## 8. Navigation / reproducibility

- [Speech master report](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/MASTER_REPORT.md) · [All original audio](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/AUDIO_INDEX.md) · [Exact per-case texts](https://github.com/archivv-nptel/metest/blob/b486d0566ea1adeb8d5c2839df84a024d14c2bb2/CASE_INDEX.md) · [Libra/Phonon 143 cases](speech-benchmark/Libra-Phonon-143-cases.md)
- [Image report with all original images, prompts and assessments](README.md) · [SeFi 2B Turbo report](SeFi-2B-Turbo-comparison.md)
- [Video generation comparison](video-benchmark/COMPARISON.md) · [Video editing benchmark](video-editing-benchmark/README.md)
- [Complete CSV model status and measured scorecard](MODEL-SCORECARD.csv).

Final [four-way comparison](SeFi-four-way-comparison.md): 370/370 primary +2 supplemental.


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
