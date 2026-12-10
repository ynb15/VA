#!/usr/bin/env python3
"""Nur die Tonspur aus einer grossen MP4 im Drive holen.

Warum es das gibt: am 27.11. habe ich eine 28-GB-Schnittfassung durch
`DriveDatei` gestreamt, um sie zu transkribieren. Fuer 70 von 107 Minuten
Ton musste der Demuxer **41 GB** lesen, weil Ton und Bild verschachtelt
liegen und jedes Tonpaket nur mit den Videopaketen drumherum kommt. Danach
war das Drive-Tageslimit des Eigentuemers erschoepft und der Rest der Folge
nicht mehr erreichbar.

Die Datei ist aber kein Strom, sondern ein Index plus Daten. Im `moov`-Atom
steht fuer jedes Sample der Tonspur, an welchem Byte es liegt und wie lang
es ist (`stco`/`co64`, `stsc`, `stsz`). Wer die liest, holt genau diese
Bytes und sonst nichts: fuer eine zweistuendige Folge rund 100 MB statt
17 GB.

    python3 -I tonspur_holen.py <drive-file-id> <groesse-in-bytes> <ziel.aac>

Geschrieben wird AAC mit ADTS-Kopf je Sample — das liest PyAV und ffmpeg
direkt, ohne Remux. Bei einem anderen Tonkodek bricht das Skript ab und
sagt welcher; dann ist ein Container noetig und kein roher Strom.
"""
import os
import struct
import sys
import time

import requests

# -I nimmt das Skriptverzeichnis aus sys.path; drive_lesen.py liegt daneben.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drive_lesen import AbrufGekuerzt, DriveDatei, bestaetigte_url

# AAC-Abtastraten in der Reihenfolge des ADTS-Index.
RATEN = [96000, 88200, 64000, 48000, 44100, 32000, 24000, 22050,
         16000, 12000, 11025, 8000, 7350]


def kinder(buf, start, ende):
    """MP4-Atome in buf[start:ende] -> (typ, inhalt_start, inhalt_ende)."""
    p = start
    while p + 8 <= ende:
        gr = struct.unpack(">I", buf[p:p + 4])[0]
        typ = buf[p + 4:p + 8]
        kopf = 8
        if gr == 1:
            gr = struct.unpack(">Q", buf[p + 8:p + 16])[0]
            kopf = 16
        elif gr == 0:
            gr = ende - p
        if gr < kopf:
            return
        yield typ, p + kopf, p + gr
        p += gr


def finde(buf, start, ende, pfad):
    """Ersten Treffer eines Atompfads liefern, z.B. ('moov','trak')."""
    if not pfad:
        return start, ende
    for typ, a, e in kinder(buf, start, ende):
        if typ == pfad[0].encode():
            t = finde(buf, a, e, pfad[1:])
            if t:
                return t
    return None


def tonspur(buf, start, ende):
    """Die erste trak mit hdlr == 'soun' -> (stbl_start, stbl_ende)."""
    for typ, a, e in kinder(buf, start, ende):
        if typ != b"trak":
            continue
        h = finde(buf, a, e, ("mdia", "hdlr"))
        if h and buf[h[0] + 8:h[0] + 12] == b"soun":
            return finde(buf, a, e, ("mdia", "minf", "stbl"))
    return None


def tabelle(buf, stbl, typ):
    t = finde(buf, *stbl, (typ,))
    return buf[t[0]:t[1]] if t else None


def laenge_lesen(buf, p):
    """MPEG-4-Deskriptorlaenge: bis zu vier Bytes, oberstes Bit = es folgt noch eins."""
    wert = 0
    for _ in range(4):
        b = buf[p]; p += 1
        wert = (wert << 7) | (b & 0x7F)
        if not b & 0x80:
            break
    return wert, p


def dsi(buf, p):
    """Im esds den DecoderSpecificInfo (Tag 0x05) finden -> AudioSpecificConfig."""
    p += 4                                  # version + flags
    while p < len(buf):
        tag = buf[p]; p += 1
        lng, p = laenge_lesen(buf, p)
        if tag == 0x03:                     # ES_Descriptor
            p += 2
            flags = buf[p]; p += 1
            if flags & 0x80: p += 2
            if flags & 0x40: p += 1 + buf[p]
            if flags & 0x20: p += 2
            continue
        if tag == 0x04:                     # DecoderConfigDescriptor
            p += 13
            continue
        if tag == 0x05:                     # DecoderSpecificInfo
            return buf[p:p + lng]
        p += lng
    return None


def entpacken(stbl, buf):
    """-> (kodek, asc, [(offset, laenge), ...]) je Sample."""
    stsd = tabelle(buf, stbl, "stsd")
    kodek = stsd[12:16].decode("latin1")
    # Den esds direkt suchen statt den AudioSampleEntry-Kopf auszurechnen:
    # dessen Laenge haengt von der Version ab (v1 und v2 haben Zusatzfelder),
    # und ein Fehler von acht Bytes laesst die Suche ins Leere laufen -- genau
    # das ist beim ersten Lauf passiert.
    asc = None
    i = stsd.find(b"esds")
    if i > 0:
        asc = dsi(stsd, i + 4)

    stsz = tabelle(buf, stbl, "stsz")
    feste, anzahl = struct.unpack(">II", stsz[4:12])
    if feste:
        groessen = [feste] * anzahl
    else:
        groessen = list(struct.unpack(f">{anzahl}I", stsz[12:12 + 4 * anzahl]))

    co64 = tabelle(buf, stbl, "co64")
    if co64:
        n = struct.unpack(">I", co64[4:8])[0]
        chunks = list(struct.unpack(f">{n}Q", co64[8:8 + 8 * n]))
    else:
        stco = tabelle(buf, stbl, "stco")
        n = struct.unpack(">I", stco[4:8])[0]
        chunks = list(struct.unpack(f">{n}I", stco[8:8 + 4 * n]))

    stsc = tabelle(buf, stbl, "stsc")
    n = struct.unpack(">I", stsc[4:8])[0]
    eintraege = [struct.unpack(">III", stsc[8 + 12 * i:20 + 12 * i]) for i in range(n)]

    # Sample-Offsets ausrechnen: je Chunk so viele Samples, wie stsc sagt.
    proben, s = [], 0
    for k, (erster, pro_chunk, _) in enumerate(eintraege):
        letzter = eintraege[k + 1][0] - 1 if k + 1 < len(eintraege) else len(chunks)
        for c in range(erster, letzter + 1):
            off = chunks[c - 1]
            for _ in range(pro_chunk):
                if s >= len(groessen):
                    break
                proben.append((off, groessen[s]))
                off += groessen[s]
                s += 1
    return kodek, asc, proben


def adts(asc, laenge):
    """7-Byte-ADTS-Kopf aus dem AudioSpecificConfig."""
    profil = (asc[0] >> 3) - 1                     # AOT-1
    rate_i = ((asc[0] & 0x07) << 1) | (asc[1] >> 7)
    kanaele = (asc[1] >> 3) & 0x0F
    gesamt = laenge + 7
    return bytes([
        0xFF, 0xF1,
        ((profil & 3) << 6) | ((rate_i & 0xF) << 2) | ((kanaele >> 2) & 1),
        ((kanaele & 3) << 6) | ((gesamt >> 11) & 3),
        (gesamt >> 3) & 0xFF,
        ((gesamt & 7) << 5) | 0x1F,
        0xFC])


def main():
    fid, groesse, ziel = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    d = DriveDatei(bestaetigte_url(fid), groesse, cache_mb=256)

    # moov suchen, indem die obersten Atome der Reihe nach abgelaufen werden.
    # Die alte Fassung las die ersten 16 und die letzten 32 MiB und parste sie
    # ab Pufferanfang. Bei einer 31-GB-Datei liegt dieser Anfang mitten im
    # `mdat`, also wurde Muell geparst und das moov nicht gefunden, obwohl es
    # im gelesenen Bereich lag. Jetzt werden nur die 16-Byte-Koepfe geholt.
    kopf = moov = None
    off = 0
    while off < groesse - 8:
        d.pos = off
        k = d.read(16)
        if len(k) < 8:
            break
        gr = struct.unpack(">I", k[0:4])[0]
        typ = k[4:8]
        hdr = 8
        if gr == 1:
            gr = struct.unpack(">Q", k[8:16])[0]
            hdr = 16
        elif gr == 0:
            gr = groesse - off
        if typ == b"moov":
            d.pos = off
            kopf = d.read(gr)
            moov = (hdr, gr)
            break
        if gr < hdr:
            break
        off += gr
    if kopf is None:
        sys.exit("kein moov gefunden — die obersten Atome enthalten keins")

    stbl = tonspur(kopf, *moov)
    if not stbl:
        sys.exit("keine Tonspur im moov")
    kodek, asc, proben = entpacken(stbl, kopf)
    print(f"Kodek {kodek}, {len(proben)} Samples, "
          f"moov gelesen mit {d.gelesen/2**20:.1f} MiB", flush=True)
    if kodek not in ("mp4a",) or not asc:
        sys.exit(f"Kodek {kodek!r} ist kein AAC mit esds — hier braucht es einen Remux")
    print(f"  {RATEN[((asc[0] & 7) << 1) | (asc[1] >> 7)]} Hz, "
          f"{(asc[1] >> 3) & 0xF} Kanaele", flush=True)

    netto = sum(l for _, l in proben)
    print(f"  Tondaten netto {netto/2**20:.1f} MiB von {groesse/2**30:.1f} GiB "
          f"= Faktor {groesse/max(netto,1):.0f}", flush=True)

    # Benachbarte Samples zu einem Abruf zusammenfassen.
    proben.sort()
    bloecke, a, e = [], proben[0][0], proben[0][0] + proben[0][1]
    for off, lng in proben[1:]:
        if off == e:
            e = off + lng
        else:
            bloecke.append((a, e)); a, e = off, off + lng
    bloecke.append((a, e))
    print(f"  {len(bloecke)} zusammenhaengende Bereiche", flush=True)

    # NICHT ueber DriveDatei lesen. Die holt 8-MiB-Bloecke, und die
    # Tonstuecke liegen ueber die ganze Datei verstreut -- ein Block je
    # Stueck, also wieder die volle Dateigroesse. Beim ersten Lauf waren
    # nach 800 von 19717 Bereichen schon 680 MiB durch. Stattdessen je
    # Bereich eine eigene Bereichsanfrage, und benachbarte zusammenfassen,
    # solange die Luecke dazwischen billiger ist als eine neue Anfrage.
    LUECKE = 256 << 10
    gross = []
    a, e = bloecke[0]
    for x, y in bloecke[1:]:
        if x - e <= LUECKE:
            e = y
        else:
            gross.append((a, e)); a, e = x, y
    gross.append((a, e))
    summe = sum(y - x for x, y in gross)
    print(f"  zusammengefasst auf {len(gross)} Anfragen, {summe/2**20:.0f} MiB",
          flush=True)

    # Nebenlaeufig holen: fast 20.000 Anfragen nacheinander brauchen
    # Stunden, die Zeit geht fast vollstaendig in Latenz. Zwoelf Faeden mit
    # je eigener Sitzung -- requests.Session ist nicht dafuer gedacht,
    # zwischen Faeden geteilt zu werden.
    import threading
    from concurrent.futures import ThreadPoolExecutor

    lokal = threading.local()
    daten, zaehler, sperre = {}, [0, 0], threading.Lock()

    def hole(bereich):
        a, e = bereich
        s = getattr(lokal, "s", None)
        if s is None:
            s = lokal.s = requests.Session()
        for versuch in range(4):
            try:
                r = s.get(d.url, timeout=180,
                          headers={"Range": f"bytes={a}-{e-1}"})
                if len(r.content) == e - a:
                    break
            except Exception:
                if versuch == 3:
                    raise
            if versuch == 3:
                raise AbrufGekuerzt(
                    f"Bereich {a}-{e}: {len(r.content)} statt {e-a} Bytes "
                    f"(HTTP {r.status_code}) -- Tageslimit oder gekuerzt")
            time.sleep(2 ** versuch)
        with sperre:
            daten[a] = r.content
            zaehler[0] += 1
            zaehler[1] += len(r.content)
            if zaehler[0] % 1000 == 0:
                print(f"  {zaehler[0]}/{len(gross)}, {zaehler[1]/2**20:.0f} MiB",
                      flush=True)

    with ThreadPoolExecutor(max_workers=12) as pool:
        list(pool.map(hole, gross))
    d.gelesen = zaehler[1]

    # Ueber die Bereichsanfaenge binaer suchen statt linear: bei
    # hunderttausend Samples und tausenden Bereichen ist die lineare
    # Variante quadratisch und laeuft Minuten statt Sekunden.
    import bisect
    anfaenge = sorted(daten)
    with open(ziel, "wb") as f:
        for off, lng in proben:
            k = bisect.bisect_right(anfaenge, off) - 1
            a = anfaenge[k]
            roh = daten[a][off - a:off - a + lng]
            if len(roh) != lng:
                sys.exit(f"Sample bei {off} unvollstaendig: {len(roh)} statt {lng}")
            f.write(adts(asc, lng) + roh)
    print(f"FERTIG {ziel}, {d.gelesen/2**20:.1f} MiB von Drive geholt", flush=True)


if __name__ == "__main__":
    main()
