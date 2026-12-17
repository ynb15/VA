#!/usr/bin/env python3
"""„Part N" rechts unten auf das Shorts-Thumbnail setzen.

Das Thumbnail kommt fertig von ihm (`_basis.png`, 1127×2000). Hier wird nur
getippt, nichts erzeugt und nichts ersetzt: dieselbe Datei, eine Zeile mehr.

Aufruf:  python3 part_setzen.py 2
         python3 part_setzen.py 2 3 4 5

Schriften (beide SIL Open Font License, aus Google Fonts):
  Caveat Bold  — Marker-Handschrift, laeuft breit, liest sich klein noch
  Pacifico     — runde Schreibschrift, staerker geschwungen, baut enger
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
BASIS = os.path.join(HIER, '_basis.png')

# Die Marke liegt auf Chris' linkem Unterarm, nicht unter dem roten Kasten:
# der Kasten endet bei y 1647, und was darunter steht, schneidet die Vorschau
# weg. Seine Korrektur vom 17.12.
#
# Gemessen am Bild: die Uhr sitzt bei x 855–900, der blanke Unterarm laeuft
# von dort bis zum rechten Rand und faellt dabei um rund 10 Grad ab. Links
# der Uhr ist das Shirt dunkel (mittlere Helligkeit 45), der Unterarm selbst
# liegt bei 116 — deshalb ein weicher Schatten unter der weissen Schrift,
# sonst traegt sie auf der Haut nicht.
RAND_X = 15        # Abstand der Schriftkante zum rechten Bildrand
MITTE_Y = 1055     # Mitte der Zeile, auf der Achse des Unterarms
NEIGUNG = -10      # Winkel des Unterarms
SCHATTEN = 9       # Weichzeichnung des Schattens in px

SCHRIFTEN = {
    'caveat':   (os.path.join(HIER, 'schriften', 'Caveat-Bold.ttf'), 132),
    'leise':    (os.path.join(HIER, 'schriften', 'Caveat-Bold.ttf'), 104),
    'pacifico': (os.path.join(HIER, 'schriften', 'Pacifico.ttf'), 92),
}


def setzen(nummer, variante='caveat', ziel=None, farbe=(255, 255, 255)):
    pfad, grad = SCHRIFTEN[variante]
    bild = Image.open(BASIS).convert('RGBA')
    f = ImageFont.truetype(pfad, grad)
    text = f'Part {nummer}'
    l, t, r, b = ImageDraw.Draw(Image.new('RGBA', (1, 1))).textbbox((0, 0), text, font=f)
    pad = grad
    ebene = Image.new('RGBA', (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    if SCHATTEN:
        s = Image.new('RGBA', ebene.size, (0, 0, 0, 0))
        ImageDraw.Draw(s).text((pad - l, pad - t), text, font=f, fill=(0, 0, 0, 210))
        ebene.alpha_composite(s.filter(ImageFilter.GaussianBlur(SCHATTEN)))
    ImageDraw.Draw(ebene).text((pad - l, pad - t), text, font=f, fill=farbe + (255,))
    ebene = ebene.rotate(NEIGUNG, resample=Image.BICUBIC, expand=True)
    # rechtsbuendig an der Schriftkante, damit alle Teile gleich sitzen
    bild.alpha_composite(ebene, (bild.width - RAND_X - ebene.width + pad,
                                 MITTE_Y - ebene.height // 2))
    ziel = ziel or os.path.join(HIER, f'podcast-secrets-part{nummer}.jpg')
    bild.convert('RGB').save(ziel, quality=95)
    return ziel


if __name__ == '__main__':
    for n in (sys.argv[1:] or ['1']):
        print(setzen(n))
