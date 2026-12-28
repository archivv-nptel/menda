from pathlib import Path
import json,cv2,hashlib,sys
from PIL import Image,ImageDraw
root=Path('.')
def frame(p,i):
 c=cv2.VideoCapture(str(p));c.set(cv2.CAP_PROP_POS_FRAMES,i);ok,x=c.read();c.release();assert ok
 return Image.fromarray(cv2.cvtColor(x,cv2.COLOR_BGR2RGB))
def fit(a):a.thumbnail((245,245));return a
for j in sorted(Path('results').glob('H*/result.json')):
 r=json.loads(j.read_text())
 if not r.get('success'):continue
 d=j.parent;o=d/'output.mp4';assert hashlib.file_digest(o.open('rb'),'sha256').hexdigest()==r['output_sha256']
 im=Image.new('RGB',(1000,1295),'white');draw=ImageDraw.Draw(im);draw.text((8,5),f"{r['case']}: {r['scenario']} | {r['wall_seconds']:.2f}s end-to-end",fill='black')
 for k,t in enumerate(('SYNTHETIC REFERENCE','TARGET INPUT','MODEL OUTPUT','DIFFERENCE (scaled)')):draw.text((k*250+5,23),t,fill='black')
 for y,i in enumerate([0,6,12,18,23]):
  a=frame(root/r['target'],i);b=frame(o,i)
  from PIL import ImageChops,ImageEnhance
  diff=ImageEnhance.Brightness(ImageChops.difference(a,b)).enhance(4)
  for k,x in enumerate((Image.open(root/r['reference']).convert('RGB'),a,b,diff)):
   im.paste(fit(x),(k*250,40+y*250))
 im.save(d/'comparison.jpg',quality=90)
print('Done')
