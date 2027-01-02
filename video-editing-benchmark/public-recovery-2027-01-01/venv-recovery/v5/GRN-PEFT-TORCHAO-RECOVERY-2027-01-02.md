# GRNEdit G01 dependency recovery, 2 January 2027

First V5 controller exit 1 after 263.8 s. All six cached official assets verified. T5 BF16 initialized (5,680,910,336 parameters, 11,361,820,672 bytes); exact G01 text condition SHA 2798d8278a6178b76720aaeb4f66936a1a19b3a7e5cee611858e30705bb884b2, physical GPU1 allocated 11,626,201,600 bytes. Thus earlier FP32 initialization OOM is fixed. Failure occurred at PEFT 0.19.1 standard LoRA injection before editing.

```
ImportError: Found an incompatible version of torchao. Found version 0.10.0, but only versions above 0.16.0 are supported
```

[Original immutable first failure log](../../../recovery-sync-v5/objects/d2/d2bc873fe90bf5638a565db5a829e874bc1396444ee6632b1df9889a0af884dd) SHA d2bc873fe90bf5638a565db5a829e874bc1396444ee6632b1df9889a0af884dd, 30,461 bytes.

Fix installed `torchao==0.16.0` with `--no-deps --only-binary=:all:` **only in GRN's isolated venv**. Preserved publisher pinned PEFT 0.19.1, PyTorch 2.11.0+cu130, model checkpoint, prompts, seed and 50-step limit. No global environment change. Standard dense LoRA injection and forward smoke-test passed (exit 0):

```
GRN_DEPENDENCY_SMOKE 0 0 DENSE_LORA_OK 2.11.0+cu130 0.16.0 0.19.1
```

TorchAO warned its optional C++ extension was skipped because of Torch version; standard dense path tested successfully, no quantized path asserted. Restored only publisher files patched by V5 (`scripts/official_edit/infer_stage_lora.py` and `grn/official_edit_stage_lora/backbone.py`) to pinned source 25835faed7d7a94477b70a01d1c873e2abd10999, then launched single G01 retry in same interactive GPU T4×2 session. Runtime inference still to verify; **no new clip credited**.

For a fresh VM, install the same binary torchao pin in the GRN venv after publisher PEFT deps and verify the dense smoke test before retrying. Keep original V5 SHA-pinned runner unchanged until validated on real model.
