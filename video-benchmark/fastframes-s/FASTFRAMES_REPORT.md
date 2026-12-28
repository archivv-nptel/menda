# FastFrames-S — actual Kaggle checkpoint

10/10 5.0625-second silent MP4s, 832×480, 81 frames at 16 fps. Exact official model and matching publisher architecture; T4-compatible FP16 and automatic SDPA, CPU BF16 T5 prompt encoding. GPU0 denoising/refiner; GPU1 decoding. Timings include prompt encoding but not cold load or MP4 encoding.

| Metric | Observed |
|---|---:|
| Median end-to-end generation | 141.682s |
| Median CPU prompt encoding | 105.157s |
| Median GPU rollout + decode and transfer | 36.567s |
| Total generation (10) | 1420.154s |
| Peak GPU0 | 10273.65 MiB |
| Peak GPU1 | 1903.05 MiB |

Manual visual inspection uses frames sampled at 0.0, 1.5, 3.0 and 4.9s, not calibrated third-party motion/quality ratings. Full original clips included.

## V01 — Partial
Photorealistic red fox trots through fresh snow in a pine forest at sunrise. The camera tracks sideways smoothly, snow sprays under paws, golden light.
[Original clip](V01.mp4). Seed 42; total generation 141.207s, CPU text encoding 103.669s, file encoding 2.872s.
Fox identity and snow preserved, convincing forward run. Camera approaches head-on rather than smooth side tracking; exact paw/snow spray not fully confirmed.
SHA-256: `59eda9485bcceb7a2f062789eabb740aabff06931b88e503a410c2b0bfe67d7f`

## V02 — Major
A woman in a teal sweater lifts a ceramic mug from a wooden table with both hands, takes a small sip, and smiles. Warm window light, locked camera.
[Original clip](V02.mp4). Seed 43; total generation 139.291s, CPU text encoding 104.851s, file encoding 1.870s.
Mug stays coherent in two hands and moves up/down. Sweater beige rather than teal; face mostly cropped; actual sip not clearly shown.
SHA-256: `0de3fafb81aee2ccd8c18079ba6deaa0a74bcb5c6268f6bb09ce84549bacecc8`

## V03 — Major
Exactly three red apples and two green pears on a white tabletop. A slow circular camera orbit reveals all five fruits without changing their number or colors.
[Original clip](V03.mp4). Seed 44; total generation 140.791s, CPU text encoding 104.091s, file encoding 1.726s.
Three red apples and only one clearly visible green pear. Count remains stable but incorrect; apparent shallow shift/zoom, not clear circular orbit.
SHA-256: `08a2df251fa610ee9fbd66a4ea221c94da166c936fbcba32d6118d40bf7f40bc`

## V04 — Partial
A stone lighthouse on a rocky coast at dusk. Waves crash against rocks while a bright beam sweeps across sea mist. Cinematic wide shot.
[Original clip](V04.mp4). Seed 45; total generation 141.502s, CPU text encoding 105.077s, file encoding 1.911s.
Consistent lighthouse and rocky coast, strong crashing wave motion; lighthouse glows but no visible sweeping beam across mist.
SHA-256: `c985d8c0d3b9b3d4e36fec1bffa55e47633139222301a0a0ee9b1be876843832`

## V05 — Strong/partial
An orange clay robot waters a green plant in a blue flowerpot. Water visibly pours from its watering can into soil. Pastel miniature studio, fixed camera.
[Original clip](V05.mp4). Seed 46; total generation 144.175s, CPU text encoding 107.656s, file encoding 1.763s.
Orange robot, green plant, blue pot; clear alternating watering stream into/near pot. Soil spills outside pot during motion, slight physical artifact.
SHA-256: `de0ed3ee5212423e82f8593509b27d03e59c5b7498c830dc92bc2dac63bc7928`

## V06 — Partial
A sleek silver futuristic train moves left to right into a station beneath a curved glass roof and violet sky. Small travelers wait safely on the platform. Wide shot.
[Original clip](V06.mp4). Seed 47; total generation 143.873s, CPU text encoding 107.361s, file encoding 1.626s.
Silver train, curved station roof, violet/pink sky, passengers; train moves toward right/depth away from foreground, not clearly entering station; stable scale.
SHA-256: `f568149661291db1641a39eae7b3b9b656f3a9bc0c990077bbbf3702ebe9e5a1`

## V07 — Partial
A polished copper kettle on emerald silk with warm directional light. The camera slowly dollies toward the kettle, reflections and folds remain physically coherent.
[Original clip](V07.mp4). Seed 48; total generation 143.258s, CPU text encoding 106.693s, file encoding 1.814s.
Copper kettle and emerald cloth, strong material reflections; framing gently shifts, not a definite consistent dolly forward.
SHA-256: `766f141199bc8d369075a579595eb5bff71495548cc6e046ae1906e36616769f`

## V08 — Strong
A young adult violinist on a rooftop at sunset, playing a violin while a red scarf blows in the wind. Original clean anime-style animation with smooth bow motion.
[Original clip](V08.mp4). Seed 49; total generation 142.771s, CPU text encoding 106.202s, file encoding 1.812s.
Coherent anime violinist, red scarf and sunset rooftop maintained; bow and hands move slightly across violin.
SHA-256: `334760a28915dbecbdd82204c4df658570d32e9c191b2fbb0a6e2c7d78c36487`

## V09 — Major
A small sailboat moves past colorful seaside houses and a lighthouse at twilight. Crisp limited-palette pixel-art animation, camera static.
[Original clip](V09.mp4). Seed 50; total generation 141.422s, CPU text encoding 104.788s, file encoding 2.032s.
Colorful seaside houses and lighthouse, boat moves right; boat looks like a motorboat/cabin boat not a sailboat. Pixel aesthetic mixed with smooth 3D-like surfaces.
SHA-256: `a22b515472adbd058dcd8e962f51f70292ac25bcaf89a84c3a07f26f46b8e9bc`

## V10 — Partial
A giant luminous translucent blue jellyfish floats slowly above a small desert town at twilight. Stars and warm house windows; camera gently tilts upward.
[Original clip](V10.mp4). Seed 51; total generation 141.863s, CPU text encoding 105.237s, file encoding 1.935s.
Glowing blue jellyfish, stars and warm town windows; tentacles shift, but oversized repeated ring/body-like shape enters frame and top crops; camera tilt not definitive.
SHA-256: `773ebca980349c14140c0c77f71f142178fa01c6eb36947bf7ab1100032aac4b`
