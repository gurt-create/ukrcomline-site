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
