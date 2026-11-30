"""Shared wrapper for flowing documents (render with render-flow.cjs)."""
import os
FIBRE='<div class="fibre">'+'<i></i>'*12+'</div>'
CONTACTS='''<div class="contacts"><div><h3>ТОВ «Укрком Лайн»</h3>
<p>04119, Київ, вул. Сім’ї Хохлових, 15</p>
<p>Відділ продажу: <b>+38 (044) 205-55-51</b>, <b>+38 (044) 205-55-58</b></p>
<p><b>sales@ukrcomline.com</b> · <b>ukrcomline.com.ua</b></p></div></div>'''
def mfr(brands):
    return (f'<div class="mfr">{brands}. Інформацію подано за матеріалами виробника. '
            'Технічні характеристики можуть змінюватися без попереднього повідомлення; актуальні дані уточнюйте у відділі продажу.</div>')
HERE=os.path.dirname(os.path.abspath(__file__))
# Manufacturer logo shown on the original document, cropped from it (Valeriy: logo only where the original had one).
LOGOS={'tyco':('8mm','FIST-GPS2_ MWTM QDF-E QDF-install-manual T2C-Install Tel-Splice VX VX-MD XAGA500 tools-AMP-STACK FOSC-400 MPO-MANUAL AMP-NETCONNECT-FOR-DATACENTERS'),
 'tyco-electronics':('5mm','BUDI2 FIST-GPS2 IFDB-M OCM5 SURE XAGA-1000 MPO-PlugGo MPO-CABLE-DATACENTERS AMP-Hi-D'),
 'te':('7mm','BUDI UCP MPO-LC_duplex MPO-cable-branch MPO-cable-connect MPO-casette'),
 'adc-krone':('10mm','RealFlex')}
def partner(path,up):
    """CommScope logo (file from Valeriy) on documents for CommScope products, i.e. those whose originals carried Tyco/TE/ADC KRONE logos."""
    name=os.path.splitext(os.path.basename(path))[0]
    if any(name in docs.split() for _,docs in LOGOS.values()):
        return f'<img class="partner" src="{up}brand/commscope-white.png" alt="CommScope">'
    return ''
def doc(path,title,foot,kicker,h1,sub,body,brands=None,contacts=True):
    depth=path.count('/')  # relative to tools/docs-ua
    up='../'*(depth)
    html=f'''<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>{title}</title>
<meta name="foot" content="{foot}"><link rel="stylesheet" href="{up}flow.css"></head><body>
<div class="cover sm"><div class="top"><img class="logo" src="{up}../../public/logo-light.png" alt="Укрком Лайн">{partner(path,up)}</div>
<div class="kicker">{kicker}</div><h1>{h1}</h1><div class="sub">{sub}</div></div>{FIBRE}
{body}
{mfr(brands) if brands else ''}
{CONTACTS if contacts else ''}
</body></html>'''
    full=os.path.join(os.path.dirname(os.path.abspath(__file__)),path)
    os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,'w').write(html); return full

def labelled(img,labels,cap='',style='',fs='7.4pt'):
    """Drawing with HTML labels; labels = [(x%, y%, text)] relative to the image box."""
    ls=''.join(f'<span style="left:{x}%;top:{y}%">{t}</span>' for x,y,t in labels)
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="lab" style="{style}"><div class="lab-box" style="font-size:{fs}"><img src="{img}" alt="">{ls}</div>{c}</figure>'
