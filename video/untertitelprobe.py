#!/usr/bin/env python3
"""Sitzt jede Einblendung am gesprochenen Wort? Vor dem Rendern.

Seine Ansage vom 08.12.2026, nachdem er vier Stellen selbst finden musste:
*„Ja, das sind ziemlich dilettantische Fehler und sowas fuckt mich ab, so
dass ich dich immer wieder darauf hinweisen muss. Das kann nicht sein. Wir
müssen hier was ändern. Wie kann das immer wieder passieren?"*

Die Antwort: `video/abnahme.py` prueft Format, Ton, Laufzeit, Dateinamen,
Musikbett und Outro — aber **nichts zur Schrift**. Ob ein Wort dann steht,
wenn es gesprochen wird, hat nie jemand gemessen. Es wurde angesehen, und
beim Ansehen faellt eine Einblendung von 0,32 s nicht auf, weil man ja weiss,
was dort steht.

Gemessen wird gegen den Ton, nicht gegen das Auge:

* **Standzeit** — unter `--min-standzeit` ist nicht lesbar. (Seine Punkte
  *„0:38 important ist einfach abgeschnitten"* und *„1:22 life ist auch
  einfach zu frueh abgeschnitten"*: 0,32 s und 0,26 s.)
* **Beginn in der Stille** — Whisper dehnt ein Wort nach einer Pause
  rueckwaerts, dann fliegt die Schrift vor dem Wort herein. (Sein Punkt
  *„0:21 reistance kommt viel zu frueh reingeflogen"*: 1,12 s vor dem Wort.)
* **Schluss mitten im Wort** — die Schrift verschwindet, waehrend er noch
  spricht.
* **Wortwiederholung** — ein Versprecher steht sonst im Bild. (Sein Punkt
  *„0:04 they will keep ist ein Versprecher"*: *„the boys, they will keep,
  they will burn the village"*.)

    python3 video/untertitelprobe.py vorlage.mp4 [--tempo 1.2] [--korrekturen L]

Rueckgabe 1, sobald ein Befund vorliegt. Die Zeiten werden in Vorlagenzeit
UND in der Zeit des fertigen Shorts ausgegeben, damit seine Angabe („0:21")
ohne Umrechnen zu finden ist.
"""
import argparse
import importlib.util
import os
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))


def modul_laden(name, datei):
    pfad = os.path.join(HIER, datei)
    spec = importlib.util.spec_from_file_location(name, pfad)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def renderer_laden():
    return modul_laden("shorts_render", "shorts-render.py")


def pegelkurve(pfad, ffmpeg, schritt=0.01):
    """Pegel je `schritt` Sekunden und die Sprechschwelle des Materials."""
    import numpy as np
    roh = subprocess.run([ffmpeg, "-nostdin", "-v", "quiet", "-i", pfad,
                          "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True).stdout
    if not roh:
        raise SystemExit(f"Tonspur nicht lesbar: {pfad}")
    x = np.frombuffer(roh, dtype=np.float32)
    n = int(16000 * schritt)
    f = x[:len(x) // n * n].reshape(-1, n)
    db = 20 * np.log10(np.maximum(np.sqrt((f ** 2).mean(axis=1)), 1e-9))
    boden = float(np.percentile(db, 5))
    laut = float(np.percentile(db, 85))
    return db, min(boden + 12.0, laut - 18.0), schritt


def mmss(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main():
    ap = argparse.ArgumentParser(
        description="Einblendungen gegen den Ton pruefen, vor dem Rendern.")
    ap.add_argument("vorlage", help="die geschnittene Vorlage bei Tempo 1,0")
    ap.add_argument("--tempo", type=float, default=1.0,
                    help="damit die Befunde auch in Short-Zeit dastehen")
    ap.add_argument("--model", default="large-v3")
    ap.add_argument("--lang", default=None)
    ap.add_argument("--worte", type=int, default=2)
    ap.add_argument("--pause", type=float, default=0.45)
    ap.add_argument("--korrekturen", default=None)
    ap.add_argument("--min-standzeit", type=float, default=0.55)
    ap.add_argument("--vor-grenze", type=float, default=0.20,
                    help="so lange darf eine Einblendung vor dem Wort stehen")
    a = ap.parse_args()

    SR = renderer_laden()
    K = modul_laden("kino_shorts2", "kino-shorts2.py")
    paare = SR.korrekturen_lesen(a.korrekturen)
    cues, lang = SR.whisper_cues(a.vorlage, a.model, a.lang, worte=a.worte,
                                 paare=paare, pause=a.pause)
    # Gemessen wird, was ins Bild kommt — nicht, was Whisper roh ausgibt.
    # Die erste Fassung prueffte die Rohausgabe und meldete am 09.12. zehn
    # Befunde, von denen acht die Schichten danach laengst behoben hatten
    # („person" 0,46 s wurde zu „BECOME A NEW PERSON" 0,92 s). Eine Probe,
    # die Behobenes meldet, wird nicht gelesen. Darum hier dieselbe Kette
    # wie im Renderer, mit derselben Schwelle.
    db, schwelle, schritt = K.sprechfenster(a.vorlage)
    cues, _, _ = K.worte_am_ton(cues, db, schwelle, schritt)
    cues, _ = K.wortenden_nachziehen(cues, db, schwelle, schritt)
    cues = K.an_stille_trennen(cues, db, schwelle, schritt)
    cues, _ = K.satzteil_umhaengen(cues)
    cues, _ = K.gruende_nachmessen(cues, db, schwelle, schritt)
    min_vorlage = a.min_standzeit * a.tempo
    cues = K.kurze_zusammenfassen(cues, min_vorlage, db, schwelle, schritt)
    cues = K.cues_nachbessern(cues, db, schwelle, schritt,
                              min_dauer=min_vorlage)
    cues, _ = K.loecher_schliessen(cues)
    print(f"Untertitelprobe {os.path.basename(a.vorlage)} — "
          f"{len(cues)} Einblendungen wie im Bild, Sprache {lang}, "
          f"Sprechschwelle {schwelle:.1f} dB")

    def ueber(t):
        i = int(t / schritt)
        return 0 <= i < len(db) and db[i] > schwelle

    befunde = []

    def erste_stille(von, bis, mindest=0.28):
        """Laengste Stille im Fenster, in Sekunden, und wo sie beginnt."""
        i, j = int(von / schritt), int(bis / schritt)
        lauf = best = 0
        start = None
        for k in range(i, min(j, len(db))):
            if db[k] <= schwelle:
                lauf += 1
                if lauf > best:
                    best, start = lauf, (k - lauf + 1) * schritt
            else:
                lauf = 0
        d = best * schritt
        return (d, start) if d >= mindest else (0.0, None)

    for k, c in enumerate(cues):
        s, e = c["start"], c["end"]
        naechster = cues[k + 1]["start"] if k + 1 < len(cues) else e + 9.9
        luft = naechster - e            # Platz bis zur naechsten Einblendung
        wo = f"{mmss(s)} (Short {mmss(s / a.tempo)})"

        # 1. Standzeit — nur melden, wenn Platz zum Verlaengern da ist.
        #    Bei fliessender Rede sind zwei Woerter manchmal in 0,3 s
        #    gesprochen; dann ist die kurze Standzeit kein Fehler, sondern
        #    die Folge der Zwei-Wort-Vorgabe, und Verlaengern wuerde die
        #    naechste Einblendung ueberschreiben.
        # Die Grenze gilt im fertigen Short, die Zeiten hier stehen in
        # Vorlagenzeit — bei Tempo 1,2 waeren 0,55 s im Bild nur 0,46 s.
        if e - s < min_vorlage and luft > 0.08:
            befunde.append(("Standzeit", wo, c["text"],
                            f"{e - s:.2f}s, {luft:.2f}s Platz waere da"))

        # 2. Beginn zu frueh. Nicht am Pegel bei `start` messen — ein
        #    ausklingendes Wort davor haelt den Pegel oben. Entscheidend
        #    ist, ob INNERHALB des ersten Wortes eine Stille liegt: dann hat
        #    Whisper das Wort rueckwaerts in die Pause gedehnt. Genau so
        #    bekam „Resistance" 1,12 s, obwohl es kuerzer gesprochen ist.
        w0 = c["woerter"][0]
        d, wann = erste_stille(w0["start"], w0["end"])
        if d and wann is not None and wann - w0["start"] < 0.30:
            befunde.append(("Beginn zu frueh", wo, c["text"],
                            f"{d:.2f}s Stille im ersten Wort"))

        # 3. Schluss mitten im Wort — nur dann ein Fehler, wenn danach eine
        #    Luecke kommt. Schliesst die naechste Einblendung direkt an,
        #    uebernimmt sie, und es steht nichts leer.
        if luft > 0.20 and ueber(e) and ueber(e + 0.06):
            befunde.append(("Schluss mitten im Wort", wo, c["text"],
                            f"er spricht weiter, dann {luft:.2f}s nichts"))

    # 4. Wortwiederholung. Auch mit Versatz suchen: ein Versprecher wird
    #    selten Wort fuer Wort wiederholt, sondern abgebrochen und neu
    #    angesetzt — „they will keep, they will burn". Der gemeinsame Teil
    #    ist „they will", dazwischen steht das abgebrochene Wort.
    worte = [(w["t"].strip(" ,.?!").lower(), w["start"], w["end"])
             for c in cues for w in c["woerter"]]
    gemeldet = set()
    for n in (4, 3, 2):
        for i in range(len(worte) - 2 * n):
            folge = [w[0] for w in worte[i:i + n]]
            if len(" ".join(folge)) <= 6:
                continue
            for j in range(i + n, min(i + n + 3, len(worte) - n + 1)):
                if [w[0] for w in worte[j:j + n]] != folge:
                    continue
                if worte[j][1] - worte[i + n - 1][2] > 1.5:
                    continue
                if any(abs(worte[i][1] - g) < 1.0 for g in gemeldet):
                    continue
                gemeldet.add(worte[i][1])
                dazwischen = " ".join(w[0] for w in worte[i + n:j]) or "—"
                s0 = worte[i][1]
                befunde.append(
                    ("Wortwiederholung",
                     f"{mmss(s0)} (Short {mmss(s0 / a.tempo)})",
                     " ".join(folge) + f"  [dazwischen: {dazwischen}]",
                     f"Versprecher? Schnitt {worte[i + n - 1][2]:.2f}"
                     f"-{worte[j][1]:.2f} pruefen"))
                break

    befunde.sort(key=lambda b: b[1])
    if not befunde:
        print("  ok    nichts gefunden")
        return 0
    art_breit = max(len(b[0]) for b in befunde)
    for art, wo, text, warum in befunde:
        print(f"  FUND  {art:{art_breit}s}  {wo:22s}  "
              f"{text[:28]:28s}  {warum}")
    print(f"\n{len(befunde)} Befunde. Jeder gehoert geprueft, bevor "
          f"gerendert wird.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
