# Remaining models and test queue

Snapshot: 29 December 2026. This file is the explicit outstanding model register; the results and exact input/output evidence are in [ALL-MODELS-BENCHMARK.md](ALL-MODELS-BENCHMARK.md) and [the complete 57-row scorecard](MODEL-SCORECARD.csv).

| Area | Started model/checkpoint | Status | Verified scope | Result or blocker | Next step |
|---|---|---|---|---|---|
| TTS | Phonon 40M Bengali | Unsupported verified | 1 rejected probe | No output | No native Bengali checkpoint established |
| TTS | Ming 3.0 larger Tiny MoE | Blocked | 0 verified | Hardware unavailable | Need viable memory and exact weights |
| S2ST | LIVoice-Simul 4B | Blocked | 0 verified | Full system approx 14GB; inaccessible local weights/runtime | Need authorized files and greater hardware |
| S2ST | LIVoice-Simul 0.6B | Blocked | 0 verified | Exact repository previously 404 / API 401 | English↔Chinese only; obtain official checkpoint |
| Image | sefi-2b-base | In progress | 0/20 verified originals | CPU staging pending; prior P01 log only | Resume verified weights then dual T4; no result yet |
| Video editing | GRNEdit-2B Stage-LoRA | Weight source blocked | 0/10 | Exact official full Stage-LoRA checkpoint, matching HBQ tokenizer and UMT5-XXL resources required. | Instruction-guided video editing |
| Video editing | DreamID-V 1.3B DWPose | Weight source blocked | 0/10 | DreamID-V exact checkpoint + Wan2.1 VAE/T5 + DWPose. | Face replacement |
| Video editing | DirectSwap VACE / JoyAI | Weight source blocked | 0/10 | Research NC weights (VACE or JoyAI adaptation with matching base); do not substitute generic VACE. | Head replacement |
| Video editing | CorridorKey 2.0 | Weights and hardware blocked | 0/10 | Exact weights plus C-RADIO, MoGe-2, RVM. Publisher requires RTX30-series+ GPU. | Green/blue screen keying |
| Video editing | Kiwi-Edit 5B | Weight source blocked | 0/10 | Exact reference-trained checkpoint and matching dependencies. | Reference-guided video editing |
| Video editing | VidDub 2-step | Inputs ready; GPU pending | 0/10 | ModelScope community-mirror exact file manifest and package checksums examined. | Audio-driven mouth edit |
| Video editing | VidDub-SFT 48-step | Inputs ready; GPU pending | 0/10 | Same inputs; teacher override 48 steps and audio CFG 2.0. | Audio-driven mouth edit |

**Overall image:** 350/370 primary (352 originals with 2 supplemental). **Text-to-video:** 20/20. **Video editing:** 20/90 actual; 50 blocked, 20 prepared. **Speech:** 1,580 archived measured rows across overlapping suites, 1,343 audio paths; additional 143 TTS cases recorded. No untested model is ranked as a winner. No further Hugging Face / prohibited CDN access.

## 7. All outstanding tests and dependency register (start-to-finish)

| Priority | Model or system | Remaining concrete work | Acceptance / gating |
|---|---|---|---|
| P0 | SeFi 2B Base | 20/20 fixed primary images P01–P20 | Verified ModelScope hashes before load; dual T4 smoke test; each original PNG and JSON saved atomically; upload append-only; compare four SeFi variants. |
| P1 | GRNEdit-2B Stage-LoRA | 10 instruction editing tests | Publisher official full stage checkpoint or verified split, HBQ tokenizer and UMT5-XXL; source unavailable through approved hosts. |
| P1 | DreamID-V 1.3B DWPose | 10 face-replacement cases using fictional adults | Exact dreamidv.pth + Wan2.1 VAE/T5, DWPose, viable GPU. |
| P1 | DirectSwap 1.3B VACE / JoyAI | 10 full head/hair cases | Exact VACE adaptation or JoyAI LoRA/base from authorized source, research license. |
| P1 | CorridorKey 2.0 | 10 keying cases | Exact weights + C-RADIO, MoGe-2, RVM and RTX30+ hardware; Kaggle T4 unsupported by documented requirements. |
| P1 | Kiwi-Edit 5B | 10 reference-guided V2V cases | Exact reference-trained model dependencies, authorized weights, sufficient VRAM. |
| P1 | VidDub 2-step / VidDub-SFT 48-step | 20 paired mouth edit cases; ten source scenarios prepared | Exact independently verified publisher weights/shares, matching VAE/T5/Whisper, viable BF16 16–20GB GPU; no unauthorized mirror substitutions. |
| P2 | LIVoice-Simul 4B | Full speech translation tests | Official accessible full system and more RAM/GPU. |
| P2 | LIVoice-Simul 0.6B | English↔Chinese real tests | Exact checkpoint unavailable, not Hindi/Bengali; no output. |
| P2 | Ming larger Tiny MoE | Long form, multilingual TTS matched suite | Hardware and checkpoint must fit; distinct from tested dense 0.5B. |
| P2 | Phonon untested language checkpoints / Libra remaining native languages | Verify availability, same-language actual 120s and 10 scenario suite | Separate Phonon checkpoints where designated; no Bengali synthesis claim. Test remaining Libra native languages. |
| P2 | Seamless v2 and Streaming | Two-minute dialogues in all 36 spoken outputs, bidirectional | Current 36-language evidence short; only selected 120s directions verified. Measure semantic accuracy and first audible PCM. |
| P2 | Speech S2S production | English, Hindi, Bengali 30–60 min real microphone/speaker; 1/5/10 concurrent calls; interruption and reconnect | Human native-speaker check, p50/p95 first-audio/response latency, stable recall, accurate numbers/dates, reconnect and no stale audio. |
| P2 | Mythos vs original Qwen / LFM | Full MATH-500 or preregistered statistically meaningful sample, functional tools, JSON, reasoning, multilingual dialogue | Same prompts, contexts, decode parameters, seeds and hardware; score final answers, not private reasoning. |
| P2 | Speech quality | Blind listening, MOS, speaker identity, 0.003 vs 0.03, names, time, code-switching, -5/0/5/10/20dB | Separate ASR/readback error from actual TTS delivery and translation semantics. |
| P2 | Image quality fair comparison | Shared 20 prompts, at least 3 seeds, matched hardware/resolution; 1024 where model designed | OCR accuracy for signs/numbers, object count, spatial relation, hands, identity, native resolution, GPU/CPU timing, blind human score; keep class-only separate. |
| P2 | Text-to-video fair comparison | 10 prompts × 3 seeds at comparable resolution, fps, duration; native output and longer clips | No substitute clip; benchmark temporal consistency, prompt adherence and motion/occlusion; separate loading vs compute/encode. |
| P2 | Video-edit quality | 10 cases each (already agreed), then repeat at 720p/1080p and long duration if hardware permits | Matting alpha metrics, temporal stability, background preservation, synthetic consented subjects, lip-sync timing and multilingual phonemes, real measured FPS and VRAM. |



See the [complete report](ALL-MODELS-BENCHMARK.md) for completed models, exact prompts, all original outputs available in GitHub, winners, per-case shortcomings and prioritization. This is a status snapshot; update it as verified evidence arrives.
