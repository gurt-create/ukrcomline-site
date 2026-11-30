export { plain, excerpt } from './md';

export type Category = { name: string; slug: string; parent: string; image: string; cardText?: string; description: string; order: number };
export type Product = { name: string; slug: string; sku: string; categories: string[]; short: string; description: string; images: string[]; downloads: { title: string; file: string }[]; order: number };

const load = <T,>(mods: Record<string, unknown>) => Object.values(mods).map((m) => (m as { default: T }).default);
const sorter = <T extends { order: number; name: string }>(a: T, b: T) => (a.order || 0) - (b.order || 0) || a.name.localeCompare(b.name, 'uk');

import catalogOrder from '../data/catalog-order.json';
// Category order comes from the drag-and-drop list in the admin ("Каталог: порядок категорій");
// categories missing from that list go last, by their old order number and name.
const catPos = new Map((catalogOrder.categories as string[]).map((s, i) => [s, i]));
const pos = (c: Category) => catPos.get(c.slug) ?? Infinity;
export const categories = load<Category>(import.meta.glob('../content/categories/*.json', { eager: true }))
  .sort((a, b) => (pos(a) === pos(b) ? sorter(a, b) : pos(a) - pos(b)));
export const products = load<Product>(import.meta.glob('../content/products/*.json', { eager: true })).sort(sorter);

export const bySlug = new Map(categories.map((c) => [c.slug, c]));
export const topCategories = categories.filter((c) => !c.parent);
export const childrenOf = (slug: string) => categories.filter((c) => c.parent === slug);
export function descendantSlugs(slug: string): string[] {
  return [slug, ...childrenOf(slug).flatMap((c) => descendantSlugs(c.slug))];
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
