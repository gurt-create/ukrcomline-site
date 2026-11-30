# Українські PDF-документи в стилі сайту

Кожен документ це HTML-сторінка A4 у власній папці, спільні стилі в `style.css`. З неї Chromium робить PDF.

```sh
NODE_PATH=$(npm root -g) node tools/docs-ua/render.cjs "$PWD/tools/docs-ua/odf-line-1u-install/install.html" public/media/dae-uploads/ODF-Line-1U-INSTALL.pdf
NODE_PATH=$(npm root -g) node tools/docs-ua/render.cjs "$PWD/tools/docs-ua/odf-line-1u-datasheet/datasheet.html" public/media/dae-uploads/odf-line-1u.pdf
```

Потрібен Playwright з Chromium. Шрифти: Archivo (латиниця, цифри) та Inter (кирилиця), статичні TTF у `fonts/`.
Фото взято з оригінальних PDF. Готовий PDF кладеться на місце старого, тож адреси й QR-коди не змінюються.
