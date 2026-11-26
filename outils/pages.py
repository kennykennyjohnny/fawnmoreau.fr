"""Génère index.html (accueil court) et oeuvres.html (galerie) à partir des données de outils/collection.py.

Usage : python3 outils/pages.py   (réécrit les deux pages)
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collection import PIECES

SITE = Path(__file__).resolve().parent.parent
BY = {p[0]: p for p in PIECES}
N = len(PIECES)
IG = "https://www.instagram.com/fawnmoreau/"
NEWTAB = '<span class="sr-only"> (s\'ouvre dans un nouvel onglet)</span>'


def pic(file, sizes, alt, widths=(400, 640, 1000), lazy=True, hd=None, wh=None, cls=""):
    src = ", ".join(f"images/w/{file}-{w}.webp {w}w" for w in widths)
    if hd:
        src += f", images/w/{file}-hd.webp {hd}w"
    dims = f' width="{wh[0]}" height="{wh[1]}"' if wh else ""
    load = ' loading="lazy"' if lazy else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<picture{c}><source type="image/webp" srcset="{src}" sizes="{sizes}">'
            f'<img src="images/m/{file}.jpg" alt="{alt}"{dims}{load} decoding="async"></picture>')


def head(title, desc, url, og_alt, ld, extra=""):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Fawn Moreau">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://fawnmoreau.fr/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_alt}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#0f1115">
<link rel="preload" href="fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/instrument-serif-latin-400-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/geist-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
{extra}<link rel="stylesheet" href="style.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
</head>'''


def header(links, cta_href, home=True):
    nav = "\n".join(f'    <a href="{h}">{t}</a>' for h, t in links)
    logo = '<a href="./" class="logo" id="logo">Fawn Moreau</a>' if home else '<a href="./" class="logo">Fawn Moreau</a>'
    return f'''<a class="skip" href="#contenu">Aller au contenu</a>

<header class="top{'' if home else ' solid'}" id="top">
  <span class="progress" id="progress" aria-hidden="true"></span>
  {logo}
  <nav class="menu" id="menu" aria-label="Menu principal">
{nav}
    <a href="{IG}" target="_blank" rel="noopener" class="menu-ig">Instagram{NEWTAB}</a>
  </nav>
  <a href="{cta_href}" class="top-cta">Commander</a>
  <button class="burger" id="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
</header>'''


FOOT = f'''<footer class="foot">
  <p class="logo">Fawn Moreau</p>
  <p>Peintre horlogère · Paris</p>
  <p><a href="{IG}" target="_blank" rel="noopener">Instagram{NEWTAB}</a><span class="sep" aria-hidden="true"></span><a href="oeuvres.html">Galerie</a><span class="sep" aria-hidden="true"></span><a href="mentions-legales.html">Mentions légales</a></p>
  <p class="small">© <span id="year"></span> Fawn Moreau. Œuvres protégées, reproduction interdite.<br>Les marques et modèles horlogers représentés appartiennent à leurs maisons respectives.</p>
</footer>

<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Visionneuse d'images" hidden>
  <div class="lb-bar">
    <p class="lb-count" id="lbCount"></p>
    <button class="lb-close" id="lbClose"><span>Fermer</span><i aria-hidden="true"></i></button>
  </div>
  <figure class="lb-stage" id="lbStage">
    <img id="lbImg" alt="">
    <figcaption id="lbCap" aria-live="polite"></figcaption>
  </figure>
  <div class="lb-nav">
    <button class="lb-prev" id="lbPrev" aria-label="Image précédente"><i aria-hidden="true"></i></button>
    <button class="lb-next" id="lbNext" aria-label="Image suivante"><i aria-hidden="true"></i></button>
  </div>
</div>

<div class="cursor" id="cursor" aria-hidden="true"><span>Voir</span></div>

<script src="app.js"></script>
<script src="motion.js"></script>
</body>
</html>
'''

PERSON = {"@type": "Person", "@id": "https://fawnmoreau.fr/#fawn", "name": "Fawn Moreau", "jobTitle": "Peintre horlogère",
          "url": "https://fawnmoreau.fr/", "image": "https://fawnmoreau.fr/images/m/portrait-dessin.jpg",
          "address": {"@type": "PostalAddress", "addressLocality": "Paris", "addressCountry": "FR"},
          "sameAs": [IG]}
ARTWORKS = [{"@type": "VisualArtwork", "name": t, "url": f"https://fawnmoreau.fr/oeuvres.html#{s}",
             "image": f"https://fawnmoreau.fr/images/oeuvre-{s}.jpg", "description": d, "artform": "Peinture",
             "artMedium": "Acrylique", "artworkSurface": "Papier",
             "width": {"@type": "Distance", "name": "42 cm"}, "height": {"@type": "Distance", "name": "59,4 cm"},
             "creator": {"@id": "https://fawnmoreau.fr/#fawn"}} for s, t, w, h, a, d in PIECES]


def tile(coll, slug, sizes, lazy=True):
    s, t, w, h, alt, d = BY[slug]
    f = f"oeuvre-{s}"
    return (f'<button type="button" class="tile" data-c="{coll}" data-file="{f}" data-cap="{t} · acrylique, A2" data-hd="1" aria-label="Agrandir : {t}">'
            f'{pic(f, sizes, f"{t} : {alt}", hd=w, wh=(w, h), lazy=lazy)}</button>')


# ---------------------------------------------------------------- ACCUEIL
MOSAIC_ORDER = ["dream-veil", "planet-pulse", "funky-time", "eternal-coil", "sprint-timer", "brown-bloom", "spring-time"]
mosaic = []
for i, slug in enumerate(MOSAIC_ORDER):
    sizes = "(max-width:900px) 64vw, 40vw" if i == 0 else "(max-width:900px) 64vw, 20vw"
    mosaic.append(f'''        <figure>
          {tile("creations", slug, sizes)}
          <figcaption><a href="oeuvres.html#{slug}">{BY[slug][1]}</a></figcaption>
        </figure>''')

seasons_thumbs = "".join(
    f'<img src="images/w/saison-{n}-400.webp" alt="" width="400" height="711" loading="lazy" decoding="async">'
    for n in ["printemps", "ete", "automne", "hiver"])

index = head(
    "Fawn Moreau · Peintre horlogère, créations et commandes sur mesure, Paris",
    "Je crée mon univers horloger : des montres imaginées et peintes à la main. Créations originales, collaborations avec les maisons et commandes sur mesure, à Paris.",
    "https://fawnmoreau.fr/", "Deux peintures de montres de Fawn Moreau : Planet pulse et Spring time",
    {"@context": "https://schema.org", "@graph": [PERSON]},
    extra='<link rel="preload" as="image" type="image/webp" imagesrcset="images/w/atelier-terre-640.webp 640w, images/w/atelier-terre-1000.webp 1000w" imagesizes="(max-width:900px) 125vw, 45vw" fetchpriority="high">\n')
index += "\n<body>\n" + header(
    [("#creations", "Créations"), ("#collaborations", "Collaborations"), ("#commander", "Sur mesure"),
     ("#apropos", "À propos"), ("oeuvres.html", "Galerie")], "#contact") + f'''

<main id="contenu">

  <!-- ACCUEIL -->
  <section class="hero">
    <picture class="hero-img"><source type="image/webp" srcset="images/w/atelier-terre-400.webp 400w, images/w/atelier-terre-640.webp 640w, images/w/atelier-terre-1000.webp 1000w" sizes="(max-width:900px) 125vw, 45vw"><img src="images/atelier-terre.jpg" alt="Fawn Moreau en train de peindre Planet pulse dans son atelier" fetchpriority="high" decoding="async"></picture>
    <div class="hero-txt">
      <p class="kicker">Peintre horlogère · Paris <span class="clock" aria-hidden="true"><svg viewBox="0 0 20 20"><circle cx="10" cy="10" r="8.6"/><line class="ch" x1="10" y1="10" x2="10" y2="5.6"/><line class="cm" x1="10" y1="10" x2="10" y2="3.4"/><line class="cs" x1="10" y1="12" x2="10" y2="2.6"/><circle class="cc" cx="10" cy="10" r="1"/></svg><span id="clockTxt"></span></span></p>
      <h1>Votre montre,<br><em>son univers.</em></h1>
      <p class="lead">Je crée mon univers horloger : des montres imaginées et peintes à la main, à l'acrylique ou à l'aquarelle. Et la vôtre, si vous me la confiez.</p>
      <div class="actions">
        <a href="#contact" class="btn">Commander une peinture</a>
        <a href="#creations" class="txt-link">Voir mes créations</a>
      </div>
    </div>
  </section>

  <!-- CREATIONS -->
  <section class="block" id="creations">
    <div class="intro split">
      <p class="kicker">Créations · pièces uniques</p>
      <h2>Là où le temps<br><em>devient art.</em></h2>
      <p>Des montres nées de mon imaginaire, peintes à l'acrylique au format A2. Chacune a sa propre énergie, son récit, son émotion.</p>
    </div>
    <div class="mosaic">
{chr(10).join(mosaic)}
    </div>
    <div class="creations-foot">
      <a class="teaser" href="oeuvres.html#saisons">
        <span class="teaser-pics" aria-hidden="true">{seasons_thumbs}</span>
        <span class="teaser-txt"><span class="kicker">Collection</span><span class="teaser-t">Les Quatre Saisons</span><span class="teaser-s">Exposée chez MMC, à Paris</span></span>
        <span class="arrow" aria-hidden="true"></span>
      </a>
      <div class="actions">
        <a href="#contact" class="btn">Acquérir une création</a>
        <a href="oeuvres.html" class="txt-link">Toute la galerie</a>
      </div>
    </div>
  </section>

  <div class="marquee" aria-hidden="true"><div class="track" id="track"></div></div>

  <!-- COLLABORATIONS -->
  <section class="block dark" id="collaborations">
    <div class="intro split">
      <p class="kicker">Collaborations</p>
      <h2>Peindre avec<br><em>les maisons.</em></h2>
      <p>J'ai peint en direct pour Montblanc et Panerai, dans leurs boutiques des Champs-Élysées. Je serais ravie de créer pour votre maison, votre boutique ou votre événement.</p>
    </div>
    <div class="refs">
      <figure class="ref">
        <div class="ref-img">{pic("event-montblanc", "(max-width:900px) 90vw, 46vw", "Fawn Moreau peint à l'aquarelle les montres des clients, boutique Montblanc des Champs-Élysées")}</div>
        <figcaption><span class="ref-name">Montblanc</span><span class="ref-what">Les montres des clients, peintes à l'aquarelle en direct en boutique.</span></figcaption>
      </figure>
      <figure class="ref">
        <div class="ref-img">{pic("event-panerai", "(max-width:900px) 90vw, 46vw", "Fawn Moreau peint des montres en direct pour les invités, boutique Panerai des Champs-Élysées")}</div>
        <figcaption><span class="ref-name">Panerai</span><span class="ref-what">Peinture en direct pour les invités de la boutique.</span></figcaption>
      </figure>
    </div>
    <div class="collab-foot">
      <ol class="offers">
        <li><span class="o-n">01</span><div><h3>Œuvres acryliques</h3><p>Des créations au format A2, à encadrer, existantes ou imaginées pour vous.</p></div></li>
        <li><span class="o-n">02</span><div><h3>Aquarelles vintage</h3><p>Des montres vintage au design libre de droits.</p></div></li>
        <li><span class="o-n">03</span><div><h3>Animations</h3><p>Je peins en direct pendant vos événements, à l'aquarelle.</p></div></li>
      </ol>
      <div class="press">
        <div class="press-img">{pic("presse-revue-des-montres", "120px", "Article de La Revue des Montres consacré à Fawn Moreau", widths=(400,))}</div>
        <p><span class="kicker">Presse</span>La Revue des Montres m'a consacré un portrait dans son numéro 280.</p>
      </div>
      <div class="actions"><a href="https://ig.me/m/fawnmoreau" target="_blank" rel="noopener" class="btn light">Proposer une collaboration{NEWTAB}</a></div>
    </div>
  </section>

  <!-- ACQUERIR / SUR MESURE -->
  <section class="block" id="commander">
    <div class="buy">
      <div class="buy-a intro">
        <p class="kicker">Acquérir</p>
        <h2>Une création<br><em>chez vous.</em></h2>
        <p>Mes créations sont des pièces uniques, peintes à la main et signées. Écrivez-moi pour connaître celles qui sont disponibles, ou pour réserver la prochaine.</p>
        <div class="actions"><a href="#contact" class="btn">Acquérir une création</a></div>
        <figure class="buy-img">{pic("portrait-automne", "300px", "Fawn Moreau présente une de ses créations, une montre parmi des branches", widths=(400, 640))}</figure>
      </div>
      <div class="buy-b intro" id="sur-mesure">
        <p class="kicker">Sur mesure</p>
        <h2>De votre poignet<br><em>à votre mur.</em></h2>
        <ol class="steps">
          <li><span class="n">01</span><p>Vous m'envoyez votre montre en photo, et ce qu'elle représente pour vous.</p></li>
          <li><span class="n">02</span><p>On choisit ensemble le format, la technique et l'univers.</p></li>
          <li><span class="n">03</span><p>Je la peins en une à deux semaines, après réception du paiement. L'envoi est compris.</p></li>
        </ol>
        <div class="formats">
          <div class="format"><p class="f-tech">Aquarelle</p><p class="f-name">A3 · fond blanc</p><p class="f-price">200 €</p></div>
          <div class="format"><p class="f-tech">Acrylique</p><p class="f-name">A3 · avec univers</p><p class="f-price">400 €</p></div>
          <div class="format"><p class="f-tech">Acrylique</p><p class="f-name">A2 · avec univers</p><p class="f-price">800 €</p></div>
        </div>
        <p class="note">Les montres commandées sont des designs de maisons existantes : je ne peux donc pas en faire la promotion à titre personnel.</p>
        <div class="actions"><a href="#contact" class="btn">Parler de ma montre</a></div>
      </div>
    </div>
  </section>

  <!-- A PROPOS -->
  <section class="block paper" id="apropos">
    <div class="about">
      <div class="about-pics">
        <figure class="about-img">{pic("portrait-dessin", "(max-width:900px) 70vw, 400px", "Portrait de Fawn Moreau en train de dessiner")}</figure>
        <figure class="about-img2">{pic("atelier-dream-veil", "(max-width:900px) 40vw, 220px", "Fawn Moreau peint Dream veil sur sa table d'atelier", widths=(400, 640))}</figure>
      </div>
      <div class="about-txt">
        <p class="kicker">À propos</p>
        <h2>Je m'appelle Fawn.</h2>
        <p>L'horlogerie m'anime depuis l'enfance. Je dessine des montres depuis mes 12 ans, et mon parcours m'a menée au cœur de l'univers horloger, entre Genève et Paris, toujours avec un carnet à portée de main.</p>
        <p>Ma démarche : regarder l'horlogerie autrement, et passer de la reproduction à la création. Je partage le processus et l'évolution de mes projets sur <a class="inline" href="{IG}" target="_blank" rel="noopener">Instagram{NEWTAB}</a>, pour inviter chacun dans cet univers où le temps devient art.</p>
      </div>
    </div>
  </section>

  <!-- CONTACT -->
  <section class="contact" id="contact">
    <figure class="contact-img">{pic("atelier-nuages", "(max-width:900px) 90vw, 440px", "")}</figure>
    <div class="contact-txt">
      <p class="kicker">Création · commande · collaboration</p>
      <h2>Parlons de<br><em>votre projet.</em></h2>
      <p>Pour acquérir une création, commander la peinture de votre montre ou proposer une collaboration, écrivez-moi directement sur Instagram.</p>
      <div class="actions">
        <a href="https://ig.me/m/fawnmoreau" target="_blank" rel="noopener" class="btn light">M'écrire sur Instagram{NEWTAB}</a>
        <a href="#commander" class="txt-link">Voir les formats et tarifs</a>
      </div>
    </div>
  </section>

</main>

''' + FOOT

# ---------------------------------------------------------------- GALERIE
pieces, idx = [], []
for i, (s, t, w, h, alt, d) in enumerate(PIECES):
    pieces.append(f'''      <article class="piece" id="{s}">
        <figure class="piece-img">
          {tile("pieces", s, "(max-width:900px) 84vw, min(34rem, 40vw)")}
        </figure>
        <div class="piece-txt">
          <p class="piece-n"><span>{i+1:02d}</span> / {N:02d}</p>
          <p class="kicker">Acrylique · format A2 · sur papier</p>
          <h2>{t}</h2>
          <p class="piece-desc">{d}</p>
          <a href="./#contact" class="txt-link">Acquérir ou commander dans cet esprit</a>
        </div>
      </article>''')
    idx.append(f'          <li><a href="#{s}"><span>{i+1:02d}</span>{t}</a></li>')

gal = head(
    "Galerie · Fawn Moreau, peintre horlogère",
    "Toutes les œuvres de Fawn Moreau : la collection de créations à l'acrylique, Les Quatre Saisons, d'autres univers et son carnet d'aquarelles.",
    "https://fawnmoreau.fr/oeuvres.html", "Deux peintures de montres de Fawn Moreau : Planet pulse et Spring time",
    {"@context": "https://schema.org", "@graph": [PERSON] + ARTWORKS})
gal += '\n<body class="page">\n' + header(
    [("#collection", "Collection"), ("#saisons", "Quatre Saisons"), ("#univers", "Autres univers"),
     ("#carnet", "Carnet"), ("./", "Accueil")], "./#contact", home=False) + f'''

<main id="contenu">

  <section class="block page-head" id="collection">
    <div class="coll-head">
      <div class="intro">
        <p class="kicker">Galerie · collection · {N} pièces uniques</p>
        <h1>Mon univers<br><em>horloger.</em></h1>
        <p>Mes œuvres naissent de mes inspirations et de mon imaginaire, chacune habitée par sa propre énergie, son récit, son émotion. À travers des pièces uniques, je cherche à révéler et sublimer la beauté de l'horlogerie, son héritage comme ses innovations.</p>
      </div>
      <nav class="piece-index" aria-label="Les œuvres de la collection">
        <ol>
{chr(10).join(idx)}
        </ol>
      </nav>
    </div>
    <div class="pieces">
{chr(10).join(pieces)}
    </div>
  </section>

  <section class="block paper" id="saisons">
    <div class="intro">
      <p class="kicker">Collection saisonnière</p>
      <h2>Les Quatre Saisons</h2>
      <p>Quatre montres, quatre saisons, exposées chez MMC à Paris. <a class="inline" href="#brown-bloom">Brown bloom</a> et <a class="inline" href="#spring-time">Spring time</a> appartiennent à la même famille de peintures saisonnières.</p>
    </div>
    <div class="seasons" id="seasons" role="list"></div>
  </section>

  <section class="block dark" id="univers">
    <div class="intro">
      <p class="kicker">Atelier</p>
      <h2>D'autres univers</h2>
      <p>Avant la collection, des montres que j'ai sorties de leur fonction pour les emmener ailleurs : un océan, un ciel d'or, un nuage rose.</p>
    </div>
    <div class="gallery" id="gallery" role="list"></div>
  </section>

  <section class="block paper" id="carnet">
    <div class="carnet-wrap">
      <div class="intro">
        <p class="kicker">Aquarelle</p>
        <h2>Mon carnet</h2>
        <p>Depuis toujours, j'esquisse dans mes carnets les montres qui m'inspirent, et j'y retrace à ma manière l'histoire du temps et de sa mécanique. Ce carnet n'est pas à vendre, mais c'est là que tout a commencé.</p>
      </div>
      <div class="strip" id="strip" role="list" aria-label="Pages du carnet, faire défiler"></div>
    </div>
  </section>

  <section class="contact contact-slim" id="contact">
    <div class="contact-txt">
      <p class="kicker">Une œuvre vous parle ?</p>
      <h2>Écrivez-moi.</h2>
      <p>Pour acquérir une création, commander la peinture de votre montre ou proposer une collaboration.</p>
      <div class="actions">
        <a href="https://ig.me/m/fawnmoreau" target="_blank" rel="noopener" class="btn light">M'écrire sur Instagram{NEWTAB}</a>
        <a href="./" class="txt-link">Retour à l'accueil</a>
      </div>
    </div>
  </section>

</main>

''' + FOOT

open(f"{SITE}/index.html", "w").write(index)
open(f"{SITE}/oeuvres.html", "w").write(gal)
print("ok", len(index), len(gal))
