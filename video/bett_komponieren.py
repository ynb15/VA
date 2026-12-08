#!/usr/bin/env python3
"""Ein eigenes Musikbett erzeugen - ohne Rechteinhaber, weil es hier entsteht.

    python3 video/bett_komponieren.py --dauer 75 --aus bett.wav

Warum es das gibt: bis zum 08.12.2026 sind SECHS Uploads mit Musikbett
hochgeladen worden und SECHS davon weltweit gesperrt - In This Shirt (FUGA,
zweimal), Daylight (Virgin), Comptine als Coverversion (UMPG, als "Melody or
lyrics"), He's Alive, On the Nature of Daylight (UMG). Kein einziger ist
durchgelaufen. Ein selbst erzeugtes Bett hat keinen Anspruchsteller, gegen den
Content ID abgleichen koennte.

Die Vorgaben sind an seinen drei Titeln GEMESSEN, nicht geraten (120 s je
Titel, Bandanteile an der Gesamtenergie):

    Band        In This Shirt  Mom's Got Work  On the Nature of Daylight
    0-250 Hz        40,3 %         87,4 %            65,5 %
    250-600 Hz      40,0 %         10,8 %            25,6 %
    600-1200 Hz     12,8 %          1,5 %             5,5 %
    1,2-2,5 kHz      4,8 %          0,3 %             3,1 %
    2,5-5 kHz        1,2 %          0,1 %             0,3 %
    5-11 kHz         0,9 %          0,0 %             0,0 %

Alle drei liegen zu 80 bis 98 Prozent unter 600 Hz und tragen im
Konsonantenband (2,5-5 kHz) hoechstens 1,2 Prozent. Genau das ist der Grund,
warum sie unter Sprache funktionieren: am 26.11. gemessen kaempft ein
Abschnitt mit 3,4 dB mehr Energie in diesem Band hoerbar mit der
Verstaendlichkeit. Dieses Bett wird deshalb bewusst dunkel gebaut.

Tonart d-Moll: seine drei Titel sind alle Moll (cis-, a/d-, f-Moll). Der
Grundton d liegt mit 73,4 Hz unter seinem Sprechgrundton von 93,6 Hz, die
Quinte a mit 110 Hz darueber - keine der tragenden Stimmen sitzt also genau
auf seiner Stimme.

Aufbau wie bei seinen Vorlagen: duenner Anfang, das Arrangement kommt nach
etwa einem Viertel dazu. Bei In This Shirt setzt es bei 23,3 s ein, bei
On the Nature of Daylight bei 23,3 s - beide Male rund ein Fuenftel in den
Titel hinein.

NACHGEMESSEN AM 08.12., nachdem die erste Fassung "viel zu monoton" war und
er fragte, wo die Epicness sei. Pegel je 5 s ueber 75 s, Anstieg vom ersten
zum letzten Drittel:

    In This Shirt   +1,0 dB
    Mom's Got Work  +1,1 dB
    Daylight         0,0 dB
    erste Fassung   +3,4 dB

Die Epicness ist also NICHT ein Lautstaerkeanstieg - meine erste Fassung
stieg staerker als alle drei Vorlagen und klang trotzdem flach. Zwei andere
Dinge unterscheiden sie:

* **Oberton-Luft.** In This Shirt traegt 12,8 % in 600-1200 Hz und 4,8 % in
  1,2-2,5 kHz. Die erste Fassung hatte dort 0,4 % und 0,0 % - ein Tiefpass
  bei 1800 Hz mit vier Polen laesst von einer Sinusreihe nichts uebrig, was
  nach Instrument klingt. Der Konsonantenbereich (2,5-5 kHz) darf trotzdem
  nicht ueber die 1,2 % von In This Shirt steigen.
* **Phrasen statt Flaeche.** Die Vorlagen schwanken staendig um ein bis
  sieben dB, mit Ruecknahmen und Rueckkehr (Mom's Got Work faellt bei 60 s
  um 9,7 dB ab und kommt danach voll zurueck). Die erste Fassung stieg einmal
  an und stand dann.

Diese Fassung baut darum: Atem je Akkord, eine Ruecknahme bei rund drei
Vierteln, danach die Rueckkehr mit erweiterter Lage - und eine Figur, die
sich bewegt, damit innerhalb der liegenden Akkorde ueberhaupt etwas passiert.
"""
import argparse
import math
import wave

import numpy as np

SR = 48000
# d-Moll: i - VI - III - VII  (Dm - B flat - F - C), je zwei Takte
AKKORDE = [
    ("Dm",  [50, 57, 62, 65]),   # D3 A3 D4 F4
    ("B♭",  [46, 53, 58, 62]),   # A#2 F3 A#3 D4
    ("F",   [41, 48, 53, 57]),   # F2 C3 F3 A3
    ("C",   [48, 55, 60, 64]),   # C3 G3 C4 E4
    ("Gm",  [43, 50, 55, 58]),   # G2 D3 G3 A#3
    ("B♭",  [46, 53, 58, 62]),
    ("Dm",  [50, 57, 62, 69]),   # mit None darueber: hoeher gelegt
    ("A",   [45, 52, 57, 64]),   # A2 E3 A3 E4 - Dominante, zieht zurueck
]
# Figur je Akkord: Halbtonabstaende zum Grundton, None = Pause
FIGUR = [0, 7, 12, 7, 15, 7, 12, 7]
# Eine sparsame Oberstimme, Stufen aus der Tonleiter, None = Pause
MELODIE = [None, 69, 72, 69, None, 65, 69, 67, None, 62, 65, 69, None, 67, 65, 62]


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def streicher(midi, dauer, pegel=1.0, glanz=0.5):
    """Eine gestrichene Note: mehrere leicht verstimmte Stimmen, weicher Anschlag.

    `glanz` zwischen 0 und 1 steuert, wie weit die Obertonreihe hinaufreicht.
    Davon kommt die Luft, die der ersten Fassung gefehlt hat: bei glanz=0
    klingt es nach Sinus, bei glanz=1 nach gestrichener Saite.
    """
    n = int(dauer * SR)
    t = np.arange(n) / SR
    f = hz(midi)
    # Vibrato, langsam und flach
    vib = 1 + 0.004 * np.sin(2 * math.pi * 4.6 * t + midi)
    s = np.zeros(n)
    for cent in (-7, -2, 3, 8):                   # vier Stimmen, Chorus
        g = f * 2 ** (cent / 1200)
        ph = 2 * math.pi * g * np.cumsum(vib) / SR
        for k in range(1, 13):
            # Grundreihe faellt mit 1/k^1.6; glanz hebt die oberen Teiltoene an
            amp = k ** -1.6 * (1.0 + glanz * min(k, 9) * 0.22)
            if k % 2 == 0:
                amp *= 0.62                       # gerade Teiltoene zurueck
            s += amp * np.sin(k * ph + k * midi * 0.7)
    s /= 4
    # Huellkurve: Atem je Note - auf, Scheitel bei 60 %, wieder zurueck
    an = int(min(1.1, dauer * 0.30) * SR)
    ab = int(min(2.4, dauer * 0.50) * SR)
    h = np.ones(n)
    h[:an] = np.linspace(0, 1, an) ** 1.5
    h[n - ab:] = np.linspace(1, 0, ab) ** 1.3
    h *= 0.78 + 0.30 * np.sin(math.pi * np.minimum(t / max(dauer, 1e-6), 1.0))
    return s * h * pegel


def figur(midi, dauer, pegel=1.0):
    """Eine kurze gezupfte Note - sie bringt Bewegung in die liegenden Akkorde."""
    n = int(dauer * SR)
    t = np.arange(n) / SR
    f = hz(midi)
    s = np.zeros(n)
    for k, amp, zerfall in ((1, 1.0, 2.2), (2, 0.55, 3.2), (3, 0.30, 4.4),
                            (4, 0.16, 5.6), (5, 0.08, 7.0), (7, 0.03, 9.0)):
        s += amp * np.sin(2 * math.pi * f * k * t + k * 0.6) * np.exp(-zerfall * t)
    an = int(0.006 * SR)
    s[:an] *= np.linspace(0, 1, an)
    return s * pegel


def klavier(midi, dauer, pegel=1.0):
    """Eine angeschlagene Note: schneller Anschlag, exponentieller Abfall."""
    n = int(dauer * SR)
    t = np.arange(n) / SR
    f = hz(midi)
    s = np.zeros(n)
    for k, amp, zerfall in ((1, 1.0, 1.1), (2, 0.5, 1.8), (3, 0.22, 2.6),
                            (4, 0.10, 3.4), (6, 0.04, 4.5)):
        s += amp * np.sin(2 * math.pi * f * k * t + k) * np.exp(-zerfall * t)
    an = int(0.012 * SR)
    s[:an] *= np.linspace(0, 1, an)
    return s * pegel


def tiefpass(x, eck=4500.0, ordnung=2):
    """Einfacher Tiefpass - haelt das Konsonantenband in Grenzen, nicht leer.

    Die erste Fassung hatte 1800 Hz mit vier Polen; danach lagen 99,7 % der
    Energie unter 600 Hz und im Band 1,2-2,5 kHz nichts. In This Shirt, das
    er mag, traegt dort 4,8 %. Darum hier 4500 Hz mit zwei Polen.
    """
    a = math.exp(-2 * math.pi * eck / SR)
    y = x.copy()
    for _ in range(ordnung):
        aus = np.empty_like(y)
        z = 0.0
        for i in range(len(y)):
            z = (1 - a) * y[i] + a * z
            aus[i] = z
        y = aus
    return y


def hall(x, fahnen=((0.029, 0.30), (0.047, 0.24), (0.071, 0.19), (0.113, 0.14),
                    (0.181, 0.10), (0.277, 0.07))):
    y = x.copy()
    for verzug, g in fahnen:
        d = int(verzug * SR)
        y[d:] += g * x[:-d]
    return y


def bauen(dauer, takt=4.6, glanz=0.6):
    n = int(dauer * SR)
    pad = np.zeros(n + SR * 5)
    mel = np.zeros(n + SR * 5)
    fig = np.zeros(n + SR * 5)

    def intensitaet(anteil):
        """Der Verlauf ueber das Stueck: Aufbau, Ruecknahme bei 72 %, Rueckkehr.

        Die Vorlagen steigen im Pegel kaum (0,0 bis 1,1 dB vom ersten zum
        letzten Drittel), schwanken aber staendig und nehmen zwischendurch
        deutlich zurueck. Genau das bildet diese Kurve ab - nicht eine Rampe.
        """
        if anteil < 0.18:
            return 0.45 + 0.30 * (anteil / 0.18)
        if anteil < 0.62:
            return 0.75 + 0.25 * ((anteil - 0.18) / 0.44)
        if anteil < 0.72:
            return 1.00 - 0.42 * ((anteil - 0.62) / 0.10)      # Ruecknahme
        if anteil < 0.80:
            return 0.58 + 0.52 * ((anteil - 0.72) / 0.08)      # Rueckkehr
        return 1.10 - 0.18 * ((anteil - 0.80) / 0.20)

    i = 0
    nr = 0
    while i < n:
        name, toene = AKKORDE[nr % len(AKKORDE)]
        laenge = takt * 2
        anteil = i / n
        st = intensitaet(anteil)
        # Lage: unten anfangen, in der zweiten Haelfte eine Oktave dazu
        wahl = list(toene) if anteil > 0.18 else list(toene[:2])
        if anteil > 0.78:
            wahl = wahl + [toene[-1] + 12]
        for j, m in enumerate(wahl):
            p = (0.50 if j == 0 else 0.32) * st
            if m >= 69:
                p *= 0.6                      # hohe Lage zurueckhalten
            note = streicher(m, laenge + 1.4, p, glanz=glanz * min(1.0, 0.5 + st))
            platz = min(len(note), len(pad) - i)
            pad[i:i + platz] += note[:platz]
        # Figur: ab 30 %, acht Schritte je Akkord, in der Ruecknahme aus
        if anteil > 0.30 and not 0.62 <= anteil < 0.74:
            grund = toene[0] + 12
            schritt = laenge / len(FIGUR)
            for k, iv in enumerate(FIGUR):
                if iv is None:
                    continue
                j0 = i + int(k * schritt * SR)
                if j0 >= len(fig) - 1:
                    continue
                note = figur(grund + iv, min(2.0, schritt * 1.8), 0.115 * st)
                platz = min(len(note), len(fig) - j0)
                fig[j0:j0 + platz] += note[:platz]
        nr += 1
        i += int(laenge * SR)

    # Oberstimme: eine gehaltene Linie je Takt, erst ab einem Fuenftel
    schritt = int(takt * SR)
    start = int(n * 0.20)
    k = 0
    i = start - (start % schritt)
    while i < n:
        m = MELODIE[k % len(MELODIE)]
        if m is not None:
            st = intensitaet(i / n)
            note = figur(m, 3.4, 0.17 * st)
            platz = min(len(note), len(mel) - i)
            mel[i:i + platz] += note[:platz]
        k += 1
        i += schritt

    x = pad + mel + fig
    # Die Eckfrequenz folgt dem Glanz: bei 0 dunkel wie Mom's Got Work
    # (1,5 % in 600-1200 Hz), bei 1 offen Richtung In This Shirt (12,3 %).
    x = tiefpass(x, 2600.0 + 4600.0 * glanz, 2)
    x = hall(x)
    x = x[:n]
    ein = int(2.5 * SR); aus = int(4.0 * SR)
    x[:ein] *= np.linspace(0, 1, ein) ** 1.5
    x[-aus:] *= np.linspace(1, 0, aus) ** 1.2
    x /= np.max(np.abs(x)) + 1e-9
    return x * 0.72


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dauer", type=float, default=75.0)
    ap.add_argument("--takt", type=float, default=4.6, help="Sekunden je Takt")
    ap.add_argument("--glanz", type=float, default=0.6,
                    help="0 = dunkel wie Mom's Got Work, 1 = Luft wie In This Shirt")
    ap.add_argument("--aus", required=True)
    a = ap.parse_args()
    x = bauen(a.dauer, a.takt, a.glanz)
    st = np.stack([x, np.roll(x, 311)], axis=1)      # minimale Breite
    st /= np.max(np.abs(st)) + 1e-9
    st *= 0.72
    with wave.open(a.aus, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    print(f"  {a.dauer:.1f} s, d-Moll, {a.takt:.1f} s je Takt -> {a.aus}")


if __name__ == "__main__":
    main()
