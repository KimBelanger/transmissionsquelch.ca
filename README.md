# transmissionsquelch.ca

Site statique (HTML/CSS/JS) de Transmission Squelch, publié par GitHub Pages sur
https://transmissionsquelch.ca/ (domaine fixé par le fichier `CNAME`).

## Structure

- `index.html` (FR) et `en/index.html` (EN) : **générés**, ne pas éditer à la main.
- `_src/page.html` : gabarit commun ; `_src/build.py` : textes FR/EN, liste des marques, génération.
- `css/`, `js/`, `images/`, `brands/`, `ico/`, `webfonts/` : ressources.
- `privacy.html`, `terms.html`, `sitemap.xml`, `robots.txt`.

## Modifier le site

```bash
python3 _src/build.py      # → index.html, en/index.html
git commit -am "…" && git push   # GitHub Pages republie en ~1 min
```

`en/index.html` a `<base href="../">` : tout chemin relatif se résout à la racine.
`.nojekyll` : GitHub Pages sert les fichiers tels quels (sinon Jekyll masque tout fichier commençant par `_`, dont les logos `_*.png`). `_src/` est donc public aussi (gabarit, rien de secret).

## Langue

La page FR redirige vers `/en/` selon, dans l'ordre : `?lang=` (anciens liens), le choix mémorisé
par le lien FR/EN (`localStorage` `squelch-lang`), la langue du navigateur.

## Formulaire de contact

`js/functions.js` envoie le formulaire (POST x-www-form-urlencoded) à
`https://neuronex.ca/api/squelch/contact.cfm`, qui n'accepte que les origines du site.
Ajouter `?mode=devsolo` à l'URL de la page pour un envoi de test.
