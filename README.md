# Fabrique du site Epic Shift (www.epicshift.fr)

Cette branche `fabrique` contient le générateur du site. Elle n'est **pas** publiée :
GitHub Pages sert uniquement la branche `main` (le site en ligne).

## Contenu

- `build.py` : génère toutes les pages HTML, le sitemap, robots.txt, llms.txt et les
  données structurées (JSON-LD) à partir des textes et réglages qu'il contient
  (bloc `CONFIG` en haut du fichier : liens, téléphone, e-mail, interview, bandeaux…).

Les fichiers statiques (CSS, polices, images) vivent directement dans la branche `main`
(`css/`, `fonts/`, `img/`) et ne sont pas régénérés.

## Régénérer le site

```bash
git clone --branch main     https://github.com/emelinepicoux-epicshift/epicshift-site site
git clone --branch fabrique https://github.com/emelinepicoux-epicshift/epicshift-site fabrique
EPIC_APERCU=0 EPIC_OUT=$PWD/site python3 fabrique/build.py   # version en ligne
cd site && git diff --stat                                    # vérifier ce qui change
```

- `EPIC_OUT` : dossier de sortie (la copie de `main`).
- `EPIC_APERCU=0` : version en ligne. Sans cette variable, le générateur produit la version
  « aperçu » avec les repères de blocs (A1, B4…) et les emplacements photo : ne jamais la
  publier sur `main`.
- `EPIC_EMAIL` : facultatif, remplace l'adresse de contact (par défaut contact@epicshift.fr).

Après toute modification de `build.py`, pousser aussi la branche `fabrique` pour qu'elle
reste la source de vérité.

## Règles de publication (accord d'Emeline, 28/12/2026)

- **Corrections techniques invisibles** (données structurées, balises, sitemap, robots,
  liens cassés, erreurs signalées par la Search Console) : peuvent être publiées directement
  sur `main`, avec un récapitulatif envoyé à Emeline.
- **Tout ce que voient les visiteurs** (textes, photos, boutons, mise en page) : proposer
  d'abord, publier seulement après son accord.
- Ne jamais inventer d'avis, de témoignages ni de chiffres.

## Points en attente (au 28/12/2026)

- Médiateur de la consommation : coordonnées à recevoir de CoopConnexion
  (`CONFIG["mediateur"]`, actuellement texte d'attente).
- Offre entrepreneurs, Shift Lab et liens de paiement Stripe à intégrer.
- Après le 12/02/2027 : retirer la journée « Cap ou pas Cap ? » de la FAQ (et de la fiche Google).
