import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import doc
R='за запитом'
rows=[('1×2','12','–'),('2×2','8','–'),('1×3','6','–'),('1×4','4','6'),('2×4','4','6'),('1×5','3','–'),('1×6',R,'–'),('2×6',R,'–'),
('1×8','–','4'),('2×8','–','3'),('1×10',R,'–'),('2×10',R,'–'),('1×12',R,'–'),('2×12',R,'–'),('1×16','–','2'),('2×16','–','2'),('1×32','–','1'),('2×32','–','1')]
tbl=''.join(f'<tr><td>{a}</td><td class="c">{b}</td><td class="c">{c}</td></tr>' for a,b,c in rows)
doc('ocm5/OCM5.html','OCM5. Опис','OCM5 · Опис виробу','CommScope (TE Connectivity) · Оптичні розгалужувачі','OCM5','Модуль з інтегрованими широкосмуговими оптичними розгалужувачами',
f'''<div class="two" style="align-items:center;margin-bottom:2mm"><p class="lead" style="margin:0">Одномодові широкосмугові оптичні розгалужувачі розділяють і об’єднують світловий сигнал. Розгалужувачі інтегровано в компактний модуль OCM, тому їх легко застосовувати в розподільних шафах серії CSX-2. Широкий вибір коефіцієнтів поділу сигналу та типів конекторів забезпечує гнучкість застосування.</p>
<figure class="img f" style="margin:0"><img src="img/ocm5.png" alt="OCM5" style="max-height:58mm"></figure></div>
<h2 class="s">Переваги</h2>
<div class="two"><ul class="ul">
<li>Стабільні оптичні характеристики</li><li>Низькі оптичні втрати</li><li>Низька поляризаційна чутливість</li></ul>
<ul class="ul"><li>Добрий захист від механічних пошкоджень</li><li>Швидке та легке встановлення</li><li>Невикористані оптичні порти захищені від потрапляння бруду</li></ul></div>
<p>Для низьких коефіцієнтів поділу сигналу розгалужувачі виготовляються за технологією FBT (зварна біконічна конусна). Для вищих коефіцієнтів поділу використовуються розгалужувачі, виготовлені за планарною хвилевідною технологією.</p>
<p>Виріб можна встановлювати в панелі серії OCSH і розподільні шафи серії CSX-2.</p>

<h2 class="s">Інформація для замовлення</h2>
<div class="pn"><span class="f">OCM5</span><span class="d">–</span><span>S</span><span>1</span><span>2</span><span>3</span><span>4</span><span>00</span><span>5</span><span class="d">–</span><span>6</span><span>D</span><span>ASIA</span></div>
<table class="t"><thead><tr><th class="c">Поз.</th><th>Параметр</th><th>Значення</th></tr></thead><tbody>
<tr><td class="c code">OCM5</td><td>Тип модуля</td><td>5: сумісний з розподільними шафами CommScope (TE Connectivity)</td></tr>
<tr><td class="c code">1</td><td>Тип розгалужувача</td><td><b>A</b> стандартний · <b>P</b> планарний · <b>O</b> планарний з низькими втратами</td></tr>
<tr><td class="c code">2</td><td>Кількість інтегрованих розгалужувачів</td><td>Максимальну кількість наведено в таблиці нижче</td></tr>
<tr><td class="c code">3</td><td>Кількість входів</td><td>1, 2</td></tr>
<tr><td class="c code">4</td><td>Кількість виходів</td><td>2, 3, 4, 5, 6, 8, A (10), C (12), G (16), W (32)</td></tr>
<tr><td class="c code">00</td><td>Коефіцієнт поділу</td><td>00: симетричний</td></tr>
<tr><td class="c code">5</td><td>Тип конектора</td><td><b>S1</b> SC/UPC · <b>S2</b> SC/APC 8° · <b>S3</b> SC/APC 9° · <b>SA</b> SC/APC GR326 · <b>SB</b> SC/UPC GR326 · <b>L1</b> LC/UPC · <b>L2</b> LC/APC · <b>F1</b> FC/UPC · <b>F2</b> FC/APC · <b>E9</b> E2000 · <b>U1</b> MU/UPC</td></tr>
<tr><td class="c code">6</td><td>Довжина пігтейла, дм</td><td>01, 02 … 99. Завжди вказуйте два знаки.<br><span class="mute">Лише версія «18D» містить пристрій зберігання пігтейлів для використання в шафі CSX-2.</span></td></tr>
<tr><td class="c code">ASIA</td><td>Тип кабелю</td><td>ASIA 1,8 мм, LSZH</td></tr>
</tbody></table>
<div class="ex"><b>Приклад замовлення: OCM5-SP11W00S2-18DASIA</b><br>Модуль типу 5, планарний розгалужувач 1×32 з конекторами SC/APC, симетричний поділ.</div>

<div class="two keep"><div>
<h3>Максимальна кількість інтегрованих розгалужувачів</h3>
<table class="t tight"><thead><tr><th>Конфігурація</th><th class="c">Клас A</th><th class="c">Клас P/O</th></tr></thead><tbody>{tbl}</tbody></table></div>
<div><h3>Габаритні розміри, мм</h3><figure class="img"><img src="img/ocm5-dim.png" alt="" style="max-height:62mm"></figure>
<h3 style="margin-top:4mm">Технічні характеристики</h3>
<p>Докладні технічні дані наведено в специфікаціях RUD 5257 (тип A) та RUD 5330 (типи P і O); їх можна отримати у відділі продажу.</p></div></div>''','CommScope (TE Connectivity) і FOSC є торговельними марками відповідних власників')
