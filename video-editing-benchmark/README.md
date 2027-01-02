# Video editing benchmark — verified status (28 December 2026)

**2 January 2027 live update (13:08 IST): DreamID-V 3/3 completed; 46/55 video-editing outputs verified (83.6%), nine remaining.** D03 completed 20/20 without checkpoint interruption, 1,166.23 s case wall; 512×512 H.264, 21 frames at 12 fps, 1.75 s. Independent SHA-256, full decode and frame count verified. [D03 video, exact input, receipt and visual comparison](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D03). D02 exact prepared input also retrieved and verified. D03 visibly transfers reference face/hair, but alters glasses, expression and lighting (not an identity/lighting fidelity pass). GRNEdit G01 launched on the same interactive dual T4s; GRN 0/3, Kiwi 0/3, DirectSwap 0/3 gated. **51/57 model/checkpoint rows fully complete.** Earlier updates are historical. No TPU/Seoul run.

**2 January 2027 live update (12:41 IST): 45/55 verified editing cases (81.8%), 10 remaining.** DreamID-V D02 completed by resuming the durable step-18/20 checkpoint on the same interactive dual Tesla T4 session. Independent SHA-256, full FFmpeg decode and frame count verified: 832×480 H.264, 21 frames at 12 fps, 1.75 s. [D02 original video and receipt](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D02). DreamID 2/3; D03 running; GRNEdit 0/3, Kiwi 0/3, DirectSwap 0/3 gated. Overall scorecard 50/57 fully complete. Earlier updates are historical. No TPU/Seoul run.

**2 January 2027 live update (02:31 IST): Kaggle V4 session cancelled; no new verified output.** The fourth interactive dual-T4 session was Running at 02:03 IST with Kiwi elapsed 1,778 s, GPU0 11,265/15,360 MiB and 100% utilization, GPU1 12,859/15,360 MiB and 0% instantaneous utilization. At 02:31 the dashboard showed Cancelled, 0 active events and Draft Session off; no reason was displayed. No downloadable new output/latent/log could be recovered through the editor's refreshed output listing. No persistence was enabled. Quota was 43h03m used of 45h (1h57m remaining), 42m more than the previous session. No additional retry launched without new evidence or a specific fix. **44/55 verified editing cases**: DreamID-V 1/3 (D01 preserved), GRNEdit 0/3, Kiwi-Edit 0/3, DirectSwap 0/3 gated. D02/D03 are not running. Scorecard remains 50/57 fully complete. Earlier OOM diagnostics and V4 patches remain [archived here](https://github.com/archivv-nptel/menda/tree/a17d9d92fb836380d8f3919b2521d4323561ae15/video-editing-benchmark/public-recovery-2027-01-01/venv-recovery/v4). Colab fallback was not authenticated; no alternative GPU session has been verified. Older live updates below are historical. No TPU/Seoul launch.

**2 January 2027 live update (00:02 IST): 44/55 video-editing cases verified (80.0%), 11 remaining.** DreamID-V now 1/3: exact D01 generated a 512×512, 21-frame, 12 FPS, 1.75 s clip in 1,375.22 s (20-step denoising 17m09s). [Original clip and receipt](https://github.com/archivv-nptel/menda/tree/main/video-editing-benchmark/dreamid-v/D01). D02 is running; D03 pending. Official public GRNEdit/Kiwi weights were verified in earlier attempts but no outputs yet; both 0/3. DirectSwap 0/3 gated; scorecard remains 50/57 fully complete, with DreamID now partial. Prior dated figures below are historical. No TPU/Seoul run.

**31 December 2026 scope revision (11:59 IST): 43/55 retained output targets verified; 12 tests remain.** At the owner's request, each of the four unfinished video-editing models now requires three distinct scenarios rather than ten. Existing 40 outputs from MatAnyone-E, HyperSwap, CorridorKey and VidDub student remain intact, and VidDub-SFT D01–D03 fulfill its revised three-case target. D04's exact 8/48-step checkpoint is preserved privately, with no completed output claimed; D04–D10 are deferred, not counted as completed. The earlier 43/90 figures below are historical, not the current target. Evening live Kaggle check: GPU T4×2 has 0/45 hours remaining; TPU v5e-8 has its full 20 hours unused. Both sessions are off, no active events, no queue position. Seoul remains 0/10 in the separate world benchmark. See [updated comprehensive status](../FINAL-BENCHMARK-STATUS-2026-12-31.md).

| Remaining model | Three test scenarios (planned, not run) | Exact blocker |
|---|---|---|
| GRNEdit-2B Stage-LoRA | Color/style instruction; object removal; background replacement | Verified official weights cached privately; inference pending. |
| DreamID-V 1.3B DWPose | Frontal, head-turn, variable-light face replacement on fictional adults | Official dreamidv.pth, matching Wan2.1 VAE/T5 and DWPose compatibility. |
| DirectSwap VACE/JoyAI | Hair/head swap, profile, occlusion on fictional adults | Exact research VACE adaptation or JoyAI LoRA plus matching base weights inaccessible. |
| Kiwi-Edit 5B | Reference subject replacement; object replacement; background replacement | Verified official weights cached privately; inference pending. |


Original target: ten per variant (90), with **43/90** actually completed. Revised target: **46/55** actual; nine cases across three models outstanding; VidDub student 10/10 and teacher 3/3 are complete under the revised scope. Results are not fabricated or equated across unrelated tasks.

| Model / variant | Requested task | Actual tests | Status | Result / next requirement |
|---|---|---:|---|---|
| [MatAnyone-E](matanyone-e/README.md) | Video alpha matting / background replacement | 10/10 | Complete | 774 frames; 1.83 FPS model CPU, 514.03s end-to-end. 5 good, 4 partial, 1 poor. |
| GRNEdit-2B Stage-LoRA | Instruction-guided video editing | 0/3 | Cached weights; G01 running | Exact official full Stage-LoRA checkpoint, matching HBQ tokenizer and UMT5-XXL resources required. |
| DreamID-V 1.3B DWPose | Face replacement | 3/3 | Complete | D01–D03 verified; D03 lighting/facial expression drift. |
| DirectSwap VACE / JoyAI | Head replacement | 0/3 | Weight source blocked | Research NC weights (VACE or JoyAI adaptation with matching base); do not substitute generic VACE. |
| [HyperSwap 1C 256](hyperswap-1c/README.md) | Localized face replacement | 10/10 | Complete | 240 frames, 489.407s end-to-end, 0.490 FPS on CPU. 7 good, 3 partial. |
| [CorridorKey 2.0](corridorkey/README.md) | Green/blue screen keying | 10/10 | Complete | Dual T4 54.69s median / 48 frames; mean IoU 97.80%; 16/8 Hann correction. |
| Kiwi-Edit 5B | Reference-guided video editing | 0/3 | Cached weights; inference pending | Exact reference-trained checkpoint and matching dependencies. |
| VidDub 2-step | Audio-driven mouth edit | 10/10 | Complete | 10 exact BF16 outputs verified; latest D10 682.69 s inference. 0 student cases remain. |
| VidDub-SFT 48-step | Audio-driven mouth edit | 3/3 | Complete revised scope | 3 exact 48-step BF16 outputs; D04–D10 deferred, D04 checkpoint saved. |

## Source and access findings

Historically the owner prohibited Hugging Face. On 29 December they explicitly authorized token-free official CorridorKey and VidDub model/dependency downloads only; the separately prohibited CDN remains excluded. Official GitHub source and permitted ModelScope endpoints used. No revoked credentials, unauthorized substitutes, deployment, or weights published.

- [GRNEdit](https://github.com/Foxerity/GRNEdit), exact revision `25835faed7d7a94477b70a01d1c873e2abd10999`: official code MIT. GitHub Releases API 200 with no releases; `debugg/GRNEdit` both ModelScope .cn/.ai file-list APIs 404. Required `checkpoints/GRNEdit-2B-Stage-LoRA.pth` (full checkpoint or publisher split parts + SHA256SUMS), `weights/HBQ_image_video_tokenizer_64dim_M4_20260626.ckpt`, `weights/umt5-xxl/models_t5_umt5-xxl-enc-bf16.pth` and `weights/umt5-xxl/umt5-xxl/` tokenizer files. Do not infer code license covers weights.
- [DreamID-V](https://github.com/bytedance/DreamID-V): GitHub releases 200 empty, `XuGuo699/DreamID-V` ModelScope .cn/.ai 404. DWPose-specific run requires `dreamidv.pth`, matching Wan2.1 VAE/text encoder and DWPose estimates. No real person used in planned comparisons.
- [DirectSwap](https://github.com/Yanan-Wang-cs/DirectSwap): GitHub releases 200 empty, `yananwang-MBZUAI/DirectSwap` .cn/.ai 404. Publisher explicitly separates Apache-2.0 code from research-only weights. Exact VACE adaptation `vace-1.3b-ft/dit.pt` and matching Wan2.1-VACE-1.3B, or `joyai-ft/lora.pt` and matching JoyAI weights, are required.
- [CorridorKey 2.0](https://github.com/nikopueringer/CorridorKey2.0) master README and official downloader available; releases 200 empty; `nikopueringer/CorridorKey2.0` both ModelScope .cn/.ai 404. Publisher requires NVIDIA RTX30-series or newer, ≥4GB VRAM up to 1440p or 6GB for 4K; the current Kaggle T4 is not that hardware. Exact model and three frozen foundation models preserved as requirements; no substitute or invented test. 
- [Kiwi-Edit](https://github.com/showlab/Kiwi-Edit): Releases 200 empty; publisher lists `linyq/kiwi-edit-5b-reference-only-diffusers` and `linyq/kiwi-edit-5b-instruct-reference-diffusers`, both exact ModelScope .cn/.ai 404. No runnable authorized full model found.
- [VidDub](https://github.com/LAW1223/VidDub), code pinned `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`: ModelScope.cn file listings 200 for `AIPeanutman/VidDub` and `AIPeanutman/VidDub-SFT`; .ai 404. The namespace is explicitly identified as an unclaimed community mirror on ModelScope, not publisher-operated. README, license, config and checksum JSONs downloaded from ModelScope.cn and exact bytes/SHA checked against its metadata. Component SHA values listed by the mirror match the release checksum files in the same archive; not independently verified against a separate publisher source. This was the historical ModelScope status, superseded by the authorized official publisher downloads and D01 inference below.
  - Student: full-context DMD, 2 steps, 2,440,958,285 trained parameters; external VAE/T5/Whisper excluded. Teacher: SFT default 30, target override 48 and audio CFG 2.0. Both require matching 5.456 GB trained components plus Wan VAE and UMT5 encoder/tokenizer and Whisper-small. `Wan-AI/Wan2.1-VACE-1.3B` and `openai-mirror/whisper-small` ModelScope.cn file lists 200. Publisher uses hard-coded BF16 and documents 16–20 GB+ CUDA VRAM. Current local CPU has no GPU; Kaggle T4 per-card memory/native BF16 are constraints, and CorridorKey completed before VidDub starts. No hosted functionality permitted by VidDub's individual/research license; only isolated research evaluation intended.

## Agreed paired VidDub scenarios (D01–D10 student; D01–D03 teacher verified)

Fixed 81 frames, 24 fps, 512×512 synthetic fictional adult portraits, 3.375 seconds of speech/negative control. English original flite speech and prior generated multilingual speech inputs (Hindi Phonon, Bengali/Spanish/French MMS). Exact prompts, source hashes, transforms and audio resampling stored in prepared evidence archive. No real likeness, copyrighted music or unauthorized audio.

1. English clear static portrait.
2. English fast consonants and camera zoom.
3. Hindi, horizontal camera pan.
4. Bengali, camera roll.
5. Spanish, mild moving occlusion.
6. French, glasses.
7. English pause and low lighting.
8. English synthetic additive noise and camera pan.
9. English with two fictional faces.
10. Silence negative control.

No head-to-head winner determined when models solve different problems. These measured CPU results do not validate GPU timing or long-video and 4K claims. 

## 29 December readiness update (fixture preparation only)

[CorridorKey 10-case synthetic ground-truth fixture suite](corridorkey-fixtures/README.md): all 30 lossless streams and 1,440 decoded frames verified; model inference was **0/10** at that readiness checkpoint (historical). Public scripts, exact manifest, scorer/control and source blockers are linked; original ZIP retained for the owner. The official CK2.0 development runtime still has no GitHub release assets, and Kaggle's current accelerator options are Tesla T4 x2 or TPU v5e-8 (neither meets the documented RTX30+ hardware requirement).

## 29 December, 23:07 IST — authorized source recovery and compatibility

The owner authorized public token-free official CorridorKey and VidDub model downloads. CorridorKey official 35 files (5,076,141,689 bytes) verified against publisher metadata or checksums in 62.78 s; exact code revision `485f5e9ab759ead6138cc990776184b59d6ea971`, publisher model revision `cf44a8db3f024bb49fd59daa408848ccf05f7477`. Actual Kaggle interactive T4×2 hardware: 15,360 MiB each, capability 7.5, BF16 operator emulation verified (not native BF16). Real 16-frame CK01 smoke passed in 52.51 s, peak 8,009 MiB, alpha IoU 0.998343; initial full-48 cases failed 18 GiB attention allocation. Corrected model-native overlapping 16/8-frame Hann windows and smaller Swin window batches yielded actual full-case completion logs for CK01 and CK06; the other eight subsequently finished. Final ten original cases and their outputs have now been verified and archived. [Interactive notebook](https://www.kaggle.com/code/rejoankawakaze/corridorkey-dual-t4-interactive/edit).

VidDub and teacher official model manifests and six trained-component SHA-256 values now independently match publisher release receipts: [pinned official source manifests](viddub-official-source-manifests.json). Together with the exact Wan and Whisper requirements, approximately 30.92 GB of nonduplicate files are needed. All 39 official weights/resources are downloaded and checksum-verified, and 10 exact two-step BF16 cases completed; 3 exact 48-step BF16 teacher cases completed.

## Final CorridorKey result — 29 December 23:13 IST

[Full case report and all source/original alpha and foreground output links](corridorkey/README.md): 10/10 full cases, 480 processed source frames, 960 decoded output frames (two streams), 288.538s dual-GPU wall, mean threshold IoU 97.80%, 5,649 MiB peak each. Original result archive SHA-256 `5fa3d2411feac9167c5167d3997c88fae2fe04af498e52f2908a66b5fbf430f1`. All source clips and exact ground truths under [fixtures](corridorkey-fixtures/README.md). These are controlled synthetic fixtures, not natural 4K footage. **Historical status before scope reduction: 43/90 model cases completed, 47 remaining.**


### VidDub student D01 actual result (30 December, 00:09 IST)

[Original D01 source, audio, output, contact sheet and execution receipts](viddub/D01/README.md). Exact 2-step BF16 CFG1, seed0; 512×512, 81 frames, 24fps, 637.942s inference, 720.369s total, T4 peaks 9,605/11,295 MiB. First VAE OOM repaired with actual VAE offload to GPU1 while generator remains GPU0. No formal lip-sync score. At that D01 checkpoint: 1/10 student complete, 9 student and 10 teacher pending; 31/90 actual editing cases, 59 remaining (40 other cases blocked). All 39 exact official downloads verified. Remaining student batch started.


### VidDub student D02 actual result (30 December, 01:30 IST)

[Original D02 source, target audio, output, contact sheet and exact telemetry](viddub/D02/README.md). Same native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 692.553s plus separately recorded load 76.334s; GPU0/1 peaks 9,605/8,507 MiB, both reached 100%. Original output SHA `05acde83dbed5220dc0f3aabd8e7c81b24741e28f548ac72f671b918805cce7e`; all 81 frames differed, RGB MAE 2.1321/255; no formal lip-sync score. The prior session ended; all model files were restored, D01 was read from GitHub (no regeneration), and D02 completed independently. **2/10 student, 0/10 teacher; 32/90 actual video editing cases, 58 remaining (40 blocked + 18 VidDub).** Subsequent cases run one at a time and are archived before continuing.


### VidDub student D03 actual result (30 December, 01:50 IST)

[Original D03 Hindi source, target audio, output, contact sheet and exact telemetry](viddub/D03/README.md). Same native 2-step BF16 CFG1 seed0, 81 frames at 512×512/24 fps. Verified inference 675.277s, separate model load 70.024s. GPU0/1 peaks 9,605/8,507 MiB, both reached 100%; output SHA `f3bdc93bd29fbde3b40ab76c644e502a611ca00c4c779c0bba95ab5d9552c082`; RGB MAE 1.7529/255, all 81 frames differed. No formal lip-sync score. D01/D02 were skipped by hash. **3/10 student, 0/10 teacher; 33/90 actual video editing cases, 57 remaining (40 blocked + 17 VidDub).**


### VidDub student D04 actual result (30 December, 02:08 IST)

[Original D04 source, target audio, output, contact sheet and exact telemetry](viddub/D04/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 679.417s, separate model load 75.498s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `fb08997d490aa3a85baf6ff1c5e92c45a0e7f0a812b92b16c2f6e320b7579513`; RGB MAE 2.1239/255; no formal lip-sync score. **4/10 student, 0/10 teacher; 34/90 actual video editing cases, 56 remaining (40 blocked + 16 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D05 actual result (30 December, 02:24 IST)

[Original D05 source, target audio, output, contact sheet and exact telemetry](viddub/D05/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 678.590s, separate model load 67.048s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `03a0bc8602bcaac07c7c92caa4a2137d746cceb4d4981e5e59565932204086f2`; RGB MAE 1.5803/255; no formal lip-sync score. **5/10 student, 0/10 teacher; 35/90 actual video editing cases, 55 remaining (40 blocked + 15 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D06 actual result (30 December, 02:39 IST)

[Original D06 source, target audio, output, contact sheet and exact telemetry](viddub/D06/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 681.629s, separate model load 64.974s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `e9b1b07b51ed33a65c33eda18a093ac4d04575d8a49e17ec88b65ed5397be4d2`; RGB MAE 2.4041/255; no formal lip-sync score. **6/10 student, 0/10 teacher; 36/90 actual video editing cases, 54 remaining (40 blocked + 14 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D07 actual result (30 December, 02:56 IST)

[Original D07 source, target audio, output, contact sheet and exact telemetry](viddub/D07/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 683.538s, separate model load 65.895s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `57bc8abb622ece67604bb5be8dda4d11aaa604aec7738d21e0a7236da323a32d`; RGB MAE 1.2711/255; no formal lip-sync score. **7/10 student, 0/10 teacher; 37/90 actual video editing cases, 53 remaining (40 blocked + 13 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D08 actual result (30 December, 03:11 IST)

[Original D08 source, target audio, output, contact sheet and exact telemetry](viddub/D08/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 679.810s, separate model load 60.467s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `ccdabc4454db484ad7ca3e2e129df41d1648f2f3bcc98b38b23bcda10fa4f5d1`; RGB MAE 1.9035/255; no formal lip-sync score. **8/10 student, 0/10 teacher; 38/90 actual video editing cases, 52 remaining (40 blocked + 12 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D09 actual result (30 December, 03:25 IST)

[Original D09 source, target audio, output, contact sheet and exact telemetry](viddub/D09/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 681.723s, separate model load 49.462s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `90990c72f0b863a74b75a56e4fbda35b00b5fb033ec2d4d1a326f15239ac82ad`; RGB MAE 1.3478/255; no formal lip-sync score. **9/10 student, 0/10 teacher; 39/90 actual video editing cases, 51 remaining (40 blocked + 11 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub student D10 actual result (30 December, 03:41 IST)

[Original D10 source, target audio, output, contact sheet and exact telemetry](viddub/D10/README.md). Exact native 2-step BF16 CFG1, seed0, 81 frames at 512×512/24 fps. Verified case inference 682.692s, separate model load 74.488s; GPU0/1 peaks 9,605/8,507 MiB, max utilization 100%/100%. Output SHA `cec7f1be48b2c88e93883703444a30a83da860cbb8a0e45d694589174b29464f`; RGB MAE 1.8878/255; no formal lip-sync score. **10/10 student, 0/10 teacher; 40/90 actual video editing cases, 50 remaining (40 blocked + 10 VidDub).** Original verified checkpoint retrieved before next case.

[Completed student benchmark aggregate and all ten original outputs](viddub/STUDENT-COMPLETE.md). Teacher is next; no teacher generation claimed.


### VidDub-SFT teacher D01 actual result (30 December 2026, 13:20 IST)

[Original D01 source, target audio, output, contact sheet and exact telemetry](viddub/D01-teacher/README.md). Exact native 48-step BF16 CFG2, seed0, 81 frames at 512×512/24 fps. Verified case inference 16257.831s, separate model load 64.555s; GPU0/1 peaks 9,565/8,507 MiB, max utilization 100%/100%. Output SHA `300907bb44dff4acb25e9de49fe7c53dc1d8b252b5898214c996e1d8807e1278`; RGB MAE 1.5525/255; no formal lip-sync score. **10/10 student, 1/10 teacher; 41/90 actual video editing cases, 49 remaining (40 blocked + 9 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub-SFT teacher D02 actual result (2026-12-30 23:34 IST)

[Original D02 source, target audio, output, contact sheet and exact telemetry](viddub/D02-teacher/README.md). Exact native 48-step BF16 CFG2, seed0, 81 frames at 512×512/24 fps. Verified case inference 16912.746s, separate model load 81.271s; GPU0/1 peaks 9,565/8,507 MiB, max utilization 100%/100%. Output SHA `607db73f6b8ba6ec0fc57a2b230dac3049845a0e279128297bea32d800b95d35`; RGB MAE 2.1964/255; no formal lip-sync score. **10/10 student, 2/10 teacher; 42/90 actual video editing cases, 48 remaining (40 blocked + 8 VidDub).** Original verified checkpoint retrieved before next case.


### VidDub-SFT teacher D03 actual result (31 December 2026, 09:33 IST)

[Original D03 source, target audio, output, contact sheet and exact telemetry](viddub/D03-teacher/README.md). Exact native 48-step BF16 CFG2, seed0, 81 frames at 512×512/24 fps. Verified case inference 16221.848s, separate model load 75.737s; GPU0/1 peaks 9,565/8,507 MiB, max utilization 100%/100%. Output SHA `f44ba6d195f13055246eec9e87b0a277f993ae1d89018918a6dfcb6dc0c375c4`; RGB MAE 1.7655/255; no formal lip-sync score. **10/10 student, 3/10 teacher; 43/90 actual video editing cases, 47 remaining (40 blocked + 7 VidDub).** Original verified checkpoint retrieved before next case.
