# Colour variants of one patchcord for the product carousel: same connector on both ends,
# connector colour by fibre type and polish, jacket colour by fibre type (TIA-598 practice).
#   python3 tools/illustrations/patchcord_colors.py public/media/illustrations/patchkordy tools/illustrations/patchcords_and_flat_adapters.py
import os, sys
OUTDIR=sys.argv[1]
src=open(sys.argv[2]).read(); sys.argv=[sys.argv[0],OUTDIR]
exec(src[:src.index("items={}")])

def dark(h,k=0.78):
    r,g,b=(int(h[i:i+2],16) for i in (1,3,5))
    return "#%02x%02x%02x"%(int(r*k),int(g*k),int(b*k))

def jacket(p,col,w):
    return (f'<path d="{p}" fill="none" stroke="{dark(col)}" stroke-width="{w+3}" stroke-linecap="round"/>'
            f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')

def simplex(kind,conn_col,jack_col,w,cap):
    ga,ea=placed(kind,250,40,conn_col); gb,eb=placed(kind,550,40,conn_col)
    return svg(jacket(ucable(250,ea-4,550,eb-4,525),jack_col,w)+ga+gb,cap)

BEIGE="#d8c7a0"; ORANGE="#f08a24"; ERIKA="#a8336f"; LIME="#9bc53d"
# (file suffix, connector colour, jacket colour, polish+fibre text in the picture)
VARIANTS=[
 ("sm-upc-synij",      BLUE,  YEL,   "UPC", "SM OS2"),
 ("sm-apc-zelenyj",    GREEN, YEL,   "APC", "SM OS2"),
 ("mm-om2-bezhevyj",   BEIGE, ORANGE,"UPC", "MM OM2"),
 ("mm-om3-akva",       AQUA,  AQUA,  "UPC", "MM OM3/OM4"),
 ("mm-om4-erika",      ERIKA, ERIKA, "UPC", "MM OM4"),
 ("mm-om5-lajm",       LIME,  LIME,  "UPC", "MM OM5"),
]
PRODUCTS=[("patchkord-lc-lc-simplex-2-0mm","LC",10,"2,0 мм")]
os.makedirs(OUTDIR,exist_ok=True)
n=0
for slug,kind,w,jd in PRODUCTS:
    for suf,cc,jc,pol,fib in VARIANTS:
        cap=f"{kind}/{pol} – {kind}/{pol} · {fib} · {jd}"
        open(f"{OUTDIR}/{slug}-{suf}.svg","w").write(simplex(kind,cc,jc,w,cap)); n+=1
print(n)
