#!/usr/bin/env python3
"""Legt das Musikbett unter einen fertigen Short - gleiche Kette wie der Renderer.

    python3 musik_drunter.py <video.mp4> <musik.mp3> <stamm> <ab-sekunde> <dB-unter> ...
                             [--blende-ein SEKUNDEN] [--blende-aus SEKUNDEN]
                             [--outro SEKUNDEN]

Je angegebenem Abstand entsteht eine Fassung. Der Pegel wird nicht geraten,
sondern aus Stimme und Bett gerechnet, genauso wie in `shorts-render.py`:
`db = stimme_db - bett_db - abstand`. Danach laeuft dieselbe Kette --
geloopt, 1,5 s eingeblendet, 2 s ausgeblendet, per `sidechaincompress` von
der Stimme weggedrueckt und mit `normalize=0` gemischt.

Kein `loudnorm`, kein Limiter: seine Ansage vom 20.10. gilt weiter.

Die Ausblende ist mit 4 s voreingestellt, nicht mit 2 — seine Beobachtung vom
24.10.: *„beim Ende des Shorts endest du die Musik zu schnell oder zu abrupt."*
"""
import importlib.util, subprocess, sys
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
# Argumente sichern, BEVOR shorts-render.py geladen wird: das Modul wertet
# beim Import sein eigenes argparse aus, darum wird sys.argv dafuer geleert.
ARGV = list(sys.argv)
spec = importlib.util.spec_from_file_location("sr", "/home/user/VA/video/shorts-render.py")
sr = importlib.util.module_from_spec(spec)
sys.argv = ["x"]
try:
    spec.loader.exec_module(sr)
except SystemExit:
    pass


def sprechpegel(pfad, tor=20.0):
    """Der Pegel NUR dort, wo gesprochen wird.

    Warum das hier steht: `stimme_db` ist der Mittelwert ueber die ganze
    Datei, und der liegt umso tiefer, je mehr Stille ein Short enthaelt. Beim
    Dreizeilen-Short sind 19 % der Datei unter -60 dB; der Mittelwert ist
    -31,8 dB, gesprochen wird aber bei -27,9 dB. "0 dB unter der Stimme"
    hiess dort also in Wahrheit 6,5 dB unter der Sprache - viel zu laut fuer
    ein Bett, und genau das war sein Befund am 08.12.2026: *"meine Stimme ist
    viel zu leise."* Die Zeile, die diese Funktion druckt, macht das sichtbar,
    bevor jemand ausliefert.
    """
    roh = subprocess.run([FF, "-nostdin", "-v", "error", "-i", pfad,
                          "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    import numpy as np
    a = np.frombuffer(roh, dtype=np.float32).astype(np.float64)
    n = 800                                   # 50-ms-Rahmen
    k = len(a) // n
    r = a[:k * n].reshape(k, n)
    leist = (r ** 2).mean(axis=1) + 1e-20
    db = 10 * np.log10(leist)
    laut = leist[db > db.max() - tor]
    return float(10 * np.log10(laut.mean()))


def dauer(pfad):
    p = subprocess.run([FF, "-hide_banner", "-i", pfad], capture_output=True, text=True)
    import re
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", p.stderr)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def main():
    argv = list(ARGV)
    # Seine Rueckmeldung vom 22.10. zu "In This Shirt": "der Song, der muss
    # schon frueher losgehen. Die ersten paar Sekunden, da ist fast gar keine
    # Musik." Nachgemessen war nicht die Blende schuld, sondern der Songanfang
    # (0-2 s liegen 4-6 dB unter dem Rest). Trotzdem gehoert die Blende
    # einstellbar: 0,3 s sind am Anfang eines Shorts hoerbar.
    blende_ein = 0.3
    if "--blende-ein" in argv:
        i = argv.index("--blende-ein")
        blende_ein = float(argv[i + 1])
        del argv[i:i + 2]
    # Seine Beobachtung vom 24.10., ausdruecklich als allgemeine Regel zum
    # Weitergeben: "beim Ende des Shorts endest du die Musik zu schnell oder
    # zu abrupt." Nachgemessen am Hypermaskulinitaets-Short: mit 2 s stand das
    # Bett bei Sekunde 54,0 noch auf vollem Pegel (-35 dB) und war 1,9 s
    # spaeter weg (-54 dB) — das hoert sich an, als wuerde es abgeschaltet.
    # Dazu kommt, dass direkt danach das Outro mit -4 dB einsetzt; der
    # Gegensatz macht den Absturz noch deutlicher. Vorgabe darum 4 s.
    blende_aus = 4.0
    if "--blende-aus" in argv:
        i = argv.index("--blende-aus")
        blende_aus = float(argv[i + 1])
        del argv[i:i + 2]
    # Seine Ansage vom 17.11.2026, ausdruecklich als Wiederholung: "dann sage
    # ich dir immer wieder, dass die Musik ausfaden soll ins Outro hinein."
    # Dafuer reicht es NICHT, das Bett ueber die ganze Datei zu legen: der
    # Sidechain-Kompressor drueckt es auch unter dem Outro weg, weil dessen
    # eigener Ton (Mittel -23,5 dB, Spitze -7 dB) ueber der Schwelle liegt.
    # Gemessen am 17.11.: mit Bett war das Outro 0,1 dB lauter als ohne - das
    # Bett war also faktisch nicht da. Mit --outro SEKUNDEN wird der
    # Steuerton fuer die letzten N Sekunden stummgeschaltet; das Bett steht
    # dort frei und faellt ueber die Ausblende ins Outro hinein.
    outro_s = 0.0
    if "--outro" in argv:
        i = argv.index("--outro")
        outro_s = float(argv[i + 1])
        del argv[i:i + 2]
    video, musik, stamm = argv[1], argv[2], argv[3]
    ab_s = float(argv[4])          # wo im Song das Bett anfaengt
    abstaende = [float(x) for x in argv[5:]]
    # Seine Ansage vom 21.10.: "die Musik auf jeden Fall viel lauter, und die
    # muss auch schon frueher starten -- da, wo ich die Frage stelle, ist gar
    # keine Musik." Also kurze Blende statt 1,5 s, und sanfteres Wegdruecken
    # (ratio 4 statt 8), damit das Bett unter der Stimme stehen bleibt,
    # statt zu verschwinden.
    ratio = 4
    laenge = dauer(video)
    stimme_db = sr.mittlerer_pegel(video, dauer=laenge)
    # Den Pegel des Betts an der Stelle messen, die auch benutzt wird. Von
    # 0:00 gemessen faellt er zu niedrig aus: die ersten 15 s von "Daylight"
    # sind 7-10 dB leiser als der Hauptteil, und genau daher kam sein
    # Eindruck "unter der Frage ist gar keine Musik".
    schnipsel = f"{stamm}-bettprobe.wav"
    subprocess.run([FF, "-nostdin", "-y", "-hide_banner", "-loglevel", "error",
                    "-ss", str(ab_s), "-t", f"{laenge:.2f}", "-i", musik,
                    schnipsel], check=True)
    bett_db = sr.mittlerer_pegel(schnipsel, dauer=laenge)
    sprech_db = sprechpegel(video)
    print(f"Stimme {stimme_db:.1f} dB · Bett ab {int(ab_s)//60}:{int(ab_s)%60:02d} "
          f"{bett_db:.1f} dB · Laenge {laenge:.2f} s")
    print(f"  Sprechpegel (nur Sprache, Tor 20 dB unter der Spitze): "
          f"{sprech_db:.1f} dB · Mittelwert {stimme_db:.1f} dB · "
          f"Unterschied {sprech_db - stimme_db:+.1f} dB")
    for ab in abstaende:
        db = round(stimme_db - bett_db - ab, 1)
        # Nicht runden: ein Lauf mit 3,5 dB hiess sonst wie einer mit 3 dB und
        # ueberschrieb ihn. Am 08.12.2026 genau so passiert.
        marke = f"{ab:g}".replace(".", ",")
        out = f"{stamm}-{marke}db.mp4"
        bett = (f"[1:a]atrim=start={ab_s},asetpts=PTS-STARTPTS,"
                f"aloop=loop=-1:size=2000000000,volume={db}dB,"
                f"afade=t=in:st=0:d={blende_ein},atrim=0:{laenge:.2f},"
                f"afade=t=out:st={max(laenge - blende_aus, 0):.2f}:"
                f"d={min(blende_aus, laenge):.2f}[bett]")
        if outro_s > 0:
            schluessel = (f"[st2]volume=0:enable='gte(t,{max(laenge - outro_s, 0):.2f})'"
                          "[key];")
            quelle_key = "[key]"
        else:
            schluessel = ""
            quelle_key = "[st2]"
        graph = ("[0:a]asplit=2[st1][st2];" + schluessel + bett +
                 f";[bett]{quelle_key}sidechaincompress=threshold=0.04:ratio={ratio}:"
                 "attack=15:release=250[duck];"
                 "[st1][duck]amix=inputs=2:normalize=0:dropout_transition=0[amix]")
        subprocess.run([FF, "-nostdin", "-y", "-hide_banner", "-loglevel", "error",
                        "-i", video, "-i", musik, "-filter_complex", graph,
                        "-map", "0:v", "-map", "[amix]", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", out], check=True)
        unter_sprache = sprech_db - (bett_db + db)
        print(f"  {ab:>4.0f} dB unter der Stimme  ->  Bett {db:+.1f} dB  ->  {out}")
        print(f"       davon ausgehend liegt das Bett {unter_sprache:.1f} dB "
              f"unter der SPRACHE")


if __name__ == "__main__":
    main()
