# Final four-way SeFi benchmark

## SeFi 2B Base — final dual-T4 benchmark and four-way comparison

20 actual originals, 512×512, 50 steps CFG4, seed42. GPU0 FP32 transformer/latents (2,176,538,624 parameters), GPU1 FP16 encoder (1,720,574,976) and VAE (84,046,115); no replicas. Generation-only median251.027954s, total5023.374551s; synchronized wall including save median251.057333s total5025.143919s, range250.278685–253.205810s. Peaks8853.034/4067.820 MiB; 40 encode, 2000 denoise and 20 decode calls; context1024, positive850 + negative160 nonpadding tokens. Earlier log-only P01 not counted; actual original included once. P20 individual JSON recovered from outer download and matched exact row. All 14 planned model variants complete.

Subjective per-prompt visual preference among four SeFi variants: **2B Base 15/20, 1B Base 3/20, 2B Turbo 2/20, 1B Turbo 0/20**. Single seed matched 512; 1B CPU vs 2B GPU, not a matched-hardware speed ranking. 2B Turbo median wall9.380733s vs Base251.057333s (~26.76× faster); Base much cleaner. Both fail some exact text, counting and anatomy tasks.

[Original GPU rows](results/sefi-2b-base/kaggle-original.jsonl) · [Normalized rows](results/sefi-2b-base/results.jsonl) · [Model](results/sefi-2b-base/model.json) · [Telemetry](results/sefi-2b-base/dual-gpu-telemetry.json) · [Verification](results/sefi-2b-base/verification.json).

### P01 — photorealism

**Exact prompt:** A photorealistic close-up of a red fox standing in fresh snow in a pine forest at sunrise, visible individual fur strands, soft golden rim lighting, natural depth of field.

2B Base 253.2058s total, SHA-256 `aac633def78b6e7af2b11c874d19aff863637613bc3b2d6777a342485a9da213`. [Original PNG](results/sefi-2b-base/P01.png) · [sefi-1b-base](results/sefi-1b-base/P01.png) (781.63s) · [sefi-1b-turbo](results/sefi-1b-turbo/P01.png) (49.51s) · [sefi-2b-turbo](results/sefi-2b-turbo/P01.png) (13.59s)

![P01 sefi-2b-base](results/sefi-2b-base/P01.png)

**Visual assessment:** Coherent detailed fox, snow and warm sunrise; other variants oversharpened, grainy or distorted. **Preference: 2B Base.**

### P02 — counting

**Exact prompt:** Exactly three red apples and exactly two green pears arranged on a plain white table, each fruit fully visible, studio product photography.

2B Base 250.8541s total, SHA-256 `baa79f03a95eb0adcbfc20e3b058f6b577293d3c77b83bafbb78db5b6d04c639`. [Original PNG](results/sefi-2b-base/P02.png) · [sefi-1b-base](results/sefi-1b-base/P02.png) (726.34s) · [sefi-1b-turbo](results/sefi-1b-turbo/P02.png) (55.01s) · [sefi-2b-turbo](results/sefi-2b-turbo/P02.png) (9.12s)

![P02 sefi-2b-base](results/sefi-2b-base/P02.png)

**Visual assessment:** 2B Base three red apples but only one pear. 1B Base has five fruit including two pear forms, mixed color/visibility; both Turbos miscount. **Preference: 1B Base.**

### P03 — spatial relations

**Exact prompt:** On a simple pale gray background, a blue cube is to the left of a yellow sphere, a small red cone is on top of the cube, and a green cylinder is behind the sphere. Clean 3D render.

2B Base 251.4317s total, SHA-256 `cabba37acbb9bef3aa2b6123769fbe616f9718ae5b417510fefc00bfe59714b5`. [Original PNG](results/sefi-2b-base/P03.png) · [sefi-1b-base](results/sefi-1b-base/P03.png) (731.92s) · [sefi-1b-turbo](results/sefi-1b-turbo/P03.png) (42.35s) · [sefi-2b-turbo](results/sefi-2b-turbo/P03.png) (9.28s)

![P03 sefi-2b-base](results/sefi-2b-base/P03.png)

**Visual assessment:** Clean blue cube left, cone on cube, green cylinder behind yellow sphere; 2B Turbo cone wrong, 1B Turbo fragmented. **Preference: 2B Base.**

### P04 — portrait and hands

**Exact prompt:** A natural editorial photograph of an adult woman in a teal sweater sitting at a wooden desk, holding a ceramic mug with both hands, smiling gently, window light, realistic hands and eyes.

2B Base 250.3480s total, SHA-256 `bc5573e9a059244c7f7e084fea4077412fd120221a66d4f7194a3e813f5e40e1`. [Original PNG](results/sefi-2b-base/P04.png) · [sefi-1b-base](results/sefi-1b-base/P04.png) (724.36s) · [sefi-1b-turbo](results/sefi-1b-turbo/P04.png) (38.97s) · [sefi-2b-turbo](results/sefi-2b-turbo/P04.png) (9.59s)

![P04 sefi-2b-base](results/sefi-2b-base/P04.png)

**Visual assessment:** Natural smiling woman with teal sweater and coherent mug in both hands; other variants show face/hand defects. **Preference: 2B Base.**

### P05 — text rendering

**Exact prompt:** A minimalist blue road sign with a white border against a clear sky. The sign reads exactly 'OPEN TODAY' in large white uppercase letters. No other text.

2B Base 251.1752s total, SHA-256 `d44888012cf5a1242aa4b6f2b61aa47d8e7751f46464e53830bba9d106d61aaa`. [Original PNG](results/sefi-2b-base/P05.png) · [sefi-1b-base](results/sefi-1b-base/P05.png) (739.37s) · [sefi-1b-turbo](results/sefi-1b-turbo/P05.png) (43.17s) · [sefi-2b-turbo](results/sefi-2b-turbo/P05.png) (9.78s)

![P05 sefi-2b-base](results/sefi-2b-base/P05.png)

**Visual assessment:** Exact OPEN TODAY in white on blue; 2B Turbo misses D, both 1B unreadable. **Preference: 2B Base.**

### P06 — complex landscape

**Exact prompt:** A cinematic wide view of a small stone lighthouse on a rocky ocean cliff at night, storm clouds, breaking waves, a warm lantern beam cutting through sea mist, dramatic realistic lighting.

2B Base 252.0758s total, SHA-256 `045bad4ec1766d3652b338344f4bc189e462b044ecf98429cf1453a6fe754093`. [Original PNG](results/sefi-2b-base/P06.png) · [sefi-1b-base](results/sefi-1b-base/P06.png) (711.19s) · [sefi-1b-turbo](results/sefi-1b-turbo/P06.png) (46.36s) · [sefi-2b-turbo](results/sefi-2b-turbo/P06.png) (9.76s)

![P06 sefi-2b-base](results/sefi-2b-base/P06.png)

**Visual assessment:** Coherent storm lighthouse, waves and warm beam; 1B Base also beam but less natural, Turbo beam not clear. **Preference: 2B Base.**

### P07 — illustration

**Exact prompt:** A whimsical watercolor illustration of a tiny village inside a giant mushroom forest, two small cottages with warm windows, winding path, soft pastel colors, visible paper texture.

2B Base 250.9423s total, SHA-256 `8ac04fcdfd3c950c101645219d99511784eee2dd6c908bda304e1ffb061a0fc9`. [Original PNG](results/sefi-2b-base/P07.png) · [sefi-1b-base](results/sefi-1b-base/P07.png) (769.86s) · [sefi-1b-turbo](results/sefi-1b-turbo/P07.png) (49.17s) · [sefi-2b-turbo](results/sefi-2b-turbo/P07.png) (9.48s)

![P07 sefi-2b-base](results/sefi-2b-base/P07.png)

**Visual assessment:** 2B Base clean pastel illustration but three cottages and flatter style; 2B Turbo stronger watercolor texture, both fail exact count. **Preference: 2B Turbo.**

### P08 — architecture

**Exact prompt:** A modern minimalist living room with large floor-to-ceiling windows, a cream sofa, a dark walnut coffee table, one olive tree in a terracotta pot, clean architectural photography.

2B Base 250.4233s total, SHA-256 `80a71c72852f013b39336084c2fc0c7e3faddb7b8e488591244d0fb1c5342e4f`. [Original PNG](results/sefi-2b-base/P08.png) · [sefi-1b-base](results/sefi-1b-base/P08.png) (720.29s) · [sefi-1b-turbo](results/sefi-1b-turbo/P08.png) (42.32s) · [sefi-2b-turbo](results/sefi-2b-turbo/P08.png) (9.35s)

![P08 sefi-2b-base](results/sefi-2b-base/P08.png)

**Visual assessment:** 2B Base coherent interior but obscured pot; 1B Base clearly presents dark table, terracotta pot and olive tree; Turbo reflections warped. **Preference: 1B Base.**

### P09 — multisubject action

**Exact prompt:** A yellow bicycle parked beside a blue bench on a quiet city street while a small black dog walks past, a person carrying a red umbrella in the background, rainy afternoon.

2B Base 251.9432s total, SHA-256 `324e39f148159bbe0fd136fa65086c069793271746ad229a7d7d194c7c6e9892`. [Original PNG](results/sefi-2b-base/P09.png) · [sefi-1b-base](results/sefi-1b-base/P09.png) (762.78s) · [sefi-1b-turbo](results/sefi-1b-turbo/P09.png) (48.35s) · [sefi-2b-turbo](results/sefi-2b-turbo/P09.png) (9.24s)

![P09 sefi-2b-base](results/sefi-2b-base/P09.png)

**Visual assessment:** All major yellow bicycle, blue bench, black dog and red umbrella visible; others miss dog or distort. **Preference: 2B Base.**

### P10 — food macro

**Exact prompt:** A detailed overhead food photograph of a bowl of ramen with two halves of a soft-boiled egg, sliced scallions, noodles, shiitake mushrooms and a pair of black chopsticks on the right.

2B Base 252.2010s total, SHA-256 `04d61bd703a269bc93a411d76d4334014a62ec611b7bb15512bfecd39ed06b7b`. [Original PNG](results/sefi-2b-base/P10.png) · [sefi-1b-base](results/sefi-1b-base/P10.png) (828.76s) · [sefi-1b-turbo](results/sefi-1b-turbo/P10.png) (39.66s) · [sefi-2b-turbo](results/sefi-2b-turbo/P10.png) (9.24s)

![P10 sefi-2b-base](results/sefi-2b-base/P10.png)

**Visual assessment:** Two egg halves, scallions, mushrooms, noodles and chopsticks; 1B Base more stylized, both Turbo less coherent. **Preference: 2B Base.**

### P11 — material and light

**Exact prompt:** A clear glass perfume bottle with a silver cap resting on black polished marble, a single pink rose beside it, dramatic side lighting, sharp reflections, premium product photography with no lettering.

2B Base 250.2787s total, SHA-256 `92f49d058c827e1b6b701271e73b5a13525f2a95012d9ef90286391e6e6fcda5`. [Original PNG](results/sefi-2b-base/P11.png) · [sefi-1b-base](results/sefi-1b-base/P11.png) (763.01s) · [sefi-1b-turbo](results/sefi-1b-turbo/P11.png) (43.85s) · [sefi-2b-turbo](results/sefi-2b-turbo/P11.png) (9.27s)

![P11 sefi-2b-base](results/sefi-2b-base/P11.png)

**Visual assessment:** 2B Base good rose/bottle reflection but top appears exposed sprayer; 1B Base clearer silver cap. **Preference: 1B Base.**

### P12 — technical diagram

**Exact prompt:** A clean educational vector diagram of the water cycle, with ocean at bottom, clouds at top, a mountain on the right, blue arrows rising from the ocean and falling from clouds as rain, labels EVAPORATION and PRECIPITATION.

2B Base 251.0617s total, SHA-256 `f49ba8396015ddfb3c795fed45f0b7f9b1dd336ebf1b49b53c9c216024e182e2`. [Original PNG](results/sefi-2b-base/P12.png) · [sefi-1b-base](results/sefi-1b-base/P12.png) (755.43s) · [sefi-1b-turbo](results/sefi-1b-turbo/P12.png) (40.59s) · [sefi-2b-turbo](results/sefi-2b-turbo/P12.png) (9.35s)

![P12 sefi-2b-base](results/sefi-2b-base/P12.png)

**Visual assessment:** All fail scientific labels/arrows; 2B Turbo closer recognizable evaporation word and directional cues; 2B Base pseudo-text and wrong arrow. **Preference: 2B Turbo.**

### P13 — animal anatomy

**Exact prompt:** A sharp wildlife photograph of a kingfisher perched on a thin branch above a river, blue and orange feathers, one small fish in its beak, soft forest background.

2B Base 252.0065s total, SHA-256 `e6f330a391e6c1c3421657f0911d254a439f47a26adb028a7cc1c8c1971611d0`. [Original PNG](results/sefi-2b-base/P13.png) · [sefi-1b-base](results/sefi-1b-base/P13.png) (791.64s) · [sefi-1b-turbo](results/sefi-1b-turbo/P13.png) (37.65s) · [sefi-2b-turbo](results/sefi-2b-turbo/P13.png) (9.48s)

![P13 sefi-2b-base](results/sefi-2b-base/P13.png)

**Visual assessment:** Clear kingfisher holding fish, branch and river; others less coherent. **Preference: 2B Base.**

### P14 — macro nature

**Exact prompt:** An extreme macro photograph of a dew-covered rose petal with a small ladybug near its edge, soft morning light, shallow depth of field.

2B Base 251.0029s total, SHA-256 `d0492ed33fe9215f0099e58eb65d2129fa532e5f473435f6503a01598b74aeea`. [Original PNG](results/sefi-2b-base/P14.png) · [sefi-1b-base](results/sefi-1b-base/P14.png) (797.24s) · [sefi-1b-turbo](results/sefi-1b-turbo/P14.png) (42.46s) · [sefi-2b-turbo](results/sefi-2b-turbo/P14.png) (9.50s)

![P14 sefi-2b-base](results/sefi-2b-base/P14.png)

**Visual assessment:** Dew-covered rose and distinct red/black ladybug; others insect unclear. **Preference: 2B Base.**

### P15 — urban night

**Exact prompt:** A rainy Tokyo alley at night with glowing neon shop signs, reflections in puddles, two pedestrians with umbrellas, documentary street photography.

2B Base 250.5434s total, SHA-256 `034ada3f687b2358dcd444dbbd26bd011707640a75847679dd2144c7a03bd027`. [Original PNG](results/sefi-2b-base/P15.png) · [sefi-1b-base](results/sefi-1b-base/P15.png) (893.20s) · [sefi-1b-turbo](results/sefi-1b-turbo/P15.png) (41.17s) · [sefi-2b-turbo](results/sefi-2b-turbo/P15.png) (9.47s)

![P15 sefi-2b-base](results/sefi-2b-base/P15.png)

**Visual assessment:** Coherent street scene and reflections but one umbrella pedestrian instead of two; 2B Turbo severe mirror artifacts. **Preference: 2B Base.**

### P16 — daylight documentary

**Exact prompt:** A crowded outdoor vegetable market at midday, stalls of fresh tomatoes and leafy greens, people shopping, natural candid reportage composition.

2B Base 250.7812s total, SHA-256 `4a5809622824396ff342b7da62206a95f8a2a6cc4c61f91ee741c7d0a58258bb`. [Original PNG](results/sefi-2b-base/P16.png) · [sefi-1b-base](results/sefi-1b-base/P16.png) (768.42s) · [sefi-1b-turbo](results/sefi-1b-turbo/P16.png) (39.39s) · [sefi-2b-turbo](results/sefi-2b-turbo/P16.png) (9.43s)

![P16 sefi-2b-base](results/sefi-2b-base/P16.png)

**Visual assessment:** Crowded natural market with produce/shoppers; 1B warped faces and 2B Turbo gibberish overlay. **Preference: 2B Base.**

### P17 — portrait expression

**Exact prompt:** A close-up editorial portrait of an elderly man with silver hair and round spectacles, thoughtful expression, soft side lighting, neutral textured backdrop.

2B Base 251.5637s total, SHA-256 `1fa0abaed2d933d5247c8e57077c6e60d2ab833282431195d69b2ab94a50b0da`. [Original PNG](results/sefi-2b-base/P17.png) · [sefi-1b-base](results/sefi-1b-base/P17.png) (729.53s) · [sefi-1b-turbo](results/sefi-1b-turbo/P17.png) (36.68s) · [sefi-2b-turbo](results/sefi-2b-turbo/P17.png) (9.39s)

![P17 sefi-2b-base](results/sefi-2b-base/P17.png)

**Visual assessment:** Natural older man, silver hair and spectacles; edge crops face, others geometric distortions. **Preference: 2B Base.**

### P18 — full-body anatomy

**Exact prompt:** A full-length photograph of a ballet dancer balancing on one foot in an empty dance studio, pale blue dress, arms stretched elegantly, mirror on the left.

2B Base 250.7687s total, SHA-256 `50cffba2c7ee185782d5601a8a20401041222d8675ebe0f261f9ad149c09f359`. [Original PNG](results/sefi-2b-base/P18.png) · [sefi-1b-base](results/sefi-1b-base/P18.png) (724.03s) · [sefi-1b-turbo](results/sefi-1b-turbo/P18.png) (38.23s) · [sefi-2b-turbo](results/sefi-2b-turbo/P18.png) (9.37s)

![P18 sefi-2b-base](results/sefi-2b-base/P18.png)

**Visual assessment:** Coherent full dancer in blue with mirror and arms extended; single-foot balance uncertain, others malformed. **Preference: 2B Base.**

### P19 — object interaction

**Exact prompt:** A child's hands carefully folding a bright yellow paper crane on a wooden table, with three sheets of colored origami paper nearby, close-up photography.

2B Base 251.4839s total, SHA-256 `7ab1c6412d1982c758f0a86d314d4d3c8aa00c9e964a88cd9fda43da8901ffc6`. [Original PNG](results/sefi-2b-base/P19.png) · [sefi-1b-base](results/sefi-1b-base/P19.png) (736.02s) · [sefi-1b-turbo](results/sefi-1b-turbo/P19.png) (38.02s) · [sefi-2b-turbo](results/sefi-2b-turbo/P19.png) (9.37s)

![P19 sefi-2b-base](results/sefi-2b-base/P19.png)

**Visual assessment:** Recognizable yellow paper crane and hands, colored paper visible; other outputs miss crane or distort fingers. **Preference: 2B Base.**

### P20 — counting and color

**Exact prompt:** Exactly four blue coffee mugs arranged in a straight row, and exactly one orange mug at the far right, clean white background, each handle visible.

2B Base 251.0530s total, SHA-256 `df9afa25ba3bdb245e2d787663168c21c866c8c1ec5e6d71099139ccc0518825`. [Original PNG](results/sefi-2b-base/P20.png) · [sefi-1b-base](results/sefi-1b-base/P20.png) (792.58s) · [sefi-1b-turbo](results/sefi-1b-turbo/P20.png) (41.46s) · [sefi-2b-turbo](results/sefi-2b-turbo/P20.png) (9.29s)

![P20 sefi-2b-base](results/sefi-2b-base/P20.png)

**Visual assessment:** Three blue mugs and one orange, neatly framed. Missing fourth blue; all fail count, Base least malformed. **Preference: 2B Base.**

