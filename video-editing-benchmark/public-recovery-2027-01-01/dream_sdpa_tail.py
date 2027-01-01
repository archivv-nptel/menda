# T4 compatibility adapter: exact length-aware attention, chunked queries only, no FlashAttention.
# No model weights or prompt/sampling changes. Causal mask uses bottom-right alignment.
def _t4_reference_attention(q,k,v,q_lens=None,k_lens=None,dropout_p=0.,softmax_scale=None,q_scale=None,causal=False,window_size=(-1,-1),deterministic=False,dtype=torch.bfloat16,version=None,fa_version=None):
    import torch.nn.functional as F
    if dropout_p != 0.:
        raise NotImplementedError("Inference fallback requires zero dropout")
    b,lq,nh,d=q.shape
    assert k.shape[0]==v.shape[0]==b and nh % k.shape[2]==0 and k.shape[2]==v.shape[2]
    out=torch.zeros_like(q)
    for i in range(b):
        tq=int(q_lens[i]) if q_lens is not None else lq
        tk=int(k_lens[i]) if k_lens is not None else k.shape[1]
        assert 0<tq<=lq and 0<tk<=k.shape[1]
        kk=k[i,:tk].transpose(0,1).unsqueeze(0).float()
        vv=v[i,:tk].transpose(0,1).unsqueeze(0).float()
        if nh!=kk.shape[1]:
            r=nh//kk.shape[1];kk=kk.repeat_interleave(r,dim=1);vv=vv.repeat_interleave(r,dim=1)
        for a in range(0,tq,256):
            z=min(a+256,tq)
            qq=q[i,a:z].transpose(0,1).unsqueeze(0).float()
            if q_scale is not None:qq=qq*q_scale
            mask=None
            if causal or window_size!=(-1,-1):
                ii=torch.arange(a,z,device=q.device)[:,None]+tk-tq
                jj=torch.arange(tk,device=q.device)[None,:]
                mask=torch.ones((z-a,tk),dtype=torch.bool,device=q.device)
                if causal:mask&=jj<=ii
                if window_size[0]>=0:mask&=jj>=ii-window_size[0]
                if window_size[1]>=0:mask&=jj<=ii+window_size[1]
            with torch.autocast(device_type='cuda',enabled=False):
                val=F.scaled_dot_product_attention(qq,kk,vv,attn_mask=mask,dropout_p=0.,scale=softmax_scale)
            assert torch.isfinite(val).all()
            out[i,a:z]=val.squeeze(0).transpose(0,1).to(out.dtype)
    return out
flash_attention=_t4_reference_attention
attention=_t4_reference_attention
