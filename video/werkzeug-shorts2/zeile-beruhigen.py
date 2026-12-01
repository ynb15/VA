#!/usr/bin/env python3
"""Untertitel ZENTRIERT lassen und trotzdem ruhig stellen.

Das Problem, am 1.12. am Meaningful-Short auf schwarzem Grund gemessen
(also ohne Stoerung durch den Hintergrund):

  Die zentrierte Zeile steht senkrecht und in der Mitte voellig still —
  Mitte 539-540 bei 104 Einblendungen, Oberkante 854. Daran liegt es NICHT.

  Was wandert, sind die RAENDER, weil die Einblendungen verschieden breit
  sind: 122 bis 772 px. Bei zentrierter Zeile heisst das, der linke Rand
  springt zwischen 154 und 479 px — **325 px**. Vor dunklem Hintergrund
  faellt das kaum auf, vor der hellen Totale sehr.

  Die Ausreisser sind die Einblendungen aus EINEM Wort: "OF" misst 122 px,
  die naechste Zeile 700. 18 von 104.

Der Fehlversuch davor: linksbuendig setzen. Damit steht der linke Rand zwar
fest, aber die ganze Schrift sitzt nicht mehr mittig — und das ist der
abgenommene Stand. Seine Ansage: "jetzt ist die ganze Schrift auf einmal
nicht mehr zentral."

Richtig ist: zentriert BLEIBEN und die schmalen Einblendungen beseitigen.
Dieses Werkzeug importiert die Untertitel-Logik aus `shorts-render.py`
(wie kino-shorts2.py) — Whisper, Korrekturliste, Packen, wortweise
Hervorhebung bleiben unveraendert — und legt davor nur einen Durchgang,
der zu schmale Einblendungen mit dem Nachbarn verschmilzt, solange die
Zeile noch passt. `shorts-render.py` wird nicht angefasst.

    python3 -I zeile-beruhigen.py <bild-ohne-text.mp4> <schnitt.mp4> \
            <zeile> <ziel.mp4> [--mindestbreite PX] [--korrekturen DATEI]
"""
import argparse, importlib.util, os, subprocess, tempfile
from pathlib import Path

HIER = Path(__file__).resolve().parent


def renderer():
    spec = importlib.util.spec_from_file_location(
        "shorts_render", HIER.parent / "shorts-render.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def breite(SR, c):
    return SR._breite_px(" ".join(SR._anzeige(w["t"], True) for w in c["woerter"]))


def verschmelzen(SR, cues, mindest, hoechst):
    """Zu schmale Einblendungen mit dem Nachbarn zusammenlegen.

    Zusammenlegen heisst nur: mehr Woerter gleichzeitig im Bild. Die gelbe
    Hervorhebung folgt weiter dem gesprochenen Wort, der Gleichlauf bleibt.
    Nicht ueber eine Luecke von mehr als 0,6 s hinweg — sonst stuende die
    Zeile ueber einer Sprechpause.
    """
    cues = [dict(c) for c in cues]
    geaendert = True
    while geaendert:
        geaendert = False
        for i, c in enumerate(cues):
            if breite(SR, c) >= mindest:
                continue
            kand = []
            if i + 1 < len(cues) and cues[i+1]["start"] - c["end"] <= 0.6:
                kand.append(i + 1)
            if i > 0 and c["start"] - cues[i-1]["end"] <= 0.6:
                kand.append(i - 1)
            best = None
            for j in kand:
                a, b = (i, j) if j > i else (j, i)
                neu = {"start": cues[a]["start"], "end": cues[b]["end"],
                       "woerter": cues[a]["woerter"] + cues[b]["woerter"],
                       "grund": cues[b].get("grund", "voll"),
                       "lippe": c.get("lippe")}
                neu["text"] = " ".join(w["t"] for w in neu["woerter"])
                bw = breite(SR, neu)
                if bw <= hoechst and (best is None or bw < best[0]):
                    best = (bw, a, b, neu)
            if best:
                _, a, b, neu = best
                cues[a:b+1] = [neu]
                geaendert = True
                break
    return cues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bild"); ap.add_argument("schnitt")
    ap.add_argument("zeile", type=int); ap.add_argument("ziel")
    ap.add_argument("--korrekturen", default=None)
    ap.add_argument("--model", default="large-v3")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--tempo", type=float, default=1.2)
    ap.add_argument("--worte", type=int, default=3)
    ap.add_argument("--mindestbreite", type=int, default=380)
    ap.add_argument("--srt-out", default=None)
    a = ap.parse_args()
    SR = renderer()

    paare = SR.korrekturen_lesen(a.korrekturen)
    cues, lang = SR.whisper_cues(a.schnitt, a.model, a.lang, worte=a.worte,
                                 paare=paare)
    cues = [{**c, "lippe": a.zeile} for c in cues]
    vor = [breite(SR, c) for c in cues]
    cues = verschmelzen(SR, cues, a.mindestbreite, SR.MAX_BREITE)
    nach = [breite(SR, c) for c in cues]
    def rand(bs): return (540 - max(bs) / 2, 540 - min(bs) / 2)
    r1, r2 = rand(vor), rand(nach)
    print(f"  vorher:  {len(vor):3d} Einblendungen, Breite {min(vor):.0f}-{max(vor):.0f} px, "
          f"linker Rand {r1[0]:.0f}-{r1[1]:.0f} -> wandert {r1[1]-r1[0]:.0f} px")
    print(f"  nachher: {len(nach):3d} Einblendungen, Breite {min(nach):.0f}-{max(nach):.0f} px, "
          f"linker Rand {r2[0]:.0f}-{r2[1]:.0f} -> wandert {r2[1]-r2[0]:.0f} px")
    if a.srt_out:
        SR.cues_als_srt(cues, a.srt_out, tempo=a.tempo)

    with tempfile.TemporaryDirectory() as td:
        ass = os.path.join(td, "cap.ass")
        SR.build_ass(cues, ass, tempo=a.tempo)
        filt = "subtitles=" + ass.replace(":", r"\:")
        if getattr(SR, "FONT_DATEI", None):
            filt += ":fontsdir=" + str(SR.FONT_ORDNER).replace(":", r"\:")
        subprocess.run([SR.FFMPEG, "-y", "-v", "error", "-i", a.bild,
                        "-vf", filt, "-c:v", "libx264", "-preset", "medium",
                        "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy",
                        "-movflags", "+faststart", a.ziel], check=True)
    print(f"  {a.ziel} — {os.path.getsize(a.ziel)/1e6:.1f} MB")


if __name__ == "__main__":
    main()
