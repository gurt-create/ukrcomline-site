# Recolours the coloured plastic body of a product photo to the colour of a reference photo
# (e.g. aqua MM -> green APC / blue UPC), keeping shading, metal, caps and white parts as they are.
#   python3 tools/recolor-photo.py <source photo> <output> <reference photo with the target colour>
import sys, numpy as np
from PIL import Image
src, out, ref = sys.argv[1:4]
def hsv(p): return np.asarray(Image.open(p).convert('RGB').convert('HSV')).astype(float)
def body(a):
    # the body = saturated pixels around the dominant hue (hue is 0..255, circular)
    sat = a[..., 1] > 60
    hist = np.bincount(a[..., 0][sat].astype(int), minlength=256)
    peak = int(np.argmax(np.convolve(np.r_[hist, hist[:16]], np.ones(16), 'valid')[:256])) + 8
    d = np.abs(((a[..., 0] - peak + 128) % 256) - 128)
    return (d < 22) & (a[..., 1] > 40)
r = hsv(ref); m = body(r)
th, ts, tv = (np.median(r[..., i][m]) for i in range(3))
a = hsv(src); g = body(a)
gs, gv = np.median(a[..., 1][g]), np.median(a[..., 2][g])
a[..., 0] = np.where(g, th, a[..., 0])
a[..., 1] = np.where(g, np.clip(a[..., 1] * ts / gs, 0, 255), a[..., 1])
a[..., 2] = np.where(g, np.clip(a[..., 2] * tv / gv, 0, 255), a[..., 2])
Image.fromarray(a.astype(np.uint8), 'HSV').convert('RGB').save(out, quality=95)
