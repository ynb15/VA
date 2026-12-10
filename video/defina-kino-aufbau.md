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

## 09.12. — seine sechs Punkte, und was dahinter lag

Seine Liste:

> * tagebuch szene passt hier überhaupt nicht rein
> * „in a post i found on your substack" rausnehmen
> * die Beerdigungs Szene pvon Batman asst hier auch nicht rein
> * nach inherently ist ein you drin, das da gar nicht reingehört
> * „are" steht da ganz alllein wtf?!
> * warum ist Matt ab 1:06 nicht im Zentrum des Bildes?!

**Tagebuch und Substack hängen zusammen.** Die schreibende Hand lag auf dem
Satz, der raus sollte. Der Tonschnitt (roh 22,27–26,30, am Pegel gesetzt: in
der 0,12-s-Lücke nach „beautifully", Ende 0,34 s vor „there's no victory")
nimmt 4,03 s; der Bildblock war 6,70 s lang. Statt Ersatz zu suchen läuft
Yannick jetzt lippensynchron weiter bis zum Schnitt — ein Block weniger,
und der Ton stimmt mit dem Bild.

**Statt der Beerdigung die Brücke.** `batman.bin 16,5–23,70`: ein Mann geht
allein über einen Stahlträger über der Stadt, durchgehende Einstellung bis
24,3. Zu „no longer where you were and you're not yet where you're going".

**Matts Totale** sass bei x=1280 am linken Rand; am Bild geprüft sitzt sie
bei **x=1130, y=170**.

**„are" war kein Einzelfall, sondern drei Fehler übereinander:**

1. `stille_dazwischen` mass über BEIDE Einblendungen (`c.start` bis
   `n.end`). Jede Stille innerhalb der zweiten galt als Satzgrenze. „ARE"
   stand 0,2 s gesprochen in einem 0,63-s-Fenster — die 0,4 s Nachlauf
   blockierten das Zusammenlegen. Jetzt wird nur um die Naht herum gemessen
   (±0,30 s, auf die Cue-Grenzen geklemmt).
2. Die Trenngründe aus `whisper_cues` („stille", „pause", „abschnitt")
   stammen von Whispers Zeiten — genau denen, die `worte_am_ton` danach
   korrigiert. 25 von 111 Nähten trugen einen Grund, an dem am Ton keine
   Pause lag. `gruende_nachmessen()` setzt sie auf „voll" zurück.
3. Ein einzelnes Funktionswort ist nie eine Zeile. `FUELLWORT` +
   `bloss_fuellwort()`; solche Einblendungen hebeln auch die
   SATZTEIL_BEGINN-Sperre aus, weil „AND" ohnehin zu dem Nebensatz gehört,
   den „WHEN" eröffnet.

Ergebnis: **27 Einzelwortzeilen → 9**, alle neun Inhaltswörter; 29
Standzeiten unter der Grenze → 13; **Überlappungen 5 → 0**.

### Was beim Messen sonst noch auffiel

* **Whisper hängt sich auf.** Über „you are no longer where you were"
  standen fünf Einblendungen übereinander, alle „ARE NOT A FAILURE" — die
  Wendung stammte aus einem Satz zwanzig Sekunden davor.
  `condition_on_previous_text=False` nimmt die Rückkopplung raus;
  `entschleifen()` (Folgen von 2–6 Wörtern) fängt den Rest. Einzelne
  Wörter bleiben unangetastet: der Versuch kostete das echte „you" in
  „to save you / you have to".
* **Fremdschrift.** Mitten im englischen Satz stand „initiation you好像" —
  das Zeichen hatte das gesprochene „are" verdrängt. Geputzt wird im Wort,
  nicht am Wort.
* **Füllgeräusche.** „AN INITIATION UM" stand 1,14 s im Bild. `GERAEUSCH_EN`
  wirft sie aus der Schrift, nicht aus dem Ton.
* **Die Bildspur lief gegen den Ton.** Jeder Block war durch
  Keyframe-Rundung ein paar Bilder zu lang; bis zu Matts Nahaufnahme
  summierten sich 0,41 s. Bei einer Totalen fällt das nicht auf, bei einem
  Gesicht in Grossaufnahme schon. `bauen9.py` rechnet die Grenzen aus den
  **gemessenen** Tonblocklängen und schneidet mit `-frames:v`.
* **Der Ton lief 0,95 s über das letzte Wort hinaus** ins nächste hinein —
  daher stand „YOU" hinter „stage of life". Ende jetzt roh 118,10, 0,5 s
  nach dem Wort.
* **Die Filmszenen füllten den Kasten nicht.** `batman.bin` und
  `happyness.bin` tragen im 2622×1206-Container oben und unten je ~156 px
  Schwarz; der alte 1206er-Beschnitt nahm sie mit. Jetzt
  `crop=890:890:866:156` bzw. `892:892:866:156` — randlos, dafür 1,36×
  enger, weshalb der erste Happyness-Block von 100 auf **110,5** wandern
  musste (bei 100 stand ein Rücken im Bild). `goodwill.bin` hat keine
  Balken, ist aber dunkel: dort liegt jetzt `HELL` drauf.
* **Die Untertitelprobe prüfte das Falsche.** Sie mass Whispers Rohausgabe
  und meldete zehn Befunde, von denen acht die Schichten danach längst
  behoben hatten. Sie läuft jetzt dieselbe Kette wie der Renderer, mit
  derselben Schwelle, und misst die Standzeit in Vorlagenzeit gegen
  `min_standzeit × tempo`.

### Die Fassung

`bauen12.py` — Ton 80,07 s in 9 Blöcken, Bild in 14, Tempo 1,2 → 66,95 s,
mit Outro 71,0 s. In This Shirt ab Songsekunde 8 bei −21,4 dB
(Stimme −34,5, Bett −17,1, Formel −4).

## 09.12., zweite Runde — drei Untertitelfehler und die B-Roll

> * 0:09 beuatifully ist mal wieder abgeschnitten
> * without no challenge - da ist kein "no"
> * no story without - da sno sollte erst hier stehen
> * Und ich möchte dich sensibilisieren, den Content, den du auswählst, dir
>   wirklich Gedanken darüber zu machen.

**„beautifully" hatte zwei Ursachen, beide in meiner Messung.**

1. Der Substack-Schnitt lag bei roh 22,27 — mitten im Wort. Gemessen hatte
   ich mit einer **von Hand gesetzten Schwelle** (−42,6 dB) statt mit der,
   die `sprechfenster` fuer dieses Material liefert (−55,6 dB). Mit der
   richtigen Schwelle laeuft „beautifully" 22,03–22,82, nicht bis 22,18.
   Der Schnitt liegt jetzt in der Luecke danach (22,87). **Lehre: nie eine
   Schwelle raten, wo `sprechfenster` eine misst.**
2. `worte_am_ton` kannte nur eine Richtung. Es kuerzt ein zu langes
   Wortfenster, aber der letzte Ton im Fenster kann nicht hinter dem
   Fenster liegen — ein zu frueh endendes Wort blieb zu frueh.
   `wortenden_nachziehen()` schiebt das Ende bis zum Ende der Sprechstrecke,
   hoechstens bis zum naechsten Wort. 20 Woerter betroffen; dieselbe
   Ursache hatten „important" (08.12.) und „life" (07.12.).

**Das zweite Richtungsproblem:** Ein einzelner Ausreisser ueber der
Schwelle machte ein Wort zum „Treffer", auch wenn sein Fenster zu zwei
Dritteln in der Stille lag — dann blieb es, wo Whisper es hingelegt hatte.
So klebte „WHEN" am Satz davor („INHERENTLY WHEN"), obwohl 1,2 s Pause
dazwischenliegen. Jetzt entscheidet der **Sprachanteil** (ab 0,35), und der
Stille-Zweig sucht in **beide** Richtungen: rueckwaerts bis zum Ende des
vorigen Wortes, vorwaerts auf den naechsten Sprechbeginn, und nimmt die
naehere Strecke.

**„no" am Zeilenende.** `ZEILENENDE_TABU` + `satzteil_umhaengen()`: ein
Wort, das den naechsten Satzteil eroeffnet (Artikel, Possessiv,
Aufzaehlungs-„no"), wandert an den Anfang der naechsten Einblendung, wenn
es zeitlich daran klebt. Aus

    THERE'S NO VICTORY / WITHOUT CHALLENGE NO / WINS WITHOUT AN / OPPONENT NO / STORY WITHOUT

wird

    THERE'S NO VICTORY / WITHOUT CHALLENGE / NO WINS / WITHOUT AN OPPONENT / NO STORY WITHOUT

### Die B-Roll, neu gedacht

Seine Vorgaben: kein Kind aus Pursuit of Happyness, McCandless weinend
statt auf dem Berg, Good Will Hunting nicht mehrfach, Gordons Trauerrede
raus, Statue und Bruecke ans Ende.

Das vorhandene Material gab neun verschiedene starke Bilder nicht her, also
kamen **Interstellar cut** und **Arrival Trailer cut** aus dem Filmordner
dazu (beide 4692×2160, Balken `crop=4692:1976:0:94` bzw. `:1968:0:100`).
Into The Wild taugt nur fuer die Weinszene: der Wildwasser-Lauf ist bloss
4,7 s, danach dunkle Wueste, und der Trailer traegt ab 136 den Titel im
Bild.

| Satz | Bild |
|---|---|
| no wins without an opponent | Gardner schlaegt an die Glastuer (happyness 56,8) |
| resistance is not a sign of failure | das Schiff ueber dem Land (arrival 3,8) |
| as your goals get bigger | Bahnsteig, Weite (happyness 170,5) |
| why are initiations essential | Cooper blickt hoch (interstellar 22,8) |
| they forge your character | Sean und Will (goodwill 120) |
| you're in the void | Nebel und Zeichen (arrival 15,4) |
| no tools to save you | McCandless weint (itw.mov 173) |
| something within yourself | Robin auf der Bruecke (batman 16,5) |
| in that soul searching void | die verhuellte Statue (batman 103,9) |
| where you eventually | die Enthuellung (batman 115,85) |

Die Statue-Szene traegt Gordons Rede in der Mitte (111–115,9) — genau die,
die ihm nicht passt. Der Block springt darueber hinweg: erst die verhuellte
Statue, dann die Enthuellung, 1,17 s, als letztes Bild vor Matt.
Interstellars Weltraum (36,5–43,7) schied aus: ausser der Raumstation
(36,3–38,3) ist er fast schwarz.

## 09.12., dritte Runde — Arrival raus, Into The Wild rein

> * 0:11 unpassend und zu lang · 0:17 was hat ein UFO mit Initiationen zu tun?
> * 0:19 Schrift überhaupt nicht kongruent zur Stimme
> * 0:22 unpassende Szenen aus Arrival · 8 Sekunden leere Szene aus Pursuit
>   of Happiness · 0:32 interstellar viel zu schnell geschnitten
> * nach essential fehlt ein Fragezeichen · 0:40–0:45 arrival unpassend
> * Die Szenen, die ich nicht kritisiert habe, die sind richtig gut. Lass die
>   bitte drin und jetzt nicht nochmal verschieben.

**Der Denkfehler war meiner.** Ich hatte Arrival und Interstellar geholt,
weil mir das vorhandene Material nicht genug verschiedene *Bilder* gab —
und dabei das Thema aus den Augen verloren. Seine Begründung:

> inhaltlich geht es auch um Initiation, um Menschen, die sich
> transformieren, nicht um Aliens

Ein Science-Fiction-Bild kann noch so stark sein; wenn der Film von etwas
anderem handelt, trägt es nicht. **Into The Wild ist das perfekte
Beispiel** — und es gab dort sehr wohl genug, ich hatte nur zu grob
gesucht: ein Kontaktbogen in 2-s-Schritten überspringt Einstellungen, die
2–3 s stehen. Mit Szenenerkennung (`select='gt(scene,0.25)'`) und einem
Bogen in 1-s-Schritten kamen fünf ruhige Läufe von 5–9 s heraus.

Fünf Blöcke getauscht, die anderen **auf das Bild genau unangetastet**:

| war | ist |
|---|---|
| Gardner an der Glastür | durch die Wüste rennen (itw.mov 73,0) |
| das Schiff über dem Land | im Grün, dann der Bus (itw.mov 104,0) |
| Bahnsteig, Weite | Schnee, Gesicht, Weite (itw.mov 54,0) |
| Cooper blickt hoch | liest vor dem Sonnenuntergang (itw.mov 65,0) |
| Nebel und Zeichen | in der Wüste am Boden (itw.mov 96,3) |

Geblieben: Sean und Will, McCandless weint, Robin auf der Brücke, die
verhüllte Statue, die Enthüllung — alles, was er nicht benannt hat.

**0:19 war ein Loch, keine Verschiebung.** Dort stand „but", dann 0,6 s
lang NICHTS, dann „an inherent part of" — mitten im Satz. Gemessen ist das
richtig, er holt dort Luft; im Bild liest es sich als Aussetzer.
`loecher_schliessen()` lässt eine Einblendung stehen, bis die nächste
kommt, solange die Lücke unter 0,80 s liegt und sie nicht auf einem
Satzzeichen endet. **33 Löcher zugezogen, 8 bleiben** — die an echten
Satzgrenzen.

**Das Fragezeichen** war ein Widerspruch zwischen zwei seiner Ansagen.
Am 20.10.: *„du hast an zwei, drei Stellen noch einen Punkt gemacht und ein
Fragezeichen, das wirkt total fehl am Platz."* Seither strich `_anzeige()`
jedes schliessende Satzzeichen. Heute: *„nach essential fehlt ein
Fragezeichen."* Aufgelöst, ohne eine der beiden zu brechen: **der Punkt
fällt weiter, das Fragezeichen bleibt.** Ein Punkt sagt nichts, was die
nächste Einblendung nicht ohnehin zeigt; ohne Fragezeichen liest sich
„WHY ARE INITIATIONS SO ESSENTIAL" wie eine Behauptung.

## 09.12., vierte Runde — die Zwei-Sekunden-Regel

> * 0:17 zu happy die Szenen
> * 0:22 Szene aufm Berg viel zu kurz - warum schneidest du die so kurz?
> * 0:31 lass diese perfekte Szene doch bitte ein bisschen länger laufen
> * 0:40 - 0:42 keine Menschen zu sehen
> * Du musst irgendwie eine Regel erstellen, dass eine Szene mindestens
>   2 Sekunden laufen muss. Da sind Szenen drin, die blitzen für eine
>   Millisekunde auf und das ist anstrengend.
> * Und wo sind jetzt die geilen Interstellar-Szenen? Ich sag dir
>   spezifisch, lass diese Szenen, die ich nicht kritisiert habe, lass die
>   drin. Und du nimmst die doch raus.

**Mein Fehler, und er war grob.** Seine Kritik lautete *„0:32 interstellar
szenen viel zu schnell und unnötig geschnitten"* — das ist eine Kritik am
SCHNITT, nicht am Material. Ich habe den Film trotzdem ganz
herausgeworfen. Cooper, der nach oben blickt (interstellar 22,30–25,07),
ist zurück, ruhig geschnitten, zusammen mit der Einstellung davor
(19,00–22,30).

**Die Regel ist jetzt gerechnet, nicht geschätzt.** Vier Blitzer steckten
in der Fassung davor, und drei davon waren genau seine Punkte:

| Stelle | was blitzte |
|---|---|
| 0:22 | die Bergszene lief 0,81 s, weil der Block 0,81 s vor dem Schnitt der Quelle begann |
| 0:40–0:42 | zwei Abschnitte von 0,33 s und 0,47 s — Weißwasser ohne Menschen |
| 0:30 | 1,73 s |

Die Ursache ist immer dieselbe: **eine Blockgrenze, die nicht auf einem
Schnitt der Quelle liegt**, erzeugt am Anfang oder Ende einen Rest. Zwei
neue Werkzeuge:

* **`video/szenenlaenge.py`** misst die Einstellungslängen im gebauten
  Bild und meldet jede unter `--mindest` (Vorgabe 2,0 s).
* **`blitzer()` im Bauskript** prüft beim Bauen gegen die Schnitte der
  Quelle, Block für Block, und schreibt `!!` hinter die Zeile.
* **`passung.py`** rechnet umgekehrt: zu einer gewünschten Blocklänge die
  Startzeiten, bei denen jeder Abschnitt über 2 s bleibt. Damit ist das
  Legen der Blöcke kein Probieren mehr. Für die 7,25 s von v04 gab es in
  Interstellar **keine** gültige Startzeit — die längste zulässige Folge
  ist 19,00–25,07 (6,07 s), also wanderte die Blockgrenze, nicht das Bild.

**Die Enthüllung der Statue ist in der Quelle nur 1,56 s lang**
(batman 115,50–117,06). Die Regel ließ sich dort nur durch eine Dehnung auf
2,00 s halten (Faktor 1,283). Bei einem fast stehenden Bild fällt das nicht
als Zeitlupe auf, und das Bild wollte er ausdrücklich.

Unangetastet geblieben: der Wüstenlauf (nur auf die Schnittgrenze gelegt,
73,66 statt 73,00 — zwei Blitzer weg, Inhalt gleich), Sean und Will,
McCandless weint, Robin auf der Brücke, die verhüllte Statue.

## 10.12. — fünf Musikfassungen, weil In This Shirt geblockt wurde

Bild, Schnitt und Schrift unverändert aus `kinoAF.mp4`; getauscht ist nur
das Bett. Alle fünf Lieder lagen im Musikordner
`1M_FhnC0GzERt0zyKvFDae-gumpn--o4O`.

**Der Einsatzpunkt ist gemessen, nicht geraten.** Für jedes Lied der
RMS-Verlauf je Sekunde, dann das 67-s-Fenster mit der kleinsten Streuung,
in dem keine Sekunde unter −42 dB fällt (sonst liegt eine Pause oder eine
Ausblendung im Bett) — und nie ab Songsekunde 0, seine Regel vom 20.10.

| Lied | ab | Bett | Pegel |
|---|---|---|---|
| Two Men In Love (The Irrepressibles) | 7 s | −22,2 dB | −16,2 dB |
| The Silence (Manchester Orchestra) | 281 s | −20,2 dB | −18,2 dB |
| Run Boy Run (Woodkid) | 14 s | −19,4 dB | −19,0 dB |
| He's Alive (Adam Taylor) | 53 s | −24,6 dB | −13,8 dB |
| Mom's Got Work (Adam Taylor) | 6 s | −24,3 dB | −14,1 dB |

Der Pegel kommt wie immer aus `stimme − bett − 4` im Band 300–2000 Hz nach
`dynaudnorm`; die Stimme liegt bei −34,4 dB. Mit Bett messen alle fünf
−33,6 bis −33,7 dB, also **0,7 dB über der nackten Stimme** — das Bett
trägt, ohne sich davorzuschieben.

**Ein Hinweis zum Dateinamen:** die fünf heißen
`YNB Podcast Matt Defina Initiation (<Lied>).mp4`. Die Klammer bricht das
Schema absichtlich, damit die Fassungen unterscheidbar sind; die Datei, die
rausgeht, heißt wieder `YNB Podcast Matt Defina Initiation.mp4`.

`musik/` liegt im Scratchpad, nicht im Repo — der Container wird
eingesammelt, die Lieder liegen im Drive.
