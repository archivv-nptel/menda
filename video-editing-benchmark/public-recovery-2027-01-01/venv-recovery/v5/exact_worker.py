"""Entrypoint for publisher CLI: distinguish durable soft exit from failure."""
import sys,runpy,torch
from kiwi_exact_checkpoint import SoftExit
torch.backends.cuda.enable_flash_sdp(False)
script=sys.argv.pop(1);sys.argv[0]=script
try:runpy.run_path(script,run_name='__main__')
except SoftExit:
 print('SOFT_EXIT_CHECKPOINT_UPLOADED',flush=True)
 sys.exit(75)
