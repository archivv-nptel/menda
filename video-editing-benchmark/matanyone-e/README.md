# MatAnyone-E — video background replacement benchmark

**10/10 scenarios completed**, 774 actual processed frames, 45.79s source footage. All artifact hashes, alpha ZIP CRC/count and video frame counts verified. Model-only 422.00s, end-to-end 514.03s, aggregate model throughput 1.83 fps, peak observed RSS 4216.52 MiB. No GPU.

## Public evidence boundary

This public folder contains exact synthetic inputs, masks, first frames, model-derived videos, alpha frames and comparison sheets only for M03–M10. M01/M02 are publisher demos; their original inputs and derived media were shared privately, not republished here. Only their measured timing and artifact-hash JSON is public. Their source paths identify the pinned publisher repository, not files in this repository. No weights, private archive, or third-party demo media are distributed.

## Official model and method

- Publisher: [MatAnyone-E pinned source](https://github.com/Shuyun-Wang/MatAnyone-E/tree/25b0562ffb199fda1579ec272386ac99ece29ed7), official release asset [matanyone_e.pth](https://github.com/Shuyun-Wang/MatAnyone-E/releases/tag/v1.0.0).
- Weight bytes: 125,662,094. SHA-256: `196faa531f16065e1033e2a1b68996cbda10e9543f891e870d77b0d3a7055c8f`; matched official GitHub release digest. Strict load succeeded.
- Actual model parameters: 31,322,379. PyTorch 2.16.0+cpu; CPU BF16 autocast, 8 threads. Short side capped at 480 pixels, exact native timestamps/fps preserved; 10 first-frame warmups. No external model service.
- First-frame mask is the control input; no text prompt. Eight synthetic videos use manual coarse polygon masks, not ground truth. The two official demos use publisher masks.
- Alpha is model-derived; background replacement is conventional compositing from the source RGB and actual alpha, using a fixed distinct gradient. No foreground color decontamination or generated background.
- NTU S-Lab noncommercial research license; do not redistribute weights. The two publisher demo inputs are referenced by pinned source paths; derived outputs and comparison sheets are retained in the private evidence archive, not redistributed publicly.
- Quality labels are visual judgments from first, middle and final frames, not GT-based SAD/MSE or independent human scores. All output videos are silent; no new music was added.

## Timing and visual results

| Case | Scenario | Processed resolution | Frames / source s | Model s | E2E s | Model FPS | Quality | Main finding |
|---|---|---|---:|---:|---:|---:|---|---|
| M01 | Publisher demo: seated person, variable wind-blown hair | 852×480 | 30 / 1.25 | 13.44 | 19.77 | 2.23 | Good | Seated person and wind-blown hair remain largely intact; fine hair strand edges are soft. |
| M02 | Publisher demo: dancer, fast rotation and limb motion | 846×480 | 96 / 4.04 | 52.12 | 61.23 | 1.84 | Good | Fast breakdance motion stays tracked; a little blur around hands/hair and subtle edge loss. |
| M03 | fox fur on snowy forest | 832×480 | 81 / 5.06 | 43.37 | 51.70 | 1.87 | Good | Fox remains tracked during approach; small paw and fur edge losses, snow occlusion remains natural. |
| M04 | woman torso, hair, hands and cup | 832×480 | 81 / 5.06 | 41.79 | 50.64 | 1.94 | Good | Hands/cup and torso retained across sampled frames; hair has soft edges, cup cutout remains coherent. |
| M05 | orange clay robot and watering can | 832×480 | 81 / 5.06 | 51.29 | 59.38 | 1.58 | Partial | Robot isolated; watering-can spout fragmented, can body lost and stream disappears. |
| M06 | moving train | 832×480 | 81 / 5.06 | 43.42 | 55.00 | 1.87 | Partial | Receding train remains tracked; unwanted platform, people and track/foreground slivers survive. |
| M07 | reflective kettle and thin handle | 832×480 | 81 / 5.06 | 39.66 | 49.75 | 2.04 | Partial | Copper kettle body retained; thin handle partially deleted at top, original green reflection remains. |
| M08 | anime violinist + violin/bow, cape and hair | 832×480 | 81 / 5.06 | 50.04 | 60.11 | 1.62 | Partial | Character/cape retained; violin neck, bow and hair have missing segments and some rail/background carryover. |
| M09 | moving small boat on animated sea | 832×480 | 81 / 5.06 | 46.33 | 56.25 | 1.75 | Good | Small moving boat tracked with minimal sea leakage; canopy supports intermittently simplified. |
| M10 | transparent glowing jellyfish/tentacles | 832×480 | 81 / 5.06 | 40.54 | 50.20 | 2.00 | Poor | Main jellyfish body tracked; fine translucent tentacles mostly lost, artifacts and old colors remain. |

## Detailed evidence for each case

### M01 — Publisher demo: seated person, variable wind-blown hair
- Source: `publisher-source/inputs/video/test-sample1`; mask: `publisher-source/inputs/mask/test-sample1.png` (SHA-256 `22e1b3530076b619811aba20f7434eb89e92a69df94748315f1bb90b72506440`).
- Model-only median frame latency 446.85ms; warmup 5.05s; average alpha coverage 25.56%.
- **Good.** Seated person and wind-blown hair remain largely intact; fine hair strand edges are soft.
- [Measured per-frame timings and artifact hashes](results/M01/result.json).
- Publisher example (derived videos retained privately; original inputs available from the pinned official source above).

### M02 — Publisher demo: dancer, fast rotation and limb motion
- Source: `publisher-source/inputs/video/test-sample2.mp4`; mask: `publisher-source/inputs/mask/test-sample2.png` (SHA-256 `ee7dffb8e614a2db95cffa36353d3a59893ae566566d4d35b7d69d7434f12a1d`).
- Model-only median frame latency 510.74ms; warmup 4.97s; average alpha coverage 13.20%.
- **Good.** Fast breakdance motion stays tracked; a little blur around hands/hair and subtle edge loss.
- [Measured per-frame timings and artifact hashes](results/M02/result.json).
- Publisher example (derived videos retained privately; original inputs available from the pinned official source above).

### M03 — fox fur on snowy forest
- Source: `input-videos/V01.mp4`; mask: `first-masks/V01.png` (SHA-256 `1eff7f13ac54c912b956b4e4dea43ddee8e85cfa54e3d42c6209ab153cbbe097`).
- Model-only median frame latency 498.27ms; warmup 5.12s; average alpha coverage 11.22%.
- **Good.** Fox remains tracked during approach; small paw and fur edge losses, snow occlusion remains natural.
- [Measured per-frame timings and artifact hashes](results/M03/result.json).
- [Original input](input-videos/V01.mp4) · [Exact input mask](first-masks/V01.png) · [Exact first frame](first-frames/V01.png) · [Replacement background](results/M03/replacement-background.png) · [Model alpha video](results/M03/alpha-preview.mp4) · [Replacement video](results/M03/replacement.mp4) · [Green composite](results/M03/foreground-green.mp4) · [All alpha PNGs](results/M03/alpha-frames.zip)
![Source / alpha / replacement](results/M03/comparison.jpg)

### M04 — woman torso, hair, hands and cup
- Source: `input-videos/V02.mp4`; mask: `first-masks/V02.png` (SHA-256 `979b0256c8395afd5527fa74a7f44f7fc837a1f907ad4330cb48281014685deb`).
- Model-only median frame latency 495.21ms; warmup 5.43s; average alpha coverage 37.52%.
- **Good.** Hands/cup and torso retained across sampled frames; hair has soft edges, cup cutout remains coherent.
- [Measured per-frame timings and artifact hashes](results/M04/result.json).
- [Original input](input-videos/V02.mp4) · [Exact input mask](first-masks/V02.png) · [Exact first frame](first-frames/V02.png) · [Replacement background](results/M04/replacement-background.png) · [Model alpha video](results/M04/alpha-preview.mp4) · [Replacement video](results/M04/replacement.mp4) · [Green composite](results/M04/foreground-green.mp4) · [All alpha PNGs](results/M04/alpha-frames.zip)
![Source / alpha / replacement](results/M04/comparison.jpg)

### M05 — orange clay robot and watering can
- Source: `input-videos/V05.mp4`; mask: `first-masks/V05.png` (SHA-256 `8ed2bedd19287fe998ad8555ec817a6f2a90728c16d4ee4474e6241ea5e4bfcd`).
- Model-only median frame latency 519.90ms; warmup 4.59s; average alpha coverage 10.59%.
- **Partial.** Robot isolated; watering-can spout fragmented, can body lost and stream disappears.
- [Measured per-frame timings and artifact hashes](results/M05/result.json).
- [Original input](input-videos/V05.mp4) · [Exact input mask](first-masks/V05.png) · [Exact first frame](first-frames/V05.png) · [Replacement background](results/M05/replacement-background.png) · [Model alpha video](results/M05/alpha-preview.mp4) · [Replacement video](results/M05/replacement.mp4) · [Green composite](results/M05/foreground-green.mp4) · [All alpha PNGs](results/M05/alpha-frames.zip)
![Source / alpha / replacement](results/M05/comparison.jpg)

### M06 — moving train
- Source: `input-videos/V06.mp4`; mask: `first-masks/V06.png` (SHA-256 `4a544d8fe1362e0b8ce80b6e43397a44e29e37e3b4cab2d8c7a851a657bbc19c`).
- Model-only median frame latency 497.01ms; warmup 8.39s; average alpha coverage 9.01%.
- **Partial.** Receding train remains tracked; unwanted platform, people and track/foreground slivers survive.
- [Measured per-frame timings and artifact hashes](results/M06/result.json).
- [Original input](input-videos/V06.mp4) · [Exact input mask](first-masks/V06.png) · [Exact first frame](first-frames/V06.png) · [Replacement background](results/M06/replacement-background.png) · [Model alpha video](results/M06/alpha-preview.mp4) · [Replacement video](results/M06/replacement.mp4) · [Green composite](results/M06/foreground-green.mp4) · [All alpha PNGs](results/M06/alpha-frames.zip)
![Source / alpha / replacement](results/M06/comparison.jpg)

### M07 — reflective kettle and thin handle
- Source: `input-videos/V07.mp4`; mask: `first-masks/V07.png` (SHA-256 `03c4ed832f1c30364a1f4494b5482048cea10bce17ab0a5f991539cc9cacaade`).
- Model-only median frame latency 463.01ms; warmup 6.50s; average alpha coverage 23.34%.
- **Partial.** Copper kettle body retained; thin handle partially deleted at top, original green reflection remains.
- [Measured per-frame timings and artifact hashes](results/M07/result.json).
- [Original input](input-videos/V07.mp4) · [Exact input mask](first-masks/V07.png) · [Exact first frame](first-frames/V07.png) · [Replacement background](results/M07/replacement-background.png) · [Model alpha video](results/M07/alpha-preview.mp4) · [Replacement video](results/M07/replacement.mp4) · [Green composite](results/M07/foreground-green.mp4) · [All alpha PNGs](results/M07/alpha-frames.zip)
![Source / alpha / replacement](results/M07/comparison.jpg)

### M08 — anime violinist + violin/bow, cape and hair
- Source: `input-videos/V08.mp4`; mask: `first-masks/V08.png` (SHA-256 `36a061433c782836b34577f04f6cbefb695e7b4fe986dd2b833040dab966222b`).
- Model-only median frame latency 552.81ms; warmup 6.21s; average alpha coverage 40.48%.
- **Partial.** Character/cape retained; violin neck, bow and hair have missing segments and some rail/background carryover.
- [Measured per-frame timings and artifact hashes](results/M08/result.json).
- [Original input](input-videos/V08.mp4) · [Exact input mask](first-masks/V08.png) · [Exact first frame](first-frames/V08.png) · [Replacement background](results/M08/replacement-background.png) · [Model alpha video](results/M08/alpha-preview.mp4) · [Replacement video](results/M08/replacement.mp4) · [Green composite](results/M08/foreground-green.mp4) · [All alpha PNGs](results/M08/alpha-frames.zip)
![Source / alpha / replacement](results/M08/comparison.jpg)

### M09 — moving small boat on animated sea
- Source: `input-videos/V09.mp4`; mask: `first-masks/V09.png` (SHA-256 `cd385a9f4d4b57cc2fc10873926cd85da7ae25ce020530fa39ab0c10a2331b0d`).
- Model-only median frame latency 522.64ms; warmup 6.54s; average alpha coverage 5.40%.
- **Good.** Small moving boat tracked with minimal sea leakage; canopy supports intermittently simplified.
- [Measured per-frame timings and artifact hashes](results/M09/result.json).
- [Original input](input-videos/V09.mp4) · [Exact input mask](first-masks/V09.png) · [Exact first frame](first-frames/V09.png) · [Replacement background](results/M09/replacement-background.png) · [Model alpha video](results/M09/alpha-preview.mp4) · [Replacement video](results/M09/replacement.mp4) · [Green composite](results/M09/foreground-green.mp4) · [All alpha PNGs](results/M09/alpha-frames.zip)
![Source / alpha / replacement](results/M09/comparison.jpg)

### M10 — transparent glowing jellyfish/tentacles
- Source: `input-videos/V10.mp4`; mask: `first-masks/V10.png` (SHA-256 `bb5e85cbcc5453042f58b48ac16997da19184142b11066c0e8109ebb3339f0e5`).
- Model-only median frame latency 472.29ms; warmup 6.12s; average alpha coverage 17.88%.
- **Poor.** Main jellyfish body tracked; fine translucent tentacles mostly lost, artifacts and old colors remain.
- [Measured per-frame timings and artifact hashes](results/M10/result.json).
- [Original input](input-videos/V10.mp4) · [Exact input mask](first-masks/V10.png) · [Exact first frame](first-frames/V10.png) · [Replacement background](results/M10/replacement-background.png) · [Model alpha video](results/M10/alpha-preview.mp4) · [Replacement video](results/M10/replacement.mp4) · [Green composite](results/M10/foreground-green.mp4) · [All alpha PNGs](results/M10/alpha-frames.zip)
![Source / alpha / replacement](results/M10/comparison.jpg)

## Verdict

CPU model throughput 1.83 fps is 0.115× a 16 fps source rate, not real-time at this 480p protocol. Strongest in regular opaque subjects (person/fox/boat), weakest in thin detached objects, transparent elements, complex motion and incomplete first-frame masks. Model outputs cannot support a real-time or 4K claim. Subsequent comparisons should use the same inputs and mask conditions where compatible.

## Reproduce

[run_matanyone_cases.py](run_matanyone_cases.py) contains the measured procedure, with exact source revision and checkpoint hash. [benchmark-cases.json](benchmark-cases.json) lists all inputs and masks. [contact_report.py](contact_report.py) verifies artifact bytes and builds contact sheets from actual representative frames.

- [Model/runtime metadata](results/model.json), [publisher weight digest verification](publisher-weight-verification.json), [synthetic source/mask manifest](synthetic-case-manifest.json), [report script](make_report.py).
- [Public artifact integrity index](PUBLIC_ARTIFACTS.json).
