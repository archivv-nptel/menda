# Kandinsky 6.0 Lite: observed T4 execution attempts

Checkpoint: `kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers`, revision `8ec017692475fd8e7908d8e75442bba0737649af`. Diffusers commit `0fe91f0368fa636e43701120873fd4270a2e0915`. Kaggle GPU T4 ×2, FP16, same ten original prompts as FastFrames-S, no prompt expansion, no audio/SR.

| Attempt | Configuration | Observed result |
|---|---|---|
| Original sequential offload | 480×864, 121f, 24fps, 50 steps, CFG5 | All components loaded, stopped at 0/50; no completed video. |
| Staged text encoder/video generator | 480×864, same settings | All ten embeddings computed, first clip reached 9/50 after 22m. Draft stopped before first MP4. |
| Staged reduced spatial feasibility | 192×352, 121f, 24fps, 50 steps, CFG5 | V01 reported SUCCESS; V02 last visible 28/50. Session reconnecting when checked; original V01 file/JSONL not yet retrieved. |

## V01 historical observed output log (earlier unretained attempt)

Prompt: Photorealistic red fox trots through fresh snow in a pine forest at sunrise. The camera tracks sideways smoothly, snow sprays under paws, golden light.

Notebook: https://www.kaggle.com/code/rejoankawakaze/kandinsky-6-lite-reduced-t4/edit

Exact relevant observed output:

```
DENOISE V01 50 /50 335.675796089
100%|██████████| 50/50 [05:35<00:00, 6.71s/it] Encoding video chunks: 100%|██████████| 1/1 [00:00<00:00, 2.06it/s]
SUCCESS V01 365.38448185299995 0.8970372139999654 352 192
```

The notebook's record() prints SUCCESS only after FFprobe parses video metadata, SHA-256 is calculated and a JSONL record is written and fsynced. The log is actual positive evidence of notebook completion, but the original MP4 and JSONL have not yet been downloaded or independently hash-verified. No visual-quality score or complete output claim is made.

Recorded generation including text encoding: 365.3845s; MP4 encoding 0.8970s; total 366.2815s. This setting's resolution and frame count differ from FastFrames-S native 832×480 / 81 frames, so it is only a reduced-resolution feasibility result, not a fair native-quality benchmark. The next clip was last observed 28/50. No inferred OOM or quota reason.

Checked at 15:59 IST; draft session reconnecting.

## V01 rerun — independently verified original (16:41 IST)

After the earlier unretained attempt, an interactive reduced-resolution rerun completed and the original MP4 and JSONL were recovered through Quick Save, not batch/version execution. This is a different measured trial from the preceding historical SUCCESS log.

- [Original V01 MP4](kandinsky-6-lite-reduced/V01.mp4)
- [Original timing and FFprobe JSONL](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256: `08417bed1347a16b4bdb9b201666e9d5201712e82e417a15d4d3ee24a8cffe62`; 285,349 bytes.
- FFprobe independently confirmed one H.264 video stream, 352×192, 121 frames / 24 FPS, 5.041667 seconds, silent.
- Generation: 402.992679633s, MP4 encoding: 0.873208967s, combined 403.865888600s. Text encoding 6.7204s; peak GPU0=6492.27MiB and GPU1=9.125MiB after staging.

![Kandinsky original sampled frames](kandinsky-6-lite-reduced/V01-contact.jpg)

Visual comparison: lateral pan and forest/sunrise are recognizable, but fox crops/exits left by 1.5s and is absent at 3 and 4.9s. FastFrames preserves the animal throughout the four sampled frames and has the stronger overall observed prompt adherence. See [per-prompt comparison](COMPARISON.md). No fair speed or native-quality comparison across unequal configurations.

## V02 — independently verified original (16:48 IST)

- [Original V02 MP4](kandinsky-6-lite-reduced/V02.mp4); [cumulative V01–V02 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `55ce0bbf07a1724a0e6f96eec62f54341e537fb117b105629c8cd9a5b2a099fc`, 102,961 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 401.467313476s, file encoding 0.434994551s, combined 401.902308027s. Exact prompt and seed 43 match the FastFrames V02. V01 original and row remain unchanged.
- Teal sweater and two-handed lift of ceramic cup to mouth are clearer than FastFrames, though face is partly cropped and actual sip difficult to verify. Kandinsky preferred visually for observed pair only.

![V02 sampled frames](kandinsky-6-lite-reduced/V02-contact.jpg)

## V03 log-only output and interactive session cancellation (Dec 28, 17:34 IST)

- The reduced 352×192 V03 run emitted SUCCESS with generation 399.782925474 s and MP4 encoding 0.488939027 s (400.271864501 s combined).
- Kaggle Active Events listed the Kandinsky 6 Lite reduced T4 interactive GPU T4 ×2 session as **Cancelled**. This was not a manual cancellation by the benchmark operator; no cause is inferred.
- Latest Quick Save v3 displayed Output Data but no downloadable bundle. V03 MP4 and matching JSONL row/hash were not recovered, so this is log-only evidence and no visual quality is assessed. The cumulative original evidence remains V01 and V02 only.
- FastFrames remains 10 verified outputs; Kandinsky 2 verified originals. Visual winner count 1–1 across the two verified pairs; eight unpaired cases remain N/A. The separate GenFirst GPU interactive notebook was started after the GPU slot became free.

## V03 targeted continuation — independently verified original (18:07 IST)

This is a newly generated original, distinct from the earlier 400.271864501s combined SUCCESS log whose MP4 could not be retrieved.

- [Original V03 MP4](kandinsky-6-lite-reduced/V03.mp4); [cumulative V01–V03 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `905afcc8a1ececa32e1ac98e762bf7e688dea249c9f18f0063e4b58760034ce9`, 127,568 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 375.367978560s, file encoding 0.702594897s, combined 376.070573457s. Exact prompt and seed 44 match FastFrames. Prior two original files and rows are unchanged.
- Heavy crop reveals only two red apples and one pear at times; greater camera motion than FastFrames, but worsens framing and count. FastFrames retains three red apples and one pear, still missing second pear; visual winner FastFrames for observed pair only. Visual score 2–1 across three pairs; seven pending.

![V03 paired frames](kandinsky-6-lite-reduced/V03-contact.jpg)

## V04 targeted continuation — independently verified original (18:14 IST)

- [Original V04 MP4](kandinsky-6-lite-reduced/V04.mp4); [cumulative V01–V04 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `8daf0896e9c0fa80e6936704658f744320b5d07940f863a4457423ff109953c2`, 64,598 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 372.174816328s, file encoding 0.332608568s, combined 372.507424896s. Exact prompt and seed 45 match FastFrames. Prior three originals and rows unchanged.
- Darker waves/dusk scene; lighthouse top cropped, vertical beam appears in later sampled frames, no horizontal sweeping mist beam. FastFrames depicts full lighthouse and clearer crashing waves/geography but no sweep either. Visual winner FastFrames for observed pair only, score 3–1 across four pairs; six pending. 

![V04 paired frames](kandinsky-6-lite-reduced/V04-contact.jpg)

## V05 targeted continuation — independently verified original (18:19 IST)

- [Original V05 MP4](kandinsky-6-lite-reduced/V05.mp4); [cumulative V01–V05 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `c0d11dcc6348c20924e66fdbfd3e741607dcfeda0046db9ed136e65b80938f84`, 217,418 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 370.584850052s, file encoding 0.539364394s, combined 371.124214446s. Exact prompt and seed 46 match FastFrames. Prior four originals and rows unchanged.
- Water pours directly into soil from a black rounded can; blue pot and pastel scene recognizable, orange robot partially cropped. FastFrames has better full robot framing/detail but visibly increasing soil spills outside pot. Kandinsky preferred in observed pair for coherent interaction. Visual score FastFrames 3–2 after five pairs; five pending.

![V05 paired frames](kandinsky-6-lite-reduced/V05-contact.jpg)

## V06 targeted continuation — independently verified original (18:26 IST)

- [Original V06 MP4](kandinsky-6-lite-reduced/V06.mp4); [cumulative V01–V06 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `9bd85fbbdbf98cabfc73c7df872f681dee776dac9211a811db64b1719a2b3ac4`, 209,315 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 370.052123314s, file encoding 0.528547207s, combined 370.580670521s. Exact prompt and seed 47 match FastFrames. Prior five originals and rows unchanged.
- Cropped side cars/morphing windows and only partial violet sky and roof; FastFrames clearer full silver train and wide stable composition, though entering direction is ambiguous. FastFrames preferred visually for observed pair. Visual score 4–2 after six pairs; four pending.

![V06 paired frames](kandinsky-6-lite-reduced/V06-contact.jpg)

## V07 targeted continuation — independently verified original (18:32 IST)

- [Original V07 MP4](kandinsky-6-lite-reduced/V07.mp4); [cumulative V01–V07 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `b5e20960966ccd69e331e3c082792da9da45bf7844617e756f9c65dcd741fe9a`, 80,161 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 370.171283841s, file encoding 0.389548377s, combined 370.560832218s. Exact prompt and seed 48 match FastFrames. Prior six originals and rows unchanged.
- Extreme close copper crop; green background and warm reflection visible, but kettle spout and lid mostly offscreen and dolly insufficient. FastFrames clearer full polished kettle, emerald silk folds and stable reflection despite non-monotonic camera motion. FastFrames preferred in observed pair. Visual score 5–2 after seven pairs; three pending.

![V07 paired frames](kandinsky-6-lite-reduced/V07-contact.jpg)

## V08 targeted continuation — independently verified original (18:39 IST)

- [Original V08 MP4](kandinsky-6-lite-reduced/V08.mp4); [cumulative V01–V08 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `93f526e9a85c886048b8e3b10f33fb9adf2b9eb1f4e3c58157ff80bb7c1728e1`, 143,274 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 370.592283907s, file encoding 0.491254389s, combined 371.083538296s. Exact prompt and seed 49 match FastFrames. Prior seven originals and rows unchanged.
- Kandinsky shows more pronounced bow motion, but live-action-looking cropped male player and cape-like cloth do not match clean anime/scarf. FastFrames preserves anime style, rooftop sunset and character/instrument consistency; modest bow movement and imperfect hands. FastFrames wins observed pair. Visual score 6–2 after eight pairs; two pending.

![V08 paired frames](kandinsky-6-lite-reduced/V08-contact.jpg)

## V09 targeted continuation — independently verified original (18:45 IST)

- [Original V09 MP4](kandinsky-6-lite-reduced/V09.mp4); [cumulative V01–V09 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `d578ae7cbac5e9bbf91c2289fb4b7dd9d1528967ee8c2c628e65706cfc7053a1`, 68,884 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 369.830177622s, file encoding 0.253443806s, combined 370.083621428s. Exact prompt and seed 50 match FastFrames. Prior eight originals and rows unchanged.
- Largely static-looking live-action aerial town with no identifiable sailboat, water or lighthouse and wrong pixel style. FastFrames shows an animated colorful seaside, lighthouse, water and one moving boat, but fails sailboat type and crisp pixel style. FastFrames wins observed pair. Visual score 7–2 after nine pairs; V10 pending.

![V09 paired frames](kandinsky-6-lite-reduced/V09-contact.jpg)

## V10 targeted continuation — final independently verified original (18:51 IST)

- [Original V10 MP4](kandinsky-6-lite-reduced/V10.mp4); [cumulative V01–V10 evidence](kandinsky-6-lite-reduced/kandinsky-6-lite-reduced.jsonl)
- SHA-256 `a7bf1688473fc041d36d0e7e71757b998a6c6e3c67c623a3feedf230e9c0bdd3`, 123,363 bytes; silent H.264, 352×192, 121 frames / 24 FPS, 5.041667 seconds.
- Generation 370.272071396s, file encoding 0.440679868s, combined 370.712751264s. Exact prompt and seed 51 match FastFrames. Prior nine originals and rows unchanged.
- One coherent jellyfish and visible upward tilt. The jellyfish crops at end, tentacle framing partial. FastFrames vivid detail but duplicate ring/second bell artifact and largely static frame. Kandinsky wins observed pair; final subjective visual score FastFrames 7–3 Kandinsky.

![V10 paired sampled frames](kandinsky-6-lite-reduced/V10-contact.jpg)

## Final completion

All ten reduced Kandinsky originals and ten FastFrames originals are recovered and independently verified. Earlier inaccessible V01/V03 logs are historical, excluded from final totals. The original native-resolution Kandinsky attempts remained incomplete; the final results represent reduced resolution only. See [complete comparison](COMPARISON.md) for all actual outputs, exact prompts, timings, visual judgements, and the unequal-resolution caveat.
