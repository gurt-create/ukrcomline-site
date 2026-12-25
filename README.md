# Сайт Укрком Лайн

Новий сайт ukrcomline.com.ua. Статичний сайт на [Astro](https://astro.build): швидкий, без бази даних і плагінів, які треба оновлювати.

## Де лежить контент

| Шлях | Що там |
|---|---|
| `src/content/products/*.json` | Товари, по файлу на товар |
| `src/content/categories/*.json` | Категорії каталогу |
| `src/content/documents/*.json` | Документи PDF: сторінка `/docs/<назва файлу>/` і пряме завантаження `/docs/<назва файлу>/pdf/` (постійні адреси для QR-кодів) |
| `src/content/installs/*.json` | Фотогалерея (приклади монтажу) |
| `src/data/site.json` | Контакти, телефони, адреси, соцмережі |
| `src/data/home.json` | Тексти головної сторінки |
| `src/data/menu.json` | Пункти меню в шапці |
| `src/data/form.json` | Тексти форми запиту, повідомлення після відправки, сторінка подяки |
| `src/data/seo.json` | Заголовки, тексти під заголовком і описи для Google сторінок «Каталог», «Про компанію», «Фотогалерея», «Документація», «Контакти» |
| `src/data/knowledge.json` | Сторінка «Корисно знати» (`/korysno-znaty/`): список статей за темами. Самі тексти лежать в описах категорій |
| `src/data/about.json` | Сторінка «Про компанію» |
| `src/data/privacy.json` | Політика конфіденційності (`/privacy/`). Оновіть її перед тим, як підключати лічильник чи інший зовнішній сервіс |
| `src/data/docs.json` | Технічна документація (сертифікати) |
| `public/media/` | Фото та PDF (нові завантаження йдуть у `public/media/uploads/`) |

Тексти пишуться у Markdown. Найпростіше редагувати все через адмінку.

## Водяний знак на фото

Під час збірки (`scripts/watermark.mjs`) на власні фото товарів і на всі фото «Фотогалереї» (приклади монтажу) ставиться невеликий напівпрозорий логотип у правому нижньому куті. Оригінали в `public/media/` не змінюються, знак є лише в готовому сайті.

Які фото отримують знак, задано в `src/data/watermark.json`: `collections` вмикає знак для всіх фото розділу (`installs`, тобто фотогалерея, зокрема нових), `include` і `exclude` містять початок шляху (папку, що закінчується на `/`, або початок назви файлу). Фото виробників, логотипи брендів і схеми туди не додаються.

## Адмінка (/admin)

Адмінка на [Sveltia CMS](https://sveltiacms.app): форми для товарів, категорій, фотогалереї, контактів і текстів.
Кожне збереження стає комітом у GitHub, після чого Netlify за 1–2 хвилини перезбирає сайт.

Вхід через GitHub-токен (без OAuth):

1. GitHub → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**
   ([пряме посилання](https://github.com/settings/personal-access-tokens/new)).
   - Repository access: **Only select repositories → ukrcomline-site**
   - Permissions → Repository permissions → **Contents: Read and write**
   - Expiration: до року; коли токен закінчиться, створіть новий так само.
2. Відкрийте `/admin/`, натисніть **Sign In Using Access Token** і вставте токен. Браузер його запам'ятає.

Токен нікому не пересилайте: він дає право змінювати сайт. Колегам краще створювати власні токени
(після додавання їх у **Settings → Collaborators** репозиторію).

## Безпека

- Заголовки безпеки задано в `netlify.toml`. Політика CSP лежить у `<meta>` у `src/layouts/Base.astro` (сайт) і `public/admin/index.html` (адмінка). Якщо вбудовуєте на сайт щось зовнішнє (відео, карту, лічильник), додайте його домен у CSP, інакше браузер це заблокує.
- Скрипт адмінки підключено з перевіркою цілісності (`integrity`). Коли оновлюєте версію Sveltia CMS, оновіть і хеш: `npm pack @sveltia/cms@<версія>`, потім `openssl dgst -sha384 -binary package/dist/sveltia-cms.js | openssl base64 -A`.
- Dependabot щотижня перевіряє залежності й відкриває PR з оновленнями.

## Локальний запуск

```sh
npm install
npm run dev      # http://localhost:4321
npm run build    # готовий сайт у dist/
```

## Публікація (Netlify)

1. На netlify.com: **Add new site → Import an existing project → GitHub → ukrcomline-site**. Налаштування збірки беруться з `netlify.toml`.
2. Форма «Запит комерційної пропозиції» працює через Netlify Forms. У **Site configuration → Forms → Form notifications** додайте email-сповіщення на sales@ukrcomline.com.
3. Старі адреси WordPress (`/shop/`, `/product-category/…`, `/about-2/` тощо) автоматично перенаправляються на нові (файл `_redirects` генерується під час збірки).
4. Домен: **Domain management → Add domain → ukrcomline.com.ua**, потім змінити DNS у реєстратора за інструкцією Netlify. Робіть це, коли все перевірено на тимчасовій адресі `*.netlify.app`.

## Метадані PDF

Після кожної збірки `scripts/strip-pdf-meta.mjs` прибирає з усіх PDF у `dist/` автора, назву, програму, дати та XMP. Тож документи, завантажені через адмінку, публікуються вже без метаданих. Зашифровані PDF пропускаються.
