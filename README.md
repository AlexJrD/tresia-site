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

## Domaines (décision du 13/12/2026)

| Domaine | Rôle |
|---|---|
| `gettresia.app` | ce site vitrine (Custom domains › `gettresia.app`) |
| `tresia.app` | l'application |

L'apex `gettresia.app` sur Pages demande que les serveurs DNS du domaine soient chez Cloudflare (zone ajoutée dans Cloudflare, NS changés chez le registrar) ; sinon, `www.gettresia.app` en CNAME vers `<projet>.pages.dev`.

## Contenu

- `src/pages/index.astro` : la page (textes, fonctionnalités, FAQ).
- `public/captures/` : captures de l'app sur données fictives de démo.
- `public/_headers` : en-têtes de sécurité et de cache servis par Cloudflare.

Les textes ne décrivent que ce que l'app fait déjà : pas de prix, pas de connexion bancaire, pas d'engagement d'hébergement tant que rien n'est décidé.
