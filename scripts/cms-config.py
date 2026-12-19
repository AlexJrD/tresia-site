# Régénère public/admin/config.yml après un changement de structure des JSON : python3 scripts/cms-config.py .
import json, sys
root = sys.argv[1]
L = {
 'meta':'Référencement (titre et description)','title':'Titre','description':'Description','preheader':'Pré-header (bandeau du haut)',
 'enabled':'Afficher','text':'Texte','linkLabel':'Texte du lien','linkHref':'Lien (URL ou #ancre)','nav':'Menu','features':'Fonctionnalités',
 'steps':'3 étapes','premium':'Premium','faq':'FAQ','demo':'Démo','menu':'Menu mobile','hero':'Héros (haut de page)','title2':'Titre (2e ligne)',
 'subtitle':'Sous-titre','demoLink':'Lien vers la démo','stores':'Boutons des stores','soon':'Bientôt sur','available':'Disponible sur',
 'appStore':'App Store','playStore':'Google Play','pillars':'Promesses','icon':'Icône','t':'Titre','d':'Texte','kicker':'Surtitre','items':'Éléments',
 'mobile':'Section téléphone','lightLabel':'Légende clair','darkLabel':'Légende sombre','lyse':'Lyse','note':'Note','badge':'Badge',
 'priceLabel':'Libellé du prix','price':'Prix','priceSuffix':'Sous le prix','trial':'Essai offert ({days} = nombre de jours)','compare':'Comparatif',
 'free':'Gratuit','rows':'Lignes','label':'Libellé','lyseNote':'Note sous le tableau','q':'Question','a':'Réponse ({days} = jours d’essai)',
 'final':'Appel final','footer':'Pied de page','tagline':'Accroche','product':'Produit','about':'À propos','legal':'Informations légales',
 'sitemap':'Plan du site','contact':'Contact','contactSoon':'Contact (sans e-mail)','manageCookies':'Gérer les cookies','rights':'Droits',
 'common':'Libellés communs','backToTop':'Retour en haut','close':'Fermer','language':'Langue','skip':'Aller au contenu','home':'Accueil',
 'included':'Inclus','notIncluded':'Non inclus','updated':'Mis à jour','toComplete':'À compléter',
 'contactEmail':'E-mail de contact','demoUrl':'URL de la démo','appStoreUrl':'Lien App Store (vide = « Bientôt »)','playStoreUrl':'Lien Google Play (vide = « Bientôt »)','trialDays':'Jours d’essai offerts',
}
def field(k, v, ind):
    p = ' ' * ind
    lab = L.get(k, k)
    if isinstance(v, bool):
        return f"{p}- {{ name: {k}, label: \"{lab}\", widget: boolean, required: false }}\n"
    if isinstance(v, int):
        return f"{p}- {{ name: {k}, label: \"{lab}\", widget: number, value_type: int }}\n"
    if isinstance(v, str):
        w = 'text' if len(v) > 90 else 'string'
        return f"{p}- {{ name: {k}, label: \"{lab}\", widget: {w}, required: false }}\n"
    if isinstance(v, dict):
        s = f"{p}- name: {k}\n{p}  label: \"{lab}\"\n{p}  widget: object\n{p}  collapsed: true\n{p}  fields:\n"
        for kk, vv in v.items(): s += field(kk, vv, ind + 4)
        return s
    if isinstance(v, list):
        if v and isinstance(v[0], dict):
            s = f"{p}- name: {k}\n{p}  label: \"{lab}\"\n{p}  widget: list\n{p}  collapsed: true\n{p}  fields:\n"
            merged = {}
            for it in v:
                for kk, vv in it.items(): merged.setdefault(kk, vv)
            for kk, vv in merged.items(): s += field(kk, vv, ind + 4)
            return s
        return f"{p}- {{ name: {k}, label: \"{lab}\", widget: list, field: {{ name: item, label: \"Élément\", widget: string }} }}\n"
    raise ValueError(k)
def fields(path, ind):
    d = json.load(open(path))
    return ''.join(field(k, v, ind) for k, v in d.items())
legal_fields = """      - { name: title, label: "Titre", widget: string }
      - { name: description, label: "Description", widget: string, required: false }
      - { name: updated, label: "Mise à jour (texte)", widget: string }
      - { name: body, label: "Contenu", widget: markdown }
"""
out = f"""# Sveltia CMS : interface d'édition de get.tresia.app, servie sur /admin/.
# Généré depuis la structure des fichiers JSON (scripts/cms-config.py). Chaque enregistrement crée un commit sur main,
# que Cloudflare Pages redéploie en une à deux minutes.
backend:
  name: github
  repo: AlexJrD/tresia-site
  branch: main
  commit_messages:
    create: "CMS : création de {{{{collection}}}} « {{{{slug}}}} »"
    update: "CMS : mise à jour de {{{{collection}}}} « {{{{slug}}}} »"
    delete: "CMS : suppression de {{{{collection}}}} « {{{{slug}}}} »"
media_folder: public/captures
public_folder: /captures
site_url: https://get.tresia.app
locale: fr
collections:
  - name: accueil
    label: "Page d'accueil"
    files:
      - name: fr
        label: "Accueil — français"
        file: src/content/site/fr.json
        format: json
        fields:
{fields(root + '/src/content/site/fr.json', 10)}      - name: en
        label: "Accueil — anglais"
        file: src/content/site/en.json
        format: json
        fields:
{fields(root + '/src/content/site/en.json', 10)}  - name: reglages
    label: "Réglages"
    files:
      - name: settings
        label: "Contact, stores, démo, essai"
        file: src/content/settings.json
        format: json
        fields:
{fields(root + '/src/content/settings.json', 10)}  - name: legal_fr
    label: "Pages légales — français"
    folder: src/content/legal/fr
    extension: md
    format: frontmatter
    create: false
    delete: false
    identifier_field: title
    fields:
{legal_fields}  - name: legal_en
    label: "Pages légales — anglais"
    folder: src/content/legal/en
    extension: md
    format: frontmatter
    create: false
    delete: false
    identifier_field: title
    fields:
{legal_fields}"""
open(root + '/public/admin/config.yml', 'w').write(out)
