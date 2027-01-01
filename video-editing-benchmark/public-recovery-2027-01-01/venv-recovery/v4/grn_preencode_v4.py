"""Encode exact GRN Stage-LoRA prompts in one separate CUDA:1 process."""
import gc, hashlib, json, sys
from pathlib import Path
import torch
from scripts.official_edit import infer_stage_lora as official
from scripts.official_edit.inference_utils import _load_text_encoder
from grn.official_edit_stage_lora.checkpoint import load_stage_lora_checkpoint
from grn.official_edit_stage_lora.text_conditioning import encode_stage_lora_text_with_edit_context, clean_stage_lora_reprompt
from grn.official_edit_stage_lora.data_utils import extract_single_text
cfg=json.loads(Path(sys.argv[1]).read_text())
root=Path(cfg['base']); meta=root/'prepared_metadata';meta.mkdir(exist_ok=True);cache=root/'text_cache';cache.mkdir(exist_ok=True)
device=torch.device('cuda:1');assert torch.cuda.device_count()==2
torch.cuda.set_device(device);torch.backends.cuda.enable_flash_sdp(False)
cli=official._parse_args(['--checkpoint_path',cfg['checkpoint'],'--weights_dir',cfg['weights'],'--official_meta_root',str(meta),'--vae_path',str(Path(cfg['weights'])/'HBQ_image_video_tokenizer_64dim_M4_20260626.ckpt'),'--t5_path',str(Path(cfg['weights'])/'umt5-xxl'),'--output_dir',cfg['out'],'--use_slow_attn','1'])
checkpoint=load_stage_lora_checkpoint(cli.checkpoint_path,runtime_path=None)
args=official._runtime_args(cli,checkpoint,device);del checkpoint;gc.collect()
# The publisher _t5 constructs parameters on the target device before .to(dtype).
# Allocate in its requested BF16 dtype from the outset; all exact publisher weights
# are then loaded into these same parameters. Restore the caller default before inference.
original_dtype=torch.get_default_dtype()
try:
 torch.set_default_dtype(torch.bfloat16)
 text_encoder=_load_text_encoder(args,device)
finally:
 torch.set_default_dtype(original_dtype)
assert next(text_encoder.model.parameters()).dtype==torch.bfloat16
print('T5_BF16_INITIALIZED',sum(p.numel() for p in text_encoder.model.parameters()),torch.cuda.max_memory_allocated(1),flush=True)
for cid,video,instruction,reprompt in cfg['cases']:
 row={'source_path':str(Path(cfg['inputs'])/video),'begin_frame_id':0,'end_frame_id':81,'fps':16,args.video_caption_type:instruction,'reprompt':reprompt}
 prompt=extract_single_text(row[args.video_caption_type],args.video_caption_type)
 rep=clean_stage_lora_reprompt(row['reprompt']) if args.stage_lora_use_reprompt_text else ''
 key=hashlib.sha256(json.dumps([prompt,rep],ensure_ascii=False).encode()).hexdigest()
 with torch.inference_mode():
  cond=encode_stage_lora_text_with_edit_context(text_encoder,[[prompt]],[[rep]] if args.stage_lora_use_reprompt_text else None,use_reprompt=args.stage_lora_use_reprompt_text,device=device,t5_max_tokens=args.t5_max_tokens)
 backbone=list(cond.backbone);backbone[0]=backbone[0].detach().cpu();backbone[2]=backbone[2].cpu()
 assert torch.isfinite(backbone[0]).all() and torch.isfinite(cond.edit_context).all()
 torch.save({'backbone':tuple(backbone),'edit_context':cond.edit_context.detach().cpu()},cache/(key+'.pt'))
 (meta/(cid+'.jsonl')).write_text(json.dumps(row,ensure_ascii=False)+'\n')
 print('TEXT_CONDITION_VERIFIED',cid,key,'GPU1',torch.cuda.max_memory_allocated(1),flush=True)
