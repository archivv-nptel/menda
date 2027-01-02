"""Separate exact DreamID-V text-encoder subprocess (one prompt for both cases)."""
import os,sys,pathlib,hashlib,torch
from dreamidv_wan.configs import WAN_CONFIGS
from dreamidv_wan.modules.t5 import T5EncoderModel
from offvm_sync import GitHubSync
def main():
 checkpoint_dir=pathlib.Path(sys.argv[1]);output=pathlib.Path(sys.argv[2])
 device=torch.device('cuda:0');assert torch.cuda.device_count()==1
 cfg=WAN_CONFIGS['swapface']
 enc=T5EncoderModel(text_len=cfg.text_len,dtype=cfg.t5_dtype,device=torch.device('cpu'),checkpoint_path=os.path.join(checkpoint_dir,cfg.t5_checkpoint),tokenizer_path=os.path.join(checkpoint_dir,cfg.t5_tokenizer),shard_fn=None)
 enc.model.to(device)
 with torch.no_grad():context=enc(['chang face'],device)
 output.parent.mkdir(parents=True,exist_ok=True)
 t=output.with_suffix('.tmp');torch.save({'prompt':'chang face','context':[x.detach().cpu() for x in context]},t);os.replace(t,output)
 r=GitHubSync().upload('dream/shared-context',output)
 print('DREAM_EXACT_CONTEXT_UPLOADED',r['sha256'],flush=True)
if __name__=='__main__':main()
