# Rick Strassman „Bodhicitta" — neu gebaut, 01.12.

`YNB Podcast Rick Strassman Bodhicitta.mp4` · **77,29 s** (73,07 s Hauptteil
+ 4,21 s Outro) · 1080×1920 · 30 fps · Tempo 1,2.

Ersetzt „Enlightenment (Szenen)" von Shorts II.

## Der Text — nach seiner Auswahl vom 01.12.

Anfang auf **„The most important stage"**, wie verlangt: Master **1886,40 s**,
unmittelbar vor dem Wort „the" (gemessen 1886,48). Das „but you know" davor
ist draußen.

Drei Abschnitte, Grenzen wortgenau am Ton gemessen:

| | Master | Länge | |
|---|---|---|---|
| A | 1886,40–1962,00 | 75,63 s | bis *„…accessible in everyday life."* (endet 1961,14) |
| B | 1971,30–1976,10 | 4,83 s | *„And we can tap into moments of enlightenment."* |
| C | 1977,10–1984,25 | 7,20 s | *„What do you think about that?"* → *„Yeah, I think that's true."* → Suzuki, endet 1983,88 |

**Herausgenommen, wie angesagt:**

* *„For example, in situations of flow state, Jamie Real wrote about that, for
  example."* — 1963,36–1970,84
* *„That's my take."* — 1976,54–1977,00. Das ist ein eigener Satz mit 0,92 s
  Pause davor und 0,16 s danach, deshalb ließ er sich herausnehmen, ohne den
  nächsten anzuschneiden.
* alles nach *„…make us dance."* — also *„Yeah, you know, so yeah, I think
  that happens a lot."* und *„Let's rewind…"*

**Und alles, was Shorts II weggeschnitten hatte, ist drin**: Ram Dass, die
Auflösung von *„more than just taking psychedelics"* und die Pointe der
Dalai-Lama-Stelle.

## Das Bild

**Sechs Kameraeinstellungen** im Master, über Szenenerkennung gefunden
(Schwelle 0,25): Schnitte bei 18,85 · 24,89 · 63,79 · 72,45 · 83,19 s.
Vier Nahaufnahmen und zwei Totalen.

Je Einstellung ein eigener 9:16-Ausschnitt (608×1080 aus 1920×1080),
randlos, kein Kasten auf Schwarz:

| Einstellung | wer | Ausschnitt |
|---|---|---|
| 0,00–18,85 | Rick nah | x 716 |
| 18,85–24,89 | YNB nah | x 696 |
| 27,20–63,79 | Rick nah | x 676 |
| 63,79–83,19 | Totale, **YNB spricht** | x 0 |

In der Totalen sitzt der Ausschnitt links, weil dort YNB spricht — die Kamera
folgt in dieser Folge ohnehin dem Sprecher.

## Die Szenen — Akzente, kein Teppich

| Szene | im Short | Länge | Anlass |
|---|---|---|---|
| **Arrival** (Schiff über dem Tal) | 24,89–27,20 | 2,30 s | *„another level of reality right in front of you"* |
| **Alan Watts** | 83,19–87,69 | 4,50 s | die Suzuki-Zeile am Schluss, eine Einstellung |

**6,80 s von 87,69 s, also 7,8 %** — gegen **75 %** in der Fassung von
Shorts II. Der Sprecher trägt das Bild, die Szenen setzen zwei Akzente. Die
Watts-Einstellung läuft durch und liegt genau auf der Zeile, zu der sie
gehört, statt 3,3 s als Anhängsel.

**Into The Wild ist raus** — seine Beurteilung: „total unpassend".

**Ein zweiter Arrival-Akzent war geplant und ist gestrichen.** Auf
*„A Flash of Lightning"* wäre der Lichtblitz bei Sekunde 15 der richtige
Einwurf gewesen, aber dort ist das Bildband nur 955 px hoch; ein 9:16-Schnitt
daraus hätte zwei Drittel der Breite weggeworfen. Lieber ein Akzent weniger
als ein schlechter Beschnitt.

## Was beim Szenenmaterial zu beachten war

Beide Aufnahmen (`Shorts: Arrival Trailer`, `Scenes: Alan Watts`) sind
**iPhone-Bildschirmaufnahmen**, 1206×2622 bei 60 fps, mit einer
**90-Grad-Drehmarke**. Drei Fallen, alle drei getreten und behoben:

1. Im Filter liegen die Bilder **quer** (2622×1206); erst die Ausgabe wird
   gedreht. Ohne `-noautorotate` am Eingang dreht die Ausgabe ein zweites Mal
   — **Alan Watts stand auf dem Kopf.** Richtig ist `-noautorotate` plus
   `transpose=2`, an Einzelbildern gegengeprüft.
2. Der Beschnitt scheiterte mit *„Error reinitializing filters"*: die
   Aufnahme **wechselt mitten im Stück die Bildgröße**. Deshalb vor dem
   Beschnitt auf 1206×2622 zwingen.
3. Das Bildband ist bei Arrival Zeile **337–2291**, bei Alan Watts über die
   volle Höhe — über die Zeilenmaxima gemessen, nicht geschätzt.

**Offen: die Watts-Einstellung hat dunkle Seitenränder.** Die stammen aus der
Bildschirmaufnahme selbst (unscharfer Hintergrund im Abspielfenster, kein
Schwarz — über Helligkeitsschwellen nicht abzugrenzen). Wenn das Bild randlos
sein soll, schneide ich in die Fläche hinein und nehme die Hochskalierung in
Kauf.

## Ton

**He's Alive ab Songsekunde 8** — aus dem Drive geholt
(`16riz1Avf-Ke3V6wMZvi4Chsivr4m9T6q`), lag bisher nicht im Container.
Gewählt nach seiner Regel: In This Shirt bis 60 s, **He's Alive bis 90 s**,
und das Stück liegt bei 77,29 s. Ab 0:08 ist der erste Einsatz mit Signal
(−26 dB); die ersten fünf Sekunden sind praktisch still, deshalb nicht bei 0.
Gemessen klettert der Titel bis Sekunde 48 auf seinen Median (−19 dB) — der
Aufbau liegt also auf der Form des Shorts.

Bett **14 dB unter der Sprache**: Sprache −30,0 LUFS, Musikfenster −18,1 LUFS
→ **−25,9 dB** auf die Musik. Einblendung 1,5 s, Ausblendung 2,0 s.

**`--laut aus`, kein Normalisieren.** Gesamt **−29,6 LUFS**, Spitze
−7,1 dBFS — also auf dem Stand meiner zehn Strassman-Shorts und damit auf
dem, was bei der Pegelfrage weiterhin bei ihm liegt.

**Kein `--look warm`.** Die zehn Shorts tragen ihn; hier ist er nicht drin,
weil ich die Kette von Hand gebaut habe und eine nachgebaute Annäherung
schlechter wäre als keine. Wenn das Stück zu den anderen passen soll, baue
ich es einmal über `shorts-render.py` nach.

**Nichts geht raus.**
