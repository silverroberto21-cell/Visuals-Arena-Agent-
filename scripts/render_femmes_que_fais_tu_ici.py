#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Flyer « Femmes, que fais tu ici ? » — atelier spécial interactif pour les femmes (ICC Pahou).

Deux formats, un seul script :

    python3 scripts/render_femmes_que_fais_tu_ici.py portrait livrables/<date>-flyer-…-1080x1350.jpg
    python3 scripts/render_femmes_que_fais_tu_ici.py paysage livrables/<date>-flyer-…-1920x1080.jpg

Textes recopiés **à la lettre** du brief du 2026-12-13, avec deux écarts assumés et signalés :

* la **date** : le brief dit « Samedi 18 Décembre », or le 18/12/2026 tombe un vendredi. Le client
  a tranché pour **samedi 19 décembre 2026** (le prototype affichait déjà le 19) ;
* les **émojis** du brief (🎤🕒🥳🤩🥰😁💃🏾✨) ne sont pas imprimés : aucune fonte emoji n'est
  disponible ici et un émoji ne survit ni à l'impression ni à un redimensionnement. Ils sont
  remplacés par des **pictogrammes dessinés** (micro, calendrier, horloge, épingle, coches).

Palette 60/30/10, reconstruite sur le fond du dépôt (FOND 7, bleus) :
  60 % les bleus du fond · 30 % le bordeaux du prototype `#90042F` (tenue de la femme, bandeaux) ·
  10 % l'or `#E8C87A` (date, filets, pastilles).

Partis pris de composition :
  1. l'**orateur ne paraît pas** : il est nommé, comme sur le prototype. Conséquence directe :
     aucune silhouette à détourer, donc aucun risque de rogner qui que ce soit ;
  2. la **photo de la femme** est cadrée serré sur le buste, mesurée sur la source : le prototype,
     lui, gardait le texte du flyer d'origine collé dans le cadre (titre « Femmes, que fais tu ici ? »
     du modèle visible en travers de sa robe) — c'est la faute n° 1 qu'on corrige.
"""
from __future__ import annotations

import random
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "scripts")
import render_cap_f07_texte as T   # noqa: E402  (font / cover / vgrad / radial / text_mask / paste_left)

PHOTO = "/tmp/arena-coding-uploads/WhatsApp Image 2026-12-13 at 10.39.04.jpeg"
FOND = "fonds/f07-bleu-nuit-bokeh.jpg"
LOGO = "themes/assets-camp-femmes/logo-icc.png"   # blason ICC — pas le logo « Femmes d'Impact »

DISPLAY = "polices/montserrat-var.ttf"
TEXTE = "polices/jost-var.ttf"
SCRIPT = "polices/playfair-display-italic-var.ttf"

# --- palette ---------------------------------------------------------------------------
NUIT = (3, 12, 42)            # 60 %
BLEU = (13, 60, 130)
BORDEAUX = (144, 4, 47)       # 30 % — mesuré sur le prototype (#90042F)
BORDEAUX_SOMBRE = (74, 2, 24)
OR = (232, 200, 122)          # 10 %
OR_PALE = (247, 232, 190)
BLANC = (250, 250, 252)
CREME = (250, 243, 231)
CLAIR = (226, 234, 250)

# --- textes, à la lettre ---------------------------------------------------------------
ORGANISME_1 = "IMPACT CENTRE CHRÉTIEN"
ORGANISME_2 = "de Pahou"
ACCROCHE_1 = "Atelier Spécial Interactif"
ACCROCHE_2 = "pour les Femmes"
THEME_ETIQUETTE = "Thème :"
THEME_1 = "Femmes,"
THEME_2 = "que fais tu ici ?"
VERSET = "(1 Rois 19 v 13)"
ROLE = "Orateur"
ORATEUR_1 = "Assistant Pasteur"
ORATEUR_2 = "Enock MISSIMAHOU"
JOUR = "Samedi"
DATE_JOUR = "19"
DATE_MOIS = "Décembre"
HEURE_A = "de 15h"
HEURE_B = "à 18h"
LIEU_1 = "Église Impact Centre Chrétien"
LIEU_2 = "de Pahou"
APPEL_TITRE = "Jeune fille, mère, épouse"
APPEL = ["Si tu es une femme, tu es concerné par ce temps",
         "qui sera riche en partage."]
# même texte, coupé pour la colonne étroite du paysage (aucun mot changé)
APPEL_PAYSAGE = ["Si tu es une femme, tu es concerné",
                 "par ce temps qui sera riche en partage."]
BLOC_TITRE = "Dispose ton cœur"
BLOC = ["Viens avec ta bonne humeur",
        "Prépare tes questions et",
        "Invite une sœur, une amie, une voisine",
        "à vivre ce beau moment avec toi dans la",
        "présence du Seigneur."]
SIGNATURE = ["Ensemble,", "cherchons Sa volonté !"]

# repères mesurés sur la photo source (1145 × 1374) : buste seul, sans le texte du modèle
PHOTO_CROP = (0, 105, 466, 700)


# =======================================================================================
# utilitaires
# =======================================================================================
def col(mask, color):
    lay = Image.new("RGBA", mask.size, color + (255,))
    lay.putalpha(mask)
    return lay


def put(base, text, fnt, x, y, color, tracking=0):
    """Pose un texte à gauche ; renvoie sa largeur."""
    m = T.text_mask(text, fnt, tracking)
    T.paste_left(base, col(m, color), x, y)
    return m.width


def put_centre(base, text, fnt, cx, y, color, tracking=0):
    m = T.text_mask(text, fnt, tracking)
    bbox = m.getbbox()
    if bbox:
        T.paste_left(base, col(m, color), cx - (bbox[2] + bbox[0]) / 2, y)


def largeur(text, fnt, tracking=0):
    return sum(fnt.getlength(c) for c in text) + tracking * max(0, len(text) - 1)


def pilule(base, x, cy, h, text, fnt, fg, bg, padx=42, tracking=0, droite=None):
    """Bandeau arrondi. `x=None` → centré ; `x` → bord gauche ; `droite=` → aligné à droite."""
    w = largeur(text, fnt, tracking) + 2 * padx
    if droite is not None:
        x0 = droite - w
    elif x is not None:
        x0 = x
    else:
        x0 = (base.width - w) / 2
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle([x0, cy - h / 2, x0 + w, cy + h / 2],
                                          radius=h / 2, fill=bg + (255,))
    base.alpha_composite(lay)
    m = T.text_mask(text, fnt, tracking)
    bbox = m.getbbox()
    if bbox:
        T.paste_left(base, col(m, fg), x0 + (w - (bbox[2] - bbox[0])) / 2 - bbox[0],
                     cy - (bbox[3] + bbox[1]) / 2)
    return x0, x0 + w


def icone(d, cx, cy, r, kind, color, ep=5):
    """Pictogrammes filaires dessinés — remplacent les émojis du brief."""
    if kind == "micro":
        d.rounded_rectangle([cx - r * .34, cy - r * .95, cx + r * .34, cy + r * .22],
                            radius=r * .34, outline=color, width=ep)
        d.arc([cx - r * .72, cy - r * .42, cx + r * .72, cy + r * .6], 0, 180, fill=color, width=ep)
        d.line([cx, cy + r * .56, cx, cy + r * .95], fill=color, width=ep)
        d.line([cx - r * .40, cy + r * .95, cx + r * .40, cy + r * .95], fill=color, width=ep)
    elif kind == "calendrier":
        d.rounded_rectangle([cx - r, cy - r * .80, cx + r, cy + r * .92], radius=r * .18,
                            outline=color, width=ep)
        d.line([cx - r, cy - r * .26, cx + r, cy - r * .26], fill=color, width=ep)
        for dx in (-.46, .46):
            d.line([cx + r * dx, cy - r * 1.08, cx + r * dx, cy - r * .52], fill=color, width=ep)
    elif kind == "horloge":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=ep)
        d.line([cx, cy, cx, cy - r * .56], fill=color, width=ep)
        d.line([cx, cy, cx + r * .44, cy + r * .18], fill=color, width=ep)
    elif kind == "epingle":
        d.arc([cx - r * .76, cy - r, cx + r * .76, cy + r * .60], 180, 360, fill=color, width=ep)
        d.line([cx - r * .76, cy - r * .18, cx, cy + r], fill=color, width=ep)
        d.line([cx + r * .76, cy - r * .18, cx, cy + r], fill=color, width=ep)
        d.ellipse([cx - r * .28, cy - r * .50, cx + r * .28, cy + r * .04], outline=color, width=ep)


def coche(d, cx, cy, r, color, ep=4):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    d.line([(cx - r * .42, cy + r * .02), (cx - r * .07, cy + r * .40)], fill=(26, 10, 18), width=ep)
    d.line([(cx - r * .07, cy + r * .40), (cx + r * .48, cy - r * .36)], fill=(26, 10, 18), width=ep)


def tache_peinture(base, x0, y0, w, h, color, alpha=205, germe=11):
    """Ruban de peinture derrière le thème — un pinceau, pas un rectangle.
    Borné à `x0, y0` (bord gauche, bord haut) : il ne peut pas déborder sur la photo."""
    lay = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rnd = random.Random(germe)
    for _ in range(34):
        bw = rnd.randint(int(w * .18), int(w * .62))
        bh = rnd.randint(int(h * .58), int(h))
        x = rnd.randint(0, max(0, int(w) - bw))
        y = rnd.randint(0, max(0, int(h) - bh))
        d.ellipse([x, y, x + bw, y + bh], fill=color + (alpha,))
    base.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)), (int(x0), int(y0)))


def fond_bleu(w, h):
    bg = T.cover(Image.open(FOND).convert("RGB"), w, h)
    bg = bg.filter(ImageFilter.GaussianBlur(1.1))
    bg = Image.eval(bg, lambda v: min(255, int(v * 0.74)))
    base = bg.convert("RGBA")
    base.alpha_composite(T.vgrad(w, h, [
        (0.00, (4, 11, 46, 200)),
        (0.34, (5, 16, 64, 112)),
        (0.66, (4, 12, 50, 104)),
        (1.00, (3, 7, 30, 228)),
    ]))
    base.alpha_composite(T.radial(w, h, w * .20, h * .16, w * .55, (40, 118, 224), 44, 110))
    base.alpha_composite(T.radial(w, h, w * .88, h * .93, w * .45, BORDEAUX, 30, 130))
    return base


def buste(w, h):
    """Buste cadré dans la photo source, recadrage mesuré (PHOTO_CROP), tête intacte."""
    im = Image.open(PHOTO).convert("RGB").crop(PHOTO_CROP)
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = 0                                     # ancré en haut : les cheveux ne sont jamais coupés
    return im.crop((x, y, x + w, y + h))


def coller_buste(base, box, radius=24):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # halo : détache la silhouette du fond, sans repeindre la photo
    halo = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).rounded_rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], radius=radius + 10,
                                           fill=(28, 88, 190, 105))
    base.alpha_composite(halo.filter(ImageFilter.GaussianBlur(46)))
    # liseré or, puis photo aux coins arrondis
    cadre = Image.new("RGBA", (w + 12, h + 12), (0, 0, 0, 0))
    ImageDraw.Draw(cadre).rounded_rectangle([0, 0, w + 11, h + 11], radius=radius + 5,
                                            fill=OR + (240,))
    base.alpha_composite(cadre, (x0 - 6, y0 - 6))
    masque = Image.new("L", (w, h), 0)
    ImageDraw.Draw(masque).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    base.paste(buste(w, h).convert("RGBA"), (x0, y0), masque)


def entete(base, marge, y0, lh, corps_nom, corps_sous, largeur_max=None):
    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    base.alpha_composite(logo, (marge, y0 - 4))
    x = marge + logo.width + 30
    f1 = T.font(DISPLAY, corps_nom, "ExtraBold")
    f2 = T.font(SCRIPT, corps_sous, "Bold Italic")
    put(base, ORGANISME_1, f1, x, y0, BLANC, 1)
    put(base, ORGANISME_2, f2, x, y0 + corps_nom + 14, OR_PALE)
    d = ImageDraw.Draw(base, "RGBA")
    d.line([(x, y0 + corps_nom + corps_sous + 26), (x + 260, y0 + corps_nom + corps_sous + 26)],
           fill=OR + (200,), width=3)
    return y0 + corps_nom + corps_sous + 30


# =======================================================================================
# PORTRAIT 1080 × 1350
# =======================================================================================
def portrait(out):
    W, H = 1080, 1350
    base = fond_bleu(W, H)
    d = ImageDraw.Draw(base, "RGBA")
    entete(base, 46, 40, 58, 30, 26)

    # --- accroche : deux pilules, centrées sous l'en-tête -----------------------------
    pilule(base, None, 168, 60, ACCROCHE_1, T.font(DISPLAY, 30, "Bold"), BLANC, BORDEAUX)
    pilule(base, None, 220, 46, ACCROCHE_2, T.font(SCRIPT, 28, "SemiBold Italic"), OR_PALE,
           BORDEAUX_SOMBRE, padx=32)

    # --- photo (buste) à gauche, bloc thème à droite ----------------------------------
    ph = (36, 280, 452, 812)                       # 416 × 532 ≈ le rapport du crop source
    coller_buste(base, ph)

    tx = 492
    put(base, THEME_ETIQUETTE, T.font(SCRIPT, 32, "Bold Italic"), tx, 286, OR)
    tache_peinture(base, tx - 22, 336, 536, 216, BORDEAUX, 205)
    put(base, THEME_1, T.font(SCRIPT, 96, "Black Italic"), tx, 330, CREME)
    put(base, THEME_2, T.font(SCRIPT, 60, "Bold Italic"), tx - 2, 442, CREME)
    pilule(base, tx, 566, 42, VERSET, T.font(TEXTE, 24, "SemiBold"), BLANC, BORDEAUX, padx=24)

    # --- orateur ---------------------------------------------------------------------
    y = 618
    d.ellipse([tx, y, tx + 66, y + 66], fill=OR + (255,))
    icone(d, tx + 33, y + 32, 19, "micro", (32, 8, 20), 5)
    put(base, ROLE, T.font(DISPLAY, 20, "Bold"), tx + 84, y + 4, OR_PALE, 3)
    put(base, ORATEUR_1, T.font(TEXTE, 23, "Medium"), tx + 84, y + 30, BLANC)
    put(base, ORATEUR_2, T.font(DISPLAY, 28, "ExtraBold"), tx + 84, y + 58, OR_PALE)

    # --- date + heure : un bandeau pleine largeur ------------------------------------
    y = 848
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle([40, y - 44, W - 40, y + 44], radius=44,
                                          fill=BORDEAUX + (255,))
    base.alpha_composite(lay)
    icone(d, 96, y, 24, "calendrier", OR, 5)
    fj, fd, fm = T.font(TEXTE, 26, "SemiBold"), T.font(DISPLAY, 42, "Black"), T.font(TEXTE, 26, "SemiBold")
    put(base, JOUR, fj, 138, y - 17, BLANC)
    x = 138 + largeur(JOUR, fj) + 14
    x += put(base, DATE_JOUR, fd, x, y - 26, OR) + 14
    put(base, DATE_MOIS, fm, x, y - 17, BLANC)
    icone(d, W - 420, y, 25, "horloge", OR, 5)
    xh = W - 380
    put(base, HEURE_A, T.font(TEXTE, 28, "Medium"), xh, y - 18, BLANC)
    put(base, HEURE_B, T.font(DISPLAY, 38, "Black"), xh + 118, y - 24, OR)

    # --- lieu ------------------------------------------------------------------------
    y = 932
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle([40, y - 44, W - 40, y + 44], radius=44, fill=CREME + (255,))
    base.alpha_composite(lay)
    icone(d, 96, y, 24, "epingle", BORDEAUX, 5)
    fl = T.font(TEXTE, 24, "SemiBold")
    put(base, LIEU_1, fl, 138, y - 27, BORDEAUX_SOMBRE)
    put(base, LIEU_2, fl, 138, y + 2, BORDEAUX_SOMBRE)

    # --- appel -----------------------------------------------------------------------
    y = 1002
    put_centre(base, APPEL_TITRE, T.font(SCRIPT, 42, "Bold Italic"), W / 2, y, CREME)
    ya = y + 60
    for ligne in APPEL:
        put_centre(base, ligne, T.font(TEXTE, 22, "Regular"), W / 2, ya, CLAIR)
        ya += 30

    # --- « Dispose ton cœur » --------------------------------------------------------
    y = 1112
    put(base, BLOC_TITRE, T.font(SCRIPT, 44, "Bold Italic"), 52, y, OR)
    d.line([(56, y + 56), (308, y + 56)], fill=OR + (190,), width=3)
    fb = T.font(TEXTE, 21, "Medium")
    yb = y + 70
    for ligne in BLOC:
        coche(d, 66, yb + 10, 10, OR, 4)
        put(base, ligne, fb, 90, yb, CLAIR)
        yb += 26

    # --- signature -------------------------------------------------------------------
    fsign = T.font(SCRIPT, 28, "Bold Italic")
    lig1, lig2 = T.text_mask(SIGNATURE[0], fsign), T.text_mask(SIGNATURE[1], fsign)
    T.paste_left(base, col(lig1, CREME), W - 52 - lig1.width, 1252)
    T.paste_left(base, col(lig2, OR), W - 52 - lig2.width, 1288)
    d.line([(52, H - 26), (150, H - 26)], fill=OR + (170,), width=3)

    base.convert("RGB").save(out, quality=95, subsampling=0)
    print("écrit", out, base.size)


# =======================================================================================
# PAYSAGE 1920 × 1080
# =======================================================================================
def paysage(out):
    W, H = 1920, 1080
    base = fond_bleu(W, H)
    d = ImageDraw.Draw(base, "RGBA")
    entete(base, 72, 56, 74, 38, 32)

    # --- photo (buste) à gauche ------------------------------------------------------
    ph = (72, 236, 664, 1010)                     # 592 × 774 ≈ rapport du crop source
    coller_buste(base, ph)

    # --- bloc thème au centre --------------------------------------------------------
    tx = 744
    put(base, THEME_ETIQUETTE, T.font(SCRIPT, 36, "Bold Italic"), tx, 240, OR)
    tache_peinture(base, tx - 30, 282, 640, 220, BORDEAUX, 200)
    put(base, THEME_1, T.font(SCRIPT, 94, "Black Italic"), tx, 284, CREME)
    put(base, THEME_2, T.font(SCRIPT, 58, "Bold Italic"), tx + 30, 396, CREME)
    pilule(base, tx, 498, 46, VERSET, T.font(TEXTE, 26, "SemiBold"), BLANC, BORDEAUX, padx=26)

    # --- accroche à droite -----------------------------------------------------------
    pilule(base, 0, 262, 58, ACCROCHE_1, T.font(DISPLAY, 29, "Bold"), BLANC, BORDEAUX, droite=W - 72)
    pilule(base, 0, 316, 44, ACCROCHE_2, T.font(SCRIPT, 27, "SemiBold Italic"), OR_PALE,
           BORDEAUX_SOMBRE, padx=32, droite=W - 72)

    # --- signature, dans le vide à droite sous l'accroche ----------------------------
    fsign = T.font(SCRIPT, 30, "Bold Italic")
    lig1, lig2 = T.text_mask(SIGNATURE[0], fsign), T.text_mask(SIGNATURE[1], fsign)
    T.paste_left(base, col(lig1, CREME), W - 72 - lig1.width, 372)
    T.paste_left(base, col(lig2, OR), W - 72 - lig2.width, 410)

    # --- orateur ---------------------------------------------------------------------
    y = 560
    d.ellipse([tx, y, tx + 64, y + 64], fill=OR + (255,))
    icone(d, tx + 32, y + 31, 18, "micro", (32, 8, 20), 5)
    put(base, ROLE, T.font(DISPLAY, 20, "Bold"), tx + 82, y + 4, OR_PALE, 3)
    put(base, ORATEUR_1, T.font(TEXTE, 24, "Medium"), tx + 82, y + 30, BLANC)
    put(base, ORATEUR_2, T.font(DISPLAY, 32, "ExtraBold"), tx + 82, y + 58, OR_PALE)

    # --- date + heure ----------------------------------------------------------------
    y = 716
    w = W - 72 - tx
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle([tx, y - 46, tx + w, y + 46], radius=46, fill=BORDEAUX + (255,))
    base.alpha_composite(lay)
    icone(d, tx + 50, y, 25, "calendrier", OR, 5)
    fj, fd = T.font(TEXTE, 27, "SemiBold"), T.font(DISPLAY, 44, "Black")
    put(base, JOUR, fj, tx + 92, y - 18, BLANC)
    x = tx + 92 + largeur(JOUR, fj) + 12
    x += put(base, DATE_JOUR, fd, x, y - 28, OR) + 12
    put(base, DATE_MOIS, T.font(TEXTE, 27, "SemiBold"), x, y - 18, BLANC)
    icone(d, tx + 600, y, 26, "horloge", OR, 5)
    xh = tx + 642
    put(base, HEURE_A, T.font(TEXTE, 29, "Medium"), xh, y - 19, BLANC)
    put(base, HEURE_B, T.font(DISPLAY, 42, "Black"), xh + 124, y - 27, OR)

    # --- lieu ------------------------------------------------------------------------
    y = 818
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle([tx, y - 44, tx + w, y + 44], radius=44, fill=CREME + (255,))
    base.alpha_composite(lay)
    icone(d, tx + 50, y, 24, "epingle", BORDEAUX, 5)
    put(base, f"{LIEU_1} {LIEU_2}", T.font(TEXTE, 26, "SemiBold"), tx + 92, y - 18, BORDEAUX_SOMBRE)

    # --- appel + « Dispose ton cœur » : deux colonnes sous les bandeaux ---------------
    y = 890
    put(base, APPEL_TITRE, T.font(SCRIPT, 36, "Bold Italic"), tx, y, CREME)
    ya = y + 48
    for ligne in APPEL_PAYSAGE:
        put(base, ligne, T.font(TEXTE, 21, "Regular"), tx, ya, CLAIR)
        ya += 27

    xb = 1206
    put(base, BLOC_TITRE, T.font(SCRIPT, 36, "Bold Italic"), xb, y, OR)
    fb = T.font(TEXTE, 19, "Medium")
    yb = y + 46
    for ligne in BLOC:
        coche(d, xb + 8, yb + 9, 8, OR, 4)
        put(base, ligne, fb, xb + 30, yb, CLAIR)
        yb += 24

    d.line([(72, H - 44), (210, H - 44)], fill=OR + (170,), width=3)

    base.convert("RGB").save(out, quality=95, subsampling=0)
    print("écrit", out, base.size)


if __name__ == "__main__":
    fmt = sys.argv[1] if len(sys.argv) > 1 else "portrait"
    dest = sys.argv[2]
    {"portrait": portrait, "paysage": paysage}[fmt](dest)
