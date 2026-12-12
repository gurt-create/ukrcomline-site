import math, sys, os
OUT=sys.argv[1]
C30=math.cos(math.pi/6); S30=0.5
def P(p): x,y,z=p; return ((x-y)*C30, (x+y)*S30 - z)

def shade(hexc,k):
    h=hexc.lstrip('#'); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    f=lambda v: max(0,min(255,int(v*k if k<1 else v+(255-v)*(k-1))))
    return f"#{f(r):02x}{f(g):02x}{f(b):02x}"

class Scene:
    def __init__(s): s.solids=[]
    def add(s,depth,polys): s.solids.append((depth,polys))
    def svg(s,cap):
        allpts=[P(p) for _,polys in s.solids for poly,_,_ in polys for p in poly]
        xs=[a for a,_ in allpts]; ys=[b for _,b in allpts]
        w=max(xs)-min(xs); h=max(ys)-min(ys); k=min(600/w,440/h)
        ox=400-(min(xs)+w/2)*k; oy=270-(min(ys)+h/2)*k
        out=[]
        for _,polys in sorted(s.solids,key=lambda t:t[0]):
            for poly,fill,stroke in polys:
                pts=" ".join(f"{P(p)[0]*k+ox:.1f},{P(p)[1]*k+oy:.1f}" for p in poly)
                out.append(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke or fill}" stroke-width="1" stroke-linejoin="round"/>')
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600"><rect width="800" height="600" fill="#fff"/>
{chr(10).join(out)}
<text x="400" y="550" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="26" font-weight="700" fill="#2c3136">{cap}</text>
<text x="400" y="584" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="18" font-style="italic" fill="#6f7882">Схематичне зображення</text></svg>'''

def box(sc,x0,x1,y0,y1,z0,z1,col,deco=None,edge=None):
    e=edge or shade(col,0.7)
    top=[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    fy=[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)]   # +y face (port face, left-front)
    fx=[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)]   # +x face (right-front)
    polys=[(top,shade(col,1.35),e),(fx,shade(col,0.72),e),(fy,col,e)]
    if deco: polys+=deco
    sc.add((x0+x1)/2+(y0+y1)/2+(z0+z1)/2,polys)

def rect_y(y,x0,x1,z0,z1,fill): return ([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],fill,None)
def circ_y(y,cx,cz,r,fill,n=36): return ([(cx+r*math.cos(t),y,cz+r*math.sin(t)) for t in [2*math.pi*i/n for i in range(n)]],fill,None)
def circ_z(z,cx,cy,r,fill,n=36): return ([(cx+r*math.cos(t),cy+r*math.sin(t),z) for t in [2*math.pi*i/n for i in range(n)]],fill,None)

def hull(pts):
    q=sorted(set(pts))
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in q:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(q):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]

def cyl_y(sc,cx,cz,r,y0,y1,col,threads=0,sides=40,face_deco=None):
    """cylinder along y; draws as one solid: hull of end polygons (in 3D we need 2D hull → we inverse by keeping 3D pts mapped)"""
    ring=lambda y:[(cx+r*math.cos(2*math.pi*i/sides),y,cz+r*math.sin(2*math.pi*i/sides)) for i in range(sides)]
    a=ring(y0); b=ring(y1)
    pts=a+b; m={P(p):p for p in pts}; h=hull(list(m.keys()))
    polys=[([m[k] for k in h],shade(col,0.85),shade(col,0.6))]
    for t in range(threads):
        yy=y0+(y1-y0)*(t+0.5)/threads
        polys.append(([(cx+r*math.cos(2*math.pi*i/sides),yy,cz+r*math.sin(2*math.pi*i/sides)) for i in range(sides//2-sides//8, sides+sides//8)],"none",shade(col,0.55)))
    polys.append((b,shade(col,1.1),shade(col,0.6)))
    if face_deco: polys+=face_deco(y1)
    sc.add(cx+(y0+y1)/2+cz,polys)

BLUE="#2a64c8"; GREEN="#1f9d55"; METAL="#a9b1ba"; DARK="#16191c"; CER="#f4f1ea"

def body_with_ports(sc,x0,x1,y0,y1,z0,z1,col,ports,kind):
    deco=[]
    for (px,pz,pw,ph) in ports:
        deco.append(rect_y(y1+0.01,px-pw/2,px+pw/2,pz-ph/2,pz+ph/2,DARK))
        if kind=="MPO":
            for i in range(12): deco.append(circ_y(y1+0.02,px-pw*0.4+i*pw*0.8/11,pz,0.35,"#e8e2d6",12))
        else:
            deco.append(circ_y(y1+0.02,px,pz,min(pw,ph)*0.22,CER,24)); deco.append(circ_y(y1+0.03,px,pz,min(pw,ph)*0.08,"#9a9a9a",16))
    box(sc,x0,x1,y0,y1,z0,z1,col,deco)

def flange_ears(sc,x0,x1,ym,z0,z1,col,ear=4.0,t=1.4):
    c=shade(col,0.95); zc=(z0+z1)/2
    box(sc,x0-ear,x0,ym-t/2,ym+t/2,z0,z1,c,[circ_y(ym+t/2+0.01,x0-ear/2,zc,0.9,"#ffffff",20)])
    box(sc,x1,x1+ear,ym-t/2,ym+t/2,z0,z1,c,[circ_y(ym+t/2+0.01,x1+ear/2,zc,0.9,"#ffffff",20)])

def std_adapter(kind):
    sc=Scene()
    # (width, height, length, ports(x,z,w,h) relative)
    if kind=="SC":  W,H,L=10,9.5,22; ports=[(W/2,H/2,5.2,6.4)]; col=BLUE
    if kind=="SC2": W,H,L=19.5,9.5,22; ports=[(W/2-4.8,H/2,5.2,6.4),(W/2+4.8,H/2,5.2,6.4)]; col=BLUE
    if kind=="LC1": W,H,L=6.4,7.2,18; ports=[(W/2,H/2,3.6,4.6)]; col=BLUE
    if kind=="LC2": W,H,L=10,9.5,18; ports=[(W/2-2.4,H/2,3.6,4.6),(W/2+2.4,H/2,3.6,4.6)]; col=BLUE
    if kind=="LC4": W,H,L=19.5,9.5,18; ports=[(W/2-7.2,H/2,3.6,4.6),(W/2-2.4,H/2,3.6,4.6),(W/2+2.4,H/2,3.6,4.6),(W/2+7.2,H/2,3.6,4.6)]; col=BLUE
    if kind=="MPO": W,H,L=19.5,9.5,22; ports=[(W/2,H/2,14,4.2)]; col="#3a3f45"
    ym=L/2
    # back part, flange, front part
    body_with_ports(sc,0,W,0,L,0,H,col,ports,kind)
    flange_ears(sc,0,W,ym,H*0.25,H*0.75,col)
    # latch slot on top
    return sc

def fc_side(sc,cx,cz,y0,y1,front):
    def deco(y):
        return [circ_y(y+0.01,cx,cz,2.2,DARK,30),circ_y(y+0.02,cx,cz,1.1,CER,20)]+[([(cx-0.35,y+0.02,cz+2.2),(cx+0.35,y+0.02,cz+2.2),(cx+0.35,y+0.02,cz+3.2),(cx-0.35,y+0.02,cz+3.2)],DARK,None)]
    cyl_y(sc,cx,cz,4.2,y0,y1,METAL,threads=0,face_deco=deco if front else None)

def fc_flange(sc,cx,cz,ym,s=13,t=1.6):
    holes=[circ_y(ym+t/2+0.01,cx+dx,cz+dz,0.9,"#ffffff",20) for dx in(-s/2+1.8,s/2-1.8) for dz in(-s/2+1.8,s/2-1.8)]
    box(sc,cx-s/2,cx+s/2,ym-t/2,ym+t/2,cz-s/2,cz+s/2,METAL,holes)

def st_side(sc,cx,cz,y0,y1,front):
    def deco(y): return [circ_y(y+0.01,cx,cz,2.2,DARK,30),circ_y(y+0.02,cx,cz,1.1,CER,20)]
    cyl_y(sc,cx,cz,3.6,y0,y1,METAL,threads=0,face_deco=deco if front else None)
    # bayonet pins
    sc.add(cx+cz+y1+0.5,[circ_y(y1-1.5,cx-3.9,cz,0.7,shade(METAL,0.6),12),circ_y(y1-1.5,cx+3.9,cz,0.7,shade(METAL,0.6),12)])

def hex_flange(sc,cx,cz,ym,r=6.5,t=2.2):
    ring=lambda y:[(cx+r*math.cos(math.pi/6+i*math.pi/3),y,cz+r*math.sin(math.pi/6+i*math.pi/3)) for i in range(6)]
    a=ring(ym-t/2); b=ring(ym+t/2); m={P(p):p for p in a+b}; h=hull(list(m.keys()))
    sc.add(cx+cz+ym,[([m[k] for k in h],shade(METAL,0.8),shade(METAL,0.55)),(b,shade(METAL,1.1),shade(METAL,0.55))])

def fc_fc():
    sc=Scene(); L=20; cx,cz=0,0
    fc_side(sc,cx,cz,0,L/2-0.8,False); fc_flange(sc,cx,cz,L/2); fc_side(sc,cx,cz,L/2+0.8,L,True); return sc
def st_st():
    sc=Scene(); L=20
    st_side(sc,0,0,0,L/2-1.1,False); hex_flange(sc,0,0,L/2); st_side(sc,0,0,L/2+1.1,L,True); return sc
def hybrid(front,back):
    sc=Scene(); L=24; ym=L/2
    # back side
    if back=="FC": fc_side(sc,0,0,ym-9,ym-0.8,False)
    elif back=="SC": box(sc,-5,5,0,ym,-4.75,4.75,BLUE)
    # flange
    if back=="FC" or front=="FC": fc_flange(sc,0,0,ym)
    else: flange_ears(sc,-5,5,ym,-2.4,2.4,BLUE)
    # front side
    y0=ym+0.8 if back=="FC" or front=="FC" else ym
    if front=="SC": body_with_ports(sc,-5,5,y0,L,-4.75,4.75,BLUE,[(0,0,5.2,6.4)],"SC")
    elif front=="LC": body_with_ports(sc,-3.2,3.2,y0,L-2,-3.6,3.6,BLUE,[(0,0,3.6,4.6)],"LC")
    return sc

items={
"sc-sc-simplex":(std_adapter("SC"),"SC–SC · симплекс"),
"sc-sc-duplex":(std_adapter("SC2"),"SC–SC · дуплекс"),
"lc-lc-simplex":(std_adapter("LC1"),"LC–LC · симплекс"),
"lc-lc-duplex":(std_adapter("LC2"),"LC–LC · дуплекс"),
"lc-lc-quad":(std_adapter("LC4"),"LC–LC · квадро"),
"mpo-mpo":(std_adapter("MPO"),"MPO/MTP – MPO/MTP"),
"fc-fc-simplex":(fc_fc(),"FC–FC · симплекс"),
"st-st-simplex":(st_st(),"ST–ST · симплекс"),
"sc-fc-simplex":(hybrid("SC","FC"),"SC–FC · гібридний"),
"lc-sc-simplex":(hybrid("LC","SC"),"LC–SC · гібридний"),
"lc-fc-simplex":(hybrid("LC","FC"),"LC–FC · гібридний"),
}
for k,(sc,cap) in items.items(): open(f"{OUT}/adapter-optychnyj-{k}.svg","w").write(sc.svg(cap))
print(len(items))
