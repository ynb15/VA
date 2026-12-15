"""Nur eine Strecke des Shorts rendern — zum Pruefen einer einzelnen Stelle.

Sein Einwand vom 15.12.: „wenn es jetzt jedes Mal 20 Minuten braucht, bis das
Video neu fertig ist, das funktioniert nicht." Gemessen auf der Arbeitskiste
(4 Kerne, 1:49-Short):

    Endfassung komplett, 1080x1920, preset medium   3:17
    Vorschau komplett, 540x960, ultrafast           1:04
    Strecke von 14 s als Vorschau                   0:22

Darum: Rueckfragen zu einer Stelle beantwortet die Strecke, nicht der ganze
Film. Fenster, Plan und Einblendungen werden auf die Strecke beschnitten und
verschoben, gerendert wird als Vorschau (mit Band im Bild — nie zur Abnahme).

    python3 video/vorschau-ausschnitt.py --von 18 --bis 32 \
        --src fenster.mkv --plan plan.json --cues short-cues-neu.json --tempo 1.1

`--von/--bis` sind Sekunden im FERTIGEN Short, so wie er sie nennt.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--von", type=float, required=True,
                    help="Sekunde im fertigen Short")
    ap.add_argument("--bis", type=float, required=True)
    ap.add_argument("--src", default="fenster.mkv")
    ap.add_argument("--plan", default="plan.json")
    ap.add_argument("--cues", default="short-cues-neu.json")
    ap.add_argument("--tempo", type=float, default=1.1)
    ap.add_argument("--worte", type=int, default=3)
    ap.add_argument("--logo", default=str(HIER / "marke/ynb-logo-weiss.png"))
    ap.add_argument("--logo-hoehe", type=float, default=0.91)
    ap.add_argument("--out", default="vorschau-ausschnitt.mp4")
    a = ap.parse_args()

    # Fensterzeit = Short-Zeit mal Tempo.
    von, bis = a.von * a.tempo, a.bis * a.tempo
    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    cues = json.loads(Path(a.cues).read_text(encoding="utf-8"))
    quelle = plan.get("quelle") or a.src

    # Bildgenau schneiden heisst neu kodieren; crf 12 veryfast kostet Sekunden
    # und ist vom Original nicht zu unterscheiden.
    subprocess.run(["ffmpeg", "-y", "-v", "error",
                    "-ss", f"{von:.4f}", "-t", f"{bis - von:.4f}",
                    "-i", quelle, "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "12", "-c:a", "flac", "ausschnitt-roh.mkv"],
                   check=True)

    einst = []
    for e in plan["einstellungen"]:
        s, t = max(e["start"], von), min(e["ende"], bis)
        if t - s > 0.04:
            einst.append({**e, "start": round(s - von, 4),
                          "ende": round(t - von, 4)})
    Path("ausschnitt-plan.json").write_text(json.dumps(
        {"quelle": "ausschnitt-roh.mkv", "einstellungen": einst}, indent=1))

    teil = []
    for c in cues:
        if c["end"] <= von or c["start"] >= bis:
            continue
        teil.append({**c, "start": round(c["start"] - von, 4),
                     "end": round(c["end"] - von, 4),
                     "woerter": [{**w, "start": round(w["start"] - von, 4),
                                  "end": round(w["end"] - von, 4)}
                                 for w in (c.get("woerter") or [])]})
    Path("ausschnitt-cues.json").write_text(
        json.dumps(teil, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"Strecke {a.von:.1f}-{a.bis:.1f} s: {len(einst)} Einstellungen, "
          f"{len(teil)} Einblendungen")
    subprocess.run([sys.executable, str(HIER / "shorts-render.py"),
                    "--src", "ausschnitt-roh.mkv",
                    "--plan", "ausschnitt-plan.json",
                    "--out", a.out, "--vorschau",
                    "--tempo", str(a.tempo), "--worte", str(a.worte),
                    "--logo", a.logo, "--logo-hoehe", str(a.logo_hoehe),
                    "--cues-in", "ausschnitt-cues.json"], check=True)


if __name__ == "__main__":
    main()
