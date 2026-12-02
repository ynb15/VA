#!/usr/bin/env python3
"""Vollbild-Short bauen — der alte Stand, mit allem, was bis 2.12. gelernt ist.

    python3 -I vollbild-strecke.py <aufbau.json> <master.mp4> <arbeitsordner> <kurzname>

`aufbau.json`: {"wechsel": [Kamerawechsel im Master],
                "teile": [[von, bis, "Y"|"R", "Text"], ...]}

Was hier drinsteckt, jedes Stueck aus einem Fehler:

1. SCHNITTGRENZEN gehoeren aus large-v3, nicht aus medium. medium setzt
   "I" und "love" auf dieselbe Millisekunde; ein Schnitt darauf lag 0,16 s
   MITTEN IM WORT und klang doppelt. (1.12.)

2. NIE AUF DEM LETZTEN WORT SCHNEIDEN. Ein Wort direkt an der Schnittkante
   faellt aus dem Transkript — "advice" endete 0,04 s vor dem Schnitt und
   fehlte ganz. Mindestens 0,3 s Luft. (1.12.)

3. EINZELBILDER, NICHT SEKUNDEN. Stuecklaengen aus ffprobe kommen auf
   0,01 s gerundet; ueber vierzehn Stuecke sind das 2 Bilder Drift, und
   genau so lange liegt der neue Beschnitt auf altem Material. Jedes Stueck
   bekommt eine feste Bildzahl. (2.12.)

4. BESCHNITT PRO KAMERA, nicht pro Stueck. Das Kinn je Stueck zu messen
   laesst die Zeile mit dem Sprecher wandern. Gesichtsfunde bis 40 px
   Abstand sind dieselbe Kamera und bekommen EINEN Beschnitt. (1./2.12.)

5. EINE ZEILE FUER DEN GANZEN SHORT, unter dem tiefsten Kinn. Senkrecht
   steht sie damit still; dass die Raender mit der Textbreite wandern,
   laesst sich bei zentrierter Zeile nicht beheben. Linksbuendig ist KEINE
   Loesung — dann sitzt die Schrift nicht mehr mittig. (2.12.)

6. GESICHT NICHT MITTELN. In der Totale liegen zwei Gesichter weit
   auseinander; der Mittelwert landet auf dem Tisch. Nach Sprecherseite
   waehlen. Und Schwelle 0,88, sonst ist die Akustikschaumplatte bei
   (147,192) ein 350-px-Gesicht. (28.11./1.12.)
"""
import json, os, re, subprocess, sys
from pathlib import Path
import cv2, numpy as np, imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
HIER = Path(__file__).resolve().parent
MODELL = HIER / "yunet.onnx"
GUETE, GLEICHE_KAMERA = 0.88, 40
SEITE, FPS = 608, 30


def gesicht(datei, a, b, wer, erk):
    alle = []
    for f in (0.15, 0.35, 0.5, 0.65, 0.85):
        t = a + (b - a) * f
        subprocess.run([FF, "-v", "error", "-ss", f"{t:.3f}", "-i", datei,
                        "-frames:v", "1", "-y", "/tmp/vb.png"], check=True)
        im = cv2.imread("/tmp/vb.png")
        erk.setInputSize((im.shape[1], im.shape[0]))
        _, fc = erk.detect(im)
        if fc is not None:
            alle += [(r[0]+r[2]/2, r[1]+r[3]/2, r[2]) for r in fc if r[-1] >= GUETE]
    if not alle:
        return (960.0, 400.0, 200.0)
    xs = [v[0] for v in alle]
    if max(xs) - min(xs) > 400:                 # Totale: nach Sprecher waehlen
        ziel = min(xs) if wer == "Y" else max(xs)
        alle = [v for v in alle if abs(v[0] - ziel) <= 200]
    return tuple(float(np.mean([v[i] for v in alle])) for i in range(3))


def main():
    aufbau, master, ordner, kurz = sys.argv[1:5]
    d = json.loads(Path(aufbau).read_text(encoding="utf-8"))
    os.makedirs(ordner, exist_ok=True)
    teile = []
    for a, b, wer, t in d["teile"]:
        k = [a] + [w for w in d.get("wechsel", []) if a + 0.2 < w < b - 0.2] + [b]
        for i in range(len(k) - 1):
            teile.append((k[i], k[i+1], wer,
                          t + (f" [{i+1}]" if len(k) > 2 else "")))
    erk = cv2.FaceDetectorYN_create(str(MODELL), "", (1920, 1080), GUETE, 0.3, 5000)
    mess = [gesicht(master, a, b, wer, erk) for a, b, wer, _ in teile]

    ordn = sorted(range(len(mess)), key=lambda i: mess[i][0])
    grp = []
    for i in ordn:
        if grp and mess[i][0] - mess[grp[-1][-1]][0] <= GLEICHE_KAMERA:
            grp[-1].append(i)
        else:
            grp.append([i])
    kam = {}
    for g in grp:
        gx = float(np.mean([mess[i][0] for i in g]))
        x = int(max(0, min(1920 - SEITE, round(gx - SEITE / 2))))
        for i in g:
            kam[i] = x
        print(f"  Kamera x={x:4d}  Gesicht x {min(mess[i][0] for i in g):.0f}-"
              f"{max(mess[i][0] for i in g):.0f}  Stuecke {[i+1 for i in sorted(g)]}")
    kinn = [int(round((gy + gb/2) * 1080 / SEITE)) for _, gy, gb in mess]
    zeile = min(1700, max(kinn) + 12)
    print(f"  Kinnlagen {min(kinn)}-{max(kinn)}  ->  EINE Zeile: {zeile}")

    namen, N = [], []
    for i, (a, b, wer, t) in enumerate(teile):
        n = int(round((b - a) * FPS))
        f = f"{ordner}/{kurz}-s{i:02d}.mp4"
        subprocess.run([FF, "-v", "error", "-ss", f"{a:.4f}", "-i", master,
                        "-frames:v", str(n), "-t", f"{n/FPS:.4f}",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                        "-pix_fmt", "yuv420p", "-r", str(FPS),
                        "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                        "-ac", "2", "-y", f], check=True)
        namen.append(f); N.append(n)
        print(f"  {i+1:2d} {wer} {a:9.2f}-{b:9.2f} {b-a:6.2f}s {n:5d} Bld "
              f"x={kam[i]:4d}  {t}")
    liste = f"{ordner}/{kurz}-liste.txt"
    Path(liste).write_text("".join(f"file '{os.path.basename(n)}'\n" for n in namen))
    roh = f"{ordner}/{kurz}-roh.mp4"
    subprocess.run([FF, "-v", "error", "-f", "concat", "-safe", "0", "-i", liste,
                    "-c", "copy", "-y", roh], check=True)

    eins, cum = [], 0
    for i in range(len(teile)):
        x = kam[i]
        if eins and eins[-1]["kasten"] == f"{x}:0:{SEITE}:1080":
            cum += N[i]; eins[-1]["ende"] = round(cum/FPS, 4); continue
        eins.append({"layout": "einzel", "kasten": f"{x}:0:{SEITE}:1080",
                     "lippe": zeile, "start": round(cum/FPS, 4),
                     "ende": round((cum+N[i])/FPS, 4), "tot": False,
                     "bewegung_x": 0.5, "mitte": 0.5, "masse": 2.2})
        cum += N[i]
    eins[0]["start"] = 0.0
    plan = {"quelle": roh, "groesse": [1920, 1080], "bezugsbewegung": 2.2,
            "einstellungen": eins}
    Path(f"{ordner}/{kurz}-plan.json").write_text(json.dumps(plan, indent=1))
    print(f"  {sum(N)} Bilder = {sum(N)/FPS:.3f}s -> {sum(N)/FPS/1.2:.2f}s bei Tempo 1,2")
    print(f"  {len(eins)} Einstellungen -> {ordner}/{kurz}-plan.json")


if __name__ == "__main__":
    main()
