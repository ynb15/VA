#!/usr/bin/env python3
"""Einblendungen auf die gemessenen Spracheinsaetze ziehen.

    python3 video/gleichlauf.py fertig.mp4 cues.json neu.json [TEMPO]

Whispers Wortzeiten laufen auf diesem Material bis zu 1,4 s hinter dem Ton
her. Man hoert das Wort und liest es erst danach - am 09.12. hat Yannick
genau das als "das Wort wird verschluckt" beschrieben, und ich habe
tagelang am Schnitt und an der Musik gesucht, obwohl der Ton intakt war.

Gemessen wird die Huellkurve der FERTIGEN Datei: jede Einblendung wandert
auf den letzten Spracheinsatz, der hoechstens 0,25 s nach ihr und hoechstens
1,2 s vor ihr liegt. Die Wortzeiten im Inneren wandern mit, damit die gelbe
Hervorhebung weiter stimmt. Keine Einblendung wandert hinter ihre Vorgaengerin.
"""
import av, numpy as np, json, sys, subprocess, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
datei, ein, aus = sys.argv[1], sys.argv[2], sys.argv[3]
tempo = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
sr = 16000
roh = subprocess.run([FF, "-nostdin", "-v", "quiet", "-i", datei, "-f", "f32le",
                      "-ac", "1", "-ar", str(sr), "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(roh, dtype=np.float32).astype(np.float64)
blk = int(0.020*sr)
p = np.array([20*np.log10(max(float(np.sqrt((x[i:i+blk]**2).mean())), 1e-9))
              for i in range(0, len(x)-blk, blk)])
t = np.arange(len(p))*0.020
boden, spitze = float(np.percentile(p, 10)), float(np.percentile(p, 98))
schwelle = boden + 0.45*(spitze-boden)
ist = p > schwelle
einsaetze = [t[i] for i in range(1, len(ist)) if ist[i] and not ist[i-1]]
print(f"Schwelle {schwelle:.1f} dBFS, {len(einsaetze)} Spracheinsaetze")

roh_cues = json.load(open(ein))
idx = [i for i, q in enumerate(roh_cues) if q.get("start") is not None]
letzte = -1.0
versetzt = 0
for k, i in enumerate(idx):
    q = roh_cues[i]
    s = q["start"]/tempo
    kand = [e for e in einsaetze if letzte + 0.02 < e <= s + 0.25 and e >= s - 1.20]
    if not kand:
        letzte = max(letzte, s)
        continue
    neu = kand[-1]
    d = neu - s
    if abs(d) < 0.08:
        letzte = max(letzte, neu)
        continue
    versetzt += 1
    q["start"] = neu*tempo
    if q["end"]/tempo < neu + 0.25:
        q["end"] = (neu + 0.25)*tempo
    if q.get("woerter"):
        q["woerter"] = [{**w, "start": w["start"] + d*tempo,
                         "end": w["end"] + d*tempo} for w in q["woerter"]]
    letzte = neu
# Mindeststandzeit. Ohne sie quetscht das Ausrichten Einblendungen auf
# Bruchteile einer Sekunde: am 09.12. stand "PEOPLE ARE JUST" 0,22 s im Bild,
# und Yannick fragte zu Recht, wo das Wort hin sei. Wer zu eng am Vorgaenger
# sitzt, wandert nach vorn - Schrift darf frueher stehen, nur nicht blitzen.
MIND = 0.45*tempo
for k in range(len(idx)-2, -1, -1):
    a, b = roh_cues[idx[k]], roh_cues[idx[k+1]]
    if b["start"] - a["start"] < MIND:
        ziel = b["start"] - MIND
        d = ziel - a["start"]
        a["start"] = ziel
        if a.get("woerter"):
            a["woerter"] = [{**w, "start": w["start"]+d, "end": w["end"]+d}
                            for w in a["woerter"]]
# Luecken schliessen: eine Einblendung steht bis zur naechsten, hoechstens
# aber 1,3 s. Kleine Loecher zwischen zwei Einblendungen sind der zweite
# Grund, aus dem Woerter zu kurz im Bild stehen.
for k in range(len(idx)-1):
    a, b = roh_cues[idx[k]], roh_cues[idx[k+1]]
    a["end"] = min(b["start"], a["start"] + 2.20*tempo)
kurz = [q for q in (roh_cues[i] for i in idx)
        if (q["end"]-q["start"])/tempo < 0.40]
print(f"{len(kurz)} Einblendungen stehen noch unter 0,40 s")
json.dump(roh_cues, open(aus, "w"), ensure_ascii=False)
print(f"{versetzt} von {len(idx)} Einblendungen verschoben -> {aus}")
