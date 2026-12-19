import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';

// Pages légales : un fichier Markdown par page et par langue (src/content/legal/fr|en/<id>.md).
// Format prêt pour un CMS Git (Sveltia / Decap) : front matter + corps Markdown.
const legal = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/legal' }),
  schema: z.object({
    title: z.string(),
    description: z.string().optional(),
    updated: z.string(),
  }),
});

export const collections = { legal };
