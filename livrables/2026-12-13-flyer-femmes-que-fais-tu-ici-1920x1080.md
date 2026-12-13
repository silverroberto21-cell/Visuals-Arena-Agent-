# Note de livraison — flyer « Femmes, que fais tu ici ? » (paysage)

- **Fichier** : [`2026-12-13-flyer-femmes-que-fais-tu-ici-1920x1080.jpg`](2026-12-13-flyer-femmes-que-fais-tu-ici-1920x1080.jpg)
- **Format** : paysage **1920 × 1080** (écran, projection) · livré le 2026-12-13
- **Demande** : deux visuels (un portrait, un paysage) pour l'atelier spécial interactif des
  femmes, à partir du texte du brief. Le prototype fourni est noté **2/10** par le client.
- **Script** : `scripts/render_femmes_que_fais_tu_ici.py paysage <sortie.jpg>`
- **Thème** : [`themes/femmes-que-fais-tu-ici.md`](../themes/femmes-que-fais-tu-ici.md)

## Ce qui a été utilisé

| Élément | Choix |
|---|---|
| Modèle | **m03 · portrait à gauche, titre centré à droite** — structure seulement : photo pleine hauteur à gauche, bloc thème à sa droite, bandeaux d'information en bas |
| Fond | **FOND 7** → `fonds/f07-bleu-nuit-bokeh.jpg` (assombri ×0,74, voiles bleus, halo cyan à gauche, souffle bordeaux en bas à droite) |
| Palette | 60 % bleus du fond · 30 % bordeaux `#90042F` relevé sur le prototype · 10 % or `#E8C87A` — mesuré : **57,3 % de bleu**, 21,4 % de bordeaux, 3,6 % d'or |
| Typographie | **Playfair Display Italic** (thème, « Dispose ton cœur », signature) + **Montserrat** (organisme, orateur, date) + **Jost** (verset, lieu, consignes) — duo du thème |
| Photo | la femme du prototype, **recadrage serré sur le buste** (repères `(0, 105, 466, 700)`), halo + liseré or ; visage, peau, tenue et proportions **non retouchés** |
| Pictogrammes | micro, calendrier, horloge, épingle et coches **dessinés au trait** — les émojis du brief ne sont pas imprimés (voir « À vérifier ») |

## Les textes, à la lettre

> IMPACT CENTRE CHRÉTIEN de Pahou · Atelier Spécial Interactif pour les Femmes · **Thème :
> Femmes, que fais tu ici ?** (1 Rois 19 v 13) · **Orateur** : Assistant Pasteur Enock MISSIMAHOU ·
> **Samedi 19 Décembre**, de 15h à 18h · Église Impact Centre Chrétien de Pahou ·
> **Jeune fille, mère, épouse** — Si tu es une femme, tu es concerné par ce temps qui sera riche en
> partage. · **Dispose ton cœur** — Viens avec ta bonne humeur / Prépare tes questions et / Invite
> une sœur, une amie, une voisine à vivre ce beau moment avec toi dans la présence du Seigneur. ·
> **Ensemble, cherchons Sa volonté !**

Aucun mot n'a été corrigé ni ajouté — y compris « tu es concerné » (accord du brief), « que fais tu »
(sans trait d'union) et « 1 Rois 19 v 13 » (écrit « 1Rois 19 v 13 » dans le brief).

## Ce qui change par rapport au prototype

1. **La photo ne porte plus de texte étranger.** Le prototype gardait, dans le cadre de la photo, le
   titre du flyer d'origine — on lisait « Femmes, que fais tu ici ? » en travers de la robe.
   Recadrage serré sur le buste, mesuré sur la source.
2. **La date est celle que tu as tranchée** : le brief dit « Samedi 18 Décembre », or le
   18 décembre 2026 tombe un **vendredi**. **Samedi 19 décembre 2026** est retenu.
3. **Hiérarchie** : six blocs de couleur empilés → une colonne de lecture unique (thème → orateur →
   date/heure → lieu → appel → consignes), et deux bandeaux pleine largeur seulement.
4. **Les émojis sont remplacés** par des pictogrammes dessinés : 🎤 → micro, 🕒 → horloge,
   🥰😁🥳🤩💃🏾✨ → pastilles et coches or.
5. **L'orateur est nommé, pas photographié** — comme sur le prototype. Aucun détourage, donc aucun
   risque de rogner une silhouette (AGENT.md § 5ter).

## Contrôle avant livraison (`specs/checklist.md`)

- [x] **bleu dominant** au premier regard : 57,3 % mesuré
- [x] textes exacts, ponctuation du brief conservée
- [x] **aucune silhouette rognée** — aucun sujet détouré dans ce visuel
- [x] visage et tenue intacts (recadrage seul, aucun filtre sur la photo)
- [x] lisible en petit : test à **240 px** de large, le thème et la date restent lisibles
- [x] marges égales, aucun texte à moins de 40 px du bord
- [x] outil IA annoncé (ci-dessous)

## Outil IA

**Aucun outil génératif** — ni sur la photo, ni pour le fond, ni pour les textes. Tout est composé
en couche de design : Pillow + les polices du dépôt + un fond du dépôt. Les modèles image
(Qwen-Image, FLUX.2 klein, Z-Image) ne sont pas installés ici, et aucun modèle de suppression de
fond n'a été nécessaire. Bascule déclarée : néant.

## À vérifier

- **Date** : « Samedi 19 Décembre » (ton choix) — le brief écrivait 18.
- **Lieu** : « Église Impact Centre Chrétien de Pahou » — le brief ne le donnait pas ; je l'ai repris
  du prototype et de l'en-tête. À confirmer.
- **Émojis non imprimés** : si tu les veux absolument, ils seront rendus en pastilles graphiques
  (un émoji ne s'imprime pas). Dis-moi lesquels garder.
- **Droits de la photo** : `a_confirmer` (photo issue du prototype fourni par le client).
- Aucun contact ni inscription n'était fourni : rien n'a été inventé.

## Variante proposée pour ce format

1. **paysage « bandeau bas »** : regrouper date, heure et lieu dans une bande basse commune
   (largeur totale, sur fond bordeaux) pour laisser respirer le bloc thème — utile si le visuel
   passe à la projection, où le bas de l'écran est souvent mangé par la tablette de conférence.
