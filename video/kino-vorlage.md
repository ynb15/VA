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
fetter**, das vorige steht abgedunkelt daneben (Faktor 0,81). **Linksbündig**
an fester Kante, Anker (150, 1150) im Kasten, Wanderung ±48/62 im goldenen
Schnitt. Zwei Schriften: Inter Black für die laufende Zeile, Petit Formal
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
