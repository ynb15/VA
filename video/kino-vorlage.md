# Die Kino-Vorlage — was ich nicht wusste, 01.12.

Zusammengetragen, nachdem mein Strassman-Short ohne Schrift, ohne Rand und
mit unhörbarer Musik herauskam. Quellen: `claude/content-shorts-2`
(`video/broll-referenz.md`, `video/kino-shorts2.py`, `video/ken-aging-kino.md`,
`video/makhosi-ubuntu-short.md`) und die Szenendateien im Drive.

## Der entscheidende Irrtum: der Rand gehört um die SZENE, nicht ums Bild

| | Sprecherbild | Film-Einwurf |
|---|---|---|
| Fläche | **randlos 1080×1920** | **980×980 Kasten** |
| Position | — | x **50–1029**, y **470–1449**, exakt mittig |
| Ecken | — | gerundet, Radius 40 |
| Umfeld | — | **reines Schwarz** |

An zwei Williamson-Shorts auf das Pixel gleich gemessen — das ist eine feste
Vorlage, kein Zufallsschnitt. **Darum sieht eine Kinoeinstellung darin nicht
zerschnitten aus: der Film wird nicht ins Hochformat gezwungen.** Ich habe die
Einwürfe randlos gebaut und damit genau das Gegenteil getan.

## Die Schrift

Zweiwortig, klein geschrieben, **silber (231,238,246)** mit 26 % Szenenfarbe
untergemischt — nicht gelb. Das gerade gesprochene Wort ist **heller und
fetter**, das vorige steht abgedunkelt daneben (Faktor 0,81).

**Berichtigt (Alfred, 01.12.):** die Zeile steht in der **Mitte des Kastens**,
nicht im goldenen Schnitt wandernd. Gemessen 0,493 / 0,499 / 0,494 an drei
Fassungen; im Code `KASTEN_X + KASTEN_SEITE // 2` bzw.
`KASTEN_OBEN + KASTEN_SEITE // 2` als Vorgabe, Ausrichtung 5 (mittig). Die
linksbündige Variante mit Anker (150, 1150) und Wanderung ±48/62 steht im
selben Werkzeug, ist aber nicht die Vorgabe. Dazu **`RAND_IM_KASTEN = 30`** —
die Schrift geht nicht bis an die Kastenkante. Zwei Schriften: Inter Black für die laufende Zeile, Petit Formal
Script für das starke Wort. Grundgrößen 76 und 136.

Seine Ansage vom 17.11., die dahintersteht: *„die Schrift möchte ich halt auch
ein bisschen verschieben, weil die teilweise halt in mein Gesicht geht"* und
*„ein bisschen weniger chaotisch"*.

## Fotoblitze

An den **eigenen** Schnitten, nicht an denen des Films. Höhe 0,95, Abfall
0,055, Dauer 0,20 s.

## Länge und Musik

**Unter 60 Sekunden.** YouTube sperrt Shorts mit lizenzierter Musik darüber —
Ken Fassung 11 mit 63,2 s wurde gesperrt, Fassung 12 liegt bei 59,47 s.
Das betrifft jeden Short dieses Kanals mit Musik.

Bett im **Mittelband 300–2000 Hz** eingemessen, Zielwert rund **27,8 dB**
Dämpfung gegen die Stimme, mit `dynaudnorm=f=200:g=11:m=6:p=0.72` davor,
damit kein Abschnitt des Titels wegsackt. **Mein Fehler war, 14 dB unter die
Sprache zu rechnen**: bei −30 LUFS Sprache landet das Bett bei −44 und ist
nicht mehr zu hören.

## Die Craig-Makhosi-Fassung, auf die er sich beruft

Nicht meine. `video/makhosi-ubuntu-short.md` auf `claude/content-shorts-2`:
54,2 s, aus **seinem eigenen Export** (nicht aus dem Master), **Tempo 1,0**,
weil der Export schon Endgeschwindigkeit hat. Vier Einstellungen, je eigener
Ausschnitt, Untertitelhöhen 1100/1080/1020.

## Der Anteil: Fremdmaterial soll NICHT sparsam sein

**Mein eigener Craig-Into-the-Wild-Short vom 22.10.** (`video/craig-intothewild-aufbau.md`
auf diesem Zweig) ist der Beleg, und er widerlegt meine Korrektur von heute
früh vollständig:

> Craig ist 4,83 von 52,58 Sekunden zu sehen: **91 Prozent B-Roll.**

**Dreizehn Einspieler**, je 2,3 bis 7,2 s, der Sprecher nur im ersten und im
letzten Satz im Bild. Damit ist klar: seine Beschwerde galt nie dem Anteil,
sondern der **Verteilung** (ein Film am Stück statt mehrerer) und der
**Zuordnung**. Ich habe heute früh auf 7,8 % heruntergeschnitten und damit die
Hausform zerstört statt sie zu treffen.

**Zwei Regeln aus demselben Dokument, die die Zuordnung tragen:**

1. **Die Kamera muss auf der Person sein** — *„nicht Landschaft, nicht nur
   Haende"*. Bei Into The Wild heißt das: McCandless im Bild.
2. **Eine Einstellung, die einen Satz trägt, gehört an diesen Satz.** Dort
   belegt: *„m3 sitzt auf ‚that made his death worth it', m7 auf ‚this giant
   parental system', m9 auf ‚going into the wilderness'"*.

Dazu zwei technische Dinge aus demselben Lauf: **`--lippe` fest setzen**, weil
unter einem Einspieler keine Lippe liegt und die Zeile sonst bei jedem Schnitt
springt (dort 1248). Und die **Naht zwischen zwei Einspielern** ließ je ein
Bild durchfallen, sodass das Studiobild aufblitzte — im Renderer behoben.

Und das Filmfeld habe ich damals genauer vermessen als Shorts II:
**2138×917 bei x=242, y=153** — die 917 statt 961, weil in den unteren
43 Pixeln die eingebrannten Trailer-Untertitel stehen. Damit ist der **ganze**
Trailer brauchbar statt 36 von 185 Sekunden.

## Into The Wild — Inhalt mit Zeitmarken

Selbst abgesucht (`Scenes: Into The Wild.mov`, 185,17 s, 2622×1206, 60 fps,
eingebrannte Untertitel, in den ersten Sekunden YouTube-Bedienleiste):

| Zeit | Bild |
|---|---|
| 12 | dunkel, *„Do you know what I didn't understand?"* |
| 20 | Stiefel auf dem Pfad |
| 28 | Gestalt auf dem Schneegrat |
| 44 | Lauf mit den Pferden im Gegenlicht |
| 52 | Umarmung, *„Is there anybody here?"* |
| 60 | der Bus an der Straße, *„God has placed it all around us."* |
| 68 | Stromschnellen |
| 76 | Lauf durchs hohe Gras, Arme weit, *„Power is an illusion."* |
| 84–92 | Stadtlichter bei Nacht, Arme ausgebreitet |
| 100 | im Feld liegend |
| **108** | **der Bus 142**, *„I told you:"* |
| **116** | **allein auf dem Grat**, *„and walks alone upon the land to become"* |
| 132–140 | Gesichter im warmen Licht, Gespräch |
| 148 | Gesicht im Schneesturm |
| **156–164** | **die Hand schreibt ins Tagebuch**, *„…ALASKAN WILD…"* |
| 172 | Gesicht nah, *„by its right name."* |

**Shorts II hat 74,0–78,2 („Power is an illusion") und 132,5–142,0 (Gespräch)
verwendet** — beides trägt den Gedanken „Erleuchtung im Alltag" nicht. Das ist
seine Kritik „kontextuell völlig falsch", und sie stimmt.

**Nichts geht raus.**
