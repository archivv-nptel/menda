# Video recovery v3 — exact underlying failures

V2 successfully bypassed ensurepip. GRN: sentencepiece 0.2.0 unavailable as a working Python 3.13 wheel, build failed; Dream: no wheel for mediapipe 0.10.5; Kiwi: all 35 assets verified, 6 pipeline components loaded, both T4s used (9,659/8,751 MiB observed), but torchvision 0.26 removed read_video, so first source failed before generation. Actual 0/3 each. [Full 12-entry diagnostic ZIP](video-stage-diagnostic-v2.zip), SHA256 63702f9d6f3a441e203367d497b2882d928efa1dd117394e178e91f75d35341f.

Observed actual runtime Python 3.13.16, Torch 2.11.0+cu130, torchvision 0.26.0+cu130, NumPy 2.1.3, sentencepiece 0.2.2, free temporary volume 2,471 GiB. V3 uses installed sentencepiece 0.2.2 for GRN, removes unused MediaPipe from the verified DWPose-specific source path (fails closed on detected imports), uses supported NumPy 2.1+ and decord for Dream. Kiwi replaces only removed torchvision.io.read_video with direct PyAV RGB24 decode preserving first 33 frame order, exact publisher LANCZOS resize, and all model weights, prompt, seed42, 50 steps, fps15; prints input frame hashes before model load. V3 preserves stage weights for targeted retries and makes per-case verified bundles visible in top-level output directory. Syntax verified; no new inference or quality claimed.

- [Runner](run_public_video_v3.py) SHA256 d364f126885299a95ff12e52127b81fecd9deaa74e915916d842161b12bac500.
- [Kiwi adapter](kiwi_adapter_v3.py) SHA256 d323395c592e1b899215df4aa30fafd97ed83f6759cc000763313523f3feea7f.
