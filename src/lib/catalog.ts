export { plain, excerpt } from './md';

export type Category = { id: string; name: string; slug: string; parent: string; image: string; cardText?: string; description: string; order: number };
export type Product = { id: string; name: string; slug: string; sku: string; categories: string[]; short: string; description: string; images: string[]; downloads: { title: string; file: string }[]; order: number };

// id = the entry's file name. It is set when the entry is created and never changes, so parent
// links and product categories keep working when a slug (page address) is edited in the admin.
const load = <T,>(mods: Record<string, unknown>) =>
  Object.entries(mods).map(([path, m]) => ({ ...(m as { default: T }).default, id: path.split('/').pop()!.replace(/\.json$/, '') }));
const sorter = <T extends { order: number; name: string }>(a: T, b: T) => (a.order || 0) - (b.order || 0) || a.name.localeCompare(b.name, 'uk');

// Category order = the "order" number, set by drag-and-drop in the admin (Reorder Entries).
export const categories = load<Category>(import.meta.glob('../content/categories/*.json', { eager: true })).sort(sorter);
export const products = load<Product>(import.meta.glob('../content/products/*.json', { eager: true })).sort(sorter);

export const bySlug = new Map(categories.map((c) => [c.id, c])); // keyed by id
export const topCategories = categories.filter((c) => !c.parent);
export const childrenOf = (id: string) => categories.filter((c) => c.parent === id);
export function descendantSlugs(slug: string): string[] {
  return [slug, ...childrenOf(slug).flatMap((c) => descendantSlugs(c.id))];
}
export function productsIn(slug: string) {
  const s = new Set(descendantSlugs(slug));
  return products.filter((p) => (p.categories || []).some((c) => s.has(c)));
}
export function trail(slug: string): Category[] {
  const out: Category[] = [];
  let c = bySlug.get(slug);
  while (c && !out.includes(c)) { out.unshift(c); c = bySlug.get(c.parent); }
  return out;
}
export const catUrl = (c: Category) => `/catalog/${c.slug}/`;
export const productUrl = (p: Product) => `/product/${p.slug}/`;
