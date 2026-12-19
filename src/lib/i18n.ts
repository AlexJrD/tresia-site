import fr from '../content/site/fr.json';
import en from '../content/site/en.json';
import settings from '../content/settings.json';

export type Lang = 'fr' | 'en';
export const langs: Lang[] = ['fr', 'en'];
export { settings };

export function t(lang: Lang) {
  return lang === 'en' ? en : fr;
}

/** Remplace {days} et {price} dans un texte. */
export function fill(text: string, lang: Lang) {
  return text
    .replaceAll('{days}', String(settings.trialDays))
    .replaceAll('{price}', lang === 'en' ? settings.premiumPriceEn : settings.premiumPrice);
}

/** Pages secondaires : un identifiant, un slug par langue. */
export const pages = {
  legal: { fr: 'mentions-legales', en: 'legal-notice' },
  privacy: { fr: 'confidentialite', en: 'privacy' },
  sales: { fr: 'cgv', en: 'terms-of-sale' },
  terms: { fr: 'cgu', en: 'terms-of-use' },
  cookies: { fr: 'cookies', en: 'cookies' },
  sitemap: { fr: 'plan-du-site', en: 'sitemap' },
} as const;
export type PageId = keyof typeof pages;

export function home(lang: Lang) {
  return lang === 'en' ? '/en/' : '/';
}
export function pageUrl(id: PageId, lang: Lang) {
  return (lang === 'en' ? '/en/' : '/') + pages[id][lang];
}
export function idFromSlug(slug: string, lang: Lang): PageId | undefined {
  return (Object.keys(pages) as PageId[]).find((k) => pages[k][lang] === slug);
}

/** Ancres de la page d'accueil, par langue. */
export const anchors = {
  features: { fr: 'fonctionnalites', en: 'features' },
  steps: { fr: 'etapes', en: 'steps' },
  premium: { fr: 'premium', en: 'premium' },
  faq: { fr: 'faq', en: 'faq' },
} as const;
export function anchor(id: keyof typeof anchors, lang: Lang, onHome = true) {
  return (onHome ? '' : home(lang)) + '#' + anchors[id][lang];
}
