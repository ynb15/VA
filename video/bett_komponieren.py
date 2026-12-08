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
]
# Eine sparsame Oberstimme, Stufen aus der Tonleiter, None = Pause
MELODIE = [None, 69, 72, 69, None, 65, 69, 67, None, 62, 65, 69, None, 67, 65, 62]


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def streicher(midi, dauer, pegel=1.0):
    """Eine gestrichene Note: mehrere leicht verstimmte Stimmen, weicher Anschlag."""
    n = int(dauer * SR)
    t = np.arange(n) / SR
    f = hz(midi)
    # Vibrato, langsam und flach
    vib = 1 + 0.003 * np.sin(2 * math.pi * 4.6 * t + midi)
    s = np.zeros(n)
    for cent in (-6, 0, 7):                       # drei Stimmen, Chorus
        g = f * 2 ** (cent / 1200)
        ph = 2 * math.pi * g * np.cumsum(vib) / SR
        for k, amp in ((1, 1.0), (2, 0.42), (3, 0.20), (4, 0.09), (5, 0.04)):
            s += amp / k * np.sin(k * ph + k * midi * 0.7)
    s /= 3
    # Huellkurve: langsam auf, langsam ab, leichte Atmung in der Mitte
    an = int(min(1.4, dauer * 0.35) * SR)
    ab = int(min(2.2, dauer * 0.45) * SR)
    h = np.ones(n)
    h[:an] = np.linspace(0, 1, an) ** 1.6
    h[n - ab:] = np.linspace(1, 0, ab) ** 1.4
    h *= 1 + 0.12 * np.sin(2 * math.pi * 0.17 * t)
    return s * h * pegel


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


def tiefpass(x, eck=1800.0, ordnung=4):
    """Einfacher Tiefpass, mehrfach angewandt - haelt das Konsonantenband frei."""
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


def bauen(dauer, takt=4.6):
    n = int(dauer * SR)
    pad = np.zeros(n + SR * 4)
    mel = np.zeros(n + SR * 4)
    # Akkorde, zwei Takte je Akkord, durchlaufend
    i = 0
    nr = 0
    while i < n:
        name, toene = AKKORDE[nr % len(AKKORDE)]
        laenge = takt * 2
        # Aufbau: erst nur Grundton und Quinte, ab einem Fuenftel alle Stimmen
        anteil = i / n
        wahl = toene if anteil > 0.20 else toene[:2]
        for j, m in enumerate(wahl):
            p = 0.52 if j == 0 else 0.34
            if anteil < 0.20:
                p *= 0.75
            note = streicher(m, laenge + 1.2, p)
            pad[i:i + len(note)] += note[:len(pad) - i]
        nr += 1
        i += int(laenge * SR)
    # Melodie erst ab einem Fuenftel, eine Note je Takt
    schritt = int(takt * SR)
    start = int(n * 0.20)
    k = 0
    i = start - (start % schritt)
    while i < n:
        m = MELODIE[k % len(MELODIE)]
        if m is not None:
            note = klavier(m, 3.2, 0.19)
            mel[i:i + len(note)] += note[:len(mel) - i]
        k += 1
        i += schritt
    x = pad + mel
    x = tiefpass(x, 1800.0, 4)
    x = hall(x)
    x = x[:n]
    # Ein- und Ausblende, damit nichts knackt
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
    ap.add_argument("--aus", required=True)
    a = ap.parse_args()
    x = bauen(a.dauer, a.takt)
    st = np.stack([x, np.roll(x, 311)], axis=1)      # minimale Breite
    st /= np.max(np.abs(st)) + 1e-9
    st *= 0.72
    with wave.open(a.aus, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    print(f"  {a.dauer:.1f} s, d-Moll, {a.takt:.1f} s je Takt -> {a.aus}")


if __name__ == "__main__":
    main()
