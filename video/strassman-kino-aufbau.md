# Strassman „Enlightenment" — die Kino-Fassung

`YNB Podcast Strassman Enlightenment.mp4` · **59,2 s** · 1080×1920 · 15,7 MB ·
Tempo 1,36 · `--laut aus` · He's Alive ab Songsekunde 8 · kein Outro.

## Was anders ist als in der Fassung davor

**Alles liegt im Kasten, nicht nur die B-Roll.** Der Sprecher kommt als
Quadrat wie jede Einspielung: Eröffnung die Nahaufnahme (Beschnitt
1080 bei x=420), Pointe die Totale als 840er-Quadrat bei x=0 auf Yannick.
Mittig wäre dort nur der leere Tisch — beide sitzen am Bildrand.

**Die Schrift ist die der Kino-Schicht**, nicht das Gelb der normalen
Shorts: silber (231,238,246) mit 26 % Szenenfarbe, zweischriftig, das
Aktivwort heller und fetter.

**Die B-Roll läuft durch.** 61,0 s von 80,49 s Fenster = **76 %**, in neun
Blöcken von 3,0 bis 11,0 s. Keine Flashes.

**Alan Watts steht aufrecht und mittig.** Zwei Fehler lagen übereinander:
die Aufnahme trägt eine Drehmarke und läuft ohne `transpose` richtig durch,
und sie hat einen breiten schwarzen Bandrahmen — mein Quadrat lag halb
darin, er stand am Rand und die Herdplatte in der Mitte. Jetzt
`crop=900:900:540:120` nach `scale=2622:1206`. Er läuft **11 s am Stück**,
vorher war es eine Sekunde.

**Das Verhältnis ist umgedreht.** Vorher fast nur Arrival. Jetzt:
Into The Wild 37 s (61 %), Arrival 13 s (21 %), Watts 11 s (18 %).

## Die neun Blöcke, jeder an einem Satz

Zeiten im 80,49-s-Fenster (Dein Textschnitt), Quellzeit dahinter.

| Fenster | Satz | Einspielung |
|---|---|---|
| 0–9,0 | „the most important stage in Buddhist training" | Sprecher, Nahaufnahme |
| 9,0–14,0 | „bodhicitta — the flash that you could be enlightened" | Arrival 4,0 · Wolkenwand über dem Tal |
| 14,0–19,5 | „there is the possibility of enlightenment" | Into The Wild 117,0 · Arme ausgebreitet im Schnee |
| 19,5–26,0 | „people get that on psychedelics / Ram Dass" | Into The Wild 40,0 · Vogelschwarm in der Sonne |
| 26,0–31,0 | „another level of reality right in front of you" | Arrival 18,0 · das Logogramm entsteht |
| 31,0–34,0 | „if you just change your perspective" | Arrival 11,0 · die Hand an der Scheibe |
| 34,0–41,0 | „more than just taking psychedelics" | Into The Wild 60,0 · Karibus, dann sein Gesicht |
| 41,0–51,0 | „sets people on a path / A Flash of Lightning" | Into The Wild 104,0 · Natur, Bus, Bergkette |
| 51,0–62,0 | „the first, most important step in Buddhist training" | Alan Watts 63,0 |
| 62,0–70,0 | „no final state after decades in Lotus position" | Into The Wild 156,0 · die Hand schreibt |
| 70,0–80,49 | „accessible in everyday life / we can tap into moments" | Yannick, Totale |

Die Blöcke sind am Kontaktabzug gewählt, ein Bild je Sekunde, nicht per
Szenenerkennung — Trailer blenden über. Jeder Block ist auf dunkle
Schnitte geprüft: der dunkle Leseblock bei Kerzenlicht und der fast leere
Nebel sind beide draußen. In manchen Into-The-Wild-Momenten läuft eine
Player-Fortschrittsleiste im Bild mit; die gewählten Fenster sind frei
davon.

## Fotoblitze

Zehn, nur an **meinen eigenen** Schnitten, im Kasten, Höhe 0,95, Abfall
0,055: 6,62 · 10,29 · 14,34 · 19,12 · 22,79 · 25,00 · 30,15 · 37,50 ·
45,59 · 51,47.

## Die Länge — hier musste ich wählen

Dein Textschnitt ist 80,49 s. Mit Musik gilt die 60-Sekunden-Grenze, an der
Kens Fassung 11 mit 63,2 s gesperrt wurde. Das ging nur über das Tempo:

* Tempo 1,36 **ohne** Outro → 59,2 s
* Tempo 1,45 **mit** Outro (4,21 s) → 59,4 s, aber hörbar gehetzt

Ich habe das ruhigere Tempo genommen. Die Marke steht ohnehin im Bild —
das Logo liegt unter dem Kasten. Wenn Du das Outro drin haben willst, geht
es nur mit Tempo 1,45 oder damit, dass der Short über 60 s geht.

## Ton

Eine Änderung in dieser Runde, nicht zwei: das Bett hörbar machen.
Im Mittelband 300–2000 Hz gemessen — Stimme −36,8 dB, Bett nach
`dynaudnorm=f=200:g=11:m=6:p=0.72` −31,7 dB, also `volume=-5,1 dB`, das
ist genau `--musik-unter 0`. Mischung mit Bett −34,5 dB gegen −36,8 dB
ohne: 2,3 dB, hörbar. In der Fassung davor waren es 0,5 dB, da war nichts
zu hören. Die Stimme drückt das Bett per `sidechaincompress` weg.
`--laut aus` bleibt, nichts ist normalisiert. Spitze −10,7 dB.

## Offen

Deine echte LUT fehlt weiterhin — gerendert ist mit der Annäherung
`--look preset`.
