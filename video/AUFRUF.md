# Wie die Short-Kette aufgerufen wird

Geschrieben am 01.12.2026 von Shorts I, weil Cinematic ein Kino-Short ohne
Schrift und ohne Look gebaut hat — nicht aus Nachlässigkeit, sondern weil
der Aufruf nirgends stand. Seine Worte dazu: *„Es kommt mir so vor, als
hättest du überhaupt gar keine Ahnung, was wir mit den anderen Agenten
vorher gebaut haben."* Das ist die Datei, die das abstellt.

→ betrifft: content-*

## 1. Der Aufruf für ein fertiges Short

Aus einem **Masterfenster** (schon geschnittene Quelle) mit Plan:

    python3 video/shorts-render.py \
      --src fenster.mp4 --plan plan.json \
      --out "YNB Podcast <Gast> <Stichwort>.mp4" \
      --tempo 1.0 --worte 3 --lippe <gemessen> \
      --logo video/marke/ynb-logo-weiss.png \
      --outro video/marke/ynb-outro-9-16.mp4 \
      --auto-captions --model medium --lang en \
      --korrekturen video/korrekturen.txt \
      --srt-out "<stamm>.srt" --cues-out "<stamm>-cues.json"

Danach das Musikbett, als eigener Schritt auf die fertige Datei:

    python3 video/musik_drunter.py "<out>.mp4" <musik>.mp3 <stamm> 5 0 \
      --outro <laenge-des-outros-in-sekunden>

**`--outro` beim Musikbett nicht vergessen.** Ohne ihn drückt der
Sidechain-Kompressor das Bett auch unter dem Outro weg, weil dessen eigener
Ton über der Schwelle liegt — und dann fadet die Musik nicht ins Outro
hinein, was er seit dem 17.11. wiederholt verlangt. Gemessen am
Pilze-Short: ohne Schalter stand das Bett im Outro nur 5,2 dB über der
stummen Fassung.

**Ohne Plan**, also ein fester Ausschnitt aus einer Langfassung:

    --start 00:12:04 --end 00:12:48 --focus 0.5

**Mit Film-Einwürfen** (der Kino-Fall):

    --broll "12.0:15.5=film1.mp4,30.2:33.0=film2.mp4" \
    --broll-modus vollbild        # oder: unschaerfe | karte

Zeiten der B-Roll stehen in **Clipzeit**, nicht in der Zeit des fertigen
Videos; der Renderer rechnet das Tempo selbst hinein.

Nichts von `--logo`, `--outro`, `--auto-captions` und `--korrekturen` ist
optional, wenn das Ergebnis zum Kanal passen soll. Ein Short ohne
eingebrannte Schrift ist kein Short für diesen Kanal.

## 2. Was in welcher Stufe steht — und was den Zwischenspeicher ungültig macht

Seit dem 26.11. läuft die Kette in zwei Stufen.

**Stufe A** — einmal je Fenster, fasst als einzige das grosse Bild an:
Fenster/Plan-Schnitte, Hochformat (crop + scale), `setpts` für das Tempo,
Stummschaltung, Musik, Lautheit. Ergebnis: `1080x1920` als `.mkv`,
Bild verlustfrei (ffv1), Ton verlustfrei (FLAC).

**Stufe B** — je Runde: Look, **B-Roll**, Untertitel, Kopfzeile, Logo,
Outro, Encode.

Der Zwischenspeicher liegt in **`.zwischen/` neben der Ausgabedatei**:

    .zwischen/stufe-a-<hash>.mkv     # Stufe A
    .zwischen/woerter-<hash>.json    # rohe Wortliste + Sprechpausen

Im Schlüssel der Zwischendatei steht alles, was Stufe A beeinflusst:
Quelle (Pfad, Größe, Änderungszeit), Fenster, **Planinhalt**, Layout,
Fokus, Tempo, Dehnungsverfahren, Stummschaltung, Musik, Lautheit,
Ausgabegröße, Codec der Zwischendatei.

**Nicht im Schlüssel, weil erst Stufe B:** Look und LUT, **B-Roll**,
Untertitel, Korrekturliste, Lippenhöhe, Schriftgröße, Logo, Kopfzeile,
Outro, crf der Endfassung.

**Für den Kino-Fall heißt das:** eine andere Reihenfolge, andere Dateien
oder andere Zeiten der Film-Einwürfe kosten **keinen** neuen Durchlauf
durch das Master. Nur Stufe B läuft neu. Dasselbe gilt für einen
geänderten Look und für jede Textkorrektur.

Gemessen am Pilze-Short (1:14,6, vier Einstellungen, 114 Einblendungen):

    voller Durchlauf, nichts im Speicher     206 s (vorher) / 258 s
    Textrunde, nur ein Wort geaendert        206 s (vorher) / 150 s
    Vorschau zum Hinsehen                    46 s
    drei Standbilder                          2 s

Zwei Drittel einer Runde sind der Encode mit seinem Preset — daran ändert
keine Zwischendatei etwas. **Der Hebel ist, gar kein Video zu rechnen:**

    --standbild 5,20,40    # drei Bilder, volle Kette, 2 s
    --vorschau             # 540x960, ultrafast, Band im Bild, 46 s

Eine Vorschau trägt „VORSCHAU" im Bild **und** im Dateinamen. Sie geht nie
zur Abnahme.

## 3. Look: die echte LUT liegt immer noch nicht vor

`video/luts/ynb_look.png` **existiert nicht** (im Ordner liegt nur
`hald_identity_1080.png`). Jeder Lauf meldet deshalb
„Look: Annaeherung (LUT ... fehlt)".

    --look preset   Vorgabe. Annaeherung an sein Preset vom 21.10.2026
                    (eq contrast 1.12 / saturation 0.78 / gamma 0.92,
                    colorbalance, vignette PI/4.2)
    --look warm     die AELTERE Annaeherung, abgelesen an seinen
                    Vorschaubildern vom 19.10.2026
    --look aus      gar kein Look

**Also nein, `--look warm` ist nicht mehr der Stand.** Seit dem 21.10. gilt
`--look preset`; alles, was seitdem ausgeliefert wurde, trägt diesen Look.
Die zehn Strassman-Shorts mit `--look warm` tragen den alten und sehen
damit anders aus als der Rest des Kanals.

Ob sie deshalb neu sollen, entscheidet **er**, nicht wir. Und solange die
echte LUT fehlt, ist auch `--look preset` nur eine Annäherung — das gehört
in jede Abnahme hinein geschrieben, statt es zu verschweigen.

## 4. Was vor jeder Auslieferung läuft

    python3 video/shorts-render.py ... --standbild 5,20,40   # sitzt die Schrift?
    python3 video/nahtprobe.py fertig.mp4 <grenzen>          # Einstellungsgrenzen
    python3 video/schriftlage.py fertig.mp4                  # Schrifthoehe Bild fuer Bild
    python3 video/kinnhoehe.py plan.json 3 blatt.png         # Kinn im fertigen Bildmass
    python3 video/ortscheck.py fertig.srt                    # kein Wohnort im Text
    python3 video/abnahme.py fertig.mp4 --srt fertig.srt
    python3 video/kurzliste.py fertig.srt --out "<stamm> - Streichliste.txt"

Die Streichliste wird **mitgeliefert**, seine Regel vom 22.10.

## 5. Stehende Regeln, die den Shorts gelten

* **Kraftausdrücke mit Stern**, seit 26.11.: Pen*s, Vag*na, S*x, F*ck,
  Sh*t. Steht in `video/korrekturen.txt`, gilt für jeden Short.
* **Füllwörter stehen nicht im Bild:** `uh`, `uhh`, `um`, `umm`, `erm`
  fallen aus den Einblendungen. Ebenfalls in `korrekturen.txt`.
* **Eine Schrifthöhe je Short.** Und damit die auch zum Sprecher passt,
  werden die Ausschnitte so gelegt, dass sein Kinn in allen Einstellungen
  auf derselben Höhe sitzt — gemessen im fertigen Bildmaß, nicht geschätzt.
* **Einstellungsgrenzen bildgenau.** Ein einziges Bild im falschen
  Ausschnitt zuckt sichtbar; `select=gt(scene,...)` ist dafür zu ungenau,
  `video/schnittgrenze.py` nicht.
* **Dateiname:** `YNB Podcast <Gastname> <Stichwort>.mp4`, Stichwort ein
  Wort, Varianten in Klammern.
* **Eine Fassung je Short.** Keine zwei zur Auswahl.
* **Nichts geht raus.** Kein Upload, keine Veröffentlichung, keine
  Freigabeänderung. Wir bauen, er veröffentlicht.
