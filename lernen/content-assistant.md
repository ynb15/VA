# Shorts I — Messungen und Lehren

## Renderschleife beschleunigt: gemessen, nicht geschaetzt (26.11.2026)
→ betrifft: content-*

Anlass, seine Worte: *„Das kann nicht sein, dass ich mit jeder Verbesserung,
dass jedes Mal das Ding neu gerendert werden muss. Also das frisst ja
Stunden."* An einem einzigen Short (Kingsbury, Pilze, 1:14,6) waren es an
diesem Tag vier volle Durchlaeufe, drei davon nur wegen eines Wortes in
`korrekturen.txt`.

### Die Zahlen, am selben Short, derselben Maschine

| | vorher (einstufig) | nachher |
|---|---|---|
| voller Durchlauf, nichts im Speicher | **206 s** | 258 s (Stufe A 45 s + B 151 s) |
| Textrunde, nur ein Wort geaendert | **206 s** | **150 s** |
| Vorschau zum Hinsehen | – | **46 s** |
| drei Standbilder | – | **2 s** |

### Mein Befund war falsch, und das ist die eigentliche Lehre

Die Vermutung war: das 4K-Master frisst die Zeit, also eine Zwischendatei
dazwischen. Gemessen stimmt das nicht. Die Aufteilung der 206 s:

    Stufe A (Fenster, Hochformat, Tempo, Ton)          45 s
    Stufe B gesamt                                    151 s
      davon nackter Encode (x264 preset medium, crf 20) 102 s
      davon Look (eq, colorbalance, vignette)            45 s
      davon Untertitel brennen (115 Zeilen, 290 Woerter)   4 s

Der Encode allein ist zwei Drittel jeder Runde — und der ist sein Preset,
also unantastbar. Eine Zwischendatei kann daran nichts aendern. Sie hilft
genau 56 s je Runde, mehr nicht.

Der wirkliche Hebel ist, **gar kein Video zu rechnen**: ob die Schrift auf
der Lippe sitzt, beantworten drei Standbilder in 2 s statt eines Videos in
206 s. Das ist der Faktor 100, nicht die Zwischendatei.

### Gleichheit mit der alten Kette — nachgewiesen

* **Bild, ohne Untertitel, ueber alle 2238 Bilder: PSNR y 48,15 dB,
  Minimum 44,56 dB, kein einziger Ausreisser.** Zum Vergleich: die
  einstufige Kette selbst liegt 48,8 dB von einer verlustfreien Referenz
  entfernt. Die zweistufige ist der einstufigen also so nah wie die
  einstufige dem Verlustfreien.
* **Ton: Versatz 0 Samples.** Beide Fassungen liegen gleich weit vom
  verlustfreien Ton der Zwischendatei (27,9 und 27,8 dB) — die Differenz
  zwischen ihnen ist das Eigenrauschen des AAC-Encoders, nicht die Kette.
* Mit Untertiteln liegen rund 100 der 2238 Bilder auseinander: dort
  schaltet die gelbe Hervorhebung ein Bild (33 ms) frueher. Das Bild selbst
  ist identisch, der Unterschied sitzt ausschliesslich im Schriftband.

### Drei Fallen, alle teuer bezahlt

**1. Der Look gehoert NICHT in Stufe A.** Dort kostete er 8,7 dB PSNR
(40,1 statt 48,8) — bei fast unveraendertem SSIM, also strukturell dasselbe
Bild und trotzdem systematisch verschoben. Nicht die Quantisierung: crf 6
und crf 12 ergaben 40,08 und 40,07 dB, und selbst eine verlustfreie
ffv1-Zwischendatei brachte nur 41,41 dB. Es ist ein Farbraum-Umweg —
`colorbalance` und libass rechnen in RGB, und mit einer Zwischendatei laeuft
das Bild einmal mehr durch yuv420p und zurueck. Steht der Look in Stufe B,
macht die neue Kette dieselben Umrechnungen wie die alte, und der Verlust
ist weg.

**2. Ein Zwischenspeicher, der unter demselben Schluessel Verschiedenes
ablegt, ist schlimmer als keiner.** `--vorschau` halbierte die Bildgroesse
VOR Stufe A. Damit rechnete Stufe A selbst auf 540x960 und legte das unter
einem Schluessel ab, der von der Vorschau nichts weiss. Die naechste
Endfassung haette diese verkleinerte Datei gelesen und waere unscharf
geworden, ohne dass irgendetwas davon gemeldet haette. Gerettet hat nur,
dass der Lauf abbrach, weil Logo und Outro nicht mehr zur Bildgroesse
passten. In den Schluessel gehoert ALLES, was die Stufe beeinflusst, und
nichts, was sie nicht beeinflusst.

**3. Was zwischengespeichert wird, muss das Rohe sein, nicht das Fertige.**
Der Transkript-Speicher legt die ROHE Wortliste ab — nicht die fertigen
Einblendungen. Korrekturen, Gruppierung und Lippenhoehe aendern sich ja
gerade zwischen zwei Runden; eine fertige Einblendungsliste haette das
falsche Wort festgeschrieben. Genau dafuer gibt es daneben `--cues-in`:
eine ABGENOMMENE Liste einzufrieren ist etwas anderes als einen teuren
Rechenschritt zu sparen. Beides nebeneinander, mit verschiedenen Aufgaben.

### Was jetzt vor jeder Auslieferung laeuft

    python3 video/shorts-render.py ... --standbild 5,20,40     # 2 s
    python3 video/shorts-render.py ... --vorschau              # 46 s
    python3 video/nahtprobe.py fertig.mp4 <grenzen>            # Einstellungsgrenzen
    python3 video/schriftlage.py fertig.mp4                    # Schrifthoehe
    python3 video/abnahme.py fertig.mp4 --srt fertig.srt

### Zusammengefuehrt mit Shorts III

Die beiden Fassungen des gemeinsamen Werkzeugs waren auseinandergelaufen und
haben **keinen gemeinsamen Vorfahren** — `git merge` gibt es also nicht, es
war Handarbeit. Von dort uebernommen: `ohne_ueberlappung`, `--cues-in`,
`--cues-out`, `--ass-out`, `--ausgabe 1080|2160` samt der Trennung von
Ausgabegroesse (W,H) und Entwurfsraster der Schrift (AW,AH). Dort fehlten:
`_ist_frage`, `_ganze_frage`, `_logo_kasten` — ohne das letzte wird die
Marke auf 111 statt 302 px skaliert, sein Einwand vom 22.10.

Das Entwurfsraster ist dabei mehr als ein Detail: weil die Untertitel in
1080x1920 entworfen und von libass hochskaliert werden, bleibt jede einmal
abgenommene Lippenhoehe gueltig, egal in welcher Groesse ausgegeben wird.
Genau das hat die Vorschau in halber Groesse ueberhaupt erst moeglich
gemacht.

OFFEN, nicht von mir zu entscheiden: Shorts III gibt auf Wunsch 2160x3840
aus, weil seine eigenen Exporte so liegen. Vorgabe bleibt bis zu seiner
Antwort 1080x1920 — das Format, in dem er bisher alles abgenommen hat.

## 08.12. — Whisper erfindet am stillen Schluss ein Outro

Der Entreprisoneur-Short endete in der Schrift mit **„THANKS FOR WATCHING"**.
In der Aufnahme sagt das niemand. Whisper hängt das an jeden Schluss, der in
Stille ausläuft — dasselbe Muster wie das erfundene „Uhh" an einem harten
Toneinsatz. Erkennbar daran, dass es beim ersten Durchlauf (Schnitt 0,75 s
früher, also mitten im Wort) fehlte und erst auftauchte, als der Schnitt in
die Stille hineinreichte.

Gegenmittel in `korrekturen.txt`, aber **eng gefasst**: nicht
`thanks for watching ->`, sondern mit den beiden Wörtern davor als Anker.
Sonst verschwindet ein echtes Danke, das irgendwann jemand sagt.

**Regel: die letzte Einblendung jedes Shorts einzeln ansehen.** Sie steht am
Rand der Tonspur und ist damit die Stelle, an der das Modell am ehesten
dichtet. Prüfen kostet eine Zeile, Nichtprüfen kostet eine Runde bei ihm.

## 08.12. — Ein Standbild ist kein Ausweg, wenn der Mund spricht

Zwischen den beiden Nahaufnahmen liegt 0,67 s Totale (beide im Bild, in 9:16
nicht darstellbar). Ich hatte sie als `"tot": true` mit Standbild überbrückt.
Darin liegt aber **„productivism"** (28,960–29,440) — die Pointe seiner
Definition. Ein stehendes Bild zu einem sprechenden Mund ist ein Defekt:
Bild und Ton widersprechen sich sichtbar. 0,67 s eingefrorene Lippen liest
jeder als technischen Fehler, nicht als Schnitt.

Richtig ist das Gegenteil: die Totale **zeigen**, eng auf den Sprecher
zugeschnitten (`143:132:425:756` statt `51:0:608:1080`). Zwei Gründe, beide
nachgemessen, nicht geschätzt:
* Der enge Kasten hält den Kopf nahe an der Größe der Nachbar-Einstellungen;
  der volle 9:16-Kasten macht ihn winzig.
* Der volle Kasten holt das **eingebrannte YNB-Wasserzeichen** (Quelle
  x 30–190, unten) für 0,6 s ins Bild — in den Nahaufnahmen ist es außerhalb.
  Ein aufblitzendes Wasserzeichen ist für sich schon ein Fehler.

`"tot"` gehört nur dorthin, wo auch **nicht gesprochen** wird.

## 08.12. — Die Nahtprobe schweigt über überbrückte Grenzen

An der Grenze 28,900 meldete `nahtprobe.py` *0 Sprünge → FEHLER*. Die Datei
war in Ordnung: dort stand das Bild still, also ändert sich nichts. Und
umgekehrt gefährlicher: die zweite Grenze meldete *1 Sprung → OK*, obwohl
die Probe sie gar nicht prüfen konnte — das erste Bild der neuen Kamera war
vom Standbild verdeckt. **Eine überbrückte Grenze ist von der Nahtprobe nicht
prüfbar, in keine Richtung.** Erst mit lebender Einstellung sagt sie etwas.

Dazu zwei Lesefehler von mir am selben Werkzeug:
* `schnittgrenze.py` nimmt ein Fenster von **±0,7 s**, nicht ±0,5. Eine Sonde
  auf 29,55 meldete den Schnitt bei 28,92 — völlig korrekt, denn der lag im
  Fenster. Bei zwei Schnitten unter 1,4 s Abstand muss die Sonde so gesetzt
  werden, dass nur einer im Fenster liegt (hier 29,95).
* Am A/B-Stoß **fehlt** Bild 886 im Zeitraster: die Messung springt von
  885,64 auf 887,64. Die Grenze gehört auf 29,5667 (Bild 887), nicht auf die
  gerechneten 29,5333. Wieder: zählen, nicht rechnen.

## 08.12. — Die Fuellwort-Regel hat echte Sprache geloescht

Im Entreprisoneur-Short laufen 1,22 s Sprache (bis -19 dB) **ohne Schrift**
durch: "That's it." und "That's a copyright.". Gefunden hat es nicht meine
Abnahme, sondern Yannick, als er nach dem Volltext fragte.

Die Kette, Glied fuer Glied:
1. Whisper hoerte diese 1,12 s auf dem GESCHNITTENEN Fenster als ein
   einziges Wort: `Um,` (34,62-35,10).
2. Die Fuellwort-Regel vom 26.11. (`um ->`) loeschte es.
3. Damit war die Stelle aus der Wortliste verschwunden, und keine Pruefung
   hat gemerkt, dass dort Ton ohne Schrift liegt.

Das Transkript des UNGESCHNITTENEN Fensters (dasselbe Modell, dieselbe
Sprache) hatte die Worte korrekt. **Dieselbe Aufnahme, anders geschnitten,
ergibt eine andere Transkription** — das Fenster-Transkript ist also kein
Ersatz fuer das des Renderers, aber ein brauchbarer Gegenleser.

Eingebaut: `korrekturen_anwenden` meldet jede Loeschung, die mehr als 0,60 s
bis zum naechsten Wort abdeckt. Ein echtes "um" dauert 0,2 bis 0,3 s. Im
ganzen Short schlug die Pruefung genau einmal an — genau an dieser Stelle.

**Regel: eine Luecke zwischen zwei Einblendungen von mehr als etwa 0,8 s
gegen die Huellkurve pruefen.** Liegt dort Sprache, fehlt Schrift. Das ist
billig zu messen und war der einzige Weg, das hier zu finden.

## 09.12. — Die Stummschaltung hat die Endsilben des Wortes gefressen

Yannick hat fuenf Runden lang gesagt, "productivity" werde verschluckt. Ich
habe am Schnitt gesucht, an der Musik, an der Einblendedauer — und jedes Mal
gemessen, dass das Wort "vollstaendig" sei. Es war nicht vollstaendig.

`--stumm 11.74:12.26` sollte Matts... nein, Yannicks "and" nach dem Wort
wegnehmen. Die Zeiten hatte ich aus **Whispers Wortzeiten** abgeleitet
("and" ab 165.36). Gemessen an der Huellkurve liegen dort aber fuenf Bloecke:
    164.36-164.76  harnessed
    164.92-164.98  for
    165.06-165.28  produc-
    165.38-165.54  -tivi-
    165.60-165.82  -ty / and
Meine Stummschaltung begann bei 165.34 und hat damit die beiden letzten
Bloecke erwischt. Im Short steht "produc" und dann Stille.

Drei Lehren, und die erste ist die teuerste:
* **Eine Zeit, die aus Whisper stammt, darf nie einen Filter steuern, der
  Ton loescht.** Jede `--stumm`-Grenze gehoert vorher an der Huellkurve
  geprueft, so wie jede Schnittkante.
* Meine Gegenproben haben den Fehler nicht gefunden, weil sie das Wort als
  "da" gezaehlt haben, sobald irgendein Pegel darauf lag. Der Vergleich,
  der ihn fand: **Sprachbloecke der Quelle gegen Sprachbloecke der fertigen
  Datei, Block fuer Block** (`vgl.py`-Muster). Dort fehlten zwei.
* Auch das grosse Modell hat "productivity" noch verstanden, weil die
  ersten beiden Silben reichen. Verstaendlichkeit ist kein Beleg fuer
  Vollstaendigkeit.

Dazu `video/gleichlauf.py`: Whispers Einblendezeiten laufen auf diesem
Material bis zu 1,4 s hinter dem Ton her. Man hoert das Wort und liest es
erst danach — auch das klingt wie "verschluckt".

## 09.12. — Drei Gruende, aus denen ein Wort "fehlt", und keiner war der Ton

Yannick hat sieben Runden lang gesagt, "productivity" sei nicht zu hoeren.
Der Ton war in allen Fassungen bitgleich (gleiche Pruefsumme), der Wortlaut
nachweislich vollstaendig (185 Woerter Quelle, 186 Short bei large-v3). Die
drei echten Ursachen, nacheinander gefunden:

1. **Die Stummschaltung** lag auf den letzten beiden Silben. Ihre Grenze kam
   aus Whispers Wortzeiten. Behoben, siehe oben.
2. **Die Einblendung stand 0,44 s im Bild.** Ein Fuenfsilber blitzt dann nur
   auf. Mindeststandzeit 0,45 s, Luecken bis zur naechsten Einblendung
   schliessen, Obergrenze 2,2 s.
3. **Die Schrift lag auf dem falschen Wort.** `medium` hatte die Wortgrenzen
   um fast ein Wort verschoben: "HARNESSED FOR" stand von 9,82 bis 10,72,
   also genau waehrend "productivity" gesprochen wurde. Keine Nachjustierung
   richtet das, wenn die Zuordnung selbst falsch ist.

Was hilft: die Einblendungen aus **large-v3** bauen statt aus `medium`. Auf
derselben Stelle setzt large-v3 "harnessed for productivity." auf 9,12-11,16,
also ueber die ganze gesprochene Strecke. Kostet etwa vier Minuten je Short.

Und: **nach Zeichen gruppieren, nicht nur nach Woertern.** "HARNESSED FOR
PRODUCTIVITY" sind drei Woerter und 26 Zeichen - das bricht zweizeilig um.
Grenze 18 Zeichen, dann bleibt alles einzeilig.

Letzte Lehre, die teuerste: wenn er sagt, er hoere etwas nicht, dann stimmt
etwas - auch wenn jede Messung sagt, der Ton sei in Ordnung. Dreimal lag die
Ursache woanders, als ich gesucht habe.

## 10.12. — Die eigentliche Ursache: Whisper hat eine Silbe als Wort gelesen

Nach allem oben war das Wort weiter abgeschnitten. Der Grund war die ganze
Zeit derselbe, nur eine Ebene tiefer als gesucht:

`medium` hat an dieser Stelle **"productivity and"** transkribiert und das
"and" auf 165,38-165,84 gelegt. Yannick wollte "AND I SHARED" raus, also
habe ich dort geschnitten. **Es gibt an dieser Stelle gar kein "and".**
large-v3 liest in einem Fenster, das bis 166,70 reicht, nur
`for@164,80 | productivity.@164,96` und danach nichts mehr.

Die Huellkurve entscheidet, nicht das Modell. Sprachbloecke im Wort:

    164,39-164,80 | 164,93-165,03 | 165,08-165,33 | 165,40-165,58 | 165,63-165,86

Fuenf Bloecke, fuenf Silben. Mein Schnitt lag bei 165,58 — genau auf der
Grenze zum letzten Block. Die Endsilbe "-ty" war in **jeder** Fassung weg.
Deshalb hat er siebzehn Runden lang dasselbe gesagt und ich siebzehnmal
etwas anderes gemessen.

Regel daraus, scharf:

* **Ein Wort, das Whisper am Rand eines Schnitts ausgibt, ist kein Wort.**
  Bevor irgendetwas geloescht wird, was Whisper als eigenes Wort fuehrt:
  die Huellkurve der Stelle ansehen. Liegt der Block ohne Pause (< 0,08 s)
  am Block davor, gehoert er zum Wort davor, egal was dasteht.
* **Kurze Fenster nicht transkribieren.** 0,45 s Ton allein ergibt frei
  erfundene Woerter ("team."). Nur Fenster ueber ~1,5 s sind brauchbar, und
  auch die nur als Hinweis.
* Im Zweifel **nichts entfernen**. Er sagt lieber, was noch raus soll, als
  ein fehlendes Wort zu suchen — das steht seit dem 26.11. in seinen
  Vorgaben und war hier die ganze Zeit die richtige Antwort.

## 10.12. — Ich habe ihm die Datei von gestern geschickt

Nach dem Umbau oben sagte er wieder "abgeschnitten". Es stimmte, aber nicht
aus dem Grund, den ich gesucht habe: `musik_drunter.py` schreibt
`<stamm>-16db.mp4`. Ich hatte als Stamm `short` uebergeben, also entstand
`short-16db.mp4` — kopiert und ausgeliefert habe ich `short_m-16db.mp4`,
die Datei der Runde davor, weil die noch im Ordner lag.

Erkannt an zwei Zahlen, die nicht zusammenpassten: die ausgelieferte Datei
war **0,51 s kuerzer** als die gerenderte, und der Ton lief ab 9,5 s **475 ms
vor** — genau die 15 Bilder, die ich in der neuen Fassung ergaenzt hatte.

Regeln daraus:

* **Nie eine Ausgabedatei nach Erinnerung benennen.** Der Name, den das
  Werkzeug ausgibt, ist der einzige, der zaehlt. Vor dem Kopieren die
  Aenderungszeit gegen die Renderzeit pruefen.
* **Alte Fassungen im Arbeitsordner loeschen, bevor die neue entsteht.**
  Eine Datei, die noch da ist, wird irgendwann ausgeliefert.
* Vor dem Ausliefern: Laufzeit und Bildzahl der Lieferdatei gegen die
  Renderfassung halten. Weicht etwas ab, ist es die falsche Datei.

## 10.12. — Zwei Fehler in der Einblendekette

**Das letzte Wort einer Einblendung fiel aus dem Bild.** Ich habe das Ende
der Einblendung auf den Anfang der naechsten gekappt, die Wortzeiten darin
aber stehen lassen. Ein Wort, das nach dem gekappten Ende beginnt, wird nie
gezeigt — bei ihm "of" in HORMOZI WAY OF und "concept" in AND THE CONCEPT.
Im SRT standen beide Woerter, nur im Bild nicht. **Nach jedem Kappen die
Wortzeiten mit hineinzwingen.**

**Die Schrift stand vor dem Ton.** Ursache war meine eigene Mindeststandzeit:
sie hat den Anfang einer zu kurzen Einblendung nach VORNE gezogen. 25 von 74
Einblendungen begannen so bis zu 1,1 s vor dem gesprochenen Wort.

Die Kette heisst jetzt `bauen.py` und macht es anders herum: der gemessene
Pegelverlauf ist die Wahrheit, Whisper liefert nur die Reihenfolge.
Sprachbloecke und Woerter werden als **gegenseitig naechste Nachbarn**
verankert (112 Anker fuer 181 Woerter, mittlere Korrektur 71 ms), dazwischen
wird stueckweise linear nachgefuehrt. Standzeit wird ausschliesslich vom
ENDE geholt, nie vom Anfang.
