"""Pinned Stage-LoRA backbone hook: preserve original bit-refinement math."""
import pathlib,sys
def patch(code):
 old='        next_pt = 0.0\n        for step in range(args.max_infer_steps):\n'
 new='''        next_pt = 0.0
        import os, json
        from grn_exact_checkpoint import ExactGRN
        recovery = ExactGRN(json.loads(os.environ["BENCH_GRN_CASE_JSON"]),device,self)
        start_step,initial_noise,mixed,next_pt,sampled,finished,prefix,rope_caches = recovery.begin(initial_noise,mixed,next_pt,prefix,rope_caches)
        for step in range(start_step,args.max_infer_steps):
            if finished:
                break
'''
 old2='            if is_last_step:\n                break\n        raw_feature = bit_label2raw_feature(sampled, hbq_round=args.hbq_round)'
 new2='''            finished = bool(is_last_step or step+1==args.max_infer_steps)
            recovery.after(step+1,initial_noise,mixed,next_pt,sampled,finished)
            if is_last_step:
                break
        raw_feature = bit_label2raw_feature(sampled, hbq_round=args.hbq_round)'''
 for a,b in ((old,new),(old2,new2)):
  if code.count(a)!=1:raise RuntimeError('GRN publisher hook anchor mismatch')
  code=code.replace(a,b,1)
 compile(code,'backbone.py','exec')
 return code
if __name__=='__main__':
 p=pathlib.Path(sys.argv[1]);p.write_text(patch(p.read_text()))
