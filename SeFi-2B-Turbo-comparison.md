# SeFi 2B Turbo comparative evidence

## SeFi 2B Turbo — actual dual-T4 GPU continuation (20/20)

Fixed 512×512, four steps CFG1 seed42, GPU0 FP32 transformer/latents, GPU1 FP16 text encoder/VAE without replicas. CUDA synchronized total including save, excluding archives: 192.366708s; median 9.380733s; generation-only 190.263210s, median 9.273686s. Peak GPU0 8827.877 MiB and GPU1 4067.820 MiB. 80 denoise, 20 encode, 20 decode calls; context1024, nonpadding34–58 tokens, sum850. More coherent than 1B Turbo but still fails exact counts, text and complex anatomy. 1B runs used CPU, not a matched-hardware architecture speed comparison. Matched 512, not 1024 training resolution. 2B Base currently running with no verified outputs claimed here.

[Exact GPU rows](results/sefi-2b-turbo/kaggle-original.jsonl) · [Normalized rows](results/sefi-2b-turbo/results.jsonl) · [Model](results/sefi-2b-turbo/model.json) · [Telemetry](results/sefi-2b-turbo/dual-gpu-telemetry.json) · [Verification](results/sefi-2b-turbo/verification.json).

![P01–P10](SeFi-2B-Turbo-P01-P10.jpg)

![P11–P20](SeFi-2B-Turbo-P11-P20.jpg)

### P01 — photorealism

**Exact prompt:** A photorealistic close-up of a red fox standing in fresh snow in a pine forest at sunrise, visible individual fur strands, soft golden rim lighting, natural depth of field.

2B Turbo total 13.5885s; SHA-256 `00b1d0698ad5e14f581651e1510c307a9c8fbb41e4936995f567ef80e003b0c3`. [Original PNG](results/sefi-2b-turbo/P01.png). [1B Base PNG](results/sefi-1b-base/P01.png) (781.63s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P01.png) (49.51s CPU).

![P01 sefi-2b-turbo](results/sefi-2b-turbo/P01.png)

**Visual assessment:** Detailed red fox, snow and golden lighting, much more coherent than 1B Turbo; slightly oversharpened fur.

### P02 — counting

**Exact prompt:** Exactly three red apples and exactly two green pears arranged on a plain white table, each fruit fully visible, studio product photography.

2B Turbo total 9.1185s; SHA-256 `554b45be45b837c46a1b3644df091630a193ecb29139eff211d1e1f6dec3a783`. [Original PNG](results/sefi-2b-turbo/P02.png). [1B Base PNG](results/sefi-1b-base/P02.png) (726.34s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P02.png) (55.01s CPU).

![P02 sefi-2b-turbo](results/sefi-2b-turbo/P02.png)

**Visual assessment:** Only two red apples and two green fruit, one apple-shaped. Clean still life, wrong count.

### P03 — spatial relations

**Exact prompt:** On a simple pale gray background, a blue cube is to the left of a yellow sphere, a small red cone is on top of the cube, and a green cylinder is behind the sphere. Clean 3D render.

2B Turbo total 9.2849s; SHA-256 `6e950421a9a91357e76cbb18b71f9fbf07a2a28bd4b10810b862a06e5412c639`. [Original PNG](results/sefi-2b-turbo/P03.png). [1B Base PNG](results/sefi-1b-base/P03.png) (731.92s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P03.png) (42.35s CPU).

![P03 sefi-2b-turbo](results/sefi-2b-turbo/P03.png)

**Visual assessment:** Cone on yellow sphere instead of cube. Other colors and relative placement broadly match.

### P04 — portrait and hands

**Exact prompt:** A natural editorial photograph of an adult woman in a teal sweater sitting at a wooden desk, holding a ceramic mug with both hands, smiling gently, window light, realistic hands and eyes.

2B Turbo total 9.5942s; SHA-256 `31f273046e7d557f80a5f2e5351fddf1d835cde71735fdc5d688e158e30650f9`. [Original PNG](results/sefi-2b-turbo/P04.png). [1B Base PNG](results/sefi-1b-base/P04.png) (724.36s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P04.png) (38.97s CPU).

![P04 sefi-2b-turbo](results/sefi-2b-turbo/P04.png)

**Visual assessment:** Teal sweater, mug, desk and smile; hands and reflections appear fused and duplicated.

### P05 — text rendering

**Exact prompt:** A minimalist blue road sign with a white border against a clear sky. The sign reads exactly 'OPEN TODAY' in large white uppercase letters. No other text.

2B Turbo total 9.7751s; SHA-256 `eeaf3f50fe10eb97a6a6745f106ab3e49d771215d492a3199a7164da0a23cc92`. [Original PNG](results/sefi-2b-turbo/P05.png). [1B Base PNG](results/sefi-1b-base/P05.png) (739.37s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P05.png) (43.17s CPU).

![P05 sefi-2b-turbo](results/sefi-2b-turbo/P05.png)

**Visual assessment:** Clearly legible blue sign but OPEN TOAY, missing D. Exact text failed.

### P06 — complex landscape

**Exact prompt:** A cinematic wide view of a small stone lighthouse on a rocky ocean cliff at night, storm clouds, breaking waves, a warm lantern beam cutting through sea mist, dramatic realistic lighting.

2B Turbo total 9.7611s; SHA-256 `96e274ed6d2e07f560d34e382bd5fe722ddec11eaee4a3d79441327e51b2eee0`. [Original PNG](results/sefi-2b-turbo/P06.png). [1B Base PNG](results/sefi-1b-base/P06.png) (711.19s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P06.png) (46.36s CPU).

![P06 sefi-2b-turbo](results/sefi-2b-turbo/P06.png)

**Visual assessment:** Coherent lighthouse, storm and waves; no distinct beam through mist.

### P07 — illustration

**Exact prompt:** A whimsical watercolor illustration of a tiny village inside a giant mushroom forest, two small cottages with warm windows, winding path, soft pastel colors, visible paper texture.

2B Turbo total 9.4844s; SHA-256 `79486361523b7f1d4d8383e5d75b71f8a17096b6062d275a04fe802d0b46945f`. [Original PNG](results/sefi-2b-turbo/P07.png). [1B Base PNG](results/sefi-1b-base/P07.png) (769.86s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P07.png) (49.17s CPU).

![P07 sefi-2b-turbo](results/sefi-2b-turbo/P07.png)

**Visual assessment:** Warm watercolor mushroom village and path; more than two cottages.

### P08 — architecture

**Exact prompt:** A modern minimalist living room with large floor-to-ceiling windows, a cream sofa, a dark walnut coffee table, one olive tree in a terracotta pot, clean architectural photography.

2B Turbo total 9.3485s; SHA-256 `ef038a206800e6472e90f4b7f7585b09e96e0bbf32245d3c4d2d989d8a699cda`. [Original PNG](results/sefi-2b-turbo/P08.png). [1B Base PNG](results/sefi-1b-base/P08.png) (720.29s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P08.png) (42.32s CPU).

![P08 sefi-2b-turbo](results/sefi-2b-turbo/P08.png)

**Visual assessment:** Strong interior with cream sofa and tree; table merges with reflections.

### P09 — multisubject action

**Exact prompt:** A yellow bicycle parked beside a blue bench on a quiet city street while a small black dog walks past, a person carrying a red umbrella in the background, rainy afternoon.

2B Turbo total 9.2445s; SHA-256 `294ade7ccca21171c6063256d28a9c0b5006f867b4f51a7fd40fdcb6cefeda02`. [Original PNG](results/sefi-2b-turbo/P09.png). [1B Base PNG](results/sefi-1b-base/P09.png) (762.78s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P09.png) (48.35s CPU).

![P09 sefi-2b-turbo](results/sefi-2b-turbo/P09.png)

**Visual assessment:** Yellow bike, blue bench, red umbrella; dog unclear, duplicated/mirrored lower scene.

### P10 — food macro

**Exact prompt:** A detailed overhead food photograph of a bowl of ramen with two halves of a soft-boiled egg, sliced scallions, noodles, shiitake mushrooms and a pair of black chopsticks on the right.

2B Turbo total 9.2442s; SHA-256 `dfbe33b4e4d18239f1007c3f8370264ac497486776ed1b07de59095e5a996288`. [Original PNG](results/sefi-2b-turbo/P10.png). [1B Base PNG](results/sefi-1b-base/P10.png) (828.76s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P10.png) (39.66s CPU).

![P10 sefi-2b-turbo](results/sefi-2b-turbo/P10.png)

**Visual assessment:** Two egg halves, green scallions and black cutlery; bowl rim pseudo-lettering, egg distorted.

### P11 — material and light

**Exact prompt:** A clear glass perfume bottle with a silver cap resting on black polished marble, a single pink rose beside it, dramatic side lighting, sharp reflections, premium product photography with no lettering.

2B Turbo total 9.2691s; SHA-256 `46b61f36c3d3ec5e052e2e42697e496d13df4a917b44a00c54f79b92145ec49c`. [Original PNG](results/sefi-2b-turbo/P11.png). [1B Base PNG](results/sefi-1b-base/P11.png) (763.01s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P11.png) (43.85s CPU).

![P11 sefi-2b-turbo](results/sefi-2b-turbo/P11.png)

**Visual assessment:** Recognizable perfume bottle, pink rose and black reflective surface; cap malformed.

### P12 — technical diagram

**Exact prompt:** A clean educational vector diagram of the water cycle, with ocean at bottom, clouds at top, a mountain on the right, blue arrows rising from the ocean and falling from clouds as rain, labels EVAPORATION and PRECIPITATION.

2B Turbo total 9.3497s; SHA-256 `83300e7e7edd010133bec37622f1d45e9b76830cd4525113bc3819f8bdbbaa7c`. [Original PNG](results/sefi-2b-turbo/P12.png). [1B Base PNG](results/sefi-1b-base/P12.png) (755.43s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P12.png) (40.59s CPU).

![P12 sefi-2b-turbo](results/sefi-2b-turbo/P12.png)

**Visual assessment:** Ocean/clouds/mountain and arrows, but duplicated and misspelled labels, inconsistent directions.

### P13 — animal anatomy

**Exact prompt:** A sharp wildlife photograph of a kingfisher perched on a thin branch above a river, blue and orange feathers, one small fish in its beak, soft forest background.

2B Turbo total 9.4803s; SHA-256 `230a3699a9bba2ba218302c20dd90306817a74ffe87c7191449ca53155c40d84`. [Original PNG](results/sefi-2b-turbo/P13.png). [1B Base PNG](results/sefi-1b-base/P13.png) (791.64s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P13.png) (37.65s CPU).

![P13 sefi-2b-turbo](results/sefi-2b-turbo/P13.png)

**Visual assessment:** Convincing kingfisher, branch and apparent fish in beak; fish slightly ambiguous.

### P14 — macro nature

**Exact prompt:** An extreme macro photograph of a dew-covered rose petal with a small ladybug near its edge, soft morning light, shallow depth of field.

2B Turbo total 9.5017s; SHA-256 `345706a2a53b6dce7b6ce5f2b26d391a4d56523e108c1a7391f74457228d8e0f`. [Original PNG](results/sefi-2b-turbo/P14.png). [1B Base PNG](results/sefi-1b-base/P14.png) (797.24s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P14.png) (42.46s CPU).

![P14 sefi-2b-turbo](results/sefi-2b-turbo/P14.png)

**Visual assessment:** Macro rose petal and dew, small dark insect lacks clear ladybug identity.

### P15 — urban night

**Exact prompt:** A rainy Tokyo alley at night with glowing neon shop signs, reflections in puddles, two pedestrians with umbrellas, documentary street photography.

2B Turbo total 9.4718s; SHA-256 `51b3cfad49b58a5312c1fec11e806a20bb193ed0c53eeb0400510a75a41cdb10`. [Original PNG](results/sefi-2b-turbo/P15.png). [1B Base PNG](results/sefi-1b-base/P15.png) (893.20s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P15.png) (41.17s CPU).

![P15 sefi-2b-turbo](results/sefi-2b-turbo/P15.png)

**Visual assessment:** Neon wet street and two pedestrians, umbrellas unclear; lower half mirrored, gibberish signs.

### P16 — daylight documentary

**Exact prompt:** A crowded outdoor vegetable market at midday, stalls of fresh tomatoes and leafy greens, people shopping, natural candid reportage composition.

2B Turbo total 9.4305s; SHA-256 `73627f8725939368de2903f383cef2013cd8844ee1bbaff9a7a9124abc5e512b`. [Original PNG](results/sefi-2b-turbo/P16.png). [1B Base PNG](results/sefi-1b-base/P16.png) (768.42s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P16.png) (39.39s CPU).

![P16 sefi-2b-turbo](results/sefi-2b-turbo/P16.png)

**Visual assessment:** Market and produce obscured by dense nonsensical lettering; major realism failure.

### P17 — portrait expression

**Exact prompt:** A close-up editorial portrait of an elderly man with silver hair and round spectacles, thoughtful expression, soft side lighting, neutral textured backdrop.

2B Turbo total 9.3896s; SHA-256 `2d1b1b80a1ca6ff2cdf1dda6d1e41e31662133b9a2c89d04b0e793333da39e10`. [Original PNG](results/sefi-2b-turbo/P17.png). [1B Base PNG](results/sefi-1b-base/P17.png) (729.53s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P17.png) (36.68s CPU).

![P17 sefi-2b-turbo](results/sefi-2b-turbo/P17.png)

**Visual assessment:** Elderly silver-haired man, round glasses, side light; distorted geometric beard/skin texture.

### P18 — full-body anatomy

**Exact prompt:** A full-length photograph of a ballet dancer balancing on one foot in an empty dance studio, pale blue dress, arms stretched elegantly, mirror on the left.

2B Turbo total 9.3718s; SHA-256 `2bb0182b956363e38adb626ca0fd2da83dcc631fbf4c12a91208be0f76ad6b69`. [Original PNG](results/sefi-2b-turbo/P18.png). [1B Base PNG](results/sefi-1b-base/P18.png) (724.03s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P18.png) (38.23s CPU).

![P18 sefi-2b-turbo](results/sefi-2b-turbo/P18.png)

**Visual assessment:** Blue dancer and studio/mirror but duplicated arms/limbs, impossible balance.

### P19 — object interaction

**Exact prompt:** A child's hands carefully folding a bright yellow paper crane on a wooden table, with three sheets of colored origami paper nearby, close-up photography.

2B Turbo total 9.3661s; SHA-256 `81f54d7cce529b2241fede393da8819e878cac1962af6b4f56158e56e11d83b3`. [Original PNG](results/sefi-2b-turbo/P19.png). [1B Base PNG](results/sefi-1b-base/P19.png) (736.02s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P19.png) (38.02s CPU).

![P19 sefi-2b-turbo](results/sefi-2b-turbo/P19.png)

**Visual assessment:** Recognizable yellow paper crane and hands, nearby colored paper; imperfect fingers and extra folds.

### P20 — counting and color

**Exact prompt:** Exactly four blue coffee mugs arranged in a straight row, and exactly one orange mug at the far right, clean white background, each handle visible.

2B Turbo total 9.2921s; SHA-256 `3af9a0eb715a1f4dc7b477f7e63c66d3cbc7edca80934749387b139d97b8dd84`. [Original PNG](results/sefi-2b-turbo/P20.png). [1B Base PNG](results/sefi-1b-base/P20.png) (792.58s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P20.png) (41.46s CPU).

![P20 sefi-2b-turbo](results/sefi-2b-turbo/P20.png)

**Visual assessment:** Three visible blue mugs and partial orange vessel clipped at far right; wrong count and framing.

