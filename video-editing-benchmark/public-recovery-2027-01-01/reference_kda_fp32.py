"""Fallback scoped to KDA math only. Preserve BF16 model weights and exact case."""
import torch
from fla.modules.l2norm import l2norm_fwd
from fla.ops.kda.naive import naive_recurrent_kda
from fla.ops.kda.gate import naive_kda_gate,naive_kda_lowerbound_gate

def finite(x,n):
 if x is not None and not torch.isfinite(x).all():
  raise FloatingPointError(f'FIRST_NONFINITE FP32_KDA {n} {x.device} {x.dtype} {tuple(x.shape)}')
 return x
def reference_kda(q,k,v,g,beta,scale=None,initial_state=None,output_final_state=False,use_qk_l2norm_in_kernel=False,use_gate_in_kernel=False,cu_seqlens=None,safe_gate=False,lower_bound=None,A_log=None,dt_bias=None,**kwargs):
 assert cu_seqlens is None and not kwargs
 assert q.device==k.device==v.device==g.device==beta.device
 out_dtype=q.dtype
 with torch.cuda.device(q.device),torch.autocast('cuda',enabled=False):
  q,k,v,g,beta=[finite(x.float(),n) for x,n in zip((q,k,v,g,beta),('q','k','v','g','beta'))]
  if initial_state is not None:initial_state=finite(initial_state.float(),'initial state')
  if use_qk_l2norm_in_kernel:
   q=finite(l2norm_fwd(q.contiguous())[0],'normalized q');k=finite(l2norm_fwd(k.contiguous())[0],'normalized k')
  if use_gate_in_kernel:
   A_log=A_log.float() if A_log is not None else None
   dt_bias=dt_bias.float() if dt_bias is not None else None
   g=naive_kda_gate(g,A_log,dt_bias) if lower_bound is None else naive_kda_lowerbound_gate(g,A_log,dt_bias,lower_bound=lower_bound)
   finite(g,'gate')
  y,state=naive_recurrent_kda(q,k,v,g,beta,scale=scale,initial_state=initial_state,output_final_state=output_final_state)
  return finite(y.to(out_dtype),'recurrent output'),finite(state,'recurrent state')
