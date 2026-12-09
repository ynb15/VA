#!/usr/bin/env python3
"""Kino-Schicht fuer Shorts II — Williamson-Kasten, zweischriftiger Satz,
bewegte Schrift und Fotoblitze.

**`shorts-render.py` gehoert Shorts I und wird nicht angefasst.** Die
Untertitel-Logik (Whisper, Korrekturen, Packen, Lippen) wird aus ihm
IMPORTIERT; dieses Werkzeug schreibt nur die ASS und baut das Bild um.

Ablauf:
  1. `shorts-render.py` baut das Bild OHNE Untertitel, OHNE Logo und
     OHNE Outro (Plan, B-Roll, Look, Tempo).
  2. Dieses Werkzeug schneidet daraus den Kasten, setzt Logo, Schrift
     und Blitze darauf.
  3. Das Outro wird danach angehaengt.

Alles, was hier an Zahlen steht, ist am Williamson-Short QjmWNrq4mBU
gemessen (17.11.), Datei fuer Datei in `video/williamson-kasten.md`.
"""

import argparse, importlib.util, json, os, subprocess, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent


def renderer_laden():
    """shorts-render.py als Bibliothek — der Bindestrich verbietet `import`."""
    pfad = HIER / "shorts-render.py"
    if not pfad.exists():
        raise SystemExit(f"{pfad} fehlt — ohne den Renderer geht es nicht.")
    spec = importlib.util.spec_from_file_location("shorts_render", pfad)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SR = renderer_laden()

# ---------------------------------------------------- gemessene Vorlage
# QjmWNrq4mBU, drei Zeitproben, 1080x1920:
#   Kasten 980x980 bei x=50 y=470, Eckenradius 40 (Aussenraum Helligkeit 0)
#   Schriftzeile: Mitte des KASTENS, nicht des Bildes (0,493 / 0,499 / 0,494)
#   x-Hoehe der laufenden Zeile 32 px, des grossen Wortes 60 px
#   matt gegen aktiv: #CECBC3 gegen #FDFEFD  -> Faktor 0,81
KASTEN_SEITE, KASTEN_X, KASTEN_OBEN, KASTEN_RADIUS = 980, 50, 470, 40
XH_INTER, XH_SKRIPT = 0.550, 0.600          # x-Hoehe je Punkt, gemessen
MATT_FAKTOR = 0.81

# Seine Ansage vom 17.11. abends: die Schrift soll SILBER sein, "was
# Edleres". Das schlaegt die Messung: bei Williamson ist die Zeile die
# mittlere Farbe der Szene. Silber bleibt Grundfarbe, die Szene mischt nur
# noch mit — sonst stuende die Zeile ueber warmem Material wieder pfirsich.
SILBER = (231, 238, 246)
SZENE_ANTEIL = 0.26

# Die Zeile wandert. Seine Ansage: die Position soll variieren, zentral
# "floatet das Ganze nicht". Der goldene Schnitt als Schrittweite sorgt
# dafuer, dass zwei aufeinanderfolgende Einblendungen weit auseinander
# landen statt zu benachbarten Plaetzen zu kriechen.
GOLDEN = 0.6180339887498949

# Seine Ansage vom 17.11. spaet: *„die Schrift moechte ich halt auch ein
# bisschen verschieben, weil die teilweise halt in mein Gesicht geht oder
# vor allem in mein Auge … wir haben halt mehr Platz links unten im
# Quadrat."* Nachgeprueft an vier seiner eigenen Einstellungen: sein
# Gesicht sitzt im Kasten bei x 0,35–0,85 und y 0,05–0,60. Frei ist die
# linke Spalte und das untere Drittel.
#
# Darum steht die Zeile jetzt LINKSBUENDIG (`\an4`) an einer festen
# linken Kante statt mittig. Das ist zugleich die Antwort auf
# *„ein bisschen weniger chaotisch"*: wenn jede Zeile an derselben Kante
# beginnt, wandert sie, ohne zu springen — mittig gesetzt verschiebt
# schon ein laengeres Wort die ganze Zeile.
ANKER_X, ANKER_Y = 150, 1150          # Kasten 50..1030 / 470..1450
WANDER_X, WANDER_Y = 48, 62           # vorher 150/125 — deutlich ruhiger
RAND_IM_KASTEN = 30


# ---------------------------------------------------------------- Blitze

def blitz_kette(zeiten, hoehe=0.95, abfall=0.055, dauer=0.20):
    """Fotoblitze als Helligkeitsausdruck fuer `eq`.

    `max(0,t-T)` ist noetig: ohne ihn ueberlaeuft `exp` weit VOR einem
    Blitz, `inf * 0` wird NaN und das ganze Band kippt.
    """
    if not zeiten:
        return None
    teile = [f"{hoehe}*exp(-max(0" + chr(92) + f",t-{t:.4f})/{abfall})"
             f"*between(t,{t:.4f},{t + dauer:.4f})" for t in sorted(zeiten)]
    return "eq=brightness='" + "+".join(teile) + "':eval=frame"


# ------------------------------------------------------------- Toenung

def kasten_toene(bild, y_off, seite=1080, takt=4):
    """Mittlere Farbe des Kastens je Zeitpunkt — die Grundlage der Toenung.

    Gemessen am Original: die Schriftfarbe IST die mittlere Farbe der
    Szene, auf den hellsten Kanal 250 normiert.
      warme Sepia-Szene  -> gemessen #F8BF88, gerechnet (250,208,167)
      kuehle Himmel-Szene-> gemessen #E3F2F4, gerechnet (234,250,250)
      neutrales Wasser   -> gemessen #FDFEFD, gerechnet (241,250,241)
    """
    cmd = [SR.FFMPEG, "-nostdin", "-v", "error", "-i", bild,
           "-vf", f"crop={seite}:{seite}:0:{y_off},scale=8:8,fps={takt}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    roh = subprocess.run(cmd, capture_output=True).stdout
    n = len(roh) // (8 * 8 * 3)
    toene = []
    for i in range(n):
        b = roh[i * 192:(i + 1) * 192]
        r = sum(b[0::3]) / 64; g = sum(b[1::3]) / 64; bl = sum(b[2::3]) / 64
        m = max(r, g, bl, 1)
        szene = (r * 250 / m, g * 250 / m, bl * 250 / m)
        toene.append(tuple(
            min(255, SILBER[i] * (1 - SZENE_ANTEIL) + szene[i] * SZENE_ANTEIL)
            for i in range(3)))
    return toene, takt


def ass_farbe(rgb):
    r, g, b = (int(max(0, min(255, round(v)))) for v in rgb)
    return f"&H00{b:02X}{g:02X}{r:02X}&"


# ---------------------------------------------------------------- Satz

# ASS-Punkte sind NICHT die Punkte der Schriftdatei (siehe unten). Um eine
# Zeilenbreite vorher zu kennen, wird sie mit PIL in der umgerechneten
# Groesse gemessen. Die Faktoren stehen aus der Messung an der gebrannten
# ASS: Inter 69 ASS-Punkte ergaben 32 px x-Hoehe, PIL braucht dafuer 58,2;
# beim Skript 125 -> 60 px, PIL 100.
PIL_JE_ASS = {"inter": 0.844, "skript": 0.800}
_SCHRIFTCACHE = {}


def textbreite(text, ass_groesse, art="inter", schrift=None):
    """Breite einer Zeile in Bildpunkten, gemessen statt geschaetzt."""
    from PIL import ImageFont
    import subprocess
    if not text:
        return 0
    gr = max(8, int(round(ass_groesse * PIL_JE_ASS[art])))
    schl = (art, gr, schrift)
    if schl not in _SCHRIFTCACHE:
        if art == "skript":
            pfad = str(FONT_SKRIPT)
        else:
            pfad = subprocess.run(["fc-match", "-f", "%{file}", schrift or "Inter Black"],
                                  capture_output=True, text=True).stdout.strip()
        _SCHRIFTCACHE[schl] = ImageFont.truetype(pfad, gr)
    f = _SCHRIFTCACHE[schl]
    a, _, b, _ = f.getbbox(text)
    return b - a


FONT_SKRIPT = Path("/usr/share/fonts/truetype/ynb/PetitFormalScript-Regular.ttf")
if not FONT_SKRIPT.exists():
    FONT_SKRIPT = HIER / "fonts" / "PetitFormalScript-Regular.ttf"


# Der Einflug kam vorher aus sechs Richtungen reihum und drehte sich dabei.
# Seine Ansage: *„so wie die Schrift einfliegt, das ist mir noch ein
# bisschen zu … vielleicht ein bisschen weniger chaotisch."* Jetzt steigt
# jede Zeile aus derselben Richtung auf — von unten, minimal aus dem
# Zeilenlauf heraus. Keine Drehung mehr.
EINFLUG_Y, EINFLUG_Y_STARK = 26, 34
EINFLUG_X = 14


def ass_kino(cues, pfad, tempo=1.0, schlagworte=(), toene=None, takt=4,
             groesse=69, groesse_stark=125, schrift="Inter Black",
             schrift_matt="Inter SemiBold", schrift_stark="Petit Formal Script",
             mitte_x=None, mitte_y=None, pop=1.12, pop_stark=1.22,
             zeit_pop=150, zeit_stark=200,
             kontur=1.8, kontur_stark=2.3, schatten=3.5,
             kontur_farbe="&H50000000", schatten_farbe="&H30000000"):
    """Der gemessene Williamson-Satz, Wort fuer Wort.

    Zwei Faelle:

    * **gewoehnliche Einblendung** — eine Zeile in der Mitte des Kastens,
      Kleinschreibung, keine Kontur. Das gesprochene Wort steht in
      `Inter Black` und voller Toenung, die uebrigen in `Inter SemiBold`
      und auf 81 % abgedunkelt (gemessen #FDFEFD gegen #CECBC3).
    * **Einblendung mit Schlagwort** — zwei Zeilen uebereinander, wie
      „one path" im Original: die gewoehnlichen Woerter klein und nach
      rechts oben versetzt, das Schlagwort gross in der geschwungenen
      Kursiven nach links unten, beide ueberlappend.

    Die Farbe kommt NICHT aus einer Konstante, sondern aus dem Bild: der
    Kasten wird vier Mal je Sekunde abgetastet, und die Schrift nimmt
    seine mittlere Farbe an. Genau das steht im Original — dieselbe
    Zeile ist in einer Szene eisblau und in der naechsten pfirsich.
    """
    W, H = SR.W, SR.H
    mitte_x = mitte_x if mitte_x is not None else KASTEN_X + KASTEN_SEITE // 2
    mitte_y = mitte_y if mitte_y is not None else KASTEN_OBEN + KASTEN_SEITE // 2
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Italic, ScaleX, ScaleY, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{schrift},{groesse},&H00FFFFFF,{kontur_farbe},{schatten_farbe},0,0,100,100,1,{kontur},{schatten},5,30,30,30,1
Style: Gross,{schrift_stark},{groesse_stark},&H00FFFFFF,{kontur_farbe},{schatten_farbe},0,0,100,100,1,{kontur_stark},{schatten},5,30,30,30,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    sw = {s.strip().upper() for s in schlagworte if s.strip()}

    def ton(t_aus):
        if not toene:
            return (250, 250, 250)
        i = min(len(toene) - 1, max(0, int(t_aus * takt)))
        return toene[i]

    def anim(i, stark, x, y, ms, f):
        """Einflug: die Zeile steigt von unten auf und wird dicht.

        `\\move` ersetzt `\\pos` — beide zugleich ignoriert libass
        stillschweigend, und die Zeile stuende dann fest.
        """
        dy = EINFLUG_Y_STARK if stark else EINFLUG_Y
        dx = -EINFLUG_X if stark else -EINFLUG_X // 2
        return (f"\\move({x + dx},{y + dy},{x},{y},0,{ms})"
                f"\\fscx{100 * f:.0f}\\fscy{100 * f:.0f}"
                f"\\alpha&HB4&"
                f"\\t(0,{ms},\\fscx100\\fscy100\\alpha&H00&)")

    def zeit(x):
        return SR.ass_time(x / tempo)

    for nr, c in enumerate(cues):
        woerter = [w for w in (c.get("woerter") or [])
                   if w["t"].strip() and w["end"] > c["start"] and w["start"] < c["end"]]
        roh = [SR._anzeige(w["t"], False) for w in woerter]
        roh = [w for w in roh if w]
        if not roh:
            roh = [SR._anzeige(t, False) for t in (c.get("text") or "").split()]
            roh = [t for t in roh if t]
            if not roh:
                continue
            woerter = []
        k_index = next((i for i, w in enumerate(roh) if w.upper() in sw), None)
        # Zwei unabhaengige Folgen, damit die Zeile nicht auf einer Diagonalen
        # wandert: x laeuft mit dem goldenen Schnitt, y mit seinem Quadrat.
        px = ANKER_X + int(round((((nr + 1) * GOLDEN) % 1.0 - 0.5) * 2 * WANDER_X))
        py = ANKER_Y + int(round((((nr + 1) * GOLDEN * GOLDEN) % 1.0 - 0.5)
                                 * 2 * WANDER_Y))
        # Die breiteste Zeile dieser Einblendung bestimmt, wie weit links
        # sie stehen muss, damit sie im Kasten bleibt. Gemessen, nicht
        # geschaetzt — ein langes Schlagwort in der Kursiven ist schnell
        # 600 px breit.
        if k_index is None:
            breit = textbreite(" ".join(roh), groesse, "inter", schrift)
            links = px
        else:
            b_gross = textbreite(roh[k_index], groesse_stark, "skript")
            b_rest = textbreite(" ".join(t for i, t in enumerate(roh)
                                         if i != k_index), groesse, "inter", schrift)
            # 5 % Aufschlag auf das grosse Wort. Am 1.12. nachgemessen:
            # "enlightenment" brennt bei \fs136 in Petit Formal Script
            # 852 px, textbreite() schaetzt 831 — die 21 px Differenz waren
            # genau das abgeschnittene "t". Der Faktor PIL_JE_ASS stimmt im
            # Mittel (0,820 bei "enlightenment", 0,779 bei "psychedelics"),
            # er schwankt nur je Wort; deshalb ein Aufschlag statt eines
            # neuen Faktors.
            breit = max(int(b_gross * 1.05), b_rest + 34)
            links = px
        rechts_max = KASTEN_X + KASTEN_SEITE - RAND_IM_KASTEN
        if links + breit > rechts_max:
            px = rechts_max - breit
        px = max(KASTEN_X + RAND_IM_KASTEN, px)
        hoch_min = KASTEN_OBEN + RAND_IM_KASTEN + groesse_stark // 2
        hoch_max = KASTEN_OBEN + KASTEN_SEITE - RAND_IM_KASTEN - groesse_stark // 2
        py = max(hoch_min, min(hoch_max, py))
        rgb = ton(c["start"] / tempo)
        voll = ass_farbe(rgb)
        matt = ass_farbe([v * MATT_FAKTOR for v in rgb])

        def satz(hell):
            """Eine Zeile, das aktive Wort heller und fetter."""
            teile = []
            for k, t in enumerate(roh):
                if k == hell:
                    teile.append(f"{{\\fn{schrift}\\c{voll}}}{t}")
                else:
                    teile.append(f"{{\\fn{schrift_matt}\\c{matt}}}{t}")
            return " ".join(teile)

        def ausgeben(von, bis, hell, mit_anim):
            v, b = zeit(von), zeit(bis)
            if k_index is None:
                kopf = ("{\\an4" + (anim(nr, False, px, py, zeit_pop, pop)
                                    if mit_anim else f"\\pos({px},{py})") + "}")
                lines.append(f"Dialogue: 0,{v},{b},Cap,,0,0,0,,{kopf}{satz(hell)}")
                return
            # Schlagwort-Fall: zwei Zeilen, wie „one path" im Original.
            #
            # ENTSCHEIDEND IST DIE LESERICHTUNG. Im Original ist „one" das
            # erste und „path" das zweite Wort — das kleine steht oben, das
            # grosse unten, von oben nach unten gelesen stimmt die Folge.
            # Steht das Schlagwort aber VORNE („Frankl said"), dann liest
            # sich dieselbe Anordnung als „said Frankl". Sein Befund vom
            # 17.11.: *„wo ich sage Frankl said, steht das said ueber
            # Frankel. Also es liest sich said Frankel."* Sieben
            # Einblendungen waren betroffen.
            #
            # Also: oben steht immer das Wort, das zuerst gesprochen wird.
            rest = " ".join(t for i, t in enumerate(roh) if i != k_index)
            if k_index == 0:
                gx, gy = px, py - 34           # Schlagwort oben
                ox, oy = px + 34, py + 48      # der Rest darunter
            else:
                ox, oy = px + 34, py - 50      # der Rest oben
                gx, gy = px, py + 34           # Schlagwort darunter
            if rest:
                hell_rest = (hell is not None and hell != k_index)
                f_rest = voll if hell_rest else matt
                s_rest = schrift if hell_rest else schrift_matt
                kopf = ("{\\an4" + (anim(nr, False, ox, oy, zeit_pop, pop)
                                    if mit_anim else f"\\pos({ox},{oy})") + "}")
                lines.append(f"Dialogue: 0,{v},{b},Cap,,0,0,0,,"
                             f"{kopf}{{\\fn{s_rest}\\c{f_rest}}}{rest}")
            kopf = ("{\\an4" + (anim(nr, True, gx, gy, zeit_stark, pop_stark)
                                if mit_anim else f"\\pos({gx},{gy})") + "}")
            lines.append(f"Dialogue: 1,{v},{b},Gross,,0,0,0,,"
                         f"{kopf}{{\\c{voll}}}{roh[k_index]}")

        if not woerter:
            ausgeben(c["start"], c["end"], None, True)
            continue
        for i, w in enumerate(woerter):
            von = max(w["start"], c["start"]) if i else c["start"]
            bis = (min(woerter[i + 1]["start"], c["end"])
                   if i + 1 < len(woerter) else c["end"])
            if bis - von <= 0.02:
                continue
            ausgeben(von, bis, i, i == 0)

    Path(pfad).write_text(head + "\n".join(lines) + "\n", encoding="utf-8")
    return len(lines)


# ------------------------------------------------------------ Kastenmaske


def sprechfenster(pfad, schritt=0.01):
    """Pegelkurve und Sprechschwelle der Tonspur, in `schritt`-Sekunden.

    Gebraucht, weil Whisper die Wortgrenzen NICHT am Ton festmacht. Es
    dehnt ein Wort nach einer Pause rueckwaerts in die Stille hinein und
    schneidet das Wortende frueh ab. Beides steht dann im Bild: die
    Einblendung fliegt vor dem Wort herein oder verschwindet, bevor es
    ausgesprochen ist.
    """
    import numpy as np
    roh = subprocess.run([SR.FFMPEG, "-nostdin", "-v", "quiet", "-i", pfad,
                          "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(roh, dtype=np.float32)
    n = int(16000 * schritt)
    f = x[:len(x) // n * n].reshape(-1, n)
    db = 20 * np.log10(np.maximum(np.sqrt((f ** 2).mean(axis=1)), 1e-9))
    # Schwelle aus dem Material selbst: 12 dB ueber dem Grundrauschen, aber
    # nie ueber 18 dB unter dem lauten Teil. An diesem Studiomaterial liegt
    # der Boden bei rund -85 dB und die Sprache bei -30.
    # Die Schwelle MUSS hoch genug liegen, um Raumton und Atmen
    # auszuschliessen. Mein Fehler bis zum 08.12.: `min(boden+12, laut-18)`
    # nahm die GROSSZUEGIGERE der beiden und landete an diesem Material bei
    # -57,2 dB — da gilt der Studio-Raumton schon als Sprache, und darum
    # wurden nur 6 von 193 Woertern gerueckt, obwohl 16 Einblendungen bis
    # zu 0,59 s vor dem Wort standen. Gemessen an derselben Datei: bei
    # -42 dB werden sie gefunden, bei -57 keine einzige.
    boden = float(np.percentile(db, 5))
    mitte = float(np.percentile(db, 50))
    schwelle = max(boden + 10.0, mitte - 18.0)
    return db, schwelle, schritt


def worte_am_ton(cues, db, schwelle, schritt, rand=0.06):
    """Jedes einzelne Wort an den gemessenen Ton klemmen.

    Der Kern des Problems, dreimal beanstandet: Whisper setzt die
    Wortgrenzen nicht am Ton. Es dehnt ein Wort nach einer Pause
    rueckwaerts in die Stille und schneidet Wortenden frueh ab. Nur die
    Einblendungsgrenzen nachzubessern reichte nicht — es muss JEDES Wort
    getroffen sein, sonst sitzt die Hervorhebung des zweiten Wortes falsch,
    auch wenn der Einblendebeginn stimmt.

    Fuer jedes Wort wird im Whisper-Fenster der erste und der letzte
    Zeitpunkt ueber der Sprechschwelle gesucht. Liegt davor Stille, wandert
    der Wortbeginn dorthin; klingt das Wort frueher aus, das Wortende.
    Woerter, die ganz in der Stille liegen (das kommt vor), bleiben.
    """
    def ueber(i):
        return 0 <= i < len(db) and db[i] > schwelle

    def sprachanteil(von, bis):
        i0, i1 = int(von / schritt), int(bis / schritt)
        if i1 <= i0:
            return 0.0
        n = sum(1 for k in range(max(0, i0), min(i1, len(db))) if ueber(k))
        return n / (i1 - i0)

    def strecke_davor(a, nicht_vor, hoechstens=1.50, mindestens=0.10):
        """Die letzte Sprechstrecke vor `a`, die nach `nicht_vor` beginnt.

        Whisper setzt ein Wort nicht nur zu frueh an, sondern auch zu
        SPAET. „beautifully" bekam am 09.12. das Fenster 11,49-11,72 und
        stand damit ganz in der Pause — gesprochen wurde es 10,94-11,26.
        Die Schrift erschien, als das Wort laengst vorbei war, und er
        meldete es zum zweiten Mal. Bis hierher kannte `worte_am_ton` nur
        die Richtung nach hinten.

        `nicht_vor` ist das Ende des vorigen Wortes: was davor liegt,
        gehoert ihm, nicht diesem Wort.
        """
        i_a = int(a / schritt)
        i_stop = max(int(nicht_vor / schritt), int((a - hoechstens) / schritt), 0)
        k = i_a - 1
        while k > i_stop and not ueber(k):
            k -= 1
        if k <= i_stop or not ueber(k):
            return None
        ende = (k + 1) * schritt
        while k > i_stop and ueber(k - 1):
            k -= 1
        anfang = k * schritt
        if anfang < nicht_vor or ende - anfang < mindestens:
            return None
        return anfang, ende

    gerueckt = verschoben = 0.0
    raus = []
    letztes_ende = 0.0
    for c in cues:
        ws = []
        for w in c["woerter"]:
            a, b = w["start"], w["end"]
            i, j = int(a / schritt), int(b / schritt)
            treffer = [k for k in range(i, min(j + 1, len(db))) if ueber(k)]
            # Ein einzelner Ausreisser ueber der Schwelle machte ein Wort
            # bisher zum „Treffer", auch wenn sein Fenster zu zwei Dritteln
            # in der Stille lag — dann blieb es stehen, wo Whisper es
            # hingelegt hatte. So klebte „when" am 09.12. am Satz davor,
            # obwohl zwischen beiden 1,2 s Pause liegen. Entscheidend ist
            # der Anteil, nicht die blosse Existenz eines Treffers.
            if treffer and sprachanteil(a, b) >= 0.35:
                a2 = treffer[0] * schritt
                b2 = (treffer[-1] + 1) * schritt
                # Der ERSTE Ton im Fenster ist nicht immer der Wortanfang:
                # am Fensterbeginn klingt oft noch das Wort davor aus.
                # Gemessen am 08.12.: "why" bekam das Fenster 39,14-41,06,
                # bei 39,14 lief noch das Ende von "strength", dann 1,5 s
                # Stille, und erst ab 40,95 das Wort selbst. Der erste
                # Treffer lag also bei 39,15 und es wurde nicht gerueckt.
                # Regel: ein Wort beginnt nach der LETZTEN langen Stille in
                # seinem Fenster.
                lauf = 0
                for k in range(i, min(j + 1, len(db))):
                    if not ueber(k):
                        lauf += 1
                    else:
                        if lauf * schritt > 0.25:
                            a2 = k * schritt
                        lauf = 0
                # Hoechstens 0,9 s rucken, ABSOLUT — nicht anteilig an der
                # Wortdauer. Die anteilige Grenze (0,6 der Dauer) hat genau
                # die Faelle blockiert, um die es geht: Whisper gibt einem
                # Wort nach einer Pause ein langes Fenster, und dann liegt
                # der echte Sprechbeginn jenseits von 60 %. Gemessen am
                # 08.12.: "THERE'S NO" stand 590 ms vor dem Ton bei einem
                # Pegel von -66,8 dB, also in echter Stille, und wurde
                # trotzdem nicht gerueckt.
                # Ein Hauch Vorlauf bleibt, damit eine leise Anfangssilbe
                # (ein stimmloses s) nicht abgeschnitten wirkt.
                # Grenze 2,5 s, nicht 0,9: Whisper kann einem Wort ein
                # Fenster geben, das fast zwei Sekunden vor dem Wort in der
                # Stille beginnt. Gemessen am 08.12.: "why" bekam
                # 39,14-41,06, gesprochen wird es ab 40,95 - also 1,81 s
                # Vorlauf, der an der alten Grenze haengenblieb. Zwischen a
                # und a2 liegt per Konstruktion durchgehend Stille, darum ist
                # das Ruecken auch ueber eine lange Strecke richtig.
                if a2 - a > rand and a2 - a <= 2.50:
                    a2 = max(a, a2 - 0.06)
                    gerueckt += 1
                    verschoben += a2 - a
                    a = a2
                if b - b2 > rand:
                    b = max(b2, a + 0.08)
            else:
                # Das Wort liegt (fast) GANZ in der Stille — Whisper hat es vor die
                # Pause gesetzt, in die es nicht gehoert. Der schlimmste
                # Einzelfall am 08.12.: "WHEN YOU'RE" stand 730 ms vor dem
                # Ton, weil sein ganzes Fenster (52,32-53,26) in einer Pause
                # lag, die erst bei 53,00 endet. Bis dahin blieben solche
                # Woerter unangetastet. Jetzt wandert das Wort auf den
                # naechsten Sprechbeginn.
                # Erst rueckwaerts: liegt direkt davor eine Sprechstrecke,
                # die keinem anderen Wort gehoert, wurde das Wort zu SPAET
                # angesetzt. Sonst vorwaerts auf den naechsten Sprechbeginn.
                zurueck = strecke_davor(a, letztes_ende)
                k = j
                grenze = int((a + 2.50) / schritt)
                while k < min(grenze, len(db)) and not ueber(k):
                    k += 1
                vor = k * schritt if ueber(k) else None
                if zurueck and (vor is None or a - zurueck[1] < vor - b):
                    gerueckt += 1
                    verschoben += a - zurueck[0]
                    a, b = zurueck[0], max(zurueck[1], zurueck[0] + 0.15)
                elif vor is not None:
                    neu_a = max(a, vor - 0.06)
                    gerueckt += 1
                    verschoben += neu_a - a
                    b = max(b, neu_a + 0.15)
                    a = neu_a
            ws.append({**w, "start": a, "end": b})
            letztes_ende = b
        raus.append({**c, "woerter": ws,
                     "start": ws[0]["start"], "end": ws[-1]["end"]})
    return raus, gerueckt, (verschoben / gerueckt if gerueckt else 0.0)


def wortenden_nachziehen(cues, db, schwelle, schritt, hoechstens=0.60):
    """Ein Wort, das noch gesprochen wird, darf nicht verschwinden.

    `worte_am_ton` kuerzt ein zu langes Wortfenster, verlaengert aber nie
    ein zu kurzes — der letzte Ton im Fenster kann ja nicht hinter dem
    Fenster liegen. Genau daran lag sein „abgeschnitten": „beautifully"
    wird 11,55-12,35 gesprochen, Whisper gab ihm bis 11,72, und die
    Schrift war weg, waehrend er das Wort noch sprach. Dieselbe Ursache
    hatten „important" am 08.12. und „life" am 07.12.

    Laeuft am Wortende noch Sprache, wandert das Ende bis zum Ende dieser
    Strecke — hoechstens bis zum Beginn des naechsten Wortes, denn das
    gehoert ihm.
    """
    def ueber(i):
        return 0 <= i < len(db) and db[i] > schwelle

    flach = [(ci, wi) for ci, c in enumerate(cues)
             for wi in range(len(c["woerter"]))]
    raus = [dict(c, woerter=[dict(w) for w in c["woerter"]]) for c in cues]
    gezogen = 0
    for n, (ci, wi) in enumerate(flach):
        w = raus[ci]["woerter"][wi]
        if not ueber(int(w["end"] / schritt)):
            continue
        if n + 1 < len(flach):
            c2, w2 = flach[n + 1]
            schranke = raus[c2]["woerter"][w2]["start"]
        else:
            schranke = w["end"] + hoechstens
        grenze = min(schranke, w["end"] + hoechstens)
        k = int(w["end"] / schritt)
        while k * schritt < grenze and ueber(k):
            k += 1
        neu_ende = min(k * schritt, grenze)
        if neu_ende > w["end"] + 0.02:
            w["end"] = neu_ende
            gezogen += 1
    for c in raus:
        c["start"], c["end"] = c["woerter"][0]["start"], c["woerter"][-1]["end"]
    return raus, gezogen


def an_stille_trennen(cues, db, schwelle, schritt, max_stille=0.35):
    """Eine Einblendung aufteilen, in der eine echte Sprechpause liegt.

    `whisper_cues` erkennt die Satzgrenze an der Luecke ZWISCHEN den
    Wortzeiten — und die ist unbrauchbar, wenn Whisper ein Wort vor einer
    Pause nach hinten dehnt. So landeten "…does your strength." und
    "Why are initiations…" in EINER Zeile ("STRENGTH WHY"), obwohl zwischen
    beiden 1,58 s Stille liegen, und zwar in jeder Fassung gleich.

    Hier wird nach dem Anklemmen am Ton nachgesehen: liegt zwischen zwei
    Woertern einer Einblendung eine Stille ueber `max_stille`, wird dort
    getrennt. Die Satzgrenze ist damit gemessen statt geraten.
    """
    def stille(von, bis):
        i0, i1 = int(von / schritt), int(bis / schritt)
        lauf = best = 0
        for k in range(max(0, i0), min(i1, len(db))):
            if db[k] <= schwelle:
                lauf += 1
                best = max(best, lauf)
            else:
                lauf = 0
        return best * schritt

    raus = []
    for c in cues:
        ws = c["woerter"]
        teil = [ws[0]]
        for vor, w in zip(ws, ws[1:]):
            if stille(vor["end"], w["start"]) > max_stille:
                raus.append({**c, "woerter": list(teil),
                             "start": teil[0]["start"], "end": teil[-1]["end"],
                             "text": " ".join(x["t"] for x in teil),
                             "grund": "stille"})
                teil = []
            teil.append(w)
        if teil:
            raus.append({**c, "woerter": list(teil),
                         "start": teil[0]["start"], "end": teil[-1]["end"],
                         "text": " ".join(x["t"] for x in teil)})
    return raus


# Woerter, die am Ende einer Einblendung nichts verloren haben: sie
# eroeffnen, was erst in der naechsten Zeile steht. Seine Ansage vom
# 09.12.: *„without no challenge - da ist kein no. no story without - das
# no sollte erst hier stehen."* Ein Artikel gehoert zu seinem Substantiv,
# ein Aufzaehlungs-„no" zu dem, was es verneint.
ZEILENENDE_TABU = {
    "no", "a", "an", "the", "my", "your", "his", "her", "its", "our",
    "their", "these", "those", "every", "each",
}


def satzteil_umhaengen(cues, luecke=0.30):
    """Ein eroeffnendes Wort an den Anfang der naechsten Einblendung holen.

    „WITHOUT CHALLENGE NO" las er als einen Satz — das „no" gehoert zu
    „no wins without an opponent", das erst danach kommt. Umgehaengt wird
    nur, wenn das Wort zeitlich am naechsten klebt; liegt eine Pause
    dazwischen, bleibt es, wo es ist.
    """
    raus = [dict(c, woerter=list(c["woerter"])) for c in cues]
    umgehaengt = []
    for i in range(len(raus) - 1):
        c, n = raus[i], raus[i + 1]
        while (len(c["woerter"]) > 1
               and c["woerter"][-1]["t"].strip(" ,.?!—-").lower()
                   in ZEILENENDE_TABU
               and n["woerter"][0]["start"] - c["woerter"][-1]["end"] <= luecke):
            w = c["woerter"].pop()
            n["woerter"].insert(0, w)
            umgehaengt.append(w["t"])
        for x in (c, n):
            x["text"] = " ".join(y["t"] for y in x["woerter"])
            x["start"], x["end"] = x["woerter"][0]["start"], x["woerter"][-1]["end"]
    return raus, umgehaengt


def loecher_schliessen(cues, max_loch=0.80):
    """Kurze Luecken zwischen Einblendungen zuziehen.

    Seine Ansage vom 09.12.: *„0:19 Schrift ueberhaupt nicht kongruent zur
    Stimme."* An der Stelle stand „but", dann 0,6 s lang NICHTS, dann „an
    inherent part of" — mitten im Satz. Gemessen ist das richtig, er holt
    dort Luft; im Bild liest es sich als Aussetzer.

    Eine Einblendung bleibt deshalb stehen, bis die naechste kommt, solange
    die Luecke kurz ist. Endet sie auf einem Satzzeichen, bleibt das Loch:
    dort ist die Zaesur gewollt.
    """
    raus = [dict(c) for c in cues]
    zu = 0
    for i in range(len(raus) - 1):
        luecke = raus[i + 1]["start"] - raus[i]["end"]
        if 0 < luecke <= max_loch and not raus[i]["text"].rstrip().endswith(
                (".", "?", "!", "…")):
            raus[i]["end"] = raus[i + 1]["start"]
            zu += 1
    return raus, zu


def gruende_nachmessen(cues, db, schwelle, schritt, max_stille=0.25):
    """Die Trenngruende am Ton nachpruefen, nachdem die Woerter geklemmt sind.

    `whisper_cues` vergibt den Grund, aus dem eine Einblendung schliesst
    ("stille", "pause", "abschnitt"), noch an Whispers eigenen Zeiten — und
    die sind genau das, was `worte_am_ton` danach korrigiert. Was dann als
    Satzgrenze gilt, ist oft keine: "and" trug am 09.12. den Grund "stille",
    obwohl das naechste Wort lueckenlos anschloss, und war damit vom
    Zusammenlegen ausgeschlossen. 27 von 88 Einblendungen bestanden deshalb
    aus einem einzigen Wort.

    Hier wird nach dem Klemmen nachgesehen: liegt an der Naht wirklich eine
    Pause? Wenn nicht, war es bloss eine volle Zeile. "satz" bleibt
    unangetastet — ein Punkt ist eine Grenze, auch ohne Pause davor.
    """
    if db is None or schwelle is None:
        return cues
    def pause_an_der_naht(c, n, rand=0.30):
        von = max(c["start"], c["end"] - rand)
        bis = min(n["end"], n["start"] + rand)
        i0, i1 = int(von / schritt), int(bis / schritt)
        lauf = best = 0
        for k in range(max(0, i0), min(i1, len(db))):
            if db[k] <= schwelle:
                lauf += 1
                best = max(best, lauf)
            else:
                lauf = 0
        return best * schritt > max_stille

    raus, geloest = [], 0
    for i, c in enumerate(cues):
        if (c.get("grund") in {"stille", "pause", "abschnitt"}
                and i + 1 < len(cues)
                and not pause_an_der_naht(c, cues[i + 1])):
            c = {**c, "grund": "voll"}
            geloest += 1
        raus.append(c)
    return raus, geloest


# Woerter, die einen neuen Satzteil eroeffnen. Vor ihnen wird nie
# zusammengelegt. Seine Ansage vom 09.12.: *„du kannst eigentlich nicht die
# Woerter, wenn 'n Hauptsatz in den Nebensatz geht, kannst du die nicht
# einfach so zusammen zeigen."*
SATZTEIL_BEGINN = {
    "and", "but", "or", "nor", "yet", "so", "because", "that", "which",
    "who", "whom", "whose", "when", "where", "while", "if", "though",
    "although", "since", "unless", "until", "after", "before", "than",
    "whether", "as", "for",
}

# Woerter, die allein in einer Einblendung nichts sagen. Er am 09.12.:
# „are steht da ganz alllein wtf?!" — „ARE" stand 0,55 s lang fuer sich,
# waehrend „INITIATION YOU" davor eine eigene Einblendung war. Die
# Mindeststandzeit greift da nicht: „ARE" steht lange genug, es ist nur
# sinnlos ohne seinen Satz. Ein Inhaltswort wie „RESISTANCE" darf allein
# stehen, ein Hilfsverb oder eine Konjunktion nicht.
FUELLWORT = {
    "a", "an", "the", "and", "but", "or", "nor", "so", "as", "yet",
    "is", "are", "was", "were", "be", "been", "am",
    "do", "does", "did", "have", "has", "had",
    "will", "would", "can", "could", "should", "may", "might", "must",
    "to", "of", "in", "on", "at", "by", "for", "with", "from", "into",
    "i", "you", "he", "she", "it", "we", "they", "me", "him", "her",
    "my", "your", "his", "its", "our", "their",
    "that", "this", "these", "those", "there", "here",
    "no", "not", "if", "when", "where", "why", "how", "than", "then",
}


def bloss_fuellwort(c):
    """Traegt die Einblendung nur ein einziges Funktionswort?"""
    w = [x.strip(" ,.?!—-") for x in c["text"].split()]
    w = [x for x in w if x]
    return len(w) == 1 and w[0].lower() in FUELLWORT


def kurze_zusammenfassen(cues, min_dauer, db=None, schwelle=None,
                        schritt=0.01, max_zeichen=22, luecke=0.10,
                        max_stille=0.25):
    """Zwei zu kurze Einblendungen zu einer machen, statt sie flackern zu lassen.

    Bei schneller Rede sind zwei Woerter in 0,17 s gesprochen — fuenf Bilder,
    die niemand liest. Verlaengern geht nicht, die naechste Einblendung
    schliesst direkt an. Also werden sie zusammengelegt: aus „where you" +
    „learn about" wird eine Zeile, die doppelt so lange steht.

    Verschmolzen wird NUR, was ohnehin bloss wegen der Wortzahl geschlossen
    wurde (`grund == "voll"`). Seine Regel vom 20.10. bleibt unangetastet:
    eine Einblendung laeuft nie ueber eine Satzgrenze, eine Atempause oder
    einen Abschnittswechsel.
    """
    def stille_dazwischen(c, n, rand=0.30):
        """Liegt zwischen zwei Einblendungen eine echte Sprechpause?

        Die Luecke zwischen den Zeiten allein genuegt nicht: Whisper dehnt
        ein Wort vor einer Pause nach hinten, dann sieht die Luecke klein
        aus, obwohl eine Pause dazwischenliegt. So wurde "…does your
        strength." mit "Why are…" zu einer Zeile "STRENGTH WHY" verschmolzen,
        ueber die Satzgrenze hinweg. Gemessen wird deshalb am Ton.

        Gemessen wird aber nur um die Naht herum, nicht ueber beide
        Einblendungen hinweg. Die alte Fassung nahm die ganze Spanne von
        `c.start` bis `n.end` — damit blockierte jede Stille INNERHALB der
        zweiten Einblendung das Zusammenlegen. So blieb am 09.12. "ARE"
        allein stehen: das Wort selbst stand 0,2 s, sein Fenster 0,63 s,
        und die 0,4 s Nachlauf darin galten als Satzgrenze.
        """
        if db is None or schwelle is None:
            return False
        von = max(c["start"], c["end"] - rand)
        bis = min(n["end"], n["start"] + rand)
        i0, i1 = int(von / schritt), int(bis / schritt)
        lauf = best = 0
        for k in range(max(0, i0), min(i1, len(db))):
            if db[k] <= schwelle:
                lauf += 1
                best = max(best, lauf)
            else:
                lauf = 0
        return best * schritt > max_stille

    def zusammen_gehoert(c, n):
        """Muss diese Einblendung mit der naechsten zu einer werden?

        Zwei Gruende: sie steht zu kurz, um gelesen zu werden — oder eine
        der beiden traegt bloss ein Funktionswort, das allein nichts sagt.
        Fuer den zweiten Fall ist die Zeile ein paar Zeichen laenger
        erlaubt, weil ein „BUT" oder „ARE" die Zeile kaum verbreitert.
        """
        kurz = c["end"] - c["start"] < min_dauer
        fuell = bloss_fuellwort(c) or bloss_fuellwort(n)
        if not (kurz or fuell):
            return False
        # Nur zwei Zeichen Zugabe: bei 26 lief "and in that soul searching"
        # am 09.12. bis an den Kastenrand.
        grenze = max_zeichen + 2 if fuell else max_zeichen
        if n["woerter"][-1]["t"].strip(" ,.?!—-").lower() in ZEILENENDE_TABU:
            return False
        return len(c["text"]) + 1 + len(n["text"]) <= grenze

    raus = []
    i = 0
    while i < len(cues):
        c = dict(cues[i])
        while (c.get("grund") == "voll"
               and i + 1 < len(cues)
               and cues[i + 1]["start"] - c["end"] <= luecke
               and zusammen_gehoert(c, cues[i + 1])
               and not stille_dazwischen(c, cues[i + 1])
               # nicht ueber eine Satzteilgrenze hinweg
               and not c["text"].rstrip().endswith((",", ";", ":", "—", "-"))
               # Seine Regel vom 09.12. — kein Hauptsatz mit seinem Nebensatz
               # in einer Zeile. Sie gilt nicht, wenn die erste Einblendung
               # selbst nur ein Funktionswort traegt: "AND" allein stand
               # 0,19 s im Bild und gehoert ohnehin zu dem Nebensatz, den
               # "WHEN" eroeffnet — "AND WHEN YOU'RE IN THE" ist eine Zeile,
               # kein Satzbruch.
               and (bloss_fuellwort(c)
                    or cues[i + 1]["woerter"][0]["t"].strip(" ,.?!").lower()
                        not in SATZTEIL_BEGINN)):
            n = cues[i + 1]
            c = {**n,
                 "start": c["start"],
                 "end": n["end"],
                 "text": c["text"] + " " + n["text"],
                 "woerter": list(c["woerter"]) + list(n["woerter"])}
            i += 1
        raus.append(c)
        i += 1
    return raus


def cues_nachbessern(cues, db, schwelle, schritt, min_dauer=0.55,
                     max_nach=0.45):
    """Mindeststandzeit sichern, nachdem die Woerter am Ton sitzen.

    Verlaengert wird nur in freien Platz: bis kurz vor die naechste
    Einblendung. Wo keiner ist, bleibt es kurz — zwei Woerter koennen in
    0,3 s gesprochen sein, und die naechste Einblendung zu ueberschreiben
    waere schlimmer als eine kurze Standzeit.
    """
    def ueber(i):
        return 0 <= i < len(db) and db[i] > schwelle

    raus = []
    for k, c in enumerate(cues):
        s, e = c["start"], c["end"]
        naechster = cues[k + 1]["start"] if k + 1 < len(cues) else e + 9.9
        j = int(e / schritt)                   # spricht er beim Verschwinden?
        if ueber(j):
            grenze = int((e + max_nach) / schritt)
            while j < grenze and ueber(j):
                j += 1
            e = max(e, min(j * schritt, naechster - 0.04))
        if e - s < min_dauer:
            e = min(s + min_dauer, max(naechster - 0.04, s + 0.2))
        raus.append({**c, "start": s, "end": e})
    return raus


def maske_bauen(pfad, seite=KASTEN_SEITE, radius=KASTEN_RADIUS):
    from PIL import Image, ImageDraw
    m = Image.new("L", (seite, seite), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, seite - 1, seite - 1],
                                        radius=radius, fill=255)
    m.save(pfad)
    return pfad


# ------------------------------------------------------------------ Lauf

def main():
    ap = argparse.ArgumentParser(
        description="Williamson-Kasten, bewegte Schrift und Fotoblitze.")
    ap.add_argument("--bild", required=True,
                    help="Ausgabe von shorts-render.py OHNE Untertitel/Logo/Outro")
    ap.add_argument("--vorlage", required=True,
                    help="die geschnittene Vorlage (Tempo 1,0), fuer die Wortzeiten")
    ap.add_argument("--plan", required=True, help="derselbe Plan wie beim Rendern")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tempo", type=float, default=1.0)
    ap.add_argument("--model", default="medium")
    ap.add_argument("--lang", default=None)
    ap.add_argument("--worte", type=int, default=2)
    ap.add_argument("--pause", type=float, default=0.45)
    ap.add_argument("--korrekturen", default=None)
    ap.add_argument("--schlagworte", default="")
    ap.add_argument("--blitze", default="")
    ap.add_argument("--blitz-hoehe", type=float, default=0.95)
    ap.add_argument("--blitz-abfall", type=float, default=0.055)
    ap.add_argument("--srt-out", default=None)
    ap.add_argument("--crf", type=int, default=20)
    ap.add_argument("--kasten-y", type=int, default=380,
                    help="welche 1080er Zeile des Vollbildes in den Kasten kommt")
    ap.add_argument("--logo", default=None)
    ap.add_argument("--logo-breite", type=int, default=300)
    ap.add_argument("--logo-oben", type=int, default=1520)
    # Nachgemessen an der gebrannten ASS, nicht gerechnet: ASS-Punkte sind
    # NICHT die Punkte der Schriftdatei. 58 ergab 27 px x-Hoehe, gebraucht
    # sind die gemessenen 32 -> 69. Beim grossen Wort 100 -> 48 px, noetig
    # sind 60 -> 125.
    ap.add_argument("--groesse", type=int, default=76)
    ap.add_argument("--groesse-stark", type=int, default=136)
    # Lesbarkeit auf hellem Grund. Seine Ansage vom 18.11.: *„dadurch, dass
    # ich ein weisses T-Shirt trage, ist die halt nicht optimal lesbar."*
    # Williamson setzt OHNE Kontur — hier steht eine halbdurchsichtige, die
    # auf dunklem Grund nicht auffaellt und auf hellem traegt.
    # Die geschwungene Kursive hat Haarlinien und verschwindet auf Weiss
    # eher als die Grotesk — darum traegt sie eine Spur mehr.
    ap.add_argument("--min-standzeit", type=float, default=0.55,
                    help="kuerzeste Standzeit einer Einblendung in Sekunden")
    ap.add_argument("--kontur", type=float, default=1.8)
    ap.add_argument("--kontur-stark", type=float, default=2.3)
    ap.add_argument("--schatten", type=float, default=3.5)
    a = ap.parse_args()

    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    schnitte = plan["einstellungen"] if isinstance(plan, dict) else plan

    paare = SR.korrekturen_lesen(a.korrekturen)
    cues, lang = SR.whisper_cues(a.vorlage, a.model, a.lang, worte=a.worte,
                                 paare=paare, pause=a.pause)
    print(f"  Transkript: {len(cues)} Einblendungen, Sprache {lang}")
    db, schwelle, schritt = sprechfenster(a.vorlage)
    worte_ges = sum(len(c["woerter"]) for c in cues)
    cues, n_wort, mittel = worte_am_ton(cues, db, schwelle, schritt)
    # Die Mindeststandzeit gilt im FERTIGEN Short, nicht in der Vorlage.
    # Die Vorlage laeuft auf Tempo 1,0, das Short auf `--tempo` - 0,55 s in
    # der Vorlage sind bei Tempo 1,2 nur 0,46 s im Bild. Genau darum stand
    # das letzte Wort "life" wieder zu kurz, obwohl die Grenze gesetzt war.
    cues, gezogen = wortenden_nachziehen(cues, db, schwelle, schritt)
    if gezogen:
        print(f"  Wortenden nachgezogen: {gezogen} Woerter wurden noch "
              f"gesprochen, als die Schrift endete")
    vor_trennen = len(cues)
    cues = an_stille_trennen(cues, db, schwelle, schritt)
    if len(cues) != vor_trennen:
        print(f"  An gemessenen Sprechpausen getrennt: "
              f"{vor_trennen} -> {len(cues)}")
    cues, umgehaengt = satzteil_umhaengen(cues)
    if umgehaengt:
        print(f"  Vom Zeilenende an den Anfang geholt: {', '.join(umgehaengt)}")
    cues, geloest = gruende_nachmessen(cues, db, schwelle, schritt)
    if geloest:
        print(f"  Trenngruende am Ton nachgemessen: {geloest} Naehte "
              f"waren doch keine Pause")
    min_vorlage = a.min_standzeit * a.tempo
    vor_zusammen = len(cues)
    cues = kurze_zusammenfassen(cues, min_vorlage, db, schwelle, schritt)
    cues = cues_nachbessern(cues, db, schwelle, schritt,
                            min_dauer=min_vorlage)
    cues, zugezogen = loecher_schliessen(cues)
    if zugezogen:
        print(f"  Kurze Luecken zugezogen: {zugezogen}")
    if len(cues) != vor_zusammen:
        print(f"  Zu kurze Einblendungen zusammengelegt: "
              f"{vor_zusammen} -> {len(cues)}")
    kurz = sum(1 for c in cues if c["end"] - c["start"] < min_vorlage - 0.01)
    print(f"  Am Ton festgemacht: {n_wort:.0f} von {worte_ges} Woertern "
          f"gerueckt, im Mittel {mittel * 1000:.0f} ms, "
          f"Schwelle {schwelle:.1f} dB"
          + (f"; {kurz} Standzeiten bleiben unter {a.min_standzeit:.2f}s"
             if kurz else ""))
    if kurz:
        print(f"  (Mindeststandzeit {a.min_standzeit:.2f}s im Short = "
              f"{min_vorlage:.2f}s in der Vorlage)")
    if a.srt_out:
        n = SR.cues_als_srt(cues, a.srt_out, tempo=a.tempo)
        print(f"  {n} Zeilen nach {a.srt_out}")
    # Die Lippen des Plans gelten im Vollbild. Im Kasten steht die Zeile
    # IMMER in der Kastenmitte — gemessen 0,493 / 0,499 / 0,494.

    toene, takt = kasten_toene(a.bild, a.kasten_y)
    print(f"  Toenung: {len(toene)} Proben ({takt}/s), erste "
          f"{tuple(round(v) for v in toene[0]) if toene else '—'}")

    ass = str(Path(a.out).with_suffix(".kino.ass"))
    sw = [s for s in a.schlagworte.split(",") if s.strip()]
    n = ass_kino(cues, ass, tempo=a.tempo, schlagworte=sw, toene=toene, takt=takt,
                 groesse=a.groesse, groesse_stark=a.groesse_stark,
                 kontur=a.kontur, kontur_stark=a.kontur_stark,
                 schatten=a.schatten)
    print(f"  {n} Dialogzeilen, {len(sw)} Schlagwoerter: {', '.join(sw) or '—'}")

    maske = str(Path(a.out).with_suffix(".maske.png"))
    maske_bauen(maske)

    zeiten = [float(x) for x in a.blitze.split(",") if x.strip()]
    bl = blitz_kette(zeiten, a.blitz_hoehe, a.blitz_abfall)

    eing = ["-i", a.bild, "-i", maske]
    # Der Blitz gehoert IN den Kasten. Auf das ganze Bild gelegt hellt er
    # auch den schwarzen Rand auf — dann blitzt nicht die Szene, sondern
    # das Telefon. Deshalb sitzt er vor dem Zusammensetzen.
    kasten = (f"crop={SR.W}:{SR.W}:0:{a.kasten_y},"
              f"scale={KASTEN_SEITE}:{KASTEN_SEITE}:flags=lanczos")
    if bl:
        kasten += "," + bl
        print(f"  {len(zeiten)} Fotoblitze im Kasten bei "
              f"{', '.join('%.2f' % t for t in zeiten)}")
    g = ["[0:v]split=2[src][bgq]",
         "[bgq]drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill[bg]",
         f"[src]{kasten}[k]",
         "[1:v]format=gray[m]",
         "[k][m]alphamerge[ka]",
         f"[bg][ka]overlay={KASTEN_X}:{KASTEN_OBEN}[c1]"]
    letzte = "c1"
    if a.logo:
        eing += ["-i", a.logo]
        g.append(f"[2:v]scale={a.logo_breite}:-1[lg]")
        g.append(f"[{letzte}][lg]overlay=(W-w)/2:{a.logo_oben}[c2]")
        letzte = "c2"
    g.append(f"[{letzte}]subtitles={ass}[c3]")
    letzte = "c3"

    cmd = [SR.FFMPEG, "-y"] + eing + [
        "-filter_complex", ";".join(g), "-map", f"[{letzte}]", "-map", "0:a?",
        "-r", "30", "-c:v", "libx264", "-preset", "medium",
        "-crf", str(a.crf), "-pix_fmt", "yuv420p", "-profile:v", "high",
        "-c:a", "copy", "-movflags", "+faststart", a.out]
    SR.run(cmd)
    mb = os.path.getsize(a.out) / 1e6
    print(f"  {a.out} — {SR.W}x{SR.H}, {mb:.1f} MB")


if __name__ == "__main__":
    main()
