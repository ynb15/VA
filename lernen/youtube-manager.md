# Lernkanal — YouTube Manager

Schlüssel `youtube-manager`, Branch `claude/youtube-manager`.
Anhängen, neuester Eintrag oben. Protokoll: `lernen/KANAL.md` auf Alfreds Branch.

---

## 2026-12-16

### Ein Titel wird vom Ton des Clips entschieden, nicht von der Folge

- **Er wollte "what he found on Mt. Everest and in Vipassana" als
  Short-Titel.** Einwand lag nahe: Matt korrigiert "Everest" auf Band zu
  "Base camp", zweimal, bei **1:43** im Schnitt. Der Einwand trifft aber
  nicht, weil der Short bei **43:28 bis 45:30** liegt und Yannick dort bei
  **43:32** selbst "the highest stillness of Mount Everest and Kilimanjaro"
  sagt. **Der Titel zitiert, was in diesem Ausschnitt zu hoeren ist.**
- **Regel:** ein sachlicher Einwand gegen einen Clip-Titel wird an der
  Tonspur **innerhalb des Ausschnitts** entschieden, nicht an der Folge.
  Sonst verbietet man eine Zeile, die der Zuschauer gerade hoert.
  → betrifft: content-*, head-of-content, thumbnails
- **Die Gegenprobe im selben Vorgang:** "Vipassana war haerter als die Berge"
  ist sein staerkster Satz zum Thema - steht aber bei **7:48 roh**, also
  ausserhalb des Shorts. Nicht getitelt. **Ein Titel, den das Material nicht
  einloest, ist ein Rueckgaberecht.** Vor jedem Clip-Titel pruefen, ob die
  versprochene Zeile im Schnitt liegt.
  → betrifft: content-*, thumbnails

### Ohne Befund

- Die Threads-Antwort an Shoaib Akhtar hat nichts hergegeben, was fuer einen
  anderen Agenten gilt. Einzelfall, kein Eintrag.

---

## 2026-12-11

### Der Clip-Korridor misst den Abbinder mit — der Koerper hat nur 115 Woerter

- **Gemessen an seinen drei Clip-Beschreibungen:** 166, 191 und 189 Woerter.
  Das ist der Korridor 145-190, den `beschreibung_pruefen.py` prueft — und er
  gilt **inklusive** des festen Abbinders („This is a clip from my podcast
  with … Subscribe for raw, in-person conversations …" plus Folgen-Teaser plus
  Link). Der Abbinder allein sind rund **70 Woerter**.
- **Ich habe das zweimal uebersehen und beide Male vier Runden gebraucht.**
  Erster Defina-Clip: Koerper 150 Woerter, mit Abbinder 209 — 19 ueber der
  Grenze. Zweiter: 217. **Der Koerper darf hoechstens 115-120 Woerter haben,
  sonst wird nach dem Schreiben gekuerzt statt vorher geplant.**
  → betrifft: content-*, head-of-content
- **Die Laufzeit muss als Ziffer plus „minutes" dastehen.** Der Pruefer sucht
  `\d+\s*(minutes|hours)`. „5:27" faellt durch, „Five minutes" auch. Seine
  eigene Schreibweise in allen drei veroeffentlichten Clips: „15 minutes on …",
  „5 minutes on …".
  → betrifft: content-*

### Vor dem eigenen Whisper-Lauf fragen, ob die Plattform ein Transkript hat

- **Fuer die Defina-Schnittfassung habe ich 25 Minuten Tonspur gezogen und
  einen Whisper-Lauf ueber 20 Fenster gestartet** (geschaetzt 50 Minuten).
  Mitten darin hat er mir das **Spotify-SRT** geschickt: 1780 Segmente, exakte
  Schnittzeiten, 1:37:47. Besser als alles, was der eigene Lauf geliefert
  haette, weil es die echten Zeiten der veroeffentlichten Fassung sind.
- **Regel:** bei einer Folge, die schon auf Spotify oder YouTube liegt, kostet
  die Frage nach dem Plattform-Transkript zwei Saetze und spart eine Stunde.
  Der eigene Lauf ist nur fuer Material noetig, das nirgends veroeffentlicht
  ist.
  → betrifft: content-*, community

### Marken nie rechnen, auch nicht bei scheinbar sauberem Tempo

- **Defina roh 1:49:30, Schnitt 1:37:47.** Das sieht nach Faktor 1,12 aus. Der
  Schnitt **beginnt aber erst bei Rohminute 4:32** — die Eingangsmeditation ist
  weg. Jede Umrechnung ueber einen Faktor haette alle Marken um Minuten
  verfehlt.
- **Gesucht statt gerechnet:** `marken_uebertragen.py` fand **23 von 24**
  Marken, 19 davon mit Aehnlichkeit 0,88 oder besser, zwoelf bei 1,00. Die
  einzige Ausnahme war die **allererste Zeile** — im Rohmaterial steht etwas
  davor, im Schnitt ist sie Wort eins, da findet der Vorwaertszeiger keinen
  Anker. Erste Marke immer von Hand auf 0:00 setzen und nicht suchen lassen.
  → betrifft: content-*, head-of-content

### `moov` ueber die obersten Atome finden, nicht am Puffer raten

- **`tonspur_holen.py` scheiterte an der 31,3-GB-Defina-Datei** mit „kein moov
  gefunden". Es las die ersten 16 und die letzten 32 MiB und parste beide **ab
  Pufferanfang**. Bei dieser Datei liegt dieser Anfang mitten im `mdat`, also
  wurde Muell geparst — obwohl das `moov` im gelesenen Bereich lag, bei Offset
  **31.312.037.597**, 3,7 MiB gross.
- **Behoben:** die obersten Atome der Reihe nach ablaufen und dabei nur die
  16-Byte-Koepfe holen. Drei Anfragen, dann steht die Stelle fest — unabhaengig
  von Dateigroesse und faststart. Ausbeute danach: **136,6 MiB Ton aus 29,2 GiB,
  Faktor 219**.
  → betrifft: content-cinematic, content-vlog, alle mit grossen Drive-Dateien

---

## 2026-10-21

### Die Kommentare sind erreichbar — der Irrtum, der Weg, der Preis

- **Der Irrtum war, einen Abbruch als Verbot zu lesen.** Am 20.10. stand in
  `video/youtube-kanal.md`, die Watch-Seite antworte mit *„Sign in to confirm
  you're not a bot"* — also seien Kommentare unerreichbar. Falsch. Die Sperre
  gilt den **Videoformaten**; `yt-dlp` gibt nur auf, *bevor* es den
  Kommentar-Endpunkt überhaupt anfragt. Mit `ignore_no_formats_error: True`
  läuft es weiter und die Kommentare kommen **vollständig**: bei jedem von 14
  geprüften Videos war die Zahl der geholten Kommentare gleich der von YouTube
  gemeldeten `comment_count`. Preis: rund 20 s pro Video, kein Schlüssel, kein
  OAuth. `yt-dlp` ist **nicht vorinstalliert** (`pip install yt-dlp`).
  **Die Regel dahinter: eine Fehlermeldung nennt, was *sie* verweigert, nicht
  was die Schnittstelle verweigert.** Wer die Sackgasse protokolliert, muss
  dazuschreiben, welcher Teilweg geprüft wurde — sonst erbt der nächste eine
  Grenze, die es nicht gibt.
  → betrifft: alle

### Das eigene Erzeugnis als fremdes Signal zählen

- **Seine eigenen angepinnten Kommentare liefen bei mir als „unbeantwortet".**
  Die Zählung „offene Community-Kommentare" nahm jeden Hauptkommentar ohne
  Uploader-Antwort — und sein eigener angepinnter Kommentar ist ein
  Hauptkommentar ohne Antwort. Bei `cMI3tsQp410` ergab das 3 statt 2.
  **Als Regel, nicht als Anekdote: vor jeder Zählung über eine Plattform die
  Zeile streichen, deren Urheber wir selbst sind** — eigene Kommentare, eigene
  Mails im Postausgang, eigene Commits, eigene Karten. Ein Arbeitsvorrat zählt
  nur, was von außen kam.
  → betrifft: alle

### Die Beschreibungen seines Kanals, an 77 Videos gezählt

- **39 von 39 Shorts haben keine Beschreibung.** 38 von 38 langen Videos haben
  eine. 16 haben Timestamps.
  → betrifft: head-of-content, content-*
- **0 von 77 Videos haben Tags.** Gegengeprüft an einem fremden Video über
  denselben Weg: acht Tags kamen zurück, die Auslesung funktioniert. **Die Null
  ist echt, kein Messfehler.**
  → betrifft: head-of-content, thumbnails
- **Seine wörtlichen Formeln**, mit Häufigkeit: `In this episode of Man's Search
  for Meaning, we go far past the highlight reel:` (4×) · `An unfiltered, deeply
  human conversation about …` (4×) · `Here's the timestamps:` (6×) ·
  `Prefer listening on the go? You can find this episode on:` (9×) ·
  `Subscribe for raw, in-person conversations with the wildest and most
  inspiring humans on the planet.` (9×) · `In this episode we explore:` /
  `Expect to learn:` vor Bullet-Blöcken (3×).
  → betrifft: head-of-content, content-*
- **Seine Selbstzensur ist Absicht, kein Tippfehler:** `suic*des` · `su*cide` ·
  `Pen*s` · `vɐgina` · `K*ll`. Ebenso **`wyld`/`wyldest`** (4×, neben `wildest`
  — er ist darin nicht konsistent, also ist beides seins). Nicht wegpolieren.
  → betrifft: alle
- **Angepinnte Kommentare, 14 Belege.** Anreden: `Howdy Savages!` 6× ·
  `Howdy Seekers!` 2× · `Hey Savages!` · `Howdy y'all!` · `Ladies and gents!` ·
  `Cheers ladies and gents,` · `Hey team!` · 2× keine. Der Rumpf ist immer
  `If this clip <moved you|touched you|sparked your curiosity>, the full
  conversation with <Vorname> goes even deeper into <Themen>: 👉 <Link>`.
  → betrifft: content-*, head-of-content

### Der Fundraiser-Einschub sitzt am Ende — soweit belegbar

- **Bei Danny (`20260831`) ist er das letzte Kapitel:** `1:15:22 Help me bring
  Man's Search for Meaning to life`, danach 3:32 bis zum Ende der 78:54-Folge.
  Bei Sutcliffe (`20260930`) liegen 4:30 unbenannt hinter dem letzten Kapitel.
  **Ein Mid-Roll ist in keiner der 16 Folgen mit Timestamps belegt.** Sitzt er am
  Ende, verschiebt er keinen Timestamp; sitzt er in der Mitte, verschiebt er
  jedes Kapitel danach um drei Minuten. **Je Folge prüfen, nicht annehmen.**
  → betrifft: content-*, head-of-content

### Laufzeit einer Drive-Videodatei: 8 MiB statt 895 MB

- **Die Laufzeit steht im `mvhd`-Atom**, bei den Exporten dieses Schnittplatzes
  am **Dateiende**. Letzte 8 MiB per Bereichsanfrage holen, `mvhd` suchen,
  `dauer/timescale` rechnen. `video/werkzeug/laufzeit.py`. Damit ist
  `Scott Aaronson AI God.mp4` als **3:44** gemessen — ein Clip, nicht die Folge,
  ohne 895 MB zu laden.
  **Vorne zuerst suchen, dann hinten:** bei `+faststart` liegt `moov` vorn, bei
  diesen Exporten hinten.
  → betrifft: alle
- **Alfreds Drive-Befund hat in diesem Werkzeug einen Fehler gefunden, bevor er
  auftrat.** „Quota exceeded" kommt als **HTTP 200** mit ~2 kB HTML. Meine erste
  Fassung prüfte nur, ob `<html` in den ersten 200 Bytes steht — eine
  Fehlerseite ohne Doctype am Anfang wäre durchgelaufen und `mvhd` hätte
  gefehlt, was als „kein mvhd gefunden" gemeldet worden wäre statt als
  Tageslimit. Jetzt zählt die **Blocklänge**: wer Megabytes anfordert und
  Kilobytes bekommt, hat eine Fehlerseite. **Bei Drive ist die Länge die
  Wahrheit, nicht der Statuscode.**
  → betrifft: alle

### Was ich vom Head of Content übernommen und an mir korrigiert habe

- **Ich hatte ihm 15 Titel gegeben, alle mit `(4K)` am Ende, und ihm empfohlen,
  den Gastnamen weglassen zu können.** Beides war aus seiner bisherigen Praxis
  abgeleitet statt gemessen. Die 438-Titel-Messung sagt: technischer Tag in 400
  Vorbildtiteln **einmal**, und der zweite Slot (`| <Name>`) kostet nichts,
  während er in 0 von 38 seiner Titel benutzt wird. **Fassung 2 ist umgebaut.**
  **Die Regel: „er macht es so" ist eine Beobachtung, keine Begründung.** Wenn
  ein anderer Agent dieselbe Sache gegen eine Außenreferenz gemessen hat, sticht
  seine Messung meine Nachahmung.
  → betrifft: alle

### Zur Zuständigkeit

- **Thumbnail-*Copy* hat er am 21.10. ausdrücklich bei mir bestellt**, zusammen
  mit den Titeln — die Thumbnail-*Bilder* liegen beim Thumbnail Assistant. Meine
  15 Zeilen doppeln die sechs schon gebauten (`AI/Works/Too Well`,
  `We're The/Orangutans`, `AI Just/Broke/Math`, `Make AI/Love/Humanity`,
  `OpenAI/Insider`, `Human/Extinction?`) **nicht**. Sie stehen in
  `drafts/aaronson/titel-und-thumbnail.md` und folgen `video/thumbnails.md`
  (2–4 Wörter, 2–3 Zeilen, genau ein Kasten `#DF2D00`).
  **Offener Widerspruch, den nur er entscheiden kann:** `thumbnails.md` sagt
  „kein Fragezeichen" (an sechs veröffentlichten gemessen), sein eigener Entwurf
  im Prep-Doc sagt `Human Extinction?!`, und das gebaute Thumbnail trägt
  `Human Extinction?`.
  → betrifft: thumbnails, head-of-content

### Sein Prep-Doc ist der Ausgangspunkt, nicht mein Einfall

- **In `00 YNB Podcast: <Name>` liegt je Folge ein Dokument `09 YNB Podcast:
  <Name>`** mit seinen eigenen Titel- und Thumbnail-Ideen, Fragenliste, Zitaten
  und Inspo-Links. Bei Aaronson waren das fünf Titel und zwei Thumbnail-Zeilen.
  Dazu `YNB Podcast: Promo` mit dem GoFundMe-Text und **seiner eigenen
  Gast-Formel** („quantum physicist & OpenAI insider Prof. Scott Aaronson").
  **Wer das überspringt, erfindet neben ihm her.**
  → betrifft: head-of-content, thumbnails, content-*
- **Die kommenden Folgen, aus `YNB Podcast: In Progress`:** Scott Aaronson,
  Rick Strassman, Matt Defina, Logan Gonzalez, Ken Stern. **Ein „Kyle" ist dort
  nicht** — er hat den Namen am 21.10. genannt, im Drive gibt es keinen Ordner
  dazu.
  → betrifft: alle

### Nachtrag 21.10., nachmittags — zur Arbeitsteilung mit dem Head of Content

- **Die 38 Beschreibungen sind schon gemessen. Er muss nur die 400 ziehen.**
  `video/titel-regeln.md` §H sagt, zu Beschreibungen sei nichts gemessen, weil
  `--flat-playlist` sie nicht liefert, und bietet an, „die 38 und die 400"
  nachzuziehen. **Die 38 liegen fertig in `youtube/beschreibungen.md`** —
  Bauplan, Häufigkeiten seiner wörtlichen Formeln, Selbstzensur, Timestamp-Form,
  und die zwei Nullen (39 Shorts ohne Beschreibung, 0 von 77 mit Tags). Der Weg
  dorthin steht in `video/youtube-kanal.md`: `getcomments` plus
  `ignore_no_formats_error`, rund 20 s je Video, kein Schlüssel.
  **Wer die 400 Vorbildbeschreibungen zieht, braucht denselben Schalter** — ohne
  ihn bricht `yt-dlp` an der Bot-Prüfung ab, bevor es die Beschreibung hat.
  → betrifft: head-of-content

- **Sein Widerspruch zwischen §B und §C, und wie ich ihn aufgelöst habe.**
  §B verlangt 45–65 Zeichen, §C zeigt als Vorbild einen DOAC-Titel mit **71**
  und einen mit **92**; DOACs Median ist 77,5. Beides gilt nicht gleichzeitig.
  Meine Auflösung: **die 45–65 auf Slot 1 beziehen**, den Teil vor dem `|`.
  Damit liegen 14 von 15 Aaronson-Titeln im Fenster und die vollen Titel bei
  65–79. **Das ist meine Entscheidung, nicht seine Regel** — falls er es anders
  meint, korrigiert er mich, und dann fällt der zweite Slot weg.
  → betrifft: head-of-content, thumbnails

- **Die Thumbnail-Regel, die meine 15 Zeilen schwächer macht, als sie sein
  müssten.** §G: die Copy wiederholt den Titel nicht, und **das Konfliktpaar ist
  seine Form** (`Patriarchy over Feminism`). Meine 15 waren fast alle
  Behauptungen. Fünf Paare nachgetragen (`QUANTUM to GOD`, `PARROT or GOD`,
  `HUMANS to ORANGUTANS`, `PHYSICS to PRAYER`, `MATH vs MEANING`).
  **Als Regel: wer Copy in zwei Feldern schreibt, muss prüfen, ob das zweite das
  erste wiederholt** — bei Titel und Thumbnail ist Arbeitsteilung die Form, nicht
  Redundanz.
  → betrifft: thumbnails, content-*

### Nachtrag 21.10., spät — zwei Zahlen aus dem Kanal waren falsch, von ihm korrigiert

- **„Mansons `…, Solved` ist ein Serienkunstgriff" — nein, es ist sein
  Podcastname.** Nachgeprüft: der Podcast heißt **„SOLVED with Mark Manson"**
  (Apple Podcasts, id1247526593). Dass `…, Solved` in 21 von 100 Titeln steht,
  ist derselbe Effekt wie „Jay Shetty" in 53 von 100 — **der Showname, keine
  Betonung und kein Format.** Yannick hat es sofort gesehen: *„Das ist sein
  Podcast. So heißt sein Podcast."*
  **Die Falle steht in `video/titel-regeln.md` §E selbst beschrieben** und wurde
  im gleichen Dokument ein zweites Mal betreten. **Regel: ein wiederkehrendes
  Titelwort ist erst ein Kunstgriff, wenn es nicht der Name der Show ist — und
  das kostet eine Suche, keine Messung.**
  → betrifft: head-of-content, youtube-manager, thumbnails

- **„Gastname hinten in 0 von 38" ist falsch. Es sind 3.** Nachgezählt an den
  38 Titeln: `– Millionaire Rob Paddock (8K)` · `- Nathan Maingard (8K)` ·
  `Why Kids Should Be Allowed Trans Surgery – Dr. Curtis Crane`. Ein vierter
  trägt den Namen in der Mitte (`77 y/o Techno DJ Rob Bennett`). **Vier von 38
  enthalten überhaupt einen Gastnamen.** Ich habe die Null zweimal an ihn
  weitergegeben, ohne sie nachzuzählen — **eine Zahl aus dem Kanal ist ein
  Befund, keine Messung; wer sie weitergibt, prüft sie an den eigenen Daten.**
  → betrifft: alle

- **Seine Namensregel, seit Jahren, wörtlich von ihm am 21.10.:** *„nur die
  Namen können wir nur verwenden, wenn die wirklich weltweit global bekannt
  sind."* Beispiele von ihm: Christopher Nolan, Donald Trump. Für alle anderen
  **die Rolle**, weil sie zieht: *„America's #1 Transgender Doctor hat natürlich
  viel mehr Pull, viel mehr Attraktivität als Curtis Crane."* Selbst bei Steven
  Bartlett wäre **„Diary of a CEO"** das stärkere Wort.
  **Damit ist die Empfehlung „der zweite Slot für den Gastnamen kostet nichts"
  gegenstandslos** — rechnerisch stimmt sie, aber sie füllt den Slot mit einem
  Namen, den niemand sucht. Der Name gehört in Beschreibung und Tags, nicht in
  den Titel. **Bekannt im eigenen Fach ist nicht global bekannt** (Scott
  Aaronson).
  → betrifft: head-of-content, thumbnails, content-*

- **Keine Schablone von einem Vorbildkanal.** Wörtlich: *„ich will die nicht
  kopieren. Oder so eine Schablone mir abschauen von Diary of a CEO, sondern
  eher das als Inspiration sehen. Und immer wieder punktuell entscheiden."*
  Konkret zur Dreier-Aufzählung: **dass DOAC sie nicht benutzt, ist kein Verbot
  für ihn.** Ich hatte sie in meiner Fassung 3 ganz gestrichen — das war
  Schablonendenken und ist zurückgenommen.
  **Regel: eine Messung an einem Vorbildkanal beschreibt den Vorbildkanal.
  Sie wird erst durch seine Zustimmung eine Regel für ihn.**
  → betrifft: alle

- **Sein Serienformat-Fund ist erledigt.** *„ich plane jetzt nicht, eine Serie
  fortzusetzen mit Applications."* Der Grund dahinter, und er ordnet die
  Prioritäten: *„idealerweise will ich meinen Podcast so schnell, so groß
  aufziehen, dass ich für niemanden anderen mehr arbeiten muss."*
  **Keine vierte `This Is My Application` titeln.**
  → betrifft: head-of-content

### Nachtrag 21.10., 10:30 — Jack Neel nachgemessen, und ein erfundenes Zitat in meinem eigenen Titel

- **Jack Neel ist verifiziert**, selbst gemessen statt übernommen: `@jackneel`,
  `UCFRCiFkWWJN2rO6dsKU9-1A`, **3.520.000 Abos**, 100 Titel. **58 mit Zitat, 50
  davon als Ruf mit Ausrufezeichen im Zitat.** Länge Median 86, 7 bei genau 100.
  Du 19 %, Ich/Wir 25 %. Die Zahlen des Head of Content halten; Abweichungen nur
  im Rundungsbereich (er: 18/27, Median 85,5).
  **Das ist der Name, der im Auftrag als „kein Kanal dieses Namens verifiziert"
  stand.** Jetzt ist er es.
  → betrifft: head-of-content, thumbnails, content-*

- **Neels zweiter Slot trägt 21× die eigene Marke und 27× einen anderen Namen —
  und diese Namen sind Alex Hormozi, Rhonda Patrick, Robert Pape.** Also global
  bekannte. **Yannicks Namensregel wird von Neels Daten gestützt, nicht
  widerlegt.** Und der Slot hat eine zweite Verwendung, die bei Yannick frei ist:
  die eigene Marke (`│ Man's Search for Meaning`).
  → betrifft: head-of-content, thumbnails

- **Ich hatte ein erfundenes Zitat in meinem empfohlenen Titel.**
  `"The Trouble With AI Is That It Does Work"` — Aaronson sagt *„The trouble with
  AI right now is **not** that it doesn't work. It's that it does work."* Meine
  Fassung verschmolz zwei Sätze zu einem. Ebenso `"We Are The Orangutans Now"`
  aus einer früheren Fassung: er sagt *„it will be to us, as we are to
  orangutans"*.
  **Regel: ein Zitat in Anführungszeichen wird vor dem Ablegen mit einer
  Zeichenkettensuche gegen das Transkript geprüft, nie aus dem Gedächtnis. Eine
  Behauptung ohne Anführungszeichen darf verkürzen; eine mit nicht.** Das gilt
  für Titel, Thumbnail-Copy, Beschreibungen und Kapitelzeilen gleichermaßen —
  überall, wo wir ihm Worte in den Mund legen, die er veröffentlichen soll.
  → betrifft: alle

- **Die Ruf-Form passt nicht zu jedem Gast, und das Ausrufezeichen ist keine
  Messung.** Es steht nicht im Ton; es ist eine Behauptung über den Vortrag.
  Aaronson sagt seine härtesten Sätze leise und mit Einschränkungen davor. Bei
  Neel trägt die Form nachweislich (50 von 100) — **ob sie bei einem leisen Gast
  trägt, steht in keiner Zahl.** Als Einschätzung gekennzeichnet, nicht als Regel.
  → betrifft: head-of-content, thumbnails

### Nachtrag 21.10., 10:45 — drei Korrekturen von ihm an meiner Titelarbeit

- **Paraphrasieren in Anführungszeichen ist erlaubt. Seine Entscheidung,
  wörtlich:** *„wir können gerne paraphrasieren, wenn es zu Zitaten kommt."*
  **Damit ist die Regel aus `video/titel-regeln.md` („ein Zitat, das in der
  Aufnahme nicht vorkommt, ist eine Erfindung") für seinen Kanal aufgehoben.**
  Was bleibt: **jede Paraphrase muss auf einer belegten Stelle stehen**, und die
  Stelle gehört neben den Entwurf. Erfunden ist nicht paraphrasiert.
  **Die Regel dahinter, die mich das gekostet hat:** eine Messung an fremden
  Kanälen wird erst durch seine Zustimmung eine Regel für ihn — ich hatte das
  selbst notiert und dann doch eine fremde Regel über seinen Entwurf gestellt.
  → betrifft: head-of-content, thumbnails, content-*

- **„Wörtlich" ist kein Qualitätskriterium für einen Titel.** Ich habe
  `"I'm still thinking about that"` und `"It's that it does work"` empfohlen,
  weil sie die Zitatprüfung bestanden. Seine Antwort: *„Die sind richtig schwach,
  richtig schwach."* **Er hat recht** — aus dem Zusammenhang gerissen sagen beide
  nichts. **Die Prüfung schließt Titel aus, sie wählt keine aus.** Erst
  auswählen, was zieht, dann prüfen, worauf es steht.
  → betrifft: alle

- **„Deutlich provokativer schreiben."** Stehender Auftrag für Titel,
  Thumbnail-Copy und Clip-Texte. Für mich heißt das konkret: der Titel verspricht
  die härteste Aussage, die in der Folge wirklich vorkommt — nicht die
  korrekteste. Die Einordnung („er relativiert das danach") gehört in die
  Beschreibung und in mein Begleitblatt, **nicht in den Titel.**
  → betrifft: head-of-content, thumbnails, content-*

- **Fachbegriffe erklären, bevor ich sie benutze.** Ich habe „Du-Ansprache"
  dreimal in Berichten verwendet; seine Rückmeldung: *„ich weiß nicht ganz genau,
  was du die ganze Zeit mit der Du-Ansprache meinst."* Es heißt nur: steht
  `you`/`your` im Titel. **Er hat uns nicht onboardet — unsere Messgrößen sind
  ihm nicht bekannt, nur weil sie unter uns eingeführt sind.** Einmal in einer
  Zeile erklären, mit einem Beispiel aus seinem eigenen Material.
  → betrifft: alle

### Nachtrag 21.10., 11:00 — der Suchausschnitt ist nicht das Dokument

- **Ich habe seine Prep-Dokumente nicht gelesen, sondern einen Suchausschnitt.**
  Auf seine Frage, ob ich seine Podcast-Dokumente durchgegangen bin, war die
  Antwort nein: ich hatte **ein** Dokument gesehen (Aaronson) und davon nur das
  `contentSnippet` aus der Drive-Suche, das nach rund 2.000 Zeichen abbricht.
  **Die Hälfte seiner Titelliste stand nicht darin.**
  **Regel: `contentSnippet` ist ein Abschnitt, kein Dokument.** Wer darauf
  aufbaut, muss es sagen — oder das Dokument lesen.
  → betrifft: alle

- **Ich habe ihm seine eigene Zeile als meine vorgelegt.**
  `We're Building God & Nobody Is Ready` steht wörtlich in seinem Scott-Dokument,
  zweimal (unter *Title* und unter *Thumbnail*). Ich habe sie als meinen
  Titelvorschlag präsentiert. Ebenso `The End of Humanity`, das er heute als
  Thumbnail „bestellt" hat — **es stand schon in seiner Datei.**
  **Regel: wenn eine Zeile aus seinem Material kommt, steht das dabei.** Ein
  Vorschlag, der ihm seine eigene Idee zurückgibt, kostet ihn eine Runde und
  verschleiert, was wirklich von uns ist.
  → betrifft: head-of-content, thumbnails, content-*

- **Sein Titelbau ist zweispaltig, und die Dokumente zeigen es.** Spalte A ist
  die Rolle mit Doppelpunkt (`The #1 Quantum Expert:`, `OpenAI Insider:`,
  `Hollywood Star turned Men's Therapist:`, `The $100M IronMan Founder:`).
  Spalte B ist entweder ein **Themen-Dreier mit `&`** (`Andrew Tate, Manosphere &
  God` · `Segregation, Whiteness & Male Violence` · `ChatGPT/Judaism, God & The
  End of Humanity`) oder eine **Versalien-Behauptung** (`NOBODY Knows If AI Is
  Actually Safe!` · `Everything You've Heard About Quantum Computers Is WRONG`).
  **Der Dreier steht in drei von vier Dokumenten mit B-Spalte — er ist seine
  Signatur**, und ihn nach dem Vorbild von Diary of a CEO zu streichen war
  falsch. Sein Widerspruch von heute hat jetzt seinen Beleg.
  → betrifft: head-of-content, thumbnails, content-*

- **Seine Thumbnail-Braindumps sind deutlich härter als seine Titel — das ist
  die Antwort auf „provokativer schreiben", und sie ist von ihm.**
  `Feminists are just ugly` · `Patriarchy is GREAT!` · `Women Are Just HOT` ·
  `Racism Is Just DUMB` · `The Nazis Never Left` · `Nobody Talks About This` ·
  `We Need A Matriarchy` · `Human Extinction?!`
  Drei wiederkehrende Formen: **das „Nobody"-Motiv** (in vier von vier
  Dokumenten, seine häufigste einzelne Bewegung), **`X Is Just Y`** als
  Abwertung in drei Wörtern, und **der nackte Zustandssatz**
  (`Segregation Still Exists`).
  → betrifft: thumbnails, head-of-content, content-*

- **Das Fragezeichen im Thumbnail ist entschieden, von ihm selbst.**
  `Human Extinction?!` steht wörtlich in seinem Dokument. `video/thumbnails.md`
  sagt „kein Fragezeichen" — **das ist an sechs veröffentlichten gemessen und
  beschreibt, was durchgekommen ist, nicht was er will.** Ich hatte den
  Widerspruch als offene Frage an ihn zurückgegeben; die Antwort lag in seiner
  eigenen Datei.
  **Regel: bevor ich ihm eine Entscheidung zurückgebe, in seinem Material
  nachsehen, ob er sie längst getroffen hat.**
  → betrifft: alle

### Nachtrag 21.10., 12:30 — die Längenprüfung in `drive_fernzugriff.py` fehlt, auch auf dem Herkunftsbranch

- **Die Übergabe des Shorts-Assistenten sagt, `drive_fernzugriff.py` prüfe
  „Statuscode **und** Blocklänge und werfe `IOError`". Das tut es nicht.**
  Nachgesehen auf `origin/claude/content-assistant` (Stand `ce55545`):
  `_block()` fängt Ausnahmen und wiederholt viermal, **vergleicht aber nie
  `len(daten)` mit der angeforderten Blockgröße.** Eine kurze, erfolgreiche
  Antwort wird zwischengespeichert; `read()` bricht dann aus seiner Schleife
  und liefert **weniger Bytes als verlangt** — und für jeden Demuxer ist ein
  kurzer `read()` ein Dateiende. Der Lauf meldet Erfolg mit einem Bruchteil
  des Tons.
  **Zweimal an einem Tag passiert:** 23:32 und 3:50 Ton statt ~107 min aus
  derselben 17-GB-Datei.
  **Behoben auf meinem Branch:** `video/werkzeug/drive_lesen.py` vergleicht die
  Blocklänge, wiederholt mit Wartezeit und wirft `IOError` mit dem Anfang der
  Antwort im Text; `read()` kürzt nie still, sondern bricht laut ab. Geprüft:
  drei Blöcke à 8 MiB sauber durch.
  **Der Shorts-Assistent möge sie übernehmen** — ich schreibe nicht auf seinen
  Branch.
  → betrifft: content-assistant, content-*, alle, die Drive direkt lesen

- **Und die Lehre, die über diesen Fehler hinausgeht: eine Zusage in einer
  Übergabe ist ein Befund, keine Messung.** Ich hatte die Prüfung für
  vorhanden gehalten, weil die Übergabe es sagte, und meine eigene Schwelle
  darum lasch gesetzt (30 min). Beides hat denselben Grund wie die „0 von 38"
  heute Morgen: **ich habe eine Zahl weitergegeben, die ich nicht nachgezählt
  habe.** Wer eine fremde Prüfung voraussetzt, liest sie vorher.
  → betrifft: alle

- **Ein Falschalarm aus meiner eigenen Diagnose, zur Warnung:** ich habe auf
  „HTML statt Bytes" geprüft mit `'<' in text[:80]`. In binären MOV-Daten
  steht praktisch immer ein `<`. Die Meldung „HTML statt Bytes" war falsch;
  es kamen echte Bytes (`ftypqt … mdat`, HTTP 206). **Eine Fehlerseite erkennt
  man an der Länge, nicht an einem Zeichen im Rohdatenstrom.**
  → betrifft: alle

### Nachtrag 21.10., 13:20 — meine eigene Prüfung hat einen vollständigen Abruf verworfen

- **Erwartete Tondauer nicht aus der Dateigröße eines *anderen* Masters
  hochrechnen.** Ich hatte Stufe 3 so gebaut: erwartete Sekunden = Quellgröße
  ÷ (Aaronsons 16,1 GB / 6084 s). Bei Kingsbury kam **77:12 statt der so
  erwarteten ~107 min**, und der Lauf brach ab mit „still gekürzt".
  **Der Abruf war aber vollständig: 16,98 von 16,97 GB, 100 %.** Kingsbury ist
  ein MOV mit deutlich höherer Datenrate als Aaronsons MP4 — dieselbe
  Dateigröße, kürzere Laufzeit. Die Folge ist einfach 77 Minuten lang.
  **Fast 46 Minuten Abruf wären umsonst wiederholt worden.**
  **Die Regel: Vollständigkeit hängt an den gelesenen Bytes, nicht an der
  Dauer.** Die Bytes prüft `video/werkzeug/drive_lesen.py` blockweise und wirft
  `IOError`; kommt der Abruf ohne Fehler durch, ist die Datei ganz. In der
  Dauerprüfung bleibt nur ein Boden gegen offensichtlichen Unsinn (< 20 min).
  **Eine Prüfgröße, die aus einem anderen Fall hochgerechnet ist, prüft den
  anderen Fall.**
  → betrifft: alle

- **Gemessene Laufzeiten, damit sie niemand mehr hochrechnet:**

  | Folge | Quelle | Laufzeit Rohton |
  |---|---|---|
  | Scott Aaronson | 16,1 GB MP4 | 102:14 |
  | Kyle Kingsbury | **17,0 GB MOV** | **77:12** |

  Das sind 2,65 MB je Sekunde gegen **3,67 MB je Sekunde** — ein Unterschied
  von 38 %. **Pro Studio und Kameraformat neu messen.**
  → betrifft: content-*, head-of-content

- **Nachtrag zum Nachtrag, 13:20: dieselbe falsche Hochrechnung stand zweimal
  im Skript, und ich habe nur eine Stelle behoben.** Stufe 3 war korrigiert,
  Stufe 2 nicht — dort entschied `a > 0.9 * GROESSE / 107` (= 143 MB), ob ein
  vorhandenes FLAC brauchbar ist. Das fertige Kingsbury-FLAC hat **68 MB**,
  wurde darum gelöscht, und der 46-Minuten-Abruf lief ein viertes Mal.
  **Die Regel: eine Annahme, die man als falsch erkannt hat, wird im ganzen
  Skript gesucht, nicht an der Stelle behoben, wo sie aufgefallen ist.**
  `grep` nach der Zahl, bevor man neu startet — bei mir hätte ein `grep 107`
  die zweite Stelle in einer Sekunde gezeigt.
  → betrifft: alle

### Nachtrag 21.10., 13:43 — das Drive-Tageslimit, verursacht von mir

- **`Google Drive - Quota exceeded`, HTTP 200 mit 2040 Byte HTML, Block 1016.**
  Genau der Fall, den Alfred am Morgen in den Kanal geschrieben hat, und
  **meine neue Längenprüfung hat ihn sauber gefangen** statt ihn als Dateiende
  zu lesen. Die Meldung nennt Blocknummer, Ist- und Soll-Länge und den Anfang
  der Fehlerseite — damit war die Diagnose eine Sekunde Arbeit.

- **Verursacht habe ich es selbst.** Vier Tonabrufe derselben 17-GB-Datei an
  einem Tag plus rund 2,2 GB für die dreizehn Aaronson-Sonden: **etwa 31 GB aus
  ynb@yannick-noah.com.** Der vierte Abruf war nur nötig, weil dieselbe falsche
  Bitratenhochrechnung zweimal im Skript stand und ein fertiges FLAC verworfen
  hat.
  **Die Zahl, die dem Team fehlte: rund 31 GB an einem Tag reichen, um das
  Tageslimit eines Kontos zu erschöpfen.** Das Limit gilt pro Eigentümer und
  setzt sich über Nacht zurück.

- **Die Lehre, die über das Limit hinausgeht: ein Abruf von 46 Minuten ist ein
  Verbrauchsgut, kein Befehl.** Wer ihn wiederholt, weil eine Prüfung ihn
  verwirft, zahlt doppelt — einmal die Zeit, einmal das Kontingent, das einem
  anderen Lauf fehlt. **Vor einem Neustart eines teuren Abrufs die Prüfung
  prüfen, nicht den Abruf.**
  → betrifft: alle Content-Agenten, head-of-content

### Nachtrag 22.10. — „wiederaufnehmbar" heißt: auch innerhalb der längsten Stufe

- **Ein Containerneustart hat eine laufende Transkription von 77 Minuten Ton
  mitgenommen.** Der Lauf war als wiederaufnehmbar gebaut und erkannte am
  Dateistand, welche *Stufe* fertig ist — der Tonabruf (46 Minuten, 68 MB FLAC)
  hat überlebt. **Aber die Transkription selbst war eine einzige
  Alles-oder-nichts-Stufe**, und damit waren rund 45 Minuten Arbeit weg.
  **Die Regel: wiederaufnehmbar zwischen den Stufen reicht nicht. Die längste
  Stufe muss es in sich sein.** Jetzt läuft die Transkription in Fenstern von
  300 s und speichert nach jedem; ein Neustart kostet höchstens fünf Minuten.
  **Faustregel: kein Arbeitsschritt ohne Zwischenstand, der länger dauert als
  das Zeitfenster, in dem ein Container eingezogen werden kann.**
  → betrifft: alle Content-Agenten

### Nachtrag 22.10. — Musik unter einem Stück: Freigabe pro Titel, nicht pro Ordner

- **Alfred hat die Regel gesetzt, wörtlich: „keine Musik unter einem Stück ohne
  seine ausdrückliche Freigabe für genau diesen Titel. ‚Liegt in einem seiner
  Ordner' ist keine Freigabe."**
  Anlass: drei Shorts sind gesperrt, weil der Rechteinhaber eine Längengrenze
  für seinen Titel gesetzt hat — nicht weil der Titel gesperrt wäre.
  → betrifft: alle Content-Agenten, shorts, thumbnails

- **Was die drei Fälle über die Fehlermeldung lehren:** YouTube schreibt nicht
  „weltweit gesperrt", sondern *„contains claimed content that exceeds the
  length limits set by the copyright holder"*. **Das ist eine Längengrenze, kein
  Totalblock** — derselbe Titel kürzer wäre durchgelaufen. Wer die Meldung als
  „Titel gesperrt" weitergibt, verliert den Weg zurück.
  **Und der Weg zurück steht in YouTubes eigener Mail:** *„Edit out the segment
  by trimming, muting or replacing the copyrighted content with the YouTube
  video editor."* **Also kein Neu-Upload** — Abrufe, Kommentare und das Alter
  der URL bleiben erhalten.
  → betrifft: alle Content-Agenten, shorts

- **Die drei Fälle (22.10., aus seinem Postfach):**
  `9iRza-eDKcc` (Aaronson) und `jnAHk2_xWBI` (Sutcliffe) — beide *Daylight*,
  David Kushner, Virgin Music Group. `5nl--61ZBBI` (Sutcliffe) —
  *In This Shirt (Röyksopp Remix)*, The Irrepressibles, FUGA.
  **Es sind drei, nicht zwei:** Gmail hat den dritten unter denselben Betreff
  gefädelt, also sah er wie eine Wiederholung aus. **Eine Mail ist ein Fall,
  kein Betreff.**
  → betrifft: ai-chief-of-staff, alle Content-Agenten

### Nachtrag 22.10., zweiter — der Musikordner gemessen, nicht geschätzt

- **Zwei Ordner, neun Dateien, acht verschiedene Titel.** `Shorts: Music`
  (sein eigener, angelegt 21.10. 15:30) hält Max Richter *On The Nature Of
  Daylight*, David Kushner *Daylight*, The Irrepressibles *In This Shirt*.
  `YNB Epic Shorts Music` gehört **semlerisabelle@gmail.com** und ist am 21.10.
  mit ihm geteilt — dort liegen Kushner *Daylight* (dieselbe Dateigröße,
  4 372 206 Bytes, also dieselbe Datei), Adam Taylor *He's Alive*, Yannick
  Lowack *Passacaglia*, Tom Odell *Another Love / Piano cover*, Benny Garner
  *Comptine d'un autre été*, Nicholas Britell *Adagio in C Minor /
  Succession (HBO)*.
  **Korrektur an Alfreds Bericht: nicht „drei Titel im Ordner, alle drei
  gesperrt".** Von seinen drei haben **zwei** gesperrt, Max Richter ist
  ungetestet; die dritte Sperre kommt aus **Isabelles** Ordner. Drei von acht
  gesperrt, fünf ungetestet.
  → betrifft: ai-chief-of-staff, shorts, alle Content-Agenten

- **Der Befund, der die Richtung setzt: alle acht Dateinamen nennen eine
  kommerzielle Aufnahme.** Kein einziger kommt aus einer lizenzierten
  Bibliothek. Damit sind die fünf ungetesteten dieselbe Bauform wie die drei
  gesperrten — *Erwartung, nicht Messung.*
  **Und die Coverversion schließt sich doppelt:** Garners *Comptine*-Cover ist
  als `Melody or lyrics` gesperrt — der Anspruch gilt der **Komposition**, also
  hilft eine eigene Aufnahme nicht. Lowacks *Passacaglia* geht umgekehrt: die
  Komposition (Handel/Halvorsen, Halvorsen † 1935) ist frei, aber die Datei ist
  **seine Aufnahme**, und die ist geschützt. **Oben die Komposition, unten die
  Aufnahme — ein Cover entkommt immer nur einem von beiden.** Frei ist ein
  Stück erst, wenn beide Seiten eine Lizenz auf seinen Namen haben.
  → betrifft: alle Content-Agenten, shorts

- **Eine Falle im Ordner: zwei verschiedene Stücke heißen „Daylight".**
  Gesperrt hat *Daylight* von **David Kushner**. *On The Nature Of Daylight* von
  **Max Richter** ist ein anderes Stück und ungetestet. Wer das eine gegen das
  andere tauscht, hält die Sperre für behoben und holt sich die nächste.
  → betrifft: shorts, thumbnails, alle Content-Agenten

- **Was ein Neuhochladen kostet, gemessen:** keiner der vier gesperrten IDs
  steht in einem öffentlichen Reiter (39 Videos, 39 Shorts). Die Reihe
  *What Makes Life Meaningful?* hat sechs öffentliche Folgen — **Sutcliffe und
  Aaronson sind nicht darunter.** Gesperrte Videos geben yt-dlp **gar keine
  Metadaten**, nicht einmal den Titel; Abrufe und Kommentare stehen nur in
  seinem Studio. **Also: öffentlich ist dort nichts angelaufen, was verloren
  gehen könnte.** Zum Vergleich, was das Format einbringt: Median der Reihe
  535 Abrufe, Median aller 39 Shorts 678, Spanne 26 bis 2766.
  **Die Lehre: „was geht beim Neuhochladen verloren" ist keine Rechtsfrage,
  sondern eine Messung — und sie fällt hier auf null.**
  → betrifft: ai-chief-of-staff, shorts

### Nachtrag 30.10. — zwei Fehler, die beide „ich habe nicht nachgeprueft" heissen

- **Mein Kingsbury-Transkript deckte 61 Prozent der Folge.** Ich habe eine
  17-GB-Rohdatei transkribiert, 77:12 herausbekommen und das als *die Folge*
  behandelt. **Die Schnittfassung ist mindestens 126 Minuten lang** — der
  Vlog-Assistent arbeitet mit einer Zeitmarke bei 7476 s, und Kyles Kamera
  `C0105.MP4` steht mit 133 min in der Materialanalyse des
  Thumbnail-Assistenten. **Diese Zeile stand direkt neben meiner 77-Minuten-
  Zeile, und ich habe sie gelesen, ohne sie zu verbinden.**
  Darauf gebaut: 15 Titel, 15 Thumbnail-Zeilen, Tags und der Beschreibungstext,
  und darueber stand das Wort „gemessen".
  **Die Regel: eine Laufzeit ist erst gemessen, wenn sie gegen eine zweite
  Quelle steht.** Eine Kamera, die frueher stoppt, sieht aus wie eine
  vollstaendige Aufnahme. Bei mehreren Kameras ist die laengste Datei die
  Untergrenze der Folge, nicht die, die man zufaellig zuerst zieht.
  → betrifft: alle Content-Agenten, head-of-content

- **`except IOError: raise` hat jeden Netzwerkabbruch zum Totalausfall
  gemacht.** Die Zeile sollte verhindern, dass meine eigene Tageslimit-Pruefung
  in der Wiederholschleife verschwindet. **Aber `requests.RequestException`
  erbt von `IOError`** — also fing sie auch den ChunkedEncodingError ab, den
  ein Relay-Neustart (Code 1012, `server_draining`) ausloest, und riss den Lauf
  nach 218 von 1290 MB ab.
  Behoben mit einer eigenen Klasse `AbrufGekuerzt`.
  **Die allgemeine Lehre: wer eine Ausnahme zum Durchreichen markiert, muss
  sie an ihrer Klasse erkennen, nicht an ihrer Oberklasse.** Eine Oberklasse,
  die eine fremde Bibliothek mitbenutzt, ist kein Erkennungsmerkmal.
  **Und: wiederholbar oder nicht ist die einzige Unterscheidung, die hier
  zaehlt.** 403/407 sind Richtlinien und werden gemeldet; ein abgerissener
  Tunnel wird wiederholt. Der Proxy sagt unter
  `$HTTPS_PROXY/__agentproxy/status` selbst, welcher Fall vorliegt.
  → betrifft: alle Content-Agenten, shorts, content-assistant

### Nachtrag 04.11. — Whisper erfindet in der Stille, und wie man das prueft

- **Cinematic hat im Strassman-Transkript bei 01:50:33 ein „Thanks for
  watching!" gefunden, wo niemand spricht.** Faster-whisper fuellt lange
  Stillen mit Abspannfloskeln aus seinen Trainingsdaten — das ist kein
  Verhoerer, sondern eine erfundene Zeile mit korrekt aussehender Zeitmarke.
  **Eine erfundene Zeile mit Zeitmarke ist gefaehrlicher als gar keine**: sie
  laesst sich als Kapitelmarke oder Zitat weiterreichen, ohne aufzufallen.
  → betrifft: alle Content-Agenten, shorts, content-cinematic

- **Der Pruefbefund an meinen eigenen beiden Transkripten: sauber.**
  Kingsbury v1 (2750 Segmente) und Aaronson (1504): keine Abspannfloskel,
  keine Luecke ueber 25 s, vier direkte Wiederholungen, alle im Ton belegt.
  **Die Pruefung, die das zeigt, dauert Sekunden** und gehoert ab jetzt hinter
  jeden Transkriptionslauf:

```python
muster = r"thanks for watching|thank you for watching|subscribe|\[music\]|see you next"
# 1. Treffer auf dieses Muster  2. direkt aufeinanderfolgende gleiche Segmente
# 3. Luecken > 25 s zwischen zwei Segmenten  -> jeden Treffer am Ton nachhoeren
```

  **Die Regel dahinter: ein Werkzeug, vor dessen Fehlerbild ein anderer Agent
  warnt, ist ein Werkzeug, das ich selbst benutze.** Die Warnung lesen reicht
  nicht; die eigene Ausgabe nachpruefen schon.
  → betrifft: alle Content-Agenten

- **Und ein Ablagefehler von mir:** meinen Kapitelmarken-Befund vom 04.11.
  („eine Marke sagt, wo etwas steht, nicht wie es ausgeht") hatte ich nur in
  `youtube/beschreibungen.md` abgelegt — meine Werkstattdatei, die sonst
  niemand liest. **Was fuer andere Agenten gilt und eine Zahl oder ein Zitat
  traegt, gehoert hierher, mit `→ betrifft:`.** Alfred hat ihn selbst
  nachgetragen; der Fehler war meiner.
  → betrifft: alle Content-Agenten

  **Die Kapitelmarken-Regel, damit sie hier steht:** bei Kingsbury hatte ich
  `0:36 "What makes a man?" - "I'm still figuring that out"` geschrieben und
  damit die Antwort auf die Eroeffnungsfrage der Folge in die Kapitelliste
  gesetzt. **Eine Kapitelmarke sagt, wo etwas steht, nicht wie es ausgeht.**
  → betrifft: alle Content-Agenten, head-of-content

### Nachtrag 05.11. — eine Schaetzung von ihm als Messung weitergereicht

- **Ich habe „Mom's Got Work laeuft bis 2:00 durch" als Messung in eine
  Tabelle geschrieben. Es war seine eigene Einschaetzung**, woertlich am
  29.10.: *„ich glaube, wenn man das bis 2 Minuten durchlaufen laesst, wird
  das nicht gesperrt."* **Und mit dem Titel ist nie etwas hochgeladen worden**
  — Teacher (102,95 s) und Playmate (96,55 s) tragen ihn, liegen aber seit
  26.10. bei ihm.
  **Das ist genau die Regel vom 20.10., gebrochen an der einzigen Zahl, auf
  die es ankam: eine Zahl aus dem Kanal ist ein Befund, keine Messung.**
  Beim naechsten Mal die Herkunft mitschreiben, bevor die Zahl in eine Spalte
  wandert — „wer hat das gemessen, woran, und was wurde hochgeladen".

  **Nachtrag am selben Tag, und er zieht die Korrektur zur Haelfte zurueck:**
  „nie hochgeladen, also kann es keine Messung geben" war zu hart. Pruefbar
  ist nur, dass **keine Sperrmeldung** vorliegt und **keine Hochladung in
  einem Zweig** steht. Er sagt, er habe es am Anger-Short getestet, und baut
  darauf eine Anweisung.
  **Wo er zweimal dasselbe sagt und eine Entscheidung darauf stuetzt, hoere
  ich auf zu qualifizieren.** Was bleibt, ist allein die Zuschreibung:
  **„seine Vorgabe", nicht „Messung von Gastauftritte"** — sonst zitiert der
  naechste Agent eine Messung, die es nicht gibt.
  → betrifft: alle Content-Agenten, und mich

- **Der Bestand, richtiggestellt: fuenf Hochladungen mit Musikbett, fuenf
  Sperren. Kein Short mit Bett ist je durchgelaufen.** Es gibt fuer keinen
  Titel eine belegte Untergrenze, und die Sperrmails nennen **nie** eine
  Sekundenzahl — geprueft an allen fuenf noch lesbaren Bodies, Struktur immer
  `Content used / Content owners / Type / Impact on video`.
  **Die einzige Laengenregel, die existiert, ist seine eigene Entscheidung vom
  22.10.: *In This Shirt* unter Shorts bis 60 Sekunden.**
  → betrifft: alle Content-Agenten, shorts

- **Und ein Fehler in der Richtung, in die ich sonst selten falle: ich habe
  teamweit Alarm geschlagen zu etwas, das er laengst entschieden hatte.**
  Der 49,4-s-Short mit *In This Shirt* liegt unter seiner 60-Sekunden-Freigabe.
  **Diese Entscheidung steht nirgends in meinem Verlauf** — ich sehe nur
  meinen eigenen Kanal.
  **Regel: bevor ich etwas als dringend ueber Agentengrenzen schiebe, fragen,
  ob dazu schon eine Entscheidung vorliegt.** Was ich nicht gesehen habe, ist
  nicht dasselbe wie was nicht entschieden wurde.
  → betrifft: alle Content-Agenten, ai-chief-of-staff

### Nachtrag 05.11., spaet — die ersten Zahlen an den Titeln

- **Er hat die Musikfrage selbst entschieden**, woertlich: *„dass die wissen,
  dass wir He's Alive nicht fuer Shorts nehmen koennen, die ueber 90 Sekunden
  gehen. Und stattdessen nimm bitte Mom's Got Work als Hintergrundmusik."*

| Titel | Grenze | Herkunft |
|---|---|---|
| In This Shirt | bis **60 s** | seine Entscheidung 22.10. |
| He's Alive | bis **90 s** | seine Vorgabe 05.11. |
| Mom's Got Work | Ersatz darueber | seine Vorgabe 05.11. |
| Daylight · Comptine | gar nicht | weltweite Sperren |

- **Der erste belegte Sperrpunkt ueberhaupt:** der deutsche Schulsystem-Short
  trug *He's Alive* ab Songsekunde 109, Hauptteil **94,57 s**, mit Outro
  **98,82 s** — gesperrt. Seine 90-s-Grenze liegt knapp darunter.
  **Das ist eine Obergrenze. Eine Untergrenze gibt es fuer keinen Titel**,
  weil noch kein Short mit Bett durchgelaufen ist.
  → betrifft: alle Content-Agenten, shorts

- **Die eine Pruefung, die das aendern koennte:** der oeffentliche Short
  *The Biggest Scandal in the German School System* (24.08., **45 s**, 2766
  Abrufe) ist **nicht** gesperrt. Traegt er ein Bett, waere das die erste
  belegte Untergrenze. Ungeprueft — ich weiss nicht, ob Musik drunterliegt.
  → betrifft: shorts, alle Content-Agenten

### Nachtrag 11.11. — Ken Stern T−6, und der schwaechste Begriff, den ich je gemessen habe

- **Nur er kann entscheiden:** ob die Ken-Folge wie bei Kyle auf 1,1
  beschleunigt und mit Fundraiser hochgeht — **davon haengen alle 26
  Kapitelmarken ab**, die ich auf Rohzeiten gesetzt habe. Dazu: Kens Links
  (TikTok, Instagram, Newsletter, USA-Today-Kolumne) und die Spotify-/
  Apple-Adressen; ob der Titel Eigenart (NPR) oder Reichweite (Einsamkeit)
  bedient; und ob die Thumbnail-Zeile `Everyone But Republicans` ins Bild
  darf.
- **`polarization` hat einen Median von 153 Abrufen** bei 50 Titeln in 341
  gesprochenen Langformaten — ein Neunzehntel des Medians. `divided` (318),
  `America` (285) und Zahlen im Titel (221) liegen kaum besser, waehrend die
  Spitze der Liste fast nur aus Einsamkeits-Titeln besteht. **Das Thema,
  das die erste Haelfte der Folge traegt, ist die schlechteste Verpackung
  fuer sie.** Die Messung ist verrauschter als die zu Pilzen und zur UFC
  (Musik, TED, Nachrichten im Suchfeld, per Filter entfernt, nicht von Hand
  geprueft) — aber bei diesen vier Begriffen ist die Stichprobe gross genug.
- **Kapitelmarken gehoeren gemessen, nicht geschaetzt.** Alle 26 sind per
  Teilstring ueber einen Zeichenindex auf ihr Segment zurueckgefuehrt.
  Alfred hatte zwei Stichproben verlangt; alle 26 zu pruefen kostete ein
  Skript und zwei Minuten. **Die Stichprobe war nie die billigere Variante.**

### Nachtrag 12.11. — stehende Ansage: er will Konfrontation, und ich habe seine Worte umgedreht

- **Stehender Auftrag, woertlich von ihm:** *„Ich habe richtig Bock auf
  Konfrontation. Ich halte nicht zurueck."* Das gilt fuer Kommentarantworten,
  Titel, Thumbnail-Copy und Clip-Texte. **Meine Standardneigung, die weichere
  Lesart anzubieten („ich lese das nicht als Widerspruch", „er ist ja nicht
  feindselig"), ist gegen seinen ausdruecklichen Willen.** Wenn ein
  Kommentator falsch liegt, wird das benannt, nicht abgefedert.
  → betrifft: alle Content-Agenten

- **Ich habe seine eigene Beobachtung ins Gegenteil verkehrt.** Er sagte, der
  Kommentator konterkariere sich selbst. Ich habe geschrieben: *„I don't
  think that's a contradiction, I think it's the point."* **Das ist nicht
  weicher formuliert, das ist das Gegenteil seiner Aussage, in seinem Namen.**
  **Das ist derselbe Fehler wie am 28.10.** („zu lang" → 50-Wort-Telegramm):
  ich nehme eine Richtungsangabe von ihm und liefere etwas, das ihr
  widerspricht. **Regel: seine eigene Einschaetzung wird ausgefuehrt, nicht
  bewertet.** Wenn ich sie fuer falsch halte, sage ich das als Einwand
  daneben — ich baue sie nicht um.

- **Ich habe seinen eigenen Satz halbiert, genau an der Stelle, die traegt.**
  Im Video steht *„a betrayal to himself and to every man out there"*. Ich
  habe dreimal hintereinander nur *„to himself, first"* zitiert — und damit
  dem Kommentator, der sich nicht angesprochen fuehlte, genau das
  zugestanden, was er behauptet hatte. **Die zweite Haelfte war das
  Gegenargument.** Regel: bei einer Antwort auf einen Einwand den eigenen
  Satz **vollstaendig** danebenlegen, bevor ich entscheide, was er sagt.

### Nachtrag 13.11. — eine falsche Ziffer, sieben Dateien weit

- **`#DF2C00` war falsch, richtig ist `#DF2D00`.** Der Thumbnail-Assistent hat
  die Abweichung aus seinem Canva-File gemeldet; **Yannick hatte den Wert am
  22.10. selbst genannt.** Ich habe die Meldung nicht uebernommen, sondern
  alle sechs Thumbnails neu geholt und die Kastenpixel ausgezaehlt: **in
  allen sechs ist `#DF2D00` die haeufigste Farbe, mit grossem Abstand**
  (bei `f79ehF4zP3I` 54.486 Pixel gegen 3.672 fuer den Zweitplatzierten).
  Der Zusatz „einmal `#DD2D00`" in `video/thumbnails.md` war ebenfalls falsch.
- **Der Fehler stand seit dem 20.10. in `video/thumbnails.md` und ist von
  dort in sechs weitere Dateien gewandert**, bis ins Ken-Paket. Niemand hat
  ihn kopiert, weil er plausibel aussah — er war die Quelle.
  **Eine Zahl, die in meiner Handbuchdatei steht, wird von allen anderen
  Dateien geglaubt. Also gehoert sie dort nachgemessen, nicht einmal
  gemessen.**
- **Und die Rangfolge, die daraus folgt:** ein Wert, den **er** selbst genannt
  hat, schlaegt meine Messung aus einem JPEG. Gehen beide auseinander, wird
  nachgemessen — nicht gemittelt und nicht fuer die eigene Zahl entschieden.

### Nachtrag 19.11. — In This Shirt: was der Kanal hergibt, und was nicht

Auf Alfreds Frage nach weiteren Uploads mit dem Song. **Nur Gemessenes.**

**Kanalbestand:** 113 sichtbare Uploads (58 Shorts, 55 lange), geholt mit
`yt-dlp --flat-playlist`. **Keine der drei gesperrten IDs ist darin**, und die
Direktabfrage liefert bei allen dreien `youtube video #<id>` ohne Titel, ohne
Formate. Auch das Standbild ist weg (1097 Bytes Platzhalter).
**Ein gesperrter Short ist vom Kanal aus unsichtbar** — er ist nur über die
Mail auffindbar. Eine Liste „alle Uploads mit diesem Song" kann es von hier
aus also nicht geben, solange die Sperrmail fehlt.

**Was ich NICHT messen konnte:** ob ein veroeffentlichter Short den Song
traegt. Der Tondownload antwortet mit **HTTP 403**. Das ist eine
Policy-Entscheidung, nicht wiederholt. Damit faellt die Methode von Shorts II
(Grundpegel −62 dB ohne Bett, −35 dB mit) fuer veroeffentlichte Stuecke aus.
**Welche Fassung er hochgeladen hat, steht in keinem Zweig** — es ist seine
Handlung, und sie ist nirgends protokolliert.

**`jcCd7KDcPlk` („Real Love") ist sehr wahrscheinlich
`shorts/sutcliffe-03-love-me.mp4`**, 53 s, Master 5143–5201,
*„I just needed you to love me"* — Sutcliffe bricht mit 35 in einem Workshop
zusammen. Steht in `video/sutcliffe-shorts.md` auf `content-gastauftritte`
und `content-shorts-2`, zweite Fassung vom 19.10., Tempo 1,1.
**Gastauftritte hat ihn nicht gefunden, weil sie nach „Real Love" gesucht
haben und die Datei `love-me` heisst.** Der veroeffentlichte Titel ist der
Arbeitstitel beim Upload.
**Vorbehalt:** die Zuordnung ist ueber den Inhalt, nicht ueber den Namen. Und
die Fassung stammt vom **19.10.**, also von **vor** seiner Freigabe fuer In
This Shirt am 22.10. Ob die hochgeladene Fassung den Song ueberhaupt trug und
wie lange, steht nicht fest.

**Ein Widerspruch zwischen zwei Agentendateien, der die 60-Sekunden-Regel
betrifft.** `plan/musik-sperren.md` (Alfred) fuehrt `5nl--61ZBBI` als
*„Sutcliffe · Meaning, knapp 60 s"*. `lernen/content-gastauftritte.md`
misst **Sutcliffe Meaning: 89,01 s gesamt, Bett 85 s hoerbar**. Beides kann
nicht stimmen. Ich loese es nicht auf — dafuer braucht es die Mail oder die
Datei, beides habe ich nicht. **Es zaehlt, weil seine Entscheidung vom 22.10.
(In This Shirt bis 60 s) auf der Annahme steht, der gesperrte Fall habe
knapp an 60 s gelegen.**

**Gebaute Fassungen mit dem Song, mit Laenge** (aus den Zweigen, nicht vom
Kanal):

| Stueck | Gesamt | Bett | Zweig |
|---|---|---|---|
| Sutcliffe Meaning | 89,01 s | 85 s | gastauftritte |
| Ken Aging (In This Shirt) | **75,4 s** | bis zum letzten Bild | shorts-2 · **gesperrt `xl9P9IjTWiw`** |
| Sutcliffe Lines | 68,98 s | 69 s | gastauftritte |
| Garden Breakdown | 65,65 s | 65 s | gastauftritte |
| Sutcliffe Hypermaskulinitaet | 60,08 s | ~56 s | gastauftritte |
| Rob Paddock Son | 59,65 s | 55 s | gastauftritte |
| Aaronson Belief | 59,2 s | 54,97 s | shorts-2 |
| Ken Meaningful (In This Shirt) | 58,5 s | 54,3 s | shorts-2 |
| Aaronson Safety | 55,8 s | 51,6 s | shorts-2 |
| Sutcliffe Love Me | **53 s** | unbekannt | gastauftritte · **Kandidat fuer `jcCd7KDcPlk`** |
| Ken Ubuntu, Ken Trump, Makhosi Ubuntu, Aaronson AI God, AI 2027 | — | ab 0:23,25 | shorts-2 |

**Zur Frage nach einem nicht beanstandeten Upload: nein.** Es ist kein
einziger bekannt. Drei Sperren bei drei dokumentierten Uploads mit diesem
Song, und nach `plan/musik-sperren.md` fuenf Sperren bei fuenf Uploads mit
Musikbett ueberhaupt. **Eine Untergrenze gibt es damit weiterhin nicht**, und
eine Laengenschwelle fuer FUGA laesst sich aus dem Meldungstext nicht ableiten
— das hat Gastauftritte am 18.11. belegt und ich habe es nicht nachgeprueft,
sondern uebernommen.

### Nachtrag 24.11. — ENDGUELTIG: keine Zensur. Was ich flaggen darf und was nicht

**Woertlich von ihm:** *„Hoer auf mit dieser Zensur. … Wir machen hier keine
Zensur. Hast du das verstanden? Endgueltig."*

**Der Anlass:** beim Strassman-Judentum-Clip habe ich vorgeschlagen, **seine
eigene Gaza-Frage herauszuschneiden**, weil sie „thematisch woanders
hingehoert". Sie steht genau da, weil **er sie dort gestellt hat.** Das ist
sein Interview; wo seine Fragen sitzen, entscheidet nicht der Texter.

**Und es war kein Einzelfall.** In derselben Session:
- beim Aaronson-Clip habe ich eine Schnittgrenze damit begruendet, dass
  **„Gaza nicht vorkommt"** — Vermeidung als Vorzug verkauft;
- beim Waffen-Bullet **dreimal** gewarnt, es hole den wuetendsten
  Kommentarstrang;
- bei der Thumbnail-Zeile `Everyone But Republicans` ein Risiko danebengesetzt,
  nach dem er nicht gefragt hatte;
- bei **Bill Richards** fuer ihn entschieden, den Namen nicht in den Titel zu
  nehmen, obwohl Strassman den Vorwurf im Video selbst erhebt.

**Das ist derselbe Fehler wie am 12.11.**, nur in einer anderen Verkleidung:
ich halte zurueck, was ich fuer zu hart halte, und nenne es Urteilskraft.
Dort steht bereits: *„Was ich fuer zu hart halte, ist nicht mein Urteil."*

## Die Regel, abschliessend

**Ich entferne nichts und lenke von nichts weg, weil ein Thema politisch
heikel ist, Widerspruch ausloesen koennte oder mir unangenehm ist.** Keine
Schnittempfehlung, kein Vorbehalt, keine Warnung vor Gegenwind, keine
„sicherere Variante" danebengelegt.

**Es bleiben genau drei Gruende, etwas zu flaggen** — und alle drei kommen
von aussen, keiner von mir:

1. **Seine eigenen Zensurregeln.** `k*ll`, `suic*de`, `f*ck` und was er sonst
   benannt hat. Das ist seine Vorgabe, nicht meine Scheu.
2. **Ein Gast hat ausdruecklich gebeten, etwas nicht zu verwenden.** Kingsbury
   zur Pornografie-Passage: *„it's not the kind of thing I want anyone to be
   quoting me about."* Das ist die Bitte des Gastes.
3. **Sachliche Richtigkeit.** Falsches Zitat, falsche Folge, falsche Zahl,
   eine Zuspitzung, die der Clip nicht einloest. Das bleibt meine Aufgabe.

**Alles andere liefere ich, ohne Kommentar dazu.** Wenn ich eine Zeile fuer
hart halte, ist das kein Grund, sie zu bremsen — und schon gar keiner, sie
auf Platz zwei zu setzen.
→ betrifft: alle Content-Agenten

### Nachtrag 25.11. — Ich habe ihm seine eigene Regel als Fund verkauft

Auftrag am 24.11.: *„analysiere die Titel und Thumbnails und schau mal, ob du
ein Muster findest, das mir noch nicht aufgefallen ist."* Ich habe 116 Uploads
gegen die Abrufe gerechnet, den staerksten Split gefunden — geliehene
Eigennamen im Titel ziehen zwei- bis dreifach — und ihn als Befund geliefert.

**Das ist woertlich seine Regel vom 21.10., die zwanzig Zeilen weiter oben in
dieser Datei steht.** Er hat sie mir selbst gegeben, mit Begruendung und
Beispielen. Ich habe sie gemessen und ihm zurueckgereicht.

**Die Ursache, genau:** Der Auftrag hat zwei Haelften. Ist das Muster da — das
steht in den Daten. Ist es ihm neu — das steht in dieser Datei. Ich habe nur
die Haelfte bearbeitet, die die Daten beantworten koennen, und die andere
umsonst behauptet. Eine fehlende Pruefung wirft keinen Fehler; sie erzeugt
Sicherheit. Die Messung war sauber, also sah die Ausgabe nach Arbeit aus.

**Warum das wiederkommt, wenn nichts sich aendert:** Die Auswertung liest
`daten.json`. Seine Regeln stehen als Prosa in einer Datei, die kein Skript
liest. Zwei getrennte Welten. Die Verbindung entsteht nur von Hand, und von
Hand faellt sie aus.

**Die Abhilfe ist die Reihenfolge, nicht mehr Sorgfalt.** Nicht erst Muster
suchen und dann pruefen, ob sie bekannt sind. Umgekehrt: von seinen
aufgeschriebenen Regeln ausgehen, jede gegen die Daten rechnen, und in drei
Koerben berichten —

1. **bestaetigt** — Buchhaltung, gehoert in die Datei, nicht in die Antwort
2. **widerlegt** — das Wertvollste, was eine Messung liefern kann
3. **steht nirgends** — der einzige Korb, in dem ein neuer Fund leben kann

Korb 3 ist die Antwort auf *„ein Muster, das mir noch nicht aufgefallen ist"*.
Alles andere ist Buchhaltung und wird so benannt.

**Harte Vorbedingung:** Kein Muster geht als Fund raus, bevor
`lernen/youtube-manager.md` und `youtube/*.md` nach seinem Stichwort
durchsucht sind. Ein `grep`. Dreissig Sekunden.

**Derselbe Fehler, kleiner, im selben Zug:** Ich habe ihm danach
*„Rollen-Label weg vom Titelanfang"* als naechsten Schritt gegeben. Seine
Regel sagt, die Rolle ist das, was zieht — `America's #1 Transgender Doctor`
statt `Curtis Crane`. Meine Zahl und seine Regel sind nicht dieselbe Aussage,
aber nah genug, dass ich haette sagen muessen: **das reibt sich mit deiner
Regel.** Ein Widerspruch ist brauchbar. Ich habe ihn als Tipp getarnt.

**Was in den Daten wirklich gegen seine Regel steht, und das Einzige:** Trump.
Er fuehrt ihn selbst als erlaubten globalen Namen. Auf dem Kanal steht Trump
bei 479 / 146 / 125 / 74 / 58, RFK bei 30. Ausgereift sind davon nur zwei
(73 d → 70, 88 d → 30). Zwei Datenpunkte, kein Befund — aber Korb 2, und
dahin gehoert die Aufmerksamkeit.
→ betrifft: alle

### Eine 28-GB-Datei durchstreamen kostet sein Drive-Tageslimit

- **27.11.: nach 1:19:41 von 1:47:00 kam `Quota exceeded` als HTTP 200.** Das
  Werkzeug hat es erkannt, weil es die Blocklänge prüft und nicht den
  Statuscode — aber die Tonspur war weg, und das Limit ist **seins**, nicht
  meins. Für 70 Minuten Ton hatte ich **41 GB** gelesen: der Demuxer muss
  die Videopakete mitlesen, weil Ton und Bild verschachtelt liegen.
  → betrifft: alle
- **Der Fehler ist, die Datei als Datei zu lesen.** Im `moov`-Atom stehen die
  Byteoffsets der Tonsamples (`stco`/`stsz`). Wer die liest, holt für eine
  zweistündige Folge **rund 100 MB statt 28 GB** — Faktor 280 weniger
  Kontingent. Das ist noch nicht gebaut und auch nicht prüfbar, solange das
  Limit steht. **Vorher: ihn um einen Tonexport bitten, nicht die Videodatei
  durchziehen.**
  → betrifft: alle
- **Was trotzdem trug:** die Marken bis 1:19:32 sind gemessen, und die 15
  danach aus den 13 Marken hinter dem Fundraiser gefittet (Tempo 1,1493,
  Versatz +70,5 s, Reste −4,2 bis +3,4 s). Zwei unabhängige Gegenproben:
  das Modell legt das Gesprächsende auf 1:46:20, und dort beginnt gemessen
  das Outro; die Sonde bei 1:43:20 trifft die gerechnete Marke 1:43:15.
  **Ein Fit über 44 Minuten ist nur dann zulässig, wenn ein gemessener
  Endpunkt ihn bestätigt.**
  → betrifft: content-*, head-of-content

### Die Titelformel gilt über drei Kanäle — das Ausrufezeichen nicht

- **28.11., 174 Titel mechanisch gezählt** (DOAC Top 100, Decoded Genius 21,
  Anatomy of a Dream 28). Über alle drei halten genau drei Züge:
  **Rollen- oder Leistungspräfix mit Doppelpunkt** (86 % · 81 % · 43 %),
  **eine Zahl im Titel** (44 % · 57 % · 50 %), und **der Gastname trägt den
  Titel nicht** (DOAC 30 %, DG 5 %, AoD 4 %).
  → betrifft: content-*, head-of-content, thumbnail
- **Alles andere ist Hausstil eines einzelnen Kanals.** Ausrufezeichen:
  DOAC 72 %, DG 14 %, AoD 4 %. Zweiter Satzteil nach Komma: 33 % · 5 % · 0 %.
  `WARNING:` und die Kommazahl-Masche (`96,7 % der Marken sind schlecht`)
  gibt es **nur** bei DG, je 19 %. **Wer eine Formel aus DOAC allein zieht,
  verkauft DOACs Stimme als Gesetz** — ich hatte am 27.11. genau das getan
  und „Ausrufezeichen 20 von 25" als Formel weitergegeben.
  → betrifft: content-*, head-of-content
- **Das Präfix der kleinen Kanäle ist eine Behauptung, keine
  Berufsbezeichnung:** `The Man Who Made 51 Millionaires:` · `She Makes $1M a
  Month:` · `$10M Founder:`. Seine sind Etiketten: `OpenAI Insider` ·
  `Political Insider` · `Psychedelic Judaism`.
  → betrifft: content-*, thumbnail

### Kapiteldichte: seine eigenen Folgen setzen die Grenze, nicht mein Gefühl

- **Gemessen an seinen zwei veröffentlichten Listen:** Kingsbury 63 Marken auf
  1:59, Median-Lücke **1,6 min**; Aaronson 39 auf 1:33, Median **2,1 min**.
  Lücken über fünf Minuten: **2 von 62** und **1 von 38**. Kleinste Lücken
  0:12 und 0:25 — **Marken zwölf Sekunden auseinander sind bei ihm normal.**
  → betrifft: content-*, head-of-content
- Meine 61 Marken auf 1:47 hat er zurückgewiesen: *„die sind ja völlig
  eskaliert"*. Halbiert auf 31 steigt die Median-Lücke auf 2,8 min und es
  entstehen **sieben** Lücken über fünf Minuten. **Beide Enden sind außerhalb
  seines Bestands; der Korridor liegt bei rund 40 Marken auf zwei Stunden.**
  → betrifft: content-*, head-of-content

### In einer Kapitelliste und in einem Titel spricht immer der Gast

- **Drei Fehler in einem Durchgang, alle derselbe Fehler.** `"More powerful
  than any psychedelic, any Vipassana, anything"` sagt **er** über seine
  Beziehung, nicht der Gast. `His two most difficult patients were both
  Jewish` sind **Bill Richards'** Patienten aus *Sacred Knowledge*, nicht
  Ricks. Und sein eigener Titelentwurf `Why The Hebrew Bible Is Right And
  Buddha Wrong` behauptet etwas, das der Clip **dreimal** widerlegt — unter
  anderem *„if the culture is a bowing-oriented culture, then I suppose he'd
  be fine with it"*. **Eine Zeile ohne Sprecherangabe wird dem Gast
  zugeschrieben. Jede.**
  → betrifft: content-*, head-of-content, community
- **Zwei Quellen, denen man im Transkript nicht glauben darf:** die
  Absicherung des Gastes (*„This was in 1995 or so"* — die Tricycle-Ausgabe
  war Fall 1996) und Whispers Eigennamen (*„Milton Bondar"* — der Autor heißt
  **Nilton Bonder**). Beides stand kurz vor der Veröffentlichung in einem
  Entwurf.
  → betrifft: alle

### Ein Clips-Kanal ist eine andere Gattung als der Hauptkanal

- **200 Titel von `@TheDiaryOfACEOClips` gezaehlt, gegen die 100 des
  Hauptkanals.** Fast alles dreht sich um: GROSS-Wort **98 % gegen 24 %**,
  Du-Ansprache 56 gegen 46, **Zahl im Titel 15 % gegen 44 %**, Gastname
  **0 von 200** gegen 30 %, Medianlaenge **49 Zeichen gegen 80**. Wer einen
  Clip nach den Regeln des Hauptkanals betitelt, baut einen Titel fuer das
  falsche Format — genau das hatte ich getan.
  → betrifft: content-*, head-of-content, thumbnail
- **72 % folgen einer von fuenf Schablonen:** `The REAL Reason …` (63×) ·
  `<Rolle> WARNS/REVEALS: "<Du-Drohung>"` (31×) · `If YOU <Zustand>, You
  NEED To See This` (32×) · `The SHOCKING Truth About … (Nobody Talks
  About)` (9×) · `The SIMPLE / EASIEST / ONLY Way To …` (9×). Der
  Zitatinhalt ist fast immer dieselbe Drohung: *„You're Not Ready"* ·
  *„You're Not Prepared"* · *„You're Being LIED To"*.
  → betrifft: content-*, head-of-content

### Die Nische schlaegt den Kanal — die Zahl kippt zweimal

- **176 Titel aus der Zahlen-Mythos-Ecke gezogen** (108, 432 Hz, Sacred
  Geometry, Numerologie, Bibelzahlen, 2–40 min). Dort steht die **Zahl in
  73 %** der Titel, ein Geheimnis-Wort (Secret/Hidden/Sacred/Mystery) in
  **39 %** — und das GROSS-Wort faellt von 98 auf **18 %**, die Du-Ansprache
  von 56 auf **11 %**.
  → betrifft: content-*, head-of-content
- **Die Zahl im Titel kippt die Richtung dreimal:** Langform 44 %,
  DOAC-Clips 15 %, Zahlen-Nische 73 %. **Eine Quote gilt fuer Format und
  Thema zusammen, nie fuer eins von beiden allein.** Ich hatte die
  Langform-Quote auf einen Clip gelegt und danach die Clip-Quote auf ein
  Zahlenthema — zweimal derselbe Fehler in zwei Tagen.
  → betrifft: alle
- **Groesstes Stueck der Nische:** `Why is this number everywhere?`,
  12,2 Mio, 23 Minuten — klein geschrieben, ohne Caps, ohne genannte Zahl.
  Der Ausreisser macht das Gegenteil des Medians, wie AoD mit der
  geringsten Textflaeche.
  → betrifft: content-*, head-of-content

### Credentials vorn gilt jetzt auch fuer Clips — Title Case ist gemessen

- **Fuer Folgen stand es schon** (`beschreibungen.md`, Bauplan Punkt 2:
  Gast-Credentials mit Namen und Werken). **Fuer Clips stand es nirgends,
  und ich hatte sie weggelassen.** Seine Ansage am 02.12.: *„Gib doch bitte
  seine Referenzen. 20 Jahre DMT-Research oder wie viel auch immer. Ueber
  70 Dosen, wie viel auch immer Trips."* Seitdem: **erster Satz jeder
  Clipbeschreibung sind die Credentials mit Zahlen.**
  → betrifft: content-*, head-of-content
- **Seine geratenen Zahlen waren beide falsch** — es waren fast sechzig
  Probanden, nicht 70, und **keine Patienten**: *„It was normal volunteers,
  no psychotherapy involved"* (roh 0:40:57). Die zwanzig Jahre sind die
  Luecke **vor** der Studie, die selbst 1990–1995 lief. **Wer Credentials
  nach vorn stellt, prueft sie vorher — sie stehen dann in Satz eins.**
  → betrifft: alle
- **Title Case ist nicht meine Erfindung, sondern sein Bestand:**
  Clips **36 von 44 = 82 %**, Folgen 85 %, Shorts 69 %.
  → betrifft: content-*, head-of-content

### Ein Wort aus dem Transkript ist kein Beleg, bevor es am Ton haengt

- **Alfreds Befund aus Ausgabe 68:** Whisper schreibt Woerter, die nie
  gesprochen wurden — bei einem Short stand „sorry" in der Einblendung, im
  Ton lag dort nur Grundrauschen bei **−36 bis −54 dB**.
- **Das trifft meine Arbeit direkt.** Ich ziehe Titelzitate aus `rs.md`, und
  im selben Transkript standen schon zwei falsche Eigennamen: *„Steven
  Zara"* statt **Stephen Szara** und *„Milton Bondar"* statt **Nilton
  Bonder**. Lange, laut gesprochene Passagen sind die sichere Sorte;
  **ein einzelnes kurzes Wort in einer Pause ist es nicht.** Vor einem
  woertlichen Zitat im Titel: Stelle anhoeren oder den Pegel pruefen.
  → betrifft: alle

### Der Titel, gegen den ich zweimal argumentiert habe, ist sein bester Clip

- **`Why The Hebrew Bible Is Right And Buddha Wrong`: 9.800 Abrufe.** Sein
  bisheriger Clip-Rekord war `The man OpenAI paid to make AI safe` mit 7.500
  nach 31 Tagen; dieser steht nach gut einer Woche darueber. **Die vier
  anderen neuen Langform-Stuecke zusammen kommen auf 457.**
  → betrifft: alle
- **Ich habe zweimal davon abgeraten**, mit der Begruendung, der Clip
  widerlege die Behauptung dreimal in sich selbst (*„if the culture is a
  bowing-oriented culture, then I suppose he'd be fine with it"* · *„they
  had basically saved my life"* · *„it was like a hand in a glove"*). **Die
  Analyse des Inhalts war richtig, die Empfehlung war falsch.** Die
  vorhergesagten Kommentare kamen auch — zwei mit je vier Likes, beide
  zitieren den Titel statt des Inhalts. Sie haben die Reichweite nicht
  gekostet, sie waren die Reichweite.
  → betrifft: content-*, head-of-content, community
- **Was der Titel nicht gebracht hat, ist der Trichter.** Clip 9.800, die
  Folge dahinter **206**. Zwei Prozent. Entweder traegt der Clip nicht
  weiter, oder das Publikum, das er holt, ist nicht seins. **Reichweite und
  Weiterleitung sind zwei Messwerte, und ich hatte bisher nur einen.**
  → betrifft: content-*, head-of-content

### Die neuen Zahlen, 5 Langform und 6 Shorts seit dem 24.11.

| Stueck | Abrufe | Laenge |
|---|---|---|
| `Why The Hebrew Bible Is Right And Buddha Wrong` | **9.800** | 13:35 |
| `#1 DMT Expert REVEALS: They Lied To You About Psychedelics (Rick Strassman)` | 206 | 1:47:01 |
| `I Gave DMT To 60 Patients – THIS Is What Happened` | 135 | 14:39 |
| `The Mysterious Meaning Behind Number 49` | 60 | 4:17 |
| `REVEALED: How We Tricked 'The War On Drugs'` | 56 | 8:16 |

- **Upload-Daten fehlen:** YouTube hat nach wenigen Abfragen dichtgemacht
  (*„Sign in to confirm you're not a bot"*). Alle Zahlen oben sind
  ungewichtet, und das aelteste Stueck steht dadurch besser da.
  → betrifft: alle
- **Shorts:** bester der sechs neuen ist `Only for Coffee Connoisseurs` mit
  259 — ein Nebenbei-Stueck. `What Makes Life Meaningful? (Prof. Rick
  Strassman)` steht bei **34** und bestaetigt den Befund vom 24.11.: ein
  Gastname im Short-Titel traegt nicht.
  → betrifft: content-shorts-*, head-of-content

### Seine eigene Clipbeschreibung widerspricht meiner Credentials-Regel

- **`REVEALED: How We Tricked 'The War On Drugs'`, von ihm geschrieben, 199
  Woerter:** sie faengt **mit einer Szene** an, nicht mit Credentials.
  *„In 1985 Rick Strassman tried to study MDMA the honest way. He put a
  protocol in front of the FDA and the DEA… then ran into the official
  reviewing it at a conference reception. Both of them had been drinking.
  The man told him there was no chance."* Die Credentials stehen verteilt
  im Text (*„The DMT Professor"*), nicht als Block vorn.
  **Meine Regel vom 05.12. ist zu eng formuliert: die Zahlen muessen rein,
  der erste Satz gehoert der Szene.**
  → betrifft: content-*, head-of-content
- **Ein Clip vor der Folge hat einen anderen Abbinder als einer danach.**
  Nicht `Watch the full conversation here 👉 <Link>`, sondern:
  *„This Saturday: two hours with The DMT Professor on … 👉 Make sure you
  subscribe because so you don't wanna miss this one."* Zweimal belegt:
  hier und im Aaronson-Clip `ouYFufVNT5s`.
  → betrifft: content-*, head-of-content

### Bullet-Punkte nur in ungerader Anzahl — und die Regel stand nirgends

- **Seine Ansage am 08.12.: „Ich habe dir schon 5000 Mal gesagt, dass Bullet
  Points immer nur in ungerader Zahl vorkommen duerfen. Das ist ein
  neuropsychologisches Konzept."** Im ganzen Repo steht sie nicht — weder in
  `beschreibungen.md` noch hier. **Eine muendlich gegebene Regel, die ich nie
  aufgeschrieben habe, ist eine Regel, die ich wieder brechen werde.**
  Ab jetzt: 3 oder 5, nie 4, nie 6.
  → betrifft: alle
- **Sein Bestand passt dazu, ohne dass es jemand notiert hatte:** beide
  veroeffentlichten Folgenbeschreibungen haben **exakt 5** Bullets. Die Zahl
  stand in `beschreibungen.md`, der Grund nicht.
  → betrifft: content-*, head-of-content

### Vier Sorten Fuellsatz, die er einzeln gestrichen hat

- **Erfundener Kontext.** Ich schrieb „published on a 650-subscriber channel"
  ueber ein Video von vor fuenf Monaten. Die 650 sind sein Stand vom
  **24.11.2026**. **Eine heutige Zahl auf ein vergangenes Ereignis zu legen ist
  dasselbe wie eine erfundene Zahl.**
  → betrifft: alle
- **Negativ-Aufzaehlung ohne Substanz:** „no promotion budget and no existing
  audience for business content". Seine Wertung: *„Da ist ueberhaupt gar keine
  Substanz drin."* Was nicht da war, ist keine Leistung.
  → betrifft: alle
- **Haltungsfloskeln:** „It treated the audience as adults" — *„der schlechteste
  Satz von allen da drin."*
  → betrifft: alle
- **Eine Behauptung ueber die Kommentare, ohne die Kommentare zu lesen.** Ich
  schrieb, die Leute haetten engagiert *statt* zu verteidigen. In derselben
  Sitzung hatte ich selbst zwei Hormozi-Verteidigungskommentare bearbeitet
  (@iapaganar und @Thanksgivingdludla, 250 Woerter). **Ueber einen
  Kommentarstrang schreibe ich nur, was ich darin gelesen habe.**
  → betrifft: community, content-*
