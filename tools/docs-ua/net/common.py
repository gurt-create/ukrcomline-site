import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import labelled
RED='#d71920'
def I(src,h='40mm',cap='',st=''):
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    ext='' if '.' in src else '.jpg'
    return f'<figure class="img" style="margin:0;{st}"><img src="img/{src}{ext}" alt="" style="max-height:{h}">{c}</figure>'
def C(x,y,t,st=''):
    return (x,y,f'<div style="transform:translateX(-50%);text-align:center;{st}">{t}</div>')
def L(src,labels,cap='',w='100%',fs='7pt'):
    return labelled(f'img/{src}',labels,cap=cap,style=f'margin:2mm auto 3mm;width:{w}',fs=fs)
def ul(*a): return '<ul class="ul">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def row(text,fig,ratio='1.4fr 1fr',al='center'):
    return f'<div class="two keep" style="grid-template-columns:{ratio};align-items:{al};margin-bottom:3mm"><div>{text}</div><div>{fig}</div></div>'
def tbl(head,rows,code=(-1,),r=(),hl=(),note=''):
    """rows: lists of cells; a cell wrapped as ('!',text) or in hl set is highlighted (shortest lead time)"""
    n=len(head)
    th=''.join(f'<th{" class=\"r\"" if i in r else ""}>{h}</th>' for i,h in enumerate(head))
    def td(i,c):
        k=[]
        if isinstance(c,tuple): c=c[1]; k.append('hl')
        elif c in hl: k.append('hl')
        if i in r: k.append('r')
        if i in code or i-n in code: k.append('code')
        return f'<td class="{" ".join(k)}">{c}</td>' if k else f'<td>{c}</td>'
    tr=''.join('<tr>'+''.join(td(i,c) for i,c in enumerate(row))+'</tr>' for row in rows)
    nt=f'<p class="mute" style="font-size:7.8pt;margin:-2mm 0 3mm">{note}</p>' if note else ''
    return f'<table class="t tight"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>{nt}'
def ht(html_head,rows,code=(-1,),r=(),hl=()):
    """table with custom thead html"""
    n=max(len(x) for x in rows)
    def td(i,c):
        k=[]
        if isinstance(c,tuple): c=c[1]; k.append('hl')
        elif c in hl: k.append('hl')
        if i in r: k.append('r')
        if i in code or i-n in code: k.append('code')
        return f'<td class="{" ".join(k)}">{c}</td>' if k else f'<td>{c}</td>'
    tr=''.join('<tr>'+''.join(td(i,c) for i,c in enumerate(row))+'</tr>' for row in rows)
    return f'<table class="t tight"><thead>{html_head}</thead><tbody>{tr}</tbody></table>'
def lengths(pairs,hl=(),cols=4,head=('Y-…-X','Довжина')):
    n=(len(pairs)+cols-1)//cols
    out=[]
    for k in range(cols):
        part=pairs[k*n:(k+1)*n]
        if not part: continue
        out.append(f'<table class="t tight"><thead><tr><th>{head[0]}</th><th class="r">{head[1]}</th></tr></thead><tbody>'+''.join(
            f'<tr><td class="code{" hl" if c in hl else ""}">{c}</td><td class="r{" hl" if c in hl else ""}">{l}</td></tr>' for c,l in part)+'</tbody></table>')
    return f'<div class="lens" style="display:grid;grid-template-columns:repeat({cols},1fr);gap:2.5mm">'+''.join(out)+'</div>'
def note(t,h='Примітка'): return f'<div class="ex"><b>{h}.</b> {t}</div>'
H=lambda t:f'<h2 class="s">{t}</h2>'
H3=lambda t:f'<h3>{t}</h3>'
HLNOTE='Кольором виділено номери для замовлення з найкоротшим терміном постачання.'
COLOR=lambda c='чорний (RAL 9005)':f'<p class="mute" style="font-size:8.4pt;margin:0 0 1mm">Колір: {c}</p>'
D,N,HT,PK='Опис','Номер для замовлення','Висота','Упаковка, шт.'
# standard Y-X / A-B length codes used for MPO trunks
YX=[('0-5','5 м'),('1-0','10 м'),('1-5','15 м'),('2-0','20 м'),('2-5','25 м'),('3-0','30 м'),('3-5','35 м'),('4-0','40 м'),('4-5','45 м'),('5-0','50 м'),
    ('5-5','55 м'),('6-0','60 м'),('6-5','65 м'),('7-0','70 м'),('7-5','75 м'),('8-0','80 м'),('8-5','85 м'),('9-0','90 м'),('9-5','95 м')]
AB=[('9-9','100 м'),('1-0','110 м'),('2-0','120 м'),('3-0','130 м'),('4-0','140 м'),('4-5','150 м'),('5-0','160 м'),('5-5','170 м'),('6-0','180 м'),('6-5','190 м'),
    ('7-0','200 м'),('7-1','210 м'),('7-2','220 м'),('7-3','230 м'),('7-4','240 м'),('7-5','250 м'),('7-6','260 м'),('7-7','270 м'),('7-8','280 м'),('7-9','290 м'),
    ('8-0','300 м'),('8-1','320 м'),('8-2','340 м'),('8-3','360 м'),('8-4','380 м'),('8-5','400 м'),('8-6','420 м'),('8-7','440 м'),('8-8','460 м'),('8-9','480 м'),('9-0','500 м')]
def trunk_lengths():
    return ('<p class="mute" style="font-size:8.4pt;margin:1mm 0">Довжини від 5 до 95 м (код Y-…-X):</p>'+lengths(YX,hl=('1-0','2-0','3-0'),cols=5)+
            '<p class="mute" style="font-size:8.4pt;margin:1mm 0">Довжини від 100 до 500 м (код A-…-B):</p>'+lengths(AB,head=('A-…-B','Довжина'),cols=7)+
            '<p class="mute" style="font-size:8pt;margin-top:-1mm">Інші довжини доступні на запит.</p>')
