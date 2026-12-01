// Writes a short summary into each category ("info": "  ▸ 3 підкатегорії · 12 товарів"),
// shown next to subcategory names in the admin. Run by .github/workflows/category-info.yml.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const dir = 'src/content/categories/';
const plural = (n, one, few, many) => `${n} ${n % 10 === 1 && n % 100 !== 11 ? one : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 12 || n % 100 > 14) ? few : many}`;
let changed = 0;
for (const f of readdirSync(dir).filter((f) => f.endsWith('.json'))) {
  const d = JSON.parse(readFileSync(dir + f, 'utf8'));
  const s = (d.subcategories || []).length, p = (d.products || []).length;
  const parts = [s && plural(s, 'підкатегорія', 'підкатегорії', 'підкатегорій'), p && plural(p, 'товар', 'товари', 'товарів')].filter(Boolean);
  const info = parts.length ? `  ▸ ${parts.join(' · ')}` : '';
  if ((d.info || '') === info) continue;
  d.info = info;
  writeFileSync(dir + f, JSON.stringify(d, null, 2) + '\n');
  changed++;
}
console.log(`[category-info] updated ${changed} file(s)`);
