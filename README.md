# fawnmoreau.fr

Site de Fawn Moreau, peintre horlogère à Paris. Site statique (HTML/CSS/JS), déployé avec GitHub Pages sur fawnmoreau.fr.

## Deux pages
- **Accueil** (`index.html`), volontairement court : accueil · Créations (les 7 œuvres en mosaïque, lien vers Les Quatre Saisons) · Collaborations (Montblanc, Panerai, offres, presse) · Acquérir / Sur mesure (étapes et tarifs) · À propos · Contact.
- **Galerie** (`oeuvres.html`), pour les curieux : la collection détaillée avec les textes de Fawn · Les Quatre Saisons · D'autres univers · Carnet.

Les montres de maisons existantes sont montrées mais jamais mises en avant : pas de nom de marque dans les légendes (seules les vraies collaborations, Montblanc et Panerai, sont nommées).

## Modifier les pages
Les deux pages sont générées par `python3 outils/pages.py`, à partir de `outils/collection.py` (titres et textes du portfolio « Mon univers horloger »). On peut aussi modifier `index.html` et `oeuvres.html` à la main : chaque création est un bouton `.tile` avec `data-file` (nom de l'image) et `data-cap` (légende de la visionneuse), lu par `app.js`.

## Ajouter une image
1. Déposer l'image en `.jpg` dans `images/` (nom en minuscules, sans accent ni espace ; jusqu'à 1600 px de large pour une création).
2. Lancer `python3 outils/images.py` : versions téléphone (`images/m/`), WebP (`images/w/`) et, au-delà de 1000 px, une version `-hd` pour les écrans haute définition. Il faut Pillow (`pip install pillow`).
3. Pour la galerie, ajouter une ligne dans `app.js` : listes `OEUVRES` (D'autres univers), `SAISONS` ou `CARNET`, au format `["oeuvre-ma-montre", "Légende"]`.

Cliquer sur une image ouvre la visionneuse, qui reste dans sa série.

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
- Légendes définitives des œuvres de « D'autres univers » et du carnet (celles de la collection viennent du portfolio de Fawn)
- Disponibilité et prix de vente des 7 œuvres de la Collection
