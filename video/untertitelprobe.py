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


def renderer_laden():
    pfad = os.path.join(HIER, "shorts-render.py")
    spec = importlib.util.spec_from_file_location("shorts_render", pfad)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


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
    paare = SR.korrekturen_lesen(a.korrekturen)
    cues, lang = SR.whisper_cues(a.vorlage, a.model, a.lang, worte=a.worte,
                                 paare=paare, pause=a.pause)
    db, schwelle, schritt = pegelkurve(a.vorlage, SR.FFMPEG)
    print(f"Untertitelprobe {os.path.basename(a.vorlage)} — "
          f"{len(cues)} Einblendungen, Sprache {lang}, "
          f"Sprechschwelle {schwelle:.1f} dB")

    def ueber(t):
        i = int(t / schritt)
        return 0 <= i < len(db) and db[i] > schwelle

    befunde = []

    for k, c in enumerate(cues):
        s, e = c["start"], c["end"]
        wo = f"{mmss(s)} (Short {mmss(s / a.tempo)})"
        if e - s < a.min_standzeit:
            befunde.append(("Standzeit", wo, c["text"],
                            f"{e - s:.2f}s, noetig {a.min_standzeit:.2f}s"))
        if not ueber(s):
            # wie lange steht sie vor dem ersten Ton?
            t, grenze = s, s + 1.5
            while t < grenze and not ueber(t):
                t += schritt
            if t < grenze and t - s > a.vor_grenze:
                befunde.append(("Beginn in der Stille", wo, c["text"],
                                f"{t - s:.2f}s vor dem Wort"))
        if ueber(e) and ueber(e + 0.06):
            befunde.append(("Schluss mitten im Wort", wo, c["text"],
                            "er spricht beim Verschwinden noch"))

    # Wortwiederholungen: derselbe Wortlaut zweimal dicht hintereinander.
    worte = [(w["t"].strip(" ,.?!").lower(), w["start"], w["end"])
             for c in cues for w in c["woerter"]]
    for n in (3, 2):
        i = 0
        while i + 2 * n <= len(worte):
            a1 = [w[0] for w in worte[i:i + n]]
            a2 = [w[0] for w in worte[i + n:i + 2 * n]]
            luecke = worte[i + n][1] - worte[i + n - 1][2]
            if a1 == a2 and luecke < 1.2 and len(" ".join(a1)) > 6:
                s = worte[i][1]
                befunde.append(("Wortwiederholung",
                                f"{mmss(s)} (Short {mmss(s / a.tempo)})",
                                " ".join(a1) + " / " + " ".join(a2),
                                "Versprecher? Zum Schnitt vorschlagen"))
                i += 2 * n
            else:
                i += 1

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
