#!/usr/bin/env python3
"""Wie lange steht jede Einstellung im fertigen Short?

Seine Ansage vom 09.12.2026:

    „Du musst irgendwie eine Regel erstellen, dass eine Szene mindestens
    2 Sekunden laufen muss. Da sind Szenen drin, die blitzen für eine
    Millisekunde auf und das ist anstrengend."

Gemessen wird am gebauten Bild, nicht an der Quelle. Das ist der
Unterschied: ein Block kann sauber auf zwei lange Einstellungen gelegt
sein und im Short trotzdem ein Aufblitzen zeigen, weil der Schnitt der
Quelle 0,4 s vor der Blockgrenze liegt. Die Szenenerkennung der Quelle
hilft beim Planen, entscheiden kann nur das Ergebnis.

    python3 video/szenenlaenge.py bild.mp4 [--mindest 2.0] [--tempo 1.2]

Rueckgabe 1, sobald eine Einstellung kuerzer steht als `--mindest`.
"""
import argparse
import re
import subprocess
import sys


def wechsel(pfad, schwelle=0.25):
    """Zeitpunkte der Einstellungswechsel, in Sekunden."""
    roh = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-i", pfad,
         "-vf", f"select='gt(scene,{schwelle})',metadata=print:file=-",
         "-an", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    aus = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-i", pfad,
         "-vf", f"select='gt(scene,{schwelle})',metadata=print:file=-",
         "-an", "-f", "null", "-"],
        capture_output=True, text=True).stdout
    return [float(m) for m in re.findall(r"pts_time:([0-9.]+)", aus + roh)]


def dauer(pfad):
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", pfad], capture_output=True, text=True).stdout.strip())


def main():
    ap = argparse.ArgumentParser(
        description="Einstellungslaengen im gebauten Bild pruefen.")
    ap.add_argument("bild", help="die gebaute Bildspur")
    ap.add_argument("--mindest", type=float, default=2.0,
                    help="kuerzeste Standzeit einer Einstellung im Short")
    ap.add_argument("--tempo", type=float, default=1.0,
                    help="falls die Datei noch auf Tempo 1,0 laeuft")
    ap.add_argument("--schwelle", type=float, default=0.25)
    a = ap.parse_args()

    ts = [0.0] + sorted(set(wechsel(a.bild, a.schwelle))) + [dauer(a.bild)]
    kurz = []
    print(f"Einstellungen in {a.bild} (Short-Zeit, Tempo {a.tempo}):")
    for i in range(len(ts) - 1):
        d = (ts[i + 1] - ts[i]) / a.tempo
        v, b = ts[i] / a.tempo, ts[i + 1] / a.tempo
        mark = ""
        if d < a.mindest:
            kurz.append((v, d))
            mark = "  <-- blitzt auf"
        print(f"  {v:6.2f}-{b:6.2f}  {d:5.2f}s{mark}")
    if kurz:
        print(f"\n{len(kurz)} Einstellung(en) unter {a.mindest:.1f}s:")
        for v, d in kurz:
            print(f"  {v//60:.0f}:{v%60:05.2f}  {d:.2f}s")
        return 1
    print(f"\nKeine Einstellung unter {a.mindest:.1f}s.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
