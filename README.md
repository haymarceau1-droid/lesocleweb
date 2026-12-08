# Le Socle — lesocleweb.fr

Site statique en HTML/CSS pur : aucune installation, aucun build. Chaque page est un fichier `index.html`
dans son dossier, le style est dans `assets/style.css`, les illustrations des articles dans `assets/covers/` (remplaçables par des photos en gardant le même nom).

## Mettre en ligne sur Cloudflare Pages
Workers & Pages > Créer > Pages > Connecter à Git > `lesocleweb`
- Branche : `main` — Preset : **None** — Commande de build : *(vide)* — Répertoire de sortie : *(vide)*

## Changer le lien de parrainage Hostinger
Remplace `https://www.hostinger.com/fr?REFERRALCODE=VOTRECODE` par ton lien dans ces 3 fichiers :
- `_redirects` (Cloudflare)
- `.htaccess` (si un jour tu héberges chez Hostinger)
- `go/hostinger/index.html` (secours)
Tous les boutons du site pointent vers `/go/hostinger/`, donc rien d'autre à modifier.

## Ajouter un article
Copie un dossier de guide (ex. `nom-de-domaine/`), renomme-le avec le slug voulu, modifie le texte,
le `<title>`, la `meta description`, la balise `canonical` et le JSON-LD, puis ajoute l'URL dans `sitemap.xml`
et une carte « À lire ensuite » sur les autres pages.

## À compléter
`mentions-legales/index.html` : adresse, SIRET et nom du directeur de la publication (obligatoire pour l'éditeur d'un site pro).
