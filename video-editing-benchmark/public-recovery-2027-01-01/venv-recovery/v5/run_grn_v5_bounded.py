"""V5 GRN-only compatibility launcher. Preserve original runner and settings."""
import subprocess, pathlib, sys, hashlib, json
import run_public_video_v5 as runner
from grn_bounded_sdpa import patch_basic

_original_fetch=runner.fetch_code
_original_venv=runner.venv
def fetch(stage,base):
    src=_original_fetch(stage,base)
    if stage=="grn":
        # Only previously modified tracked publisher sources, never assets or outputs.
        subprocess.run(["git","-C",str(src),"restore","--source=HEAD","--",
                        "scripts/official_edit/infer_stage_lora.py",
                        "grn/official_edit_stage_lora/backbone.py",
                        "grn/official_t2iv_edit/basic.py"],check=True)
        basic=src/"grn/official_t2iv_edit/basic.py"
        basic.write_text(patch_basic(basic.read_text()))
        print("GRN_BOUNDED_ATTN_READY",hashlib.sha256(basic.read_bytes()).hexdigest(),flush=True)
    return src
def venv(base,packages):
    exe=_original_venv(base,packages)
    if base.parent.name=="grn":
        probe=subprocess.run([str(exe),"-c","from importlib.metadata import version; print(version('torchao'))"],capture_output=True,text=True)
        version=probe.stdout.strip() if probe.returncode==0 else ""
        if version!="0.16.0":
            subprocess.run([str(exe),"-m","pip","install","--no-deps","--only-binary=:all:","torchao==0.16.0"],check=True,timeout=180)
        marker=exe.parent.parent/"grn-bounded-compat.ok"
        key="f71f24c6d3be5c6d96469411b034a03cc562b0c482473f2c0ca9045219070d0f"
        if not marker.exists() or marker.read_text()!=key:
            smoke='import torch,torchao,peft; from peft.import_utils import is_torchao_available; assert is_torchao_available(); from torch import nn; from peft import LoraConfig,inject_adapter_in_model; m=inject_adapter_in_model(LoraConfig(r=2,lora_alpha=2,target_modules=["0"]),nn.Sequential(nn.Linear(8,8))); assert m(torch.ones(1,8)).shape==(1,8); print("DENSE_LORA_OK",torch.__version__,torchao.__version__,peft.__version__)'
            subprocess.run([str(exe),"-c",smoke],check=True,timeout=120)
            h=pathlib.Path(__file__).with_name("grn_bounded_sdpa.py")
            assert hashlib.sha256(h.read_bytes()).hexdigest()==key
            for dev in ("cpu","cuda:0"):
                subprocess.run([str(exe),str(h),dev],check=True,timeout=120)
            marker.write_text(key)
    return exe

if __name__=="__main__":
    if "--stage" not in sys.argv or sys.argv[sys.argv.index("--stage")+1]!="grn":
        raise RuntimeError("GRN-only launcher")
    runner.fetch_code=fetch
    runner.venv=venv
    runner.main()
