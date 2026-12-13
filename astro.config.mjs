import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  site: 'https://tresia.app',
  vite: { plugins: [tailwindcss()] },
});
