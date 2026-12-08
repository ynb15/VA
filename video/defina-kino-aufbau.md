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
