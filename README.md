# tresia-site

Site vitrine de Tresia (get.tresia.app) : Astro 7 + Tailwind 4, statique, FR et EN. Charte de l'application (Manrope, charbon `#111318`, bleu `#2F54C9` réservé aux données).

## Développer

```bash
npm ci
npm run dev      # http://localhost:4321  (FR)  et /en/ (EN)
npm run build    # sortie dans dist/
```

## Où modifier le contenu

| Contenu | Fichier |
|---|---|
| Textes de l'accueil (pré-header, héros, 3 étapes, Premium, comparatif, FAQ, pied de page) | `src/content/site/fr.json`, `src/content/site/en.json` |
| Réglages communs : e-mail de contact, liens App Store / Google Play, prix Premium, jours d'essai, URL de la démo | `src/content/settings.json` |
| Pages légales (mentions, confidentialité, CGV, CGU, cookies) | `src/content/legal/fr/*.md`, `src/content/legal/en/*.md` |
| Captures iPhone (393 × 798 pt, @2x, WebP) | `public/captures/iphone/{light,dark}-*.webp` |
| Slugs des pages par langue | `src/lib/i18n.ts` (`pages`) |

Les champs encore inconnus des pages légales sont surlignés en jaune (`<mark>[À compléter …]</mark>`).
Tant que `appStoreUrl` / `playStoreUrl` sont vides, les boutons affichent « Bientôt sur… » et ne sont pas cliquables.
Tant que `contactEmail` est vide, le pied de page affiche « Contact (adresse à venir) ».

Les fichiers JSON et Markdown sont au format attendu par un CMS Git (Sveltia CMS / Decap CMS) : on pourra brancher une interface d'édition sans toucher au code des pages.

## Services tiers (optionnels)

Aucun script tiers n'est chargé tant que les variables ci-dessous ne sont pas définies dans Cloudflare Pages (Settings › Variables and secrets, environnement Production, puis redéployer).

| Variable | Rôle |
|---|---|
| `PUBLIC_AXEPTIO_CLIENT_ID` | Identifiant du projet Axeptio : affiche le bandeau cookies et le lien « Gérer les cookies » en pied de page |
| `PUBLIC_AXEPTIO_COOKIES_VERSION` | Nom de la configuration Axeptio (facultatif). Le site ajoute `-en` sur les pages anglaises : créer deux versions dans Axeptio, ex. `tresia` et `tresia-en` |
| `PUBLIC_ACCESSIWAY_SRC` | Adresse du script AccessiWay reçu par e-mail à l'inscription du site |

Si AccessiWay fournit un extrait de code plus complexe qu'une simple balise `<script src>`, le coller dans `src/components/ThirdParty.astro`.

## Mise en ligne (Cloudflare Pages)

Projet `tresia-site` relié à ce dépôt : build `npm run build`, sortie `dist`, `NODE_VERSION=22`. Chaque push sur `main` redéploie ; chaque branche a son aperçu `*.tresia-site.pages.dev`.

## Domaines

| Adresse | Rôle |
|---|---|
| `get.tresia.app` | ce site (Cloudflare Pages) |
| `demo.tresia.app` | démo publique (Fly.io, app `tresia-demo`) |
| `tresia.app` | l'application, accès privé (NAS, Tailscale) |

## Captures

Prises sur la démo locale (données fictives) avec Playwright, profil iPhone 15 (393 × 852 pt), barre d'état retirée (la maquette dessine la sienne), bandeau « Démo » masqué. La coque d'iPhone est dessinée en CSS (`src/components/Iphone.astro`) : aucune image Apple n'est utilisée.
