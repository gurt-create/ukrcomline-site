import type { APIRoute } from 'astro';
import { categories, trail } from '../lib/catalog';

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
    ...[...categories].sort((a, b) => trail(b.slug).length - trail(a.slug).length).map((c) => `/product-category/${trail(c.slug).map((t) => encodeURI(t.slug)).join('/')}/* /catalog/${encodeURI(c.slug)}/ 301`),
    '/product-category/* /catalog/ 301',
    '/wp-content/uploads/* /media/:splat 301',
  ];
  return new Response(lines.join('\n') + '\n', { headers: { 'Content-Type': 'text/plain' } });
};
