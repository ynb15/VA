#!/usr/bin/env python3
"""Pruefen, ob jede Sprachstrecke eines fertigen Shorts auch Schrift bekommt.

    python3 video/deckung.py short.mp4 short-cues.json [KOERPERSEKUNDEN] [TEMPO]

Am 08.12.2026 liefen in einem ausgelieferten Short 1,22 s Sprache ohne
Untertitel: Whisper hatte die Stelle als ein einziges "Um," gehoert und die
Fuellwort-Regel hatte das geloescht. Keine Abnahme hat es gemerkt - Yannick
schon, als er den Volltext verlangte.

Gemessen wird die Huellkurve der FERTIGEN Datei gegen die Einblendungen, mit
0,25 s Nachsicht an beiden Enden. Die Schwelle liegt zwischen Grundrauschen
und Spitze, nicht auf einem festen Pegel - das Studio ist je Folge anders
laut.

Geeicht an der kaputten Fassung: dort meldet es drei Strecken, in der
reparierten keine. Ein Pruefwerkzeug, das den bekannten Fehler nicht findet,
ist keins.
"""
import av, numpy as np, json, sys
datei, cues_datei = sys.argv[1], sys.argv[2]
koerper = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
# Die Cue-Datei steht in CLIPZEIT, die fertige Datei laeuft mit --tempo.
# Am 09.12. hat das drei Luecken gemeldet, die es nicht gab: 1,1x Versatz.
tempo = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
c = av.open(datei); a = c.streams.audio[0]; sr = a.rate
seg = []
for fr in c.decode(a):
    seg.append(fr.to_ndarray().astype(np.float64).mean(axis=0))
x = np.concatenate(seg)
x = x/(2.0**31 if x.max() > 2**20 else (2.0**15 if x.max() > 2 else 1.0))
blk = int(0.020*sr)
p = np.array([20*np.log10(max(float(np.sqrt((x[i:i+blk]**2).mean())), 1e-9))
              for i in range(0, len(x)-blk, blk)])
t = np.arange(len(p))*0.020
boden = float(np.percentile(p, 10)); spitze = float(np.percentile(p, 98))
schwelle = boden + 0.45*(spitze-boden)
print(f'Boden {boden:.1f} dBFS, Spitze {spitze:.1f} dBFS -> Schwelle {schwelle:.1f} dBFS')
ist = p > schwelle
cues = [q for q in json.load(open(cues_datei)) if q.get('start') is not None]
cues = [{**q, 'start': q['start']/tempo, 'end': q['end']/tempo} for q in cues]
def gedeckt(tt):
    return any(q['start']-0.25 <= tt <= q['end']+0.25 for q in cues)
luecken, lauf = [], None
for i, tt in enumerate(t):
    if tt >= koerper: break
    if ist[i] and not gedeckt(tt):
        lauf = (tt, tt) if lauf is None else (lauf[0], tt)
    elif lauf:
        if lauf[1]-lauf[0] >= 0.20: luecken.append(lauf)
        lauf = None
if lauf and lauf[1]-lauf[0] >= 0.20: luecken.append(lauf)
print(f'{len(luecken)} Strecke(n) mit Sprache ohne Schrift (ab 0,20 s):')
for v, b in luecken:
    i0, i1 = int(v/0.020), int(b/0.020)
    print(f'   {v:7.3f} - {b:7.3f}  ({b-v:4.2f} s)  Spitze {p[i0:i1+1].max():6.1f} dBFS')
