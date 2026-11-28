# Сайт Укрком Лайн

Новий сайт ukrcomline.com.ua. Статичний сайт на [Astro](https://astro.build): швидкий, без бази даних і плагінів, які треба оновлювати.

## Структура

| Шлях | Що там |
|---|---|
| `src/data/site.ts` | Контакти, телефони, адреси, меню |
| `src/data/categories.json` | Категорії каталогу |
| `src/data/products.json` | Товари (назва, опис, фото, категорії) |
| `src/data/wp-pages.json` | Сторінки «Приклади монтажу» і «Технічна документація» |
| `public/media/` | Фото та PDF, перенесені зі старого сайту |
| `src/pages/` | Сторінки сайту |
| `src/styles/global.css` | Стилі |

## Перенесення контенту зі старого WordPress

Каталог, сторінки, фото і PDF переносяться скриптом `scripts/import-wp.mjs`.
Найпростіше запустити його на GitHub: **Actions → Import content from WordPress → Run workflow**.
Він сам закомітить оновлені дані й файли. Локально: `npm run import`.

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
