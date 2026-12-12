# Recolours the green body of a product photo to the colour of a reference photo (e.g. APC green -> UPC blue).
# python3 tools/recolor-photo.py <green source> <output> <reference photo with target colour>
import sys, numpy as np
from PIL import Image
src,out,ref=sys.argv[1:4]
def hsv(p): return np.asarray(Image.open(p).convert('RGB').convert('HSV')).astype(float)
r=hsv(ref); m=(r[...,1]>90)&(r[...,0]>130)&(r[...,0]<185)
th,ts,tv=[np.median(r[...,i][m]) for i in range(3)]
a=hsv(src); h,s,v=a[...,0],a[...,1],a[...,2]
g=(h>45)&(h<130)&(s>40)
gs,gv=np.median(s[g]),np.median(v[g])
a[...,0]=np.where(g,th,h)
a[...,1]=np.where(g,np.clip(s*ts/gs,0,255),s)
a[...,2]=np.where(g,np.clip(v*tv/gv,0,255),v)
Image.fromarray(a.astype(np.uint8),'HSV').convert('RGB').save(out,quality=95)
print('target hsv',th,ts,tv,'green med',gs,gv)
