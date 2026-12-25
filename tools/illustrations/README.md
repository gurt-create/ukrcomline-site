# Ілюстрації патчкордів і адаптерів

SVG у `public/media/illustrations/` згенеровані цими скриптами:

```sh
python3 tools/illustrations/patchcords_and_flat_adapters.py public/media/illustrations
python3 tools/illustrations/adapters_isometric.py public/media/illustrations   # перезаписує адаптери ізометричними
```

Порядок важливий: другий скрипт замінює пласкі адаптери з першого.

Пігтейли (використовує функції з першого скрипта):

```sh
python3 tools/illustrations/pigtails.py public/media/illustrations tools/illustrations/patchcords_and_flat_adapters.py
```

Патчкорди з розмірною виноскою діаметра оболонки і кольорові варіанти для каруселі на сторінках товарів
(перезаписує головні ілюстрації патчкордів після першого скрипта, оновлює `photos` і рядок «Колір конекторів» у товарах):

```sh
python3 tools/illustrations/patchcord_colors.py public/media/illustrations tools/illustrations/patchcords_and_flat_adapters.py src/content/products
```

Патчкорди та збірки MPO/MTP (магістральні, конверсійні, fan-out, шлейф) з кольоровими варіантами для каруселі
(використовує функції з двох скриптів вище, оновлює `photos` у товарах MPO):

```sh
python3 tools/illustrations/mpo.py public/media/illustrations tools/illustrations/patchcords_and_flat_adapters.py tools/illustrations/patchcord_colors.py src/content/products
```

Схеми полярності (дуплекс A–B / A–A, MPO тип A / B / C) для текстів під картками категорій патчкордів:

```sh
python3 tools/illustrations/polarity.py public/media/illustrations
```

Схеми обтиску RJ45 за T568A і T568B для тексту під картками розділу «вита пара»:

```sh
python3 tools/illustrations/rj45_t568.py public/media/illustrations
```

Розрізи оптичних кабелів із позначеною оболонкою для картки на сторінці «Корисно знати»:

```sh
python3 tools/illustrations/cable_sheath.py public/media/illustrations
```

PNG 1200×630 з тією самою назвою показують соцмережі й месенджери, коли хтось надсилає посилання на розділ оптичного кабелю (SVG вони не підтримують). Після зміни схеми оновіть і його.
