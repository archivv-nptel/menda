from pathlib import Path
from PIL import Image,ImageDraw
import json,cv2,hashlib,zipfile,statistics
root=Path('.')
rows=[]
def read_frame(p,i):
 if p.is_dir():
  f=sorted(p.glob('*.jpg'))[i]; return Image.open(f).convert('RGB')
 cap=cv2.VideoCapture(str(p));cap.set(cv2.CAP_PROP_POS_FRAMES,i);ok,im=cap.read();cap.release();assert ok,(p,i)
 return Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
def fit(img,w,h):
 x=img.copy();x.thumbnail((w,h));return x
for p in sorted(Path('results').glob('M*/result.json')):
 r=json.loads(p.read_text());d=p.parent
 for a in r['artifacts']:
  f=d/a['name'];assert f.stat().st_size==a['bytes'] and hashlib.file_digest(f.open('rb'),'sha256').hexdigest()==a['sha256'],f
 with zipfile.ZipFile(d/'alpha-frames.zip') as z:assert z.testzip() is None and len(z.namelist())==r['frame_count']
 for kind in ['foreground-green','alpha-preview','replacement']:
  cap=cv2.VideoCapture(str(d/(kind+'.mp4')));assert cap.isOpened() and round(cap.get(cv2.CAP_PROP_FRAME_COUNT))==r['frame_count'];cap.release()
 pic=Image.new('RGB',(1050,660),'white');dr=ImageDraw.Draw(pic);dr.text((10,6),f"{r['case']} {r.get('subject','publisher demonstration')} | {r['frame_count']} frames | {r['model_fps']:.2f} CPU fps", fill='black')
 for j,title in enumerate(['SOURCE','PREDICTED ALPHA','BACKGROUND REPLACEMENT']):dr.text((j*350+10,26),title,fill='black')
 for k,i in enumerate([0,r['frame_count']//2,r['frame_count']-1]):
  for j,im in enumerate([read_frame(root/r['source'],i),Image.open(d/'alpha'/f'{i:05d}.png').convert('RGB'),read_frame(d/'replacement.mp4',i)]):
   x=fit(im,340,185);pic.paste(x,(j*350+(350-x.width)//2,49+k*202));dr.text((j*350+10,234+k*202),f'Frame {i+1}',fill='black')
 pic.save(d/'comparison.jpg',quality=88);rows.append(r)
print(f'Verified {len(rows)} cases, {sum(r["frame_count"] for r in rows)} frames')
