import json, os, sys
OUT=sys.argv[1]
os.makedirs(OUT,exist_ok=True)
BLUE="#2a64c8"; BLUE_D="#1d4a96"; GREEN="#20a05a"; GREEN_D="#167340"; YEL="#f1c232"; YEL_D="#c99a12"
BLK="#2c3136"; BLK_L="#4a5158"; GREY="#a7afb8"; GREY_D="#6f7882"; CER="#f4f1ea"; AQUA="#3cc1c7"

def svg(body,cap):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
<defs>
<linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>
<pattern id="arm" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><rect width="14" height="14" fill="{GREY_D}"/><rect width="6" height="14" fill="{GREY}"/></pattern>
</defs>
<rect width="800" height="600" fill="#fff"/>
{body}
<text x="400" y="550" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="26" font-weight="700" fill="#2c3136">{cap}</text>
<text x="400" y="584" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="18" font-style="italic" fill="#6f7882">Схематичне зображення</text>
</svg>'''

def rect(x,y,w,h,fill,rx=3,extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#sh)"/>'

def boot(x0,y,d,L,h0,h1,fill):
    # tapered boot from x0 extending L in direction d (d=+1 → toward right is the cable side)
    x1=x0+d*L
    pts=f"{x0},{y-h0/2} {x1},{y-h1/2} {x1},{y+h1/2} {x0},{y+h0/2}"
    ribs="".join(f'<line x1="{x0+d*L*k/6}" y1="{y-(h0-(h0-h1)*k/6)/2+2}" x2="{x0+d*L*k/6}" y2="{y+(h0-(h0-h1)*k/6)/2-2}" stroke="#000" stroke-opacity=".18" stroke-width="2"/>' for k in range(1,6))
    return f'<polygon points="{pts}" fill="{fill}"/>'+ribs

def conn(kind,x,y,d,col,ring="#c0392b"):
    """Connector with tip at x pointing away (d=-1: tip on the left, cable goes right). Returns (svg, cable_x)."""
    s=""; p=lambda a: x - d*a  # position 'a' px from tip toward cable side... tip at x, cable side is x - d*a? define: d=-1 tip left so cable side is +x
    cx=lambda a: x + (-d)*a
    def R(a0,a1,yy,h,fill,rx=3):
        xa,xb=sorted((cx(a0),cx(a1))); return rect(xa,yy-h/2,xb-xa,h,fill,rx)
    if kind=="LC":
        s+=R(0,16,y,9,CER,2)+R(14,62,y,26,col)+f'<polygon points="{cx(20)},{y-13} {cx(54)},{y-27} {cx(58)},{y-22} {cx(30)},{y-13}" fill="{col}"/>'
        s+=boot(cx(62),y,-d,66,22,12,col); end=cx(128)
    elif kind=="SC":
        s+=R(0,16,y,11,CER,2)+R(12,86,y,40,col,4)+R(22,78,y,26,"#000\" fill-opacity=\".12",2)
        s+=boot(cx(86),y,-d,70,26,13,col); end=cx(156)
    elif kind=="FC":
        s+=R(0,16,y,10,CER,2)+R(12,56,y,44,GREY,4)+"".join(f'<line x1="{cx(16+k*6)}" y1="{y-20}" x2="{cx(16+k*6)}" y2="{y+20}" stroke="{GREY_D}" stroke-width="2"/>' for k in range(7))
        s+=R(56,84,y,28,BLK_L,3)+boot(cx(84),y,-d,64,22,12,col); end=cx(148)
    elif kind=="ST":
        s+=R(0,16,y,10,CER,2)+R(12,58,y,40,GREY,6)+f'<rect x="{min(cx(24),cx(40))}" y="{y-20}" width="16" height="8" fill="{GREY_D}"/>'
        s+=boot(cx(58),y,-d,66,22,12,col); end=cx(124)
    elif kind=="HSC":  # hardened SC/APC
        s+=R(0,20,y,14,CER,2)+R(14,40,y,46,GREEN,4)+R(36,120,y,62,BLK,8)+"".join(f'<line x1="{cx(44+k*7)}" y1="{y-28}" x2="{cx(44+k*7)}" y2="{y+28}" stroke="{BLK_L}" stroke-width="3"/>' for k in range(6))
        s+=R(120,132,y,54,ring,3)+boot(cx(132),y,-d,56,34,16,BLK); end=cx(188)
    elif kind=="HMSC":
        s+=R(0,20,y,14,CER,2)+R(14,40,y,40,GREEN,4)+R(36,104,y,48,BLK,14)+R(104,116,y,44,GREY,3)+boot(cx(116),y,-d,56,30,16,BLK); end=cx(172)
    elif kind=="HLC2":  # hardened LC duplex (ODVA)
        s+=R(0,18,y-9,8,CER,2)+R(0,18,y+9,8,CER,2)+R(12,44,y,46,BLUE,4)+R(40,128,y,66,BLK,10)+R(128,140,y,58,GREY,3)
        s+="".join(f'<line x1="{cx(50+k*7)}" y1="{y-30}" x2="{cx(50+k*7)}" y2="{y+30}" stroke="{BLK_L}" stroke-width="3"/>' for k in range(6))
        s+=boot(cx(140),y,-d,60,40,20,BLK); end=cx(200)
    elif kind=="MPO":
        s+=R(0,14,y,30,"#e8e2d6",2)+R(10,88,y,52,col,4)+R(88,104,y,40,"#000\" fill-opacity=\".25",3)
        s+=boot(cx(104),y,-d,66,34,18,col); end=cx(170)
    return s,end

def ucable(xa,ya,xb,yb,bottom):
    return f"M{xa},{ya} C{xa},{bottom} {xb},{bottom} {xb},{yb}"

def cable(p,kind,w):
    if kind=="indoor": return f'<path d="{p}" fill="none" stroke="{YEL_D}" stroke-width="{w+3}" stroke-linecap="round"/><path d="{p}" fill="none" stroke="{YEL}" stroke-width="{w}" stroke-linecap="round"/>'
    if kind=="round": return f'<path d="{p}" fill="none" stroke="#111" stroke-width="{w+3}"/><path d="{p}" fill="none" stroke="{BLK}" stroke-width="{w}"/><path d="{p}" fill="none" stroke="#fff" stroke-opacity=".14" stroke-width="{w/3}"/>'
    if kind=="flat": return f'<path d="{p}" fill="none" stroke="#111" stroke-width="{w+3}"/><path d="{p}" fill="none" stroke="{BLK_L}" stroke-width="{w}"/><path d="{p}" fill="none" stroke="#15181b" stroke-width="{w*0.45}"/><path d="{p}" fill="none" stroke="{BLK_L}" stroke-width="2"/>'
    if kind=="armored": return f'<path d="{p}" fill="none" stroke="{BLK}" stroke-width="{w+5}"/><path d="{p}" fill="none" stroke="{GREY}" stroke-width="{w}" stroke-dasharray="5 4"/>'
    raise ValueError(kind)

SC_=1.55
def placed(kind,X,TY,col):
    g,end=conn(kind,0,0,-1,col)
    return f'<g transform="translate({X},{TY}) rotate(90) scale({SC_})">{g}</g>', TY+end*SC_

def patchcord(a,b,col_a,col_b,ckind,w,duplex=False,cap=""):
    TY=40; xs_a=[250] if not duplex else [222,278]; xs_b=[550] if not duplex else [522,578]
    conns=""; cab=""
    if not duplex:
        for xa,xb,bot in [(xs_a[0],xs_b[-1],525)]:
            ga,ea=placed(a,xa,TY,col_a); gb,eb=placed(b,xb,TY,col_b)
            conns+=ga+gb
            cab+=cable(ucable(xa,ea-4,xb,eb-4,bot),ckind,w)
    else:
        off=(w+3)/2; ca,cb=sum(xs_a)/2,sum(xs_b)/2; bot=500
        gs=[placed(a,x,TY,col_a) for x in xs_a]+[placed(b,x,TY,col_b) for x in xs_b]
        conns+="".join(g for g,_ in gs)
        ea=max(e for _,e in gs[:2])-4; eb=max(e for _,e in gs[2:])-4; yj=max(ea,eb)+70
        # outer: A left -> B right; inner: A right -> B left
        for (xa,xb,sgn) in [(xs_a[0],xs_b[1],-1),(xs_a[1],xs_b[0],1)]:
            pa=ca+sgn*off; pb=cb-sgn*off; b2=bot-sgn*off/0.75
            path=(f"M{xa},{ea} C{xa},{ea+40} {pa},{yj-40} {pa},{yj} "
                  f"C{pa},{b2} {pb},{b2} {pb},{yj} C{pb},{yj-40} {xb},{eb+40} {xb},{eb}")
            cab+=cable(path,ckind,w)
    clip=""
    if duplex and a=="LC": clip+=f'<rect x="196" y="{TY+30}" width="108" height="46" rx="6" fill="{col_a}" fill-opacity=".55"/>'
    if duplex and b=="LC": clip+=f'<rect x="496" y="{TY+30}" width="108" height="46" rx="6" fill="{col_b}" fill-opacity=".55"/>'
    return svg(cab+conns+clip,cap)

def face(kind,cx,cy,col):
    s=""
    if kind in("SC","SC2","LC1","LC2","LC4","MPO"):
        W={"SC":96,"SC2":176,"LC1":70,"LC2":96,"LC4":176,"MPO":176}[kind]; H=110 if kind!="LC1" else 88
        s+=rect(cx-W/2-34,cy-14,W+68,28,col,6).replace(f'fill="{col}"',f'fill="{col}" fill-opacity=".75"')
        for fx in (cx-W/2-20,cx+W/2+20): s+=f'<circle cx="{fx}" cy="{cy}" r="7" fill="#fff"/>'
        s+=rect(cx-W/2,cy-H/2,W,H,col,8)
        if kind=="SC": ports=[(cx,58,70)]
        elif kind=="SC2": ports=[(cx-42,58,70),(cx+42,58,70)]
        elif kind=="LC1": ports=[(cx,34,40)]
        elif kind=="LC2": ports=[(cx-21,34,40),(cx+21,34,40)]
        elif kind=="LC4": ports=[(cx-63,34,40),(cx-21,34,40),(cx+21,34,40),(cx+63,34,40)]
        else: ports=[(cx,120,40)]
        for px,pw,ph in ports:
            s+=f'<rect x="{px-pw/2}" y="{cy-ph/2}" width="{pw}" height="{ph}" rx="4" fill="#1a1d21"/>'
            if kind=="MPO": s+="".join(f'<circle cx="{px-44+k*8}" cy="{cy}" r="2.6" fill="#e8e2d6"/>' for k in range(12))
            else: s+=f'<circle cx="{px}" cy="{cy}" r="{9 if pw>40 else 7}" fill="{CER}"/><circle cx="{px}" cy="{cy}" r="3" fill="#bbb"/>'
    elif kind=="FC":
        s+=rect(cx-70,cy-70,140,140,GREY,10)
        for fx,fy in((-50,-50),(50,-50),(-50,50),(50,50)): s+=f'<circle cx="{cx+fx}" cy="{cy+fy}" r="8" fill="#fff"/>'
        s+=f'<circle cx="{cx}" cy="{cy}" r="44" fill="{GREY_D}"/><circle cx="{cx}" cy="{cy}" r="36" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="3 3"/><circle cx="{cx}" cy="{cy}" r="22" fill="#1a1d21"/><circle cx="{cx}" cy="{cy}" r="9" fill="{CER}"/><rect x="{cx-3}" y="{cy-30}" width="6" height="10" fill="#1a1d21"/>'
    elif kind=="ST":
        s+=f'<polygon points="{" ".join(f"{cx+66*__import__("math").cos(a*3.14159/3)},{cy+66*__import__("math").sin(a*3.14159/3)}" for a in range(6))}" fill="{GREY}"/>'
        s+=f'<circle cx="{cx}" cy="{cy}" r="42" fill="{GREY_D}"/><circle cx="{cx}" cy="{cy}" r="24" fill="#1a1d21"/><circle cx="{cx}" cy="{cy}" r="9" fill="{CER}"/><circle cx="{cx-42}" cy="{cy}" r="6" fill="{GREY}"/><circle cx="{cx+42}" cy="{cy}" r="6" fill="{GREY}"/>'
    return s

def label(x,y,t): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="24" font-weight="700" fill="#6f7882">{t}</text>'

def adapter(a,b,cap):
    ka={"SC":"SC","SC2":"SC2","LC1":"LC1","LC2":"LC2","LC4":"LC4","FC":"FC","ST":"ST","MPO":"MPO"}
    col=BLUE if a!="MPO" else GREEN
    if a==b:
        body=f'<g transform="translate(400,255) scale(2.1) translate(-400,-250)">'+face(a,400,250,col)+'</g>'
    else:
        body=(f'<g transform="translate(205,240) scale(1.55) translate(-230,-250)">'+face(a,230,250,col)+'</g>'
              f'<g transform="translate(595,240) scale(1.55) translate(-570,-250)">'+face(b,570,250,col)+'</g>'
              +label(205,420,"сторона A")+label(595,420,"сторона B"))+'<path d="M370,240 h60 m-14,-12 l14,12 l-14,12 M370,240 m14,-12 l-14,12 l14,12" stroke="#a7afb8" stroke-width="4" fill="none"/>'
    return svg(body,cap)

items={}
# ---- indoor
for a,b,t,j in [("LC","LC","SX","2,0"),("SC","SC","SX","2,0"),("SC","SC","SX","3,0"),("FC","FC","SX","2,0"),("FC","FC","SX","3,0"),
("LC","SC","SX","2,0"),("LC","SC","SX","3,0"),("LC","FC","SX","2,0"),("LC","FC","SX","3,0"),("SC","FC","SX","2,0"),("SC","FC","SX","3,0"),
("LC","LC","DX","2,0"),("SC","SC","DX","2,0"),("SC","SC","DX","3,0"),("LC","SC","DX","2,0"),("LC","SC","DX","3,0")]:
    slug=f"patchkord-{a.lower()}-{b.lower()}-{'simplex' if t=='SX' else 'duplex'}-{j.replace(',','-')}mm"
    cap=f"{a}–{b} · {'симплекс' if t=='SX' else 'дуплекс'} · {'' if t=='SX' else '2×'}{j} мм"
    items[slug]=patchcord(a,b,BLUE,BLUE,"indoor",10 if j=="2,0" else 15,t=="DX",cap)
# ---- outdoor
P="patchkord-zovnishnij-"
items[P+"sc-sc-drop"]=patchcord("SC","SC",GREEN,GREEN,"flat",18,cap="SC–SC · drop-кабель 2×3 мм")
items[P+"lc-sc-drop"]=patchcord("LC","SC",GREEN,GREEN,"flat",18,cap="LC–SC · drop-кабель 2×3 мм")
items[P+"lc-lc-drop"]=patchcord("LC","LC",BLUE,BLUE,"flat",18,cap="LC–LC · drop-кабель 2×3 мм")
items[P+"fc-drop"]=patchcord("FC","SC",BLUE,BLUE,"flat",18,cap="FC – FC/SC/LC · drop-кабель 2×3 мм")
items[P+"sc-sc-round-drop"]=patchcord("SC","SC",GREEN,GREEN,"round",15,cap="SC–SC · круглий drop-кабель")
items[P+"lc-sc-round-drop"]=patchcord("LC","SC",GREEN,GREEN,"round",16,cap="LC–SC · круглий drop-кабель")
items[P+"sc-sc-armored"]=patchcord("SC","SC",BLUE,BLUE,"armored",14,cap="SC–SC · броньований 3,0 мм")
items[P+"lc-lc-armored"]=patchcord("LC","LC",BLUE,BLUE,"armored",14,cap="LC–LC · броньований 3,0 мм")
items[P+"lc-sc-armored"]=patchcord("LC","SC",BLUE,BLUE,"armored",14,cap="LC–SC · броньований 3,0 мм")
items[P+"fc-armored"]=patchcord("FC","FC",BLUE,BLUE,"armored",14,cap="FC – FC/LC/SC · броньований 3,0 мм")
items[P+"hardened-sc-apc-sc-apc"]=patchcord("HSC","SC",GREEN,GREEN,"round",16,cap="посилений SC/APC – SC/APC")
items[P+"hardened-sc-apc-hardened-sc-apc"]=patchcord("HSC","HSC",GREEN,GREEN,"round",16,cap="посилений SC/APC – посилений SC/APC")
items[P+"hardened-mini-sc-sc-apc"]=patchcord("HMSC","SC",GREEN,GREEN,"round",16,cap="посилений Mini-SC – SC/APC")
items[P+"hardened-mpo"]=patchcord("MPO","MPO",GREEN,GREEN,"round",20,cap="посилений MPO – MPO · 12 волокон")
items[P+"ftta-odva-lc-duplex"]=patchcord("HLC2","LC",BLUE,BLUE,"round",20,cap="посилений LC-дуплекс (ODVA) – LC-дуплекс")
items[P+"ftta-lc-duplex-breakout"]=patchcord("LC","LC",BLUE,BLUE,"round",20,duplex=True,cap="LC-дуплекс – LC-дуплекс · FTTA")
# ---- adapters
A="adapter-optychnyj-"
for sl,a,b,cap in [("sc-sc-simplex","SC","SC","SC–SC · симплекс"),("sc-sc-duplex","SC2","SC2","SC–SC · дуплекс"),("lc-lc-simplex","LC1","LC1","LC–LC · симплекс"),
("lc-lc-duplex","LC2","LC2","LC–LC · дуплекс"),("lc-lc-quad","LC4","LC4","LC–LC · квадро"),("fc-fc-simplex","FC","FC","FC–FC · симплекс"),
("st-st-simplex","ST","ST","ST–ST · симплекс"),("mpo-mpo","MPO","MPO","MPO/MTP – MPO/MTP"),("sc-fc-simplex","SC","FC","SC–FC · гібридний"),
("lc-sc-simplex","LC1","SC","LC–SC · гібридний"),("lc-fc-simplex","LC1","FC","LC–FC · гібридний")]:
    items[A+sl]=adapter(a,b,cap)
for k,v in items.items(): open(f"{OUT}/{k}.svg","w").write(v)
print(len(items))
