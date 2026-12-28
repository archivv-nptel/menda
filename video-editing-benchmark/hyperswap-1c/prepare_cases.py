import cv2,numpy as np,math,hashlib,json,pathlib,shutil
from pathlib import Path
root=Path('.');base=Path('../genfirst-benchmark/results');out=root/'inputs';out.mkdir(exist_ok=True)
origins={'woman-a':base/'eit-a/P04.png','woman-b':base/'eit-shared-siglip/P04.png','man-a':base/'eit-b/P17.png','man-b':base/'joint-sft/P17.png'}
def sha(p):return hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
for n,p in origins.items():shutil.copy2(p,out/(n+'.png'))
cases=[('H01','static editorial portrait baseline','woman-b','woman-a','static'),('H02','moving-camera zoom in/out','man-b','man-a','zoom'),('H03','horizontal motion and face translation','woman-b','woman-a','pan'),('H04','camera roll plus changing placement','man-b','man-a','roll'),('H05','low lighting changing exposure','woman-b','woman-a','dark'),('H06','hard alternating light, blur','man-b','man-a','lighting'),('H07','partial face occlusion by moving foreground strip','woman-b','woman-a','occlusion'),('H08','two synthetic adult faces, largest selected','man-b','woman-a','two'),('H09','face partially clipped by frame edge','woman-b','woman-a','edge'),('H10','low resolution/noise/compression stress','man-b','man-a','degrade')]
rows=[]
for i,(cid,s,ref,tgt,kind) in enumerate(cases):
 im=cv2.imread(str(out/(tgt+'.png')));im=cv2.resize(im,(512,512));rng=np.random.default_rng(42+i)
 p=out/(cid+'.mp4');w=cv2.VideoWriter(str(p),cv2.VideoWriter_fourcc(*'mp4v'),12,(512,512));assert w.isOpened()
 for j in range(24):
  a=j/23; phase=2*math.pi*a
  fr=im.copy();scale=1;tx=ty=angle=0
  if kind=='zoom':scale=1+0.25*math.sin(math.pi*a)
  if kind=='pan':tx=round(48*math.sin(phase));ty=round(14*math.sin(phase))
  if kind=='roll':angle=18*math.sin(phase)
  if kind=='edge':tx=round(-175*math.sin(math.pi*a))
  aff=cv2.getRotationMatrix2D((256,256),angle,scale);aff[:,2]+=[tx,ty]
  fr=cv2.warpAffine(fr,aff,(512,512),borderMode=cv2.BORDER_REFLECT_101)
  if kind=='dark':fr=np.uint8(np.clip(fr.astype(float)*(0.32+0.23*(1+math.sin(phase))),0,255))
  if kind=='lighting':
   fr=np.uint8(np.clip(fr.astype(float)*(0.75+0.45*math.sin(phase))+18,0,255));fr=cv2.GaussianBlur(fr,(5,5),0) if j%4<2 else fr
  if kind=='occlusion':
   cx=round(150+200*a);cv2.rectangle(fr,(cx,80),(cx+36,300),(80,85,85),-1)
  if kind=='two':
   fr=cv2.resize(im,(340,340));b=np.full((512,512,3),130,np.uint8);b[90:430,:340]=fr;second=cv2.resize(cv2.imread(str(out/'man-a.png')),(150,150));b[15:165,362:512]=second;fr=b
  if kind=='degrade':
   fr=cv2.resize(cv2.resize(fr,(128,128),interpolation=cv2.INTER_AREA),(512,512),interpolation=cv2.INTER_LINEAR)
   fr=np.uint8(np.clip(fr.astype(float)+rng.normal(0,6,fr.shape),0,255))
  w.write(fr)
 w.release()
 rows.append(dict(case=cid,scenario=s,reference=f'inputs/{ref}.png',reference_sha256=sha(out/(ref+'.png')),reference_original=str(origins[ref]),target=f'inputs/{cid}.mp4',target_sha256=sha(p),target_original=str(origins[tgt]),target_original_sha256=sha(origins[tgt]),frames=24,fps=12,duration_seconds=2.0,resolution=[512,512],controlled_transform=kind,identity='entirely synthetic adult images generated in previous benchmark; no real person; camera/lighting/occlusion transformations are controlled conventional media processing, not new generative video'))
Path('cases.json').write_text(json.dumps(rows,indent=2))
print('Prepared',len(rows),'exact synthetic video cases')
