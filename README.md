# fawnmoreau.fr

Site de Fawn Moreau, peintre horlogère à Paris. Site statique (HTML/CSS/JS), déployé avec GitHub Pages sur fawnmoreau.fr.

## Parties de la page
Accueil · Collection (les 7 œuvres titrées du portfolio « Mon univers horloger » de Fawn) · Les Quatre Saisons · D'autres univers · Sur mesure (commandes spéciales) · Collaborations · Carnet · À propos · Contact.

## Ajouter une œuvre à la Collection
1. Déposer le scan en `.jpg` dans `images/` (`oeuvre-mon-titre.jpg`, jusqu'à 1600 px de large).
2. Lancer `python3 outils/images.py` : versions téléphone (`images/m/`), WebP (`images/w/`) et, si l'image dépasse 1000 px, une version `-hd` pour les écrans haute définition. Il faut Pillow (`pip install pillow`).
3. Copier un bloc `<article class="piece">` dans `index.html` et changer l'identifiant, `data-file`, `data-title`, `data-i` (sa position, à partir de 0), le texte, l'image et ses dimensions. Ajouter aussi son titre dans la liste `piece-index` et dans les données structurées en tête de page. La visionneuse lit les œuvres directement dans la page.

## Ajouter une image aux autres listes
Déposer l'image (1000 px de large), lancer `outils/images.py`, puis ajouter une ligne dans `app.js` : listes `OEUVRES` (D'autres univers), `SAISONS` ou `CARNET`, au format `["oeuvre-ma-montre", "Légende"]`.

Cliquer sur une image ouvre la visionneuse, qui reste dans sa collection.

## Mouvement
Les règles sont en tête de `motion.js`. En bref : une seule vraie entrée (l'accueil), chaque section apparaît d'un seul geste, et seules quatre séries d'images ont leur propre mouvement (Collection, Saisons, portrait, atelier). Tout est coupé si l'appareil demande moins d'animations.

## Partage et référencement
- `og.jpg` (1200 × 630) : l'image affichée quand on partage le lien (Planet pulse et Spring time).
- Couleur taupe `--taupe` reprise des planches de Fawn.
- `robots.txt`, `sitemap.xml`, données structurées dans `index.html`.
- `404.html` : page affichée pour une adresse qui n'existe pas.

## Polices
Instrument Serif (titres) et Geist (texte), hébergées dans `fonts/` et déclarées en tête de `style.css` (pas d'appel à Google Fonts).

## À compléter
- Mentions légales : statut, SIRET, adresse, e-mail (obligatoires pour une activité professionnelle)
- Une adresse e-mail de contact, en plus d'Instagram
- Légendes définitives des œuvres de « D'autres univers » (celles de la Collection viennent du portfolio de Fawn)
- Disponibilité et prix de vente des 7 œuvres de la Collection
