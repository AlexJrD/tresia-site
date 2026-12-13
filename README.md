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

## Domaines (décision du 13/12/2026, option A)

| Adresse | Rôle | DNS (zone OVH `tresia.app`) |
|---|---|---|
| `get.tresia.app` | ce site vitrine | `CNAME get → <projet>.pages.dev.` + Pages › Custom domains › `get.tresia.app` |
| `demo.tresia.app` | la démo publique (Fly.io, app `tresia-demo`) | `CNAME demo → tresia-demo.fly.dev.` + `fly certs add demo.tresia.app -a tresia-demo` |
| `tresia.app` | l'application, accès privé (Tailscale), remplace `tresia.zargal.ovh` | géré côté NAS (Cosmos) |

Pour un sous-domaine, pas besoin de déplacer les serveurs DNS chez Cloudflare : Cloudflare Pages et Fly.io émettent eux-mêmes le certificat HTTPS une fois le CNAME vu.

## Contenu

- `src/pages/index.astro` : la page (textes, fonctionnalités, FAQ).
- `public/captures/` : captures de l'app sur données fictives de démo.
- `public/_headers` : en-têtes de sécurité et de cache servis par Cloudflare.

Les textes ne décrivent que ce que l'app fait déjà : pas de prix, pas de connexion bancaire, pas d'engagement d'hébergement tant que rien n'est décidé.
