# Run after notebook declarations and before remaining run_model calls. All old completed outputs preserved.
repo='SeFi-Image/SeFi-Image-2B-Base'; fn='transformer/diffusion_pytorch_model.safetensors'
with SESSION.get(endpoint(repo,params={'Revision':'master','FilePath':fn}),headers={'Range':'bytes=0-63'},allow_redirects=False,stream=True,timeout=(30,60),auth=NoAuth()) as rr:
    assert rr.status_code==302
    target=urljoin(rr.url,rr.headers['Location'])
    assert urlsplit(target).scheme=='https' and urlsplit(target).hostname=='cdn-lfs-cn-1.modelscope.cn'
with SESSION.get(target,headers={'Range':'bytes=0-63'},allow_redirects=False,stream=True,timeout=(30,60),auth=NoAuth()) as rr:
    assert rr.status_code==206, f'ModelScope CDN HTTP {rr.status_code}'
    assert rr.headers.get('Content-Range')=='bytes 0-63/4353095456'
    sample=next(rr.iter_content(64)); assert len(sample)==64 and int.from_bytes(sample[:8],'little')==18200
    print('Verified official ModelScope CN CDN: HTTP206, valid safetensors header',flush=True)
def direct_get(url,headers=None):
    for _ in range(5):
        u=urlsplit(url)
        if u.scheme!='https' or u.hostname not in ('modelscope.cn','cdn-lfs-cn-1.modelscope.cn') or u.username or u.password or u.port not in (None,443):
            raise RuntimeError('Unapproved delivery host refused before connecting')
        r=SESSION.get(url,headers=headers or {},timeout=(30,120),stream=True,allow_redirects=False,auth=NoAuth())
        if r.is_redirect:
            url=urljoin(url,r.headers['Location']);r.close()
        else:return r
    raise RuntimeError('Too many redirects')
run_model('sefi-2b-base')
run_model('sefi-2b-turbo')
