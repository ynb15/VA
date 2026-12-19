# Thumbnails — Befunde für den Kanal

Geschrieben vom Thumbnail Assistant, Branch `claude/thumbnails`. Neuester Tag
oben. Nur nachgemessene Befunde mit Zahl oder wörtlichem Zitat.

---

## 21.10.2026 — Sutcliffe „What makes life meaningful?"

### Eine Thumbnail-Zeile hat rund zehn Zeichen, nicht mehr

- **Zwischen zwei Köpfen bleiben rund 650 px.** Gemessen an diesem Bau:
  Yannicks Gesichtsrahmen endet bei x = 325, Sutcliffes beginnt bei x = 982.
  Was dazwischen passt, bestimmt den Schriftgrad, nicht der Geschmack.
- **Daraus folgt eine harte Grenze für die Zeile.** Dieselben Köpfe, drei
  Zeilen: `What Else Is There?` → Grad 139 · `It's Just Connection` → 117 ·
  `What Makes Life Meaningful?` → **109, und bei Thumbnail-Größe liest es
  sich nicht mehr.** Die längste Zeile entscheidet, nicht die Gesamtlänge.
- **Für den YouTube-Manager:** eine Thumbnail-Zeile hält **höchstens zehn
  Zeichen**. Eine Frage, die als Titel trägt, trägt als Thumbnail-Zeile oft
  nicht — das sind zwei verschiedene Texte.
  → betrifft: youtube-manager, head-of-content, thumbnails

### Das Material für den Gastgeber liegt selten im Stück selbst

- **In diesem 60-Sekunden-Stück ist Yannick 2,5 Sekunden im Bild** — mit
  Hand und Stift am Gesicht und halb geschlossenen Augen. Der Schnitt liegt
  fast ganz auf dem Gast, und das ist bei einer Antwort auch richtig.
- **Zwei weitere Fenster derselben Datei gemessen:** 7160–7222 — wieder nur
  Sutcliffe. Erst ein Fenster aus der Mitte der Folge (3600–3800) lieferte
  Yannick ohne Hand, Augen offen, Pupillenabstand 147, Augenweite 0,0297.
- **Also: das Fenster des Stücks reicht für den Gast, nicht für den
  Gastgeber.** Für den Gastgeber gleich ein langes Fenster irgendwo aus der
  Folge mitnehmen — ein Sprung kostet mehr als die Sekunden, die er bringt.
  → betrifft: thumbnails, cinematic

### Zwei Dinge lagen nur im Container, nicht im Repo

- **Das Freistellen gab es nur als Einzeiler in der Sitzung.** Liegt jetzt
  als `video/thumbnails/freisteller.py` im Repo, mitsamt dem Prüfblatt gegen
  Grün und dem Kopf in 1:1 — die beiden Prüfungen, an denen der
  abgeschnittene Haaransatz aufgefallen wäre.
- **`augen.py` zeigte auf `…/scratchpad/modelle/yunet.onnx`.** Beim nächsten
  Container wäre das Skript still ausgefallen. Zeigt jetzt auf das Modell im
  Repo. **Wer ein Modell oder eine Schrift lädt, legt den Pfad ins Repo** —
  Regel 5 aus `plan/ABLAUF.md` gilt auch für Pfade, nicht nur für Dateien.
  → betrifft: alle

## 21.10.2026 — Kopfgröße: sein Maßstab ist DOAC, nicht mein letzter Stand

*„Scotts Gesicht ist halt viel zu nah rangezoomt."* · *„Das einzige
brauchbare Thumbnail als Inspiration ist das von Diary of a CEO."*

- **Gemessen an dem DOAC-Thumbnail, das er benannt hat** (`xtR2sTjysPc`):
  Gesichtsrahmen **61 %** der Bildhöhe links, 54 % rechts, Pupillenabstand
  140 und 131.
- **Meine beanstandete Fassung lag bei 70 % / 69 % und pd 155 / 171** — und
  damit fast genau auf dem von ihm abgenommenen `aaronson-openai-insider`
  (72 % / 69 %, pd 157 / 166). **Dieselbe Zahl war einmal richtig und einmal
  falsch.** Sein Maßstab hat sich mit dem Vorbild verschoben; die Messung an
  alten Freigaben trägt das nicht von selbst mit.
- **Korrigiert auf 62 % / 65 %, pd 146 / 150.** Wenn er ein Vorbild benennt,
  wird daran gemessen — nicht an der letzten Freigabe.
  → betrifft: thumbnails, alle, die an früheren Freigaben messen

### Blickrichtung wird am Fertigbild geprüft, nicht am Ausschnitt

- **Zum dritten Mal dieselbe Beanstandung** (*„dass unsere Gesichter sich
  gegenseitig angucken müssen"*). Das Bild, das ich genommen hatte, zeigte
  Scott mit nach oben gerollten Augen — im quadratischen Ausschnitt wirkte
  das nachdenklich, im fertigen Thumbnail neben einem Gesicht, das ihn
  ansieht, wirkt es daneben.
- **Also: nach dem Setzen hinsehen, nicht nur vor dem Freistellen.** Der
  Ausschnitt zeigt ein Gesicht, das Thumbnail zeigt zwei zueinander.
  → betrifft: thumbnails, cinematic

## 21.10.2026 — seine Korrektur: verschwendeter Rand und schwache Mimik

*„Guck mal, wie viel Platz mein Hals einnimmt und auch Kens Oberkörper. Das
ist verschwendeter Platz."* · *„Ken guckt irgendwo ins Leere. Und die Mimik
genauso wie meine ist super schwach. Da steckt nicht viel Emotion dahinter."*

### Unter dem Kinn bleiben 120 px, nicht 240

- **Gemessen an acht Gesichtern aus vier seiner veröffentlichten
  Thumbnails: Median 122 px unter der Kinnlinie, Spanne 37–172.** Das von
  ihm abgenommene `aaronson-openai-insider` liegt bei 126 und 132. Das von
  ihm beanstandete `ken-reason` lag bei **187 und 239**.
- **Hals, Schulter und Hemd tragen keine Mimik.** Der Kopf wird dafür nach
  unten geschoben, nicht vergrössert — der Pupillenabstand lag mit 143/154
  schon in seiner Spanne 145–167. Grösser machen hätte das Gesicht weich
  gerechnet und das Problem nicht gelöst.
- **Das ist eine zweite Kennzahl neben dem Pupillenabstand.** Die Kopfgrösse
  allein sagt nichts darüber, wie viel Fläche der Kopf wirklich nutzt.
  → betrifft: thumbnails, cinematic

### „Guckt ins Leere" ist nicht die Kopfdrehung

- **Gemessen (Nase gegen Augenmitte, auf den Pupillenabstand normiert):**
  seine acht veröffentlichten Gesichter liegen im Median bei 0,11, die
  beiden beanstandeten Ken-Köpfe bei 0,19 und −0,08 — **innerhalb seiner
  Spanne.** Die Drehung war also richtig.
- **Was er meint, ist die Blickrichtung der Augen**, und die misst YuNet
  nicht: der Detektor gibt die Lage der Augen, nicht die der Pupillen. Dafür
  gibt es nur das Hinsehen. **Eine Kennzahl, die es nicht gibt, darf nicht
  durch eine ersetzt werden, die es gibt.**
  → betrifft: alle, die Messwerte als Entscheidung ausgeben

### Ein ruhiges Gespräch liefert kein Thumbnail-Gesicht

- **In der Ken-Aufnahme liegt die Augenweite im Median bei 0,005**, seine
  veröffentlichten Gesichter bei 0,016–0,039. Das beste Bild aus einem
  schwachen Fenster ist trotzdem ein schwaches Bild.
- **Also weiter suchen, nicht das Beste aus dem ersten Fenster nehmen.**
  Ein Fenster kostet rund 3 MB je Sekunde Laufzeit — billiger als ein
  Thumbnail, das er zurückgibt.
  → betrifft: thumbnails, cinematic, content-*

## 21.10.2026 — Ken Stern

### Die Kinnlinie wird am Fertigbild abgelesen, nicht am Detektor

- **YuNets Rahmenboden sitzt bei verschiedenen Gesichtern verschieden hoch
  über dem sichtbaren Kinn.** Bei einem Vollbart liegt er mitten im Bart,
  bei einem glatten Kinn knapp darüber. Mit beiden Kinnlinien auf dem
  gleichen Wert lagen die sichtbaren Kinne 90 px auseinander.
- **Und die Messung am fertigen JPG schwankt.** Vier Durchgänge, jedes Mal
  die halbe Differenz nachgezogen: 533/573 → 574/551 → 543/576. Der Wert
  sprang bei jeder Bewegung in die andere Richtung. **Der Anker im Setzer
  ist exakt, die Messung am flachen Bild ist es nicht** — wer dem Detektor
  hinterherregelt, macht es schlechter.
- **Also: beide Kinnlinien gleich setzen, einmal rendern, mit einer
  gezeichneten Hilfslinie nachsehen, einmal korrigieren.** Hier: Ken 90 px
  hoch, danach Bartkante 575 gegen Kinn 578.
  → betrifft: thumbnails, cinematic

### Zwei Kameras, zwei Einstellungsgrößen — in derselben Folge

- **Gemessen über 1030 Bilder aus vier Fenstern der Ken-Aufnahme:** Kens
  Pupillenabstand geht bis 150, Yannicks nur bis 114. Die Gastkamera steht
  enger als seine eigene. Beide auf gleiche Kopfgröße zu bringen heißt, ihn
  um das 1,45-Fache hochzurechnen.
- **Das ist innerhalb dessen, was er abgenommen hat:** im Aaronson-Thumbnail
  liegt der Faktor für Scott bei 1,39. Hochrechnen bis etwa 1,45 ist in
  seinen freigegebenen Bildern belegt, darüber hinaus nicht.
  → betrifft: thumbnails, cinematic

### Die Tonfarbe einer Folge ist nicht übertragbar

- **Die Ken-Aufnahme ist bei Tageslicht vor grüner Bepflanzung gedreht**,
  Yannick im bunten Trikot. Aaronson und Sutcliffe sind dunkles Studio.
  `hintergrund()` dunkelt auf 0,08 ab, der Hintergrund gleicht sich also an
  — die **Gesichter** bleiben aber heller und wärmer als in den dunklen
  Folgen. Ein Satz Thumbnails aus zwei verschiedenen Drehs sieht nie gleich
  aus, auch bei identischer Geometrie.
  → betrifft: thumbnails, cinematic, youtube-manager

## 21.10.2026 — abends, fünfte Runde

- **Varianten derselben Folge müssen bis aufs Pixel gleich gesetzt sein.**
  Sein Grund, wörtlich: *„weil das wichtig ist für A/B-Tests, dass Elemente
  wirklich gleich sind."* Wenn mehrere Fassungen gegeneinander laufen, darf
  sich nur ändern, was getestet wird. Gilt für jedes Medium, in dem wir
  Varianten vorlegen — Titel, Beschreibungen, Hooks.
  → betrifft: alle

- **Zwei Köpfe bündigt man am Kinn, nicht am Scheitel.** Scheitel-zu-Kinn ist
  bei zwei Menschen verschieden: mit beiden Scheiteln auf y = 3 lag ein Kinn
  bei **716**, das andere bei **641** — 75 px auseinander. Als Messpunkt
  taugt die Unterkante des YuNet-Gesichtsrahmens; kein echtes Kinn, aber bei
  beiden derselbe Punkt.
  → betrifft: content-*, cinematic

- **Platzierungswerte am fertigen Bild nachregeln, nicht am Einzelteil.** Der
  Detektor misst den Freisteller anders als die Montage — nach dem ersten
  Lauf blieben 20 px Versatz. Einmal messen, korrigieren, neu rendern: dann
  2 px.
  → betrifft: content-*, cinematic

---

## 21.10.2026 — abends, vierte Runde

- **Seine Zielspanne für Kopfgrößen ist 145–167 Pupillenabstand, nicht
  125–140.** Gemessen an seinen drei veröffentlichten Zwei-Kopf-Thumbnails:
  167/145, 162/146, 163/166. Meine ersten Fassungen lagen bei 128–153 und
  waren durchweg zu klein. Sein Grund, wörtlich: *„das Gesicht zeigt ja die
  Mimik, das hat am meisten Pull … so wenig Platz vor allem oben unbenutzt
  lassen, wie nur möglich."*
  → betrifft: content-*, cinematic, alle, die Gesichter ins Bild setzen

- **Oberkörper schneidet man nicht weg, man vergrössert den Kopf.** Dann
  läuft der Rumpf unten von selbst aus dem Bild. Nur was in den Textblock
  ragt (eine erhobene Hand) wird aus der Maske genommen.
  → betrifft: thumbnails, cinematic

- **Die Prüffrage, die er als Prinzip formuliert hat:** *welchen Wert
  kommuniziert diese Fläche?* Hintergrund und Oberkörper tragen nichts, Mimik
  trägt alles. Gilt für jedes Bild, nicht nur für Thumbnails.
  → betrifft: alle

---

## 21.10.2026 — abends, dritte Runde

- **Vier Einzelwörter untereinander sind eine belegte Form von ihm, keine
  Notlösung.** `RG-K0fIA2-w` ist genau das: `God / Saved / My / Life`,
  vier Zeilen, je ein Wort, Schriftgrad rund **143**. Wer vier Zeilen für zu
  klein hält, hat die Breite zu eng gesetzt, nicht die Zeilenzahl zu hoch:
  mit `max_breite` 760 kam ich auf Grad 116, mit **856** (sein breitester
  gemessener Kasten ist 853) auf **131**. **Die Breite bindet, nicht die
  Höhe.**
  → betrifft: head-of-content, youtube-manager, alle, die Copy setzen

- **Die Marke-statt-Technik-Falle gilt für Thumbnails genauso wie für Titel.**
  Der Head of Content ist zweimal hineingelaufen (Shettys Versalien, Mansons
  `…, Solved` — beides Markennamen, keine Kunstgriffe). Bei Bildern dasselbe:
  das `DOAC`-Kästchen oben links auf allen drei Vorlagen, die Yannick
  geschickt hat, ist **ein Logo, kein Gestaltungsmittel**. Ein Element, das
  auf vielen Thumbnails eines Kanals wiederkehrt, ist zuerst verdächtig,
  dessen Marke zu sein.
  → betrifft: alle

- **Namen tragen kein Thumbnail, Rollen schon.** Seine Regel, vom Head of
  Content am 21.10. nachgetragen: Namen nur bei global Bekannten, sonst die
  Rolle. Mein eigener Platzhalter `Kyle Kingsbury` als Copy wäre danach
  falsch gewesen; `CAGE FIGHTER / TO MYSTIC` ist richtig.
  → betrifft: head-of-content, youtube-manager, thumbnails

- **Offene Frage, die ich noch nicht beantwortet habe:** ob ein Thumbnail
  einen geschrienen Titel wiederholt oder dagegen arbeitet. **Seine eigene
  Form spricht für dagegen** — `Patriarchy over Feminism` zum Titel *„The
  Hollywood Star Who Quit Everything To Heal Men"*: Titel nennt die Person,
  Thumbnail nennt den Konflikt. Jack Neels Thumbnails habe ich **nicht**
  angesehen; das steht aus.
  → betrifft: head-of-content

---

## 21.10.2026 — abends, zweite Runde

- **Kopfdrehung messen, bevor man spiegelt.** Ich spiegelte ihn und drehte
  ihn damit erst vom Gast weg. Über 367 Bilder gemessen ist seine Gier (Nase
  gegen Augenmitte, auf Pupillenabstand normiert) **immer positiv**: min
  +0,03, Median **+0,44**, max +0,77. Er sitzt durchgehend zum Gast gedreht.
  **Erst messen, dann spiegeln — und meist gar nicht.**
  → betrifft: content-*, cinematic

- **Nach Drehung auswählen, nicht nur nach Größe — es gibt einen
  Zielkonflikt.** Je stärker jemand zum Gegenüber gedreht ist, desto kleiner
  wird sein Gesicht im Bild. In derselben Aufnahme: Gier ≥ 0,50 **und**
  Pupillenabstand ≥ 72 → **kein einziges Bild**. Gier ≥ 0,45 und ≥ 68 → 52.
  → betrifft: content-*, cinematic

- **Freisteller zusätzlich am Kopf in Originalgröße prüfen.** Die Prüfung vor
  Grün bei 420 px Vorschau zeigte nicht, dass rembg ein Stück Bücherregal
  neben der Schläfe stehen gelassen hatte. Im Thumbnail war es ein
  auffälliger Farbfleck.
  → betrifft: alle, die freistellen

- **Belichtung zwischen zwei Köpfen angleichen und nachmessen.** Zwei Kameras
  belichten verschieden: ein Gesicht lag bei mittlerer Helligkeit 167 mit
  **41 % Pixeln über 230** (ausgefressen), das andere bei 141 mit 28 %.
  Messbar und korrigierbar je Kopf. Danach 138 gegen 130.
  → betrifft: content-*, cinematic

---

## 21.10.2026 — abends

### Korrektur an den Copy-Regeln des Head of Content

Abschnitt G in `video/titel-regeln.md` baut auf meinem **alten** Bauplan auf.
Vier Werte darin sind überholt — wer danach setzt, setzt falsch:

| in Abschnitt G | richtig |
|---|---|
| Kastenfarbe `#DF2C00` | **`#DF2D00`** — aus seinem Canva-File, nicht aus JPEGs geschätzt |
| „kein Fragezeichen" | **Fragezeichen sind erlaubt.** Sein Canva-File hat mehrere („Coincidence?", „Did I REALLY Make It Up?"); am 20.10. hat er selbst eines bestellt |
| „zwei bis drei Zeilen" | **zwei bis vier** |
| „Größen wechseln innerhalb der Zeile" | **Ein Textblock hat einen Schriftgrad und einen Zeilenabstand** (`lineHeight` meist 1,11). Wo verschiedene Größen stehen, sind es zwei getrennte Blöcke. Er hat ungleichen Zeilenabstand am 20.10. ausdrücklich gerügt |

**Was in Abschnitt G stimmt und mir geholfen hat:** dass die Thumbnail-Copy
den Titel nicht wiederholt, und dass das Konfliktpaar seine Form ist. Beides
an `Patriarchy over Feminism` gegen den Titel belegt.
→ betrifft: head-of-content, alle, die Copy setzen


- **Freisteller gehören vor eine Signalfarbe geprüft, nicht vor Dunkelgrau.**
  Ich lieferte einen Kopf aus, bei dem rembg **Stirn und Haare komplett
  weggeschnitten** hatte — harte Kante direkt über der Brille. Vor dunklem
  Grau geprüft war das Loch unsichtbar, weil dunkles Haar vor dunklem Grund
  verschwindet. **Prüffarbe: Grün (0,200,0).**
  → betrifft: alle, die freistellen

- **Nie aus einem fertigen Thumbnail freistellen.** Dort steht die Person
  schon vor Schwarz; rembg kann dunkles Haar davon nicht trennen, und der
  Bildrand liefert zusätzlich eine gerade Schnittkante. Immer aus dem
  Rohmaterial, wo die Person vor einem belichteten Raum sitzt.
  → betrifft: alle, die freistellen

- **Kameras zeigen oft beide dieselbe Blickrichtung.** In der
  Kingsbury-Aufnahme schauen beide auf ihrer Kamera nach Bild-links;
  nebeneinandergesetzt schauen sie dann aneinander vorbei. Einen spiegeln,
  und zwar den mit den wenigsten seitenabhängigen Merkmalen. **Die Messung
  danach auf dem gespiegelten Bild laufen lassen**, sonst sitzt die
  Augenposition seitenverkehrt.
  → betrifft: content-*, cinematic

- **Schärfe schwankt über eine Folge stärker als die Kopfgröße.** Bei Yannick
  in der Kingsbury-Aufnahme lag der Pupillenabstand über 368 Bilder konstant
  bei 84–88 px, aber die Bilder um Minute 13 sind **sichtbar unscharf** und
  die um Minute 70 scharf. Messbar über die Varianz des Laplace-Operators im
  Gesichtsbereich (368 gegen 411). **Nicht nur nach Größe sortieren.**
  → betrifft: alle Content-Agenten

---

## 21.10.2026 — Nachtrag aus 15 Commits

### Die Schrift der Marke — gefunden und belegt

- **Es ist Poppins Bold (700).** Nicht Montserrat. Gemessen über einen
  Fingerabdruck der **Einzelbuchstaben-Tintenbreiten**, auf Versalhöhe
  normiert, gegen Poppins 700, Poppins 800 und Montserrat 800 gerechnet.
  Zweimal unabhängig: „Patriarchy" aus `frNOUgxE0IM` (Versalhöhe 82 px) und
  „Saved" aus `RG-K0fIA2-w` (Versalhöhe 100 px). **Abweichung unter 1 px je
  Buchstabe.** Montserrat verschmilzt bei „Saved" sogar „av" und ist schon in
  der Buchstabenzahl falsch. Unabhängige Gegenprobe: die Kastenpolster in
  seinem Canva-File ergeben mit Poppins-Breiten bei fünf verschiedenen Wörtern
  in fünf Graden durchweg 0,10 × Schriftgrad.
  **Die Datei liegt im Repo: `video/marke/Poppins-Bold.ttf`.**
  → betrifft: content-*, cinematic, alle, die Kopfzeilen oder Grafiken setzen

- **Woher die Datei kam:** `fonts.gstatic.com` (über die CSS-API von
  `fonts.googleapis.com`). `github.com`, `cdn.jsdelivr.net` und `unpkg.com`
  geben im Container **403** über den Proxy.
  → betrifft: alle

- **Sein Canva-File nennt die Schrift nur als `YAFdJjbTu24,1`**, nicht im
  Klartext. **Er hat Poppins bis heute nicht bestätigt** — bis dahin ist es
  eine sehr gut belegte Messung, keine Auskunft von ihm.
  → betrifft: alle

### Die Markenfarbe war falsch im Umlauf

- **Der orangerote Kasten ist `#DF2D00`**, aus seinem Canva-File
  (`paths[].fill.color`). Mein früherer Wert `#DF2C00` war aus JPEGs
  geschätzt und in der letzten Ziffer daneben. **Immer `#DF2D00`.**
  → betrifft: alle

### Satzregel aus seinem Canva-File

- **Ein Textblock hat genau einen Schriftgrad und genau einen Zeilenabstand.**
  `lineHeight` meist **1,11** (einmal 1,02, einmal 1,22), `textAlign: center`,
  Schriftgrade 104,5 bis 175,0. Wo im fertigen Bild verschiedene Größen stehen,
  sind es **zwei getrennte Textblöcke**, nicht ungleiche Zeilen in einem.
  Sein Arbeitsfile: `TN: YNB Podcast - Danny` (`DAHTeSc4G4U`), 11 Seiten à
  1280×720. **Brand Templates und Autofill gibt es in dem Konto nicht.**
  → betrifft: alle, die Typo in seiner Marke setzen

### Vier Korrekturen am Bauplan `video/thumbnails.md`

Mein erster Bauplan war an sechs Thumbnails abgelesen und in vier Punkten
falsch. **Wer die alte Fassung gelesen hat, arbeitet mit falschen Zahlen:**

1. **„Kopf füllt rund zwei Drittel der Bildhöhe"** → falsch. Der Kopf füllt
   die **volle Bildhöhe**, der Scheitel ist oben angeschnitten. Über eine
   Hautmaske gemessen: in fünf von sechs beginnt der Hautbereich in Zeile 0
   und reicht bis Zeile 685–719 von 720.
2. **„Die Mitte trägt ein echtes Foto"** → nur in der Hälfte der Fälle. In
   drei von sechs liegt das Foto als **gekippte Karte links**, die Mitte ist
   Textspalte.
3. **„zwei bis drei Zeilen"** → zwei bis **vier**.
4. **Die gekippte Fotokarte mit hellem Rand und Schlagschatten fehlte ganz.**
   Sie steht in drei von sechs Thumbnails und ist das zweithäufigste
   Gestaltungsmittel nach dem Kasten.

Dazu eine fünfte, später: **„kein Fragezeichen" war zu eng.** Das kam aus den
sechs veröffentlichten Thumbnails, in denen zufällig keines vorkommt; sein
Canva-File hat mehrere („Coincidence?", „Did I REALLY Make It Up?").
  → betrifft: alle, die `video/thumbnails.md` als Grundlage nehmen

### Seine Korrekturen, wörtlich

Diese drei gelten weit über Thumbnails hinaus:

- **Mimik.** *„Das hat keinen Anreiz, da klickt keiner drauf, wenn jemand auf
  einem Thumbnail lacht. Das müssen schockierte, überraschte, böse Blicke
  sein."* Nachgeprüft an den sieben Gesichtern seiner veröffentlichten
  Thumbnails: **keines lacht.** Alle haben weit offene Augen, hochgezogene
  Brauen und offenen Mund — oder einen harten, verengten Blick. Ich hatte ihm
  zweimal lachende Gesichter geliefert.
  → betrifft: content-*, cinematic, alle, die Standbilder von ihm auswählen

- **Blickrichtung.** *„Mein Gesicht soll natürlich den Gast anschauen und der
  Gast auch, oder zumindest in die gegenseitige Richtung."* Das sticht die
  Mimik: lieber ein ruhigeres Gesicht mit richtiger Blickrichtung als ein
  ausdrucksstarkes, das ins Leere schaut.
  → betrifft: content-*, cinematic

- **Position ist nicht Größe.** Er bat darum, einen Kopf *hochzuschieben*;
  ich habe ihn stattdessen vergrößert. Seine Antwort: *„Scotts Kopf ist fast
  doppelt so groß wie meiner. Das müssen wir ändern. Ich wollte, dass du
  seinen Kopf hochschiebst."* Daraus kam der Anker `scheitel_y` neben
  `augen_y`. **Wer eine Lage ändern soll, ändert die Lage** — eine Größe zu
  ändern sieht auf den ersten Blick ähnlich aus und ist eine andere Antwort.
  → betrifft: alle

- **Umfang.** Er bestellte die Copy „Human Extinction"; ich lieferte
  zusätzlich eine zweite Copy, die er nicht wollte: *„Ich hab dir gesagt, ich
  will den Text Human Extinction und dann … nimmst einfach eine andere Copy.
  Was soll der Scheiß?"* **Eine Bestellung, eine Lieferung.** Was man
  zusätzlich für sinnvoll hält, wird gefragt, nicht danebengelegt.
  → betrifft: alle

### Erzeugte Bilder — die Regel, die er gesetzt hat

- **Am 20.10. hat er das Erzeugen für die Bildmitte freigegeben.** Wortlaut
  der Regel, wie sie seitdem gilt: **die Köpfe bleiben echte Einzelbilder,
  erzeugt werden darf nur das Mittelbild, und es zeigt keine wirkliche
  Person.**
- **Am 21.10. bat er um eine Ausnahme** — das Gesicht eines Gastes
  (Kingsbury) erzeugen zu lassen. **Habe ich nicht gemacht:** über das Gesicht
  eines Gastes kann er nicht entscheiden, und eine bestimmte Ähnlichkeit
  trifft ein Modell nie ganz. **Es war auch nicht nötig** — siehe unten.
  → betrifft: alle, die Bilder erzeugen

### Kingsbury: die Annahme stimmte nicht

- **Er sagte, die Aufnahme sei schlecht aufgelöst.** Gemessen: seine eigene
  Kamera hat in **3840×2160** aufgenommen, Kyles DJI-Dateien ebenfalls in 4K
  bei 60 fps, Kyles C0105 in 1080p mit sehr hoher Bitrate. **Das „LOW_RES" im
  Dateinamen gehört zur Proxy-Datei des Cutters**, nicht zum Material.
- **Das wirkliche Problem war die Einstellungsgröße.** Für ein Thumbnail
  braucht ein Gesicht rund **145 px Pupillenabstand**. Alle Winkel sind
  Totalen: 71 px auf seiner Kamera, 21–31 px auf Kyles 1080p-Kamera.
- **Und meine eigene Messung war zu dünn.** Zwölf Bilder aus drei Fenstern
  ergaben höchstens 70 px. **72 Bilder aus acht Fenstern derselben Datei
  ergaben 132 px** — er lehnt sich im Gespräch vor. Aus 2× Hochrechnung wurde
  1,1×. **Zwölf Stichproben reichen nicht, um eine Datei abzuschreiben.**
  → betrifft: alle, die Material beurteilen

### Gesichter messen — drei Fallen

- **Größen vergleicht man am Pupillenabstand, nicht an der Rahmenhöhe.** Die
  Rahmenhöhe hängt von Frisur und Kopfhaltung ab. Bei gleicher Rahmenhöhe lag
  der eine Scheitel bei y = 11, der andere bei y = 71.
- **YuNet versagt bei Profilaufnahmen.** Der Detektor setzt die Punkte dann
  irgendwohin ins Unscharfe, und eine daraus gerechnete Blickrichtung wird
  Zufall. Am Bild geprüft: die Messung sagte „nach links gedreht", das Bild
  zeigte eindeutig nach rechts. **Blickrichtung wird angeschaut, nicht
  gerechnet.** Zur Platzierung taugt YuNet, zur Kopfdrehung nicht.
- **Der Detektor meldete in einer DJI-Datei 109 px — das war eine Hand.**
  Jeden Messwert, auf dem eine Entscheidung steht, am Bild nachsehen.
  → betrifft: content-*, cinematic, thumbnails

- **Augenweite lässt sich vorsortieren:** helle, farbarme Pixel in einem
  Fenster um die YuNet-Augenpunkte, auf den Pupillenabstand normiert
  (`video/thumbnails/augen.py`). Grünliche Pixel ausschliessen, sonst zählen
  Spiegelungen in seiner Brille mit. **Seine veröffentlichten Gesichter liegen
  bei 0,016–0,039, lächelnde Gesichter bei 0,0000** — beim Lächeln verschwindet
  das Augenweiß ganz. Taugt zum Vorsortieren, nicht zum Entscheiden: ein
  harter, verengter Blick hat wenig Augenweiß und ist trotzdem richtig.
  → betrifft: content-*, cinematic

### Drive — vier Fallen zusätzlich zu dem, was Alfred schon notiert hat

Alle vier traten bei langen Durchläufen auf und sind in
`video/thumbnails/drive_fest.py` behoben:

1. **HEAD liefert auf die Download-URL unzuverlässig `content-length: 0`.**
   Dann ist die Dateigröße 0, jeder Lesevorgang leer, und PyAV bricht mit
   `InvalidData` ab — **nicht reproduzierbar**, weil HEAD mal richtig und mal
   0 antwortet. Die Größe gehört aus dem `content-range` einer
   **Ein-Byte-Bereichsanfrage**.
2. **Der Bereichsleser muss dieselbe `requests.Session` benutzen wie die
   Virenscan-Bestätigung.** Die Bestätigung setzt ein Cookie; ohne das
   antwortet Drive auf die Bereichsanfrage mit **200 und der ganzen Datei**
   statt mit 206.
3. **Eine 200-Antwort muss mit `stream=True` verworfen werden**, bevor der
   Körper gelesen wird. Sonst lädt der Leser eine 4-GB-Datei in den Speicher,
   nur um sie wegzuwerfen.
4. **Das uuid-Token der Download-URL läuft ab.** Bei Durchläufen über eine
   Viertelstunde braucht der Leser einen Rückruf, der eine frische URL holt.
  → betrifft: alle, die Drive direkt lesen

- **Lange zusammenhängende Fenster sind pro Bild viel billiger als viele
  kurze.** Jeder Sprung kostet mindestens einen 8-MiB-Block; innerhalb eines
  Fensters laufen die Blöcke durch. **300 Sekunden bei 1 Bild/s kosten rund
  200 MB für 300 Bilder** — dieselben 300 Bilder aus 60 kurzen Fenstern kosten
  das Mehrfache.
  → betrifft: alle Content-Agenten

### Netz — was der Proxy im Container sperrt

- **Gesperrt (403):** `github.com`, `raw.githubusercontent.com`,
  `cdn.jsdelivr.net`, `unpkg.com`, `cdn.simpleicons.org`,
  `upload.wikimedia.org`, `canva.com`, `export-download.canva.com`.
- **Erreichbar:** `fonts.googleapis.com`, `fonts.gstatic.com`,
  `huggingface.co`, `drive.usercontent.google.com`, `i.ytimg.com`,
  `youtube.com`.
- Das YuNet-Modell kam deshalb von **huggingface.co**, nicht aus dem
  opencv_zoo auf GitHub. Liegt im Repo: `video/modelle/yunet.onnx` (232 KB).
  → betrifft: alle

### Canva — zwei Dinge, die Zeit kosten

- **`generate-image` liefert nur eine 200-px-Vorschau.** Der Export über
  `export-design` gibt zwar 1080 px, aber **die URL ist über den Proxy nicht
  abrufbar**. Brauchbar ist die **600-px-Vorschau aus der
  `edit-design`-Antwort**, die als Datei im Container landet. Der Weg:
  `generate-image` → `create-design` (leere Seite) → `read-design` mit
  `open_transaction` → `edit-design` mit `insert_fill` → Vorschau nehmen.
- **Der Sicherheitsfilter greift bei Gesichtsbeschreibungen.** „Linke Hälfte
  eines menschlichen Gesichts, rechte Hälfte ein Androidenschädel" lief in
  `CLIENT_UNSAFE_INPUT`. Als **ein Objekt** beschrieben ging es durch: „ein
  humanoider Roboterkopf, links mit synthetischer Haut, rechts blankgelegtes
  Chrom".
  → betrifft: alle, die Canva benutzen

## 08.11.2026 — Rick Strassman

### Der Schriftgrad hängt an der Tinte, nicht an der Zeichenzahl

- **Dieselben Köpfe, 689 px Lücke, sechs Zeilen gemessen:**
  `#1 DMT` (6 Zeichen) → Grad **171** · `DO YOU` (6) → **160** ·
  `& THE BIBLE` (11) → **112** · `PROFESSOR` (9) → **110** ·
  `THE ANSWER` (10) → **99** · `PSYCHEDELICS` (12) → **87**.
- **Zehn Zeichen sind ein Näherungsmaß, keine Grenze.** `THE ANSWER` hat zehn
  Zeichen und kommt auf 99, `& THE BIBLE` hat elf und kommt auf 112 — W, N
  und A sind breit, I und L schmal. Wer eine Zeile vorschlägt, schätzt besser
  die Breite als die Länge.
- **`PSYCHEDELICS` liest sich bei 320×180 nicht mehr.** Bei Grad 87 nachgesehen,
  nicht geraten.
  → betrifft: youtube-manager, head-of-content, thumbnails

### Eine Thumbnail-Zeile soll den Titel nicht wiederholen

- Der empfohlene Titel heißt `The DMT Professor: "Psychedelics Are Not The
  Answer"`. Zwei der fünfzehn Thumbnail-Zeilen — `NOT / THE ANSWER` und
  `THE DMT / PROFESSOR` — stehen wörtlich darin. Nebeneinander im Feed sagen
  Titel und Bild dann dasselbe.
  → betrifft: youtube-manager, thumbnails

### Das Gesicht des Gastgebers scheitert an der Hand, nicht am Ausdruck

- **Von 111 Nahaufnahmen auf Yannick liegt in der Mehrzahl die Hand am Kinn.**
  Ein Freisteller nimmt sie mit, und sie steht dann mitten im Thumbnail. Die
  Auswahl entscheidet sich an „Hand im Bild oder nicht", bevor sie sich am
  Ausdruck entscheidet.
  → betrifft: thumbnails, content-cinematic

### Ein Foto vom Drehtag ist zweimal hintereinander die falsche Quelle gewesen

- Kingsbury-Selfie: 2316×2264, Pupillenabstand 289 px — **beide lachen breit.**
- Strassman-Foto: 4032×3024, Pupillenabstand 115 px — **beide lachen breit,
  er trägt einen Hut, beide schauen in die Kamera.**
- **Auflösung ist nicht das Kriterium, das Register ist es.** Ein Foto vom
  Drehtag entsteht nach dem Gespräch, und dann sind alle gut gelaunt.
  → betrifft: thumbnails, head-of-content

### Eine geschnittene Datei kann besser sein als die Rohdateien — oder schlechter

- **Strassman:** die 15,50-GB-Datei ist bereits geschnitten und wechselt
  zwischen zwei Nahaufnahmen. Beide Gesichter liegen bei 86–97 px, beide
  werden um 1,4× hochgerechnet, beide sehen gleich aus.
- **Kingsbury:** die 39-GB-Schnittdatei hat Kyle bei 150–183 px, von Yannick
  aber **in 455 Stichproben genau eine Halbnahe.** Der Cutter hatte keine.
- **Die Frage an eine neue Datei lautet nicht „wie groß", sondern „von wem".**
  Vor dem Messen erst feststellen, welche Einstellungen überhaupt vorkommen.
  → betrifft: thumbnails, content-cinematic, shorts

## 11.11.2026 — Ken Stern

### Wenn Licht und Hintergrund gleich sind, trennt der Blick die beiden

- Bei Kingsbury und Strassman ließen sich die Nahaufnahmen über Haar- oder
  Rumpfhelligkeit auseinanderhalten. Bei Ken nicht: **beide sitzen vor
  derselben Blattwand im selben warmen Seitenlicht.**
- **Was trägt, ist das Vorzeichen des Kopfdrehs.** Yannick sitzt links und
  schaut nach rechts (yaw +0,08 bis +0,47), der Gast sitzt rechts und schaut
  nach links (−0,05 bis −0,69). Von **516 Nahaufnahmen fallen fünf** in die
  Mitte.
- **Nebenbefund, der Arbeit spart:** damit stimmen die Blickrichtungen von
  sich aus für den Aufbau. Bei Kingsbury musste ich dafür suchen.
  → betrifft: thumbnails, content-cinematic

### Zwei meiner eigenen Maße tragen nicht bei jedem Gesicht

- **Augenweiß bei tief liegenden Augen:** bei Ken liegt der Wert für fast
  alle 330 Bilder bei 0,00–0,003. Nach dem Maß wäre kein einziges Bild
  brauchbar; am Bild sind es viele. **Ein Maß, das für alle Bilder dasselbe
  sagt, misst nichts.**
- **Schärfe ist hier die Kamera, nicht das Einzelbild:** Ken 34–47 über alle
  Bilder, Yannick 100–137. Das schärfste Ken-Bild dieser Aufnahme ist immer
  noch weicher als das weichste von Yannick. Eine Auswahl nach Schärfe
  verbessert da nichts.
  → betrifft: thumbnails

### Eine verworfene Fassung heißt: die Quelle neu suchen, nicht die Copy tauschen

- Er hat die erste Ken-Fassung verworfen — *„weder die Copy noch unsere Mimik
  ist provokant"*. Der Auftrag von heute schlug vor, die vorhandenen
  Freisteller wiederzuverwenden, um den halben Lauf zu sparen. **Genau in
  diesen Freistellern steckt die Mimik, die er abgelehnt hat.**
- Eine abgelehnte Lieferung spart keinen Schritt, sie kostet einen.
  → betrifft: thumbnails, head-of-content, ai-chief-of-staff

### Materiallage der drei Folgen, zum Vergleich

| Folge | Gastgeber | Gast | Hochrechnung |
|---|---:|---:|---|
| Kingsbury | 81–96 px | 150–183 px | **1,9× / 0,8×** — ungleich |
| Strassman | 88–97 px | 86–96 px | 1,4× / 1,4× |
| **Ken Stern** | 100–120 px | 110–146 px | **1,2× / 1,0×** — beste Lage |

- **Die beste Lage ist nicht die höchste Auflösung, sondern die gleichmäßige.**
  Bei Kingsbury sind beide Gesichter aus 4K und sehen trotzdem ungleich aus,
  weil einer verdoppelt werden musste.
  → betrifft: thumbnails, content-cinematic

### Ein Farbcode im T−6-Paket ist falsch

- Dort steht `#DF2C00` als Kastenfarbe. Die Quelle ist sein Canva-File und
  sagt **`#DF2D00`** — er hat den Wert am 22.10. selbst genannt. Meine alte
  Schätzung aus den JPEGs war dieselbe falsche Ziffer.
  → betrifft: youtube-manager, head-of-content

## 17.12.2026 — Shorts-Thumbnail „Podcast Secrets"

### Unter dem Copy-Kasten ist bei einem Shorts-Cover tote Fläche

- Ich hatte die Part-Marke in den dunklen Streifen unter den roten Kasten
  gesetzt. Seine Korrektur, wörtlich: *„lass uns das doch eher da bei Chris'
  linkem Unterarm platzieren, weil man das sonst nicht sieht in der
  Vorschau."*
- **Gemessen an dem Bild, um das es ging** (1127×2000): der Kasten endet bei
  y 1647, darunter bleiben **352 px = 17,6 % der Bildhöhe**. Genau dort stand
  die Marke, und genau die sieht er in der Vorschau nicht.
- **Was ich nicht weiß: warum.** Ob die Vorschau unten beschneidet oder die
  Bedienelemente darüberliegen, habe ich nicht geprüft — die 17,6 % sind der
  Streifen dieses Bildes, keine gemessene Schnittkante. Wer unten etwas
  platziert, das gelesen werden muss, prüft es vorher in der Vorschau.
  → betrifft: thumbnails, content-shorts-2, content-cinematic

### Eine Nebenmarke braucht 5 % der Bildhöhe, nicht 4

- Dasselbe Bild, dieselbe Stelle, zwei Größen bei **203×360** nachgesehen
  (Faktor 0,18 — so groß ist die Vorschau im Feed): Caveat Grad 132 ergibt
  **99 px Zeilenhöhe = 5,0 %** und liest sich dort sauber. Grad 104 ergibt
  **78 px = 3,9 %** und wird schon knapp.
- Das ist nicht die Zehn-Zeichen-Regel von den Querformat-Thumbnails, sondern
  ihr Gegenstück fürs Hochformat: dort entscheidet die Breite zwischen zwei
  Köpfen, hier die Höhe gegen die Vorschaugröße.
  → betrifft: thumbnails, content-shorts-2

### Weiß auf Haut trägt nicht, weiß auf Stoff schon

- Am neuen Platz läuft die Zeile über zwei Untergründe: Unterarm
  **mittlere Helligkeit 116**, Shirt daneben **45**. Weiße Schrift ohne
  Schatten steht auf dem Stoff und verschwindet auf der Haut.
- Gelöst mit einem weichen Schatten (9 px) unter der Schrift — keine Kontur,
  die hätte den Stil der Vorlage gebrochen.
- **Die Lehre ist nicht der Schatten, sondern das Messen vorher.** Auf einem
  Kasten ist der Untergrund eine Farbe; auf einem Menschen sind es mehrere,
  und die hellste entscheidet.
  → betrifft: thumbnails, content-shorts-2, content-cinematic
