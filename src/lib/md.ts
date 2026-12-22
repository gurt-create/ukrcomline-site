import { marked } from 'marked';
export const md = (s?: string) => (s ? (marked.parse(s, { async: false }) as string) : '');
export const plain = (s = '') => s.replace(/<[^>]+>/g, ' ').replace(/[*_#>`\[\]]|\(\/[^)]*\)/g, '').replace(/\s+/g, ' ').trim();
export const excerpt = (s: string, n = 160) => { const t = plain(s); return t.length > n ? t.slice(0, n - 1).replace(/\s\S*$/, '') + '…' : t; };
// Meta description: whole sentences up to n characters, so Google shows a finished thought instead of «…».
// Falls back to a word cut only when the first sentence alone is longer than n.
export const summary = (s: string, n = 160) => {
  const t = plain(s);
  if (t.length <= n) return t;
  const cut = t.slice(0, n + 1);
  const end = Math.max(cut.lastIndexOf('. '), cut.lastIndexOf('! '), cut.lastIndexOf('? '));
  return end >= 60 ? t.slice(0, end + 1) : excerpt(t, n);
};
// Ukrainian plural: 1 позиція, 2 позиції, 5 позицій.
export const plural = (n: number, one: string, few: string, many: string) => {
  const m10 = n % 10, m100 = n % 100;
  return m10 === 1 && m100 !== 11 ? one : m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14) ? few : many;
};
// Anchor for a heading: Ukrainian transliterated to Latin, so «Яку категорію обрати» → #iaku-katehoriiu-obraty
// (readable in a shared link, unlike %D0%AF…).
const UA: Record<string, string> = { а: 'a', б: 'b', в: 'v', г: 'h', ґ: 'g', д: 'd', е: 'e', є: 'ie', ж: 'zh', з: 'z', и: 'y', і: 'i', ї: 'i', й: 'i', к: 'k', л: 'l', м: 'm', н: 'n', о: 'o', п: 'p', р: 'r', с: 's', т: 't', у: 'u', ф: 'f', х: 'kh', ц: 'ts', ч: 'ch', ш: 'sh', щ: 'shch', ь: '', ю: 'iu', я: 'ia', ы: 'y', э: 'e', ё: 'io', ъ: '' };
export const anchor = (s: string) =>
  plain(s).toLowerCase().replace(/[’'ʼ`]/g, '').split('').map((ch) => UA[ch] ?? ch).join('').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
// Markdown with an id on every ## heading, so a page can link straight to a section of its text. Headings whose id is
// in `articles` get the "art" class: they open a «Корисно знати» article and are set larger than the ones inside it.
export const mdAnchored = (s?: string, articles: string[] = []) =>
  md(s).replace(/<h2>([\s\S]*?)<\/h2>/g, (_, inner: string) => {
    const id = anchor(inner);
    return `<h2 id="${id}"${articles.includes(id) ? ' class="art"' : ''}>${inner}</h2>`;
  });
// The ## headings of a Markdown text with their anchors.
export const headings = (s = '') =>
  [...s.matchAll(/^##\s+(.+?)\s*#*\s*$/gm)].map((m) => ({ text: plain(m[1]), id: anchor(m[1]) }));
