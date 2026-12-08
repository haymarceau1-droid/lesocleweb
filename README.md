# Le Socle — lesocleweb.fr

Site de guides SEO sur la création de site internet, monétisé par un lien de parrainage Hostinger et des demandes de devis Oswald Solutions.

## Avant la première mise en ligne
Ouvre `config.py` : colle ton lien de parrainage dans REF_LINK, puis complète CODE POSTAL, SIRET
et vérifie l'adresse de l'hébergeur dans les mentions légales.

## Déploiement sur Cloudflare Pages (recommandé)
Workers & Pages > Créer > Pages > Connecter à Git > `lesocleweb`, puis :
- Branche de production : `main`
- Preset de framework : **None**
- Commande de build : `python3 build.py`
- Répertoire de sortie : `dist`
Chaque push sur `main` redéploie le site. Le lien `/go/hostinger` est géré par le fichier `_redirects`.
Domaine : onglet « Domaines personnalisés » > `lesocleweb.fr`.

## Déploiement automatique (GitHub → Hostinger)
1. À chaque push sur `main`, l'action GitHub `Build et deploy` lance `build.py` et publie le site
   généré sur la branche `deploy` (onglet Actions pour suivre).
2. Une seule fois, dans hPanel : Avancé > Git > Créer un dépôt
   - Dépôt : `https://github.com/haymarceau1-droid/lesocleweb.git` (si le dépôt est privé, ajoute
     la clé SSH fournie par Hostinger dans GitHub > Settings > Deploy keys et utilise l'URL SSH)
   - Branche : `deploy` — Dossier : laisser vide (= public_html, qui doit être vide)
   - Active le « déploiement automatique » et colle le webhook fourni par Hostinger dans
     GitHub > Settings > Webhooks : chaque push met le site à jour tout seul.
3. Google Search Console : ajoute lesocleweb.fr, puis envoie `https://lesocleweb.fr/sitemap.xml`.

## Tester en local
`python3 build.py` génère le site dans `dist/` ; `python3 build.py --preview` génère une version
navigable sans serveur dans `preview/`.

## Changer le lien de parrainage plus tard
Tous les boutons pointent vers `/go/hostinger/`. Modifie REF_LINK puis rebuild (ou édite juste la ligne
RewriteRule dans `.htaccess`).

## Ajouter un guide
Ajoute une entrée dans `content.py` (PAGES["mon-slug"] = dict(...)), ajoute le slug à GUIDES, rebuild.
Le sitemap, le maillage interne, le sommaire et les données structurées se mettent à jour tout seuls.
