"""Guarded patch for exact pre-encoded common prompt and native UniPC resume."""
import pathlib,sys
def patch(code):
 a=code.index('        self.text_encoder = T5EncoderModel(')
 b=code.index('\n        self.vae_stride',a)
 code=code[:a]+'        self.text_encoder = None  # common publisher prompt encoded in separate subprocess'+code[b:]
 a=code.index('        if not self.t5_cpu:\n')
 b=code.index('        y_i_v = latents_ref_video',a)
 code=code[:a]+'''        import hashlib
        from pathlib import Path
        embedding = Path(os.environ["BENCH_DREAM_CONTEXT"])
        if hashlib.sha256(embedding.read_bytes()).hexdigest()!=os.environ["BENCH_DREAM_CONTEXT_SHA256"]:
            raise RuntimeError("Dream context SHA mismatch")
        enc = torch.load(embedding,map_location="cpu",weights_only=True)
        if enc["prompt"]!=input_prompt:
            raise RuntimeError("Dream prompt mismatch")
        context = [t.to(self.device) for t in enc["context"]]

'''+code[b:]
 old='            latents = noise\n\n            for _, t in enumerate(tqdm(timesteps)):\n'
 new='''            latents = noise
            from dream_exact_checkpoint import ExactDream
            import json
            recovery = ExactDream(json.loads(os.environ["BENCH_DREAM_CASE_JSON"]),self.device,sample_scheduler,seed_g)
            start_step,latents,arg_tiv,arg_tv = recovery.begin(latents,arg_tiv,arg_tv)
            for step_idx, t in enumerate(timesteps):
                if step_idx < start_step:
                    continue
'''
 old2='                latents = [temp_x0.squeeze(0)]\n';new2=old2+'                recovery.after(step_idx+1,latents,arg_tiv,arg_tv)\n'
 for a,b in ((old,new),(old2,new2)):
  if code.count(a)!=1:raise RuntimeError('Dream publisher hook anchor mismatch')
  code=code.replace(a,b,1)
 compile(code,'wan_swapface.py','exec')
 return code
if __name__=='__main__':
 p=pathlib.Path(sys.argv[1]);p.write_text(patch(p.read_text()))
