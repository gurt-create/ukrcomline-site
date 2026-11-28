import { marked } from 'marked';
export const md = (s?: string) => (s ? (marked.parse(s, { async: false }) as string) : '');
export const plain = (s = '') => s.replace(/<[^>]+>/g, ' ').replace(/[*_#>`\[\]]|\(\/[^)]*\)/g, '').replace(/\s+/g, ' ').trim();
export const excerpt = (s: string, n = 160) => { const t = plain(s); return t.length > n ? t.slice(0, n - 1).replace(/\s\S*$/, '') + '…' : t; };
