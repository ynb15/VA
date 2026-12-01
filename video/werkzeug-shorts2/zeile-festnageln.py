#!/usr/bin/env python3
"""Untertitel mit FESTEM linken Rand brennen statt zentriert.

Warum: zentriert springt die Zeile waagerecht, weil jede Einblendung anders
breit ist. Am 1.12. in der Totale des Meaningful-Shorts gemessen —
"ABOUT THAT NO" beginnt bei x=225, "MY LIFE IN" bei x=405: **180 px Versatz,
mehrmals pro Sekunde.** Senkrecht stand die Zeile da schon still (y=841 in
jedem Bild nachgemessen); es war allein die Breite.

Vor dunklem Hemd faellt das kaum auf, vor dem hellen unruhigen Hintergrund
der Totale sehr. Seine Ansage dazu: "in der Totale springt die Schrift
immer noch."

`shorts-render.py` setzt `\\an8\\pos(W/2, y)` fest und gehoert Shorts I —
wird nicht angefasst. Dieses Werkzeug IMPORTIERT dessen Untertitel-Logik
(wie kino-shorts2.py), laesst sie die ASS bauen, ersetzt darin nur die
Verankerung und brennt sie auf ein Bild, das ohne Untertitel gerendert
wurde.

    python3 -I zeile-festnageln.py <bild-ohne-text.mp4> <schnitt.mp4> \
            <zeile> <ziel.mp4> [--korrekturen DATEI] [--model M] [--tempo T]
"""
import argparse, importlib.util, os, re, subprocess, sys, tempfile
from pathlib import Path

HIER = Path(__file__).resolve().parent


def renderer():
    pfad = HIER.parent / "shorts-render.py"
    spec = importlib.util.spec_from_file_location("shorts_render", pfad)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bild"); ap.add_argument("schnitt")
    ap.add_argument("zeile", type=int); ap.add_argument("ziel")
    ap.add_argument("--korrekturen", default=None)
    ap.add_argument("--model", default="large-v3")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--tempo", type=float, default=1.2)
    ap.add_argument("--worte", type=int, default=3)
    ap.add_argument("--rand", type=int, default=None,
                    help="linker Rand in px; ohne Angabe wird die BREITESTE "
                         "Einblendung zentriert und alle anderen linksbuendig "
                         "daran ausgerichtet")
    ap.add_argument("--srt-out", default=None)
    a = ap.parse_args()
    SR = renderer()

    paare = SR.korrekturen_lesen(a.korrekturen)
    cues, lang = SR.whisper_cues(a.schnitt, a.model, a.lang, worte=a.worte,
                                 paare=paare)
    cues = [{**c, "lippe": a.zeile} for c in cues]
    print(f"  {len(cues)} Einblendungen, Sprache {lang}, Zeile {a.zeile}")
    if a.srt_out:
        SR.cues_als_srt(cues, a.srt_out, tempo=a.tempo)

    breiten = [SR._breite_px(" ".join(SR._anzeige(w["t"], True)
                                      for w in c["woerter"])) for c in cues]
    breit = max(breiten)
    rand = a.rand if a.rand is not None else max(40, int((SR.W - breit) / 2))
    print(f"  breiteste Einblendung {breit:.0f} px -> linker Rand {rand} px, "
          f"rechtes Ende hoechstens {rand + breit:.0f} px")

    with tempfile.TemporaryDirectory() as td:
        ass = os.path.join(td, "cap.ass")
        SR.build_ass(cues, ass, tempo=a.tempo)
        text = Path(ass).read_text(encoding="utf-8")
        # Nur die Verankerung tauschen: zentriert an der Oberkante (\an8)
        # wird linksbuendig an der Oberkante (\an7). \an4 waere senkrecht
        # mittig und wuerde die Zeile um die halbe Schrifthoehe anheben.
        neu, n = re.subn(r"\\an8\\pos\((\d+),(\d+)\)",
                         lambda m: rf"\an7\pos({rand},{m.group(2)})", text)
        print(f"  {n} Zeilen von zentriert auf linksbuendig umgestellt")
        Path(ass).write_text(neu, encoding="utf-8")
        filt = "subtitles=" + ass.replace(":", r"\:")
        if getattr(SR, "FONT_DATEI", None):
            filt += ":fontsdir=" + str(SR.FONT_ORDNER).replace(":", r"\:")
        subprocess.run([SR.FFMPEG, "-y", "-v", "error", "-i", a.bild,
                        "-vf", filt, "-c:v", "libx264", "-preset", "medium",
                        "-crf", "20", "-pix_fmt", "yuv420p",
                        "-c:a", "copy", "-movflags", "+faststart", a.ziel],
                       check=True)
    print(f"  {a.ziel} — {os.path.getsize(a.ziel)/1e6:.1f} MB")


if __name__ == "__main__":
    main()
