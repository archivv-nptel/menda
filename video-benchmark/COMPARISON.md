# FastFrames-S vs Kandinsky 6.0 Lite — detailed per-prompt comparison

**Final evidence status — 20/20 originals:** All ten FastFrames-S and ten Kandinsky reduced 352×192 MP4s independently SHA-256 and FFprobe verified. The same prompt/seed was used for each pair. Visual wins: FastFrames-S 7, Kandinsky 3; observed elapsed-time wins: FastFrames-S 10, Kandinsky 0. These are qualitative preferences and timings for actual unequal-resolution configurations, not a fair native-quality or controlled same-resolution ranking.

## Configuration and comparison rules

| Item | FastFrames-S (actual files) | Kandinsky 6.0 Lite (verified reduced V01–V10) |
|---|---|---|
| Model | apple/FastFrames-S | kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers, revision 8ec017692475fd8e7908d8e75442bba0737649af |
| Runtime | Kaggle dual NVIDIA T4; FP16, auto-SDPA; CPU BF16 T5 text encoding; GPU0 rollout/refiner; GPU1 decoding | Kaggle dual NVIDIA T4, staged FP16; Diffusers commit 0fe91f0368fa636e43701120873fd4270a2e0915 |
| Resolution | 832×480 native | Publisher configuration tested at 864×480 without completed output; reduced feasibility 352×192 |
| Frames/fps | 81 / 16 FPS, 5.0625 s | 121 / 24 FPS, 5.041667 s verified for V01–V10 |
| Sampling | 2 steps per latent, 4 first-latent steps | 50 steps, CFG 5; video-only, no prompt expansion, no audio/SR |
| Prompts / seed | Ten exact prompts below / 42–51 | Same exact V01–V10 prompts/seeds independently verified |
| Output status | 10 original H.264 silent MP4s | Ten original H.264 silent MP4s (V01–V10) |

Timing: FastFrames generation includes CPU text encoding but excludes cold model load and MP4 encoding. Combined time includes MP4 encoding. The GPU-only estimate is per-row generation minus measured CPU text encode, which also includes decoding and transfer. No comparison to publisher GPU throughput is claimed. Visual assessments are manual observations from frames sampled at 0, 1.5, 3 and 4.9 s, not independent calibrated VBench or motion-quality scores.

- [Raw per-output FFprobe metadata, configuration, SHA-256 and timings](fastframes-s/fastframes-s.jsonl)
- [FastFrames prompt-level review and original evidence](fastframes-s/FASTFRAMES_REPORT.md)
- [Kandinsky execution attempts, historical log and verified V01–V10](KANDINSKY_ATTEMPTS.md)
- [Kandinsky reduced original metadata and SHA-256](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- [Original interactive notebook](FastFrames-S-vs-Kandinsky-Lite.ipynb)
- [Reduced-resolution Kandinsky T4 notebook](Kandinsky-Lite-reduced-T4.ipynb)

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

## Per-prompt originals, measurements, successes and failures

### V01 — seed 42

**Exact shared prompt:** Photorealistic red fox trots through fresh snow in a pine forest at sunrise. The camera tracks sideways smoothly, snow sprays under paws, golden light.

**Review checks:** fox, coherent paws and stride, tracking motion, snow interaction.

**FastFrames-S output:** [Original MP4](fastframes-s/V01.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 1,548,041 bytes.

- SHA-256: `59eda9485bcceb7a2f062789eabb740aabff06931b88e503a410c2b0bfe67d7f`
- Generation (including CPU text): 141.207 s; CPU text encoding: 103.669 s; GPU rollout + decode/transfer: 37.538 s; MP4 encoding: 2.872 s; generation + file encoding: 144.079 s; peak GPU0/GPU1: 10269.65/1893.95 MiB.
- Manual visual assessment — **Partial**: Fox identity and snow preserved, convincing forward run. Camera approaches head-on rather than smooth side tracking; exact paw/snow spray not fully confirmed.

**Kandinsky 6.0 Lite output:** [Original reduced rerun MP4](kandinsky-6-lite-reduced/V01.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 285,349 bytes.

- SHA-256: `08417bed1347a16b4bdb9b201666e9d5201712e82e417a15d4d3ee24a8cffe62`
- Generation including text encoding: 402.993 s; text encoding: 6.720 s; MP4 encoding: 0.873 s; generation + file encoding: 403.866 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): lateral camera motion across snowy pines in golden sunrise; fox is partly cropped at far left in the initial frame, exits by 1.5 s, and is absent at 3 and 4.9 s. Thus lateral motion and setting are stronger than FastFrames, but the primary moving subject is lost for most of the clip. FastFrames retains a clear detailed fox and coherent snow/stride throughout, though its approach-to-camera deviates from the requested sideways motion.

![Kandinsky V01 sampled frames](kandinsky-6-lite-reduced/V01-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** FastFrames-S, for sustained subject presence and detail in this specific observed pair, despite imperfect camera direction. **Measured elapsed time:** FastFrames 144.079 s vs Kandinsky 403.866 s generation + MP4 encoding (2.80× observed elapsed-time ratio); the unequal resolution, frames and execution path mean this is not a fair native-quality speed ranking. The earlier Kandinsky 365.3845 s generation + 0.8970 s encoding SUCCESS log refers to a different unretained attempt and must not be used as the timing for this original.

### V02 — seed 43

**Exact shared prompt:** A woman in a teal sweater lifts a ceramic mug from a wooden table with both hands, takes a small sip, and smiles. Warm window light, locked camera.

**Review checks:** two hands, mug remains coherent, sip action, face consistency.

**FastFrames-S output:** [Original MP4](fastframes-s/V02.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 974,780 bytes.

- SHA-256: `0de3fafb81aee2ccd8c18079ba6deaa0a74bcb5c6268f6bb09ce84549bacecc8`
- Generation (including CPU text): 139.291 s; CPU text encoding: 104.851 s; GPU rollout + decode/transfer: 34.441 s; MP4 encoding: 1.870 s; generation + file encoding: 141.162 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Major**: Mug stays coherent in two hands and moves up/down. Sweater beige rather than teal; face mostly cropped; actual sip not clearly shown.

**Kandinsky 6.0 Lite output:** [Original reduced MP4](kandinsky-6-lite-reduced/V02.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 102,961 bytes.

- SHA-256: `55ce0bbf07a1724a0e6f96eec62f54341e537fb117b105629c8cd9a5b2a099fc`
- Generation including text encoding: 401.467 s; text encoding: 1.785 s; MP4 encoding: 0.435 s; generation + file encoding: 401.902 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): actual teal sweater and warm light; woman smiles, then lifts a coherent ceramic cup with both hands toward her mouth by 4.9 s. Upper face is cropped and a precise sip cannot be confirmed. This is nonetheless much stronger adherence to the requested color and action than FastFrames' beige sweater and no clear sip action.

![Kandinsky V02 sampled frames](kandinsky-6-lite-reduced/V02-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** Kandinsky, for the requested teal sweater and more convincing two-handed lift-to-mouth action in this observed pair. **Measured elapsed time:** FastFrames 141.162 s vs Kandinsky 401.902 s generation + MP4 encoding (2.85× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking.

### V03 — seed 44

**Exact shared prompt:** Exactly three red apples and two green pears on a white tabletop. A slow circular camera orbit reveals all five fruits without changing their number or colors.

**Review checks:** three red apples, two green pears, stable count, camera orbit.

**FastFrames-S output:** [Original MP4](fastframes-s/V03.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 524,137 bytes.

- SHA-256: `08a2df251fa610ee9fbd66a4ea221c94da166c936fbcba32d6118d40bf7f40bc`
- Generation (including CPU text): 140.791 s; CPU text encoding: 104.091 s; GPU rollout + decode/transfer: 36.700 s; MP4 encoding: 1.726 s; generation + file encoding: 142.518 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Major**: Three red apples and only one clearly visible green pear. Count remains stable but incorrect; apparent shallow shift/zoom, not clear circular orbit.

**Kandinsky 6.0 Lite output:** [Original reduced targeted continuation MP4](kandinsky-6-lite-reduced/V03.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 127,568 bytes.

- SHA-256: `905afcc8a1ececa32e1ac98e762bf7e688dea249c9f18f0063e4b58760034ce9`
- Generation including text encoding: 375.368 s; text encoding: 6.638 s; MP4 encoding: 0.703 s; generation + file encoding: 376.071 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): camera motion is more visible than FastFrames, but heavy close cropping means only two red apples and one green pear are visible at times. The orbit never clearly reveals the requested five fruits. FastFrames presents three red apples and one green pear stably, missing the second pear and showing limited orbit. Both fail the exact count requirement; FastFrames has better count/framing consistency.

![V03 paired sampled frames](kandinsky-6-lite-reduced/V03-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** FastFrames-S, for better count/framing despite the missing pear and limited orbit. **Measured elapsed time:** FastFrames 142.518 s vs Kandinsky 376.071 s generation + MP4 encoding (2.64× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking. The earlier V03 SUCCESS log of 400.271864501 s combined referred to a different unretained attempt; this exact original comes from the new targeted continuation.

### V04 — seed 45

**Exact shared prompt:** A stone lighthouse on a rocky coast at dusk. Waves crash against rocks while a bright beam sweeps across sea mist. Cinematic wide shot.

**Review checks:** lighthouse, rotating beam, crashing waves, stable geography.

**FastFrames-S output:** [Original MP4](fastframes-s/V04.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 1,185,525 bytes.

- SHA-256: `c985d8c0d3b9b3d4e36fec1bffa55e47633139222301a0a0ee9b1be876843832`
- Generation (including CPU text): 141.502 s; CPU text encoding: 105.077 s; GPU rollout + decode/transfer: 36.425 s; MP4 encoding: 1.911 s; generation + file encoding: 143.413 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Partial**: Consistent lighthouse and rocky coast, strong crashing wave motion; lighthouse glows but no visible sweeping beam across mist.

**Kandinsky 6.0 Lite output:** [Original reduced targeted continuation MP4](kandinsky-6-lite-reduced/V04.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 64,598 bytes.

- SHA-256: `8daf0896e9c0fa80e6936704658f744320b5d07940f863a4457423ff109953c2`
- Generation including text encoding: 372.175 s; text encoding: 1.799 s; MP4 encoding: 0.333 s; generation + file encoding: 372.507 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): darker dusk scene and motion of crashing waves, but lighthouse top cropped. A vertical beam appears at 3 and 4.9 seconds; the requested sweeping horizontal beam through sea mist is not depicted. FastFrames presents a clearer full lighthouse, stable rocky geography and detailed cinematic crashing waves, although it does not show a distinct sweeping beam either. Neither fully matches the prompt.

![V04 paired sampled frames](kandinsky-6-lite-reduced/V04-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** FastFrames-S for clearer lighthouse, consistent geography and waves in this observed pair; neither meets the sweeping-beam criterion. **Measured elapsed time:** FastFrames 143.413 s vs Kandinsky 372.507 s generation + MP4 encoding (2.60× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking.

### V05 — seed 46

**Exact shared prompt:** An orange clay robot waters a green plant in a blue flowerpot. Water visibly pours from its watering can into soil. Pastel miniature studio, fixed camera.

**Review checks:** orange robot, blue pot, water into soil, coherent animation.

**FastFrames-S output:** [Original MP4](fastframes-s/V05.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 766,920 bytes.

- SHA-256: `de0ed3ee5212423e82f8593509b27d03e59c5b7498c830dc92bc2dac63bc7928`
- Generation (including CPU text): 144.175 s; CPU text encoding: 107.656 s; GPU rollout + decode/transfer: 36.519 s; MP4 encoding: 1.763 s; generation + file encoding: 145.937 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Strong/partial**: Orange robot, green plant, blue pot; clear alternating watering stream into/near pot. Soil spills outside pot during motion, slight physical artifact.

**Kandinsky 6.0 Lite output:** [Original reduced targeted continuation MP4](kandinsky-6-lite-reduced/V05.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 217,418 bytes.

- SHA-256: `c0d11dcc6348c20924e66fdbfd3e741607dcfeda0046db9ed136e65b80938f84`
- Generation including text encoding: 370.585 s; text encoding: 1.817 s; MP4 encoding: 0.539 s; generation + file encoding: 371.124 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): partially cropped orange clay robot, blue flowerpot and pastel miniature setting. Water visibly pours from a black rounded can directly into the soil without spilling; the extreme close framing and unclear can shape are limitations. FastFrames offers clearer full robot framing and finer detail, with visible watering, but soil spills and increasingly leaks outside the pot through the sampled motion, weakening physical coherence.

![V05 paired sampled frames](kandinsky-6-lite-reduced/V05-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** Kandinsky for coherent water-to-soil interaction without the growing soil leakage in FastFrames, despite inferior framing. **Measured elapsed time:** FastFrames 145.937 s vs Kandinsky 371.124 s generation + MP4 encoding (2.54× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking.

### V06 — seed 47

**Exact shared prompt:** A sleek silver futuristic train moves left to right into a station beneath a curved glass roof and violet sky. Small travelers wait safely on the platform. Wide shot.

**Review checks:** single train, left-to-right movement, curved roof, traveler stability.

**FastFrames-S output:** [Original MP4](fastframes-s/V06.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 998,376 bytes.

- SHA-256: `f568149661291db1641a39eae7b3b9b656f3a9bc0c990077bbbf3702ebe9e5a1`
- Generation (including CPU text): 143.873 s; CPU text encoding: 107.361 s; GPU rollout + decode/transfer: 36.513 s; MP4 encoding: 1.626 s; generation + file encoding: 145.500 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Partial**: Silver train, curved station roof, violet/pink sky, passengers; train moves toward right/depth away from foreground, not clearly entering station; stable scale.

**Kandinsky 6.0 Lite output:** [Original reduced targeted continuation MP4](kandinsky-6-lite-reduced/V06.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 209,315 bytes.

- SHA-256: `9bd85fbbdbf98cabfc73c7df872f681dee776dac9211a811db64b1719a2b3ac4`
- Generation including text encoding: 370.052 s; text encoding: 1.809 s; MP4 encoding: 0.529 s; generation + file encoding: 370.581 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): dark scene, cropped side cars, morphing train windows, violet-ish sky and curved roof partly visible, tiny travelers. FastFrames retains a full sleek silver train, violet sky, curved roof, travelers and stable wide-shot geography; however it appears to travel away rather than plainly entering left to right.

![V06 paired sampled frames](kandinsky-6-lite-reduced/V06-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** FastFrames-S for stable and complete wide scene, train geometry and traveler depiction; neither clearly fulfills the prescribed entering motion. **Measured elapsed time:** FastFrames 145.500 s vs Kandinsky 370.581 s generation + MP4 encoding (2.55× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking.

### V07 — seed 48

**Exact shared prompt:** A polished copper kettle on emerald silk with warm directional light. The camera slowly dollies toward the kettle, reflections and folds remain physically coherent.

**Review checks:** copper, emerald silk, forward dolly, reflection stability.

**FastFrames-S output:** [Original MP4](fastframes-s/V07.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 832,765 bytes.

- SHA-256: `766f141199bc8d369075a579595eb5bff71495548cc6e046ae1906e36616769f`
- Generation (including CPU text): 143.258 s; CPU text encoding: 106.693 s; GPU rollout + decode/transfer: 36.565 s; MP4 encoding: 1.814 s; generation + file encoding: 145.072 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Partial**: Copper kettle and emerald cloth, strong material reflections; framing gently shifts, not a definite consistent dolly forward.

**Kandinsky 6.0 Lite output:** [Original reduced targeted continuation MP4](kandinsky-6-lite-reduced/V07.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 80,161 bytes.

- SHA-256: `b5e20960966ccd69e331e3c082792da9da45bf7844617e756f9c65dcd741fe9a`
- Generation including text encoding: 370.171 s; text encoding: 1.821 s; MP4 encoding: 0.390 s; generation + file encoding: 370.561 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): extreme close crop of copper surface, with spout/lid mostly offscreen; emerald background and warm reflection visible but complete object framing and prescribed dolly are insufficient. FastFrames depicts full polished copper kettle, emerald silk folds, stable clear specular reflections; its dolly is not clearly monotonic.

![V07 paired sampled frames](kandinsky-6-lite-reduced/V07-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** FastFrames-S for stable full kettle, recognizable silk and reflections in the observed pair; prescribed forward dolly remains imperfect. **Measured elapsed time:** FastFrames 145.072 s vs Kandinsky 370.561 s generation + MP4 encoding (2.55× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking.

### V08 — seed 49

**Exact shared prompt:** A young adult violinist on a rooftop at sunset, playing a violin while a red scarf blows in the wind. Original clean anime-style animation with smooth bow motion.

**Review checks:** adult violinist, bow on strings, red scarf motion, coherent hands.

**FastFrames-S output:** [Original MP4](fastframes-s/V08.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 1,197,813 bytes.

- SHA-256: `334760a28915dbecbdd82204c4df658570d32e9c191b2fbb0a6e2c7d78c36487`
- Generation (including CPU text): 142.771 s; CPU text encoding: 106.202 s; GPU rollout + decode/transfer: 36.569 s; MP4 encoding: 1.812 s; generation + file encoding: 144.583 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Strong**: Coherent anime violinist, red scarf and sunset rooftop maintained; bow and hands move slightly across violin.

**Kandinsky 6.0 Lite output:** [Original reduced targeted continuation MP4](kandinsky-6-lite-reduced/V08.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 143,274 bytes.

- SHA-256: `93f526e9a85c886048b8e3b10f33fb9adf2b9eb1f4e3c58157ff80bb7c1728e1`
- Generation including text encoding: 370.592 s; text encoding: 1.828 s; MP4 encoding: 0.491 s; generation + file encoding: 371.084 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): pronounced bow motion and flowing red cloth, but a cropped live-action-looking male player in dark warm sunset rather than a clean anime style. Cloth resembles a cape more than a scarf and hands/bow are less clear. FastFrames matches clean anime illustration, rooftop sunset, clearly visible red scarf and stable coherent character/violin, with more modest bow motion and imperfect hands.

![V08 paired sampled frames](kandinsky-6-lite-reduced/V08-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** FastFrames-S for requested anime style, composition, scarf and character/instrument consistency. Kandinsky depicts more pronounced bow motion but misses the requested style. **Measured elapsed time:** FastFrames 144.583 s vs Kandinsky 371.084 s generation + MP4 encoding (2.57× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking.

### V09 — seed 50

**Exact shared prompt:** A small sailboat moves past colorful seaside houses and a lighthouse at twilight. Crisp limited-palette pixel-art animation, camera static.

**Review checks:** one sailboat, pixel aesthetic, boat movement, stable background.

**FastFrames-S output:** [Original MP4](fastframes-s/V09.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 1,344,697 bytes.

- SHA-256: `a22b515472adbd058dcd8e962f51f70292ac25bcaf89a84c3a07f26f46b8e9bc`
- Generation (including CPU text): 141.422 s; CPU text encoding: 104.788 s; GPU rollout + decode/transfer: 36.634 s; MP4 encoding: 2.032 s; generation + file encoding: 143.454 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Major**: Colorful seaside houses and lighthouse, boat moves right; boat looks like a motorboat/cabin boat not a sailboat. Pixel aesthetic mixed with smooth 3D-like surfaces.

**Kandinsky 6.0 Lite output:** [Original reduced targeted continuation MP4](kandinsky-6-lite-reduced/V09.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 68,884 bytes.

- SHA-256: `d578ae7cbac5e9bbf91c2289fb4b7dd9d1528967ee8c2c628e65706cfc7053a1`
- Generation including text encoding: 369.830 s; text encoding: 1.813 s; MP4 encoding: 0.253 s; generation + file encoding: 370.084 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): largely static aerial live-action-looking sunset town; no identifiable sailboat, water or lighthouse and misses the pixel-art style. FastFrames shows colorful animated seaside houses, lighthouse, water and one moving boat in a stable colorful framing. It still misses the sailboat type and only partly matches limited-palette pixel aesthetics.

![V09 paired sampled frames](kandinsky-6-lite-reduced/V09-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** FastFrames-S for the identifiable seaside environment, lighthouse and moving boat, despite failing exact sailboat type and crisp pixel style. **Measured elapsed time:** FastFrames 143.454 s vs Kandinsky 370.084 s generation + MP4 encoding (2.58× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking.

### V10 — seed 51

**Exact shared prompt:** A giant luminous translucent blue jellyfish floats slowly above a small desert town at twilight. Stars and warm house windows; camera gently tilts upward.

**Review checks:** jellyfish, tentacle motion, town and stars, upward tilt.

**FastFrames-S output:** [Original MP4](fastframes-s/V10.mp4). Confirmed 832×480, 81 frames, 16 FPS, 5.062500 s, h264, no audio, 1,128,792 bytes.

- SHA-256: `773ebca980349c14140c0c77f71f142178fa01c6eb36947bf7ab1100032aac4b`
- Generation (including CPU text): 141.863 s; CPU text encoding: 105.237 s; GPU rollout + decode/transfer: 36.626 s; MP4 encoding: 1.935 s; generation + file encoding: 143.798 s; peak GPU0/GPU1: 10273.65/1903.05 MiB.
- Manual visual assessment — **Partial**: Glowing blue jellyfish, stars and warm town windows; tentacles shift, but oversized repeated ring/body-like shape enters frame and top crops; camera tilt not definitive.

**Kandinsky 6.0 Lite output:** [Original reduced targeted continuation MP4](kandinsky-6-lite-reduced/V10.mp4), 352×192, 121 frames, 24 FPS, 5.041667 s, H.264, no audio, 123,363 bytes.

- SHA-256: `a7bf1688473fc041d36d0e7e71757b998a6c6e3c67c623a3feedf230e9c0bdd3`
- Generation including text encoding: 370.272 s; text encoding: 1.817 s; MP4 encoding: 0.441 s; generation + file encoding: 370.713 s; peak GPU0/GPU1 after staging: 6492.27/9.125 MiB.
- Manual visual assessment (0, 1.5, 3 and 4.9 s): single coherent luminous jellyfish and visible upward camera tilt from the town toward the stars. Jellyfish moves/crops by the end and tentacle framing is partial. FastFrames has vivid detail and luminous jellyfish/town, but an extra luminous ring/second bell artifact appears and almost static framing misses the intended tilt.

![V10 paired sampled frames](kandinsky-6-lite-reduced/V10-contact.jpg)

**Availability winner:** Tie (both verified). **Head-to-head visual winner:** Kandinsky for a single coherent jellyfish and the visible upward tilt, despite partial final framing. **Measured elapsed time:** FastFrames 143.798 s vs Kandinsky 370.713 s generation + MP4 encoding (2.58× observed elapsed-time ratio); unequal resolution/frame count and execution path, no fair native speed ranking.

## Sampled FastFrames frames

![V01–V05 sampled frames](fastframes-s/FastFrames-V01-V05.png)

![V06–V10 sampled frames](fastframes-s/FastFrames-V06-V10.png)

## Final verdict and limitations

FastFrames-S is the practical winner for these ten actual configured pairs: it was faster on all ten, and preferred on seven for observed prompt adherence and scene stability. Its strengths are detailed imagery, coherent subject identity, anime style, scene composition, and identifiable environment. Its failures include inaccurate fruit count and type, exact camera motions, object/color binding, missing sweep, physical soil leakage, and duplicated jellyfish artifact. Kandinsky's three wins are teal sweater and mug lift, coherent watering without soil leakage, and single jellyfish plus upward camera tilt. Its major misses include wrong visual style, extreme cropping, disappearing subject, omitted essential scene elements and intermittent deformation.

The original Kandinsky 864×480 native-resolution attempts did not complete; all ten retained Kandinsky originals are reduced-resolution 352×192. Earlier historical V01/V03 log-only measurements are preserved separately and are not included in aggregate timings. The final ten Kandinsky results are the independently verified rerun/continuation originals, not reconstructed outcomes. No fair same-resolution speed or native-quality conclusion is justified by this benchmark. The FastFrames 7–3 preference and 10–0 measured runtime advantage therefore apply to this specific local visual review and measured Kaggle T4 configurations. No fabricated evidence.
