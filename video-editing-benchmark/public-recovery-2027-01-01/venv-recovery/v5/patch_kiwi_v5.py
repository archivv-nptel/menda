"""Guarded source rewrite, preserving Euler arithmetic and all inputs/settings."""
import pathlib,hashlib,sys
def patch(code):
    old='        # --- 9. Denoising loop ---\n        for step_idx, timestep_val in enumerate(progress_bar(timesteps)):\n'
    new='''        # --- 9. Denoising loop (exact restart state) ---
        from kiwi_exact_checkpoint import ExactKiwi
        import json, os
        ckpt = ExactKiwi(json.loads(os.environ["BENCH_KIWI_CASE_JSON"]),device)
        start_step,latents,context,vae_source_input,vae_ref_image = ckpt.begin(latents,context,vae_source_input,vae_ref_image,sigmas,timesteps)
        for step_idx, timestep_val in enumerate(progress_bar(timesteps)):
            if step_idx < start_step:
                continue
'''
    old2='            latents = self._scheduler_step(noise_pred, sigmas, step_idx, latents)\n'
    new2=old2+'            ckpt.after(step_idx+1,latents,context,vae_source_input,vae_ref_image,sigmas,timesteps)\n'
    for a,b in ((old,new),(old2,new2)):
        if code.count(a)!=1:raise ValueError('publisher checkpoint hook anchor mismatch')
        code=code.replace(a,b,1)
    compile(code,'pipeline_kiwi_edit.py','exec');return code
if __name__=='__main__':
    p=pathlib.Path(sys.argv[1]);data=p.read_text();p.write_text(patch(data))
