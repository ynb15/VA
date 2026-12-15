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
MINDEST_JE_WORT = 0.30
LEIHE = 0.22


def sichtbar(c):
    return [w for w in (c.get("woerter") or [])
            if w["t"].strip() and sr._anzeige(w["t"], True)]


def text_von(ws):
    return " ".join(sr._anzeige(w["t"], True) for w in ws)


def breite(ws):
    return sr._breite_px(text_von(ws))


def packen(pool):
    """Beste Aufteilung: moeglichst keine Einzelwoerter, dann schmalste Zeile."""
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
            allein, maxb, folge = best[k - g]
            kand = (allein + (1 if g == 1 else 0), max(maxb, b), folge + [teil])
            if best[k] is None or kand[:2] < best[k][:2]:
                best[k] = kand
    return best[n]


def keine_einzelwoerter(cues):
    """Schritt 1. Gibt die Zahl der aufgeloesten und die offenen zurueck."""
    zusammen, offen, runde = 0, [], 0
    while True:
        runde += 1
        vorher, offen, i = zusammen, [], 0
        while i < len(cues):
            if len(sichtbar(cues[i])) != 1 or "?" in cues[i]["text"]:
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
            alt = sum(1 for c in cues[a:b + 1] if len(sichtbar(c)) == 1)
            loesung = packen(pool)
            if loesung and loesung[0] < alt:
                neu = [{"start": min(w["start"] for w in g),
                        "end": max(w["end"] for w in g),
                        "text": " ".join(w["t"] for w in g),
                        "woerter": g, "grund": "nachgepackt"}
                       for g in loesung[2]]
                zusammen += alt - loesung[0]
                cues[a:b + 1] = neu
                i = a + len(neu)
                continue
            offen.append(cues[i])
            i += 1
        if zusammen == vorher or runde >= 5:
            return zusammen, offen


def auf_den_ton(cues, anf, im_ton):
    """Schritt 2. Woerter, die in gemessener Stille beginnen, nachziehen."""
    alle = [w for c in cues for w in (c.get("woerter") or []) if w["t"].strip()]
    alle.sort(key=lambda w: w["start"])
    verschoben, k = 0, 0
    while k < len(alle):
        if im_ton(alle[k]["start"]):
            k += 1
            continue
        # Eine ganze Reihe kann in der Stille liegen: large-v3 verteilt sie
        # dann gleichmaessig. Die Reihe wird auf die Strecke zwischen dem
        # Toneinsatz und dem naechsten sicher sitzenden Wort gelegt.
        j = k
        while j < len(alle) and not im_ton(alle[j]["start"]):
            j += 1
        i_ein = bisect.bisect_left(anf, alle[k]["start"])
        if i_ein >= len(anf):
            break
        ein = anf[i_ein]
        bis = alle[j]["start"] if j < len(alle) else alle[j - 1]["end"]
        n = j - k
        if ein - alle[k]["start"] <= 0.06 or bis - ein < 0.06 * n:
            k = j
            continue
        schritt = (bis - ein) / n
        for m in range(n):
            w = alle[k + m]
            w["start"] = ein + m * schritt
            w["end"] = max(ein + (m + 1) * schritt, w["start"] + 0.06)
            verschoben += 1
        k = j
    for c in cues:
        ws = sichtbar(c)
        if ws:
            c["start"] = max(c["start"], min(w["start"] for w in ws))
            c["end"] = max(c["end"], max(w["end"] for w in ws))
    return verschoben, len(alle)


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

    zusammen, offen = keine_einzelwoerter(cues)
    print(f"1) Einzelwoerter aufgeloest: {zusammen}; noch allein: {len(offen)}")
    for c in offen:
        print(f"   {c['start']:7.3f} {c['text']!r} {breite(sichtbar(c)):.0f} px"
              f" — jede Paarung waere breiter als eine Zeile")

    bloecke = einsaetze(ton, schwelle_db=SCHWELLE_DB, mind_pause=MIND_PAUSE)
    anf = [b[0] for b in bloecke]
    ende = [b[1] for b in bloecke]

    def im_ton(t):
        j = bisect.bisect_right(anf, t) - 1
        return j >= 0 and t <= ende[j]

    print(f"2) {len(bloecke)} gemessene Sprechbloecke")
    verschoben, gesamt = auf_den_ton(cues, anf, im_ton)
    print(f"   in gemessener Stille begonnen, auf den Ton gelegt: "
          f"{verschoben} von {gesamt}")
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
