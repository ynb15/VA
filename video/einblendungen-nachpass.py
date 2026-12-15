"""Nachpass auf einer Einblendungsliste: keine Einzelwoerter, Zeiten auf den Ton.

Laeuft NACH einem Lauf mit `--cues-out` und schreibt eine neue Liste, die mit
`--cues-in` zurueck in den Render geht. Die Untertitelkette in
`shorts-render.py` wird dabei nicht angefasst — was hier passiert, steht
ausserhalb und ist jederzeit nachzurechnen.

    python3 video/einblendungen-nachpass.py short-cues.json fenster.mkv \
            short-cues-neu.json

Drei Schritte, jeder mit Zahl im Protokoll:
 1. Einblendungen mit einem einzigen Wort werden mit den zeitlich
    anschliessenden Nachbarn neu gepackt (seine Ansage vom 15.12.: „keine
    Woerter einzeln!!!"). Bleibt eines allein, sagt das Protokoll, wie breit
    jede Paarung waere — manche Wortpaare passen schlicht nicht auf eine
    Zeile.
 2. Woerter, deren Anfang in GEMESSENER STILLE liegt, wandern auf den
    Toneinsatz. Nur die: eine Umrasterung aller Wortzeiten war der Fehler vom
    12.12. („absolut inkongruent").
 3. Einblendungen unter 0,30 s je Wort leihen sich Zeit vom naechsten Anfang,
    hoechstens 0,22 s. Nach vorne wird nie gezogen.

Zum Schluss die Probe: wie viele Einblendungen stehen noch vor ihrem Ton.
"""
import bisect
import importlib.util
import json
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("sr", HIER / "shorts-render.py")
sr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sr)
sys.path.insert(0, str(HIER))
from einsaetze import einsaetze                                # noqa: E402

GRENZE = sr.FRAGE_BREITE      # 907 px: gleiche Schrift, eine Zeile
LUECKE = 0.80                 # weiter entfernte Nachbarn werden nicht gepackt
SCHWELLE_DB = -42.0
MIND_PAUSE = 0.03
MIND_BLOCK = 0.12      # kuerzere Bloecke sind Atmer, keine Woerter
MINDEST_JE_WORT = 0.30
LEIHE = 0.22
VORLAUF = 0.80        # so weit darf ein Wort auf seinen Lauf nachgezogen werden


def sichtbar(c):
    return [w for w in (c.get("woerter") or [])
            if w["t"].strip() and sr._anzeige(w["t"], True)]


def text_von(ws):
    return " ".join(sr._anzeige(w["t"], True) for w in ws)


def breite(ws):
    return sr._breite_px(text_von(ws))


def _ist_i(w):
    return sr._kern(w["t"]) == "i"


def packen(pool, folgt_noch):
    """Beste Aufteilung des Fensters.

    Zwei Fehler werden gezaehlt und moeglichst vermieden, dann wird die
    schmalste Loesung genommen:
      * eine Gruppe mit einem einzigen Wort („keine Woerter einzeln!!!"),
      * eine Gruppe, die auf „I" endet (seine Ansage vom 15.12.: nach „I" muss
        immer ein Wort folgen, sonst sieht es komisch aus).
    `folgt_noch` sagt, ob hinter dem Fenster noch Text kommt — am Schluss des
    Shorts darf die letzte Gruppe auf „I" enden, dort folgt nichts mehr.
    """
    n = len(pool)
    best = [None] * (n + 1)
    best[0] = (0, 0, [])
    for k in range(1, n + 1):
        for g in (1, 2, 3):
            if g > k or best[k - g] is None:
                continue
            teil = pool[k - g:k]
            b = breite(teil)
            if b > GRENZE:
                continue
            fehler = 1 if g == 1 else 0
            if _ist_i(teil[-1]) and (k < n or folgt_noch):
                fehler += 1
            vor_f, vor_b, folge = best[k - g]
            kand = (vor_f + fehler, max(vor_b, b), folge + [teil])
            if best[k] is None or kand[:2] < best[k][:2]:
                best[k] = kand
    return best[n]


def fehlerhaft(c):
    """Einblendung, die so nicht stehen bleiben darf."""
    ws = sichtbar(c)
    return len(ws) == 1 or (ws and _ist_i(ws[-1]))


def nachpacken(cues):
    """Schritt 1. Gibt die Zahl der behobenen und die offenen Stellen zurueck."""
    behoben, offen, runde = 0, [], 0
    while True:
        runde += 1
        vorher, offen, i = behoben, [], 0
        while i < len(cues):
            if not fehlerhaft(cues[i]) or "?" in cues[i]["text"]:
                i += 1
                continue
            # Fenster: je ein Nachbar links und rechts, solange er zeitlich
            # anschliesst und keine Frage ist (eine Frage bleibt ganz).
            a = i
            while (a > 0 and cues[a]["start"] - cues[a - 1]["end"] <= LUECKE
                   and "?" not in cues[a - 1]["text"] and i - a < 2):
                a -= 1
            b = i
            while (b + 1 < len(cues)
                   and cues[b + 1]["start"] - cues[b]["end"] <= LUECKE
                   and "?" not in cues[b + 1]["text"] and b - i < 2):
                b += 1
            pool = [w for c in cues[a:b + 1] for w in sichtbar(c)]
            alt = sum(1 for c in cues[a:b + 1] if fehlerhaft(c))
            loesung = packen(pool, b + 1 < len(cues))
            if loesung and loesung[0] < alt:
                neu = [{"start": min(w["start"] for w in g),
                        "end": max(w["end"] for w in g),
                        "text": " ".join(w["t"] for w in g),
                        "woerter": g, "grund": "nachgepackt"}
                       for g in loesung[2]]
                behoben += alt - loesung[0]
                cues[a:b + 1] = neu
                i = a + len(neu)
                continue
            offen.append(cues[i])
            i += 1
        if behoben == vorher or runde >= 6:
            return behoben, offen


def laeufe_messen(ton):
    """Zusammenhaengende Sprechlaeufe — gröber als die feinen Bloecke.

    Ein Wort zerfaellt am Verschlusslaut in mehrere feine Bloecke; ein Lauf
    soll aber eine ganze Sprechstrecke sein. Darum 0,12 s Mindestpause.
    """
    return [(s, e) for s, e in einsaetze(ton, schwelle_db=-46.0, mind_pause=0.12)
            if e - s >= 0.08]


def auf_den_ton(cues, laeufe):
    """Schritt 2. Nur das anfassen, was MESSBAR falsch liegt.

    Zwei Dinge, mehr nicht:

    a) Ein Sprechlauf, auf dem kein einziges Wort liegt, ist ein gesprochenes
       Wort ohne Schrift. Am 15.12. lag „and" bei 17,68-18,29 s, geschrieben
       stand es bei 18,65 — sein Befund: *„bei 0:20 sagt er and und das Wort
       kommt viel zu spaet"*. Die Woerter, die diesem freien Lauf naeher sind
       als jedem anderen, werden auf ihn gelegt.
    b) Ein Wort, das VOR seinem Lauf beginnt (bis 0,80 s), wird auf den
       Laufanfang geschoben. Schrift vor dem Ton ist sein aelterer Einwand;
       0,71 s Vorlauf sieht man.

    Alles andere bleibt, wie Whisper es gesetzt hat. Eine Umrasterung ganzer
    Strecken war der Fehler vom 12.12. („absolut inkongruent"), und auch eine
    Neuverteilung ganzer Laeufe fasst zu viel an: sie haette hier 142 von 347
    Wortzeiten geaendert, um 11 zu verbessern.
    """
    alle = [w for c in cues for w in (c.get("woerter") or []) if w["t"].strip()]
    alle.sort(key=lambda w: w["start"])
    anf = [l[0] for l in laeufe]

    def lauf_von(t):
        j = bisect.bisect_right(anf, t) - 1
        return j if j >= 0 and t <= laeufe[j][1] else None

    def abstand(t, i):
        s, e = laeufe[i]
        return 0.0 if s <= t <= e else (s - t if t < s else t - e)

    belegt = {i for i, (s, e) in enumerate(laeufe)
              if any(w["start"] < e and w["end"] > s for w in alle)}
    frei = [i for i, (s, e) in enumerate(laeufe)
            if i not in belegt and e - s >= 0.25]

    gesetzt = 0
    for i in frei:
        s, e = laeufe[i]
        kand = [w for w in alle
                if lauf_von(w["start"]) is None and abstand(w["start"], i) < 1.2
                and all(abstand(w["start"], k) >= abstand(w["start"], i)
                        for k in range(max(0, i - 2), min(len(laeufe), i + 3)))]
        if not kand:
            continue
        a0 = min(w["start"] for w in kand)
        b0 = max(max(w["end"] for w in kand), a0 + 1e-6)
        f = (e - s) / (b0 - a0)
        for w in kand:
            w["start"] = s + (w["start"] - a0) * f
            w["end"] = max(s + (w["end"] - a0) * f, w["start"] + 0.06)
            gesetzt += 1

    # b) vor dem Lauf -> auf den Laufanfang. Liegt eine ganze Reihe davor
    #    (whisper hat dann den Satzanfang zu frueh gesetzt), wandert die Reihe
    #    als Ganzes, mit ihren Abstaenden.
    alle.sort(key=lambda w: w["start"])
    geschoben, k = 0, 0
    while k < len(alle):
        w = alle[k]
        if lauf_von(w["start"]) is not None:
            k += 1
            continue
        j = bisect.bisect_left(anf, w["start"])
        if j >= len(anf):
            break
        s = anf[j]
        if not (0.06 < s - w["start"] <= VORLAUF):
            k += 1
            continue
        m = k
        while m < len(alle) and alle[m]["start"] < s:
            m += 1
        reihe = alle[k:m]
        schluss = alle[m]["start"] if m < len(alle) else s + 0.30
        a0 = reihe[0]["start"]
        b0 = max(max(x["end"] for x in reihe), a0 + 1e-6)
        platz = min(schluss - s, b0 - a0)
        if platz < 0.08 * len(reihe):
            k = m
            continue
        f = platz / (b0 - a0)
        for x in reihe:
            x["start"] = s + (x["start"] - a0) * f
            x["end"] = max(s + (x["end"] - a0) * f, x["start"] + 0.06)
            geschoben += 1
        k = m

    for c in cues:
        ws = sichtbar(c)
        if ws:
            c["start"] = min(w["start"] for w in ws)
            c["end"] = max(w["end"] for w in ws)
    return gesetzt, geschoben, len(alle), [laeufe[i] for i in frei]


def lang_genug(cues):
    """Schritt 3. Zu kurze Einblendungen leihen vom naechsten Anfang."""
    cues.sort(key=lambda c: c["start"])
    geliehen = 0
    for k, c in enumerate(cues):
        soll = MINDEST_JE_WORT * (len(sichtbar(c)) or 1)
        if c["end"] - c["start"] >= soll:
            continue
        grenze = cues[k + 1]["start"] if k + 1 < len(cues) else c["end"] + LEIHE
        neu = min(c["start"] + soll, grenze, c["end"] + LEIHE)
        if neu > c["end"]:
            c["end"] = neu
            geliehen += 1
    return geliehen


def main(cues_datei, ton, raus):
    cues = json.loads(Path(cues_datei).read_text(encoding="utf-8"))
    vorher = [w["t"] for c in cues for w in (c.get("woerter") or [])]

    behoben, offen = nachpacken(cues)
    print(f"1) Einzelwoerter / „I\" am Zeilenende behoben: {behoben}; "
          f"offen: {len(offen)}")
    for c in offen:
        print(f"   {c['start']:7.3f} {c['text']!r} {breite(sichtbar(c)):.0f} px"
              f" — jede Paarung waere breiter als eine Zeile")

    bloecke = einsaetze(ton, schwelle_db=SCHWELLE_DB, mind_pause=MIND_PAUSE)
    anf = [b[0] for b in bloecke]
    ende = [b[1] for b in bloecke]

    def im_ton(t):
        j = bisect.bisect_right(anf, t) - 1
        return j >= 0 and t <= ende[j]

    laeufe = laeufe_messen(ton)
    davor = sum(1 for c in cues for w in (c.get("woerter") or [])
                if w["t"].strip() and not im_ton(w["start"]))
    gesetzt, geschoben, gesamt, frei = auf_den_ton(cues, laeufe)
    print(f"2) {len(laeufe)} Sprechlaeufe; {len(frei)} davon ohne ein Wort "
          f"darauf: " + (", ".join(f"{s:.2f}-{e:.2f}" for s, e in frei) or "—"))
    print(f"   {gesetzt} Woerter auf einen freien Lauf gesetzt, "
          f"{geschoben} knapp vor dem Lauf nachgezogen "
          f"— {gesetzt + geschoben} von {gesamt} Wortzeiten angefasst")
    danach = sum(1 for c in cues for w in (c.get("woerter") or [])
                 if w["t"].strip() and not im_ton(w["start"]))
    print(f"   Woerter, die in gemessener Stille beginnen: {davor} -> {danach}")
    print(f"3) Einblendungen verlaengert: {lang_genug(cues)}")

    # Die Wortfolge darf sich nicht geaendert haben — ein verlorenes Wort hat
    # ihn am 11.12. eine ganze Runde gekostet.
    nachher = [w["t"] for c in cues for w in (c.get("woerter") or [])]
    if vorher != nachher:
        raise SystemExit("ABBRUCH: die Wortfolge hat sich geaendert.")

    vorlauf = []
    for c in cues:
        ws = sichtbar(c)
        if not ws:
            continue
        t = ws[0]["start"]
        if im_ton(t):
            vorlauf.append(0.0)
        else:
            k = bisect.bisect_left(anf, t)
            vorlauf.append(round(anf[k] - t, 3) if k < len(anf) else 0.0)
    vorlauf.sort()
    print(f"Probe: {len(vorlauf)} Einblendungen, Median {vorlauf[len(vorlauf)//2]:+.3f} s "
          f"zum Toneinsatz, groesster Vorlauf {vorlauf[-1]:.3f} s, "
          f"{sum(1 for x in vorlauf if x > 0.15)} ueber 0,15 s davor")

    Path(raus).write_text(json.dumps(cues, ensure_ascii=False, indent=1),
                          encoding="utf-8")
    print(f"-> {raus}: {len(cues)} Einblendungen")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2],
         sys.argv[3] if len(sys.argv) > 3 else "cues-neu.json")
