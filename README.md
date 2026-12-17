# French AV · Point Vidéo & BAL

Site de présentation et de téléchargement de **Point Vidéo** (lecture vidéo de régie) et de **BAL – La Boîte A Live** (hôte de plugins audio pour le live).

- `index.html` : accueil
- `point-video.html`, `bal.html` : une page par logiciel
- `manuel-point-video.html`, `manuel-bal.html` (et `en/manual-*.html`) : manuels en ligne ; PDF dans `assets/manuels/`
- `en/` : version anglaise des trois pages (générée depuis les pages françaises)
- `assets/` : style, script, polices (Barlow, licence SIL OFL), logo FAV

## Licences

- Point Vidéo : GPLv3
- BAL : AGPLv3
- Ce site : libre de réutilisation

## Installeurs

Les installeurs ne sont pas dans ce dépôt : ils sont joints aux **Releases** GitHub du dépôt de chaque logiciel :

| Logiciel | Dépôt et tag | Fichiers |
|---|---|---|
| Point Vidéo | `point-video`, tag `v3.1.0` | `Point-Video-3.1.0-Windows.zip`, `Point-Video-3.1.0-Mac-Apple-Silicon.zip`, `Point-Video-3.1.0-Mac-Intel.zip` |
| BAL | `BAL`, tag `bal` | `BAL-Windows-Setup.exe` (à venir), `BAL-Mac.dmg` (à venir) |

Pour publier une nouvelle version : créer la release dans le dépôt du logiciel, puis changer le numéro de version, le tag et les noms de fichiers en haut de `assets/site.js`.

Code source : [Point Vidéo](https://github.com/Martelwav/point-video) · [BAL](https://github.com/Martelwav/BAL)

## Remarques

Bugs et idées : onglet **Issues** de ce dépôt (formulaires « Signaler un bug » et « Proposer une idée »).

made by FAV · French AV 🇫🇷 x Claude · Instagram : https://www.instagram.com/fav_french.av/

## Référencement Google

Après chaque modification des pages (nouvelle version, régénération), relancer `python3 _sources/seo.py` : il remet à jour les balises canonical / hreflang, la fiche logiciel (version lue dans assets/site.js) et `sitemap.xml`.
