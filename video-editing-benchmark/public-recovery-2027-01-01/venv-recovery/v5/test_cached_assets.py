"""CPU-only tests of verified mount, shared T5 alias and tamper rejection."""
from pathlib import Path
import tempfile,json,hashlib,types
from cached_assets import install_cache_lookup
def sha(b):return hashlib.sha256(b).hexdigest()
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)/'verified-cache';root.mkdir()
 p=root/'owner--shared'/'t5.bin';p.parent.mkdir();p.write_bytes(b'weights')
 rec={'repo':'owner/shared','revision':'abc','path':'t5.bin','bytes':7,'sha256':sha(b'weights')}
 (root/'receipts.json').write_text(json.dumps([rec]))
 (root/'CACHE_COMPLETE.json').write_text(json.dumps({'complete':True,'files':1,'bytes':7}))
 def manifest():
  return {'owner/target':{'revision':'def','gated':False,'files':[{'path':'model.bin','size':7,'sha256':rec['sha256']}]}}
 runner=types.SimpleNamespace(manifest=manifest)
 install_cache_lookup(runner,[root])
 dest=Path(tmp)/'mount';receipts=[]
 runner.dl('owner/target',lambda p:True,dest,receipts)
 assert (dest/'model.bin').read_bytes()==b'weights' and receipts[0]['cache_verified']
 p.write_bytes(b'tamper!')
 try:runner.dl('owner/target',lambda p:True,Path(tmp)/'bad',[])
 except RuntimeError as e:assert 'SHA-256' in str(e)
 else:raise AssertionError('tamper accepted')
 print('PRIVATE_CACHE_ALIAS_AND_TAMPER_OK')
