# Українські PDF-документи в стилі сайту

Кожен документ це HTML-сторінка A4 у власній папці, спільні стилі в `style.css`. З неї Chromium робить PDF.

```sh
NODE_PATH=$(npm root -g) node tools/docs-ua/render.cjs "$PWD/tools/docs-ua/odf-line-1u-install/install.html" public/media/dae-uploads/ODF-Line-1U-INSTALL.pdf
NODE_PATH=$(npm root -g) node tools/docs-ua/render.cjs "$PWD/tools/docs-ua/odf-line-1u-datasheet/datasheet.html" public/media/dae-uploads/odf-line-1u.pdf
NODE_PATH=$(npm root -g) node tools/docs-ua/render.cjs "$PWD/tools/docs-ua/odf-line-2u-install/install.html" public/media/dae-uploads/ODF-Line-2U-INSTALL.pdf
NODE_PATH=$(npm root -g) node tools/docs-ua/render.cjs "$PWD/tools/docs-ua/odf-line-2u-datasheet/datasheet.html" public/media/dae-uploads/odf-line-2u.pdf
```

Потрібен Playwright з Chromium. Шрифти: Archivo (латиниця, цифри) та Inter (кирилиця), статичні TTF у `fonts/`.
Фото взято з оригінальних PDF. Готовий PDF кладеться на місце старого, тож адреси й QR-коди не змінюються.

## Довгі документи (з автоматичним перенесенням сторінок)

Документи з `build.py` у своїй папці будуються з `lib.py` і `flow.css`:

```sh
python3 tools/docs-ua/budi/build.py
NODE_PATH=$(npm root -g) node tools/docs-ua/render-flow.cjs "$PWD/tools/docs-ua/budi/BUDI.html" public/media/dae-uploads/BUDI.pdf
```

Нижній колонтитул із номерами сторінок малює Chromium, тому шрифти з `fonts/` треба встановити в систему
(`cp tools/docs-ua/fonts/*.ttf ~/.local/share/fonts/ && fc-cache -f`).
Назва PDF-файлу збігається з оригіналом, тож посилання на сайті не змінюються.

QR-код на останній сторінці `MPO-MANUAL.pdf` додано вже в готовий PDF, у `man/build.py` його немає: після перевипуску цю
сторінку треба взяти з попередньої версії файлу.

## Переклад зі збереженням оригінального вигляду (`xaga-orig/`: XAGA 500 і XAGA 1000)

Для документів, які мають лишитися в оригінальному оформленні виробника, з оригінального PDF прибирається лише текст
(фото й креслення не змінюються), а на ті самі місця пишеться український текст шрифтами Liberation. Потрібен PyMuPDF.

```sh
python3 tools/docs-ua/xaga-orig/xaga500_opys.py      # public/media/dae-uploads/XAGA500.pdf
python3 tools/docs-ua/xaga-orig/xaga500_install.py   # public/media/dae-uploads/XAGA500-install.pdf
python3 tools/docs-ua/xaga-orig/xaga1000_opys.py     # public/media/dae-uploads/XAGA-1000.pdf
python3 tools/docs-ua/xaga-orig/xaga1000_install.py  # public/media/dae-uploads/XAGA-1000-install.pdf
```

### FOSC-400 (той самий підхід)

- `fosc400_opys.py` — FOSC 400. Загальний опис (брошура Tyco, рос. → укр., блоковий рушій `blocks.py`).
- `foscb_install.py` — FOSC-B. Інструкція з монтажу (інструкція УКРКОМ ЛАЙН, рос. → укр., контакти оновлено з `src/data/site.json`).
- `fosc400_order.py` — FOSC-400. Інформація для замовлення (FOSC Ordering Guide, англ. → укр., порядковий рушій `linerep.py`).
- `fosc400a4_install.py`, `fosc400b_install.py` — інструкції з монтажу FOSC-400A4 і FOSC-400B2/B4 (рос. → укр.,
  `blocks.py`; у B2/B4 прибрано московський офіс).

`overlay.py` вбудовує в сторінку лише ті шрифти, які на ній використано, тому файли не роздуваються.

```bash
pip install pymupdf
python3 tools/docs-ua/xaga-orig/fosc400_opys.py
python3 tools/docs-ua/xaga-orig/foscb_install.py
python3 tools/docs-ua/xaga-orig/fosc400_order.py
python3 tools/docs-ua/xaga-orig/fosc400a4_install.py
python3 tools/docs-ua/xaga-orig/fosc400b_install.py
```
