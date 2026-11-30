import type { APIRoute } from 'astro';
import { categories, products, trail } from '../lib/catalog';
import { documents, docPdfUrl } from '../lib/content';
import extra from '../data/redirects.json';

// Old WordPress URLs -> new pages (301), so search rankings and bookmarks keep working.
export const getStaticPaths = () => [{ params: { file: '_redirects' } }];

export const GET: APIRoute = () => {
  const lines = [
    '/shop/* /catalog/ 301',
    '/about-2/ /about/ 301',
    '/contact/ /contacts/ 301',
    '/install_examples/ /install-examples/ 301',
    '/tech-docs/ /docs/ 301',
    '/cart/ /catalog/ 301',
    '/checkout/ /catalog/ 301',
    '/my-account/ / 301',
    ...[...categories].sort((a, b) => trail(b.id).length - trail(a.id).length).map((c) => `/product-category/${trail(c.id).map((t) => encodeURI(t.id)).join('/')}/* /catalog/${encodeURI(c.slug)}/ 301`),
    // A page address changed in the admin: the original address (= file name) keeps working.
    ...categories.filter((c) => c.id !== c.slug).map((c) => `/catalog/${encodeURI(c.id)}/ /catalog/${encodeURI(c.slug)}/ 301`),
    ...products.filter((p) => p.id !== p.slug).map((p) => `/product/${encodeURI(p.id)}/ /product/${encodeURI(p.slug)}/ 301`),
    '/product-category/* /catalog/ 301',
    '/wp-content/uploads/* /media/:splat 301',
    // Removed pages -> where their content went.
    ...extra.redirects.map((r) => `${encodeURI(r.from)} ${encodeURI(r.to)} 301`),
    // Direct PDF download link for each document (for QR codes); 302 so a replaced file is picked up at once.
    ...documents.map((d) => `${docPdfUrl(d)} ${encodeURI(d.file)} 302`),
  ];
  return new Response(lines.join('\n') + '\n', { headers: { 'Content-Type': 'text/plain' } });
};
