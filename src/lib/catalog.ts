import { readFileSync } from 'node:fs';
export { plain, excerpt, summary, plural } from './md';

export type Category = { id: string; name: string; brand?: boolean; label?: string; brandsTitle?: string; logo?: string; slug: string; parent: string; main?: boolean; subcategories?: string[]; subcategoryCards?: boolean; related?: string[]; relatedLast?: boolean; jumps?: { label: string; heading: string }[]; image: string; icon?: string; cardText?: string; description: string; order: number; products?: string[] };
export type Product = { id: string; name: string; slug: string; sku: string; categories: string[]; short: string; description: string; images: string[]; photos?: { image: string; caption?: string }[]; downloads: { title: string; file: string }[]; variants?: Variant[]; variantsTitle?: string; variantsLabel?: string; best?: 'icon' | 'logo' | 'bestseller' | ''; order: number };
// Modifications of one product (e.g. cable variants that differ only by fibre count or tensile force): one page, one table.
export type Variant = { name: string; sku?: string; fibers?: number; tension?: string; attenuation?: string; cable?: string; pairs?: number; conductor?: string; bandwidth?: string; sheath?: string; length?: string; note?: string; splice?: number; cablemin?: number; cutback?: number; branch?: string; kit?: string; leads?: string; ratios?: string; connectors?: string; dims?: string; place?: string; fiber?: string; polish?: string };

// id = the entry's file name. It is set when the entry is created and never changes, so parent
// links and product categories keep working when a slug (page address) is edited in the admin.
const load = <T,>(mods: Record<string, unknown>) =>
  Object.entries(mods).map(([path, m]) => ({ ...(m as { default: T }).default, id: path.split('/').pop()!.replace(/\.json$/, '') }));
const sorter = <T extends { order: number; name: string }>(a: T, b: T) => (a.order || 0) - (b.order || 0) || a.name.localeCompare(b.name, 'uk');

// Category order = the "order" number, set by drag-and-drop in the admin (Reorder Entries).
const rawCategories = load<Category>(import.meta.glob('../content/categories/*.json', { eager: true })).sort(sorter);
// The hierarchy is set on the PARENT (admin: category → "Підкатегорії", in display order).
// A category's parent = the first category that lists it; children keep the parent's list order.
const parentOf = new Map<string, string>();
const childPos = new Map<string, number>();
for (const c of rawCategories) (c.subcategories || []).forEach((k, i) => { if (!parentOf.has(k) && k !== c.id) { parentOf.set(k, c.id); childPos.set(k, i); } });
for (const c of rawCategories) c.parent = parentOf.get(c.id) || '';
export const categories = rawCategories.sort((a, b) => (a.parent || b.parent ? (childPos.get(a.id) ?? 1e9) - (childPos.get(b.id) ?? 1e9) : 0) || sorter(a, b));
const allProducts = load<Product>(import.meta.glob('../content/products/*.json', { eager: true })).sort(sorter);
const productById = new Map(allProducts.map((p) => [p.id, p]));
// Which products are in a category, and in what order, is set on the CATEGORY (admin: category → "Товари").
// A product's categories are derived from that, in category order.
for (const p of allProducts) p.categories = categories.filter((c) => (c.products || []).includes(p.id)).map((c) => c.id);
export const products = allProducts;

export const bySlug = new Map(categories.map((c) => [c.id, c])); // keyed by id
export const topCategories = categories.filter((c) => !c.parent && c.main !== false);
export const childrenOf = (id: string) => categories.filter((c) => c.parent === id);
export function descendantSlugs(slug: string): string[] {
  return [slug, ...childrenOf(slug).flatMap((c) => descendantSlugs(c.id))];
}
export function productsIn(id: string) {
  const seen = new Set<string>();
  return descendantSlugs(id).flatMap((cid) => bySlug.get(cid)?.products || [])
    .filter((pid) => !seen.has(pid) && seen.add(pid))
    .map((pid) => productById.get(pid)).filter((p): p is Product => !!p);
}
export function trail(slug: string): Category[] {
  const out: Category[] = [];
  let c = bySlug.get(slug);
  while (c && !out.includes(c)) { out.unshift(c); c = bySlug.get(c.parent); }
  return out;
}
export const catUrl = (c: Category) => `/catalog/${c.slug}/`;
export const productUrl = (p: Product) => `/product/${p.slug}/`;

// Manufacturer logo for a product: from the nearest category with a logo that holds it, directly or in a subcategory
// («виробник» subcategories of twisted pair, or a whole section such as Odeskabel optical cable).
const logoCats = categories.filter((c) => c.logo);
const logoOf = new Map<string, Category>();
for (const c of logoCats) for (const p of productsIn(c.id)) {
  const prev = logoOf.get(p.id);
  if (!prev || trail(c.id).length > trail(prev.id).length) logoOf.set(p.id, c);
}
// Width / height of a logo in public/ (PNG header or SVG width/height/viewBox), so a near-square mark gets a taller
// badge than a wide wordmark and both read about the same size.
const ratioCache = new Map<string, number>();
function logoRatio(src: string): number {
  if (ratioCache.has(src)) return ratioCache.get(src)!;
  let r = 3.5;
  try {
    const buf = readFileSync(`${process.cwd()}/public${src}`);
    if (buf.toString('ascii', 1, 4) === 'PNG') r = buf.readUInt32BE(16) / buf.readUInt32BE(20);
    else {
      const t = buf.toString('utf8', 0, 600);
      const vb = t.match(/viewBox="[\d.\s-]*?([\d.]+)\s+([\d.]+)"/);
      if (vb) r = Number(vb[1]) / Number(vb[2]);
    }
  } catch { /* keep the default */ }
  ratioCache.set(src, r);
  return r;
}
export function brandLogo(productId: string): { logo?: string; logoAlt?: string; logoTall?: boolean } {
  const b = logoOf.get(productId);
  return b?.logo ? { logo: b.logo, logoAlt: b.label || b.name, logoTall: logoRatio(b.logo) < 2 } : {};
}

// «Кращий вибір» sticker: the line icon of the product's section (the nearest category with an icon, as in the
// catalogue menu), inlined so its navy strokes can turn white on the navy sticker while the red detail stays red.
const iconSvgCache = new Map<string, string>();
function inlineIcon(src: string): string {
  if (!iconSvgCache.has(src)) {
    let svg = '';
    try {
      svg = readFileSync(`${process.cwd()}/public${src}`, 'utf8')
        .replace(/<\?xml[^>]*>/, '').replace(/<metadata>[\s\S]*?<\/metadata>/g, '').replace(/\s+xmlns:c2pa="[^"]*"/, '')
        .replace(/#0f2747/gi, 'currentColor').replace(/\swidth="48" height="48"/, ' aria-hidden="true"');
    } catch { /* no icon */ }
    iconSvgCache.set(src, svg);
  }
  return iconSvgCache.get(src)!;
}
export function bestBadge(p: Product): { best?: 'icon' | 'logo' | 'bestseller'; bestIcon?: string } {
  if (!p.best) return {};
  if (p.best === 'logo') return { best: 'logo' };
  for (const cid of p.categories) for (const c of trail(cid).reverse()) if (c.icon) return { best: p.best, bestIcon: inlineIcon(c.icon) };
  return { best: p.best === 'bestseller' ? 'bestseller' : 'logo' };
}
