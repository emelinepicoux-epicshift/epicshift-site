# -*- coding: utf-8 -*-
"""Générateur du site Epic Shift. Modifier CONFIG puis relancer : python3 build.py"""
import json, os, datetime

# ======================= CONFIG (à compléter) =======================
CONFIG = {
    "site_url": "https://www.epicshift.fr",
    "email": os.environ.get("EPIC_EMAIL") or "contact@epicshift.fr",   # l'adresse est lue dans la variable EPIC_EMAIL
    "telephone": "06 31 62 88 63",
    "cpf_url": "https://www.moncompteformation.gouv.fr/espace-prive/html/#/formation/recherche/82439539600016_BCCoopLearning/82439539600016_BCEPI?contexteFormation=ACTIVITE_PROFESSIONNELLE",
    "linktree_url": "https://linktr.ee/emeline_epicshift",
    "booking_url": "https://cal.com/epicshift/bilan30",          # appel découverte bilan de compétences
    "booking_entrepreneur_url": "https://cal.com/epicshift/clarte30",  # appel découverte accompagnement entrepreneurs
    "atelier_url": "https://cal.com/epicshift/events",          # lien d'inscription aux ateliers (vide = appel découverte)
    "podcast_url": "https://open.spotify.com/show/6GZ2iG5FUcPNSzS9YnGdke",
    "podcast_all_url": "https://pod.link/1888417790",
    "temoignage_url": "https://tally.so/r/jexBpY",       # formulaire Tally : candidature interview podcast   # lien unique vers toutes les plateformes d'écoute
    "apple_url": "https://podcasts.apple.com/fr/podcast/epic-shift-reconversion-bilan-de-comp%C3%A9tences-et/id1888417790",
    "linkedin_url": "https://www.linkedin.com/in/emeline-picoux-3176232a/",
    "instagram_url": "https://www.instagram.com/emeline.epicshift/",
    "google_url": "https://share.google/41bWtGfGa4pjctiGv",           # lien de ta fiche Google Business Profile
    # --- Coopérative (sources : coopconnexion.fr/mention-legales et sites d'entrepreneurs de la CAE)
    "cae_forme": "société coopérative d'intérêt collectif par actions simplifiée (SCIC SAS)",
    "cae_capital": "32 400 €",
    "cae_adresse": "18 rue Victor Picard, 62300 Lens",
    "cae_siret": "824 395 396 00016",
    "cae_tva": "FR92824395396",
    "cae_rcs": "824 395 396 R.C.S. Arras",
    "nda": "32620301162",       # déclaration d'activité de CoopConnexion (préfet de région Hauts-de-France)
    "qualiopi": "298512-4",
    "mediateur": "",            # médiateur de la consommation de CoopConnexion
    "hebergeur": "",            # vide = GitHub Pages
    # --- Interview / presse
    "interview": {
        "podcast": "Libertés en vrai (et en vrac)",
        "titre": "La liberté d'être différente avec Emeline",
        "url": "https://smartlink.ausha.co/libertes-en-vrai-et-en-vrac/la-liberte-d-etre-differente-avec-emeline-29",
        "video_url": "https://www.youtube.com/watch?v=DoJL04R0LS0",
        "site_url": "https://www.libertesenvrai.fr/le-podcast",
        "numero": "29", "date": "2026-12-16", "date_fr": "16 décembre 2026", "duree": "58 min",
        "slug": "interview-libertes-en-vrai-liberte-d-etre-differente",
        "animatrice": "Marine Desplas",
        "chapo": "« Trop forte, trop en colère, trop grande gueule. Et alors ? » Dans l'épisode 29 du podcast Libertés en vrai (et en vrac), Marine Desplas m'a invitée à raconter mon chemin : celui d'une femme qui a longtemps couru après une réussite qui n'était pas la sienne, avant de construire sa propre définition.",
        "points": [
            "<strong>Grandir avec le droit d'être en colère</strong> : treize ans de karaté pour canaliser une énergie qu'on me demandait souvent de contenir.",
            "<strong>Les jeux vidéo comme refuge</strong> : adolescente, c'est là que je me sentais le plus moi-même. C'est aussi là que j'ai forgé une partie de ma posture d'aujourd'hui.",
            "<strong>Un corps qui alerte, encore et encore</strong> : à 17 ans, un genou qui met fin à la ceinture noire, puis des signaux répétés qu'il a fallu apprendre à écouter.",
            "<strong>Une réussite héritée</strong> : manager à 24 ans, puis, après l'arrivée de mes filles et ma sortie du salariat, une question qui change tout : « c'est quoi la réussite pour toi ? »",
            "<strong>Devenir indépendante sans renier ses valeurs</strong> : liberté, respect de mon rythme, et ce que je veux transmettre à mes filles.",
        ],
    },
    "bandeau_fetes": True,      # bandeau des fêtes (affiché jusqu'au 31/12/2026)
    "bandeau_cap": True,        # bandeau « Cap ou pas Cap ? » (affiché du 01/01 au 12/02/2027)
    "cap_interet_url": "https://tally.so/r/jeLZZa",   # formulaire Tally : intérêt / questions / prochaine édition de Cap ou pas Cap ?
    # --- Shift Lab (ateliers payants) ---
    "shift_lab_url": "https://book.stripe.com/fZu3cw8Nvfe66UA8pees000",   # lien de paiement Stripe (Payment Link)
    "shift_lab_complet": False,   # True quand les 8 places sont vendues : le bouton de paiement disparaît et le bloc affiche « Complet »
    "cap_url": "https://calendly.com/ohanature/cap-ou-pas-cap?month=2027-02",              # lien d'inscription à la journée du 12 février (Calendly de Tracy)
    "apercu_reperes": os.environ.get("EPIC_APERCU", "1") != "0",   # EPIC_APERCU=0 pour la version en ligne     # True = repères de blocs et emplacements photo visibles (False avant la mise en ligne)
    "avis": [],                 # vrais avis Google : [("texte", "Prénom"), ...]
}
OUT = os.environ.get("EPIC_OUT", "/home/claude/epicshift")
TODAY = "2026-12-18"
TODAY_FR = "18 décembre 2026"
ART_DATE = "2026-12-07"
# ===================================================================

C = CONFIG
NOM = "Emeline Picoux"
MARQUE = "Epic Shift"

# Quel appel découverte selon la page : bilan, entrepreneur, ou page Contact pour choisir
PAGES_BILAN = {"bilan-de-competences.html", "bilan-de-competences-carvin.html", "blog/faire-le-point-pas-tout-quitter.html", "blog/perte-de-sens-metier-ou-environnement.html"}
PAGES_ENTREP = {"accompagnement-entrepreneurs.html", "ateliers.html"}
def booking(path=""):
    if path in PAGES_BILAN: return C["booking_url"]
    if path in PAGES_ENTREP: return C["booking_entrepreneur_url"]
    return "{r}contact.html#rdv"

def ext(url):  # liens externes
    return f' href="{url}" target="_blank" rel="noopener"'

def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

ORG_ID = C["site_url"] + "/#organisation"
PERSON_ID = C["site_url"] + "/#emeline"
same_as = [u for u in [C["linkedin_url"], C["instagram_url"], C["podcast_url"], C.get("apple_url",""), C.get("podcast_all_url",""), C["google_url"]] if u]

ORG = {
    "@context": "https://schema.org",
    "@type": ["ProfessionalService", "LocalBusiness"],
    "@id": ORG_ID,
    "name": "Epic Shift",
    "alternateName": "Epic Shift – Emeline Picoux",
    "description": "Agence d'accompagnement professionnel fondée par Emeline Picoux pour retrouver du souffle dans sa journée pro : bilan de compétences 100 % à distance finançable (CPF, employeur, France Travail…), accompagnement d'entrepreneurs et des transitions professionnelles (structure, positionnement, prix, posture), ateliers gratuits en visio « Le shift du mois ». Activité exercée au sein de la coopérative CoopConnexion. Basée à Carvin (62220), Hauts-de-France, accompagnements en visio dans toute la France.",
    "url": C["site_url"] + "/",
    "logo": C["site_url"] + "/img/logo-horizontal.png",
    "image": C["site_url"] + "/img/photo-portrait.jpg",
    "email": C["email"],
    "telephone": "+33 6 31 62 88 63",
    "founder": {"@id": PERSON_ID},
    "foundingDate": "2026-09-01",
    "address": {"@type": "PostalAddress", "addressLocality": "Carvin", "postalCode": "62220",
                "addressRegion": "Hauts-de-France", "addressCountry": "FR"},
    "areaServed": [{"@type": "City", "name": n} for n in ["Carvin", "Lens", "Hénin-Beaumont", "Douai", "Lille", "Arras"]]
                  + [{"@type": "AdministrativeArea", "name": "Hauts-de-France"}, {"@type": "Country", "name": "France"}],
    "knowsAbout": ["bilan de compétences", "reconversion professionnelle", "quête de sens au travail",
                   "confiance en soi", "posture professionnelle", "accompagnement d'entrepreneurs",
                   "positionnement", "organisation du travail", "prise de décision", "Human Design", "sur-adaptation", "épuisement professionnel"],
    "parentOrganization": {"@type": "Organization", "name": "CoopConnexion", "url": "https://coopconnexion.fr/"},
    "availableLanguage": "fr",
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Accompagnements Epic Shift", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Bilan de compétences à distance",
         "url": C["site_url"] + "/bilan-de-competences.html"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Mentorat et accompagnement d'entrepreneurs",
         "url": C["site_url"] + "/accompagnement-entrepreneurs.html"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Ateliers en visio « Le shift du mois »",
         "url": C["site_url"] + "/ateliers.html"}}]},
}
if same_as: ORG["sameAs"] = same_as
if not C["email"]: ORG.pop("email", None)
TEL_LINK = '<a href="tel:+33631628863">' + C["telephone"] + '</a>'
MAIL_LINK = ('<a href="mailto:' + C["email"] + '">' + C["email"] + '</a>') if C["email"] else ""

PERSON = {
    "@context": "https://schema.org", "@type": "Person", "@id": PERSON_ID, "name": NOM,
    "jobTitle": "Consultante en bilan de compétences et mentore d'entrepreneurs",
    "memberOf": {"@type": "Organization", "name": "CoopConnexion", "url": "https://coopconnexion.fr/"},
    "worksFor": {"@id": ORG_ID}, "url": C["site_url"] + "/a-propos.html",
    "image": C["site_url"] + "/img/photo-apropos.jpg",
    "description": "Fondatrice d'Epic Shift, entrepreneure associée de CoopConnexion. Plus de 10 ans de management et de ressources humaines, master en marketing. Consultante en bilan de compétences, mentore d'entrepreneurs et accompagnante en Human Design. Animatrice du podcast Epic Shift.",
    "knowsAbout": ORG["knowsAbout"],
    "address": {"@type": "PostalAddress", "addressLocality": "Carvin", "postalCode": "62220", "addressCountry": "FR"},
}
if same_as: PERSON["sameAs"] = same_as
if C["interview"].get("url"):
    PERSON["subjectOf"] = {"@type": "PodcastEpisode", "name": C["interview"]["titre"], "url": C["interview"]["url"],
                           "partOfSeries": {"@type": "PodcastSeries", "name": C["interview"]["podcast"]}}

NAV = [("index.html", "Accueil"), ("bilan-de-competences.html", "Bilan de compétences"),
       ("accompagnement-entrepreneurs.html", "Entrepreneurs"), ("ateliers.html", "Ateliers"), ("a-propos.html", "Qui suis-je"),
       ("podcast.html", "Podcast"), ("blog/index.html", "Blog"), ("faq.html", "FAQ")]

def coop_logo(r):
    if os.path.exists(os.path.join(OUT, "img", "coopconnexion.png")):
        return f'<img src="{r}img/coopconnexion.png" alt="CoopConnexion" width="780" height="120" style="height:34px;width:auto">'
    return '<span class="coop-texte">CoopConnexion</span>'

def page(path, title, desc, body, schemas=(), breadcrumb=None, og_type="website", og_image="og-epicshift.jpg", noindex=False, url_propre=None):
    depth = path.count("/")
    r = "../" * depth
    url = C["site_url"] + "/" + (url_propre or ("" if path == "index.html" else path))
    navhtml = "".join(
        f'<li><a href="{r}{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a></li>' for h, t in NAV)
    bk = booking(path).replace("{r}", r)
    bandeau = ""
    rep_g1 = '<span class="repere" style="margin:0 8px 0 0">Bloc G1</span>' if APERCU else ''
    if C["bandeau_fetes"]:
        bandeau += (f'<div class="bandeau" data-du="2026-12-01" data-au="2026-12-31">' + rep_g1 + f'✨ Les fêtes approchent : et si 2027 était l\'année de ton <em>shift</em> ? '
                   f'<a href="{bk}">Réserve ton appel découverte offert</a>'
                   '<button aria-label="Fermer" onclick="this.parentNode.remove()">×</button></div>')
    if C.get("bandeau_cap", True):
        bandeau += (f'<div class="bandeau cap" data-du="2027-01-01" data-au="2027-02-12">' + ('<span class="repere" style="margin:0 8px 0 0">Bloc G5</span>' if APERCU else '') +
                    f'🧭 <strong>Cap ou pas Cap ?</strong> Journée entrepreneurs le vendredi 12 février 2027 à Vitry-en-Artois. '
                    f'<a href="{r}cap-ou-pas-cap.html">Découvrir la journée</a>'
                    '<button aria-label="Fermer" onclick="this.parentNode.remove()">×</button></div>')
    if bandeau and not APERCU:
        bandeau += ("<script>(function(){var d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');"
                    "document.querySelectorAll('.bandeau[data-du]').forEach(function(b){if(t<b.dataset.du||t>b.dataset.au)b.remove();});})();</script>")
    social = ""
    for u, lab in [(C["linkedin_url"], "LinkedIn"), (C["instagram_url"], "Instagram"), (C.get("podcast_all_url") or C["podcast_url"], "Écouter le podcast"), (C["google_url"], "Avis Google"), (C.get("linktree_url",""), "Tous mes liens")]:
        if u: social += f"<li><a{ext(u)}>{lab}</a></li>"
    bc = ""
    if breadcrumb:
        items = [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": C["site_url"] + "/"}]
        for i, (n, p) in enumerate(breadcrumb, start=2):
            items.append({"@type": "ListItem", "position": i, "name": n, "item": C["site_url"] + "/" + p})
        bc = jsonld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    body = body.replace("{r}", r).replace("{bk}", bk)
    COOP_LOGO = coop_logo(r)
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{"noindex, nofollow" if noindex else "index, follow, max-image-preview:large"}">
<meta name="author" content="{NOM}">
<meta name="theme-color" content="#6A0DAD">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Epic Shift">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C["site_url"]}/img/{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{r}img/favicon.png">
<link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="preload" href="{r}fonts/yanone-kaffeesatz-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/style.css">
{jsonld(ORG)}
{"".join(jsonld(s) for s in schemas)}
{bc}
</head>
<body>
{GRAD}
<a class="skip" href="#contenu">Aller au contenu</a>
{bandeau}
<header class="site"><div class="wrap nav">
  <a class="logo" href="{r}index.html" aria-label="Epic Shift, retour à l'accueil"><img src="{r}img/logo-horizontal.png" alt="Logo Epic Shift" width="392" height="161"></a>
  <button class="menu-btn" aria-expanded="false" aria-controls="menu" onclick="var m=document.getElementById('menu');m.classList.toggle('ouvert');this.setAttribute('aria-expanded',m.classList.contains('ouvert'))">Menu</button>
  <nav aria-label="Navigation principale"><ul id="menu">{navhtml}<li><a class="btn" href="{bk}">Appel découverte</a></li></ul></nav>
</div></header>
<main id="contenu">
{body}
</main>
<footer class="site"><div class="wrap">
  <div class="foot">
    <div>
      {T("G3")}<img src="{r}img/logo-horizontal.png" alt="Epic Shift" width="392" height="161">
      <p><strong>Epic Shift</strong> — l'agence d'accompagnement de la sphère pro d'{NOM}.<br>
      Retrouver du souffle dans ta journée pro : bilan de compétences finançable CPF, accompagnement d'entrepreneurs et ateliers.<br>
      Basée à Carvin (62220), Hauts-de-France · en visio partout en France.</p>
    </div>
    <div><h3>Accompagnements</h3><ul>
      <li><a href="{r}bilan-de-competences.html">Bilan de compétences à distance</a></li>
      <li><a href="{r}bilan-de-competences-carvin.html">Bilan de compétences à Carvin et environs</a></li>
      <li><a href="{r}accompagnement-entrepreneurs.html">Accompagnement d'entrepreneurs</a></li>
      <li><a href="{r}ateliers.html">Ateliers « Le shift du mois »</a></li>
      <li><a href="{r}cap-ou-pas-cap.html">Cap ou pas Cap ? (12 février 2027)</a></li>
      <li><a href="{r}faq.html">Questions fréquentes</a></li>
      <li><a href="{r}contact.html">Contact</a></li>
      <li><a href="{r}blog/index.html">Blog</a></li>
    </ul></div>
    <div><h3>On se parle ?</h3><ul>
      <li><a href="{bk}">Réserver l'appel découverte (30 min, offert)</a></li>
      {('<li><a href="mailto:' + C["email"] + '">' + C["email"] + '</a></li>') if C["email"] else ""}
      <li><a href="tel:+33631628863">{C["telephone"]}</a></li>
      {social}
    </ul></div>
  </div>
  <div class="coop">{T("G4")}<span>Entrepreneure associée de</span> <a href="https://coopconnexion.fr/" target="_blank" rel="noopener" aria-label="CoopConnexion, coopérative d'activité et d'emploi">{COOP_LOGO}</a></div>
  <div class="signature"><span>{NOM} &nbsp;•&nbsp; Bilan de compétences &nbsp;•&nbsp; Epic Shift © 2026</span><span><a href="{r}mentions-legales.html">Mentions légales &amp; confidentialité</a></span></div>
</div></footer>
</body>
</html>'''
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    SITEMAP.append(url)

SITEMAP = []

def hero(titre, sous, kicker="", fil=None, script=""):
    f = ""
    if fil:
        f = '<p class="fil"><a href="{r}index.html">Accueil</a> › ' + " › ".join(fil) + "</p>"
    return f'''<section class="hero page"><div class="wrap"><div>{f}
{f'<span class="script">{script}</span>' if script else ''}<h1>{titre}</h1><p class="lead">{sous}</p>
<div class="ctas"><a class="btn" href="{{bk}}">Réserver mon appel découverte</a></div></div></div></section>'''

CTA = '''<section><div class="wrap"><div class="cta-final">
<span class="script" style="color:#FFF174">Prêt·e pour ton shift ?</span>
<h2>On commence par 30 minutes, offertes</h2>
<p class="lead" style="color:#fff;margin:0 auto 26px">Un appel découverte pour faire le point sur ta situation et vérifier ensemble que c'est le bon moment et le bon accompagnement. Sans engagement.</p>
<a class="btn" href="{bk}">Je réserve mon appel découverte</a>
</div></div></section>'''

def faq_block(qas):
    h = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qas) + "</div>"
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}
    return h, schema

ETAPES = [
    ("Avant tout", "Un appel découverte de 30 minutes, gratuit. On vérifie que c'est le bon moment et le bon accompagnement."),
    ("Le cadrage", "Ta situation, ton objectif, et ton chiffre de départ sur 10."),
    ("Qui je suis", "Valeurs, besoins, intérêts, conditions de travail, pilotes automatiques. On finit avec ta boussole."),
    ("Ce que je sais faire, ce que je veux encore faire", "Tes compétences, triées par l'envie."),
    ("Les pistes", "On ouvre large, puis on prépare les enquêtes métier."),
    ("Le terrain", "Tu rencontres des pros, on débriefe, on sépare hypothèses et faits vérifiés."),
    ("Le choix", "Tes pistes passent au filtre de tes critères, puis on construit ton plan d'action."),
    ("La conclusion", "Ta synthèse écrite, ton chiffre de fin. Et un point de suivi 6 mois plus tard."),
    ("Entre les séances", "Des exercices courts, un carnet partagé. On avance ensemble, à ton rythme."),
]
def niveaux():
    return '<div class="niveaux">' + "".join(
        f'<div class="niveau"><span class="num">Niveau {i:02d}</span><h3>{t}</h3><p>{d}</p></div>'
        for i, (t, d) in enumerate(ETAPES, 1)) + "</div>"


# ======================= FAQ (v3, d'après le rapport de coaching) =======================
FAQ_BILAN = [
    ("Qu'est-ce qu'un bilan de compétences ?",
     "C'est un accompagnement encadré par le Code du travail pour analyser tes compétences, tes aptitudes, tes valeurs et tes motivations, et construire la suite de ton parcours pro. Il se termine par une synthèse écrite, confidentielle, qui t'appartient."),
    ("Un bilan de compétences, est-ce forcément pour tout quitter ?",
     "Non. Pour beaucoup de personnes, le bilan est une réappropriation plutôt qu'un grand bouleversement : ajuster son poste, changer d'environnement, poser ses limites, faire évoluer son métier. La reconversion est une issue possible, pas une obligation."),
    ("Combien de temps dure un bilan de compétences avec Epic Shift ?",
     "15 heures d'accompagnement, réparties en séances sur plusieurs semaines, à ton rythme, avec de courts exercices entre les séances et un point de suivi 6 mois après la fin."),
    ("Le bilan de compétences peut-il se faire 100 % à distance ?",
     "Oui. Tous les bilans Epic Shift se déroulent en visio : que tu sois à Carvin, Lens, Lille ou à l'autre bout de la France, tu es accompagné·e de la même façon, depuis chez toi."),
    ("Comment financer mon bilan de compétences ?",
     "Plusieurs solutions existent, et on regarde ensemble celle qui te correspond pendant l'appel découverte. Ton Compte personnel de formation (CPF) : le bilan Epic Shift est référencé sur Mon Compte Formation sous l'organisme CoopConnexion ; selon tes droits, un reste à charge peut s'appliquer. Ton employeur ou son OPCO, dans le cadre du plan de développement des compétences. France Travail, si tu es demandeur·se d'emploi. Certains fonds d'assurance formation (FAF) pour les indépendant·es, ou Transitions Pro selon ta situation. Et bien sûr l'autofinancement, seul ou en complément."),
    ("Faut-il déjà savoir ce que je veux faire pour commencer un bilan ?",
     "Non, et c'est même souvent l'inverse. Le bilan est fait pour le moment où tu sens qu'il faut bouger quelque chose sans savoir précisément quoi. On part de toi, pas d'une liste de métiers."),
    ("Je suis entrepreneur·e : un bilan de compétences a-t-il du sens pour moi ?",
     "Oui, et c'est une des spécificités d'Epic Shift. Quand tu es indépendant·e, prendre du recul sur ton activité est rarement prévu : le bilan t'offre ce temps pour la faire évoluer, la recentrer, la combiner avec autre chose ou choisir une autre forme. Peu de praticiens pensent le bilan pour des entrepreneurs ; j'ai vécu les deux côtés, salariée et entrepreneure."),
    ("Qu'est-ce que je reçois à la fin du bilan de compétences ?",
     "Un document de synthèse écrit, qui reprend ce que tu as découvert sur toi (valeurs, compétences, motivations), les pistes explorées et vérifiées sur le terrain, et ton plan d'action pour la suite. Et tout le reste : pendant le bilan, on partage un espace en ligne où je dépose le suivi de chaque séance, tes résultats de tests et tes travaux. À la fin, tout t'est remis, pour que tu gardes la trace de ton travail et de ton évolution. Le tout est confidentiel : il t'appartient, et personne d'autre n'y a accès sans ton accord."),
    ("Et après le bilan, que se passe-t-il ?",
     "Tu repars avec un plan d'action concret et des premiers pas déjà posés. Six mois après la fin du bilan, on refait le point ensemble : ce qui a avancé, ce qui coince, ce qui a changé. Et si ton projet est de créer ton activité, l'accompagnement d'entrepreneurs peut prendre le relais."),
    ("Mon employeur sera-t-il au courant de mon bilan ?",
     "Si tu fais ton bilan sur ton temps personnel, tu n'as pas à en informer ton employeur. Dans tous les cas, ta synthèse est confidentielle : elle t'appartient et personne d'autre n'y a accès sans ton accord."),
    ("Quelle différence avec un bilan fait seul·e ou avec ChatGPT ?",
     "Un outil peut te donner des listes de métiers. Un bilan accompagné, c'est quelqu'un qui perçoit ce qui se joue chez toi, reformule, provoque le déclic, te propose des pistes concrètes et t'aide à les vérifier sur le terrain, avec plus de 10 ans de management et de RH derrière, et un bilan que j'ai moi-même vécu."),
]
FAQ_ENTREP = [
    ("À qui s'adresse l'accompagnement d'entrepreneurs d'Epic Shift ?",
     "Aux entrepreneur·es, indépendant·es et dirigeant·es de petites structures qui se sentent débordé·es, dans le flou sur leur positionnement ou leur prix, et aux salarié·es qui veulent changer de poste sans changer de vie (posture d'entretien, CV, repositionnement)."),
    ("Coach ou mentore : quelle différence ?",
     "Un coach pose surtout des questions et attend que tu trouves seul·e. Moi, je te propose aussi activement des options : « tu as pensé à ça ? à ça ? laquelle te parle ? ». C'est une posture de mentor, qui garde le respect de ton rythme et de tes choix."),
    ("Combien coûte l'accompagnement ?",
     "Le coaching individuel est à 120 € de l'heure. Le cadrage d'un projet se fait sur devis, après l'appel découverte offert de 30 minutes."),
    ("Comment se déroule l'accompagnement ?",
     "On commence par un appel découverte de 30 minutes, offert, pour clarifier ton besoin. Ensuite on définit ensemble le format le plus utile pour toi. Tout se fait en visio."),
    ("C'est quoi, le Shift Lab ?",
     "Le Shift Lab prolonge le Shift du mois : deux ateliers d'une heure en visio, en petit groupe (8 personnes maximum), pour mettre en pratique la thématique du mois avec cohérence, bienveillance et coconstruction. Le premier, « Ton prix, chiffré et assumé », a lieu les lundis 18 et 25 janvier 2027 de 9 h 30 à 10 h 30 : il part du prix plancher calculé au Shift du mois du 12 janvier pour en faire ton vrai prix. 99 € TTC les 2 ateliers, maintenu à partir de 3 participants, sinon remboursement intégral."),
]
FAQ_GEN = [
    ("Qui est Emeline Picoux ?",
     "Emeline Picoux est la fondatrice d'Epic Shift, entrepreneure associée de la coopérative CoopConnexion. Elle s'appuie sur plus de 10 ans de management et de ressources humaines, et sur son propre bilan de compétences réalisé en 2025-2026. Elle est consultante en bilan de compétences, mentore d'entrepreneurs et accompagnante en Human Design, et anime le podcast Epic Shift."),
    ("Où se trouve Epic Shift ?",
     "Epic Shift est basée à Carvin (62220), dans le Pas-de-Calais, en Hauts-de-France. Les accompagnements se font en visio, partout en France."),
    ("Que sont les ateliers « Le shift du mois » ?",
     "Des ateliers gratuits d'une heure, en visio, le 2e mardi du mois de 14 h à 15 h. De janvier à juin 2027, ils forment un parcours en 6 étapes : chiffrer, choisir, alléger, protéger, organiser, ajuster. Chaque Shift du mois est suivi d'un Shift Lab : deux ateliers payants en petit groupe pour mettre en pratique la thématique. Les deux ont été construits pour se suivre."),
    ("C'est quoi, le Shift Lab ?",
     "Le Shift Lab prolonge le Shift du mois : deux ateliers d'une heure en visio, en petit groupe (8 personnes maximum), pour mettre en pratique la thématique du mois avec cohérence, bienveillance et coconstruction. Le premier, « Ton prix, chiffré et assumé », a lieu les lundis 18 et 25 janvier 2027 de 9 h 30 à 10 h 30 : il part du prix plancher calculé au Shift du mois du 12 janvier pour en faire ton vrai prix. 99 € TTC les 2 ateliers, maintenu à partir de 3 participants, sinon remboursement intégral."),
    ("C'est quoi, la journée « Cap ou pas Cap ? » ?",
     "Une journée en présentiel pour les entrepreneur·es, le vendredi 12 février 2027 de 9 h 30 à 17 h à Vitry-en-Artois, coanimée avec Tracy Donné. En 4 étapes, avec un workbook avant et après, tu clarifies ta direction, tu t'ancres et tu repars avec un plan d'action. 12 places, 150 € TTC, déjeuner compris, ou 130 € TTC par personne en duo ou pour les membres d'un réseau partenaire."),
    ("Le Human Design, qu'est-ce que ça vient faire là ?",
     "C'est un outil de connaissance de soi que j'utilise en complément, en option, pour éclairer ta façon de décider et de fonctionner. Il est proposé à part, en dehors du bilan financé par le CPF. Ma particularité : je parle à la fois le langage RH et celui de la connaissance de soi."),
    ("L'appel découverte est-il vraiment gratuit ?",
     "Oui. Il dure 30 minutes, il est offert et sans engagement. Il sert à vérifier que c'est le bon moment et le bon accompagnement pour toi."),
]

# ======================= OUTILS V2 : repères, photos, décors =======================
APERCU = CONFIG.get("apercu_reperes", True)

def T(code):
    """Pastille de repère d'un bloc de texte (visible en mode aperçu seulement)."""
    return f'<span class="repere">Bloc {code}</span><br>' if APERCU else ""

PHOTOS = {  # code: (fichier, ratio, titre de l'emplacement, consigne, texte alternatif)
    "PH1": ("photo-portrait.jpg", "r45", "Portrait principal", "", "Emeline Picoux, consultante en bilan de compétences et fondatrice d'Epic Shift, souriante"),
    "PH2": ("photo-apropos.jpg", "r45", "Portrait « Qui suis-je »", "", "Emeline Picoux, fondatrice d'Epic Shift, souriante, en gilet blanc sur fond clair"),
    "PH3": ("photo-visio.jpg", "r32", "En séance visio", "", "Emeline Picoux à son bureau pendant une séance de bilan de compétences en visio"),
    "PH4": ("photo-entrepreneurs.jpg", "r45", "Accompagnement d'entrepreneurs", "", "Emeline Picoux, mentore d'entrepreneurs, en pleine énergie"),
    "PH5": ("photo-podcast.jpg", "r11", "Podcast", "", "Emeline Picoux au micro avec son casque, animatrice du podcast Epic Shift"),
    "PH6": ("photo-parcours.jpg", "r45", "Ton parcours", "", "Emeline Picoux devant une porte, symbole de son propre changement de cap"),
    "PH7": ("photo-ateliers.jpg", "r45", "Ateliers", "", "Emeline Picoux, animatrice des ateliers en visio « Le shift du mois »"),
    "PH8": ("photo-accueil.jpg", "r45", "Aperçu Qui suis-je", "", "Portrait d'Emeline Picoux, accompagnante Epic Shift"),
}
def PH(code, cadre=True):
    fn, ratio, titre, consigne, alt = PHOTOS[code]
    path = os.path.join(OUT, "img", fn)
    if os.path.exists(path):
        inner = f'<div class="photo {ratio}"><img src="{{r}}img/{fn}" alt="{alt}" width="1000" height="{1000 if ratio=='r11' else (667 if ratio=='r32' else 1250)}" {'' if code=='PH1' else 'loading="lazy"'}></div>'
    elif APERCU:
        inner = f'<div class="photo-vide {ratio}"><span class="code">{code}</span><b>{titre}</b><small>{consigne}</small></div>'
    else:
        inner = f'<div class="photo r11"><img src="{{r}}img/podcast-cover.jpg" alt="Emeline Picoux, Epic Shift" loading="lazy"></div>'
    return f'<div class="{"cadre" if cadre else ""}">{inner}</div>'

GRAD = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
        '<linearGradient id="dg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#6A0DAD"/><stop offset=".55" stop-color="#FF8914"/><stop offset="1" stop-color="#FFF174"/></linearGradient>'
        '<linearGradient id="dh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6A0DAD"/><stop offset=".55" stop-color="#FF8914"/><stop offset="1" stop-color="#FFF174"/></linearGradient>'
        '</defs></svg>')
ARC_BD = '<svg class="deco arc-bd" viewBox="0 0 200 200" aria-hidden="true"><path d="M14 200A186 186 0 0 1 200 14" fill="none" stroke="url(#dg)" stroke-width="26"/></svg>'
ARC_BG = '<svg class="deco arc-bg" viewBox="0 0 200 200" aria-hidden="true"><path d="M14 200A186 186 0 0 1 200 14" fill="none" stroke="url(#dg)" stroke-width="22" opacity=".85"/></svg>'
VAGUE = ('<svg class="deco vague" viewBox="0 0 1200 120" preserveAspectRatio="none" aria-hidden="true">'
         '<path d="M0 30C220 20 360 110 600 95S960 40 1080 70c40 10 60 40 40 50s-40-30-10-45 60 0 90 5" fill="none" stroke="url(#dh)" stroke-width="4"/></svg>')

ICO = {
 "boussole": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="16" r="12"/><path d="M20.5 11.5l-2.8 6.2-6.2 2.8 2.8-6.2z"/></svg>',
 "marches": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 26h6v-6h6v-6h6V8h4"/><path d="M23 4l4 4-4 4"/></svg>',
 "coeur": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M16 27S4 19.5 4 11.5A6 6 0 0 1 16 9a6 6 0 0 1 12 2.5C28 19.5 16 27 16 27z"/></svg>',
 "eclair": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M18 3L7 18h8l-2 11 12-16h-8z"/></svg>',
 "ecran": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="6" width="24" height="16" rx="2"/><path d="M12 27h8M16 22v5"/></svg>',
 "manette": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 10h14a6 6 0 0 1 5.6 8.2l-1.5 4a3 3 0 0 1-5 .9L19.5 21h-7L10 23.1a3 3 0 0 1-5-.9l-1.5-4A6 6 0 0 1 9 10z"/><path d="M10 14v4M8 16h4"/><circle cx="21.5" cy="15" r=".6" fill="currentColor"/><circle cx="24" cy="17.5" r=".6" fill="currentColor"/></svg>',
 "cible": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="16" cy="16" r="12"/><circle cx="16" cy="16" r="6.5"/><circle cx="16" cy="16" r="1.5" fill="currentColor"/></svg>',
 "mains": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18l6-6 5 2 5-4 8 8"/><path d="M10 12l6 8 3-2 3 3"/></svg>',
}
def pastille(contenu, couleur="pv"):
    return f'<div class="pastille {couleur}">{contenu}</div>'

def hero(titre, sous, fil=None, script="", code="", photo=None, extra="", cta=None):
    f = ""
    if fil:
        f = '<p class="fil"><a href="{r}index.html">Accueil</a> › ' + " › ".join(fil) + "</p>"
    s = f'<span class="script surligne">{script}</span><br>' if script else ""
    txt = f'''<div>{f}{T(code) if code else ""}{extra}{s}<h1>{titre}</h1><p class="lead">{sous}</p>
<div class="ctas">{cta if cta is not None else '<a class="btn" href="{bk}">Réserver mon appel découverte</a>'}</div></div>'''
    if photo:
        return f'<section class="hero">{ARC_BD}<div class="wrap grid2">{txt}{PH(photo)}</div></section>'
    return f'<section class="hero">{ARC_BD}<div class="wrap">{txt}</div></section>'

CTA = ('''<section class="final creme2">''' + ARC_BD + ARC_BG + '''<div class="wrap centre">''' + '{T_G2}' + '''
<span class="script">Un petit pas, c'est tout ce qu'il faut</span><span class="gros">pour lancer ton shift</span>
<p class="lead">Offre-toi une parenthèse : 30 minutes d'appel découverte, offertes et sans engagement, pour écouter ce qui veut s'exprimer en toi et vérifier ensemble que c'est le bon moment et le bon accompagnement.</p>
<div class="ligne-degrade"></div>
<a class="btn" href="{bk}">Je réserve mon appel découverte</a>
</div></section>''').replace("{T_G2}", T("G2"))

COULEURS = ["pv", "po", "pj"]
def niveaux():
    return '<div class="niveaux">' + "".join(
        f'<div class="niveau">{pastille(f"{i:02d}", COULEURS[(i-1) % 3])}<div><h3>{t}</h3><p>{d}</p></div></div>'
        for i, (t, d) in enumerate(ETAPES, 1)) + "</div>"

TROIS_ETAPES = [
    ("Te retrouver", "Niveaux 1 à 4", "Qui tu es, ce qui compte pour toi, ce que tu sais faire et ce que tu veux encore faire."),
    ("Explorer", "Niveaux 5 et 6", "On ouvre les pistes en grand, puis tu vas les vérifier sur le terrain, auprès de pros."),
    ("Choisir et avancer", "Niveaux 7 à 9", "Tes pistes passent au filtre de tes critères : ton plan d'action, ta synthèse, et un suivi à 6 mois."),
]
def trois_etapes():
    return '<div class="niveaux trois">' + "".join(
        f'<div class="niveau">{pastille(f"{i}", COULEURS[(i-1) % 3])}<div><span class="etiq">{n}</span><h3>{t}</h3><p>{d}</p></div></div>'
        for i, (t, n, d) in enumerate(TROIS_ETAPES, 1)) + "</div>"

AVIS = CONFIG.get("avis", [])  # [("texte de l'avis", "Prénom")] : uniquement de vrais avis, avec l'accord des personnes
def bloc_avis():
    if AVIS:
        items = "".join(f"<blockquote><p>« {t} »</p><cite>{n}</cite></blockquote>" for t, n in AVIS[:3])
    elif APERCU:
        items = "".join('<blockquote><p style="color:var(--gris)">Ici, un vrai avis Google, recopié mot pour mot avec l\'accord de la personne.</p><cite>Prénom</cite></blockquote>' for _ in range(3))
    else:
        return ""
    return f'''<section><div class="wrap">{T("A9")}<h2>Ils et elles ont fait leur shift</h2>
<div class="grid3 avis">{items}</div></div></section>'''



# ======================= DONNÉES COMMUNES V3 =======================
SOUFFLE = [
    ("coeur", "pv", "Le sens", "Tu ne sais plus pourquoi tu fais ce que tu fais.", "bilan-de-competences.html", "Le bilan"),
    ("eclair", "po", "Le mouvement", "Pilote automatique : tu es éteint·e, tu n'avances plus.", "bilan-de-competences.html", "Le bilan"),
    ("marches", "pj", "La structure", "Ça part dans tous les sens, la charge s'alourdit.", "accompagnement-entrepreneurs.html", "L'accompagnement"),
    ("cible", "pv", "Les choix", "Tu bloques sur une décision ou un problème sans solution.", "accompagnement-entrepreneurs.html", "L'accompagnement"),
    ("boussole", "po", "L'argent", "Gagner correctement ta vie sans t'épuiser.", "ateliers.html", "Les ateliers"),
]
def bloc_souffle(code):
    cartes = "".join(
        f'<div class="carte">{pastille(ICO[i], c)}<h3>{t}</h3><p>{d}</p><a href="{{r}}{lien}">{lab} →</a></div>'
        for i, c, t, d, lien, lab in SOUFFLE)
    return f'''<section class="creme2"><div class="wrap">
 <div class="centre">{T(code)}<span class="script">Le fil rouge</span><h2>D'où vient ton manque de souffle ?</h2>
 <p class="lead">Le déclic, c'est une étincelle. Ce qui le fait durer, c'est le souffle. Toutes mes offres répondent à la même question : comment retrouver ce souffle dans ta journée pro. Il peut manquer à cinq endroits.</p></div>
 <div class="grid5">{cartes}</div>
</div></section>'''

ATELIERS = [  # (date ISO, date affichée, verbe, livrable, question)
    ("2027-01-12", "Mardi 12 janvier", "Chiffrer", "Ton prix plancher, comparé à ton prix actuel", "Combien vaut vraiment ton heure ?"),
    ("2027-02-09", "Mardi 9 février", "Choisir", "3 objectifs du trimestre et 3 indicateurs", "Et si tu n'avais que 3 priorités ce trimestre ?"),
    ("2027-03-09", "Mardi 9 mars", "Alléger", "Tes tâches triées et les heures récupérées", "Qu'est-ce que tu peux arrêter dès demain ?"),
    ("2027-04-13", "Mardi 13 avril", "Protéger", "Ta grille oui ou non et 3 formulations", "Comment dire non sans perdre tes clients ?"),
    ("2027-05-11", "Mardi 11 mai", "Organiser", "Ta semaine type et une règle pour la protéger", "À quoi ressemblerait ta semaine si elle suivait ton énergie ?"),
    ("2027-06-08", "Mardi 8 juin", "Ajuster", "Ton bilan chiffré et 3 ajustements", "Où en es-tu vraiment à mi-parcours ?"),
]
# Prochaine session : calculée à la génération, puis recalculée dans le navigateur du visiteur (aucune mise à jour manuelle)
import datetime as _dt
_AUJ = _dt.date.today().isoformat()
PROCHAIN_I = next((i for i, at in enumerate(ATELIERS) if at[0] >= _AUJ), None)
PROCHAIN_ACC = f"{ATELIERS[PROCHAIN_I][1]} 2027, « {ATELIERS[PROCHAIN_I][2]} »" if PROCHAIN_I is not None else ""
PROCHAIN_LI_ATTR = "" if PROCHAIN_I is not None else " hidden"
_JS_AUJ = "var d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');"
SCRIPT_PROCHAIN = ("<script>(function(){" + _JS_AUJ + "var ok=false;"
                   "document.querySelectorAll('.parcours .etape-p[data-date]').forEach(function(li){var p=!ok&&li.dataset.date>=t;li.classList.toggle('premiere',p);if(p)ok=true;});})();</script>")
SCRIPT_PROCHAIN_ACC = ("<script>(function(){" + _JS_AUJ + "var L=" + json.dumps([[d, f"{a} 2027, « {v} »"] for d, a, v, _, _ in ATELIERS], ensure_ascii=False) + ";"
                       "var n=L.filter(function(x){return x[0]>=t;})[0];document.querySelectorAll('[data-prochain-li]').forEach(function(li){if(!n){li.hidden=true;return;}li.hidden=false;"
                       "li.querySelectorAll('[data-prochain]').forEach(function(s){s.textContent=n[1];});});})();</script>")
SCRIPT_JUSQUAU = ("<script>(function(){var d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');document.querySelectorAll('[data-jusquau]').forEach(function(e){if(t>e.dataset.jusquau)e.remove();});})();</script>")  # retire les éléments data-jusquau une fois la date passée
def inscription():
    return C.get("atelier_url") or "{bk}"

# Interview (presse / podcast invitée)
IV = C.get("interview", {})
def bloc_interview(code, titre_section="On parle d'Epic Shift"):
    if IV.get("url"):
        q = f'<span class="script surligne">Invitée</span><h3>{IV["podcast"]}</h3><p class="lead" style="margin:0 auto 18px">Épisode {IV.get("numero","")} · « {IV["titre"]} » · avec {IV.get("animatrice","")}</p>'
        lien = f'<a class="btn"{ext(IV["url"])}>Écouter l\'épisode</a> ' + (f'<a class="btn ghost"{ext(IV["video_url"])}>Voir la vidéo</a>' if IV.get("video_url") else "")
        art = f' <a class="btn ghost" href="{{r}}blog/{IV["slug"]}.html">Lire le résumé</a>' if IV.get("slug") else ""
        inner = q + lien + art
    elif APERCU:
        inner = ('<span class="script surligne">Invitée</span><h3>Nom du podcast</h3>'
                 '<p class="lead" style="margin:0 auto 18px">« Titre de l\'épisode où tu es interviewée »</p>'
                 '<span class="btn">Écouter l\'épisode</span>')
    else:
        return ""
    return f'''<section class="presse"><div class="wrap centre">{T(code)}<p class="kick">{titre_section}</p>{inner}</div></section>'''

# ======================= ACCUEIL =======================
h_faq, s_faq = faq_block([FAQ_BILAN[1], FAQ_BILAN[4], FAQ_BILAN[6], FAQ_GEN[0], FAQ_GEN[2]])
accueil = hero(
    "Bilan de compétences à distance &amp; accompagnement d'entrepreneurs",
    "Pilote automatique, activité qui part dans tous les sens, perte de sens ? Je suis Emeline Picoux, plus de 10 ans de management et de RH, et je suis passée par là. Je t'aide à remettre du mouvement, de la clarté et de la structure dans ta vie pro. Du sérieux, avec le sourire. En visio partout en France, depuis Carvin.",
    script="Retrouve du souffle dans ta journée pro", code="A1", photo="PH1") + bloc_interview("M1") + bloc_souffle("A3") + f'''
<section><div class="wrap">
 <div class="centre">{T("A2")}<h2>Trois façons d'avancer ensemble</h2>
 <p class="lead">Trois portes d'entrée vers le même fil rouge. Et tu peux passer de l'une à l'autre.</p></div>
 <div class="grid3" style="align-items:stretch;margin-top:40px">
  <article class="carte">{pastille(ICO["boussole"], "pv")}
   <span class="label">Actifs en quête de sens</span>
   <h3>Le bilan de compétences</h3>
   <p>15 h en visio pour faire le point, comprendre ce qui se joue et repartir avec une direction claire.</p>
   <ul class="liste"><li>Finançable : CPF, employeur, France Travail…</li><li>Pistes vérifiées sur le terrain</li><li>Synthèse écrite et suivi à 6 mois</li></ul>
   <a class="btn" href="{{r}}bilan-de-competences.html">Découvrir le bilan</a>
  </article>
  <article class="carte">{pastille(ICO["marches"], "po")}
   <span class="label">Entrepreneur·es et transitions pro</span>
   <h3>L'accompagnement individuel</h3>
   <p>Structure, positionnement, prix, posture : on remet de l'ordre et du cap. Aussi pour changer de poste sans changer de vie.</p>
   <ul class="liste"><li>Coaching individuel : 120 €/h</li><li>Cadrage de projet : sur devis</li><li>100 % en visio</li></ul>
   <p class="pont" style="font-size:.95rem">Envie de tester d'abord ? <a href="{{r}}ateliers.html#shift-du-mois">Le Shift du mois est gratuit</a>.</p>
   <a class="btn" href="{{r}}accompagnement-entrepreneurs.html">Découvrir l'accompagnement</a>
  </article>
  <article class="carte">{pastille(ICO["ecran"], "pj")}
   <span class="label">Entrepreneur·es</span>
   <h3>Les ateliers, en visio et en présentiel</h3>
   <p>Pour avancer entre entrepreneur·es : on découvre gratuitement, puis on met en pratique en petit groupe.</p>
   <ul class="liste">
    <li><strong>Découvrir :</strong> le Shift du mois, 1 h en visio chaque mois, gratuit<span data-prochain-li{PROCHAIN_LI_ATTR}> (prochain : <span data-prochain>{PROCHAIN_ACC}</span>)</span></li>
    <li><strong>Mettre en pratique :</strong> <a href="{{r}}ateliers.html#shift-lab">le Shift Lab</a>, 2 ateliers en visio en petit groupe, 99 € TTC</li>
    <li data-jusquau="2027-02-12"><strong>En présentiel :</strong> Cap ou pas Cap&nbsp;?, la journée du 12 février à Vitry-en-Artois, 150 € TTC</li>
   </ul>{SCRIPT_PROCHAIN_ACC}{SCRIPT_JUSQUAU}
   <a class="btn" href="{{r}}ateliers.html">Voir les ateliers</a>
  </article>
 </div>
</div></section>

<section class="creme2"><div class="wrap">
 <div class="centre">{T("A4")}<span class="script">Pas un bilan comme les autres</span><h2>Ce que tu imagines… et la réalité avec moi</h2></div>
 <div class="versus">
  <div class="carte imagine"><h3>Ce que tu imagines</h3><ul class="liste barree">
   <li>Des questionnaires à la chaîne et un script récité</li>
   <li>Un métier qu'on te colle sur le front à la fin</li>
   <li>L'obligation de tout plaquer</li>
   <li>Une ambiance austère, costume-cravate</li>
  </ul></div>
  <div class="carte realite"><h3>La réalité avec moi</h3><ul class="liste">
   <li>On part de toi : ton vécu, tes besoins, ton rythme</li>
   <li>Je te propose activement des pistes, puis on les vérifie sur le terrain</li>
   <li>Souvent une réappropriation, pas forcément un grand switch</li>
   <li>On bosse sérieusement… et on rigole aussi</li>
  </ul></div>
 </div>
</div></section>

<section><div class="wrap grid2">
 <div>{T("A10")}
  <span class="script surligne">Dans les deux sens</span>
  <h2>Salariée, entrepreneure… ou les deux : il n'y a pas de mauvaise case</h2>
  <p>Le bilan de compétences et l'accompagnement d'entrepreneurs, ce sont deux portes vers la même question : quelle vie pro te ressemble aujourd'hui ?</p>
  <ul class="liste">
   <li><strong>Tu es salarié·e et l'envie d'entreprendre te titille ?</strong> On la regarde sérieusement dans ton bilan, et si elle tient la route, je t'accompagne dans la suite.</li>
   <li><strong>Tu es indépendant·e et tu as besoin de prendre du recul ?</strong> Très peu de bilans sont pensés pour les entrepreneurs. Le mien l'est : faire évoluer ton activité, la recentrer, la combiner avec autre chose… toutes les pistes restent ouvertes.</li>
  </ul>
  <p>J'ai vécu les deux côtés. Je sais ce que chacun coûte et ce qu'il apporte, et qu'on a le droit de changer de forme en chemin.</p>
 </div>
 <div class="carte" style="text-align:center">
  <img src="{{r}}img/logo-picto.png" alt="" width="256" height="265" style="width:96px;margin:0 auto 12px">
  <p class="citation" style="font-size:2.2rem">Tu n'as pas besoin de tout quitter pour tout changer.</p>
  <p style="margin:14px 0 0"><a href="{{r}}a-propos.html#logo">Ce que raconte le logo Epic Shift →</a></p>
 </div>
</div></section>

<section class="creme2"><div class="wrap">
 {T("A5")}<span class="script">Le bilan, version quête</span>
 <h2>À quoi ressemble un bilan avec moi ?</h2>
 <p class="lead">15 heures, à distance, en 9 niveaux regroupés en 3 grandes étapes. Une démarche vivante, concrète, à ton rythme.</p>
 {trois_etapes()}
 <p style="margin-top:40px"><a class="btn ghost" href="{{r}}bilan-de-competences.html#niveaux">Découvrir les 9 niveaux du bilan</a></p>
</div></section>

<section><div class="wrap grid2">
 {PH("PH8")}
 <div>{T("A6")}
  <span class="script surligne">Mon inventaire</span>
  <h2>Qui suis-je ?</h2>
  <p><strong>Emeline, fondatrice d'Epic Shift, indépendante, entrepreneure.</strong><br>Niveau d'expérience : plus de 10 ans de management et de RH.</p>
  <p><strong>Dans mon sac :</strong></p>
  <ul class="inventaire">
   <li>recrutement</li><li>formation</li><li>mobilité de carrière</li><li>accompagnement de talents</li><li>structuration</li><li>pédagogie ludique</li><li>marketing</li><li>Human Design</li>
  </ul>
  <p><strong>Bonus permanents :</strong> dynamisme, partage, bienveillance.</p>
  <p>Je choisis l'équipement selon ta quête. Et la mienne, je l'ai déjà jouée : j'ai fait mon propre bilan de compétences.</p>
  <a class="btn" href="{{r}}a-propos.html">Mon parcours</a>
 </div>
</div></section>

{bloc_avis()}

<section class="creme2"><div class="wrap grid2">
 <div>{T("A7")}
  <span class="script">Dans tes oreilles</span>
  <h2>Le podcast Epic Shift</h2>
  <p>Chaque jeudi, un épisode court pour faire le point sur ta carrière sans tout plaquer : reconversion, perte de sens, décisions, limites. Un vécu, un cas concret, un exercice.</p>
  <a class="btn" href="{{r}}podcast.html">Voir les épisodes</a>
 </div>
 <div class="carte"><h3>Les derniers articles</h3><ul class="liste">{{ARTICLES_LIENS}}</ul></div>
</div></section>

<section><div class="wrap">
 {T("A8")}<h2>Questions fréquentes</h2>
 {h_faq}
 <p style="margin-top:22px"><a href="{{r}}faq.html">Voir toutes les questions →</a></p>
</div></section>
''' + CTA

# ======================= BILAN =======================
h_fb, s_fb = faq_block(FAQ_BILAN)
SERVICE_BILAN = {"@context": "https://schema.org", "@type": "Service", "name": "Bilan de compétences à distance, finançable CPF",
    "serviceType": "Bilan de compétences", "provider": {"@id": ORG_ID},
    "areaServed": [{"@type": "Country", "name": "France"}, {"@type": "AdministrativeArea", "name": "Hauts-de-France"}],
    "description": "Bilan de compétences de 15 heures, 100 % en visio, finançable (CPF, employeur, France Travail, autofinancement), en 9 étapes : cadrage, connaissance de soi, compétences, pistes, enquêtes terrain, choix, plan d'action, synthèse écrite et suivi à 6 mois.",
    "url": C["site_url"] + "/bilan-de-competences.html"}
GUIDE = [
    ("Je repère", "Les déclics, même discrets, ceux que tu ne remarques pas encore. Je perçois vite ce qui bouge chez toi."),
    ("Je te le dis", "Je mets des mots sur ce que tu viens de franchir. Et je ne me contente pas de poser des questions : je te propose des pistes, c'est toi qui choisis."),
    ("On fête", "Chaque victoire, petite ou grande, a droit à son moment. Ici, les avancées se voient et se célèbrent."),
    ("On repart", "Avec l'élan, une suite claire et le sourire, à ton rythme. Parfois on pousse un peu, parfois on fait une pause : les deux font avancer."),
]
guide = "".join(f'<div class="niveau">{pastille(f"{i:02d}", COULEURS[(i-1)%3])}<div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(GUIDE, 1))
bilan = hero("Bilan de compétences à distance, finançable CPF",
             "15 heures en visio pour faire le point, retrouver du souffle et repartir avec une direction claire. Pas forcément pour tout quitter : souvent pour te réapproprier ton parcours. Que tu sois à Carvin, Lens, Lille ou ailleurs en France.",
             fil=["Bilan de compétences"], script="Bilan d'alignement", code="B1", photo="PH3",
             extra='<span class="barre" aria-hidden="true">Bilan de compétences</span><br>') + f'''
<section class="creme2"><div class="wrap grid2" style="align-items:start">
 <div>{T("B2")}
  <h2>Pour qui ?</h2>
  <ul class="liste">
   <li>Tu sens qu'il faut bouger quelque chose, sans savoir précisément quoi.</li>
   <li>Tu es en pilote automatique, tu t'es occupé·e de tout le monde sauf de toi.</li>
   <li>Tu envisages une reconversion, mais tu as peur de tout quitter pour rien.</li>
   <li>Tu sors d'une période d'épuisement ou de sur-adaptation et tu veux repartir sur des bases plus justes.</li>
   <li>Tu es entrepreneur·e et tu te demandes si le salariat ne serait pas, à nouveau, une bonne option.</li>
  </ul>
 </div>
 <div class="carte">{T("B3")}
  <h3>En bref</h3>
  <ul class="liste">
   <li><strong>Durée :</strong> 15 heures d'accompagnement</li>
   <li><strong>Format :</strong> 100 % à distance, en visio</li>
   <li><strong>Financement :</strong> CPF, employeur ou OPCO, France Travail, certains FAF ou Transitions Pro, ou autofinancement</li>
   <li><strong>Livrables :</strong> ta synthèse écrite, plus le suivi de chaque séance, tes tests et tes travaux, réunis dans un espace partagé et remis à la fin, confidentiels</li>
   <li><strong>Suivi :</strong> un point 6 mois après la fin</li>
   <li><strong>Pour commencer :</strong> appel découverte de 30 min, offert</li>
  </ul>
  <p style="font-size:.9rem;color:var(--gris)">On regarde ensemble la solution de financement qui te correspond pendant l'appel découverte. Avec le CPF, un reste à charge peut s'appliquer selon tes droits.</p>
  <p style="font-size:.9rem;color:var(--gris)">Bilan réalisé au sein de CoopConnexion, organisme certifié Qualiopi au titre des bilans de compétences.</p>
  <p style="font-size:.9rem;margin:0">Tu habites autour de Carvin ? Découvre <a href="{{r}}bilan-de-competences-carvin.html">le bilan de compétences à Carvin et dans le bassin minier</a>.</p>
  <div class="ctas" style="margin-top:12px"><a class="btn" href="{{bk}}">Réserver mon appel découverte</a><a class="btn ghost"{ext(C["cpf_url"])}>Voir mon bilan sur Mon Compte Formation</a></div>
 </div>
</div></section>
<section><div class="wrap">
 <div class="centre">{T("B9")}<span class="script surligne">Je suis passée par là</span>
  <h2>Métier ou environnement ?</h2>
  <p class="lead" style="margin-left:auto;margin-right:auto">Avant de tout changer, une question à se poser : est-ce ton métier qui t'use, ou le cadre dans lequel tu l'exerces ?</p></div>
 <div class="versus duo">
  <div class="carte metier"><h3>Plutôt le métier si…</h3><ul class="liste">
   <li>Tu t'ennuies même pendant les bonnes journées</li>
   <li>Ce sont les tâches elles-mêmes qui te vident</li>
   <li>Tu envies le métier des autres, pas leur entreprise</li>
  </ul></div>
  <div class="carte environnement"><h3>Plutôt l'environnement si…</h3><ul class="liste">
   <li>Tu aimes ce que tu fais, pas la façon dont on te demande de le faire</li>
   <li>Ton énergie revient avec certains collègues ou loin du bureau</li>
   <li>Ce sont le rythme, le management ou les valeurs qui coincent</li>
  </ul></div>
 </div>
 <p class="centre" style="max-width:720px;margin:32px auto 0">Moi, j'ai confondu les deux : j'ai changé d'entreprise et je suis repartie au bout d'un mois et demi. <strong>Le bilan sert justement à trancher avant de tout bouger.</strong></p>
 <p class="centre" style="margin-top:14px"><a href="{{r}}blog/perte-de-sens-metier-ou-environnement.html">Lire l'article : perte de sens, métier ou environnement ? →</a></p>
</div></section>
<section class="creme2"><div class="wrap">
 {T("B8")}<span class="script">Ma façon d'accompagner</span>
 <h2>Succès débloqué !</h2>
 <p class="lead">Dans un jeu, chaque progrès fait apparaître une petite notification « succès débloqué ». Dans la vraie vie, personne ne te la montre. Moi, si : chaque avancée compte, et je la vois.</p>
 <div class="niveaux deux">{guide}</div>
</div></section>
<section class="creme2" id="niveaux"><div class="wrap">
 {T("B4")}<span class="script">Le déroulé</span>
 <h2>9 niveaux pour passer du flou à la clarté</h2>
 {niveaux()}
</div></section>
<section><div class="wrap grid2">
 <div>{T("B5")}
  <h2>Ce que tu y gagnes</h2>
  <ul class="liste">
   <li><strong>Ta boussole :</strong> tes valeurs, tes besoins et tes critères non négociables, posés noir sur blanc.</li>
   <li><strong>Tes compétences, triées par l'envie :</strong> pas seulement ce que tu sais faire, ce que tu as encore envie de faire.</li>
   <li><strong>Des pistes vérifiées :</strong> grâce aux enquêtes métier, tu sépares hypothèses et faits.</li>
   <li><strong>Un plan d'action concret</strong> et une décision prise en conscience.</li>
   <li><strong>Du souffle :</strong> parce qu'on célèbre chaque petit pas.</li>
  </ul>
 </div>
 <div class="carte">{T("B6")}
  <span class="script surligne">Et après le bilan ?</span>
  <p style="margin-top:14px">Si tu veux aller plus loin, je peux te proposer ensuite une lecture de ton Human Design, ou un accompagnement pour lancer ton projet. Ces options sont toujours présentées à part, en dehors du bilan financé par le CPF.</p>
  <p style="margin:0"><a href="{{r}}accompagnement-entrepreneurs.html">L'accompagnement individuel →</a></p>
 </div>
</div></section>
<section class="creme2"><div class="wrap">
 {T("B7")}<h2>Tes questions sur le bilan</h2>
 {h_fb}
</div></section>
''' + CTA

# ======================= ENTREPRENEURS =======================
h_fe, s_fe = faq_block(FAQ_ENTREP)
SERVICE_E = {"@context": "https://schema.org", "@type": "Service", "name": "Accompagnement d'entrepreneurs et transitions professionnelles",
    "serviceType": "Coaching et mentorat professionnel", "provider": {"@id": ORG_ID},
    "areaServed": {"@type": "Country", "name": "France"},
    "description": "Mentorat d'entrepreneurs et accompagnement des transitions professionnelles : structure, positionnement, prix, mindset, posture, entretiens et repositionnement. En visio.",
    "offers": [{"@type": "Offer", "name": "Coaching individuel", "price": "120", "priceCurrency": "EUR",
                "priceSpecification": {"@type": "UnitPriceSpecification", "price": "120", "priceCurrency": "EUR", "unitText": "heure"}},
               {"@type": "Offer", "name": "Cadrage de projet", "description": "Sur devis"}],
    "url": C["site_url"] + "/accompagnement-entrepreneurs.html"}
LEVIERS = [("marches", "pv", "Structure", "Organisation &amp; process", "Clarification des besoins, organisation du travail, diagnostic et remise en ordre des process. Mes années de management, du magasin aux projets RH, sont là pour ça."),
           ("cible", "po", "Positionnement", "Ton offre, ta cible, ton message", "À qui tu t'adresses, ce que tu proposes vraiment, et comment le dire simplement pour que les bonnes personnes se reconnaissent."),
           ("boussole", "pj", "Argent", "Ton prix, ta rentabilité", "Combien vaut vraiment ton heure, ce que tu peux arrêter, ce qui te fait gagner ta vie sans t'épuiser."),
           ("eclair", "pv", "Mindset", "Décider, oser, avancer", "Indécision, perfectionnisme, syndrome de l'imposteur, peur de décevoir : on démonte ce qui te freine pour passer à l'action."),
           ("coeur", "po", "Posture", "Ta place, tes limites", "Poser tes limites sans coup de force, arrêter de te justifier, assumer tes choix et ton prix."),
           ("mains", "pj", "Transition", "Changer de poste sans changer de vie", "Repositionnement, CV, posture d'entretien : pour celles et ceux qui veulent rester salarié·es, autrement.")]
lev = "".join(f'<div class="carte">{pastille(ICO[i], c)}<span class="label">{l}</span><h3>{t}</h3><p style="margin:0">{d}</p></div>' for i, c, l, t, d in LEVIERS)
entrep = hero("Accompagnement d'entrepreneurs &amp; transitions pro",
              "Structure, positionnement, prix, posture : on remet de la clarté là où ça coince, pour que ton activité te ressemble et ne t'épuise pas. Et si tu es salarié·e, on prépare ta prochaine étape.",
              fil=["Entrepreneurs"], script="Remettre du souffle", code="E1", photo="PH4") + f'''
<section class="creme2"><div class="wrap grid2" style="align-items:start">
 <div>{T("E2")}
  <h2>Quand faire appel à moi ?</h2>
  <ul class="liste">
   <li>L'organisation devient floue, les process ne suivent plus et la charge s'alourdit.</li>
   <li>Ta to-do list est infinie et tu as l'impression de courir sans avancer.</li>
   <li>Tu ne sais plus très bien à qui tu t'adresses ni combien tu dois facturer.</li>
   <li>Tu sur-justifies tes prix ou tes choix, tu as du mal à dire non.</li>
   <li>Tu veux changer de poste et tu ne sais pas comment te repositionner.</li>
  </ul>
 </div>
 <div class="carte">{T("E7")}
  <h3>Tarifs</h3>
  <ul class="liste"><li><strong>Coaching individuel :</strong> 120 € de l'heure</li><li><strong>Cadrage de projet :</strong> sur devis</li><li><strong>Appel découverte :</strong> 30 min, offert</li></ul>
  <p style="font-size:.92rem;color:var(--gris)">Mentor plutôt que coach : je ne me contente pas de poser des questions, je te propose des options concrètes.</p>
  <a class="btn" href="{{bk}}">En parler 30 min (offert)</a>
 </div>
</div></section>
<section><div class="wrap">
 <div class="centre">{T("E8")}<span class="script">Par où commencer ?</span><h2>À ton rythme, marche après marche</h2></div>
 <div class="grid3" style="align-items:stretch;margin-top:36px">
  <div class="carte"><span class="offre-etape">1 · Découvrir</span><h3 style="margin-top:14px">Le Shift du mois</h3><p>Une heure en visio, un mardi par mois, pour avancer sur une question concrète. <strong>Gratuit.</strong></p><a class="btn ghost" href="{{r}}ateliers.html#shift-du-mois">Voir le programme</a></div>
  <div class="carte"><span class="offre-etape">2 · Mettre en pratique</span><h3 style="margin-top:14px">Le Shift Lab</h3><p>Deux ateliers en petit groupe pour appliquer la thématique du mois à ton activité. <strong>99 € TTC.</strong></p><a class="btn ghost" href="{{r}}ateliers.html#shift-lab">Découvrir le Shift Lab</a></div>
  <div class="carte"><span class="offre-etape">3 · Aller plus loin</span><h3 style="margin-top:14px">L'accompagnement individuel</h3><p>Un mentorat sur mesure, en visio, pour ta situation. <strong>120 € de l'heure</strong>, cadrage de projet sur devis.</p><a class="btn ghost" href="{{bk}}">En parler 30 min (offert)</a></div>
 </div>
</div></section>
<section><div class="wrap">
 <div class="centre">{T("E4")}<h2>Les 6 leviers qu'on travaille</h2></div>
 <div class="grid3" style="align-items:stretch;margin-top:36px">{lev}</div>
</div></section>
<section class="creme2"><div class="wrap grid2">
 <div>{T("E6")}
  <span class="script surligne">Et si un jour…</span>
  <h2>Tu veux redevenir salarié·e ?</h2>
  <p>Épuisement, marché qui se tend, envie de stabilité : beaucoup d'entrepreneurs se posent la question, peu osent en parler. Le bilan de compétences existe aussi pour toi, et je l'ai pensé pour les indépendants.</p>
  <a class="btn ghost" href="{{r}}bilan-de-competences.html">Le bilan pour entrepreneurs</a>
 </div>
 <div>{T("E5")}<h2>Questions fréquentes</h2>{h_fe}</div>
</div></section>
''' + CTA

# ======================= ATELIERS =======================
EVENTS = [{"@context": "https://schema.org", "@type": "Event", "name": f"Le shift du mois : {v} – {q}",
           "startDate": f"{d}T14:00:00+01:00" if d[5:7] in ("01", "02", "03") else f"{d}T14:00:00+02:00",
           "endDate": f"{d}T15:00:00+01:00" if d[5:7] in ("01", "02", "03") else f"{d}T15:00:00+02:00",
           "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
           "isAccessibleForFree": True, "inLanguage": "fr",
           "location": {"@type": "VirtualLocation", "url": C["site_url"] + "/ateliers.html"},
           "organizer": {"@id": ORG_ID}, "performer": {"@type": "Person", "name": NOM},
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": C["site_url"] + "/ateliers.html"},
           "description": f"Atelier gratuit d'une heure en visio animé par Emeline Picoux (Epic Shift). {q} Tu repars avec : {l[0].lower() + l[1:]}."} for d, _, v, l, q in ATELIERS]
SL_CLASSE = " complet" if C.get("shift_lab_complet") else ""
SL_BADGE = '<span class="badge-complet">Complet</span>' if C.get("shift_lab_complet") else ""
if C.get("shift_lab_complet"):
    SHIFT_LAB_CTA = ('<p class="shiftlab-complet-txt"><strong>Les 8 places sont réservées.</strong> Écris-moi pour être prévenu·e du prochain Shift Lab.</p>'
                     '<a class="btn ghost" href="{r}contact.html">Me contacter</a>')
else:
    SHIFT_LAB_CTA = (f'<a class="btn btn-large"{ext(C["shift_lab_url"])}>Je réserve ma place</a>'
                     '<p class="shiftlab-note">Paiement sécurisé par Stripe, au nom de CoopConnexion - Emeline Picoux. Lien de visio envoyé par e-mail sous 24 h, puis ta facture. '
                     f'Membre de CoopConnexion ? <a href="mailto:{C["email"]}?subject=Code%20Shift%20Lab">Demande-moi ton code</a>.</p>')
SHIFT_LAB_EVENT = {"@context": "https://schema.org", "@type": "EventSeries", "name": "Shift Lab janvier : Ton prix, chiffré et assumé",
    "description": "2 ateliers en visio pour transformer ton prix plancher en vrai prix, et apprendre à l'annoncer sans trembler. Petit groupe de 8 personnes maximum.",
    "startDate": "2027-01-18T09:30:00+01:00", "endDate": "2027-01-25T10:30:00+01:00",
    "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "inLanguage": "fr",
    "image": C["site_url"] + "/img/shift-lab.png",
    "location": {"@type": "VirtualLocation", "url": C["site_url"] + "/ateliers.html#shift-lab"},
    "organizer": {"@id": ORG_ID}, "performer": {"@type": "Person", "name": NOM},
    "maximumAttendeeCapacity": 8,
    "offers": {"@type": "Offer", "price": "99", "priceCurrency": "EUR", "url": C["site_url"] + "/ateliers.html#shift-lab", "validFrom": "2027-01-02",
               "availability": "https://schema.org/SoldOut" if C.get("shift_lab_complet") else "https://schema.org/InStock"},
    "subEvent": [{"@type": "Event", "name": f"Shift Lab janvier, atelier {i} : {t}", "startDate": f"{d}T09:30:00+01:00", "endDate": f"{d}T10:30:00+01:00",
                  "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
                  "location": {"@type": "VirtualLocation", "url": C["site_url"] + "/ateliers.html#shift-lab"}, "organizer": {"@id": ORG_ID},
                  "image": C["site_url"] + "/img/shift-lab.png"}
                 for i, (d, t) in enumerate([("2027-01-18", "on affine tes chiffres et on teste plusieurs scénarios"), ("2027-01-25", "tu construis ton offre autour de ce prix et tu t'entraînes à l'annoncer")], 1)]}
NOTES_ATELIERS = {"2027-02-09": 'Idéal pour préparer <a href="{r}cap-ou-pas-cap.html">Cap ou pas Cap ?</a> (12 février)'}
lignes = "".join(f'<li class="etape-p{" premiere" if i == PROCHAIN_I else ""}" data-date="{d}"><span class="prochain">Prochaine session</span><span class="date">{a}</span><b>{v}</b><span class="livrable">{l}</span><span class="q">{q}</span>' + (f'<span class="note-pont">{NOTES_ATELIERS[d]}</span>' if d in NOTES_ATELIERS else '') + '</li>' for i, (d, a, v, l, q) in enumerate(ATELIERS))
ateliers = hero("Les ateliers Epic Shift",
                "En visio ou en présentiel, des ateliers pour avancer sur ta vie d'entrepreneur·e : on découvre gratuitement, puis on met en pratique en petit groupe.",
                fil=["Ateliers"], script="Avancer ensemble", code="W1",
                cta='<a class="btn" href="#visio">Les ateliers en visio</a><a class="btn ghost" href="#presentiel">Les ateliers en présentiel</a>') + f"""
<section class="creme2" id="visio"><div class="wrap">
 <div class="centre"><span class="script surligne">Depuis chez toi</span><h2>Les ateliers en visio</h2>
  <p class="lead" style="margin:0 auto;max-width:720px">Ils ont été construits pour se suivre : le Shift du mois pose les bases, le Shift Lab te fait passer à la pratique, en petit groupe, avec cohérence, bienveillance et coconstruction.</p></div>

 <div class="offre" id="shift-du-mois">{T("W2")}
  <div class="offre-tete"><span class="offre-etape">1 · Découvrir</span><span class="offre-prix">Gratuit</span></div>
  <h2>Le Shift du mois</h2>
  <p class="lead">Une heure en visio, un mardi par mois, pour avancer sur une question concrète de ta vie pro. Gratuit, sans engagement.</p>
  <h3>Ton parcours de janvier à juin 2027</h3>
  <p><span class="script surligne">chaque session nourrit la suivante</span></p>
  <ol class="parcours">{lignes}</ol>{SCRIPT_PROCHAIN}
  <p class="infos-parcours">Le 2<sup>e</sup> mardi du mois · 14 h – 15 h · En visio · <span style="color:var(--orange)">Gratuit</span></p>
  <p class="gain"><strong>Ce que tu y gagnes :</strong> une action concrète à tester dans la semaine, et le livrable de la session.</p>
  <a class="btn" href="{inscription()}">Je m'inscris au prochain shift</a>
  <p class="pont">Et ensuite ? Chaque Shift du mois est suivi d'un Shift Lab pour mettre la thématique en pratique en petit groupe. <a href="#shift-lab">Découvrir le Shift Lab de janvier</a></p>
  <div class="offre-sous">{T("W3")}
   <h3>Comment ça se passe ?</h3>
   <ul class="liste">
    <li>Tu t'inscris, tu reçois le lien de la visio.</li>
    <li>Une heure : un éclairage, un exercice, des échanges.</li>
    <li>Tu repars avec une action concrète à tester dans la semaine.</li>
   </ul>
  </div>
 </div>

 <div class="offre offre-lab{SL_CLASSE}" id="shift-lab">{T("W5")}
  <div class="offre-tete"><span class="offre-etape">2 · Mettre en pratique</span><span class="offre-prix">99 € TTC</span></div>
  <div class="shiftlab">
   <div class="shiftlab-logo"><img src="{{r}}img/shift-lab.png" alt="Logo Shift Lab" width="400" height="400" loading="lazy"></div>
   <div class="shiftlab-corps">
    {SL_BADGE}
    <h2>Shift Lab janvier : Ton prix, chiffré et assumé</h2>
    <p class="pont">Le Shift du mois du 12 janvier t'aide à calculer ton prix plancher. Le Shift Lab t'aide à en faire ton vrai prix, en petit groupe, avec cohérence, bienveillance et coconstruction.</p>
    <p>2 ateliers en visio pour transformer ton prix plancher en vrai prix, et apprendre à l'annoncer sans trembler.</p>
    <ul class="liste">
     <li><strong>Lundi 18 janvier 2027, 9 h 30 - 10 h 30</strong> : on affine tes chiffres et on teste plusieurs scénarios.</li>
     <li><strong>Lundi 25 janvier 2027, 9 h 30 - 10 h 30</strong> : tu construis ton offre autour de ce prix et tu t'entraînes à l'annoncer.</li>
    </ul>
    <p class="gain"><strong>Ce que tu y gagnes :</strong> un prix argumenté, une offre claire et ta phrase pour l'annoncer.</p>
    <p>Petit groupe de 8 personnes maximum. Atelier maintenu à partir de 3 participants, sinon tu es remboursé(e) intégralement.</p>
    <p class="shiftlab-prix">99 € TTC <span>les 2 ateliers</span></p>
    {SHIFT_LAB_CTA}
   </div>
  </div>
 </div>
</div></section>

<section id="presentiel"><div class="wrap">
 <div class="centre"><span class="script surligne">En vrai</span><h2>Les ateliers en présentiel</h2></div>
 <div class="offre">{T("W6")}
  <div class="offre-tete"><span class="offre-etape">Journée collective</span><span class="offre-prix">150 € TTC <small style="font-size:.9rem;color:var(--gris)">· 130 € en duo ou membre partenaire</small></span></div>
  <div class="grid2" style="align-items:center">
   <div>
    <h2>Cap ou pas Cap ?</h2>
    <p>Une journée entière pour faire le tri dans ton entreprise, fixer ton cap 2027 et passer à l'action, co-animée avec Tracy Donné, kinésiologue. <strong>Vendredi 12 février 2027, 9 h 30 – 17 h, à Vitry-en-Artois.</strong> 12 places, déjeuner inclus.</p>
    <p class="gain"><strong>Ce que tu y gagnes :</strong> ta direction clarifiée et un plan d'action pour la suite.</p>
    <a class="btn" href="{{r}}cap-ou-pas-cap.html">Découvrir la journée</a>
   </div>
   <div class="photo r11" style="max-width:340px;justify-self:center"><img src="{{r}}img/cap-ou-pas-cap.jpg" alt="Cap ou pas Cap ? : journée entrepreneurs le 12 février 2027 à Vitry-en-Artois" width="900" height="900" loading="lazy"></div>
  </div>
 </div>
</div></section>

<section class="creme2" id="sur-mesure"><div class="wrap">
 <div class="carte centre" style="max-width:760px;margin:0 auto">{T("W4")}
  <span class="script surligne">Sur mesure</span>
  <h2>Un atelier ou une conférence pour ton équipe ?</h2>
  <p>Pour une équipe, un réseau d'entrepreneurs ou un événement : je construis des interventions sur la posture professionnelle, la décision, l'organisation et la résilience.</p>
  <a class="btn" href="{{r}}contact.html">Me contacter</a>
 </div>
</div></section>
"""

# ======================= À PROPOS =======================
about = hero("Emeline Picoux, fondatrice d'Epic Shift",
             "Fondatrice d'Epic Shift, passée elle-même par un bilan de compétences. Aujourd'hui consultante en bilan, mentore d'entrepreneurs, accompagnante en Human Design… et pompom girl officielle de chacun de tes petits pas.",
             fil=["Qui suis-je"], script="Enchantée !", code="Q1", photo="PH2") + f'''
<section class="creme2"><div class="wrap" style="max-width:820px">
  {T("Q2")}<h2>Mon parcours, niveau par niveau</h2>
  <p class="lead">Je n'ai pas suivi une ligne droite. J'ai joué une partie : des quêtes, quelques boss, et à chaque niveau, quelque chose à ramasser.</p>
  <ul class="etapes niveaux-parcours">
   <li><b>Niveau 0 · Le tutoriel (2013-2015)</b><span>Master marketing &amp; commerce en alternance. Première année dans une agence d'emploi, en recrutement intensif : le rythme, les candidats, les entreprises qui attendent. La deuxième, je passe de l'autre côté du comptoir, dans la grande distribution : un parcours de directrice adjointe prévu en deux ans, avec ses échelons, qu'on me propose de condenser en un seul. Avec une embauche à la clé si je réussis. Défi relevé.</span><span class="sac"><strong>Dans mon sac :</strong> le goût du recrutement, et celui des défis.</span></li>
   <li><b>Niveau 1 · Le terrain (2014-2020)</b><span>J'ai 24 ans et je deviens directrice adjointe de magasin dans la grande distribution. Une équipe de sept personnes à embarquer, à faire progresser et à rendre polyvalente. C'est là que j'apprends l'essentiel : une équipe avance quand chacun sait ce qu'il peut faire seul.</span><span class="sac"><strong>Dans mon sac :</strong> le management, le vrai, celui du terrain.</span></li>
   <li><b>Niveau 2 · Le recrutement (2020-2022)</b><span>Sept ouvertures de magasins par an, et à chaque fois une équipe entière à constituer. Et une politique handicap à créer de zéro. J'y apprends à regarder plus loin qu'un CV.</span><span class="sac"><strong>Dans mon sac :</strong> voir le potentiel avant le parcours.</span></li>
   <li><b>Niveau 3 · La grande carte (2023-2025)</b><span>2 500 collaborateurs, trois pays. Mon rôle : rendre les métiers et les évolutions lisibles, et simplifier les outils pour que chacun puisse se projeter. Sans le savoir, je préparais déjà la suite.</span><span class="sac"><strong>Dans mon sac :</strong> dessiner des chemins possibles. Aujourd'hui, je le fais pour une seule personne : toi.</span></li>
   <li><b>Niveau 4 · Le boss caché (fin 2025)</b><span>Je change d'entreprise… et je repars un mois et demi plus tard. Je pensais m'être trompée de chemin. En réalité, c'est autre chose qui m'appelait. Je m'arrête, avec mes doutes.</span><span class="sac"><strong>Dans mon sac :</strong> un détour n'est pas un échec. C'est une information.</span></li>
   <li><b>Niveau 5 · Le point de sauvegarde (décembre 2025 - été 2026)</b><span>Je fais ce que je propose aujourd'hui : mon propre bilan de compétences. Je lance le podcast, je me forme au Human Design et à l'accompagnement des bilans. Et je construis Epic Shift pièce par pièce : business plan, modèle économique, confrontation à la réalité du terrain… jusqu'à trouver le cadre qui me ressemble, la coopérative.</span><span class="sac"><strong>Dans mon sac :</strong> comprendre les talents en profondeur, les miens d'abord. Et la preuve qu'on peut bâtir un projet solide sans renoncer à ses valeurs.</span></li>
   <li><b>Niveau 6 · Nouvelle partie (septembre 2026)</b><span>Epic Shift naît au sein de CoopConnexion. J'accompagne les personnes en bilan de compétences et en mentorat, et les organisations qui veulent clarifier et fluidifier leurs process. Deux terrains, un même talent : comprendre ce qui se joue vraiment, le traduire, et en faire quelque chose de concret.</span></li>
  </ul>
  <p style="margin-top:8px"><strong>La partie continue, et cette fois, je ne joue plus seule.</strong></p>
  <p class="script" style="font-size:1.9rem;margin:18px 0 10px">Ta partie commence où tu en es. On regarde la carte ensemble ?</p>
  <a class="btn" href="{{bk}}">Réserver mon appel découverte</a>
</div></section>
<section><div class="wrap">
 <div class="centre">{T("Q3")}<span class="script">Ma façon de faire</span><h2>Ce que j'apporte</h2></div>
 <div class="colonnes titres-droits" style="margin-top:40px">
  <div>{pastille(ICO["eclair"], "pv")}<h3>Le déclic</h3><p>Je perçois vite ce qui se joue chez toi, je reformule, et le déclic arrive. Puis je soutiens et je structure.</p></div>
  <div>{pastille(ICO["boussole"], "po")}<h3>Le pont</h3><p>Je parle le langage RH et corporate, et celui de la connaissance de soi, Human Design compris. Peu de praticiens parlent les deux.</p></div>
  <div>{pastille(ICO["manette"], "pj")}<h3>L'aventure</h3><p>J'ai forgé une partie de ma posture manette en main : stratégie, coopération, droit à l'erreur. Ton parcours se vit comme une quête.</p></div>
 </div>
</div></section>
<section class="creme2"><div class="wrap">
 <div class="centre">{T("Q4")}</div>
 <p class="citation">« Offre-toi une parenthèse, écoute ce qui veut s'exprimer en toi, puis fais un petit pas : c'est comme ça qu'une idée devient réalité.&nbsp;»</p>
 <div class="ligne-degrade"></div>
 <div class="centre">{T("Q5")}<h2 class="centre">Ce qui compte pour moi</h2></div>
 <div class="colonnes titres-droits" style="margin-top:20px">
  <div><h3>Liberté</h3><p>Tes choix t'appartiennent. Je te propose des chemins, tu décides lequel prendre.</p></div>
  <div><h3>Respect du rythme</h3><p>Le tien, comme le mien. On avance avec douceur, sans posture de force.</p></div>
  <div><h3>Mise en mouvement</h3><p>Je la prône à 3 millions de pourcents : des actions réelles, des petits pas, célébrés.</p></div>
 </div>
</div></section>
<section id="logo"><div class="wrap">
 <div class="centre">{T("Q6")}<span class="script surligne">Le sens du logo</span>
 <h2 class="centre">Un chemin, un pas de côté, un déclic</h2>
 <p class="lead">Le logo d'Epic Shift raconte, en un seul trait, le chemin que l'on fait ensemble. Suis-le du bas vers le haut.</p></div>
 <div class="logo-lecture">
  <figure class="logo-chemin">
   <img src="{{r}}img/logo-picto.png" alt="Symbole Epic Shift : un trait violet qui part du bas, remonte en courbe, se termine par une flèche, traversé par une baguette en dégradé vers une étincelle jaune" width="256" height="265">
   <span class="num n1" aria-hidden="true">1</span><span class="num n2" aria-hidden="true">2</span><span class="num n3" aria-hidden="true">3</span><span class="num n4" aria-hidden="true">4</span>
  </figure>
  <ol class="logo-etapes">
   <li><b>1</b><span>Le chemin que tu suis… jusqu'à ce que…</span></li>
   <li><b>2</b><span>… tu <em>shiftes</em> : un pas de côté, un changement de direction vers…</span></li>
   <li><b>3</b><span>… un chemin sur lequel tu continues d'avancer, accompagné·e, vers…</span></li>
   <li><b>4</b><span>… la clarté, le déclic.</span></li>
  </ol>
 </div>
 <div class="colonnes" style="margin-top:50px">
  <div>{pastille(ICO["coeur"], "pv")}<h3>Le demi-cercle</h3><p><strong>Ta base</strong> : l'ancrage, les racines. On part toujours de qui tu es.</p></div>
  <div>{pastille(ICO["eclair"], "pj")}<h3>La lumière</h3><p><strong>Le déclic</strong> : la clarté, l'énergie, la confiance.</p></div>
  <div>{pastille(ICO["marches"], "po")}<h3>La flèche</h3><p><strong>La transition</strong> : le mouvement, l'évolution, le passage à l'action.</p></div>
 </div>
 <div class="grid2" style="margin-top:50px">
  <div class="carte">
   <h3>Un clin d'œil caché</h3>
   <p>Regarde bien : dans le dessin se cachent les lettres <strong>E, P, I, C</strong> et <strong>S</strong>. Epic et Shift, réunis dans un seul trait.</p>
   <p>Et le nom ? <strong>Epic</strong>, c'est la contraction d'<strong>E</strong>meline <strong>Pic</strong>oux… et un clin d'œil à mes années de gameuse : les <em>epic fail</em> comme les <em>epic loot</em> font partie de l'aventure. <strong>Shift</strong>, c'est le déclic. Et pense à la touche Shift de ton clavier : sur une même touche, elle débloque un autre caractère, une autre fonction. Tu restes toi, mais tu accèdes à une nouvelle version de toi.</p>
   <img src="{{r}}img/logo-epics.png" alt="Les lettres E, P, I, C et S surlignées tour à tour dans le symbole Epic Shift" width="566" height="188" loading="lazy">
  </div>
  <div class="carte">
   <h3>Trois couleurs, trois temps</h3>
   <ul class="liste couleurs">
    <li><span class="pastille-c" style="background:#6A0DAD"></span><strong>Violet, la base</strong> : l'intuition, ce que tu sais déjà au fond de toi.</li>
    <li><span class="pastille-c" style="background:#FF8914"></span><strong>Orange, la transition</strong> : l'énergie du mouvement.</li>
    <li><span class="pastille-c" style="background:#FFF174;border:1px solid #d8c94a"></span><strong>Jaune, le résultat</strong> : la clarté retrouvée.</li>
   </ul>
   <p style="margin:0;color:var(--gris)">Le dégradé qui traverse le logo, c'est ce passage du violet au jaune : de ta base à ta clarté.</p>
  </div>
 </div>
</div></section>
''' + CTA

# ======================= PODCAST =======================
SERIES = [
 ("Les premiers épisodes", None, [
  ("La résilience, un atout", "Résilience et reconversion"), ("Quitter le faire pour l'être", "Charge mentale et lâcher-prise"),
  ("Ta réussite ou la leur ?", "Définir sa propre réussite"), ("Dire non sans s'excuser", "Poser ses limites"),
  ("La to-do list infinie", "S'organiser sans s'épuiser"), ("Le syndrome du sauveur", "Arrêter de porter les autres"),
  ("Tes fuites d'énergie", "Audit express pour entrepreneurs"), ("Mes 3 combats", "Le fil rouge de mes 35 ans"),
  ("Et ton avis à toi ?", "Décider pour soi"), ("Parfait = pas fait", "L'illusion du moment parfait"),
  ("Arrête de te justifier", "Pourquoi on sur-explique ses choix"), ("Pas une pile électrique", "Le mythe de la femme multitâche"),
  ("Rater, c'est apprendre", "Le droit à l'erreur"), ("Ta jalousie est un GPS", "Jalousie et alignement"),
  ("Oser décevoir", "Assumer ses vrais choix"), ("Les shifts invisibles", "Célébrer ses petites victoires")]),
 ("Mini-série « Retrouver sa place »", "12 épisodes + 1 bilan", [
  ("Pas à ta place ?", "Ce n'est pas un manque de confiance"), ("Le mythe de la confiance en soi", "Le mauvais diagnostic"),
  ("Tu en fais 3x trop", "Sur-justification permanente"), ("Le mental qui ne s'arrête pas", "Trop réfléchir empêche de décider"),
  ("Ta notice d'utilisation", "Se connaître pour ne plus s'épuiser"), ("Ils doutent ? Ils sont bons", "Syndrome de l'imposteur"),
  ("Oser dire non", "Poser ses limites sans coup de force"), ("Du burn-out à la clarté", "Burn-out et reconversion"),
  ("Par où commencer ?", "Reconversion : se positionner d'abord"), ("Tes signaux d'alerte", "Les lire avant la rupture"),
  ("Décider avec fluidité", "Décoder sa prise de décision"), ("Bien choisir son bilan", "Bilan de compétences"),
  ("3 mois plus tard", "Ce qui a grandi dans ton terreau")]),
 ("Mini-série « Face à l'indécision »", "4 épisodes", [
  ("Pose ton intention", "Avant de décider"), ("Peur de décider ?", "La plupart de tes choix sont réversibles"),
  ("Comment tu décides ?", "Les 4 processus de décision"), ("Enfile ta veste", "Incarner une posture pour décider")]),
 ("Mini-série « Le point de bascule »", "4 épisodes", [
  ("Faire le point, pas tout quitter", "Bilan de compétences"), ("J'ai tout… et je m'éteins", "Perte de sens au travail"),
  ("Métier ou environnement ?", "Le test avant de démissionner"), ("Tu cliques sur « Prendre RDV »", "Bilan de compétences, concrètement")]),
]
THEMES = [
    ("Reconversion &amp; bilan de compétences", "pv", [
        ("Faire le point, pas tout quitter", "Bilan de compétences : ce que c'est vraiment"),
        ("La résilience, un atout", "L'épisode le plus écouté du podcast"),
        ("Tu cliques sur « Prendre RDV »", "Choisir son accompagnant, concrètement")],
        ("blog/faire-le-point-pas-tout-quitter.html", "Lire l'article : faire le point, pas tout quitter")),
    ("Perte de sens au travail", "po", [
        ("J'ai tout… et je m'éteins", "Bien payé·e, mais plus rien ne te nourrit"),
        ("Métier ou environnement ?", "Le test avant de démissionner"),
        ("Tes signaux d'alerte", "Les lire avant la rupture")],
        ("blog/perte-de-sens-metier-ou-environnement.html", "Lire l'article : métier ou environnement ?")),
    ("Décider sans tourner en rond", "pj", [
        ("Le mental qui ne s'arrête pas", "Trop réfléchir empêche de décider"),
        ("Et ton avis à toi ?", "Arrêter de demander l'avis de tout le monde"),
        ("Pose ton intention", "Avant de décider")],
        ("blog/peur-de-decider-choix-reversibles.html", "Lire l'article : peur de décider ?")),
    ("Limites &amp; énergie", "pv", [
        ("Dire non sans s'excuser", "L'art de poser ses limites"),
        ("Quitter le faire pour l'être", "Faire le vide pour se reconnecter"),
        ("Le syndrome du sauveur", "Arrêter de porter le sac à dos des autres")], None),
    ("Confiance &amp; place", "po", [
        ("Pas à ta place ?", "Ce n'est pas un manque de confiance"),
        ("Ils doutent ? Ils sont bons", "Ce que mes années de RH m'ont appris"),
        ("Tu en fais 3x trop", "La sur-justification permanente")], None),
    ("Entreprendre sans s'épuiser", "pj", [
        ("Tes fuites d'énergie", "Audit express pour entrepreneur·es"),
        ("La to-do list infinie", "S'organiser sans s'épuiser"),
        ("Ta réussite ou la leur ?", "Définir ta propre réussite")], None),
]
def theme_card(titre, coul, eps, art):
    li = "".join(f'<li{" class=\"premier\"" if i == 0 else ""}>' + ('<em>Pour commencer</em>' if i == 0 else '') + f'<b>{t}</b><span>{d}</span></li>' for i, (t, d) in enumerate(eps))
    lien = f'<p class="theme-art"><a href="{{r}}{art[0]}">{art[1]} →</a></p>' if art else ""
    return f'<div class="carte theme theme-{coul}"><h3>{titre}</h3><ul>{li}</ul>{lien}</div>'
eps_html = '<div class="themes">' + "".join(theme_card(*t) for t in THEMES) + "</div>"
SPOTIFY_EMBED = "https://open.spotify.com/embed/show/" + C["podcast_url"].rstrip("/").split("/")[-1].split("?")[0]
lecteur_html = f'''<div class="lecteur-spotify" id="lecteur">
 <p>Le lecteur Spotify affiche les derniers épisodes et permet de les écouter ici. Il dépose des cookies Spotify : il ne se charge que si tu cliques.</p>
 <button class="btn" type="button" onclick="var d=document.getElementById('lecteur');d.innerHTML='<iframe title=&quot;Derniers épisodes du podcast Epic Shift sur Spotify&quot; src=&quot;{SPOTIFY_EMBED}?utm_source=generator&quot; width=&quot;100%&quot; height=&quot;352&quot; frameborder=&quot;0&quot; allow=&quot;autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture&quot; loading=&quot;lazy&quot;></iframe>';">Afficher le lecteur Spotify</button>
</div>'''
plats = f'<a class="btn"{ext(C["podcast_all_url"])}>Choisir ma plateforme d\'écoute</a> ' if C.get("podcast_all_url") else ""
for u, lab in [(C["podcast_url"], "Spotify"), (C.get("apple_url", ""), "Apple Podcasts")]:
    if u: plats += f'<a class="btn ghost"{ext(u)}>Écouter sur {lab}</a> '
PODCAST = {"@context": "https://schema.org", "@type": "PodcastSeries", "name": "Epic Shift : reconversion, bilan de compétences et équilibre pro",
           "author": {"@id": PERSON_ID}, "inLanguage": "fr", "startDate": "2026-03",
           "description": "Chaque jeudi, un épisode court pour faire le point sur sa carrière sans tout plaquer : reconversion, perte de sens au travail, décisions, limites. Par Emeline Picoux.",
           "url": C["podcast_url"] or C["site_url"] + "/podcast.html", "image": C["site_url"] + "/img/podcast-cover.jpg"}
if C.get("apple_url"): PODCAST["sameAs"] = [C["apple_url"]]
pod_schemas = [PODCAST]
def video_schema(iv):  # VideoObject conforme Google : vignette, date ISO avec fuseau, lecteur intégré YouTube
    import re as _re
    m = _re.search(r"(?:v=|youtu\.be/|embed/)([\w-]{11})", iv["video_url"])
    vid = m.group(1) if m else None
    d = iv.get("date") or ""
    if len(d) == 10: d += "T00:00:00+01:00"
    v = {"@type": "VideoObject", "name": iv["titre"], "description": iv.get("chapo") or iv["titre"], "uploadDate": d, "url": iv["video_url"]}
    if vid:
        v["thumbnailUrl"] = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
        v["embedUrl"] = f"https://www.youtube.com/embed/{vid}"
    return v
if IV.get("url"):
    pod_schemas.append({"@context": "https://schema.org", "@type": "PodcastEpisode", "name": IV["titre"], "url": IV["url"],
        "partOfSeries": {"@type": "PodcastSeries", "name": IV["podcast"]}, "datePublished": IV.get("date") or None,
        "actor": {"@id": PERSON_ID}, "about": "Interview d'Emeline Picoux, fondatrice d'Epic Shift", "episodeNumber": IV.get("numero"),
        "associatedMedia": video_schema(IV) if IV.get("video_url") else None})
podcast = hero("Le podcast Epic Shift",
               "Chaque jeudi, un épisode court pour faire le point sur ta carrière sans tout plaquer : reconversion, perte de sens, décisions, limites. Un vécu, un cas concret, un exercice.",
               fil=["Podcast"], script="Dans tes oreilles", code="O1", photo="PH5",
               cta=f'<a class="btn"{ext(C["podcast_all_url"])}>Écouter le podcast</a>') + f'''
<section class="creme2"><div class="wrap grid2">
 <div>{T("O2")}<h2>Le concept</h2><p>Le podcast est né en mars 2026, pendant mon propre bilan de compétences. Chaque semaine, je prends un sujet qui te freine et je le décortique avec toi : la perte de sens, l'indécision, la sur-adaptation, la sur-justification, le syndrome de l'imposteur… Des clés concrètes, à tester dès la fin de l'épisode.</p><p>Il est devenu un cercle vertueux : il m'a amené mon premier client, des rencontres avec des porteurs de projets, et prendre des engagements à voix haute m'aide à avancer. Je te souhaite la même chose.</p><div class="ctas">{plats}</div></div>
 <div class="photo r11" style="max-width:360px;justify-self:center"><img src="{{r}}img/podcast-cover.jpg" alt="Cover du podcast Epic Shift : reconversion, bilan, équilibre pro, avec Emeline Picoux" width="447" height="447" loading="lazy"></div>
</div></section>
{bloc_interview("M2", "Je suis aussi invitée")}
<section class="creme2"><div class="wrap centre">{T("O4")}<span class="script surligne">Ton histoire au micro</span><h2 class="centre">Et si tu venais raconter ton virage ?</h2>
<p class="lead">J'invite des personnes qui ont fait leur shift à venir le raconter : ce qui ne leur convenait plus, le déclic, les doutes, et aujourd'hui. Si ça te parle, écris-moi.</p>
<a class="banniere-temoignage"{ext(C["temoignage_url"])}><img src="{{r}}img/banniere-temoignage.jpg" alt="Podcast Epic Shift, demande d'interview : et si tu venais raconter ton virage ? Reconversion, bascule, nouveau départ : je t'écoute." width="1500" height="500" loading="lazy"></a>
<div class="ctas" style="justify-content:center"><a class="btn"{ext(C["temoignage_url"])}>Proposer mon histoire</a><a class="btn ghost"{ext(C["instagram_url"])}>M'écrire sur Instagram</a></div></div></section>
<section><div class="wrap">{T("O3")}<div class="centre"><span class="script">Par où commencer ?</span><h2 class="centre">Les épisodes par thème</h2>
 <p class="lead" style="margin-left:auto;margin-right:auto">Choisis le sujet qui te parle : trois épisodes pour chacun, et le premier pour commencer.</p></div>
 {eps_html}
 <div class="centre" style="margin-top:56px"><h2 class="centre">Les derniers épisodes</h2>{lecteur_html}
 <p style="margin-top:22px"><a class="btn ghost"{ext(C["podcast_all_url"])}>Tous les épisodes, sur ton appli d'écoute</a></p>
 <p class="pont" style="margin-top:26px">Envie de passer de l'écoute à l'action ? <a href="{{r}}ateliers.html#shift-du-mois">Rejoins le Shift du mois</a>, un atelier gratuit en visio chaque mois.</p></div>
</div></section>
''' + CTA

# ======================= FAQ / CONTACT =======================
h_all, s_all = faq_block(list(dict.fromkeys(FAQ_GEN + FAQ_BILAN + FAQ_ENTREP)))  # sans doublons
faqp = hero("Questions fréquentes", "Bilan de compétences, CPF, visio, accompagnement d'entrepreneurs, ateliers : toutes les réponses claires, au même endroit.", fil=["FAQ"], code="F1") + f'''
<section class="creme2"><div class="wrap" style="max-width:860px">{T("F2")}<h2>Tes questions, mes réponses</h2>{h_all}<p style="margin-top:22px">Ta question n'y est pas ? Appelle-moi au {TEL_LINK} ou réserve ton appel découverte.</p></div></section>''' + CTA
bk_txt = (f'<p style="margin:14px 0 8px"><strong>Choisis ton appel :</strong></p><div class="ctas" style="margin-top:0">'
          f'<a class="btn"{ext(C["booking_url"])}>Pour un bilan de compétences</a>'
          f'<a class="btn ghost"{ext(C["booking_entrepreneur_url"])}>Pour mon activité d\'entrepreneur·e</a></div>')
reseaux = "".join(f'<a{ext(u)}>{lab}</a><br>' for u, lab in [(C["linkedin_url"], "LinkedIn"), (C["instagram_url"], "Instagram"), (C.get("podcast_all_url") or C["podcast_url"], "Le podcast")] if u)
contact = f'''<section class="hero">{ARC_BD}<div class="wrap"><p class="fil"><a href="{{r}}index.html">Accueil</a> › Contact</p>
{T("C1")}<span class="script surligne">On se parle ?</span><br><h1>Réserve ton appel découverte</h1>
<p class="lead">30 minutes, offertes et sans engagement, pour faire le point sur ta situation et voir ensemble si c'est le bon moment et le bon accompagnement.</p></div></section>
<section class="creme2"><div class="wrap grid2" style="align-items:stretch">
 <div class="carte" id="rdv">{T("C2")}{pastille(ICO["ecran"], "pv")}<h3>L'appel découverte</h3>
  <ul class="liste"><li>30 minutes en visio ou par téléphone</li><li>Gratuit et sans engagement</li><li>Tu repars avec un premier éclairage, quoi que tu décides</li></ul>
  {bk_txt}</div>
 <div class="carte">{T("C3")}{pastille(ICO["coeur"], "po")}<h3>Coordonnées</h3>
  <p><strong>Epic Shift</strong> · {NOM}<br>Carvin (62220), Pas-de-Calais, Hauts-de-France<br>Accompagnements 100 % en visio, partout en France.</p>
  <p>{TEL_LINK}{('<br>' + MAIL_LINK) if MAIL_LINK else ''}</p>
  <p style="margin:0">{reseaux}<a{ext(C["cpf_url"])}>Mon bilan sur Mon Compte Formation</a></p></div>
</div></section>'''

# ======================= MENTIONS LÉGALES =======================
def v(key, libelle):
    val = C.get(key, "")
    return val if val else f'<mark class="a-completer">[{libelle} à compléter]</mark>'
hebergeur = C.get("hebergeur") or ("GitHub, Inc. (service GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis – github.com")
ml = f'''<section><div class="wrap article">
<p class="fil"><a href="{{r}}index.html">Accueil</a> › Mentions légales</p>
<h1 style="font-size:clamp(2.4rem,5vw,3.4rem)">Mentions légales &amp; politique de confidentialité</h1>
<p class="meta">Dernière mise à jour : {TODAY_FR}</p>

<h2>1. Éditeur du site</h2>
<p>Le site Epic Shift est édité par <strong>{NOM}</strong>, entrepreneure associée de la coopérative d'activité et d'emploi <strong>CoopConnexion</strong>, au sein de laquelle elle exerce l'activité Epic Shift.</p>
<p><strong>Structure juridique porteuse de l'activité :</strong><br>
CoopConnexion, {C["cae_forme"]} à capital variable<br>
Siège social : {C["cae_adresse"]}<br>
SIRET : {C["cae_siret"]}<br>
N° de TVA intracommunautaire : {C["cae_tva"]}<br>
RCS : {v("cae_rcs", "Ville et numéro RCS")}<br>
Courriel : <a href="mailto:contact@coopconnexion.fr">contact@coopconnexion.fr</a><br>
Site : <a href="https://coopconnexion.fr/" target="_blank" rel="noopener">coopconnexion.fr</a></p>
<p><strong>Contact Epic Shift :</strong> {TEL_LINK}{(' · ' + MAIL_LINK) if MAIL_LINK else ''} · prise de rendez-vous : <a href="https://cal.com/epicshift">cal.com/epicshift</a><br>
Carvin (62220), Hauts-de-France.</p>

<h2>2. Directrice de la publication</h2>
<p>{NOM}, joignable au {TEL_LINK}{(' ou à ' + MAIL_LINK) if MAIL_LINK else ''}.</p>

<h2>3. Hébergement</h2>
<p>{hebergeur}.</p>

<h2>4. Activité de bilan de compétences</h2>
<p>Les bilans de compétences Epic Shift sont réalisés au sein de CoopConnexion, dont le pôle CoopLearning est certifié Qualiopi.<br>
Déclaration d'activité enregistrée sous le numéro {v("nda", "Numéro de déclaration d'activité de CoopConnexion")} auprès du préfet de région Hauts-de-France. Cet enregistrement ne vaut pas agrément de l'État.<br>
Certificat Qualiopi n° {C["qualiopi"]}, délivré au titre des catégories d'actions « actions de formation » et « bilans de compétences ».</p>

<h2>5. Médiation de la consommation</h2>
<p>Conformément aux articles L.611-1 et suivants du Code de la consommation, en cas de litige non résolu à l'amiable, {('tu peux recourir gratuitement au médiateur de la consommation suivant : ' + C["mediateur"] + '.') if C.get("mediateur") else (v("mediateur", "Nom, adresse et site du médiateur de la consommation") if APERCU else 'tu peux recourir gratuitement à un médiateur de la consommation. Les coordonnées du médiateur dont relève CoopConnexion seront indiquées ici très prochainement. En attendant, pour toute réclamation, tu peux me joindre au ' + TEL_LINK + ' ou écrire à CoopConnexion, ' + C["cae_adresse"] + '.')}</p>

<h2>6. Propriété intellectuelle</h2>
<p>L'ensemble des contenus de ce site (textes, logo et identité visuelle Epic Shift, illustrations, photographies, contenus du podcast) est la propriété d'{NOM}, sauf mention contraire. Toute reproduction ou réutilisation, totale ou partielle, sans autorisation écrite préalable est interdite.<br>
Le nom et le logo CoopConnexion sont la propriété de CoopConnexion et sont utilisés avec son autorisation.<br>
Polices de caractères : Yanone Kaffeesatz, Inter et Sacramento, sous licence SIL Open Font License.</p>

<h2>7. Responsabilité et liens externes</h2>
<p>Les informations de ce site sont fournies à titre indicatif et mises à jour régulièrement ; elles peuvent toutefois contenir des inexactitudes. Notamment, les règles de financement du bilan de compétences par le CPF dépendent de la réglementation en vigueur : la plateforme officielle <a href="https://www.moncompteformation.gouv.fr/" target="_blank" rel="noopener">Mon Compte Formation</a> fait foi. Les liens vers d'autres sites (plateformes de podcast, réseaux sociaux, outil de prise de rendez-vous) n'engagent pas la responsabilité de l'éditeur quant à leur contenu.</p>

<h2>8. Données personnelles (RGPD)</h2>
<p><strong>Responsable du traitement :</strong> CoopConnexion, pour l'activité Epic Shift exercée par {NOM}. Délégué à la protection des données de CoopConnexion : Luc Maroni, <a href="mailto:contact@coopconnexion.fr">contact@coopconnexion.fr</a>.</p>
<p><strong>Données collectées :</strong> les données que tu transmets volontairement par e-mail, lors de la prise de rendez-vous ou via le formulaire de candidature au podcast : nom, prénom, adresse e-mail, téléphone éventuel, contenu de tes messages et, pour le podcast, le récit de ton parcours et ton compte de réseau social si tu le donnes.</p>
<p><strong>Finalités et bases légales :</strong> répondre à tes demandes et organiser l'appel découverte (mesures précontractuelles) ; étudier ta candidature pour témoigner dans le podcast et te recontacter à ce sujet (ton consentement, que tu peux retirer à tout moment) ; assurer le suivi de ton accompagnement et les obligations administratives liées au bilan de compétences (exécution du contrat et obligations légales).</p>
<p><strong>Durée de conservation :</strong> 3 ans à compter du dernier contact pour une demande sans suite ; 1 an pour une candidature au podcast qui n'aboutit pas à un enregistrement ; pour les accompagnements, la durée imposée par les obligations légales et comptables. Pour un bilan de compétences, tous les documents de travail (suivis de séances, résultats de tests, travaux, synthèse) te sont remis ; de mon côté, ils sont détruits à l'issue du bilan, sauf accord écrit de ta part pour le suivi à 6 mois.</p>
<p><strong>Destinataires :</strong> {NOM} et, pour la gestion administrative et financière, CoopConnexion. Tes données ne sont jamais vendues ni cédées. Les outils tiers utilisés, Cal.com pour la prise de rendez-vous et Tally (société belge, données hébergées dans l'Union européenne) pour le formulaire de candidature au podcast, appliquent leur propre politique de confidentialité. Pendant un bilan de compétences, tes documents de travail sont partagés avec toi dans un dossier Google Drive, accessible uniquement à toi et à {NOM}. Google pouvant traiter ces données hors de l'Union européenne, ce transfert s'appuie sur les garanties prévues par le RGPD (cadre de protection des données UE–États-Unis et clauses contractuelles types de la Commission européenne).</p>
<p><strong>Hébergement et transferts :</strong> l'hébergeur du site peut enregistrer des données techniques de connexion (adresse IP) pour assurer la sécurité du service ; ce prestataire étant situé aux États-Unis, ces transferts s'appuient sur les garanties prévues par le RGPD (cadre de protection des données UE–États-Unis ou clauses contractuelles types de la Commission européenne).</p>
<p><strong>Tes droits :</strong> accès, rectification, effacement, limitation, opposition et portabilité. Pour les exercer : par téléphone au {TEL_LINK}{(', par e-mail à ' + MAIL_LINK) if MAIL_LINK else ''}, ou par courrier adressé à CoopConnexion, {C["cae_adresse"]}, à l'attention d'Epic Shift. Tu peux aussi introduire une réclamation auprès de la CNIL (<a href="https://www.cnil.fr/" target="_blank" rel="noopener">cnil.fr</a>).</p>

<h2>9. Cookies</h2>
<p>Ce site ne dépose aucun cookie publicitaire ni de mesure d'audience, et n'utilise aucun traceur tiers. Les polices de caractères sont hébergées sur le site lui-même.</p>
<p>Seule exception : sur la page Podcast, le lecteur Spotify ne se charge que si tu cliques sur « Afficher le lecteur Spotify ». Ce clic vaut accord : Spotify peut alors déposer ses propres cookies, selon sa politique de confidentialité. Sans ce clic, rien n'est chargé depuis Spotify.</p>

<h2>10. Droit applicable</h2>
<p>Les présentes mentions sont régies par le droit français. En cas de litige, une solution amiable sera recherchée en priorité, avant toute action devant les juridictions compétentes.</p>
</div></section>'''

# ======================= BLOG =======================
ARTICLES = [
 dict(slug="faire-le-point-pas-tout-quitter",
  titre="Bilan de compétences : faire le point, ce n'est pas tout quitter",
  seo="Bilan de compétences : faire le point sans tout quitter | Epic Shift",
  desc="Un bilan de compétences ne mène pas forcément à une reconversion. Ce qu'il permet vraiment, pour qui, et comment savoir si c'est le bon moment. Par Emeline Picoux.",
  chapo="On imagine souvent le bilan de compétences comme la première étape d'une grande reconversion. Pourtant, faire le point, ce n'est pas forcément tout quitter. C'est d'abord s'offrir un temps pour comprendre ce qui se joue, avant de décider.",
  corps='''
<h2>Le bilan de compétences, c'est quoi vraiment ?</h2>
<p>Le bilan de compétences est un accompagnement encadré par le Code du travail. Son objectif : t'aider à analyser tes compétences, tes aptitudes, tes valeurs et tes motivations pour construire un projet professionnel. Pas pour qu'on te dise quel métier faire, mais pour que <strong>toi</strong>, tu y voies clair.</p>
<p>Chez Epic Shift, il représente 15 heures d'accompagnement en visio, découpées en 9 étapes : du cadrage à ta synthèse écrite, en passant par la connaissance de toi, tes compétences, l'exploration de pistes et des enquêtes sur le terrain.</p>
<h2>Pourquoi on croit qu'il faut tout plaquer</h2>
<p>Quand le malaise s'installe au travail, le cerveau adore les solutions radicales : « je démissionne », « je change de métier », « je pars élever des chèvres ». C'est rassurant, parce que c'est net. Mais ça mélange souvent deux questions différentes : <em>qu'est-ce qui ne va plus ?</em> et <em>qu'est-ce que je veux à la place ?</em></p>
<p>Le bilan sert justement à démêler ces deux questions. Et très souvent, la réponse est plus fine qu'un grand saut.</p>
<h2>Les vraies issues d'un bilan</h2>
<ul class="liste">
 <li><strong>Ajuster ton poste actuel :</strong> négocier de nouvelles missions, un autre rythme, poser des limites.</li>
 <li><strong>Changer d'environnement :</strong> même métier, autre entreprise, autre secteur, autre culture.</li>
 <li><strong>Évoluer :</strong> vers un poste qui valorise des compétences que tu sous-utilises.</li>
 <li><strong>Te reconvertir :</strong> oui, parfois, mais avec un projet vérifié sur le terrain et un plan d'action concret.</li>
</ul>
<div class="encart"><p><strong>À retenir :</strong> un bilan réussi n'est pas celui qui aboutit à une reconversion, c'est celui après lequel tu sais pourquoi tu restes, pourquoi tu bouges, et vers quoi.</p></div>
<h2>Comment savoir si c'est le bon moment ?</h2>
<p>Quelques signaux qui ne trompent pas :</p>
<ul class="liste">
 <li>Tu sens qu'il faut bouger quelque chose, sans savoir précisément quoi.</li>
 <li>Le dimanche soir a un goût de plus en plus amer.</li>
 <li>Tu tournes en rond dans ta tête sans arriver à trancher.</li>
 <li>Tu as tout pour être bien sur le papier… et pourtant tu t'éteins.</li>
</ul>
<p>Pas besoin d'avoir un projet en tête pour commencer : c'est même le meilleur moment. Le bilan part de toi, pas d'une liste de métiers.</p>
<h2>Et concrètement, on commence comment ?</h2>
<p>Par un appel découverte de 30 minutes, offert. On y vérifie ensemble que c'est le bon moment et le bon accompagnement pour toi. Et si ce n'est pas le cas, tu repars quand même avec un premier éclairage.</p>
<p>Ce sujet, j'en parle aussi dans l'épisode « Faire le point, pas tout quitter » de la mini-série <em>Le point de bascule</em> du <a href="{r}podcast.html">podcast Epic Shift</a>.</p>'''),
 dict(slug="perte-de-sens-metier-ou-environnement",
  titre="Perte de sens au travail : le problème, c'est ton métier ou ton environnement ?",
  seo="Perte de sens au travail : métier ou environnement ? Le test avant de démissionner",
  desc="Tu as tout pour être bien au travail mais tu t'éteins ? Avant de démissionner, fais le test : est-ce ton métier ou ton environnement qui coince ? Méthode d'Emeline Picoux.",
  chapo="« J'ai tout… et je m'éteins. » Un bon salaire, un poste stable, des collègues sympas, et pourtant le sens s'est fait la malle. Avant de tout envoyer valser, une question mérite d'être posée : est-ce ton métier qui ne te correspond plus, ou l'environnement dans lequel tu l'exerces ?",
  corps='''
<h2>La perte de sens, un signal à écouter</h2>
<p>La perte de sens au travail ne débarque pas en un jour. Elle s'installe par petites touches : moins d'élan le matin, des tâches qui pèsent plus lourd, l'impression de faire « pour rien ». Ce n'est pas un caprice, ni un manque de gratitude. C'est un signal. Et un signal, ça se décode avant d'agir.</p>
<h2>Métier ou environnement : deux problèmes, deux solutions</h2>
<p>Ton <strong>métier</strong>, c'est ce que tu fais : tes missions, tes gestes, les compétences que tu mobilises. Ton <strong>environnement</strong>, c'est le cadre : l'entreprise, le management, l'équipe, le rythme, les valeurs, les conditions de travail.</p>
<p>Si c'est l'environnement qui coince, changer de métier ne réglera rien : tu risques de retrouver le même malaise ailleurs. Et si c'est le métier, changer d'entreprise ne fera que repousser la question.</p>
<h2>Le test en 3 questions</h2>
<ol>
 <li><strong>Si tu faisais exactement les mêmes missions, mais dans une autre structure, avec d'autres personnes et un autre rythme, est-ce que ça irait mieux ?</strong> Si oui, l'environnement pèse lourd.</li>
 <li><strong>Pendant tes journées, quelles tâches te donnent encore de l'énergie ?</strong> S'il en reste beaucoup, ton métier n'est peut-être pas le problème.</li>
 <li><strong>Quand tu imagines ton métier « idéal », est-ce que ce sont les missions qui changent, ou le cadre ?</strong></li>
</ol>
<div class="encart"><p><strong>Astuce :</strong> pendant une semaine, note chaque soir un moment où tu t'es senti·e vivant·e et un moment où tu t'es éteint·e. Regarde ensuite : c'est l'activité elle-même, ou ce qui l'entoure ?</p></div>
<h2>Et si c'est un peu des deux ?</h2>
<p>C'est fréquent. Dans ce cas, l'enjeu est de trier : ce qui relève de tes valeurs et de tes besoins profonds, ce qui relève de tes compétences et de tes envies, et ce qui relève des conditions de travail. C'est exactement le travail des premières étapes d'un <a href="{r}bilan-de-competences.html">bilan de compétences</a> : construire ta boussole avant de choisir une direction.</p>
<h2>Avant de démissionner</h2>
<p>Démissionner peut être la bonne décision. Mais la prendre dans le brouillard, c'est risquer de reproduire le même schéma. Prends le temps de faire le point, de vérifier tes pistes sur le terrain, puis décide en conscience.</p>
<p>J'en parle plus longuement dans les épisodes « J'ai tout… et je m'éteins » et « Métier ou environnement ? » du <a href="{r}podcast.html">podcast Epic Shift</a>.</p>'''),
 dict(slug="peur-de-decider-choix-reversibles",
  titre="Peur de décider ? La plupart de tes choix sont réversibles",
  seo="Peur de décider, indécision : comment trancher sans s'épuiser | Epic Shift",
  desc="L'indécision est un gros mangeur d'énergie. Comprendre pourquoi tu bloques, distinguer choix réversibles et irréversibles, et passer à l'action. Par Emeline Picoux.",
  chapo="L'indécision, c'est l'un des plus gros mangeurs d'énergie qui existent. On pèse, on repèse, on demande l'avis de tout le monde… et on reste au même endroit, épuisé·e. Bonne nouvelle : décider, ça s'apprend.",
  corps='''
<h2>Pourquoi on n'arrive pas à décider</h2>
<p>Derrière l'indécision, il y a rarement un manque de capacités. Il y a plutôt la peur de se tromper, de décevoir, de perdre quelque chose. Et souvent, un mental qui tourne en boucle : plus on réfléchit, moins on décide.</p>
<h2>Étape 1 : pose ton intention</h2>
<p>Avant de choisir entre A et B, demande-toi : <strong>qu'est-ce que je cherche vraiment ?</strong> Plus de liberté ? De sécurité ? De reconnaissance ? De temps ? Une décision prise sans intention claire ressemble à un trajet sans destination : n'importe quelle route paraît risquée.</p>
<h2>Étape 2 : réversible ou pas ?</h2>
<p>La grande majorité de nos choix sont réversibles, ou au moins ajustables : on peut revenir en arrière, corriger, changer de cap. Pourtant, on les traite comme s'ils engageaient toute notre vie.</p>
<ul class="liste">
 <li><strong>Décision réversible :</strong> décide vite, teste, ajuste. Le coût de l'erreur est faible.</li>
 <li><strong>Décision irréversible :</strong> prends le temps, collecte des faits, consulte. Celle-là mérite ta réflexion.</li>
</ul>
<div class="encart"><p><strong>Question magique :</strong> « Si je me trompe, qu'est-ce qui se passe concrètement, et comment je rattrape le coup ? » Souvent, la réponse fait fondre la moitié de la peur.</p></div>
<h2>Étape 3 : connais ta façon de décider</h2>
<p>On ne décide pas tous de la même manière : certain·es ont besoin de faits et de listes, d'autres d'écouter leur ressenti, d'autres encore d'en parler, ou de laisser mûrir. Comprendre ton propre fonctionnement t'évite de te forcer dans un processus qui ne te convient pas.</p>
<h2>Étape 4 : enfile ta veste</h2>
<p>Parfois, il suffit d'incarner une autre posture : « Qu'est-ce que la version de moi qui a confiance déciderait ? » C'est un peu comme enfiler une veste de costume avant un rendez-vous important : elle t'aide à te tenir droit·e.</p>
<h2>Et quand la décision concerne ta vie pro ?</h2>
<p>Changer de poste, se reconvertir, lancer son activité : ce sont souvent des décisions plus lourdes, et c'est normal d'avoir besoin d'un cadre. Un <a href="{r}bilan-de-competences.html">bilan de compétences</a> ou un <a href="{r}accompagnement-entrepreneurs.html">accompagnement d'entrepreneur·e</a> t'aide à poser ton intention, vérifier tes pistes et décider en conscience.</p>
<p>Ce sujet est au cœur de la mini-série <em>Face à l'indécision</em> du <a href="{r}podcast.html">podcast Epic Shift</a> : 4 épisodes pour faire s'envoler les doutes.</p>
<div class="encart"><p><strong>Pour passer à l'action :</strong> le <a href="{r}ateliers.html#shift-du-mois">Shift du mois du mardi 9 février</a>, « Choisir », t'aide à trancher entre tes priorités : tu repars avec 3 objectifs du trimestre et 3 indicateurs. Gratuit, en visio.</p></div>'''),
]
cards = ""
for a in ARTICLES:
    schema = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["titre"], "description": a["desc"],
              "datePublished": ART_DATE, "dateModified": ART_DATE, "inLanguage": "fr",
              "author": {"@type": "Person", "@id": PERSON_ID, "name": NOM, "url": C["site_url"] + "/a-propos.html"},
              "publisher": {"@id": ORG_ID}, "image": C["site_url"] + "/img/podcast-cover.jpg",
              "mainEntityOfPage": C["site_url"] + f"/blog/{a['slug']}.html"}
    body = f'''<section class="hero">{ARC_BD}<div class="wrap"><div><p class="fil"><a href="{{r}}index.html">Accueil</a> › <a href="{{r}}blog/index.html">Blog</a></p>
<h1 style="font-size:clamp(2.2rem,5vw,3.6rem)">{a["titre"]}</h1></div></div></section>
<section><div class="wrap article">
<p class="meta">Par <a href="{{r}}a-propos.html">{NOM}</a>, consultante en bilan de compétences · Publié le 7 décembre 2026</p>
<p class="lead">{a["chapo"]}</p>
{a["corps"]}
</div></section>''' + CTA
    page(f"blog/{a['slug']}.html", a["seo"], a["desc"], body, schemas=[schema],
         breadcrumb=[("Blog", "blog/index.html"), (a["titre"], f"blog/{a['slug']}.html")], og_type="article")
    cards += f'<article class="carte"><span class="label">Article</span><h3><a href="{{r}}blog/{a["slug"]}.html" style="text-decoration:none">{a["titre"]}</a></h3><p>{a["desc"]}</p><a href="{{r}}blog/{a["slug"]}.html">Lire l\'article →</a></article>'
blog = hero("Le blog Epic Shift", "Reconversion, bilan de compétences, décision, posture : des articles concrets, tirés du podcast, pour avancer pas à pas.", fil=["Blog"], cta="") + f'''
<section><div class="wrap"><div class="grid3">{cards}</div></div></section>''' + CTA
page("blog/index.html", "Blog reconversion, bilan de compétences & posture pro | Epic Shift",
     "Les articles d'Emeline Picoux (Epic Shift) : bilan de compétences, perte de sens au travail, indécision, reconversion, posture d'entrepreneur·e.",
     blog, breadcrumb=[("Blog", "blog/index.html")])


# ======================= INTERVIEW (article de blog) =======================
if IV.get("url") and IV.get("slug"):
    pts = "".join(f"<li>{p}</li>" for p in IV.get("points", []))
    iv_body = f'''<section class="hero">{ARC_BD}<div class="wrap"><div><p class="fil"><a href="{{r}}index.html">Accueil</a> › <a href="{{r}}blog/index.html">Blog</a></p>
<span class="script surligne">Invitée</span><br><h1 style="font-size:clamp(2.2rem,5vw,3.6rem)">{IV["titre"]}</h1></div></div></section>
<section><div class="wrap article">
<p class="meta">Interview d'<a href="{{r}}a-propos.html">{NOM}</a> dans le podcast <strong>{IV["podcast"]}</strong>{(" animé par " + IV["animatrice"]) if IV.get("animatrice") else ""}{(" · " + IV["date_fr"]) if IV.get("date_fr") else ""}</p>
<p class="lead">{IV.get("chapo", "")}</p>
<h2>Ce dont on a parlé</h2><ul class="liste">{pts}</ul>
<div class="encart"><p><strong>Écouter ou regarder l'épisode {("n°" + IV["numero"] + " ") if IV.get("numero") else ""}en entier{(" (" + IV["duree"] + ")") if IV.get("duree") else ""} :</strong><br><a{ext(IV["url"])}>Sur ta plateforme de podcast</a>{(" · <a" + ext(IV["video_url"]) + ">En vidéo sur YouTube</a>") if IV.get("video_url") else ""}{(" · <a" + ext(IV["site_url"]) + ">Sur le site de Libertés en vrai</a>") if IV.get("site_url") else ""}</p></div>
<h2>Ce que ça dit de ma façon d'accompagner</h2>
<p>Si je parle de réussite héritée, c'est parce que je la retrouve chez beaucoup de personnes que j'accompagne : des parcours qui cochent toutes les cases, et une question restée sans réponse. Le <a href="{{r}}bilan-de-competences.html">bilan de compétences</a> sert précisément à ça : retrouver ta propre définition, à ton rythme. Et quand on est « trop » quelque chose, je suis plutôt du genre à t'aider à en faire une force.</p>
<p>Envie d'aller plus loin ? Retrouve <a href="{{r}}podcast.html">mon podcast Epic Shift</a>, ou réserve un appel découverte offert.</p>
</div></section>''' + CTA
    iv_schema = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": IV["titre"], "datePublished": IV.get("date") or TODAY,
                 "author": {"@id": PERSON_ID, "@type": "Person", "name": NOM}, "publisher": {"@id": ORG_ID}, "inLanguage": "fr",
                 "about": {"@type": "PodcastEpisode", "name": IV["titre"], "url": IV["url"], "partOfSeries": {"@type": "PodcastSeries", "name": IV["podcast"]}},
                 "mainEntityOfPage": C["site_url"] + f"/blog/{IV['slug']}.html"}
    page(f"blog/{IV['slug']}.html", f"{IV['titre']} : Emeline Picoux invitée de {IV['podcast']} | Epic Shift",
         f"Emeline Picoux (Epic Shift) est l'invitée du podcast {IV['podcast']} : {IV['titre']}.", iv_body, schemas=[iv_schema],
         breadcrumb=[("Blog", "blog/index.html"), (IV["titre"], f"blog/{IV['slug']}.html")], og_type="article")
    cards = f'<article class="carte"><span class="label">Interview</span><h3><a href="{{r}}blog/{IV["slug"]}.html" style="text-decoration:none">{IV["titre"]}</a></h3><p>Invitée du podcast {IV["podcast"]}.</p><a href="{{r}}blog/{IV["slug"]}.html">Lire le résumé →</a></article>' + cards
    blog = hero("Le blog Epic Shift", "Reconversion, bilan de compétences, décision, posture : des articles concrets, tirés du podcast, pour avancer pas à pas.", fil=["Blog"], cta="") + f'''
<section><div class="wrap"><div class="grid3">{cards}</div></div></section>''' + CTA
    SITEMAP.remove(C["site_url"] + "/blog/index.html")
    page("blog/index.html", "Blog reconversion, bilan de compétences & posture pro | Epic Shift",
         "Les articles d'Emeline Picoux (Epic Shift) : bilan de compétences, perte de sens au travail, indécision, reconversion, posture d'entrepreneur·e.",
         blog, breadcrumb=[("Blog", "blog/index.html")])

# ======================= ÉVÉNEMENT : CAP OU PAS CAP ? =======================
cap_btn = (f'<a class="btn"{ext(C["cap_url"])}>Réserver ma place</a>' if C.get("cap_url")
           else f'<a class="btn"{ext(C["instagram_url"])}>Écris « CAP » en commentaire sur Instagram</a>')
cap_interet = (f'<a class="btn ghost"{ext(C["cap_interet_url"])}>Pas encore décidé·e ? Je laisse mes coordonnées</a>' if C.get("cap_interet_url") else "")
cap_note = "" if C.get("cap_url") else '<p style="font-size:.9rem;color:var(--gris);margin-top:10px">Le lien d\'inscription arrive très vite. En attendant, écris « CAP » en commentaire de la publication et on t\'envoie le programme.</p>'
PHASES = [("La boussole", "Découvrir comment tu décides vraiment, par ta tête et par ton corps, avec le human design comme grille de lecture."),
          ("Le billet", "Écrire ton pourquoi, ce qui te fait te lever le matin, et vérifier qu'il sonne juste."),
          ("La destination", "Ta vision et tes priorités, à la lumière de ton année 2027, avec ta fiche de lecture personnalisée."),
          ("La valise", "Ce que tu emportes, ce que tu laisses sur le quai : repérer les peurs qui freinent, les apaiser avec l'EFT, et créer l'alter ego qui portera ta vision.")]
phases = "".join(f'<div class="niveau">{pastille(f"{i:02d}", COULEURS[(i-1)%3])}<div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(PHASES, 1))
CAP_EVENT = {"@context": "https://schema.org", "@type": "Event",
    "name": "Cap ou pas Cap ? Une journée pour faire le tri dans ton entreprise et fixer ton cap 2027",
    "startDate": "2027-02-12T09:30:00+01:00", "endDate": "2027-02-12T17:00:00+01:00",
    "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
    "location": {"@type": "Place", "name": "Cabinet de Tracy Donné", "address": {"@type": "PostalAddress", "addressLocality": "Vitry-en-Artois", "postalCode": "62490", "addressRegion": "Hauts-de-France", "addressCountry": "FR"}},
    "image": C["site_url"] + "/img/cap-ou-pas-cap.jpg", "inLanguage": "fr", "maximumAttendeeCapacity": 12,
    "description": "Journée immersive pour entrepreneurs, indépendants et porteurs de projet : faire le tri, écrire son pourquoi, fixer sa vision 2027 et passer à l'action. Co-animée par Emeline Picoux (Epic Shift) et Tracy Donné, kinésiologue. Matériel, supports et déjeuner inclus.",
    "organizer": [{"@id": ORG_ID}, {"@type": "Person", "name": "Tracy Donné", "url": "https://naturel-emoi.fr/"}],
    "performer": [{"@type": "Person", "name": NOM}, {"@type": "Person", "name": "Tracy Donné"}],
    "offers": [{"@type": "Offer", "name": "Tarif plein", "price": "150", "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": C.get("cap_url") or C["site_url"] + "/cap-ou-pas-cap.html", "validFrom": "2026-12-15"},
               {"@type": "Offer", "name": "Tarif réduit (en duo ou membre partenaire)", "price": "130", "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": C.get("cap_url") or C["site_url"] + "/cap-ou-pas-cap.html", "validFrom": "2026-12-15"}]}
cap = f'''<section class="hero">{ARC_BD}<div class="wrap grid2">
 <div><p class="fil"><a href="{{r}}index.html">Accueil</a> › <a href="{{r}}ateliers.html">Ateliers</a> › Cap ou pas Cap ?</p>
  {T("K1")}<span class="script surligne">Clarifier · Ancrer · Propulser</span><br>
  <h1>Cap ou pas Cap ?</h1>
  <p class="lead">Une journée pour faire le tri dans ton entreprise, fixer ton prochain cap et passer à l'action. <strong>Vendredi 12 février 2027, de 9 h 30 à 17 h, à Vitry-en-Artois (62)</strong>, à une vingtaine de minutes d'Arras.</p>
  <div class="ctas">{cap_btn}{cap_interet}</div>{cap_note}
 </div>
 <div class="photo r11"><img src="{{r}}img/cap-ou-pas-cap.jpg" alt="Save the date Cap ou pas Cap ? : vendredi 12 février 2027, 9 h 30 – 17 h, Vitry-en-Artois" width="900" height="900"></div>
</div></section>
<section class="creme2"><div class="wrap grid2" style="align-items:start">
 <div>{T("K2")}
  <h2>Pour toi si…</h2>
  <p>Tu as mille idées, une activité qui tourne ou qui démarre, et pourtant tu avances avec une valise trop lourde : les « il faut », les attentes des autres, les objectifs qui ne te ressemblent pas.</p>
  <ul class="liste">
   <li>Tu portes toutes les casquettes et tu manques de recul pour piloter.</li>
   <li>Tu décides seul·e, et parfois avec la voix des autres plutôt qu'avec la tienne.</li>
   <li>Tu ne sais plus très bien où tu vas, ni pourquoi tu fais tout ça.</li>
   <li>Tu es entrepreneur·e, indépendant·e, dirigeant·e d'une petite structure ou porteur·se de projet, en lancement, en développement ou à un tournant.</li>
  </ul>
  <p>Le temps d'une journée, on ouvre la valise. On garde ce qui te sert, on dépose le reste sur le quai, et tu repars avec ta destination 2027.</p>
 </div>
 <div class="carte">{T("K3")}
  <h3>En pratique</h3>
  <ul class="liste">
   <li><strong>Quand :</strong> vendredi 12 février 2027, 9 h 30 – 17 h</li>
   <li><strong>Où :</strong> Vitry-en-Artois (62), dans une maison-cabinet privatisée pour l'occasion</li>
   <li><strong>Format :</strong> 12 participant·es maximum, ateliers en petits groupes, temps d'échange</li>
   <li><strong>Tarif :</strong> 150 € TTC la journée</li>
   <li><strong>Tarif réduit :</strong> 130 € TTC par personne, si tu viens en duo ou si tu es membre d'un réseau partenaire</li>
   <li><strong>Inclus :</strong> matériel, supports et déjeuner partagé</li>
  </ul>
  <div class="ctas">{cap_btn}{cap_interet}</div>
  <p class="pont">Pour t'y préparer : le <a href="{{r}}ateliers.html#shift-du-mois">Shift du mois du mardi 9 février</a>, « Choisir », gratuit et en visio.</p>
 </div>
</div></section>
<section><div class="wrap">
 {T("K4")}<span class="script">Le voyage</span>
 <h2>Quatre étapes pour fixer ton cap 2027</h2>
 <div class="niveaux deux">{phases}</div>
 <div class="encart" style="margin-top:36px"><p><strong>Avant et après la journée : ton workbook.</strong> Il te permet de préparer le voyage en amont, puis de poursuivre chez toi, notamment avec l'inventaire de ton temps, de ton argent, de ton énergie et de tes vraies valeurs.</p></div>
</div></section>
<section class="creme2"><div class="wrap grid2">
 <div>{T("K5")}
  <h2>Tu repars avec</h2>
  <ul class="liste">
   <li>Ton workbook, rempli sur place et à poursuivre chez toi.</li>
   <li>Ta fiche de lecture personnalisée (human design et numérologie), à prendre comme des pistes, pas comme des verdicts.</li>
   <li>Ton alter ego et son ancrage, pour le réactiver seul·e.</li>
   <li>Un premier pas daté, à faire dans les 7 jours.</li>
  </ul>
  <p style="color:var(--gris)">Les outils proposent, c'est toi qui disposes.</p>
 </div>
 <div class="carte">{T("K6")}
  <span class="script surligne">Avec qui ?</span>
  <h3>Un duo RH × corps</h3>
  <p><strong>Emeline Picoux</strong> : manager d'équipe puis experte RH, master en marketing, elle accompagne les entrepreneurs à structurer leur activité (offres, revenus, organisation) en alignement avec leurs talents et leur énergie. <a href="{{r}}a-propos.html">Son parcours</a></p>
  <p style="margin:0"><strong>Tracy Donné</strong> : kinésiologue certifiée installée à Vitry-en-Artois et animatrice Brain Gym, elle accompagne au naturel par une approche psychocorporelle et remet le corps au cœur des décisions. <a href="https://naturel-emoi.fr/" target="_blank" rel="noopener">naturel-emoi.fr</a></p>
 </div>
</div></section>
''' + (f'''<section><div class="wrap"><div class="carte centre" style="max-width:820px;margin:0 auto">
<span class="script surligne">Cap ou pas Cap ?</span>
<h2>Une question sur la journée ?</h2>
<p class="lead" style="margin:0 auto 26px">Tu hésites, tu veux en savoir plus ou tu n'es pas disponible le 12 février mais tu veux être prévenu·e de la prochaine édition ?<br>Laisse-nous tes coordonnées : on te recontacte sous 48 h.</p>
<a class="btn"{ext(C["cap_interet_url"])}>Écris-nous</a>
</div></div></section>''' if C.get("cap_interet_url") else CTA)
page("cap-ou-pas-cap.html", "Cap ou pas Cap ? Journée entrepreneurs le 12 février 2027 à Vitry-en-Artois | Epic Shift",
     "Une journée pour faire le tri dans ton entreprise, fixer ton cap 2027 et passer à l'action. Vendredi 12 février 2027 à Vitry-en-Artois (62), avec Emeline Picoux et Tracy Donné. 150 €, déjeuner inclus.",
     cap, schemas=[CAP_EVENT], breadcrumb=[("Ateliers", "ateliers.html"), ("Cap ou pas Cap ?", "cap-ou-pas-cap.html")], og_type="website", og_image="og-cap-ou-pas-cap.jpg")

# ======================= PAGES PRINCIPALES =======================
liens = "".join(f'<li><a href="{{r}}blog/{a["slug"]}.html">{a["titre"]}</a></li>' for a in ARTICLES)
if IV.get("url") and IV.get("slug"):
    liens = f'<li><a href="{{r}}blog/{IV["slug"]}.html">Interview : {IV["titre"]}</a></li>' + liens
accueil = accueil.replace("{ARTICLES_LIENS}", liens)
page("index.html",
     "Bilan de compétences à distance finançable CPF & accompagnement d'entrepreneurs | Epic Shift",
     "Retrouve du souffle dans ta journée pro avec Emeline Picoux (Epic Shift) : bilan de compétences 100 % en visio finançable CPF, accompagnement d'entrepreneurs, ateliers gratuits. Carvin (62) et toute la France.",
     accueil, schemas=[PERSON, s_faq])
page("bilan-de-competences.html",
     "Bilan de compétences à distance finançable CPF – 15 h en visio | Epic Shift, Carvin",
     "Bilan de compétences 100 % en visio, finançable CPF, avec Emeline Picoux : 15 h en 9 étapes pour sortir du flou et décider, sans forcément tout quitter. Aussi pensé pour les entrepreneurs.",
     bilan, schemas=[SERVICE_BILAN, s_fb], breadcrumb=[("Bilan de compétences", "bilan-de-competences.html")])
page("accompagnement-entrepreneurs.html",
     "Accompagnement d'entrepreneurs & transitions pro : structure, prix, posture | Epic Shift",
     "Entrepreneur·e débordé·e ou salarié·e en transition ? Emeline Picoux t'accompagne en visio : structure, positionnement, prix, posture, repositionnement. Coaching 120 €/h, cadrage sur devis.",
     entrep, schemas=[SERVICE_E, s_fe], breadcrumb=[("Accompagnement d'entrepreneurs", "accompagnement-entrepreneurs.html")])
page("ateliers.html",
     "Ateliers entrepreneurs en visio et en présentiel | Epic Shift",
     "Le Shift du mois (gratuit, en visio), le Shift Lab pour mettre en pratique (99 €) et la journée Cap ou pas Cap ? en présentiel, avec Emeline Picoux.",
     ateliers, schemas=EVENTS + [SHIFT_LAB_EVENT], breadcrumb=[("Ateliers", "ateliers.html")])
page("a-propos.html", "Emeline Picoux, fondatrice d'Epic Shift | Bilan de compétences et mentorat",
     "Qui est Emeline Picoux ? Plus de 10 ans de management et RH, passée elle-même par un bilan de compétences, consultante en bilan de compétences, mentore d'entrepreneurs et accompagnante Human Design. Entrepreneure associée de CoopConnexion.",
     about, schemas=[PERSON], breadcrumb=[("Qui suis-je", "a-propos.html")], og_type="profile")
page("podcast.html", "Podcast Epic Shift : reconversion, bilan de compétences, équilibre pro | Emeline Picoux",
     "Le podcast Epic Shift d'Emeline Picoux : chaque jeudi, un épisode court sur la reconversion, la perte de sens, la décision et les limites. Sur Spotify et Apple Podcasts.",
     podcast, schemas=pod_schemas, breadcrumb=[("Podcast", "podcast.html")])
page("faq.html", "FAQ bilan de compétences CPF, visio & accompagnement | Epic Shift",
     "Durée, CPF, visio, confidentialité, bilan pour entrepreneurs, tarifs, ateliers, Human Design : les réponses d'Emeline Picoux (Epic Shift, Carvin).",
     faqp, schemas=[s_all], breadcrumb=[("FAQ", "faq.html")])
page("contact.html", "Contact & appel découverte offert | Epic Shift – Emeline Picoux, Carvin",
     "Réserve ton appel découverte de 30 minutes, offert, avec Emeline Picoux (Epic Shift) : bilan de compétences à distance finançable CPF, accompagnement d'entrepreneurs, ateliers.",
     contact, breadcrumb=[("Contact", "contact.html")])
page("mentions-legales.html", "Mentions légales & confidentialité | Epic Shift",
     "Mentions légales, informations sur la coopérative CoopConnexion et politique de confidentialité du site Epic Shift (Emeline Picoux).", ml)

# ======================= PAGE LOCALE : BILAN À CARVIN ET DANS LE BASSIN MINIER =======================
AGGLO = ["Carvin", "Hénin-Beaumont", "Courrières", "Oignies", "Libercourt", "Montigny-en-Gohelle", "Rouvroy",
         "Drocourt", "Dourges", "Noyelles-Godault", "Évin-Malmaison", "Courcelles-lès-Lens", "Leforest", "Bois-Bernard"]
ALENTOURS = ["Lens", "Liévin", "Douai", "Arras", "Béthune", "Seclin", "Lille"]
FAQ_LOCAL = [
    ("J'habite à Carvin ou dans le bassin minier : faut-il me déplacer pour le bilan ?",
     "Non. Toutes les séances du bilan se font en visio : tu restes chez toi, sans trajet sur l'A1 ni temps perdu dans les bouchons. C'est le même accompagnement, avec une consultante qui vit et travaille à Carvin."),
    ("Je travaille à Lens, Douai, Arras ou Lille : est-ce que c'est possible ?",
     "Oui. Comme tout se passe en visio, peu importe où tu habites ou travailles : Carvin, Hénin-Beaumont, Lens, Douai, Arras, Lille… ou ailleurs en France."),
    ("Mon agence France Travail peut-elle financer mon bilan de compétences ?",
     "Si tu es demandeur·se d'emploi, parles-en à ton conseiller : un financement par France Travail peut être étudié selon ta situation. À Carvin, l'agence France Travail se trouve 189 avenue de la République ; elle accueille les habitants de Carvin, Courrières, Libercourt et Oignies. On regarde aussi ensemble ta situation pendant l'appel découverte."),
    ("Quelle différence entre le conseil en évolution professionnelle (CEP) et le bilan de compétences ?",
     "Le CEP est un service public gratuit et confidentiel pour faire le point sur ta situation et t'orienter. Le bilan de compétences est un accompagnement plus approfondi, de 15 heures chez Epic Shift, pour explorer qui tu es, ce que tu sais faire et vérifier tes pistes sur le terrain. Les deux sont complémentaires : le CEP peut d'ailleurs t'aider à préparer ton projet et son financement."),
    ("Comment financer un bilan de compétences quand on habite autour de Carvin ?",
     "Les solutions sont les mêmes partout en France : ton CPF (le bilan Epic Shift est référencé sur Mon Compte Formation sous l'organisme CoopConnexion ; selon tes droits, un reste à charge peut s'appliquer), ton employeur ou son OPCO, France Travail si tu es demandeur·se d'emploi, certains FAF pour les indépendant·es, ou l'autofinancement. On fait le point ensemble pendant l'appel découverte."),
]
h_fl, s_fl = faq_block(FAQ_LOCAL)
SERVICE_LOCAL = {"@context": "https://schema.org", "@type": "Service",
    "name": "Bilan de compétences à Carvin et dans le bassin minier (100 % en visio)",
    "serviceType": "Bilan de compétences", "provider": {"@id": ORG_ID},
    "areaServed": [{"@type": "City", "name": v} for v in AGGLO + ALENTOURS] + [{"@type": "AdministrativeArea", "name": "Pas-de-Calais"}],
    "description": "Bilan de compétences de 15 heures, 100 % en visio, avec une consultante basée à Carvin, pour les habitants et salariés de l'agglomération d'Hénin-Carvin et du bassin minier. Finançable par le CPF, l'employeur, France Travail ou en autofinancement.",
    "url": C["site_url"] + "/bilan-de-competences-carvin.html"}
puces = lambda villes: '<ul class="inventaire">' + "".join(f"<li>{v}</li>" for v in villes) + "</ul>"
local = hero("Bilan de compétences à Carvin et dans le bassin minier",
             "Tu vis ou travailles à Carvin, Hénin-Beaumont, Courrières, Oignies, Libercourt, Lens ou Douai ? Je t'accompagne pour faire le point sur ta vie pro, avec un bilan de compétences de 15 heures, 100 % en visio, finançable par le CPF. Une consultante d'ici, sans trajet.",
             fil=['<a href="{r}bilan-de-competences.html">Bilan de compétences</a>', "Carvin et bassin minier"],
             script="Près de chez toi", code="L1", photo="PH1") + f'''
<section class="creme2"><div class="wrap grid2" style="align-items:start">
 <div>{T("L2")}
  <h2>Une consultante d'ici, en visio</h2>
  <p>Je m'appelle Emeline Picoux, je vis et je travaille à Carvin. J'ai lancé Epic Shift en septembre 2026, au sein de la coopérative CoopConnexion, après plus de dix ans dans les ressources humaines et le management.</p>
  <p>J'ai choisi de mener tous mes bilans en visio. Pour toi, ça veut dire :</p>
  <ul class="liste">
   <li><strong>Pas de trajet</strong> : pas d'A1 aux heures de pointe, pas de parking à chercher. Tu te connectes depuis chez toi.</li>
   <li><strong>Un vrai rendez-vous avec toi-même</strong>, dans un endroit où tu te sens bien, avec ton café ou ton thé.</li>
   <li><strong>Le même accompagnement</strong> qu'en face à face : écoute, exercices, tests, enquêtes sur le terrain et synthèse écrite.</li>
  </ul>
 </div>
 <div class="carte">{T("L3")}
  <h3>Le bilan Epic Shift en bref</h3>
  <ul class="liste">
   <li><strong>Durée :</strong> 15 heures, en 9 étapes</li>
   <li><strong>Format :</strong> 100 % en visio</li>
   <li><strong>Financement :</strong> CPF, employeur ou OPCO, France Travail, certains FAF, ou autofinancement</li>
   <li><strong>À la fin :</strong> ta synthèse écrite et tous tes travaux, confidentiels</li>
   <li><strong>Après :</strong> un point de suivi 6 mois plus tard</li>
  </ul>
  <p style="font-size:.9rem;color:var(--gris)">Bilan réalisé au sein de CoopConnexion, organisme certifié Qualiopi au titre des bilans de compétences.</p>
  <a class="btn ghost" href="{{r}}bilan-de-competences.html#niveaux">Découvrir les 9 niveaux du bilan</a>
 </div>
</div></section>
<section><div class="wrap">
 {T("L4")}<span class="script">Mon territoire</span>
 <h2>J'accompagne les habitants de l'agglo d'Hénin-Carvin…</h2>
 {puces(AGGLO)}
 <h3 style="margin-top:28px">… et de tout le bassin minier et ses alentours</h3>
 {puces(ALENTOURS)}
 <p>Et comme tout se passe en visio, je t'accompagne aussi si tu as déménagé loin du Pas-de-Calais.</p>
</div></section>
<section class="creme2"><div class="wrap grid2" style="align-items:start">
 <div>{T("L5")}
  <h2>Les relais utiles autour de toi</h2>
  <p>Le bilan de compétences n'est pas le seul appui possible. Selon ta situation, d'autres relais, gratuits, peuvent t'aider à y voir clair ou à financer ton projet :</p>
  <ul class="liste">
   <li><strong>Le conseil en évolution professionnelle (CEP)</strong> : un service public gratuit et confidentiel pour faire le point et t'orienter. Pour les salariés du privé et les indépendants, tu trouves ton conseiller sur <a href="https://www.mon-cep.org/" target="_blank" rel="noopener">mon-cep.org</a>.</li>
   <li><strong>France Travail</strong>, si tu es demandeur·se d'emploi. À Carvin, l'agence se trouve 189 avenue de la République et accueille les habitants de Carvin, Courrières, Libercourt et Oignies.</li>
   <li><strong>L'Apec</strong> si tu es cadre, <strong>la Mission locale</strong> si tu as moins de 26 ans, <strong>Cap emploi</strong> si tu es en situation de handicap.</li>
  </ul>
 </div>
 <div class="encart" style="margin-top:0">{T("L6")}
  <p><strong>CEP ou bilan de compétences ?</strong></p>
  <p>Les deux se complètent. Le CEP t'oriente et t'aide à monter ton projet. Le bilan va plus loin : 15 heures pour explorer qui tu es, ce que tu sais faire, ce qui compte pour toi, et vérifier tes pistes sur le terrain avant de décider.</p>
  <p>Tu hésites ? On en parle pendant l'appel découverte : si un autre relais est plus adapté à ta situation, je te le dirai.</p>
 </div>
</div></section>
<section><div class="wrap">
 {T("L7")}<h2>Tes questions</h2>
 {h_fl}
</div></section>
''' + CTA
page("bilan-de-competences-carvin.html",
     "Bilan de compétences à Carvin, Hénin-Beaumont, Lens, Douai – en visio | Epic Shift",
     "Bilan de compétences avec une consultante basée à Carvin : 15 h 100 % en visio, finançable CPF, pour les habitants de l'agglo d'Hénin-Carvin, Lens, Douai et du bassin minier.",
     local, schemas=[SERVICE_LOCAL, s_fl],
     breadcrumb=[("Bilan de compétences", "bilan-de-competences.html"), ("Carvin et bassin minier", "bilan-de-competences-carvin.html")])

# ======================= MERCI SHIFT LAB (après paiement Stripe, hors menu, non indexée) =======================
page("merci-shift-lab.html", "Ta place est réservée ! | Shift Lab – Epic Shift", "Confirmation de ta réservation au Shift Lab de janvier.",
     '''<section><div class="wrap" style="text-align:center;max-width:720px">''' + T("M1") + '''
<img src="{r}img/shift-lab.png" alt="Logo Shift Lab" width="400" height="400" style="width:150px;height:auto;border-radius:50%;margin:0 auto 18px">
<h1>Ta place est réservée !</h1>
<p class="lead" style="margin:0 auto 14px">Merci pour ta confiance. Tu recevras le lien de visio sous 24 h, puis ta facture, par e-mail.</p>
<p class="lead" style="margin:0 auto 14px"><strong>Rendez-vous lundi 18&nbsp;janvier à 9&nbsp;h&nbsp;30.</strong></p>
<p class="script" style="font-size:2rem;margin:6px 0 26px">Emeline</p>
<a class="btn" href="{r}index.html">Retour à l'accueil</a>
<p style="margin:34px auto 12px;max-width:560px">En attendant, tu peux t'inscrire au prochain Shift du mois, gratuit et en visio.</p>
<a class="btn ghost" href="''' + inscription() + '''">Je m'inscris au prochain shift</a></div></section>''', noindex=True, url_propre="merci-shift-lab")
SITEMAP.remove(C["site_url"] + "/merci-shift-lab")

# ======================= 404 / sitemap / robots / llms =======================
page("404.html", "Page introuvable | Epic Shift", "Cette page n'existe pas ou plus.",
     '''<section><div class="wrap" style="text-align:center"><span class="script surligne">Oups, mauvais chemin…</span><h1>Game over ? Pas du tout.</h1>
<p class="lead" style="margin:0 auto 24px">Cette page n'existe pas, mais ton chemin continue.</p><a class="btn" href="{r}index.html">Retour à l'accueil</a></div></section>''')
SITEMAP.remove(C["site_url"] + "/404.html")
SITEMAP[:] = list(dict.fromkeys(SITEMAP))

with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in SITEMAP:
        f.write(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {C['site_url']}/sitemap.xml\n")
host = C["site_url"].replace("https://", "").replace("http://", "")
with open(os.path.join(OUT, "CNAME"), "w") as f:
    f.write(host + "\n")
with open(os.path.join(OUT, ".nojekyll"), "w") as f:
    f.write("")
llms = f"""# Epic Shift

> Epic Shift est l'agence d'accompagnement professionnel d'Emeline Picoux, basée à Carvin (62220, Pas-de-Calais, Hauts-de-France), créée le 1er septembre 2026. Emeline Picoux est entrepreneure associée de la coopérative CoopConnexion (Lens). Fil rouge : retrouver du souffle dans sa journée pro. Offres : bilan de compétences de 15 heures, 100 % en visio, finançable par le CPF, l'employeur ou l'OPCO, France Travail ou en autofinancement ; accompagnement d'entrepreneurs et des transitions professionnelles (coaching individuel 120 €/h, cadrage sur devis) ; ateliers gratuits en visio « Le shift du mois », prolongés par le Shift Lab (2 ateliers payants en visio, en petit groupe de 8 personnes maximum, 99 € TTC) ; journée entrepreneurs « Cap ou pas Cap ? » en présentiel. Emeline Picoux a plus de 10 ans d'expérience en management et RH (management en grande distribution, recrutement, RH et SIRH) et a elle-même réalisé un bilan de compétences en 2025-2026 et anime le podcast Epic Shift. Premier contact : appel découverte de 30 minutes, offert.

## Pages principales
- [Bilan de compétences à distance]({C['site_url']}/bilan-de-competences.html) : 15 h en visio, 9 étapes, synthèse écrite confidentielle, suivi à 6 mois.
- [Accompagnement d'entrepreneurs]({C['site_url']}/accompagnement-entrepreneurs.html) : organisation, process, positionnement, mindset, posture.
- [Ateliers « Le shift du mois »]({C['site_url']}/ateliers.html) : ateliers gratuits d'une heure en visio, un mardi par mois.
- [Shift Lab]({C['site_url']}/ateliers.html#shift-lab) : 2 ateliers payants en visio, en petit groupe (8 personnes maximum), pour mettre en pratique la thématique du Shift du mois. Janvier 2027 : « Ton prix, chiffré et assumé », lundis 18 et 25 janvier, 9 h 30 – 10 h 30, 99 € TTC.
- [Qui est Emeline Picoux]({C['site_url']}/a-propos.html) : plus de 10 ans de management et RH (grande distribution, recrutement, SIRH), son propre bilan de compétences, Human Design.
- [Podcast Epic Shift]({C['site_url']}/podcast.html) : reconversion, bilan, équilibre pro, depuis mars 2026.
- [FAQ]({C['site_url']}/faq.html)
- [Contact]({C['site_url']}/contact.html) : {C['email']}

## Articles
""" + "".join(f"- [{a['titre']}]({C['site_url']}/blog/{a['slug']}.html)\n" for a in ARTICLES)
with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
    f.write(llms)
print("OK", len(SITEMAP), "pages")
