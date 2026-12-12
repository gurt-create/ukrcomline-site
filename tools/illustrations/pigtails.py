import sys
OUTDIR=sys.argv[1]
src=open(sys.argv[2]).read(); sys.argv=[sys.argv[0],OUTDIR+"/_tmp"]
exec(src[:src.index("items={}")])
_svg=svg
def svg(body,cap):  # pigtail tails reach lower, so both caption lines sit a bit lower than on patchcords
    return _svg(body,cap).replace('y="550" text-anchor','y="564" text-anchor').replace('y="584" text-anchor','y="590" text-anchor')
TIA=["#1f5fbf","#f08a24","#2e9e4f","#8a5a2b","#8f979f","#ffffff","#d62f2f","#222222","#f2d23c","#8e44ad","#e46aa6","#3cc1c7"]
def buf(p,col,w):
    edge="#999" if col=="#ffffff" else "#00000040"
    return f'<path d="{p}" fill="none" stroke="{edge}" stroke-width="{w+2}" stroke-linecap="round"/><path d="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def pigtail(kind,col,w,cap,bufcol=YEL):
    g,e=placed(kind,400,40,col)
    p=f"M400,{e-4} C400,{e+150} 560,{e+60} 560,{e+170} C560,{e+260} 420,{e+230} 360,{e+250}"
    tip=f'<path d="M362,{e+250} L300,{e+262}" stroke="#cfd8dc" stroke-width="2.4" stroke-linecap="round"/>'
    return svg(buf(p,bufcol,w)+tip+g,cap)
def pigset(kind,cap):
    global SC_
    SC_=0.95; body=""; conns=""
    for i in range(12):
        x=135+i*48; g,e=placed(kind,x,40,BLUE if kind!="FC" else BLUE)
        conns+=g
        body+=buf(f"M{x},{e-4} C{x},{e+120} 400,{e+90} {380+i*3.5},{e+200}",TIA[i],5)
    body+=f'<rect x="368" y="{e+196}" width="64" height="26" rx="5" fill="#3a3f45"/>'
    body+=f'<path d="M400,{e+222} L400,{e+262}" stroke="#cfd8dc" stroke-width="10" stroke-linecap="round" stroke-dasharray="1 0"/>'
    SC_=1.55
    return svg(body+conns,cap)
def fanout(cap):
    global SC_
    SC_=1.2; body=""; g,e=placed("MPO",400,30,GREEN); SC_=1.55
    body+=buf(f"M400,{e-4} L400,{e+60}","#2c3136",16)
    for i in range(12):
        xe=180+i*40
        body+=buf(f"M400,{e+60} C400,{e+130} {xe},{e+110} {xe},{e+210}",TIA[i],5)
        body+=f'<path d="M{xe},{e+210} L{xe},{e+240}" stroke="#cfd8dc" stroke-width="2" />'
    body+=f'<rect x="384" y="{e+50}" width="32" height="44" rx="5" fill="#3a3f45"/>'
    return svg(body+g,cap)
items={
"pigtejl-sc-0-9mm":pigtail("SC",BLUE,6,"пігтейл SC · 0,9 мм"),
"pigtejl-lc-0-9mm":pigtail("LC",BLUE,6,"пігтейл LC · 0,9 мм"),
"pigtejl-fc-0-9mm":pigtail("FC",BLUE,6,"пігтейл FC · 0,9 мм"),
"pigtejl-st-0-9mm":pigtail("ST",BLUE,6,"пігтейл ST · 0,9 мм"),
"pigtejl-sc-apc-0-9mm":pigtail("SC",GREEN,6,"пігтейл SC/APC · 0,9 мм"),
"pigtejl-sc-2-0mm":pigtail("SC",BLUE,12,"пігтейл SC · 2,0 / 3,0 мм"),
"pigtejl-lc-2-0mm":pigtail("LC",BLUE,11,"пігтейл LC · 2,0 мм"),
"pigtejl-fc-2-0mm":pigtail("FC",BLUE,12,"пігтейл FC · 2,0 / 3,0 мм"),
"pigtejl-nabir-12-sc":pigset("SC","набір 12 пігтейлів SC · 0,9 мм"),
"pigtejl-nabir-12-lc":pigset("LC","набір 12 пігтейлів LC · 0,9 мм"),
"pigtejl-nabir-12-fc":pigset("FC","набір 12 пігтейлів FC · 0,9 мм"),
"pigtejl-mpo-fanout-12":fanout("MPO – 12 пігтейлів (fan-out)"),
}
for k,v in items.items(): open(f"{OUTDIR}/{k}.svg","w").write(v)
print(len(items))
