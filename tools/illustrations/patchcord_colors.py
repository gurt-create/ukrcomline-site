# Patchcord pictures with a drawing-style jacket size callout, plus colour variants for the product carousel.
# Same polish on both ends only (no UPC-APC hybrids). Connector colour by fibre type and polish,
# jacket colour by fibre type (TIA-598 practice); outdoor cables keep their own black / armoured look.
#   python3 tools/illustrations/patchcord_colors.py public/media/illustrations tools/illustrations/patchcords_and_flat_adapters.py [src/content/products]
# Writes the main picture <slug>.svg, the variants patchkordy/<slug>-<variant>.svg and, when the products
# folder is given, the "photos" list (carousel with captions) and the "Колір конекторів" line of each product.
import json, os, re, sys
OUT=sys.argv[1]; PRODUCTS_DIR=sys.argv[3] if len(sys.argv)>3 else None
src=open(sys.argv[2]).read(); sys.argv=[sys.argv[0],OUT]
exec(src[:src.index("items={}")])
VAR_DIR=os.path.join(OUT,"patchkordy"); os.makedirs(VAR_DIR,exist_ok=True)

def dark(h,k=0.78):
    r,g,b=(int(h[i:i+2],16) for i in (1,3,5))
    return "#%02x%02x%02x"%(int(r*k),int(g*k),int(b*k))

def draw_cable(p,kind,w):
    if kind.startswith("#"):  # plain coloured jacket
        return (f'<path d="{p}" fill="none" stroke="{dark(kind)}" stroke-width="{w+3}" stroke-linecap="round"/>'
                f'<path d="{p}" fill="none" stroke="{kind}" stroke-width="{w}" stroke-linecap="round"/>')
    return cable(p,kind,w)

def outer(kind,w):  # drawn width of the cable, edge included
    return w+5 if kind=="armored" else w+3

def bez(p,t):
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=p; u=1-t
    pt=(u**3*x0+3*u*u*t*x1+3*u*t*t*x2+t**3*x3, u**3*y0+3*u*u*t*y1+3*u*t*t*y2+t**3*y3)
    d=(3*u*u*(x1-x0)+6*u*t*(x2-x1)+3*t*t*(x3-x2), 3*u*u*(y1-y0)+6*u*t*(y2-y1)+3*t*t*(y3-y2))
    return pt,d

INK="#2c3136"
def arrow(x,y,dx,dy):  # filled arrowhead with its tip at (x,y), pointing along (dx,dy)
    L,W=11,4.5; bx,by=x-dx*L,y-dy*L
    return f'<polygon points="{x:.1f},{y:.1f} {bx-dy*W:.1f},{by+dx*W:.1f} {bx+dy*W:.1f},{by-dx*W:.1f}" fill="{INK}"/>'

def callout(pts,t,width,text):
    """Drawing-style size callout across the cable: arrows from outside onto both edges, leader to a shelf with the text."""
    (cx,cy),(tx,ty)=bez(pts,t); n=(tx*tx+ty*ty)**.5; tx,ty=tx/n,ty/n
    nx,ny=ty,-tx
    if nx<0: nx,ny=-nx,-ny            # outward = to the lower right
    r=width/2; ext=34
    ax,ay=cx-nx*r,cy-ny*r; bx,by=cx+nx*r,cy+ny*r
    ix,iy=ax-nx*ext,ay-ny*ext; ox,oy=bx+nx*ext*1.6,by+ny*ext*1.6
    shelf=max(118,len(text)*12.5+12); sx=ox+shelf
    return (f'<g stroke="{INK}" stroke-width="1.6" fill="none" stroke-linecap="round">'
            f'<line x1="{ix:.1f}" y1="{iy:.1f}" x2="{ax:.1f}" y2="{ay:.1f}"/>'
            f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{ox:.1f}" y2="{oy:.1f}"/>'
            f'<line x1="{ox:.1f}" y1="{oy:.1f}" x2="{sx:.1f}" y2="{oy:.1f}"/></g>'
            +arrow(ax,ay,nx,ny)+arrow(bx,by,-nx,-ny)
            +f'<text x="{ox+6:.1f}" y="{oy-8:.1f}" font-family="Arial, Helvetica, sans-serif" font-size="22" font-weight="700" fill="{INK}">{text}</text>')

def duplex_clip(kind,c,TY,col):
    """Semi-transparent clip that holds the two connectors of a duplex pair together."""
    if kind=="LC": return f'<rect x="{c-54}" y="{TY+30}" width="108" height="46" rx="6" fill="{col}" fill-opacity=".55"/>'
    if kind=="SC": return f'<rect x="{c-68}" y="{TY+44}" width="136" height="44" rx="6" fill="{col}" fill-opacity=".55"/>'
    return ""

END_NAMES={"HSC":"посилений SC","HMSC":"посилений Mini-SC","HLC2":"посилений LC","MPO":"MPO"}
def end_label(x,kind):
    return (f'<text x="{x}" y="26" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="22" '
            f'font-weight="700" fill="{INK}">{END_NAMES.get(kind,kind)}</text>')

def cord(a,b,col_a,col_b,ckind,w,duplex,cap,size):
    """Same layout as patchcord() in patchcords_and_flat_adapters.py, plus the size callout."""
    TY=40
    if not duplex:
        ga,ea=placed(a,250,TY,col_a); gb,eb=placed(b,550,TY,col_b)
        pts=((250,ea-4),(250,525),(550,525),(550,eb-4))
        body=draw_cable(ucable(250,ea-4,550,eb-4,525),ckind,w)+ga+gb; dim_pts=pts
    elif ckind=="round":
        # outdoor duplex: both fibres in one round jacket, split into two short tails by a breakout sleeve near each end
        xs_a=[222,278]; xs_b=[522,578]; tw=round(w*0.55); W=round(w*1.3)
        gs=[placed(a,x,TY,col_a) for x in xs_a]+[placed(b,x,TY,col_b) for x in xs_b]
        ea=max(e for _,e in gs[:2])-4; eb=max(e for _,e in gs[2:])-4; yj=max(ea,eb)+62
        body=""
        for xs,e,c in [(xs_a,ea,250),(xs_b,eb,550)]:
            for x in xs: body+=draw_cable(f"M{x},{e} C{x},{e+34} {c},{yj-34} {c},{yj}",ckind,tw)
        dim_pts=((250,yj),(250,530),(550,530),(550,yj))
        body+=draw_cable(f"M250,{yj} C250,530 550,530 550,{yj}",ckind,W)
        for c in (250,550):  # breakout sleeve
            body+=rect(c-(W+12)/2,yj-14,W+12,30,BLK,6)+f'<rect x="{c-(W+12)/2}" y="{yj-14}" width="{W+12}" height="5" rx="2" fill="{GREY}"/>'
        body+="".join(g for g,_ in gs)
        body+=duplex_clip(a,250,TY,col_a)+duplex_clip(b,550,TY,col_b)
        w=W
    else:
        xs_a=[222,278]; xs_b=[522,578]; off=(w+3)/2; ca,cb=250,550; bot=500
        gs=[placed(a,x,TY,col_a) for x in xs_a]+[placed(b,x,TY,col_b) for x in xs_b]
        ea=max(e for _,e in gs[:2])-4; eb=max(e for _,e in gs[2:])-4; yj=max(ea,eb)+70
        body=""
        for (xa,xb,sgn) in [(xs_a[0],xs_b[1],-1),(xs_a[1],xs_b[0],1)]:
            pa=ca+sgn*off; pb=cb-sgn*off; b2=bot-sgn*off/0.75
            path=(f"M{xa},{ea} C{xa},{ea+40} {pa},{yj-40} {pa},{yj} "
                  f"C{pa},{b2} {pb},{b2} {pb},{yj} C{pb},{yj-40} {xb},{eb+40} {xb},{eb}")
            body+=draw_cable(path,ckind,w)
            if sgn==-1: dim_pts=((pa,yj),(pa,b2),(pb,b2),(pb,yj))
        body+="".join(g for g,_ in gs)
        body+=duplex_clip(a,250,TY,col_a)+duplex_clip(b,550,TY,col_b)
    if size: body+=callout(dim_pts,0.8,outer(ckind,w),size)
    if a!=b: body+=end_label(250,a)+end_label(550,b)   # hybrid: name the connector over each end
    return svg(body,cap)

BEIGE="#d8c7a0"; ORANGE="#f08a24"; ERIKA="#a8336f"; LIME="#9bc53d"
# fibre variants: file suffix, polish, fibre label, connector colour, jacket colour (indoor), connector colour word, jacket words
INDOOR=[
 ("sm-upc-synij",   "UPC","SM OS2",    BLUE, YEL,   "SM UPC: одномодовий",                    "сині",                 "оболонка жовта"),
 ("sm-apc-zelenyj", "APC","SM OS2",    GREEN,YEL,   "SM APC: одномодовий, кутове полірування","зелені",               "оболонка жовта"),
 ("mm-om2-bezhevyj","UPC","MM OM2",    BEIGE,ORANGE,"MM OM2: багатомодовий",                  "бежеві",               "оболонка помаранчева"),
 ("mm-om3-akva",    "UPC","MM OM3/OM4",AQUA, AQUA,  "MM OM3/OM4: багатомодовий",              "аква",                 "оболонка аква"),
 ("mm-om4-erika",   "UPC","MM OM4",    ERIKA,ERIKA, "MM OM4: багатомодовий",                  "буряково-пурпурові",   "оболонка буряково-пурпурова (Erika Violet)"),
 ("mm-om5-lajm",    "UPC","MM OM5",    LIME, LIME,  "MM OM5: багатомодовий широкосмуговий",   "лаймові",              "оболонка лайм"),
]
SM_UPC,SM_APC,MM_OM3=INDOOR[0],INDOOR[1],INDOOR[3]
INDOOR_COLOURS="SM UPC сині, SM APC зелені, MM OM2 бежеві, MM OM3/OM4 аква, MM OM4 Erika Violet буряково-пурпурові, MM OM5 лаймові."

def conn_words(a,b,pol):
    return f"конектори {a}/{pol}" if a==b else f"конектори {a}/{pol} і {b}/{pol}"

# per product: connectors, cable kind (None = indoor coloured jacket), drawn width, duplex, size callout, main caption,
# tail of the variant captions, main colour(s), variants, cable words for captions, "Колір конекторів" line
P="patchkord-zovnishnij-"
PRODUCTS={}
for a,b,t,j in [("LC","LC","SX","2,0"),("SC","SC","SX","2,0"),("SC","SC","SX","3,0"),("FC","FC","SX","2,0"),("FC","FC","SX","3,0"),
("LC","SC","SX","2,0"),("LC","SC","SX","3,0"),("LC","FC","SX","2,0"),("LC","FC","SX","3,0"),("SC","FC","SX","2,0"),("SC","FC","SX","3,0"),
("LC","LC","DX","2,0"),("SC","SC","DX","2,0"),("SC","SC","DX","3,0"),("LC","SC","DX","2,0"),("LC","SC","DX","3,0")]:
    dx=t=="DX"
    slug=f"patchkord-{a.lower()}-{b.lower()}-{'duplex' if dx else 'simplex'}-{j.replace(',','-')}mm"
    cap=f"{a}–{b} · {'дуплекс' if dx else 'симплекс'} · {'2×' if dx else ''}{j} мм"
    PRODUCTS[slug]=dict(a=a,b=b,kind=None,w=10 if j=="2,0" else 15,duplex=dx,size=f"Ø {j} мм",cap=cap,
                        tail=f"{'2×' if dx else ''}{j} мм",main=(BLUE,YEL),variants=INDOOR,colours=INDOOR_COLOURS)
DROP_JACKET="кабель чорний"; ARM="броньований кабель"
def out(slug,a,b,kind,w,size,cap,tail,main,variants,jacket,colours,duplex=False):
    PRODUCTS[P+slug]=dict(a=a,b=b,kind=kind,w=w,duplex=duplex,size=size,cap=cap,tail=tail,main=main,variants=variants,jacket=jacket,colours=colours)
SMC="UPC сині, APC зелені."
out("sc-sc-drop","SC","SC","flat",18,"2×3 мм","SC–SC · drop-кабель 2×3 мм","drop 2×3 мм",GREEN,[SM_APC,SM_UPC],DROP_JACKET,SMC)
out("lc-sc-drop","LC","SC","flat",18,"2×3 мм","LC–SC · drop-кабель 2×3 мм","drop 2×3 мм",GREEN,[SM_APC,SM_UPC],DROP_JACKET,SMC)
out("lc-lc-drop","LC","LC","flat",18,"2×3 мм","LC–LC · drop-кабель 2×3 мм","drop 2×3 мм",BLUE,[SM_UPC,SM_APC],DROP_JACKET,SMC)
out("fc-drop","FC","SC","flat",18,"2×3 мм","FC – FC/SC/LC · drop-кабель 2×3 мм","drop 2×3 мм",BLUE,[SM_UPC,SM_APC],DROP_JACKET,SMC)
out("sc-sc-round-drop","SC","SC","round",15,"Ø 3,0 мм","SC–SC · круглий drop-кабель","Ø 3,0 мм",GREEN,[SM_APC,SM_UPC],DROP_JACKET,SMC)
out("lc-sc-round-drop","LC","SC","round",16,"Ø 3,0–5,0 мм","LC–SC · круглий drop-кабель","Ø 3,0–5,0 мм",GREEN,[SM_APC,SM_UPC],DROP_JACKET,SMC)
ARMC="SM UPC сині, SM APC зелені, MM OM3/OM4 аква."
out("sc-sc-armored","SC","SC","armored",14,"Ø 3,0 мм","SC–SC · броньований 3,0 мм","броньований 3,0 мм",BLUE,[SM_UPC,SM_APC,MM_OM3],ARM,ARMC)
out("lc-lc-armored","LC","LC","armored",14,"Ø 3,0 мм","LC–LC · броньований 3,0 мм","броньований 3,0 мм",BLUE,[SM_UPC,SM_APC,MM_OM3],ARM,ARMC)
out("lc-sc-armored","LC","SC","armored",14,"Ø 3,0 мм","LC–SC · броньований 3,0 мм","броньований 3,0 мм",BLUE,[SM_UPC,SM_APC,MM_OM3],ARM,ARMC)
out("fc-armored","FC","FC","armored",14,"Ø 3,0 мм","FC – FC/LC/SC · броньований 3,0 мм","броньований 3,0 мм",BLUE,[SM_UPC,SM_APC],ARM,SMC)
# one polish only: no carousel, just the size callout on the main picture
out("hardened-sc-apc-sc-apc","HSC","SC","round",16,"Ø 3,0–5,0 мм","посилений SC/APC – SC/APC","",GREEN,[],"","")
out("hardened-sc-apc-hardened-sc-apc","HSC","HSC","round",16,"Ø 3,0–5,0 мм","посилений SC/APC – посилений SC/APC","",GREEN,[],"","")
out("hardened-mini-sc-sc-apc","HMSC","SC","round",16,"Ø 3,0–5,0 мм","посилений Mini-SC – SC/APC","",GREEN,[],"","")
out("hardened-mpo","MPO","MPO","round",20,"Ø 6–8 мм","посилений MPO – MPO · 12 волокон","",GREEN,[],"","")
out("ftta-odva-lc-duplex","HLC2","LC","round",20,"Ø 5,0–7,0 мм","посилений LC-дуплекс (ODVA) – LC-дуплекс","",BLUE,[],"","")
out("ftta-lc-duplex-breakout","LC","LC","round",20,"Ø 5,0–7,0 мм","LC-дуплекс – LC-дуплекс · FTTA","",BLUE,[],"","",duplex=True)

CUSTOM_CAP="Індивідуальне замовлення: конектори чорні, в колір кабелю, для будь-якого волокна (одномодового SM чи багатомодового MM) і полірування (UPC чи APC)"
CUSTOM_LINE="**Індивідуальне замовлення:** конектори в колір кабелю (чорні), для будь-якого типу волокна (одномодове SM чи багатомодове MM) і полірування (UPC чи APC)."
n=0
for slug,p in PRODUCTS.items():
    a,b,kind,w,dx=p["a"],p["b"],p["kind"],p["w"],p["duplex"]
    ca,jk=p["main"] if kind is None else (p["main"],kind)
    open(f"{OUT}/{slug}.svg","w").write(cord(a,b,ca,ca,jk,w,dx,p["cap"],p["size"])); n+=1
    photos=[]
    for suf,pol,fib,cc,jc,head,cword,jword in p["variants"]:
        an,bn=("FC","FC/SC/LC") if slug==P+"fc-drop" else ("FC","FC/LC/SC") if slug==P+"fc-armored" else (a,b)
        if kind is None: pic_cap=f"{a}/{pol} – {b}/{pol}{' · дуплекс' if dx else ''} · {fib} · {p['tail']}"
        else:
            fib_o="SM" if fib.startswith("SM") else fib   # outdoor SM is G.652D or G.657, not just OS2
            pic_cap=f"{an} – {bn} · {pol} · {fib_o} · {p['tail']}" if (an,bn)!=(a,b) else f"{a}/{pol} – {b}/{pol} · {fib_o} · {p['tail']}"
        open(f"{VAR_DIR}/{slug}-{suf}.svg","w").write(cord(a,b,cc,cc,jk if kind else jc,w,dx,pic_cap,p["size"])); n+=1
        conns=f"конектори {pol}" if (an,bn)!=(a,b) else conn_words(a,b,pol)
        jw=jword if kind is None else p["jacket"]
        cap=f"{head}, {conns} {cword}, {jw}"
        photos.append({"image":f"/media/illustrations/patchkordy/{slug}-{suf}.svg","caption":cap})
    if kind is not None:  # outdoor: connectors in the cable colour, made to order
        pic_cap="Чорні конектори, в колір кабелю · під замовлення"
        open(f"{VAR_DIR}/{slug}-chorni-konektory.svg","w").write(cord(a,b,BLK,BLK,kind,w,dx,pic_cap,p["size"])); n+=1
        photos.append({"image":f"/media/illustrations/patchkordy/{slug}-chorni-konektory.svg","caption":CUSTOM_CAP})
    if PRODUCTS_DIR:
        f=f"{PRODUCTS_DIR}/{slug}.json"; d=json.load(open(f))
        if photos: d["photos"]=photos
        else: d.pop("photos",None)
        desc=d["description"]
        if kind is None and "Erika Violet" not in desc:
            desc=desc.replace("- Багатомодове MM OM3 / OM4, оболонка аква\n","- Багатомодове MM OM3 / OM4, оболонка аква\n- Багатомодове MM OM4 Erika Violet, оболонка буряково-пурпурова\n")
        if p["colours"]:
            line=f"**Колір конекторів:** {p['colours']}"
            desc=re.sub(r"\n\n\*\*Колір конекторів:\*\*[^\n]*","",desc)
            desc=desc.replace("\n\n**Довжина:**",f"\n\n{line}\n\n**Довжина:**",1) if "\n\n**Довжина:**" in desc else desc+f"\n\n{line}"
        desc=re.sub(r"\n\n\*\*Індивідуальне замовлення:\*\*[^\n]*","",desc)
        if kind is not None:
            desc=desc.replace("\n\n**Довжина:**",f"\n\n{CUSTOM_LINE}\n\n**Довжина:**",1) if "\n\n**Довжина:**" in desc else desc+f"\n\n{CUSTOM_LINE}"
        d["description"]=desc
        json.dump(d,open(f,"w"),ensure_ascii=False,indent=2); open(f,"a").write("\n")
print(n)
