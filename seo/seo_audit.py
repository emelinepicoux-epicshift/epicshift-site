#!/usr/bin/env python3
"""Audit SEO + GEO du site Epic Shift, à partir d'un dossier contenant le site généré (clone de la branche main).

Usage : python3 seo_audit.py <dossier_du_site> [--json sortie.json]
Sans dépendance externe. Vérifie chaque page HTML et le site dans son ensemble, et calcule un score sur 100.
"""
import json, os, re, sys, html
from collections import Counter, defaultdict

SITE = "https://www.epicshift.fr"

# Mots-clés suivis (priorités d'Emeline au 01/01/2027 : bilan local + entrepreneurs)
KEYWORDS = {
    "bilan local": {
        "page": "bilan-de-competences-carvin.html",
        "requetes": ["bilan de compétences carvin", "bilan de compétences hénin-beaumont", "bilan de compétences lens",
                     "bilan de compétences douai", "bilan de compétences pas-de-calais", "bilan de compétences bassin minier"],
        "termes": ["bilan de compétences", "carvin"],
    },
    "entrepreneurs": {
        "page": "accompagnement-entrepreneurs.html",
        "requetes": ["accompagnement entrepreneur carvin", "accompagnement entrepreneur pas-de-calais",
                     "mentor entrepreneur hauts-de-france", "coaching entrepreneur lens", "accompagnement entrepreneur en ligne"],
        "termes": ["entrepreneur", "accompagnement"],
    },
}

def txt(s):
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()

def norm(s):
    return txt(s).lower().replace("’", "'")

def audit_page(path, rel):
    s = open(path, encoding="utf-8").read()
    g = lambda pat: (re.search(pat, s, re.S | re.I) or [None, None])[1]
    title = html.unescape(g(r"<title>(.*?)</title>") or "")
    desc = html.unescape(g(r'<meta name="description" content="([^"]*)"') or "")
    canon = g(r'<link rel="canonical" href="([^"]*)"')
    robots = g(r'<meta name="robots" content="([^"]*)"') or ""
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", s, re.S | re.I)
    h2s = re.findall(r"<h2[^>]*>(.*?)</h2>", s, re.S | re.I)
    main = re.search(r"<main.*?</main>", s, re.S | re.I)
    body_text = txt(main.group(0)) if main else txt(s)
    words = len(body_text.split())
    imgs = re.findall(r"<img\b[^>]*>", s, re.I)
    no_alt = [i for i in imgs if not re.search(r'\balt="', i)]  # alt="" = image décorative, c'est correct
    links = re.findall(r'<a\b[^>]*href="([^"#]+)', s, re.I)
    internes = sorted({l for l in links if not l.startswith(("http", "mailto:", "tel:"))})
    types = []
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            d = json.loads(b)
        except Exception:
            types.append("JSON-LD INVALIDE"); continue
        stack = [d]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                t = x.get("@type")
                if t: types += t if isinstance(t, list) else [t]
                stack += list(x.values())
            elif isinstance(x, list):
                stack += x
    og = bool(re.search(r'property="og:title"', s)) and bool(re.search(r'property="og:image"', s))
    repere = "Bloc " in s and 'class="repere"' in s
    problemes, conseils = [], []
    if rel == "404.html":
        return {"page": rel, "url": SITE + "/404.html", "titre": title, "titre_len": len(title), "description": desc, "description_len": len(desc),
                "h1": [txt(h) for h in h1s], "h2": [], "mots": words, "images": len(imgs), "images_sans_alt": 0, "liens_internes": internes,
                "schemas": [], "noindex": True, "problemes": [], "conseils": [], "_texte": ""}
    if not title: problemes.append("Titre absent")
    elif len(title) > 65: conseils.append(f"Titre long ({len(title)} car.) : Google risque de le couper après ~60 caractères")
    elif len(title) < 30: conseils.append(f"Titre court ({len(title)} car.) : il peut porter plus de mots-clés")
    if not desc: problemes.append("Description absente")
    elif len(desc) > 165: conseils.append(f"Description longue ({len(desc)} car.) : vise 120 à 160")
    elif len(desc) < 90: conseils.append(f"Description courte ({len(desc)} car.) : vise 120 à 160")
    if len(h1s) != 1: problemes.append(f"{len(h1s)} titres H1 (il en faut exactement 1)")
    if not canon and "noindex" not in robots: problemes.append("Balise canonical absente")
    if no_alt: problemes.append(f"{len(no_alt)} image(s) sans texte alternatif")
    if "JSON-LD INVALIDE" in types: problemes.append("Données structurées invalides")
    if not og: conseils.append("Balises de partage (Open Graph) incomplètes")
    if repere: problemes.append("Repères d'aperçu (« Bloc … ») publiés par erreur")
    if words < 300 and "noindex" not in robots and rel not in ("404.html",):
        conseils.append(f"Contenu mince ({words} mots) : Google et les IA préfèrent des pages qui répondent vraiment à une question")
    return {"page": rel, "url": SITE + "/" + ("" if rel == "index.html" else rel), "titre": title, "titre_len": len(title),
            "description": desc, "description_len": len(desc), "h1": [txt(h) for h in h1s], "h2": [txt(h) for h in h2s],
            "mots": words, "images": len(imgs), "images_sans_alt": len(no_alt), "liens_internes": internes,
            "schemas": sorted(set(types)), "noindex": "noindex" in robots, "problemes": problemes, "conseils": conseils,
            "_texte": norm(s)}

def resolve(base_rel, href):
    d = os.path.dirname(base_rel)
    p = os.path.normpath(os.path.join(d, href)).replace("\\", "/")
    return p

def main(root, out=None):
    pages = []
    for dp, _, fs in os.walk(root):
        if "/.git" in dp: continue
        for f in fs:
            if f.endswith(".html"):
                full = os.path.join(dp, f)
                pages.append(audit_page(full, os.path.relpath(full, root).replace("\\", "/")))
    pages.sort(key=lambda p: p["page"])
    noms = {p["page"] for p in pages}
    entrants = Counter()
    for p in pages:
        for l in p["liens_internes"]:
            r = resolve(p["page"], l)
            if r.endswith("/"): r += "index.html"
            if r in noms and r != p["page"]: entrants[r] += 1
    site_pb, site_cs = [], []
    # Pages orphelines
    for p in pages:
        p["liens_entrants"] = entrants[p["page"]]
        if p["liens_entrants"] == 0 and p["page"] not in ("index.html", "404.html"):
            p["problemes"].append("Page orpheline : aucune autre page ne pointe vers elle")
    # Titres / descriptions en double
    for champ in ("titre", "description"):
        c = Counter(p[champ] for p in pages if p[champ] and not p["noindex"] and p["page"] != "404.html")
        for v, n in c.items():
            if n > 1: site_pb.append(f"{champ.capitalize()} identique sur {n} pages : « {v[:60]}… »")
    # Fichiers du site
    ex = lambda f: os.path.exists(os.path.join(root, f))
    sitemap = open(os.path.join(root, "sitemap.xml"), encoding="utf-8").read() if ex("sitemap.xml") else ""
    robots = open(os.path.join(root, "robots.txt"), encoding="utf-8").read() if ex("robots.txt") else ""
    if not sitemap: site_pb.append("sitemap.xml absent")
    if "Sitemap:" not in robots: site_pb.append("robots.txt ne déclare pas le sitemap")
    if re.search(r"Disallow:\s*/\s*$", robots, re.M): site_pb.append("robots.txt bloque tout le site")
    for p in pages:
        if not p["noindex"] and p["page"] != "404.html" and p["url"] not in sitemap:
            site_pb.append(f"Page absente du sitemap : {p['page']}")
    # GEO : lisibilité par les IA
    geo = {"llms_txt": ex("llms.txt"), "faq_schema": sum("FAQPage" in p["schemas"] for p in pages),
           "organisation_schema": any(t in p["schemas"] for p in pages for t in ("ProfessionalService", "LocalBusiness", "Organization")),
           "personne_schema": any("Person" in p["schemas"] for p in pages),
           "ia_bloquees": [b for b in ("GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "CCBot") if re.search(rf"User-agent:\s*{b}\s*\n\s*Disallow:\s*/", robots)]}
    if not geo["llms_txt"]: site_cs.append("Ajouter un fichier llms.txt qui résume le site pour les IA")
    if geo["ia_bloquees"]: site_pb.append("robots.txt bloque des robots d'IA : " + ", ".join(geo["ia_bloquees"]))
    # Mots-clés
    kw = {}
    for nom, k in KEYWORDS.items():
        p = next((x for x in pages if x["page"] == k["page"]), None)
        if not p:
            kw[nom] = {"page": k["page"], "existe": False}; site_pb.append(f"Page cible absente pour « {nom} » : {k['page']}"); continue
        t, d, h = p["titre"].lower(), p["description"].lower(), " ".join(p["h1"]).lower()
        present = {terme: {"titre": terme in t, "description": terme in d, "h1": terme in h, "occurrences": p["_texte"].count(terme)} for terme in k["termes"]}
        kw[nom] = {"page": k["page"], "existe": True, "requetes": k["requetes"], "termes": present, "liens_entrants": p["liens_entrants"], "mots": p["mots"]}
        for terme, v in present.items():
            if not v["titre"]: site_cs.append(f"« {terme} » n'est pas dans le titre de la page {nom} ({k['page']})")
    # Score
    n_pb = sum(len(p["problemes"]) for p in pages) + len(site_pb)
    n_cs = sum(len(p["conseils"]) for p in pages) + len(site_cs)
    score = max(0, round(100 - 8 * n_pb - 1.5 * n_cs))  # un problème pèse 8 points, un conseil 1,5
    for p in pages: p.pop("_texte", None)
    res = {"score": score, "nb_pages": len(pages), "problemes_site": site_pb, "conseils_site": site_cs, "geo": geo,
           "mots_cles": kw, "pages": pages,
           "total_problemes": n_pb, "total_conseils": n_cs}
    if out:
        json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return res

if __name__ == "__main__":
    root = sys.argv[1]
    out = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    r = main(root, out)
    print(f"Score : {r['score']}/100 · {r['nb_pages']} pages · {r['total_problemes']} problèmes · {r['total_conseils']} conseils")
    for x in r["problemes_site"]: print("  [site] PROBLÈME", x)
    for x in r["conseils_site"]: print("  [site] conseil", x)
    for p in r["pages"]:
        for x in p["problemes"]: print(f"  [{p['page']}] PROBLÈME", x)
        for x in p["conseils"]: print(f"  [{p['page']}] conseil", x)
    print("GEO :", json.dumps(r["geo"], ensure_ascii=False))
