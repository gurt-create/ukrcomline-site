import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://ukrcomline.com.ua',
  trailingSlash: 'always',
  // Scripts go to separate files (no inline <script>), so the CSP in Base.astro can use script-src 'self'.
  vite: { build: { assetsInlineLimit: 0 } },
  integrations: [sitemap({ filter: (p) => !/\/(thanks|404)\/?$/.test(p) })],
});
