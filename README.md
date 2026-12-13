# tresia-site

Site vitrine de Tresia : une page statique en Astro + Tailwind 4, charte de l'application (Manrope, charbon `#111318`, bleu `#2F54C9` réservé aux données). Tous les boutons mènent à la démo `https://tresia-demo.fly.dev`.

## Développer

```bash
npm ci
npm run dev      # http://localhost:4321
npm run build    # sortie dans dist/
```

## Mise en ligne (Cloudflare Pages)

Workers & Pages › Create › Pages › Connect to Git › `AlexJrD/tresia-site`, puis :

| Réglage | Valeur |
|---|---|
| Framework preset | Astro |
| Build command | `npm run build` |
| Build output directory | `dist` |
| Variable d'environnement | `NODE_VERSION` = `22` |

Chaque push sur `main` redéploie ; chaque branche a son aperçu.

## Domaine (décision du 13/12/2026)

| Adresse | Rôle |
|---|---|
| `get.tresia.app` | ce site vitrine |
| domaine Cosmos du NAS (`tresia.zargal.ovh`) | l'application, accès privé ; `tresia.app` n'est pas exposé publiquement |

Brancher le sous-domaine : Pages › projet › Custom domains › `get.tresia.app`, puis chez le registrar du domaine (OVH) un enregistrement `CNAME get → <projet>.pages.dev`. Pas besoin de déplacer les serveurs DNS chez Cloudflare pour un sous-domaine ; le certificat HTTPS est émis par Cloudflare une fois le CNAME vu.

## Contenu

- `src/pages/index.astro` : la page (textes, fonctionnalités, FAQ).
- `public/captures/` : captures de l'app sur données fictives de démo.
- `public/_headers` : en-têtes de sécurité et de cache servis par Cloudflare.

Les textes ne décrivent que ce que l'app fait déjà : pas de prix, pas de connexion bancaire, pas d'engagement d'hébergement tant que rien n'est décidé.
