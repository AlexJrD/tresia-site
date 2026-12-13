import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  site: 'https://gettresia.app',
  vite: { plugins: [tailwindcss()] },
});
