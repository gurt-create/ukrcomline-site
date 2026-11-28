import categoriesRaw from '../data/categories.json';
import productsRaw from '../data/products.json';

export type Category = { id: number; parent: number; slug: string; name: string; description: string; image: string | null; order: number };
export type Product = { id: number; slug: string; name: string; sku: string | null; short: string; description: string; images: { src: string; alt: string }[]; categories: number[]; downloads?: { title: string; file: string }[] };

export const categories = categoriesRaw as Category[];
export const products = productsRaw as Product[];

const byName = (a: Category, b: Category) => a.order - b.order || a.name.localeCompare(b.name, 'uk');
export const byId = new Map(categories.map((c) => [c.id, c]));
export const topCategories = categories.filter((c) => c.parent === 0).sort(byName);
export const childrenOf = (id: number) => categories.filter((c) => c.parent === id).sort(byName);

export function descendantIds(id: number): number[] {
  return [id, ...childrenOf(id).flatMap((c) => descendantIds(c.id))];
}
export function productsIn(id: number) {
  const ids = new Set(descendantIds(id));
  return products.filter((p) => p.categories.some((c) => ids.has(c)));
}
export function trail(id: number): Category[] {
  const out: Category[] = [];
  let c = byId.get(id);
  while (c) { out.unshift(c); c = byId.get(c.parent); }
  return out;
}
export const catUrl = (c: Category) => `/catalog/${c.slug}/`;
export const productUrl = (p: Product) => `/product/${p.slug}/`;
export const plain = (html: string) => html.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
export const excerpt = (html: string, n = 160) => { const t = plain(html); return t.length > n ? t.slice(0, n - 1).replace(/\s\S*$/, '') + '…' : t; };
