import sys, os, re
import numpy as np
from PIL import Image, ImageEnhance
root=sys.argv[1]
SKIP=re.compile(r'(certificate|logo|odf-line-1u|pdf-download|example_1)',re.I)
TARGET=np.array([0.938,0.963,1.0])
n=0
for d,_,fs in os.walk(root):
  for f in fs:
    if not f.lower().endswith(('.jpg','.jpeg','.png','.webp')) or SKIP.search(f): continue
    p=os.path.join(d,f)
    im=Image.open(p); fmt=im.format
    if min(im.size)<80: continue
    alpha=im.getchannel('A') if im.mode in('RGBA','LA') or (im.mode=='P' and 'transparency' in im.info) else None
    rgb=im.convert('RGB'); a=np.asarray(rgb).astype(float)
    mask=np.ones(a.shape[:2],bool) if alpha is None else (np.asarray(alpha.convert('L'))>200)
    px=a[mask]
    if len(px)<100: continue
    if ((px.min(1)>244).mean()>0.2): continue  # cutout/diagram on white: keep clean white
    lum=px@[0.299,0.587,0.114]; mx=px.max(1); mn=px.min(1); sat=mx-mn
    sel=px[(lum>np.percentile(lum,85))&(sat<40)]
    if len(sel)>=200:
      ref=sel.mean(0); s=0.85
    else:
      ref=px.mean(0); s=0.4
    bright=min(248,ref.max()*1.06)
    g=(TARGET*bright)/np.maximum(ref,1)
    g=np.clip(g,0.8,1.3); g=1+(g-1)*s
    out=Image.fromarray(np.clip(a*g,0,255).astype(np.uint8))
    out=ImageEnhance.Contrast(out).enhance(1.04)
    if alpha is not None: out.putalpha(alpha)
    kw={'quality':88,'optimize':True} if fmt=='JPEG' else ({'quality':84,'method':6} if fmt=='WEBP' else {'optimize':True})
    if fmt=='JPEG' and 'icc_profile' in im.info: kw['icc_profile']=im.info['icc_profile']
    out.save(p,fmt,**kw); n+=1
print('graded',n)
