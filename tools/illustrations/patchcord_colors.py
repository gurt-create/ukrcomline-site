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

def bez(p,t):
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=p; u=1-t
    pt=(u**3*x0+3*u*u*t*x1+3*u*t*t*x2+t**3*x3, u**3*y0+3*u*u*t*y1+3*u*t*t*y2+t**3*y3)
    d=(3*u*u*(x1-x0)+6*u*t*(x2-x1)+3*t*t*(x3-x2), 3*u*u*(y1-y0)+6*u*t*(y2-y1)+3*t*t*(y3-y2))
    return pt,d

INK="#2c3136"
def arrow(x,y,dx,dy):  # filled arrowhead with its tip at (x,y), pointing along (dx,dy)
    L,W=11,4.5; bx,by=x-dx*L,y-dy*L
    return f'<polygon points="{x:.1f},{y:.1f} {bx-dy*W:.1f},{by+dx*W:.1f} {bx+dy*W:.1f},{by-dx*W:.1f}" fill="{INK}"/>'

def diameter(pts,t,w,text):
    """Drawing-style diameter callout across the jacket: arrows from outside onto both edges, leader to a shelf with the text."""
    (cx,cy),(tx,ty)=bez(pts,t); n=(tx*tx+ty*ty)**.5; tx,ty=tx/n,ty/n
    nx,ny=ty,-tx                      # normal; make it point away from the U (outward = to the lower right)
    if nx<0: nx,ny=-nx,-ny
    r=(w+3)/2; ext=34
    ax,ay=cx-nx*r,cy-ny*r; bx,by=cx+nx*r,cy+ny*r          # the two jacket edges
    ix,iy=ax-nx*ext,ay-ny*ext; ox,oy=bx+nx*ext*1.6,by+ny*ext*1.6
    sx=ox+118
    return (f'<g stroke="{INK}" stroke-width="1.6" fill="none" stroke-linecap="round">'
            f'<line x1="{ix:.1f}" y1="{iy:.1f}" x2="{ax:.1f}" y2="{ay:.1f}"/>'
            f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{ox:.1f}" y2="{oy:.1f}"/>'
            f'<line x1="{ox:.1f}" y1="{oy:.1f}" x2="{sx:.1f}" y2="{oy:.1f}"/></g>'
            +arrow(ax,ay,nx,ny)+arrow(bx,by,-nx,-ny)
            +f'<text x="{ox+6:.1f}" y="{oy-8:.1f}" font-family="Arial, Helvetica, sans-serif" font-size="22" font-weight="700" fill="{INK}">{text}</text>')

def simplex(kind,conn_col,jack_col,w,cap,dia=None):
    ga,ea=placed(kind,250,40,conn_col); gb,eb=placed(kind,550,40,conn_col)
    pts=((250,ea-4),(250,525),(550,525),(550,eb-4))
    dim=diameter(pts,0.8,w,f"Ø {dia}") if dia else ""
    return svg(jacket(ucable(250,ea-4,550,eb-4,525),jack_col,w)+ga+gb+dim,cap)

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
# (slug, connector, jacket width in the picture, jacket diameter, caption of the main picture)
PRODUCTS=[("patchkord-lc-lc-simplex-2-0mm","LC",10,"2,0 мм","LC–LC · симплекс · 2,0 мм")]
MAIN=os.path.join(os.path.dirname(os.path.abspath(OUTDIR)),"")  # main pictures live one level up
os.makedirs(OUTDIR,exist_ok=True)
n=0
for slug,kind,w,jd,main_cap in PRODUCTS:
    open(f"{MAIN}{slug}.svg","w").write(simplex(kind,BLUE,YEL,w,main_cap,jd)); n+=1   # replaces the plain one from patchcords_and_flat_adapters.py
    for suf,cc,jc,pol,fib in VARIANTS:
        cap=f"{kind}/{pol} – {kind}/{pol} · {fib} · {jd}"
        open(f"{OUTDIR}/{slug}-{suf}.svg","w").write(simplex(kind,cc,jc,w,cap,jd)); n+=1
print(n)
