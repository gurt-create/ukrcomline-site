"""Ukrainian redraws of the TIA-942 and ISO/IEC 24764 data-centre diagrams (inline SVG)."""
INK='#0f2747'; BLUE='#3d4f8f'
def T(x,y,lines,size=15,anchor='middle',weight=400,fill=INK,lh=1.2):
    """lines: list of str or (str,weight,size)"""
    out=[];dy=0
    for l in lines:
        if isinstance(l,tuple): s,w,sz=l
        else: s,w,sz=l,weight,size
        out.append(f'<text x="{x}" y="{y+dy}" text-anchor="{anchor}" font-weight="{w}" font-size="{sz}" fill="{fill}">{s}</text>'); dy+=sz*lh
    return ''.join(out)
def box(x0,y0,x1,y1,lines,top=None):
    n=sum((l[2] if isinstance(l,tuple) else 13)*1.2 for l in lines)
    ty=top if top is not None else (y0+y1)/2-n/2+11
    return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#fff" stroke="{INK}" stroke-width="3"/>'+T((x0+x1)/2,ty,lines,13)
def L(x0,y0,x1,y1,w=3,extra=''): return f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{INK}" stroke-width="{w}" {extra}/>'
def svg(vb,body): return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;font-family:Inter,sans-serif;display:block">{body}</svg>'
B=lambda s,sz=15:(s,700,sz)
HC=lambda x,y:T(x,y,['Горизонтальні кабелі'],12,'start',600)
def hda(x0,y0,x1,y1): return box(x0,y0,x1,y1,[B('Зона горизонтального',13),B('розподілу',13),'(комутатори','LAN/SAN/KVM)'])
def eda(x0,y0,x1,y1): return box(x0,y0,x1,y1,[B('Зона розміщення',13),B('обладнання',13),'(стійка/шафа)'])
def tia():
    b=f'<polygon points="293,168 995,168 995,712 8,712 8,372 293,372" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="10 7"/>'
    b+=T(985,205,[('Машинний',700,24),('зал',700,24)],anchor='end',fill=BLUE)
    b+=L(310,32,377,32)+L(600,32,665,32)+T(305,37,[B('Провайдери доступу',17)],anchor='end')+T(670,37,[B('Провайдери доступу',17)],anchor='start')
    b+=L(489,120,489,230)+T(500,198,['Магістральні кабелі'],12,'start',600)
    b+=box(377,8,600,120,[B('Вхідне приміщення',17),'(обладнання операторів,','точка розмежування)'])
    b+=L(137,180,137,230)+T(150,210,['Горизонтальні кабелі'],12,'start',600)
    b+=box(18,70,252,180,[B('Офіси, операційний',16),B('центр, допоміжні',16),B('приміщення',16)])
    b+=L(255,287,377,287)+T(316,276,['Магістральні'],12,'middle',600)+T(316,306,['кабелі'],12,'middle',600)
    b+=box(18,230,255,340,[B('Телекомунікаційне',16),B('приміщення',16),'(комутатори LAN офісу','й операційного центру)'])
    b+=box(377,230,600,340,[B('Головна зона розподілу',16),'(маршрутизатори, магістральні','комутатори LAN/SAN, АТС,','мультиплексори M13)'])
    for (sx,ex,ey) in [(415,205,445),(465,400,482),(515,605,486),(565,780,482)]: b+=L(sx,340,ex,ey)
    b+=T(668,362,['Магістральні кабелі'],12,'start',600)
    ar='marker-end="url(#a)"'
    for ex,ey in [(330,388),(440,413),(560,414),(670,405)]: b+=L(665,368,ex,ey,1.2,ar)
    b+=hda(33,395,205,482)+L(120,482,120,538)+HC(130,515)+box(33,538,210,568,[B('Зональний розподіл',13)],top=558)+L(120,568,120,600)+HC(130,588)+eda(33,600,210,688)
    for x0,y0,x1 in [(302,482,477),(528,486,702),(745,482,919)]:
        mx=(x0+x1)/2-25; b+=hda(x0,y0,x1,y0+86)+L(mx,y0+86,mx,y0+118)+HC(mx+10,y0+106)+eda(x0,y0+118,x1,y0+206)
    defs=f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>'
    return svg('0 0 1000 720',defs+b)
def iso():
    b=''
    def circ(cx,cy,r=37): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="3.5"/>'
    b+=L(175,63,326,118)+L(175,157,326,118)
    b+=circ(148,63)+L(175,38,175,88)+T(130,70,[B('ENI',15)])+circ(148,157)+L(175,132,175,182)
    for cx,lab in [(362,'MD'),(535,'ZD')]:
        b+=circ(cx,118,38)+L(cx-17,100,cx-17,136)+L(cx+17,100,cx+17,136)+L(cx-11,106,cx+11,130)+L(cx-11,130,cx+11,106)+T(cx,68,[B(lab,15)])
    b+=L(400,118,497,118)+L(573,118,678,118)+f'<circle cx="686" cy="118" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'+L(694,118,790,118,4)
    b+=f'<rect x="788" y="95" width="9" height="46" fill="{INK}"/><rect x="797" y="108" width="18" height="20" fill="#fff" stroke="{INK}" stroke-width="2"/>'+L(815,118,858,118,2)
    b+=f'<rect x="858" y="108" width="17" height="20" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="875" y="85" width="90" height="65" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b+=T(686,68,[B('LDP',15)])+T(793,62,[B('EO',15)])+T(920,123,[B('EQP',15)])
    for x in (175,343,510,797,883): b+=L(x,205,x,300,1.5)
    b+=L(175,350,175,205,1.5)+L(795,350,795,205,1.5)
    ar='marker-end="url(#a)" marker-start="url(#a)"'
    for a,c in [(175,343),(343,510),(510,797),(797,883)]: b+=L(a+3,215,c-3,215,1.5,ar)
    b+=L(178,342,792,342,1.5,ar)
    b+=T(12,222,['Розподільник','згідно з','ISO/IEC 11801'],14,'start',600)
    b+=T(259,240,['Підсистема','кабелів','мережевого','доступу'],14)+T(426,240,['Підсистема','кабелів','головного','розподілу'],14)
    b+=T(653,240,['Підсистема кабелів','зонального розподілу'],14)+T(840,240,['Кабелі','обладнання'],14)+T(485,334,['Загальна кабельна система'],14,weight=600)
    defs=f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>'
    return svg('0 0 1000 376',defs.replace('id="a"','id="b"')+b.replace('url(#a)','url(#b)'))
