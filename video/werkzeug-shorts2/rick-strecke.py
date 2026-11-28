#!/usr/bin/env python3
"""Ein Rick-Short vom Master bis zum fertigen Bild — die Strecke, die
Short 1 (Jealousy vs. Envy) von Hand gegangen ist, als Werkzeug.

    python3 -I rick-strecke.py <kurzname> <schnitt.json> <arbeitsordner>

Was es NICHT tut: schneiden. Die Schnittgrenzen kommen aus dem JSON und
stehen in `video/rick-jealousy-envy.md`; die bleiben Handarbeit.

Was es tut, und warum jedes Stueck davon gemessen und nicht geraten ist:

1. Fenster aus dem Master holen (drive_fenster.py).
2. EINSTELLUNGEN finden. Der Master ist mehrkamerig — im Fenster von
   Short 1 lagen sechs Einstellungen aus drei Kameras. Ein Beschnitt pro
   Sprecher waere falsch; er muss pro Einstellung sitzen.
3. GESICHT je Einstellung messen (YuNet, drei Proben). Fehltreffer unter
   `MINDESTGUETE` fliegen raus: die Akustikschaum-Platte im Studio wird
   zuverlaessig als 350-px-Gesicht bei (147,192) erkannt, Guete 0,82-0,84,
   waehrend echte Gesichter 0,91-0,95 liegen.
4. BESCHNITT so waehlen, dass das Gesicht im 980er Kasten ueberall gleich
   gross ist (ZIEL_GESICHT). Sonst springt die Groesse beim Schnitt.
5. Textstuecke auf die Einstellungen abbilden — ein Textstueck, das ueber
   einen Kameraschnitt laeuft, wird zu zwei Bildstuecken.
6. BLITZE nur dort, wo das Bild wirklich wechselt: Kamerawechsel oder eine
   herausgeschnittene Pause. Zwei Stuecke derselben Kamera, zwischen denen
   nichts fehlt, sind kein Schnitt.
"""
import json, os, subprocess, sys
from pathlib import Path
import cv2, imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
HIER = Path(__file__).resolve().parent
MASTER = "1Hwt3_c_Ifhd7onXyC8nrHIdtjwJjxdjH"
MASTER_BYTES = 15496441499
BREITE, HOEHE = 1920, 1080
KASTEN = 980
ZIEL_GESICHT = 195          # px im 980er Kasten, in jeder Einstellung gleich
MINDESTGUETE = 0.88         # darunter: Schaumstoff, nicht Gesicht
SZENE = 0.18
TEMPO = 1.2
LUECKE_BLITZ = 0.5          # ab hier ist eine entfernte Pause ein Schnitt


def lauf(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def fenster_holen(von, bis, ziel):
    if os.path.exists(ziel) and os.stat(ziel).st_blocks * 512 > 50e6:
        print(f"  {ziel} liegt schon da"); return
    lauf([sys.executable, "-I", str(HIER / "drive_fenster.py"), MASTER,
          str(MASTER_BYTES), f"{von:.0f}", f"{bis:.0f}", ziel])


def einstellungen_finden(datei, von, dauer):
    p = subprocess.run(
        [FF, "-v", "error", "-ss", f"{von:.2f}", "-i", datei, "-t", f"{dauer:.2f}",
         "-vf", f"select='gt(scene,{SZENE})',metadata=print:file=-",
         "-an", "-f", "null", "-"], capture_output=True, text=True)
    zeiten = [von + float(z.split(":")[1])
              for z in p.stdout.split() if z.startswith("pts_time:")]
    zeiten = [t for t in zeiten if von < t < von + dauer]
    kanten = [von] + sorted(zeiten) + [von + dauer]
    return [(kanten[i], kanten[i + 1]) for i in range(len(kanten) - 1)
            if kanten[i + 1] - kanten[i] > 0.4]


def gesicht_messen(datei, a, b, tmp):
    d = cv2.FaceDetectorYN_create(str(HIER / "yunet.onnx"), "",
                                  (BREITE, HOEHE), MINDESTGUETE, 0.3, 5000)
    treffer = []
    for q in (0.2, 0.5, 0.8):
        t = a + (b - a) * q
        f = f"{tmp}/probe.png"
        lauf([FF, "-v", "error", "-ss", f"{t:.2f}", "-i", datei,
              "-frames:v", "1", "-y", f])
        im = cv2.imread(f)
        d.setInputSize((im.shape[1], im.shape[0]))
        _, fc = d.detect(im)
        if fc is None:
            continue
        for r in fc:
            if r[-1] >= MINDESTGUETE:
                treffer.append((r[0] + r[2] / 2, r[1] + r[3] / 2, r[2], r[-1]))
    if not treffer:
        return None
    treffer.sort(key=lambda r: -r[2])          # groesstes echtes Gesicht
    n = max(1, len(treffer) // 3)
    aus = treffer[:n]
    return (sum(r[0] for r in aus) / n, sum(r[1] for r in aus) / n,
            sum(r[2] for r in aus) / n)


def beschnitt(g):
    """Quadrat so gross, dass das Gesicht im Kasten ZIEL_GESICHT misst."""
    if g is None:
        return HOEHE, (BREITE - HOEHE) // 2, 0
    gx, gy, gb = g
    s = int(round(gb * KASTEN / ZIEL_GESICHT))
    s = max(320, min(HOEHE, s))
    x = int(round(gx - s / 2)); y = int(round(gy - s / 2))
    x = max(0, min(BREITE - s, x)); y = max(0, min(HOEHE - s, y))
    return s, x, y


# Zwei Einstellungen gelten als dieselbe Kamera, wenn ihr gemessener
# Beschnitt praktisch gleich ist. Die Szenenerkennung schlaegt sonst auch
# bei blosser Bewegung an: im Fenster von Short 2 zerfiel EINE Rick-Nahe in
# elf "Einstellungen", davon drei unter 1,7 s — und jede haette einen
# Fotoblitz bekommen. Seine Ansage gilt aber fuer echte Szenenwechsel.
GLEICH_S, GLEICH_XY = 80, 60
MINDESTLAENGE = 1.7        # kuerzer ist im Short kein Schnitt, sondern Zucken
MINDESTABSTAND = 1.0       # zwei Blitze dichter beieinander lesen als Fehler


def einstellungen_zusammenlegen(eins, gesichter):
    """Benachbarte Einstellungen mit gleichem Beschnitt verschmelzen."""
    e2, g2 = [], []
    for (a, b), g in zip(eins, gesichter):
        if e2:
            s0, x0, y0, _ = g2[-1]
            s1, x1, y1, _ = g
            kurz_genug = b - a < MINDESTLAENGE
            gleich = (abs(s1 - s0) <= GLEICH_S and abs(x1 - x0) <= GLEICH_XY
                      and abs(y1 - y0) <= GLEICH_XY)
            if gleich or kurz_genug:
                e2[-1] = (e2[-1][0], b)
                continue
        e2.append((a, b)); g2.append(g)
    return e2, g2


def main():
    kurz, schnittdatei, ordner = sys.argv[1:4]
    os.makedirs(ordner, exist_ok=True)
    stuecke = json.loads(Path(schnittdatei).read_text(encoding="utf-8"))
    von = min(s["von"] for s in stuecke) - 10
    bis = max(s["bis"] for s in stuecke) + 10
    roh_datei = f"{ordner}/{kurz}-master.mp4"
    print(f"== {kurz}: {len(stuecke)} Textstuecke, Fenster {von:.0f}-{bis:.0f} s")
    fenster_holen(von, bis, roh_datei)

    eins = einstellungen_finden(roh_datei, von, bis - von)
    print(f"  {len(eins)} Einstellungen im Fenster")
    gesichter = []
    for i, (a, b) in enumerate(eins):
        g = gesicht_messen(roh_datei, a, b, ordner)
        s, x, y = beschnitt(g)
        gesichter.append((s, x, y, g))
        gt = f"({g[0]:6.0f},{g[1]:5.0f}) {g[2]:4.0f}px" if g else "kein Gesicht"
        im_kasten = g[2] * KASTEN / s if g else 0
        print(f"    roh E{i} {a:8.2f}-{b:8.2f} {b-a:6.2f}s  {gt}"
              f"  -> {s}px bei x={x},y={y}  Gesicht im Kasten {im_kasten:.0f}px")

    # Die Kanten der ROHEN Einstellungen sind die echten Schnitte. Sie
    # entscheiden ueber die Blitze. Das Zusammenlegen darunter entscheidet
    # nur ueber den BESCHNITT: zwei Kameras koennen dieselbe Bildgroesse
    # haben — dann bleibt der Beschnitt stehen, der Schnitt ist trotzdem
    # zu sehen. Am Enlightenment-Short aufgefallen: bei 16,77 s fand die
    # Szenenerkennung im fertigen File einen Schnitt, fuer den kein Blitz
    # gesetzt war, weil beide Kameras auf 956 bzw. 959 px gemessen hatten.
    kanten = [a for a, b in eins[1:]] + [eins[-1][1]]
    kanten = [k for (a, b), k in zip(eins, kanten) if b - a >= MINDESTLAENGE]

    vorher = len(eins)
    eins, gesichter = einstellungen_zusammenlegen(eins, gesichter)
    print(f"  {vorher} roh -> {len(eins)} echte Einstellungen")
    for i, ((a, b), (s, x, y, g)) in enumerate(zip(eins, gesichter)):
        print(f"    E{i} {a:8.2f}-{b:8.2f} {b-a:6.2f}s  {s}px bei x={x},y={y}")

    # Textstuecke auf Einstellungen abbilden
    bild = []
    for st in stuecke:
        a, b = st["von"], st["bis"]
        for i, (ea, eb) in enumerate(eins):
            ua, ub = max(a, ea), min(b, eb)
            if ub - ua > 0.25:
                bild.append({"von": ua, "bis": ub, "e": i, "text": st.get("text", "")})
    bild.sort(key=lambda d: d["von"])
    print(f"  {len(stuecke)} Textstuecke -> {len(bild)} Bildstuecke")

    namen = []
    for i, d in enumerate(bild):
        s, x, y, _ = gesichter[d["e"]]
        f = f"{ordner}/{kurz}-t{i:02d}.mp4"
        lauf([FF, "-v", "error", "-ss", f"{d['von']:.3f}", "-i", roh_datei,
              "-t", f"{d['bis']-d['von']:.3f}",
              "-vf", f"crop={s}:{s}:{x}:{y},scale=1080:1080:flags=lanczos,"
                     f"pad=1080:1920:0:0:black",
              "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k",
              "-ar", "48000", "-ac", "2", "-y", f])
        namen.append(f)

    # Blitze: jeder Schnitt, den man SIEHT — ein echter Kamerawechsel
    # (auch mitten in einem Bildstueck) oder eine herausgeschnittene Pause.
    roh_blitze, cum = [], 0.0
    for i, d in enumerate(bild):
        if i and d["von"] - bild[i-1]["bis"] > LUECKE_BLITZ:
            roh_blitze.append(cum)
        for k in kanten:
            if d["von"] < k < d["bis"]:
                roh_blitze.append(cum + (k - d["von"]))
            elif i and abs(k - d["von"]) < 0.05:
                roh_blitze.append(cum)
        cum += d["bis"] - d["von"]
    blitze = []
    for t in sorted(round(x / TEMPO, 2) for x in roh_blitze):
        if t < 0.4 or t > cum / TEMPO - 0.4:
            continue
        if not blitze or t - blitze[-1] >= MINDESTABSTAND:
            blitze.append(t)
    print(f"  Rohzeit {cum:.2f}s -> fertig {cum/TEMPO:.2f}s")
    print(f"  {len(blitze)} Blitze: {','.join(str(b) for b in blitze)}")

    liste = f"{ordner}/{kurz}-liste.txt"
    Path(liste).write_text("".join(f"file '{os.path.basename(n)}'\n" for n in namen))
    lauf([FF, "-v", "error", "-f", "concat", "-safe", "0", "-i", liste,
          "-c", "copy", "-y", f"{ordner}/{kurz}-roh.mp4"])
    lauf([FF, "-v", "error", "-i", f"{ordner}/{kurz}-roh.mp4",
          "-filter_complex", f"[0:v]setpts=PTS/{TEMPO}[v];[0:a]atempo={TEMPO}[a]",
          "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264",
          "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
          "-c:a", "aac", "-b:a", "256k", "-y", f"{ordner}/{kurz}-bild.mp4"])

    json.dump({"einstellungen": [
        {"nr": i+1, "von": round(d["von"], 2), "bis": round(d["bis"], 2),
         "kamera": f"E{d['e']}", "beschnitt": f"{gesichter[d['e']][0]}px bei "
         f"x={gesichter[d['e']][1]},y={gesichter[d['e']][2]}", "text": d["text"]}
        for i, d in enumerate(bild)],
        "blitze": blitze, "tempo": TEMPO, "fertig_s": round(cum / TEMPO, 2)},
        open(f"{ordner}/{kurz}-plan.json", "w"), indent=1, ensure_ascii=False)
    print(f"  -> {ordner}/{kurz}-bild.mp4 und {kurz}-plan.json")


if __name__ == "__main__":
    main()
