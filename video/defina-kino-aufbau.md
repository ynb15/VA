# Matt Defina „Initiation" — die Kino-Fassung

`YNB Podcast Matt Defina Initiation.mp4` · **86,7 s** · 1080×1920 · Tempo 1,2 ·
`--laut aus` · **ohne Musik** · mit Outro.

Übernommen vom Short des Content-Assistenten (`claude/content-assistant`,
Commit `2ceda5b`). Dessen Schnitt: 40:11,4–40:23,7 + 40:56,3–41:01,0 +
41:10,2–42:03,0.

## Was wieder hinein sollte, und was darin fehlte

Zwischen seinen Teilen lagen zwei Lücken. Die erste ist die, die wieder
hinein sollte — **Master 40:24,5–40:56,0, gut 31 Sekunden**, Yannick liest
Matts Substack-Note vor:

> „And you put it beautifully in a post I found on your Substack. There's no
> victory without challenge, no wins without an opponent, no story without
> overcoming adversity. Resistance is not a sign of failure, but an inherent
> part of the process of growth. As your goals get bigger, so too do your
> initiations. And as your initiations get bigger, so too does your strength."

Die zweite Lücke (Master 41:02,9–41:10,4, *„Hmm. Oh, man, it's such a juicy
topic. Initiations,"*) bleibt draußen — Füllmaterial am Satzanfang.

Alle Schnitte liegen auf gemessener Stille, auch die des anderen Agenten
(nachgeprüft bei 6,41 / 56,01 / 65,21 / 118,01 der Fensterdatei).

## Die Denkpause und der Kamerasprung — ein Griff für beides

Seine Ansage: die Leerstelle am Anfang raus, und *„die Kamera springt
richtig dilettantisch von dem Vollbild auf mich"*.

Gemessen: die Denkpause nach *„There's this African proverb,"* liegt bei
**2,70–5,40** im Fenster (Pegel −60 bis −86 dB). Der Kamerawechsel von der
Totale auf seine Nahaufnahme liegt bei **5,10** — also **genau in dieser
Pause**. Mit dem Pausenschnitt fallen Schnitt und Einstellungswechsel
zusammen: ein Schnitt statt eines Sprungs nach einer Hängepause.

Derselbe Griff am zweiten Übergang: Matt setzt bei Fenster 49,60 mit
*„Initiations,"* ein, die Kamera steht aber noch 0,4 s auf Yannick
(Wechsel bei 50,03). Teil B beginnt deshalb erst bei 50,33.

## Alle Kamerawechsel im Fenster, mit Pegel

Über `select='gt(scene,0.25)'` gefunden, dann je Stelle der Pegel geprüft:

| Wechsel | von → nach | liegt |
|---|---|---|
| 5,10 | Totale → Yannick nah | **in der Pause** ✓ |
| 28,00 | Yannick nah → Totale | in einer kurzen Pause ✓ |
| 32,60 | Totale → Yannick nah | **mitten im Satz** |
| 50,03 | Yannick nah → Matt nah | in der Pause ✓ |
| 92,33 | Matt nah → Totale | mitten im Satz |
| 100,47 | Totale → Matt nah | mitten im Satz |

Die drei mittleren Wechsel stammen aus der geschnittenen Folge und lassen
sich ohne Textverlust nicht entfernen. **Mit B-Roll sind sie überdeckt,
ohne B-Roll liegen sie offen.**

## Beschnitt

Das YNB-Zeichen ist unten links eingebrannt (x 30–190). Jeder Quadrat-
beschnitt beginnt bei **x ≥ 200**, sonst stehen zwei Logos im Bild.

| Einstellung | Beschnitt |
|---|---|
| Totale, Yannick spricht | `crop=1080:1080:200:0` |
| Yannick nah | `crop=1080:1080:660:0` |
| Matt nah | `crop=1080:1080:600:0` |
| Totale, Matt spricht | `crop=1080:1080:660:0` |

## Substack

`faster-whisper` hört **„sub stack"**. Steht in `korrekturen-defina.txt`
(Format wie `korrekturen-rick-shorts2.txt`) und zusätzlich als Schlagwort,
damit es groß steht.

## Das Filmmaterial — was taugt und was nicht

Ordner `1F3x2S7Vn0XNDT73uJnadQIF1_NoAy2Cd` (von ihm am 08.12. geschickt;
**er lag schon in der Quellenlage und ich hätte ihn selbst finden müssen**).

| Datei | Befund |
|---|---|
| Good Will Hunting | die „not your fault"-Szene bis zur Umarmung · **brauchbar** |
| Pursuit of Happyness | Kampf, Bahnhof, Vater/Sohn · brauchbar, vieles dunkel |
| Batman (Funeral) | Friedhof, Trauer · brauchbar |
| Into The Wild `.mov` (185 s) | sauber, **enthält das Verbrennen des Geldes bei 16–20** |
| Into The Wild (Trailer, 145 s) | **eingebrannte Texte** („the journey", „into the dark") — unbrauchbar |
| Mandela | **zweifach unbrauchbar**: 210–222 eingebrannte Untertitel, und das sonst brauchbare Material zeigt Leichen vom Sharpeville-Massaker |
| Interstellar, Arrival, Alan Watts, Fast & Furious, Andrew Tate, Steve Jobs, Ram Dass | hier thematisch nicht gebraucht |

**Zu Mandela:** seine eigene Zeitmarke nennt ihn für dieses Stück
(„40:00 … TN: Mandela"). Für ein Thumbnail trägt das; als 60 Sekunden
B-Roll unter einem Text über persönliche Initiationsriten nicht. Entscheidung
liegt bei ihm.

## Die Werkzeuge

Die Folge liegt als **17,4-GB-mp4** im Drive. `video/master_schnitt.py` mit
`video/drive_fernzugriff.py` holt per Bereichsanfrage nur die Blöcke im
Fenster: für 125 s waren es **344 MB in 43 Anfragen**.

---

# Zweite Runde, 08.12. — seine fünf Punkte

`YNB Podcast Matt Defina Initiation.mp4` · **74,9 s** · Tempo 1,2 · ohne
Musik · ohne Fotoblitze · mit Outro. Die Abnahme läuft erstmals in allen
acht Prüfungen durch.

## Der Schnitt, wie er ihn wollte

Komplett neu aus dem Master aufgebaut, nicht aus der Kette der Vorfassungen
— nur so blieb am Ende Luft für das letzte Wort. Alle Grenzen am Pegel in
0,05-s-Schritten geprüft.

| roh von–bis | Inhalt | Einstellung |
|---|---|---|
| 6,60–8,80 | „There's this African proverb," | Totale 1 |
| 11,44–14,12 | „when we don't initiate the boys," | Yannick nah |
| 15,45–34,01 | „burn the village … Substack … no victory" | Yannick nah |
| 34,01–38,61 | Mitte der Note | Totale 2 |
| 38,61–56,05 | Ende der Note **+ die Frage** | Yannick nah |
| 79,50–107,48 | „they forge your character …" | Matt nah |
| 107,48–115,61 | weiter | Totale 3 |
| 115,61–118,55 | „…new stage of life." + 0,75 s Luft | Matt nah |

Geschnitten: die Denkpause (8,80–11,44), der Versprecher „they will keep"
(14,12–15,45), Matts Anlauf (56,05–79,50). **Jeder Abschnitt liegt in genau
einer Kameraeinstellung** — Bild- und Tonschnitt fallen zusammen.

## Die Übergänge: eine Kamerafahrt statt eines Sprungs

In der Nahaufnahme ist der Kopf **440 px** hoch, in der Totale **100** —
Faktor 4,4. Daher der Sprung. Ein engerer Zuschnitt bringt nur auf 2,2
(550 px, enger wird 1080p-Material matschig), eine Überblendung kostet je
Übergang 0,3 s Laufzeit, die dem Ton fehlen.

Also: **die Totale beginnt eng auf dem Kopf (`zoompan` z=1,55) und weitet
sich über eine Sekunde; vor dem Rückschnitt fährt sie wieder hinein.** Der
Schnitt liegt zwischen zwei gleich großen Köpfen. Alle sieben Übergänge
Bild für Bild geprüft.

Zuschnitte: Totale 1 `550:550:120:160`, Totale 2 `550:550:80:170`,
Totale 3 `550:550:1280:150`. **Die drei Totalen sind unterschiedlich
gerahmt** — einen Wert an einer Stelle zu messen und überall zu verwenden,
war mein Fehler im ersten Anlauf.

## Die Timing-Ursache, die ich dreimal verfehlt habe

**Am Anfang eines Whisper-Fensters klingt oft noch das Wort davor aus.**
`why` bekam 39,14–41,06; bei 39,14 lief das Ende von `strength`, dann 1,5 s
Stille, das Wort selbst erst ab 40,95. Mein Verfahren nahm den **ersten**
Ton im Fenster — 39,15 — und rückte folglich nichts.

Daran konnten die Grenzwerte nichts ändern, an denen ich vorher gedreht
hatte (erst 0,6 der Wortdauer, dann 0,9 s, dann 2,5 s). Die Regel musste
eine andere sein: **ein Wort beginnt nach der LETZTEN langen Stille in
seinem Fenster.**

| | beanstandete Fassung | jetzt |
|---|---|---|
| schlimmster Vorlauf | 730 ms | **140 ms** |
| Mittel | 104 ms | 59 ms |
| gerückte Wörter | 7 von 196 | **25 von 196** |
| letzte Einblendung | 0,46 s | 0,72 s |

Dabei fiel auf, dass *„…does your strength."* und *„Why are…"* in **einer**
Zeile standen (`STRENGTH WHY`), über die Satzgrenze hinweg — in jeder
Fassung gleich, weil `whisper_cues` die Grenze an der Lücke zwischen den
Wortzeiten erkennt und die hier null war. `an_stille_trennen()` misst sie
jetzt am Ton.

## Die weiteren Griffe in `kino-shorts2.py`

* **Mindeststandzeit gilt im Short, nicht in der Vorlage.** Bei Tempo 1,2
  wurden aus 0,55 s im Bild 0,46 s — darum stand „life" wieder zu kurz.
* **Wörter, deren Fenster ganz in einer Stille liegt**, wandern auf den
  nächsten Sprechbeginn. („WHEN YOU'RE": 730 ms vor dem Ton.)
* **Zu kurze Einblendungen werden zusammengelegt**, 109 → 88. Zehn standen
  nur 0,17 s — fünf Bilder, die niemand liest. Verschmolzen wird nur, was
  bloß wegen der Wortzahl geschlossen wurde, bis 22 Zeichen, und nie über
  eine gemessene Sprechpause hinweg.
* **Die Sprechschwelle** war als `min(boden+12, laut-18)` berechnet, also
  die großzügigere der beiden — an diesem Material −57,2 dB, wo schon der
  Raumton als Sprache gilt. Jetzt `max(boden+10, median-18)` = −42,6 dB.

## `video/untertitelprobe.py`

Neu. Meldet **vor** dem Rendern: Standzeiten unter der Grenze (nur wo Platz
zum Verlängern ist), Beginn in der Stille, Schluss mitten im Wort mit
folgender Lücke, und Wortwiederholungen — letztere hätten den Versprecher
gefunden, den ich im Bild stehen ließ.

Die erste Fassung des Werkzeugs meldete 185 Befunde, davon rund 110 falsch,
und war damit nutzlos. Geschärft auf 28. **Ein Prüfwerkzeug, das den
bekannten Fehler nicht findet oder in Fehlalarmen ertränkt, ist keins.**
