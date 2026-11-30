import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import doc
BR='CommScope (TE Connectivity, раніше Tyco Electronics Raychem) і MWTM є торговельними марками відповідних власників'
sizes=[('12/3',12,3),('25/8',25,8),('35/12',35,12),('50/16',50,16),('70/26',70,26),('90/36',90,36),('120/54',120,54),('164/80',164,80),('195/102',195,102)]
doc('mwtm/MWTM.html','MWTM. Опис','MWTM · Термоусаджувальна трубка','CommScope (TE Connectivity) · Захист і герметизація','MWTM','Термоусаджувальна трубка зі стінкою середньої товщини',
'''<div class="two" style="grid-template-columns:1.15fr 1fr;align-items:start">
<div><p class="lead">Термоусаджувальна трубка MWTM виготовлена з високоякісного зшитого поліолефіну та призначена для застосування в галузі зв’язку.</p>
<p>Трубка постачається без покриття (для використання як ізолятор), з термоплавким клейовим покриттям, яке забезпечує герметизацію та захист від механічних пошкоджень, а також з антикорозійним герметизувальним покриттям.</p>
<p>Під час нагрівання стандартним газовим пальником або іншим джерелом тепла трубка усаджується й набуває форми об’єкта, що захищається. Розплавлений термоплавкий клей заповнює всі западини та нерівності поверхні. Високий коефіцієнт усадки MWTM спрощує застосування та монтаж. Стандартні вироби випускаються різних діаметрів і довжин.</p></div>
<figure class="img" style="margin:0"><img src="img/mwtm.jpg" alt="MWTM" style="max-height:78mm"></figure></div>
<h2 class="s">Переваги</h2>
<div class="two"><ul class="ul">
<li>Швидко та просто встановлюється.</li>
<li>Термоплавкий клей забезпечує надзвичайно надійне зчеплення з металом і пластмасами.</li>
<li>Ефект «самовідновлення»: антикорозійний герметизувальний компаунд за короткий час покриває пошкоджену ділянку.</li></ul>
<ul class="ul">
<li>Стійка до впливу навколишнього середовища та хімікатів, зокрема ультрафіолетового випромінювання та лужних ґрунтів.</li>
<li>Економічна: високий коефіцієнт усадки зменшує кількість потрібних типорозмірів.</li>
<li>Термін зберігання не обмежений.</li></ul></div>
<div class="keep"><h2 class="s">Характеристики матеріалу</h2>
<p>Трубка виготовляється з модифікованого зшитого поліолефіну. Температура усадки близько 125&nbsp;°C.</p>
<table class="t tight"><thead><tr><th>Характеристика</th><th>Метод випробування</th><th class="r">Значення</th><th>Одиниця</th></tr></thead><tbody>
<tr><td>Межа міцності на розрив</td><td>ISO R527</td><td class="r">≥ 17</td><td>МПа</td></tr>
<tr><td>Відносне видовження під час розриву</td><td>ISO R527</td><td class="r">≥ 350</td><td>%</td></tr>
<tr><td>Морозостійкість</td><td>ISO 974</td><td class="r">до −40</td><td>°C</td></tr>
<tr class="g"><td colspan="4">Покриття: термоплавкий клей</td></tr>
<tr><td>Температура плавлення</td><td>ASTM E28</td><td class="r">100 ± 10</td><td>°C</td></tr>
<tr class="g"><td colspan="4">Покриття: антикорозійний герметизувальний компаунд</td></tr>
<tr><td>Температура плавлення</td><td>ASTM E28</td><td class="r">100 ± 10</td><td>°C</td></tr>
<tr><td>Водопоглинання</td><td>ISO 62</td><td class="r">1</td><td>%</td></tr></tbody></table></div>
<div class="keep"><h2 class="s">Розміри</h2>
<div class="two" style="grid-template-columns:1fr 1fr;align-items:start"><div>
<figure class="img" style="margin:0 0 3mm"><img src="img/mwtm-dim.jpeg" alt="" style="max-height:22mm"><figcaption>a: діаметр до усадки; b: діаметр після усадки</figcaption></figure>
<table class="t tight"><thead><tr><th>Типорозмір</th><th class="r">a (мін.), мм</th><th class="r">b (макс.), мм</th></tr></thead><tbody>'''+
''.join(f'<tr><td class="code">{n}</td><td class="r">{a}</td><td class="r">{b}</td></tr>' for n,a,b in sizes)+'''</tbody></table></div>
<div><p><b>Стандартні довжини:</b> 250, 500, 750, 1000, 1500 мм.</p>
<p>Максимальна усадка по довжині до 15%.</p>
<h3 style="margin-top:4mm">Приклад замовлення</h3>
<table class="t tight"><tbody>
<tr><td class="code">MWTM 164/80-XXX/U</td><td>без покриття</td></tr>
<tr><td class="code">MWTM 164/80-XXX/S</td><td>термоплавке клейове покриття</td></tr>
<tr><td class="code">MWTM 164/80-XXX/87</td><td>антикорозійний герметизувальний компаунд (мастика)</td></tr></tbody></table>
<p class="mute" style="font-size:8.8pt">XXX: обрана стандартна довжина.</p></div></div></div>''',BR)
