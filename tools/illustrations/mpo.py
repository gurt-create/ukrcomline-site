# MPO/MTP patch cords and assemblies: trunk MPO–MPO, conversion (Y), fan-out MPO → LC/SC, loopback.
# Same drawing style as the other patch cords (connectors tip up, U-shaped cable, size callout), plus colour
# variants for the product carousel. Housing colour by fibre and polish, jacket colour by fibre (TIA-598).
#   python3 tools/illustrations/mpo.py public/media/illustrations tools/illustrations/patchcords_and_flat_adapters.py tools/illustrations/patchcord_colors.py [src/content/products]
# Writes the main picture <slug>.svg, the variants patchkordy/<slug>-<variant>.svg and, when the products
# folder is given, the "photos" list (carousel with captions) of each product.
import json, os, sys
OUT=sys.argv[1]; BASE=open(sys.argv[2]).read(); COLS=open(sys.argv[3]).read()
PRODUCTS_DIR=sys.argv[4] if len(sys.argv)>4 else None
exec(BASE[:BASE.index("items={}")])
exec(COLS[COLS.index("def dark("):COLS.index("BEIGE=")])
_callout=callout
def callout(pts,t,width,text,reach=1.6):
    """Same callout; a shorter leader (reach) keeps the shelf clear of the fan-out tails."""
    out=_callout(pts,t,width,text)
    if reach==1.6: return out
    (cx,cy),(tx,ty)=bez(pts,t); n=(tx*tx+ty*ty)**.5; nx,ny=ty/n,-tx/n
    if nx<0: nx,ny=-nx,-ny
    r=width/2; ext=34; bx,by=cx+nx*r,cy+ny*r
    old=(bx+nx*ext*1.6,by+ny*ext*1.6); new=(bx+nx*ext*reach,by+ny*ext*reach)
    for a,b in ((f"{old[0]:.1f}",f"{new[0]:.1f}"),(f"{old[1]:.1f}",f"{new[1]:.1f}")): out=out.replace(a,b)
    shelf=max(118,len(text)*12.5+12)
    out=out.replace(f'x2="{old[0]+shelf:.1f}"',f'x2="{new[0]+shelf:.1f}"').replace(f'x="{old[0]+6:.1f}"',f'x="{new[0]+6:.1f}"')
    return out
VAR_DIR=os.path.join(OUT,"patchkordy"); os.makedirs(VAR_DIR,exist_ok=True)

ERIKA="#a8336f"; LIME="#9bc53d"; FERRULE="#e8e2d6"
# variant: file suffix, polish, fibre, housing colour, jacket colour, caption head, housing word, jacket word
SM_APC=("sm-apc-zelenyj","APC","SM OS2",GREEN,YEL,"SM APC: одномодовий, кутове полірування 8°","зелений","оболонка жовта")
SM_UPC=("sm-upc-synij","UPC","SM OS2",BLUE,YEL,"SM UPC: одномодовий","синій","оболонка жовта")
OM3=("mm-om3-akva","UPC","MM OM3/OM4",AQUA,AQUA,"MM OM3/OM4: багатомодовий","аква","оболонка аква")
OM4E=("mm-om4-erika","UPC","MM OM4",ERIKA,ERIKA,"MM OM4: багатомодовий","буряково-пурпуровий","оболонка буряково-пурпурова (Erika Violet)")
OM5=("mm-om5-lajm","UPC","MM OM5",LIME,LIME,"MM OM5: багатомодовий широкосмуговий","лаймовий","оболонка лайм")
STD=[SM_APC,SM_UPC,OM3,OM4E,OM5]
def apc(v):  # MPO-16: angled polish for every fibre type
    return v if v[1]=="APC" else (v[0].replace("mm-","mm-apc-",1),"APC")+v[2:5]+(v[5]+", кутове полірування 8°",)+v[6:]
APC_ONLY=[SM_APC]+[apc(v) for v in (OM3,OM4E,OM5)]

def mpo(X,TY,col,male=False,sc=1.55):
    """Indoor MPO/MTP, tip up at (X,TY): ferrule, guide pins (male), coloured housing with key, black boot."""
    y=0; s=rect(0,y-15,14,30,FERRULE,2)
    if male: s+=rect(-10,y-13,12,5,GREY,1.5)+rect(-10,y+8,12,5,GREY,1.5)
    s+=rect(10,y-26,78,52,col,4)+f'<rect x="20" y="{y-8}" width="22" height="16" rx="2" fill="#000" fill-opacity=".18"/>'
    s+=f'<rect x="88" y="{y-20}" width="16" height="40" rx="3" fill="{dark(col,.62)}"/>'+boot(104,y,1,66,34,18,BLK)
    return f'<g transform="translate({X},{TY}) rotate(90) scale({sc})">{s}</g>', TY+170*sc

def small(kind,X,TY,col,k,duplex):
    """LC/SC tails of a fan-out, drawn like the patch cord connectors and scaled by k. Returns svg, tail x list, end y."""
    xs=[-28,28] if duplex else [0]; g=""
    for dx in xs:
        gg,e=placed(kind,dx,0,col); g+=gg
    if duplex and kind=="LC": g+=f'<rect x="-54" y="30" width="108" height="46" rx="6" fill="{col}" fill-opacity=".55"/>'
    return f'<g transform="translate({X},{TY}) scale({k})">{g}</g>',[X+dx*k for dx in xs],TY+e*k

def label(x,t,y=26,size=22):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="700" fill="{INK}">{t}</text>'

def sleeve(x0,x1,y,h=26):
    return rect(x0,y-h/2,x1-x0,h,BLK,h/2)+f'<rect x="{x0+6}" y="{y-h/2+3}" width="{x1-x0-12}" height="4" rx="2" fill="#fff" fill-opacity=".18"/>'

def trunk(na,nb,col,jk,w,size,cap,male_a=False):
    ga,ea=mpo(250,40,col,male_a); gb,eb=mpo(550,40,col)
    pts=((250,ea-4),(250,525),(550,525),(550,eb-4))
    body=draw_cable(ucable(250,ea-4,550,eb-4,525),jk,w)+ga+gb+label(250,na)+label(550,nb)
    body+=callout(pts,0.8,outer(jk,w),size)
    return svg(body,cap)

def conversion(col,jk,w,size,cap):
    ga,ea=mpo(190,40,col); body=""
    sx0,sx1,sy=380,450,470
    p=((190,ea-4),(190,sy),(250,sy),(sx0,sy))
    body+=draw_cable(f"M190,{ea-4} C190,{sy} 250,{sy} {sx0},{sy}",jk,w)
    tails=""
    for X in (560,690):
        g,e=mpo(X,40,col,sc=1.2)
        tails+=draw_cable(f"M{sx1-4},{sy} C{X-40},{sy} {X},{sy-40} {X},{e-4}",jk,round(w*.75))+g+label(X,"MPO-12")
    body+=tails+sleeve(sx0-6,sx1+6,sy,w+14)+ga+label(190,"MPO-24")
    body+=callout(p,0.12,outer(jk,w),size,reach=0.6)
    return svg(body,cap)

def fanout(n_mpo,kind,pairs,duplex,col,jk,ccol,w,size,cap,tails="хвости Ø 2,0 мм"):
    ga,ea=mpo(150,40,col,sc=1.4)
    sx0,sx1,sy=300,370,478
    p=((150,ea-4),(150,sy),(200,sy),(sx0,sy))
    body=draw_cable(f"M150,{ea-4} C150,{sy} 200,{sy} {sx0},{sy}",jk,w)
    x0,x1=455,742; step=(x1-x0)/max(pairs-1,1)
    k=min(0.62,(step*0.86)/(112 if duplex else 64))
    if pairs<=4: k=0.6
    conns=""; tw=max(3,round(10*k*1.1)); tl=""
    for i in range(pairs):
        X=x0+i*step if pairs>1 else (x0+x1)/2
        TY=60 if (i%2 and pairs>6) else 40
        g,txs,e=small(kind,X,TY,ccol,k,duplex); conns+=g
        for tx in txs:
            tl+=draw_cable(f"M{tx:.1f},{e-2:.1f} C{tx:.1f},{sy-60} {sx1+30},{sy} {sx1-4},{sy}",jk,tw)
    body+=tl+sleeve(sx0-6,sx1+6,sy,w+14)+conns+ga+label(150,f"MPO-{n_mpo}")
    body+=callout(p,0.12,outer(jk,w),size,reach=0.6)
    body+=f'<text x="{sx1+16}" y="{sy+36}" text-anchor="start" font-family="Arial, Helvetica, sans-serif" font-size="18" font-style="italic" fill="#6f7882">{tails}</text>'
    return svg(body,cap)

def loopback(col,jk,cap):
    g,e=mpo(400,50,col)
    p=f"M392,{e-4} C340,{e+110} 300,{e+190} 400,{e+190} C500,{e+190} 460,{e+110} 408,{e-4}"
    return svg(draw_cable(p,jk,10)+g+label(400,"MPO-8 / MPO-12",y=40),cap)

# slug: drawer(variant) -> svg, main variant, variants, short caption tail for variants
P={}
def add(slug,fn,main,variants,vcap):
    P[slug]=dict(fn=fn,main=main,variants=variants,vcap=vcap)
d3,d45=15,20
add("patchkord-mpo-8-mpo-8-3-0mm",lambda v,c:trunk("MPO-8","MPO-8",v[3],v[4],d3,"Ø 3,0 мм",c),SM_APC,STD,
    lambda v:f"MPO-8/{v[1]} – MPO-8/{v[1]} · {v[2]} · 3,0 мм")
add("patchkord-mpo-12-mpo-12-3-0mm",lambda v,c:trunk("MPO-12","MPO-12",v[3],v[4],d3,"Ø 3,0 мм",c),OM3,STD,
    lambda v:f"MPO-12/{v[1]} – MPO-12/{v[1]} · {v[2]} · 3,0 мм")
add("patchkord-mpo-12-mpo-12-4-5mm",lambda v,c:trunk("MPO-12","MPO-12",v[3],v[4],d45,"Ø 4,5 мм",c),OM4E,STD,
    lambda v:f"MPO-12/{v[1]} – MPO-12/{v[1]} · {v[2]} · 4,5 мм")
add("patchkord-mpo-16-mpo-16-3-0mm",lambda v,c:trunk("MPO-16","MPO-16",v[3],v[4],d3,"Ø 3,0 мм",c),APC_ONLY[1],APC_ONLY,
    lambda v:f"MPO-16/APC – MPO-16/APC · {v[2]} · 3,0 мм")
add("patchkord-mpo-24-mpo-24",lambda v,c:trunk("MPO-24","MPO-24",v[3],v[4],d45,"Ø 3,0 / 4,5 мм",c),SM_APC,STD,
    lambda v:f"MPO-24/{v[1]} – MPO-24/{v[1]} · {v[2]} · 3,0 / 4,5 мм")
add("patchkord-mpo-male-mpo-female",lambda v,c:trunk("male","female",v[3],v[4],d3,"Ø 3,0 мм",c,male_a=True),OM3,STD,
    lambda v:f"MPO male – MPO female · {v[1]} · {v[2]}")
add("kabel-konversijnyj-mpo-24-2-mpo-12",lambda v,c:conversion(v[3],v[4],d3,"Ø 3,0–4,5 мм",c),OM3,STD,
    lambda v:f"MPO-24 → 2 × MPO-12 · {v[1]} · {v[2]}")
add("patchkord-mpo-8-4-lc-duplex",lambda v,c:fanout(8,"LC",4,True,v[3],v[4],v[3],d3,"Ø 3,0 мм",c),SM_APC,STD,
    lambda v:f"MPO-8 → 4 × LC-дуплекс · {v[1]} · {v[2]}")
add("patchkord-mpo-12-6-lc-duplex",lambda v,c:fanout(12,"LC",6,True,v[3],v[4],v[3],d3,"Ø 3,0 / 4,5 мм",c),OM3,STD,
    lambda v:f"MPO-12 → 6 × LC-дуплекс · {v[1]} · {v[2]}")
add("patchkord-mpo-12-12-sc",lambda v,c:fanout(12,"SC",12,False,v[3],v[4],v[3],d3,"Ø 3,0 мм",c),SM_APC,STD,
    lambda v:f"MPO-12 → 12 × SC · {v[1]} · {v[2]}")
add("patchkord-mpo-16-8-lc-duplex",lambda v,c:fanout(16,"LC",8,True,v[3],v[4],v[3],d3,"Ø 3,0 мм",c),APC_ONLY[1],APC_ONLY,
    lambda v:f"MPO-16/APC → 8 × LC-дуплекс · {v[2]}")
add("patchkord-mpo-24-12-lc-duplex",lambda v,c:fanout(24,"LC",12,True,v[3],v[4],v[3],d45,"Ø 3,0 / 4,5 мм",c),OM4E,STD,
    lambda v:f"MPO-24 → 12 × LC-дуплекс · {v[1]} · {v[2]}")
add("shlejf-mpo-loopback",lambda v,c:loopback(v[3],v[4],c),OM3,STD,lambda v:f"шлейф MPO/{v[1]} · {v[2]}")

MAIN_CAP={
 "patchkord-mpo-8-mpo-8-3-0mm":"MPO-8 – MPO-8 · F–F · 3,0 мм",
 "patchkord-mpo-12-mpo-12-3-0mm":"MPO-12 – MPO-12 · F–F · 3,0 мм",
 "patchkord-mpo-12-mpo-12-4-5mm":"MPO-12 – MPO-12 · F–F · 4,5 мм",
 "patchkord-mpo-16-mpo-16-3-0mm":"MPO-16 – MPO-16 · F–F · APC · 3,0 мм",
 "patchkord-mpo-24-mpo-24":"MPO-24 – MPO-24 · F–F · 3,0 / 4,5 мм",
 "patchkord-mpo-male-mpo-female":"MPO-12/24 male – MPO-12/24 female",
 "kabel-konversijnyj-mpo-24-2-mpo-12":"MPO-24 → 2 × MPO-12 (Y-кабель)",
 "patchkord-mpo-8-4-lc-duplex":"MPO-8 → 4 × LC-дуплекс (fan-out)",
 "patchkord-mpo-12-6-lc-duplex":"MPO-12 → 6 × LC-дуплекс (fan-out)",
 "patchkord-mpo-12-12-sc":"MPO-12 → 12 × SC (fan-out)",
 "patchkord-mpo-16-8-lc-duplex":"MPO-16 → 8 × LC-дуплекс (fan-out)",
 "patchkord-mpo-24-12-lc-duplex":"MPO-24 → 12 × LC-дуплекс (fan-out)",
 "shlejf-mpo-loopback":"MPO-шлейф (loopback)",
}
n=0
for slug,p in P.items():
    open(f"{OUT}/{slug}.svg","w").write(p["fn"](p["main"],MAIN_CAP[slug])); n+=1
    photos=[]
    for v in p["variants"]:
        open(f"{VAR_DIR}/{slug}-{v[0]}.svg","w").write(p["fn"](v,p["vcap"](v))); n+=1
        photos.append({"image":f"/media/illustrations/patchkordy/{slug}-{v[0]}.svg","caption":f"{v[5]}, корпус MPO {v[6]}, {v[7]}"})
    if PRODUCTS_DIR:
        f=f"{PRODUCTS_DIR}/{slug}.json"
        if os.path.exists(f):
            d=json.load(open(f)); d["photos"]=photos
            json.dump(d,open(f,"w"),ensure_ascii=False,indent=2); open(f,"a").write("\n")
print(n)
