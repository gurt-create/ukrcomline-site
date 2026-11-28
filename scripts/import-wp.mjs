// Imports catalog and page content from the old WordPress/WooCommerce site
// into src/data/*.json and downloads all images/PDFs into public/media/.
// Usage: node scripts/import-wp.mjs [https://ukrcomline.com.ua]
import { mkdir, writeFile, access } from 'node:fs/promises';
import path from 'node:path';

const SRC = (process.argv[2] || 'https://ukrcomline.com.ua').replace(/\/$/, '');
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const DATA = path.join(ROOT, 'src/data');
const MEDIA = path.join(ROOT, 'public/media');
const PAGES = ['about-2', 'install_examples', 'tech-docs', 'contact'];
const UPLOAD_RE = /https?:\/\/(?:www\.)?ukrcomline\.(?:com|org)\.ua\/wp-content\/uploads\/([^"'\s)<>?#]+)/g;

const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const json = async (u, tries = 4) => {
  for (let t = 1; ; t++) {
    const r = await fetch(u, { headers: { 'User-Agent': UA, Accept: 'application/json' } });
    const body = await r.text();
    let data;
    try { data = JSON.parse(body.replace(/^\uFEFF/, '')); } catch {}
    if (r.ok && data !== undefined) return data;
    if (t >= tries) throw new Error(`Bad response from ${u} (HTTP ${r.status}): ${body.slice(0, 400)}`);
    console.log(`retry ${t} for ${u} (HTTP ${r.status})`);
    await sleep(5000 * t);
  }
};

const ENT = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', ndash: '–', mdash: '—', laquo: '«', raquo: '»', rsquo: '’', lsquo: '‘', hellip: '…' };
const decode = (s = '') =>
  s.replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n))
   .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)))
   .replace(/&([a-z]+);/gi, (m, n) => ENT[n.toLowerCase()] ?? m);

const queue = new Map(); // relative upload path -> source url
const localize = (url) => {
  if (!url) return url;
  return url.replace(UPLOAD_RE, (_, rel) => {
    const clean = decodeURIComponent(rel);
    queue.set(clean, `${SRC}/wp-content/uploads/${rel}`);
    return '/media/' + clean.split('/').map(encodeURIComponent).join('/');
  });
};

const KEEP = new Set(['href', 'src', 'alt', 'colspan', 'rowspan', 'title']);
function cleanHtml(html = '') {
  let h = html
    .replace(/<(script|style|form|noscript)[\s\S]*?<\/\1>/gi, '')
    .replace(/<!--[\s\S]*?-->/g, '')
    .replace(/<\/?(div|span|section|font)[^>]*>/gi, '')
    .replace(/<(\w+)([^>]*)>/g, (m, tag, attrs) => {
      const kept = [];
      for (const a of attrs.matchAll(/([\w-]+)\s*=\s*("[^"]*"|'[^']*')/g)) {
        if (KEEP.has(a[1].toLowerCase())) kept.push(`${a[1].toLowerCase()}=${a[2]}`);
      }
      if (tag.toLowerCase() === 'img') kept.push('loading="lazy"');
      return `<${tag}${kept.length ? ' ' + kept.join(' ') : ''}>`;
    })
    .replace(/<p>\s*(&nbsp;)?\s*<\/p>/g, '')
    .replace(/\n{3,}/g, '\n\n')
    .trim();
  h = localize(h);
  // internal links -> relative
  h = h.replace(/https?:\/\/(?:www\.)?ukrcomline\.(?:com|org)\.ua\/(?!wp-content)/g, '/');
  return h;
}

// "Download after email" plugin blocks: remove from text, keep the documents as direct downloads.
const stripDae = (h) => {
  let out = h.replace(/<p>\s*#dae-shortcode[\s\S]*?<i><\/i>\s*<\/p>\s*<\/p>/g, '');
  const i = out.indexOf('#dae-shortcode');
  if (i >= 0) out = out.slice(0, out.lastIndexOf('<p>', i) >= 0 ? out.lastIndexOf('<p>', i) : i);
  return out.trim();
};
const products = (await json(`${SRC}/wp-json/wc/store/products?per_page=100`)).map((p) => ({
  id: p.id,
  slug: decodeURIComponent(p.permalink.replace(/\/$/, '').split('/').pop()),
  name: decode(p.name),
  sku: p.sku || null,
  short: stripDae(cleanHtml(p.short_description)),
  description: stripDae(cleanHtml(p.description)),
  short_raw: undefined,
  permalink: p.permalink,
  images: p.images.map((i) => ({ src: localize(i.src), alt: decode(i.alt || i.name || p.name) })),
  categories: p.categories.map((c) => c.id),
}));

for (const p of products) {
  p.downloads = [];
  try {
    const r = await fetch(p.permalink, { headers: { 'User-Agent': UA } });
    const page = await r.text();
    for (const m of page.matchAll(/dae-shortcode-download-title">([\s\S]*?)<\/h2>[\s\S]*?name="file" value="([^"]+)"/g)) {
      const file = m[2].trim();
      queue.set(`dae-uploads/${file}`, `${SRC}/wp-content/uploads/dae-uploads/${encodeURIComponent(file)}`);
      p.downloads.push({ title: decode(m[1].trim()), file: `/media/dae-uploads/${encodeURIComponent(file)}` });
    }
  } catch (e) { console.log(`downloads for ${p.slug}: ${e.message}`); }
  delete p.permalink; delete p.short_raw;
}

const categories = (await json(`${SRC}/wp-json/wc/store/products/categories?per_page=100`))
  .filter((c) => c.slug !== 'uncategorized')
  .map((c) => ({
    id: c.id,
    parent: c.parent,
    slug: decodeURIComponent(c.slug),
    name: decode(c.name),
    description: cleanHtml(c.description || ''),
    image: c.image ? localize(c.image.src) : null,
    order: c.menu_order ?? 0,
  }));

const pages = {};
for (const slug of PAGES) {
  const [pg] = await json(`${SRC}/wp-json/wp/v2/pages?slug=${slug}&_fields=slug,title,content`);
  if (pg) pages[slug] = { title: decode(pg.title.rendered), html: cleanHtml(pg.content.rendered) };
}

// Installation examples: list on the install_examples page, each links to /install/<slug>/ (not in REST API).
const html = async (u) => { const r = await fetch(u, { headers: { 'User-Agent': UA } }); if (!r.ok) throw new Error(`${r.status} ${u}`); return r.text(); };
const installs = [];
if (pages.install_examples) {
  const seen = new Set();
  const re = /<figure><img src="([^"]+)"[^>]*><\/figure>[\s\S]*?<h3><a href="\/install\/([^"/]+)\/">([\s\S]*?)<\/a><\/h3>/g;
  for (const m of pages.install_examples.html.matchAll(re)) {
    if (seen.has(m[2])) continue; seen.add(m[2]);
    const raw = await html(`${SRC}/install/${m[2]}/`);
    const start = raw.indexOf('class="entry-content');
    const end = raw.indexOf('</article>', start);
    const body = start > 0 ? cleanHtml(raw.slice(raw.indexOf('>', start) + 1, end > 0 ? end : undefined)) : '';
    const photos = [...body.matchAll(/<a href="(\/media\/[^"]+\.(?:jpe?g|png|webp))"/gi)].map((x) => x[1]);
    const text = body.replace(/<(figure|header|footer)>[\s\S]*?<\/\1>/g, '').replace(/<a[^>]*>\s*<\/a>/g, '').replace(/\s+/g, ' ').replace(/> </g, '><').trim();
    installs.push({ slug: m[2], title: decode(m[3].replace(/<[^>]+>/g, '').trim()), cover: m[1], photos: [...new Set(photos)], html: text });
  }
}

// Technical docs: figures with full-size link, thumbnail and caption.
const docs = [];
if (pages['tech-docs']) {
  for (const m of pages['tech-docs'].html.matchAll(/<a href=['"]([^'"]+)['"]><img src="([^"]+)"[\s\S]*?<figcaption>([\s\S]*?)<\/figcaption>/g)) {
    docs.push({ file: m[1], thumb: m[2], title: decode(m[3].replace(/\s+/g, ' ').trim()) });
  }
}

await mkdir(DATA, { recursive: true });
await writeFile(path.join(DATA, 'products.json'), JSON.stringify(products, null, 2) + '\n');
await writeFile(path.join(DATA, 'categories.json'), JSON.stringify(categories, null, 2) + '\n');
await writeFile(path.join(DATA, 'installs.json'), JSON.stringify(installs, null, 2) + '\n');
await writeFile(path.join(DATA, 'docs.json'), JSON.stringify(docs, null, 2) + '\n');
await writeFile(path.join(DATA, 'wp-pages.json'), JSON.stringify(pages, null, 2) + '\n');

let ok = 0, skipped = 0, failed = [];
for (const [rel, url] of queue) {
  const out = path.join(MEDIA, rel);
  try { await access(out); skipped++; continue; } catch {}
  try {
    const r = await fetch(url, { headers: { 'User-Agent': UA } });
    if (!r.ok) throw new Error(String(r.status));
    await mkdir(path.dirname(out), { recursive: true });
    await writeFile(out, Buffer.from(await r.arrayBuffer()));
    ok++;
  } catch (e) { failed.push(`${url} (${e.message})`); }
}
console.log(`products: ${products.length}, categories: ${categories.length}, pages: ${Object.keys(pages).length}, installs: ${installs.length}, docs: ${docs.length}`);
console.log(`media: ${ok} downloaded, ${skipped} already present, ${failed.length} failed`);
if (failed.length) console.log(failed.join('\n'));
