# DreamID-V DWPose — D01 verified output

**Status: 1/3 cases complete**, 2 pending. One of the three planned fictional-adult tests completed in the resumed Kaggle interactive dual Tesla T4 session (15,360 MiB each); no other editing model is credited by this result.

| Item | Actual |
|---|---|
| Original fixture / reference | H01.mp4 / woman-b.png (fictional adults) |
| Prepared input | [12 FPS, 2 seconds](input-12fps-2s.mp4) |
| Output | [Original MP4](output.mp4) |
| Output dimensions/duration | 512×512, H.264, 21 frames, 12 FPS, 1.750 s |
| Model | DreamID-V 1.3B DWPose, publisher checkpoint, matching Wan2.1 VAE/T5 |
| Settings | 20 steps, seed 42, requested 832×480, publisher output observed 512×512 |
| Case wall time | 1,375.22 s (22 min 55 s); denoising 17 min 09 s (~51.49 s/step) |
| Precision / placement | Publisher checkpoint; T5 GPU1, DiT/VAE GPU0; length-aware chunked SDPA fallback |
| Command and logs | [Full through-case log](log-through-case.txt) |
| Verification | Decode completed without errors; SHA-256 21eea755f6d15f7fa45f8c4b32502758cb3369576c71ea2b9e7d8163021c1a50 |

The output retains teal sweater, mug, background and the static frontal pose. The face shows subtle changes in sampled frames but no formal identity similarity or motion-quality metric was measured; visual review alone does not establish a strong face-swap winner. The static scenario has limited ability to evaluate motion. Two more distinct tests are outstanding.

[Exact case receipt](receipt.json) · [Original ZIP](ready-dream-D01.zip) · [ZIP SHA-256 receipt](ready-dream-D01.json) · [Pinned inputs and checkpoints](../../public-recovery-2027-01-01/README-RUNBOOK.md).

The complete ZIP passed CRC verification; its SHA-256 and the video and prepared-input hashes matched the independent receipt. D02 was launched after D01; no D02 output is claimed yet.
