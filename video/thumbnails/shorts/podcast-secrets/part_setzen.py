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
from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
BASIS = os.path.join(HIER, '_basis.png')

# Der rote Kasten liegt bei y 1144–1647 und laeuft ueber die ganze Breite.
# Darunter bleiben 352 px fast schwarz (mittlere Helligkeit 8 im rechten
# Drittel) — dort steht weisse Schrift ohne Kontur.
RAND_X = 70        # Abstand zur rechten Bildkante
MITTE_Y = 1823     # Mitte des dunklen Streifens
NEIGUNG = -4       # leichte Schraegstellung, damit es handgeschrieben wirkt

SCHRIFTEN = {
    'caveat':   (os.path.join(HIER, 'schriften', 'Caveat-Bold.ttf'), 190),
    'pacifico': (os.path.join(HIER, 'schriften', 'Pacifico.ttf'), 130),
}


def setzen(nummer, variante='caveat', ziel=None, farbe=(255, 255, 255)):
    pfad, grad = SCHRIFTEN[variante]
    bild = Image.open(BASIS).convert('RGBA')
    f = ImageFont.truetype(pfad, grad)
    text = f'Part {nummer}'
    l, t, r, b = ImageDraw.Draw(Image.new('RGBA', (1, 1))).textbbox((0, 0), text, font=f)
    pad = grad // 2
    ebene = Image.new('RGBA', (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(ebene).text((pad - l, pad - t), text, font=f, fill=farbe + (255,))
    ebene = ebene.rotate(NEIGUNG, resample=Image.BICUBIC, expand=True)
    bild.alpha_composite(ebene, (bild.width - RAND_X - ebene.width,
                                 MITTE_Y - ebene.height // 2))
    ziel = ziel or os.path.join(HIER, f'podcast-secrets-part{nummer}.jpg')
    bild.convert('RGB').save(ziel, quality=95)
    return ziel


if __name__ == '__main__':
    for n in (sys.argv[1:] or ['1']):
        print(setzen(n))
