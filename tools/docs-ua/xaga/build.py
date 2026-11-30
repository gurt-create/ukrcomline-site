import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import doc
BR='CommScope (TE Connectivity, раніше Tyco Electronics Raychem) і XAGA є торговельними марками відповідних власників'
R=[('XAGA-1000C-45/8-350',45,8,350,35,'–','–','BOKT-1000-05')]
for s,a,b,ls,k in (('C-62/15',62,15,(250,350,500,650),(52,40,'–')),('C-92/30',92,30,(300,350,500,650),(82,70,58)),('-122/38',122,38,(300,500,650,900),(112,100,88)),
                   ('-160/55',160,55,(300,500,650,720,900),(142,130,118)),('-200/65',200,65,(500,720,900),(172,160,148))):
    for l in ls: R.append((f'XAGA-1000{s}-{l}',a,b,l,*k,'BOKT-1000-6' if a<=122 else 'BOKT-1000-7'))
doc('xaga/XAGA-1000.html','XAGA 1000-SU. Опис','XAGA 1000-SU · З’єднувальна муфта','CommScope (TE Connectivity) · Мідні мережі','XAGA 1000-SU','З’єднувальна муфта для телефонних кабелів під надлишковим тиском',
'''<figure class="img f" style="margin-top:5mm"><img src="img/xaga.jpg" alt="XAGA 1000" style="max-height:42mm"></figure>
<h2 class="s">Особливості</h2>
<div class="two"><ul class="ul">
<li>Високоякісна муфта для кабелів, що містяться під надлишковим тиском.</li>
<li>Призначена для підвісних кабелів, а також кабелів, прокладених безпосередньо в ґрунті та в кабельній каналізації.</li>
<li>Композитна структура термоусаджувального матеріалу забезпечує високу механічну міцність.</li>
<li>Широкий діапазон розмірів дає змогу застосовувати муфти на кабелях будь-якої ємності.</li>
<li>Для кабелів зі свинцевою, поліетиленовою, сталевою та алюмінієвою оболонкою.</li></ul>
<ul class="ul">
<li>Придатна для всіх стандартних типів з’єднувачів.</li>
<li>З кожного кінця до муфти можна підвести до 4 кабелів.</li>
<li>Муфта має форму манжети, тому зручна як під час будівництва нових, так і під час експлуатації наявних кабельних ліній.</li>
<li>Має змінний вентиль.</li>
<li>Термоплавкий клей спеціально призначений для муфт під надлишковим тиском.</li></ul></div>
<div class="two keep" style="align-items:start">
<div><h3>Комплект муфти XAGA-1000-SU</h3><figure class="img" style="margin:0 0 3mm"><img src="img/xaga-kit.jpg" alt="" style="max-height:26mm"></figure>
<p style="font-size:8.8pt">Термоусаджувальна манжета; металевий каркас; гнучкі застібки з нержавіючої сталі; стопорний хомут; самоклейна алюмінієва стрічка; гайка, пробка та клапан вентиля; провід для забезпечення безперервності екрана; серветки для протирання; алюмінієва фольга; смужка наждачного паперу; інструкція з монтажу.</p></div>
<div><h3>Розгалужувальний комплект BOKT</h3><figure class="img" style="margin:0 0 3mm"><img src="img/bokt.jpg" alt="" style="max-height:26mm"></figure>
<p style="font-size:8.8pt">Розгалужувальний затискач; серветка для протирання; смужка наждачного паперу; пластмасовий поясок; алюмінієва фольга; провід для забезпечення безперервності екрана; з’єднувач для проводу безперервності екрана.</p></div></div>'''+'''<div class="keep"><h2 class="s">Маркування муфт і основні розміри, мм</h2>
<div class="two" style="grid-template-columns:1fr 1fr;align-items:center;margin-bottom:2mm"><p class="mute" style="font-size:8.8pt;margin:0">Інформація для правильного вибору муфти. A: макс. діаметр зварного з’єднання (сростка); B: мін. діаметр одного кабелю; L: номінальна відстань між зрізами оболонок.</p>
<figure class="img" style="margin:0"><img src="img/xaga-dim.jpg" alt="" style="max-height:20mm"></figure></div>
<table class="t tight"><thead><tr><th rowspan="2">Маркування муфти</th><th class="r" rowspan="2">A</th><th class="r" rowspan="2">B</th><th class="r" rowspan="2">L</th><th class="c" colspan="3">Рекоменд. макс. сума діаметрів відгалужених кабелів</th><th rowspan="2">Розгалужувальний комплект</th></tr>
<tr><th class="r">2 каб.</th><th class="r">3 каб.</th><th class="r">4 каб.</th></tr></thead><tbody>'''+
''.join(f'<tr><td class="code">{a}</td>'+''.join(f'<td class="r">{x}</td>' for x in r[:-1])+f'<td class="code">{r[-1]}</td></tr>' for a,*r in R)+'''</tbody></table>
<p class="mute" style="font-size:8.6pt">Розгалужувальні комплекти BOKT-1000-6 і BOKT-1000-7 замовляються окремо.</p></div>
''',BR)
