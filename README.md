# Сайт Укрком Лайн

Новий сайт ukrcomline.com.ua. Статичний сайт на [Astro](https://astro.build): швидкий, без бази даних і плагінів, які треба оновлювати.

## Де лежить контент

| Шлях | Що там |
|---|---|
| `src/content/products/*.json` | Товари, по файлу на товар |
| `src/content/categories/*.json` | Категорії каталогу |
| `src/content/installs/*.json` | Приклади монтажу |
| `src/data/site.json` | Контакти, телефони, адреси, соцмережі |
| `src/data/home.json` | Тексти головної сторінки |
| `src/data/about.json` | Сторінка «Про компанію» |
| `src/data/docs.json` | Технічна документація (сертифікати) |
| `public/media/` | Фото та PDF (нові завантаження йдуть у `public/media/uploads/`) |

Тексти пишуться у Markdown. Найпростіше редагувати все через адмінку.

## Адмінка (/admin)

Адмінка на [Decap CMS](https://decapcms.org): форми для товарів, категорій, прикладів монтажу, контактів і текстів.
Кожне збереження стає комітом у GitHub, після чого Netlify за 1–2 хвилини перезбирає сайт.

Одноразове налаштування входу:

1. GitHub → **Settings → Developer settings → OAuth Apps → New OAuth App**:
   - Application name: `Укрком Лайн адмінка`
   - Homepage URL: адреса сайту на Netlify (`https://….netlify.app`)
   - Authorization callback URL: `https://api.netlify.com/auth/done`
   - Після створення натисніть **Generate a new client secret** і скопіюйте Client ID та Client secret.
2. Netlify → сайт → **Site configuration → Access & security → OAuth → Install provider → GitHub**, вставте Client ID і Client secret.
3. Відкрийте `https://….netlify.app/admin/` і натисніть **Увійти через GitHub**.

Входити можуть лише ті, хто має право запису в репозиторій. Щоб дати доступ колезі, додайте його в **GitHub → репозиторій → Settings → Collaborators**.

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
