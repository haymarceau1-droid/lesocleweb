# Contenu éditorial. Dans le corps des pages :
#   [[CTA]]            -> encadré d'appel à l'action vers Hostinger
#   [[link:slug|texte]] -> lien interne (slug "" = accueil)

GUIDES = ["creer-site-vitrine", "choisir-hebergeur-web", "nom-de-domaine",
          "wordpress-ou-createur-de-site", "prix-site-internet"]

PAGES = {}

# ------------------------------------------------------------------ ACCUEIL
PAGES[""] = dict(
    title="Créer un site internet en 2026 : le guide complet",
    desc="Comment créer un site internet soi-même en 2026 : hébergement, nom de domaine, WordPress ou créateur IA, budget et étapes. Guide écrit par un développeur web.",
    h1="Créer son site internet en 2026, sans se perdre",
    lead="Hébergement, nom de domaine, outil, budget, mise en ligne : ce guide rassemble tout ce qu'il faut savoir pour lancer un site professionnel, écrit par un développeur web qui en livre pour des TPE et des artisans chaque mois.",
    body="""
<h2>Ce qu'il faut vraiment pour avoir un site en ligne</h2>
<p>Un site internet, c'est trois briques et rien de plus :</p>
<ul>
<li><strong>Un nom de domaine</strong> — l'adresse (<em>monentreprise.fr</em>). Vous la louez à l'année.</li>
<li><strong>Un hébergement</strong> — l'ordinateur allumé en permanence qui stocke et sert vos pages. Vous le louez au mois ou à l'année.</li>
<li><strong>Un outil pour construire les pages</strong> — WordPress, un créateur de site (avec ou sans IA), ou du code sur mesure.</li>
</ul>
<p>Beaucoup d'hébergeurs regroupent les trois : le domaine est offert la première année et l'outil de création est inclus. C'est la façon la plus simple de démarrer quand on n'est pas développeur.</p>

<h2>Les 7 étapes pour lancer votre site</h2>
<ol>
<li><strong>Définir l'objectif</strong> : être trouvé sur Google, recevoir des demandes de devis, vendre en ligne, présenter un portfolio. L'objectif décide de tout le reste.</li>
<li><strong>Choisir le nom de domaine</strong> : court, sans tiret si possible, en .fr ou .com. Voir [[link:nom-de-domaine|notre guide du nom de domaine]].</li>
<li><strong>Choisir l'hébergement</strong> : vitesse, support en français, sauvegardes, certificat SSL inclus. Voir [[link:choisir-hebergeur-web|comment choisir son hébergeur]].</li>
<li><strong>Choisir l'outil</strong> : WordPress pour la liberté, un créateur IA pour aller vite. Voir [[link:wordpress-ou-createur-de-site|WordPress ou créateur de site]].</li>
<li><strong>Rédiger les contenus</strong> : accueil, services, à propos, contact. C'est l'étape que tout le monde sous-estime.</li>
<li><strong>Construire et relire</strong> sur mobile d'abord : plus de la moitié des visites viennent d'un téléphone.</li>
<li><strong>Mettre en ligne et se faire connaître</strong> : Google Search Console, fiche Google Business Profile, liens depuis vos réseaux.</li>
</ol>
<p>Le détail de chaque étape, avec les pièges à éviter, est dans [[link:creer-site-vitrine|notre méthode pour créer un site vitrine]].</p>

[[CTA]]

<h2>Combien ça coûte ?</h2>
<p>Fait soi-même, un site vitrine revient à quelques dizaines d'euros par an : l'hébergement et le domaine, rien d'autre. Confié à un freelance ou une agence, on parle plutôt de plusieurs centaines à plusieurs milliers d'euros. Tous les ordres de grandeur sont dans [[link:prix-site-internet|notre guide des prix]].</p>

<h2>Faire soi-même ou faire faire ?</h2>
<p>Faites vous-même si votre besoin est simple (quelques pages, un formulaire de contact), si vous avez quelques soirées devant vous et si le budget est serré. Faites faire si le site doit générer des clients rapidement, s'il demande des fonctions sur mesure (réservation, espace client, catalogue) ou si votre image de marque est en jeu. Dans les deux cas, comprendre les briques ci-dessus vous évitera de payer pour des choses inutiles.</p>
""",
    faq=[
        ("Peut-on créer un site internet gratuitement ?", "Oui, avec des offres gratuites, mais le site porte alors une adresse du type monsite.plateforme.com, souvent des publicités, et des limites de pages. Pour une activité professionnelle, un domaine à votre nom et un hébergement payant (quelques euros par mois) inspirent nettement plus confiance."),
        ("Combien de temps faut-il pour créer un site ?", "Avec un créateur de site, un site vitrine simple peut être en ligne en un week-end. Avec WordPress, comptez une à deux semaines en partant de zéro. Le plus long reste presque toujours l'écriture des textes."),
        ("Faut-il savoir coder ?", "Non. WordPress et les créateurs de site permettent de tout faire sans écrire de code. Savoir coder devient utile seulement pour des fonctions sur mesure."),
    ],
)

# ------------------------------------------------------------------ SITE VITRINE
PAGES["creer-site-vitrine"] = dict(
    title="Créer un site vitrine en 7 étapes (méthode 2026)",
    desc="La méthode pas à pas pour créer un site vitrine efficace pour votre entreprise : objectif, domaine, hébergement, pages indispensables, SEO local et mise en ligne.",
    h1="Créer un site vitrine en 7 étapes",
    crumb="Site vitrine",
    lead="Un site vitrine présente votre activité et transforme les visiteurs en appels ou en demandes de devis. Voici la méthode que j'applique pour les sites de mes clients, adaptée pour la faire vous-même.",
    body="""
<h2>1. Fixer un seul objectif mesurable</h2>
<p>« Avoir un site » n'est pas un objectif. « Recevoir 5 demandes de devis par mois » en est un. Cet objectif décide de l'action principale de chaque page : un bouton d'appel pour un plombier, un formulaire de devis pour un menuisier, une prise de rendez-vous pour un coach.</p>

<h2>2. Réserver le nom de domaine</h2>
<p>Prenez le nom de votre entreprise en .fr, éventuellement suivi de votre ville si le nom est déjà pris (<em>dupont-menuiserie-angers.fr</em>). Évitez les tirets multiples et les fautes d'orthographe probables. Tout est détaillé dans [[link:nom-de-domaine|le guide du nom de domaine]].</p>

<h2>3. Choisir l'hébergement</h2>
<p>Pour un site vitrine, un hébergement mutualisé suffit largement. Vérifiez quatre points : certificat SSL (le cadenas) inclus, sauvegardes automatiques, support en français et serveurs en Europe pour la vitesse et le RGPD. Mes critères complets sont dans [[link:choisir-hebergeur-web|comment choisir son hébergeur]].</p>

[[CTA]]

<h2>4. Prévoir les pages indispensables</h2>
<ul>
<li><strong>Accueil</strong> : ce que vous faites, pour qui, où, et un bouton d'action visible sans faire défiler.</li>
<li><strong>Services</strong> : une page par service important. C'est ce qui vous fera apparaître sur Google pour chaque prestation.</li>
<li><strong>Réalisations</strong> : photos de chantiers, projets, avant/après. Rien ne convainc mieux.</li>
<li><strong>À propos</strong> : votre parcours, votre équipe, votre zone d'intervention.</li>
<li><strong>Contact</strong> : téléphone cliquable, formulaire court, adresse et horaires.</li>
<li><strong>Mentions légales et politique de confidentialité</strong> : obligatoires en France.</li>
</ul>

<h2>5. Écrire des textes qui parlent aux clients</h2>
<p>Écrivez comme vous parlez à un client au téléphone. Répondez aux questions qu'on vous pose tout le temps : délais, zone, prix indicatifs, garanties. Mettez le nom de votre ville et de votre métier dans les titres : c'est la base du référencement local.</p>

<h2>6. Construire sur mobile d'abord</h2>
<p>Choisissez un modèle sobre, deux couleurs maximum, une police lisible. Testez chaque page sur votre téléphone : le bouton d'appel doit tomber sous le pouce, les images doivent charger vite (compressez-les en WebP).</p>

<h2>7. Mettre en ligne et se faire trouver</h2>
<ul>
<li>Déclarez le site dans <strong>Google Search Console</strong> et envoyez le sitemap.</li>
<li>Créez ou mettez à jour votre <strong>fiche Google Business Profile</strong> avec le lien du site.</li>
<li>Ajoutez le lien sur vos réseaux, vos devis, votre signature mail.</li>
<li>Demandez à vos clients satisfaits un avis Google.</li>
</ul>
""",
    faq=[
        ("Combien de pages pour un site vitrine ?", "Entre 5 et 15 pages selon le nombre de services. Mieux vaut une page complète par service qu'une seule page qui liste tout."),
        ("Un site vitrine peut-il être bien référencé ?", "Oui, surtout en local : une page par service avec le nom de votre ville, une fiche Google Business Profile à jour et des avis clients suffisent souvent à se placer sur des recherches comme « électricien + ville »."),
    ],
)

# ------------------------------------------------------------------ HÉBERGEUR
PAGES["choisir-hebergeur-web"] = dict(
    title="Comment choisir son hébergeur web : 7 critères",
    desc="Vitesse, support, sauvegardes, SSL, localisation des serveurs, prix de renouvellement : les critères pour bien choisir l'hébergement de votre site internet.",
    h1="Comment choisir son hébergeur web",
    crumb="Choisir un hébergeur",
    lead="L'hébergeur, c'est la fondation de votre site : s'il est lent ou souvent en panne, tout le reste en souffre. Voici les critères que je regarde avant de mettre en ligne un site client.",
    body="""
<h2>Mutualisé, VPS ou cloud : lequel pour vous ?</h2>
<ul>
<li><strong>Mutualisé</strong> : vous partagez un serveur avec d'autres sites. Peu cher, géré pour vous. Parfait pour un site vitrine, un blog ou une petite boutique.</li>
<li><strong>Cloud mutualisé</strong> : plus de ressources réservées. Utile quand le trafic grossit.</li>
<li><strong>VPS</strong> : un serveur virtuel que vous administrez vous-même. Pour les développeurs ou les applications sur mesure.</li>
</ul>
<p>Pour 9 projets sur 10 au démarrage, le mutualisé est le bon choix.</p>

<h2>Les 7 critères qui comptent</h2>
<ol>
<li><strong>La vitesse</strong> : stockage SSD/NVMe, cache intégré, serveurs en Europe pour un public français. La vitesse joue sur l'expérience et sur le référencement.</li>
<li><strong>Le certificat SSL gratuit</strong> : le cadenas « https » est indispensable. Il doit être inclus et renouvelé automatiquement.</li>
<li><strong>Les sauvegardes automatiques</strong> : idéalement quotidiennes, restaurables en un clic.</li>
<li><strong>Le support en français</strong>, joignable rapidement par chat.</li>
<li><strong>La facilité</strong> : installation de WordPress en un clic, tableau de bord clair, emails professionnels inclus.</li>
<li><strong>Le prix de renouvellement</strong> : les prix d'appel concernent souvent la première période. Regardez le tarif au renouvellement et privilégiez un engagement long au départ si l'offre est intéressante.</li>
<li><strong>Le RGPD</strong> : un hébergeur européen ou avec des serveurs dans l'UE simplifie votre conformité.</li>
</ol>

<h2>Pourquoi je recommande Hostinger pour démarrer</h2>
<p>Pour un premier site, Hostinger coche les cases essentielles : interface simple (hPanel), installation de WordPress automatique, certificat SSL inclus, centres de données en Europe, support par chat en français, et un créateur de site avec IA pour ceux qui ne veulent pas toucher à WordPress. Le rapport prix/prestations est l'un des plus bas du marché sur les offres longues.</p>
<p>Ce n'est pas le bon choix pour tout le monde : si vous avez besoin d'un serveur dédié très spécifique ou d'un hébergeur exclusivement français, d'autres options existent.</p>

[[CTA]]

<h2>Les pièges à éviter</h2>
<ul>
<li>Choisir sur le seul prix d'appel sans regarder le renouvellement.</li>
<li>Payer des options inutiles au moment de la commande (décochez ce dont vous n'avez pas besoin).</li>
<li>Enregistrer le nom de domaine au nom d'un prestataire plutôt qu'au vôtre.</li>
</ul>
""",
    faq=[
        ("Quel hébergement pour un site WordPress ?", "Un hébergement mutualisé optimisé WordPress, avec installation en un clic, cache et sauvegardes, suffit pour la grande majorité des sites vitrines et blogs."),
        ("Peut-on changer d'hébergeur plus tard ?", "Oui. Le site et le domaine peuvent être migrés. C'est une opération courante, souvent assistée gratuitement par le nouvel hébergeur."),
    ],
)

# ------------------------------------------------------------------ DOMAINE
PAGES["nom-de-domaine"] = dict(
    title="Choisir son nom de domaine : règles et erreurs à éviter",
    desc="Comment choisir un bon nom de domaine pour votre site : .fr ou .com, longueur, tirets, mots-clés, protection de la marque et prix moyens.",
    h1="Choisir et réserver son nom de domaine",
    crumb="Nom de domaine",
    lead="Le nom de domaine, c'est l'adresse que vos clients tapent, notent et retiennent. Il se change difficilement une fois le site lancé : mieux vaut bien le choisir dès le départ.",
    body="""
<h2>Les règles d'un bon nom de domaine</h2>
<ul>
<li><strong>Court et facile à dire</strong> : imaginez-le dicté au téléphone.</li>
<li><strong>Sans ambiguïté d'orthographe</strong> : pas de lettres doublées douteuses, pas d'accents.</li>
<li><strong>Un tiret au maximum</strong>, seulement s'il améliore la lecture.</li>
<li><strong>Cohérent avec votre marque</strong> : le même nom que sur vos réseaux et vos devis.</li>
</ul>

<h2>.fr ou .com ?</h2>
<p>Pour une activité tournée vers la France, le <strong>.fr</strong> inspire confiance et signale votre marché. Le <strong>.com</strong> convient à une ambition internationale. Si le budget le permet, réservez les deux et redirigez l'un vers l'autre pour protéger votre nom.</p>

<h2>Faut-il mettre des mots-clés dans le domaine ?</h2>
<p>Ça aide un peu en référencement local (<em>plombier-angers.fr</em>), mais ce n'est plus décisif. Le contenu de vos pages compte beaucoup plus. Préférez votre nom de marque si vous comptez grandir ou changer de zone.</p>

<h2>Où et comment le réserver</h2>
<p>Le plus simple est de le réserver chez votre hébergeur : la configuration est automatique et beaucoup d'offres annuelles l'incluent gratuitement la première année. Vérifiez que le domaine est bien enregistré <strong>à votre nom</strong>.</p>

[[CTA]]

<h2>Combien coûte un nom de domaine ?</h2>
<p>Un .fr ou un .com coûte généralement entre 7 et 20 € par an selon le registraire. Méfiez-vous des prix promotionnels la première année : regardez le prix de renouvellement.</p>
""",
    faq=[
        ("Peut-on changer de nom de domaine plus tard ?", "Oui, mais il faut mettre en place des redirections 301 de l'ancien vers le nouveau pour ne pas perdre le référencement. Mieux vaut bien choisir dès le départ."),
        ("Le nom de domaine m'appartient-il ?", "Vous en êtes le titulaire tant que vous le renouvelez. Vérifiez qu'il est enregistré à votre nom, et non à celui d'un prestataire."),
    ],
)

# ------------------------------------------------------------------ WP vs BUILDER
PAGES["wordpress-ou-createur-de-site"] = dict(
    title="WordPress ou créateur de site IA : lequel choisir ?",
    desc="WordPress ou créateur de site avec IA : comparatif honnête sur la liberté, la facilité, le SEO, l'e-commerce et le coût pour choisir l'outil adapté à votre projet.",
    h1="WordPress ou créateur de site : lequel choisir ?",
    crumb="WordPress ou créateur",
    lead="Les deux permettent de créer un site professionnel sans coder. La vraie question : préférez-vous la liberté totale ou la rapidité ?",
    body="""
<h2>Le comparatif en un coup d'œil</h2>
<div class="scroll"><table class="stack">
<thead><tr><th>Critère</th><th>WordPress</th><th>Créateur de site (IA)</th></tr></thead>
<tbody>
<tr><td>Prise en main</td><td>Quelques jours</td><td>Quelques heures</td></tr>
<tr><td>Liberté de design</td><td>Totale (thèmes, constructeurs)</td><td>Dans le cadre des modèles</td></tr>
<tr><td>Extensions</td><td>Des dizaines de milliers</td><td>Fonctions intégrées</td></tr>
<tr><td>SEO</td><td>Très complet avec une extension dédiée</td><td>Bases solides, moins de réglages fins</td></tr>
<tr><td>E-commerce</td><td>WooCommerce, très puissant</td><td>Boutique simple intégrée</td></tr>
<tr><td>Maintenance</td><td>Mises à jour à suivre</td><td>Gérée par la plateforme</td></tr>
<tr><td>Idéal pour</td><td>Sites qui vont évoluer, blogs, boutiques</td><td>Site vitrine rapide, portfolio, test d'idée</td></tr>
</tbody></table></div>

<h2>Choisissez WordPress si…</h2>
<ul>
<li>vous voulez un site qui grandira (blog, nombreuses pages, boutique) ;</li>
<li>le référencement naturel est votre principal canal ;</li>
<li>vous voulez pouvoir changer d'hébergeur ou de prestataire librement.</li>
</ul>

<h2>Choisissez un créateur de site si…</h2>
<ul>
<li>vous voulez être en ligne ce week-end ;</li>
<li>vous ne voulez pas gérer de mises à jour ;</li>
<li>votre site tient en quelques pages.</li>
</ul>
<p>Les créateurs avec IA génèrent désormais une première version du site à partir d'une description de votre activité : textes, structure et images. Il reste à relire et personnaliser, mais le gain de temps est réel.</p>

[[CTA]]

<h2>Mon conseil de développeur</h2>
<p>Si vous hésitez, partez sur WordPress chez un hébergeur qui l'installe en un clic : c'est le choix le plus pérenne. Si votre priorité est de tester une idée vite et à moindre effort, le créateur de site IA est imbattable.</p>
""",
    faq=[
        ("WordPress est-il gratuit ?", "Le logiciel WordPress est gratuit et libre. Vous payez l'hébergement, le nom de domaine et éventuellement un thème ou des extensions premium."),
        ("Peut-on passer d'un créateur de site à WordPress ?", "Oui, mais la migration se fait souvent à la main (copier les textes et les images). C'est faisable pour un petit site, plus lourd pour un gros."),
    ],
)

# ------------------------------------------------------------------ PRIX
PAGES["prix-site-internet"] = dict(
    title="Prix d'un site internet en 2026 : combien prévoir ?",
    desc="Combien coûte un site internet en 2026 : fait soi-même, par un freelance ou une agence. Ordres de grandeur pour un site vitrine, un blog ou un e-commerce.",
    h1="Combien coûte un site internet en 2026 ?",
    crumb="Prix d'un site",
    lead="De quelques dizaines d'euros par an à plusieurs milliers d'euros : tout dépend de qui fait le site et de ce qu'il doit faire. Voici des ordres de grandeur réalistes, constatés sur le marché français.",
    body="""
<h2>Les coûts fixes de tout site</h2>
<div class="scroll"><table>
<thead><tr><th>Poste</th><th class="num">Ordre de grandeur</th></tr></thead>
<tbody>
<tr><td>Nom de domaine (.fr / .com)</td><td class="num">7 – 20 € / an</td></tr>
<tr><td>Hébergement mutualisé</td><td class="num">3 – 15 € / mois</td></tr>
<tr><td>Emails professionnels</td><td class="num">souvent inclus – 5 € / mois</td></tr>
<tr><td>Thème ou extensions premium (optionnel)</td><td class="num">0 – 100 € / an</td></tr>
</tbody></table></div>
<p>Ces montants varient selon les offres et les promotions : vérifiez toujours le prix affiché au moment de la commande, ainsi que le prix au renouvellement.</p>

<h2>Selon qui crée le site</h2>
<div class="scroll"><table class="stack">
<thead><tr><th>Option</th><th>Site vitrine</th><th>E-commerce</th></tr></thead>
<tbody>
<tr><td>Vous-même</td><td>50 – 200 € / an</td><td>100 – 400 € / an</td></tr>
<tr><td>Freelance</td><td>800 – 3 000 €</td><td>2 000 – 6 000 €</td></tr>
<tr><td>Agence web</td><td>2 500 – 8 000 €</td><td>6 000 – 20 000 € et plus</td></tr>
</tbody></table></div>
<p>À ces montants s'ajoute souvent un contrat de maintenance (mises à jour, sauvegardes, petites modifications) pour les sites faits par un professionnel.</p>

[[CTA]]

<h2>Ce qui fait monter la facture</h2>
<ul>
<li>Le design sur mesure plutôt qu'un modèle adapté.</li>
<li>La rédaction des textes et les photos professionnelles.</li>
<li>Les fonctions spécifiques : réservation, espace client, multilingue, connexion à un logiciel.</li>
<li>Le nombre de produits à intégrer pour une boutique.</li>
</ul>

<h2>Comment payer moins sans sacrifier la qualité</h2>
<ul>
<li>Commencez petit : 5 pages bien faites valent mieux que 20 pages vides.</li>
<li>Rédigez vous-même les textes, vous connaissez votre métier mieux que quiconque.</li>
<li>Prenez un hébergement sur une durée longue quand le tarif est avantageux.</li>
<li>Faites appel à un pro seulement pour ce qui compte : le design de l'accueil, ou un audit avant mise en ligne.</li>
</ul>
""",
    faq=[
        ("Pourquoi de tels écarts de prix ?", "Parce qu'un site peut aller d'un modèle légèrement personnalisé à une création entièrement sur mesure avec rédaction, photos, stratégie SEO et fonctions spécifiques. Comparez toujours ce qui est inclus dans chaque devis."),
        ("Le site m'appartient-il si je le fais faire ?", "Il devrait. Demandez que le domaine et l'hébergement soient à votre nom et que les codes d'accès vous soient remis à la livraison."),
    ],
)

# ------------------------------------------------------------------ TRANSPARENCE
PAGES["transparence"] = dict(
    title="Affiliation et transparence",
    desc="Comment ce site est financé : liens de parrainage Hostinger, commissions et indépendance éditoriale.",
    h1="Affiliation et transparence",
    crumb="Transparence",
    lead="Ce site est gratuit et sans publicité. Il est financé par un lien de parrainage : voici exactement comment ça fonctionne.",
    noindex=False,
    body="""
<h2>Comment ce site gagne de l'argent</h2>
<p>Les boutons « Démarrer avec Hostinger » mènent vers Hostinger via mon lien de parrainage. Si vous commandez une offre éligible par ce lien, Hostinger me verse une commission. Vous ne payez rien de plus : le parrainage vous donne au contraire une réduction supplémentaire sur votre première commande, selon les conditions en vigueur chez Hostinger.</p>
<p>Ces liens sont signalés comme commerciaux (attribut <code>rel="sponsored"</code>) et la mention « lien de parrainage » apparaît à côté de chacun.</p>

<h2>Indépendance éditoriale</h2>
<p>Les guides sont écrits à partir de mon expérience de développeur web. Hostinger ne relit pas et ne valide pas ces contenus. Quand Hostinger n'est pas le bon choix pour un besoin précis, je le dis.</p>

<h2>Pas de cookies, pas de pistage</h2>
<p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience tiers. Le suivi du parrainage se fait uniquement sur le site d'Hostinger, une fois que vous cliquez.</p>
""",
    faq=[],
)

# ------------------------------------------------------------------ MENTIONS LÉGALES
PAGES["mentions-legales"] = dict(
    title="Mentions légales",
    desc="Mentions légales et politique de confidentialité du site.",
    h1="Mentions légales",
    crumb="Mentions légales",
    lead="",
    noindex=True,
    body="""
<h2>Éditeur du site</h2>
<p>{LEGAL_NAME}<br>{LEGAL_ADDRESS}<br>{LEGAL_SIRET}<br>Contact : {LEGAL_EMAIL}<br>Directeur de la publication : {AUTHOR}</p>

<h2>Hébergeur</h2>
<p>{HOST_INFO}</p>

<h2>Propriété intellectuelle</h2>
<p>Les textes et illustrations de ce site sont la propriété de l'éditeur. Toute reproduction sans autorisation est interdite. Les marques citées appartiennent à leurs titulaires respectifs.</p>

<h2>Données personnelles</h2>
<p>Ce site ne collecte aucune donnée personnelle, ne dépose aucun cookie et n'utilise pas d'outil de mesure d'audience. Les journaux techniques du serveur sont gérés par l'hébergeur. Pour toute question : {LEGAL_EMAIL}.</p>

<h2>Liens commerciaux</h2>
<p>Certains liens sont des liens de parrainage rémunérés. Voir [[link:transparence|Affiliation et transparence]].</p>
""",
    faq=[],
)
