"""Bounded-query exact SDPA for GRN's publisher slow-attention path.

Every query still attends to all original keys, values and mask entries.
Chunks do not change scale, dropout (inference zero), dtype, or sequence length.
"""
import torch
from torch.nn.functional import scaled_dot_product_attention
from torch.nn.attention import SDPBackend, sdpa_kernel

def bounded_slow_attn(query,key,value,*,scale=None,attn_mask=None,dropout_p=0.0):
    if dropout_p != 0: raise ValueError("inference only: dropout must be zero")
    n=query.shape[-2]
    if attn_mask is not None and not torch.is_tensor(attn_mask):
        raise TypeError("expected dense publisher attention mask")
    if attn_mask is not None and attn_mask.ndim>=2 and attn_mask.shape[-2] not in (1,n):
        raise ValueError("unexpected query dimension in attention mask")
    # At most ~128 MiB of FP32 score entries per query chunk; MATH may hold
    # additional softmax temporaries. Clamp to 128 queries for a 15GB T4.
    rows=max(1,query.shape[0]*query.shape[1]*key.shape[-2])
    chunk=max(1,min(128, (128*1024*1024)//(4*rows)))
    out=[]
    with sdpa_kernel(SDPBackend.MATH):
        for start in range(0,n,chunk):
            stop=min(start+chunk,n)
            mask=attn_mask
            if mask is not None and mask.ndim>=2 and mask.shape[-2]!=1:
                mask=mask[...,start:stop,:]
            out.append(scaled_dot_product_attention(query[...,start:stop,:],key,value,
                       attn_mask=mask,dropout_p=0.0,scale=scale))
    return torch.cat(out,dim=-2)

def patch_basic(text):
    old="from torch.nn.functional import scaled_dot_product_attention as slow_attn    # q, k, v: BHLc"
    new="from grn_bounded_sdpa import bounded_slow_attn as slow_attn"
    if text.count(old)!=1: raise RuntimeError("GRN slow-attention anchor mismatch")
    result=text.replace(old,new,1)
    compile(result,"basic.py","exec")
    return result

def selftest(device="cpu"):
    torch.manual_seed(1234)
    results=[]
    for dtype in (torch.float32,torch.bfloat16):
        q=torch.randn(1,2,173,8,device=device,dtype=dtype)
        k=torch.randn(1,2,173,8,device=device,dtype=dtype)
        v=torch.randn_like(k)
        mask=torch.zeros((1,1,173,173),dtype=torch.bool,device=device)
        mask[...,:91,:91]=True
        mask[...,91:,91:]=True
        for m in (None,mask,torch.where(mask,0.0,float("-inf"))):
            with sdpa_kernel(SDPBackend.MATH):
                ref=scaled_dot_product_attention(q,k,v,attn_mask=m,dropout_p=0,scale=0.3)
            actual=bounded_slow_attn(q,k,v,attn_mask=m,dropout_p=0,scale=0.3)
            error=float((ref.float()-actual.float()).abs().max())
            assert torch.allclose(ref,actual,rtol=0.005,atol=0.005),(device,dtype,error)
            results.append(error)
    return {"device":device,"cases":len(results),"max_abs":max(results)}
if __name__=="__main__":
    import json,sys
    print(json.dumps(selftest(sys.argv[1] if len(sys.argv)>1 else "cpu")))
