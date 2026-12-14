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

Кольорові варіанти патчкорда для каруселі на сторінці товару (поки лише LC-LC симплекс 2,0 мм):

```sh
python3 tools/illustrations/patchcord_colors.py public/media/illustrations/patchkordy tools/illustrations/patchcords_and_flat_adapters.py
```
