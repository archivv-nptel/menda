# January 1 remaining public video benchmark runner

This runner is staged for the already queued clean dual-T4 interactive notebook. **The code has been syntax-checked, not GPU-tested.** No new generated video, audio, timing, or quality result is claimed.

- Exact GRNEdit Stage-LoRA and its publisher's matching HBQ 20260626 + packaged UMT5 resources; preencode conditions in a GPU1 subprocess, then consume those exact conditions in the GPU0 editor. Publisher slow SDPA fallback for T4, 50 refinement iterations.
- DreamID-V DWPose original checkpoint, matching Wan2.1 VAE/T5 only and published pose checkpoints. 20 steps; exact chunked length-aware SDPA fallback and T5 GPU1/DiT GPU0 split. Three synthetic-adult inputs; case D02 head motion must be reviewed, not assumed.
- Kiwi-Edit 5B official instruct-reference Diffusers checkpoint, bundled encoder and VAE. Explicit component placement and tensor transfers. Three reference-based scenarios, 33 frames, 50 steps in a reduced pixel budget.
- Ming last case only if the earlier pinned attempt actually failed. Existing 21 successful hashes are checked, model tensors/staging verified, six synthetic publisher-layer prefill/decode checks then FP32 KDA retry with flash SDP disabled. Preserves exact prompt, seed and model weights. No chunked fallback counted.
- Pin all public assets to revisions; verify publisher SHA-256 when published and file bytes for every file. No tokens/gated model access. The manifest lists upstream files; the code selects only required weights.
- Original sources are pinned existing synthetic inputs in `menda`. Raw case receipts and SHA-verified ZIP files appear under `/kaggle/working/remaining_public_video/ready`; download each off VM promptly. No automatic GitHub credentials are embedded. The Dot publishes only verified new artifacts through its authorized connection.
- Each model runs in a separate subprocess in the same allocated session. Full logs in /tmp plus copies alongside the results. Failed stages retain receipts and continue to next; clear only stage-owned staging. Never claim success from subprocess exit alone.
- Local verification: Python AST/compile of six scripts, exact source patch anchors inspected, nine cases, six public model/dependency manifests and eight actual raw input SHA/FFprobe checks. Native GPU and dependency installation are still unverified until allocation.
