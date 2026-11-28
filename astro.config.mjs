import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://ukrcomline.com.ua',
  trailingSlash: 'always',
  integrations: [sitemap({ filter: (p) => !/\/(thanks|404)\/?$/.test(p) })],
});
