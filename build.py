#!/usr/bin/env python3
"""Génère le site statique dans ./dist  (python3 build.py)
   python3 build.py --preview  -> liens en .../index.html (aperçu hors serveur)"""
import html, json, re, shutil, sys
from pathlib import Path
import config as C
from content import PAGES, GUIDES

PREVIEW = "--preview" in sys.argv
OUT = Path(__file__).parent / ("preview" if PREVIEW else "dist")

def depth(slug): return 0 if slug == "" else slug.count("/") + 1

def href(target, current):
    up = "../" * depth(current)
    path = f"{target}/" if target else ""
    if PREVIEW: path += "index.html"
    return (up + path) or "./"

def abs_url(slug): return f"{C.DOMAIN}/{slug + '/' if slug else ''}"

def go(current): return href("go/hostinger", current)

def cta(current):
    return f'''<aside class="cta">
  <div><p class="cta-t">Lancez votre site avec Hostinger</p>
  <p>Hébergement rapide, certificat SSL, WordPress en un clic ou créateur de site IA. En passant par ce lien, vous obtenez <strong>20&nbsp;% de réduction supplémentaire</strong> sur votre première offre.</p></div>
  <div class="cta-a"><a class="btn" href="{go(current)}" rel="sponsored nofollow">Démarrer avec Hostinger</a>
  <small>Lien de parrainage · <a href="{href('transparence', current)}">comment ça marche</a></small></div>
</aside>'''

def label_stack(body):
    def fix(m):
        t = m.group(0)
        heads = re.findall(r"<th(?:\s[^>]*)?>(.*?)</th>", t)
        def row(r):
            i = iter(heads)
            return re.sub(r"<td([^>]*)>", lambda c: f'<td{c.group(1)} data-l="{next(i, "")}">', r.group(0))
        return re.sub(r"<tr>(?:(?!</tr>).)*<td.*?</tr>", row, t, flags=re.S)
    return re.sub(r'<table class="stack">.*?</table>', fix, body, flags=re.S)

def render_body(body, current):
    body = label_stack(body)
    body = body.replace("[[CTA]]", cta(current))
    body = re.sub(r"\[\[link:([^|\]]*)\|([^\]]+)\]\]",
                  lambda m: f'<a href="{href(m.group(1), current)}">{m.group(2)}</a>', body)
    for k in ("LEGAL_NAME","LEGAL_ADDRESS","LEGAL_SIRET","LEGAL_EMAIL","HOST_INFO","AUTHOR"):
        body = body.replace("{%s}" % k, html.escape(getattr(C, k)))
    toc = []
    def add_id(m):
        text = re.sub("<[^>]+>", "", m.group(1))
        sid = re.sub(r"[^a-z0-9]+", "-", text.lower().translate(str.maketrans("àâäéèêëîïôöùûüç’'", "aaaeeeeiioouuuc--"))).strip("-")[:50]
        toc.append((sid, text))
        return f'<h2 id="{sid}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", add_id, body)
    return body, toc

HERO_SVG = '''<svg viewBox="0 0 520 400" role="img" aria-label="Illustration : une fenêtre de navigateur dont les blocs du site s'assemblent">
<defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--blue)"/><stop offset="1" stop-color="var(--blue2)"/></linearGradient></defs>
<ellipse cx="260" cy="378" rx="210" ry="14" fill="var(--shade)"/>
<rect x="40" y="30" width="440" height="330" rx="18" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>
<rect x="40" y="30" width="440" height="46" rx="18" fill="var(--soft)"/><rect x="40" y="60" width="440" height="16" fill="var(--soft)"/>
<circle cx="68" cy="53" r="6" fill="var(--coral)"/><circle cx="88" cy="53" r="6" fill="var(--sun)"/><circle cx="108" cy="53" r="6" fill="var(--mint)"/>
<rect x="134" y="42" width="250" height="22" rx="11" fill="var(--card)"/>
<path d="M150 49h6v8h-6z" fill="var(--mint)"/><text x="164" y="58" font-size="12" fill="var(--muted)" font-family="system-ui,sans-serif">https://monentreprise.fr</text>
<rect x="66" y="98" width="388" height="118" rx="12" fill="url(#g1)"/>
<rect x="88" y="124" width="170" height="16" rx="8" fill="#fff" opacity=".95"/><rect x="88" y="150" width="130" height="10" rx="5" fill="#fff" opacity=".6"/>
<rect x="88" y="176" width="92" height="24" rx="12" fill="var(--coral)"/>
<g class="float"><rect x="300" y="116" width="128" height="84" rx="10" fill="#fff" opacity=".18"/><path d="M318 186l26-32 20 22 14-14 34 24z" fill="#fff" opacity=".85"/><circle cx="398" cy="136" r="9" fill="var(--sun)"/></g>
<g><rect x="66" y="232" width="120" height="104" rx="12" fill="var(--soft)"/><rect x="200" y="232" width="120" height="104" rx="12" fill="var(--soft)"/>
<rect class="drop" x="334" y="232" width="120" height="104" rx="12" fill="var(--soft)" stroke="var(--blue)" stroke-width="2" stroke-dasharray="6 6"/>
<rect x="82" y="250" width="40" height="40" rx="10" fill="var(--blue)" opacity=".2"/><rect x="82" y="302" width="86" height="8" rx="4" fill="var(--line)"/><rect x="82" y="316" width="60" height="8" rx="4" fill="var(--line)"/>
<rect x="216" y="250" width="40" height="40" rx="10" fill="var(--coral)" opacity=".25"/><rect x="216" y="302" width="86" height="8" rx="4" fill="var(--line)"/><rect x="216" y="316" width="60" height="8" rx="4" fill="var(--line)"/></g>
<g class="block"><rect x="350" y="200" width="120" height="104" rx="12" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>
<rect x="366" y="218" width="40" height="40" rx="10" fill="var(--mint)" opacity=".35"/><rect x="366" y="270" width="86" height="8" rx="4" fill="var(--line)"/><rect x="366" y="284" width="60" height="8" rx="4" fill="var(--line)"/>
<path d="M452 296l14 34 6-14 14-6z" fill="var(--ink)" stroke="var(--card)" stroke-width="2"/></g>
</svg>'''

def layout(slug, p, main_html, schema):
    title = p["title"] if slug == "" else f'{p["title"]} | {C.SITE_NAME}'
    robots = '<meta name="robots" content="noindex,follow">' if p.get("noindex") else '<meta name="robots" content="index,follow,max-image-preview:large">'
    css = ("../" * depth(slug)) + "assets/style.css"
    nav = "".join(f'<a href="{href(s, slug)}"{" aria-current=page" if s == slug else ""}>{t}</a>' for s, t in
                  [("creer-site-vitrine","Créer un site"),("choisir-hebergeur-web","Hébergeur"),("nom-de-domaine","Domaine"),("prix-site-internet","Prix")])
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="claude:search" content="Site éditorial en français pour apprendre à créer un site internet : guides sur l'hébergement, le nom de domaine, WordPress, les prix et la création d'un site vitrine. Mise en page claire de magazine pratique, bleu vif et corail, avec encadrés d'appel à l'action vers un hébergeur.">
<meta name="description" content="{html.escape(p["desc"])}">
{robots}
<link rel="canonical" href="{abs_url(slug)}">
<meta property="og:type" content="{"website" if slug=="" else "article"}">
<meta property="og:title" content="{html.escape(p["title"])}">
<meta property="og:description" content="{html.escape(p["desc"])}">
<meta property="og:url" content="{abs_url(slug)}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{C.SITE_NAME}">
<meta name="theme-color" content="#2b4bff">
<link rel="icon" href="{'../' * depth(slug)}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{css}">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="{href("", slug)}"><svg viewBox="0 0 32 32" width="28" height="28" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#2b4bff"/><rect x="7" y="20" width="18" height="5" rx="1.5" fill="#fff"/><rect x="10" y="13.5" width="12" height="5" rx="1.5" fill="#fff" opacity=".75"/><rect x="13.5" y="7" width="5" height="5" rx="1.5" fill="#ff5a36"/></svg>{C.SITE_NAME}</a>
<nav class="scroll" aria-label="Guides">{nav}</nav>
</div></header>
{main_html}
<footer class="foot"><div class="wrap">
<p><strong>{C.SITE_NAME}</strong> — des guides honnêtes pour créer son site internet, par {C.AUTHOR}.</p>
<p class="disc">Ce site contient des liens de parrainage Hostinger : si vous commandez par ces liens, l'auteur perçoit une commission, sans surcoût pour vous. <a href="{href("transparence", slug)}">En savoir plus</a>.</p>
<p class="links"><a href="{href("transparence", slug)}">Transparence</a><a href="{href("mentions-legales", slug)}">Mentions légales</a><a href="{C.AUTHOR_URL}">Oswald Solutions</a></p>
</div></footer>
</body>
</html>'''

def crumbs_schema(slug, p):
    items = [{"@type":"ListItem","position":1,"name":"Accueil","item":abs_url("")}]
    if slug: items.append({"@type":"ListItem","position":2,"name":p.get("crumb", p["h1"]),"item":abs_url(slug)})
    return {"@type":"BreadcrumbList","itemListElement":items}

def faq_html(faq):
    if not faq: return ""
    qs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    return f'<section class="faq"><h2 id="faq">Questions fréquentes</h2>{qs}</section>'

def build_page(slug, p):
    body, toc = render_body(p["body"], slug)
    graph = [crumbs_schema(slug, p)]
    author = {"@type":"Person","name":C.AUTHOR,"jobTitle":C.AUTHOR_ROLE,"url":C.AUTHOR_URL}
    if p["faq"]:
        graph.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faq"]]})
    if slug == "":
        graph.append({"@type":"WebSite","name":C.SITE_NAME,"url":abs_url(""),"inLanguage":"fr-FR"})
    if slug in GUIDES or slug == "":
        graph.append({"@type":"Article","headline":p["h1"],"description":p["desc"],"author":author,
                      "datePublished":C.UPDATED,"dateModified":C.UPDATED,"inLanguage":"fr-FR","mainEntityOfPage":abs_url(slug)})
    schema = {"@context":"https://schema.org","@graph":graph}

    if p["faq"]: toc.append(("faq", "Questions fréquentes"))
    toc_html = ""
    if len(toc) > 2:
        toc_html = '<nav class="toc" aria-label="Sommaire"><p>Sommaire</p><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + "</ol></nav>"

    byline = f'<p class="by">Par <a href="{C.AUTHOR_URL}">{C.AUTHOR}</a> · Mis à jour le {C.UPDATED_FR}</p>' if (slug in GUIDES or slug == "") else ""
    related = ""
    if slug in GUIDES or slug == "":
        cards = "".join(f'<a class="card" href="{href(g, slug)}"><span class="card-k">Guide</span><span class="card-t">{PAGES[g]["h1"]}</span><span class="card-d">{PAGES[g]["desc"]}</span></a>'
                        for g in GUIDES if g != slug)
        related = f'<section class="band rel"><div class="wrap"><h2 class="rel-t">{"Tous les guides" if slug=="" else "À lire ensuite"}</h2><div class="cards">{cards}</div></div></section>'
    authorbox = ""
    if slug in GUIDES or slug == "":
        authorbox = f'<aside class="author"><div class="av" aria-hidden="true">MH</div><div><p class="a-n">{C.AUTHOR}</p><p>{C.AUTHOR_ROLE}. Je conçois et mets en ligne des sites pour des TPE, artisans et indépendants. Ces guides résument ce que je conseille à mes clients avant de démarrer.</p></div></aside>'

    if slug == "":
        head = f'''<section class="hero band"><div class="wrap hero-g">
<div><h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p>
<div class="hero-a"><a class="btn" href="{go(slug)}" rel="sponsored nofollow">Démarrer avec Hostinger</a><a class="btn ghost" href="{href("creer-site-vitrine", slug)}">Lire la méthode</a></div>
<p class="note">Lien de parrainage : 20&nbsp;% de réduction supplémentaire pour vous sur la première offre éligible.</p>{byline}</div>
<div class="hero-p">{HERO_SVG}</div></div></section>'''
    else:
        bc = f'<nav class="bc" aria-label="Fil d\'Ariane"><a href="{href("", slug)}">Accueil</a><span aria-hidden="true">›</span><span>{p.get("crumb", p["h1"])}</span></nav>'
        head = f'<section class="phead band"><div class="wrap"><div class="ph">{bc}<h1>{p["h1"]}</h1>' + (f'<p class="lead">{p["lead"]}</p>' if p["lead"] else "") + f'{byline}</div></div></section>'

    main = f'''<main>{head}
<section class="band"><div class="wrap art-g">{toc_html}<article class="prose">{body}{faq_html(p["faq"])}{authorbox}</article></div></section>
{related}</main>'''
    out = OUT / slug / "index.html" if slug else OUT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(layout(slug, p, main, schema), encoding="utf-8")

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    shutil.copy(Path(__file__).parent / "style.css", OUT / "assets/style.css")
    (OUT / "assets/favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#2b4bff"/><rect x="7" y="20" width="18" height="5" rx="1.5" fill="#fff"/><rect x="10" y="13.5" width="12" height="5" rx="1.5" fill="#fff" opacity=".75"/><rect x="13.5" y="7" width="5" height="5" rx="1.5" fill="#ff5a36"/></svg>')
    for slug, p in PAGES.items(): build_page(slug, p)

    # Redirection /go/hostinger/ (secours si .htaccess non pris en compte)
    g = OUT / "go/hostinger"; g.mkdir(parents=True)
    g.joinpath("index.html").write_text(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>Redirection vers Hostinger</title><meta http-equiv="refresh" content="0;url={C.REF_LINK}"></head><body><p>Redirection vers Hostinger… <a href="{C.REF_LINK}" rel="sponsored nofollow">Cliquez ici si rien ne se passe</a>.</p><script>location.replace({json.dumps(C.REF_LINK)})</script></body></html>''', encoding="utf-8")

    # .htaccess (Hostinger = LiteSpeed, compatible Apache)
    (OUT / ".htaccess").write_text(f'''# Redirection du lien de parrainage (modifiable ici sans toucher aux pages)
RewriteEngine On
RewriteRule ^go/hostinger/?$ {C.REF_LINK} [R=302,L,NE]

# Forcer HTTPS et le domaine principal
RewriteCond %{{HTTPS}} off
RewriteRule ^ https://%{{HTTP_HOST}}%{{REQUEST_URI}} [R=301,L]

ErrorDocument 404 /404.html

# Cache navigateur
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/css "access plus 1 month"
ExpiresByType image/svg+xml "access plus 1 month"
ExpiresByType text/html "access plus 1 hour"
</IfModule>
''', encoding="utf-8")

    # Cloudflare Pages : redirections et en-têtes (équivalent du .htaccess)
    (OUT / "_redirects").write_text(f"/go/hostinger {C.REF_LINK} 302\n/go/hostinger/ {C.REF_LINK} 302\n", encoding="utf-8")
    (OUT / "_headers").write_text("/assets/*\n  Cache-Control: public, max-age=2592000\n/go/*\n  X-Robots-Tag: noindex, nofollow\n", encoding="utf-8")

    (OUT / "robots.txt").write_text(f"User-agent: *\nDisallow: /go/\n\nSitemap: {C.DOMAIN}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{abs_url(s)}</loc><lastmod>{C.UPDATED}</lastmod></url>" for s, p in PAGES.items() if not p.get("noindex"))
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "404.html").write_text(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page introuvable | {C.SITE_NAME}</title><link rel="stylesheet" href="/assets/style.css"></head><body><main class="band"><div class="wrap narrow"><h1>Page introuvable</h1><p class="lead">Cette page n\'existe pas ou a été déplacée.</p><p><a class="btn" href="/">Retour aux guides</a></p></div></main></body></html>', encoding="utf-8")
    print("OK ->", OUT)

if __name__ == "__main__":
    main()
