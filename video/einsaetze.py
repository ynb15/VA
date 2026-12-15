"""Gemessene Sprechbloecke aus einer Tonspur — der Boden fuer jede Zeitfrage.

Warum gemessen und nicht aus Whisper: die Wortzeiten von faster-whisper sind
dort, wo es nichts hoert, nur gleichmaessig verteilt (bei „If I was to sum"
genau 0,44 s je Wort — der Beweis, dass es nichts gemessen hat). Der Pegel
sagt dagegen eindeutig, wo gesprochen wird.

    from einsaetze import einsaetze
    bloecke = einsaetze("fenster.mkv", schwelle_db=-42.0, mind_pause=0.03)
    # -> [(start, ende), ...] in Sekunden der uebergebenen Datei

`schwelle_db` trennt Sprache von Raumton, `mind_pause` sagt, wie lang eine
Luecke sein muss, damit sie einen Block beendet. Fein (-42 dB / 0,03 s) fuer
Wortanfaenge, grob (-46 dB / 0,07 s) fuer Satzgrenzen.
"""
import subprocess

import numpy as np

SR = 16000
HOP = 80                                  # 5 ms


def einsaetze(datei, schwelle_db=-46.0, mind_pause=0.07):
    roh = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "quiet", "-i", str(datei),
         "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
        capture_output=True, check=True).stdout
    x = np.frombuffer(roh, dtype=np.float32)
    n = (len(x) - HOP) // HOP
    if n <= 0:
        return []
    fenster = x[:n * HOP].reshape(n, HOP)
    pegel = 20 * np.log10(np.maximum(np.sqrt((fenster ** 2).mean(axis=1)), 1e-9))
    laut = pegel > schwelle_db

    bloecke, start, luecke = [], None, 0.0
    for i, l in enumerate(laut):
        t = i * HOP / SR
        if l:
            if start is None:
                start = t
            luecke = 0.0
        elif start is not None:
            luecke += HOP / SR
            if luecke >= mind_pause:
                bloecke.append((start, t - luecke))
                start = None
    if start is not None:
        bloecke.append((start, n * HOP / SR))
    return bloecke


if __name__ == "__main__":
    import sys
    datei = sys.argv[1] if len(sys.argv) > 1 else "fenster.mkv"
    b = einsaetze(datei, *(float(x) for x in sys.argv[2:4]))
    print(f"{len(b)} Sprechbloecke in {datei}")
    for s, e in b[:20]:
        print(f"  {s:8.3f} - {e:8.3f}")
