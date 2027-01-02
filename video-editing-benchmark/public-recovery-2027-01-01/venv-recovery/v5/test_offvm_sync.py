import hashlib,base64,tempfile,pathlib,json
from offvm_sync import GitHubSync
class Response:
    def __init__(self,status,data=None,content=b''):
        self.status_code=status;self._data=data;self.content=content;self.headers={}
    def json(self):return self._data
class Fake:
    def __init__(self):self.headers={};self.files={}
    def request(self,m,url,**kw):
        key=url.split('/contents/',1)[1]
        if m=='GET':
            if key not in self.files:return Response(404)
            b=self.files[key]
            if (kw.get('headers')or{}).get('Accept','').endswith('raw+json'):return Response(200,content=b)
            return Response(200,{'sha':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()})
        elif m=='PUT':
            j=kw['json'];self.files[key]=base64.b64decode(j['content']);return Response(201)
        raise AssertionError(m)
def main():
    fake=Fake();sync=GitHubSync(token='test-only',session=fake)
    with tempfile.TemporaryDirectory() as tmp:
        p=pathlib.Path(tmp)/'in';q=pathlib.Path(tmp)/'out'
        p.write_bytes(b'a'*(9*1024*1024)+b'xyz')
        m=sync.upload('kiwi/K01/latest-state',p);assert len(m['chunks'])==2
        assert sync.restore('kiwi/K01/latest-state',q)==m and p.read_bytes()==q.read_bytes()
        sync.status('kiwi','K01',5,50,'denoising')
        assert sync.get('status/kiwi/K01.json')
        # simulate corruption rather than accepting a false successful result
        bad=m['chunks'][0]['path'];key='video-editing-benchmark/recovery-sync-v5/'+bad
        fake.files[key]=b'bad'
        try:sync.restore('kiwi/K01/latest-state',q)
        except RuntimeError:pass
        else:raise AssertionError('corruption not caught')
    print('OFFVM_MOCK_UPLOAD_RESTORE_HASH_CORRUPTION_OK')
if __name__=='__main__':main()
