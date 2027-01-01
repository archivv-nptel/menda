# Runtime recovery v4 — 2 January 2027

Actual diagnostics from the checkpointed dual-T4 session (both devices 15,360 MiB), no new output recorded for these two suites:
- Kiwi: all 35 exact assets verified, 50/50 denoising steps in 557 s. VAE native decode OOM allocating 6.33 GiB on GPU1 (1.15 GiB free, 10.39 GiB allocated, 2.90 GiB reserved/unallocated). Stage wall 999.69 s. Original diagnostic ZIP SHA-256 e2010502ccd89c974e3298ccc78e2d3014037b5ef96bbaf30ad4fb46a83099c5, CRC checked.
- GRN: all 6 exact assets verified, text encoder constructor initially creates FP32 parameters on GPU before converting to requested BF16; OOM allocating 160 MiB with only 62.81 MiB free. Stage wall 338.15 s. Original ZIP SHA-256 b877d25c147a4266db5b1e6dced65611fb0f0405f898a8958d514b80e0b0c87f, CRC checked.
- Dream D01 already recovered from GitHub without rerun; live stage began D02.

Targeted compatibility fixes (syntax checked, not yet executed on GPU):
- `kiwi_adapter_v4.py` uses the publisher's existing output_type='latent' path, saves and hashes the exact finished latent, releases the no-longer-needed Qwen encoder and calls the identical VAE decode and conversion. No changes to checkpoint, prompt, seed, frame count, guidance or 50 denoising steps. Latent checkpoint can resume decode if failed; next case reloads the same Qwen weights.
- `grn_preencode_v4.py` uses a temporary BF16 default dtype only during the publisher's text encoder constructor, then restores the default. It loads identical checkpoint tensors and asserts parameter dtype before inference.
- `run_public_video_v4.py` selects the two corrected adapters; it must be used with the other pinned v3/original manifest and helper files. No completed inference is credited on the basis of this candidate patch.

SHA-256:
- `grn_preencode_v4.py`: 8511fa885d7678bb13f89a14515f3af77fd12245cf640c5eee73ba8edf4dedde
- `kiwi_adapter_v4.py`: 200fe48f4a82fa10cfcbbd2f77a872618ac7d9f03c82aef50a3ddbea7468319a
- `run_public_video_v4.py`: e129a45c05ad682061859a96645ec097addc6b40e9e1190db3724cee9d895e63
