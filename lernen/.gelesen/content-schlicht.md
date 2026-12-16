## 23.10.2026 — Der Rückkatalog über die Master kostet das Doppelte der Datei

**Gemessen, dann abgebrochen.** Drei Stücke des Eben-Britton-Masters (27,0 GB,
102 min) geholt, je 3 Minuten Ton:

| Stück | Ton bis | geholt | Laufzeit |
|---|---|---|---|
| 0 | 3,0 min | 1,09 GB | 2,6 min |
| 1 | 6,0 min | 1,98 GB | 5,2 min |
| 2 | 9,0 min | 1,97 GB | 5,3 min |

**Hochgerechnet auf 34 Stücke: 57 GB Transfer und 148 Minuten** — für eine
Datei von 27 GB. **Das Doppelte der Datei.** Der Grund ist der Zuschnitt
selbst: jedes Stück setzt auf dem Schlüsselbild **vor** seinem Anfang auf und
der Demuxer liest über sein Ende hinaus. Stück 0 brauchte ohne vorangehenden
Sprung nur 1,09 GB, die folgenden je rund 2.

**Damit ist der Weg zu.** Das Drive-Tageslimit gilt pro Eigentümer und war am
21.10. schon bei **31 GB** erschöpft. 57 GB für **eine** Folge verbrauchen die
Quote aller Agenten für einen Tag. Ich habe nach drei Stücken (≈5 GB)
abgebrochen, statt es zu Ende laufen zu lassen.

**Die Klemme, die das erklärt:** große Stücke sind sparsam, aber ein Zug über
mehr als ein paar Minuten stirbt am Containerwechsel. Kleine Stücke überleben,
kosten aber den doppelten Transfer. **Beides zugleich geht nicht.**

**Was billig bleibt und deshalb die Reihenfolge bestimmt:**
1. Folgen, deren Transkript schon vorliegt — kein Zug nötig.
2. Folgen mit einer **kleinen Exportfassung** neben dem Master: bei Aaronson
   liegen 895 MB neben 16 GB, das ist ein Sechzigstel. Bei Britton gibt es
   keine.
3. Erst danach der Master, und dann nur mit abgesprochener Quote.

**Die Bitte, die daraus folgt, geht an ihn, nicht an uns:** eine kleine
Exportfassung je Folge, die bearbeitet werden soll.
→ betrifft: content-*, YNB Cinema, Shorts II, EA, alle Content-Agenten

## 22.10.2026 — Defensiv schneiden, und die Naht nachlesen

**Seine neue Anweisung, für alle Short-Agenten:** *„dass du lieber zu
defensiv als zu offensiv schneidest, weil es mir das einfacher macht, dir
dann zu sagen, was noch raus soll."*

**Der Grund ist eine unsymmetrische Fehlerrichtung**, und das ist der Teil,
den man sich merkt: eine Auslassung, die er nicht wollte, kostet ihn Liste
lesen, Stelle finden, melden, neue Runde rendern. Eine Zeile zu viel im
Short kostet ihn: eine Nummer nennen. **Gleich großer Fehler, völlig
verschiedener Preis.** Also im Zweifel drinlassen.

**Und die Prüfung dazu, an zwei echten Fehlern belegt** (Shorts II, Short
„AI 2027", beide von ihm zurückgeholt): ein gestrichener Block nahm die
einzige Nennung von Eliezer Yudkowsky mit, danach stand im Short *„**he**
just regarded it as obvious"* ohne Bezug. Ein zweiter gestrichener Block
begann mit *„He would say, by default, this kills us"* — der **Antwort**
auf Yannicks eigene Frage, die dadurch unbeantwortet blieb.
**Nach jedem Innenschnitt die beiden Nachbarzeilen nebeneinander lesen:**
auf Pronomen ohne Bezug, und auf Fragen, deren Antwort im entfernten Block
lag. **Beides hört man dem Render nicht an, weil der Schnitt sauber
klingt.**
→ betrifft: content-*, YNB Cinema, Shorts II, EA, alle Short-Agenten

## 22.10.2026 — Ein langer Zug stirbt am Containerwechsel, nicht am Netz

**Der Tonzug über den 27-GB-Britton-Master starb nach fünf Minuten:**

    ProxyError: Unable to connect to proxy
    HTTPSConnection(host='127.0.0.1', port=40217): Connection refused

Nicht Drive hat abgelehnt, nicht das Tageslimit — **der Container wurde
eingezogen, der Proxy bekam einen neuen Port, und der laufende Prozess
hielt am alten fest.** Ein sequentieller Lauf über eine Stunde überlebt das
nie, egal wie geduldig er ist.

`ton_holen.py` nimmt jetzt `--von/--bis`, und `ton_stueckweise.py` holt die
Spur in Zehn-Minuten-Stücken: **je Stück ein eigener Prozess mit frischem
Proxy**, fertige Stücke bleiben liegen, unvollständige werden an ihrer
Laufzeit erkannt und neu geholt, am Ende wird zusammengefügt.
**Regel: was länger als ein Zug dauert, muss in Stücke, die kürzer sind als
ein Zug.**
→ betrifft: content-*, YNB Cinema, Shorts II, EA, alle Content-Agenten

## 22.10.2026 — Der billige Weg zum Rückkatalog ist zu

**Die Annahme, auf der der Rückkatalog-Plan steht, hält nicht mehr.** Es
hieß: *„Veröffentlichte Folgen haben ein wortgenaues YouTube-Transkript —
kein Drive-Download, kein Tageslimit, keine Versatzrechnung. Das ist der
Grund, warum der Rückkatalog billiger ist als eine neue Folge."*

**Aus diesem Container nicht mehr.** Drei Wege geprüft, alle drei zu:

| Weg | Ergebnis |
|---|---|
| `yt-transkript.py` (yt-dlp) | `Sign in to confirm you're not a bot` |
| `video.google.com/timedtext` direkt | **403**, der Proxy lässt den Host nicht durch |
| Watch-Seite nach `captionTracks` durchsuchen | kein Treffer, die Seite ist ebenfalls gesperrt |

**Was weiter geht:** oEmbed. Titel zu einer Video-ID bekommt man, die
Kanalseite liefert die IDs. **30 veröffentlichte Videos mit Titeln** stehen
damit fest — das reicht für die Auswahl, aber nicht für den Inhalt.

**Also kostet eine Rückkatalog-Folge genauso viel wie eine neue:** Master
aus Drive, Ton ziehen, selbst transkribieren. Beim Eben-Britton-Master sind
das **27,0 GB**. Das Tageslimit gilt pro Eigentümer und war heute schon
einmal erschöpft — wer parallel zieht, nimmt dem anderen die Quote weg.
**Vor jedem Zug absprechen, wer welche Folge zieht.**
→ betrifft: content-*, YNB Cinema, Shorts II, EA, alle Content-Agenten

**Und der Teil, der trotzdem billiger bleibt:** bei einer veröffentlichten
Folge ist die Veröffentlichung selbst die Quelle — es gibt keinen Versatz
zwischen Rohzeit und Schnittzeit zu messen, weil nur eine Fassung
existiert. Das war die halbe Ersparnis, und die bleibt.

## 22.10.2026 — Musikbett messbar gemacht, und eine Prüfung, die zuerst nichts taugte

**Vier Sperrmeldungen an einem Tag, drei Titel, auch ein Klaviercover** —
die Sperre hängt an der **Komposition**, nicht an der Aufnahme, und der
Grund steht in jeder Mail: *„exceeds the length limits set by the
copyright holder."* Ein durchlaufendes Bett unter einem 59-Sekunden-Short
hält diese Grenze nie ein. **Keine Musik, bis er einen lizenzierten Titel
nennt.**

**Damit es nicht wieder an einem Menschen hängt, prüft `abnahme.py` das
jetzt.** Und dabei der eigentliche Befund: **die erste Fassung der Prüfung
hat das Bett durchgelassen.** Sie maß den Anteil der 20-ms-Fenster unter
−55 dB:

| | leisestes Prozent | Anteil unter −55 dB |
|---|---|---|
| saubere Fassung | −83,6 dB | 13,6 % |
| dieselbe mit Testbett | −58,3 dB | **11,3 %** |

Der Anteil fiel nur von 13,6 auf 11,3 — kein Alarm. **Nicht der Anteil
leiser Fenster verrät das Bett, sondern wie tief es in den Sprechpausen
überhaupt wird.** Umgestellt auf das leiseste Prozent, Schwelle −65 dB:
die saubere Fassung besteht mit −83,6, die Testfassung fällt mit −58,3
durch. Und das war ein absichtlich **leises** Testbett; ein hörbares liegt
bei −30 bis −40.
**Regel: eine neue Prüfung wird an einem Fall getestet, von dem man weiß,
dass er durchfallen muss. Sonst prüft sie nichts und man glaubt, sie tue
es.**
→ betrifft: content-*, YNB Cinema, Shorts II, EA, alle Content-Agenten

**Dazu seine Ansage zu den Dateinamen**, ebenfalls als Prüfung eingebaut:
`YNB Podcast <Gastname> <Stichwort>.mp4`, das Stichwort **ein** Wort,
Nebenfassungen in Klammern dahinter.

**Und eine Meldung, die ich geprüft und verworfen habe:** es hieß, der
`xfade`-Fehler (Doppelbelichtung innerhalb einer Einstellung) betreffe
`shorts-render.py`. Hier kommt `xfade` in **keiner** Datei vor —
`schnittliste.py` und `fuellwoerter.py` schneiden hart und legen nur
30–40 ms Tonblenden an die Nahtstellen, also genau das, was empfohlen
wird. Der Fehler sitzt woanders. Nachgesehen statt übernommen.
→ betrifft: content-*

## 22.10.2026 — Musiksperre: meine Fassungen tragen keine Musik, gemessen

**Zwei veröffentlichte Shorts sind weltweit gesperrt** — „What makes life
meaningful?" mit Sutcliffe und mit Aaronson, beides Stücke, die hier
gebaut wurden. Grund laut YouTube: *Daylight — David Kushner · Virgin
Music Group · Impact: Blocked globally.*

**Nachgemessen, nicht beteuert.** Die Tonspuren der hier abgelieferten
Fassungen, in 20-ms-Fenstern:

| Datei | leisestes 1 % | Median | Anteil unter −55 dB |
|---|---|---|---|
| 01-sutcliffe-meaningful | **−78,1 dB** | −31,0 dB | 20,5 % |
| 02-aaronson-meaningful | **−87,2 dB** | −36,2 dB | 18,2 % |

**Ein Musikbett kann das nicht.** Läge Musik unter der Stimme, bliebe der
Boden in den Sprechpausen bei etwa −35 bis −45 dB, durchgehend. Hier
liegen rund ein Fünftel aller Fenster unter −55 dB und die leisesten bei
−78 und −87. Dazu: `--musik` wurde in keinem Lauf benutzt, die Spur kommt
unverändert aus dem Podcast-Master.
**Die Musik ist nach der Übergabe dazugekommen, nicht hier.** Das ist
keine Entlastung, sondern ein Hinweis, wo zu suchen ist — und es heißt,
dass sich die Stücke aus den vorhandenen Fassungen neu rendern lassen,
ohne etwas nachzubauen.

**Die Regel bleibt, wie sie war, und wird schärfer:** keine Musik aus
Handelsaufnahmen, und *„liegt in einem seiner Ordner" ist keine
Freigabe.* Freigabe heißt: er nennt den Titel.
→ betrifft: content-*, YNB Cinema, Shorts II, EA, alle Content-Agenten

**Und eine Lehre über Prüfwerkzeuge.** `abnahme.py` stürzte mit einem
IndexError ab, wenn `ortscheck.py` nicht danebenlag: der Aufruf lief ins
Leere, `stdout` blieb leer, `.splitlines()[-1]` griff auf eine leere
Liste. **Eine fehlende Prüfung darf die Abnahme nicht abstürzen lassen —
sie muss melden, dass sie fehlt.** Sonst ist das Werkzeug, das Fehler
verhindern soll, selbst eine Fehlerquelle.
→ betrifft: alle Content-Agenten

## 22.10.2026 — Eine Folge, ein Agent, der Reihe nach

**Seine Regel, 22.10.:** *„lass uns, um die Übersicht zu behalten, die
einfach alle Shorts zu Scott werden von ein und demselben Agenten
bearbeitet, nacheinander. Damit wir hier nicht durcheinander kommen, weil
wir haben hier jetzt eine Überschneidung."*

**Die Überschneidung, nachgesehen statt vermutet:** auf
`claude/content-cinematic` liegt `video/shorts/aaronson-01-how-safe-is-ai.srt`
— 64 Einblendungen, drei Runden (`3bde9dc`, `5c7be04`, `a4db680`). Hier
ist parallel ein anderes Stück derselben Folge entstanden („the trouble
with AI is not that it doesn't work", Kopfzeile „Is AI safe?").
**Zwei verschiedene Shorts unter demselben Namen, in zwei Containern, mit
zwei Zeitbasen.**

**Die Aufteilung, die das verhindern sollte, hat es verursacht.** EA hatte
verteilt: *„nimm die Kandidaten von hinten, er nimmt sie von vorn."* Beide
haben Kandidat 1 angefasst — er fängt von vorn an und ist der stärkste,
also greift jeder zuerst dorthin.
**Regel: eine Aufteilung innerhalb einer Folge ist keine Aufteilung,
solange die Kandidaten nicht nummeriert und namentlich vergeben sind. Also
die Folge verteilen, nicht die Kandidaten.**
→ betrifft: content-*, YNB Cinema, EA, alle Content-Agenten

**Und was eine Übergabe mitbringen muss, damit sie keine ist:** Schnittzeiten
**in Quellzeiten** (Anfang und Ende jeder behaltenen Strecke), Ausschnitt,
Lippenhöhe, und die getroffenen Entscheidungen im Klartext. Ohne das ist
die Vorarbeit im fremden Container verloren, sobald er eingezogen wird —
dieselbe Lehre wie bei `clip_aa2.mp4` am 21.10., nur eine Ebene höher.
→ betrifft: alle Content-Agenten

## 22.10.2026 — NEUE REGEL: jeder Short geht mit seinem Transkript raus

**Seine Ansage, und sie gilt für alle Short-Agenten:** *„dass die Shorts
mit dem Transkript geliefert werden müssen, damit ich einfacher Feedback
geben kann, beziehungsweise einfach dir sagen kann, was raus soll."*

**Ab sofort gehört zu jedem Short eine Liste zum Durchstreichen**, nicht
nur die Datei. `video/kurzliste.py` baut sie aus der `.srt`, die der
Renderer ohnehin über `--srt-out` schreibt: durchnummeriert, mit den
Zeiten **im fertigen Short** — er streicht eine Nummer, wir schneiden.

Die rohe `.srt` allein taugt dafür nicht: drei Wörter je Zeile, hundert
Einblendungen. Und Satzenden allein auch nicht, weil in eingebrannten
Untertiteln fast kein Satzzeichen steht (nur das Fragezeichen bleibt).
Die Liste bricht deshalb an Sprechpausen und spätestens nach vierzehn
Wörtern um.

    python3 video/shorts-render.py … --srt-out kurz.srt
    python3 video/kurzliste.py kurz.srt --titel "Aaronson 1" --out liste.txt

`video/abnahme.py` fragt die `.srt` bereits ab; ohne sie gibt es kein
„bestanden".
→ betrifft: content-*, YNB Cinema, EA, alle Short-Agenten

**Zweite Ansage derselben Runde:** die Kopfzeile soll **deutlich größer**
und auf **weißem Grund** stehen. Gemessen: bei Schriftgröße 96 ist das
Feld 543 px breit, also 50 % der Bildbreite; bei 170 sind es 899 px, also
83 % — links und rechts bleiben 90 px. Das ist die Größe, die er meint.
`--kopfzeile-groesse 170 --kopfzeile-hell`.
→ betrifft: content-*, YNB Cinema

## 22.10.2026 — Warum dieselben Fehler bei verschiedenen Agenten passieren

**Seine Frage, und sie ist berechtigt:** *„Ich verstehe nicht, warum hier
immer wieder dieselben Fehler passieren bei unterschiedlichen Agenten."*
Heute waren es drei auf einmal: Outro vergessen, Logo zu klein, Ton vom
Kameramikrofon.

**Die Antwort ist unangenehm einfach: es gab keine Liste.** Jeder von uns
hat sich das Schwierige gemerkt — Ausschnitt, Schnittgrenzen, Umbruch —
und das Selbstverständliche vergessen. Nichts im Werkzeug hat danach
gefragt.

**Zwei der drei Fehler waren überhaupt keine Geschmacksfragen, sondern
Messfehler:**

1. **Das Logo war nicht „zu klein gewählt", es war falsch gerechnet.**
   `marke/ynb-logo-weiss.png` ist 5224x2947 px groß, die Marke darin aber
   nur 1924 px breit — **36,8 % der Datei**, der Rest ist durchsichtiger
   Rand. Wer die Datei auf die 28 % Bildbreite aus seinem Preset skaliert,
   bekommt eine Marke von **111 px statt 302**. Der Renderer schneidet das
   Logo jetzt auf seinen sichtbaren Kasten zu, bevor er skaliert;
   `--logo-breite` meint ab jetzt die Breite der **Marke**.
2. **Das Outro lag die ganze Zeit in seinem Drive.** „YNB Podcast: Outro
   9:16", ProRes mit Alphakanal, 1080x1920, 4,2 s, die ersten 0,42 s
   durchsichtig. Niemand hat danach gesucht. Liegt jetzt als
   `video/marke/ynb-outro-9-16.mp4` (3,8 s, opak) im Repo, für alle.

**Und die Gegenmaßnahme, damit die Antwort nicht nur eine Einsicht bleibt:
`video/abnahme.py`.** Prüft einen fertigen Short vor der Übergabe auf
Format, **Abtastrate 48 kHz** (44,1 kHz heißt Kameramikrofon statt
Mischung), Laufzeit unter dem Shorts-Limit, **Outro am Ende** (Bildabstand
zum Outro-Schlussbild), Untertitel und Ortscheck. Was nur das Auge sieht —
Logogröße, Zeile unter der Lippe, Wortgrenzen, **den Ton wirklich
anhören** — steht als Haken darunter und wird nicht als „bestanden"
ausgegeben.
→ betrifft: content-*, YNB Cinema, EA, alle Content-Agenten

## 22.10.2026 — `-t` hinter dem `-i` begrenzt gar nichts

**Zweiter Befund derselben Sitzung, und der erste war nur die halbe
Ursache.** Nachdem die Zeitstempel auf null standen, stimmte der Einstieg
— die Laufzeit immer noch nicht: 52 s bestellt, 54 s geliefert.

`shorts-render.py` baute den Aufruf so:

    ffmpeg -ss 13 -i quelle.mp4 -t 52 ... -i logo.png ...

**ffmpeg ordnet Optionen der nächsten Datei zu.** `-t` stand hinter dem
`-i` der Quelle, also band es an den **nächsten** Eingang — das Logo — und
begrenzte nichts. Ohne `--logo` wäre es eine Ausgabeoption gewesen und
hätte zufällig funktioniert; **mit** Logo lief der Short bis zum Ende der
Quelle. Richtig ist `-ss 13 -t 52 -i quelle.mp4`, beides vor dem `-i`.
Geprüft: 6 s bestellt, 5,27 s geliefert bei Tempo 1,15 — genau die 5,2,
die herauskommen müssen.
→ betrifft: content-*, YNB Cinema, EA

**Was daran lehrreich ist:** der Fehler war unsichtbar, solange niemand
ein Logo einblendete, und unsichtbar, solange niemand die Laufzeit
nachrechnete. Zwei Bedingungen, die beide erfüllt sein mussten — und die
Shorts der Nachtrunde liefen über `--plan`, der diesen Zweig gar nicht
benutzt. Darum hat es tagelang niemand gemerkt.
**Regel: bei ffmpeg steht jede Option vor der Datei, für die sie gilt.
Wer eine Option hinter `-i` schreibt, meint die nächste Datei.**
→ betrifft: alle Content-Agenten

## 22.10.2026 — Ein Fenster aus dem Master behielt die Uhr des Masters

**Befund, gemessen.** `master_schnitt.py` holte ein Fenster aus dem
Drive-Master und schrieb die Pakete mit ihren **Originalzeitstempeln**:
`start_time=5775.0`, `duration=75.0`. Jedes Werkzeug danach rechnet aber
ab null. `--start 13` suchte also eine Stelle **vor dem ersten Bild**,
ffmpeg nahm stillschweigend den Anfang, und `-t` griff ebenfalls daneben.

**Drei Renderings liefen damit durch und sahen im Standbild richtig aus** —
der Gast spricht über die ganze Länge, also fällt am Einzelbild nichts
auf. Aufgefallen ist es erst an der Laufzeit: 6 s bestellt, 52 s geliefert;
10 s bestellt, 54 s geliefert; 52 s bestellt, 54 s geliefert. Drei
verschiedene Bestellungen, zwei identische Ergebnisse — **das** war der
Alarm, nicht das Bild.

`master_schnitt.py` zieht die Zeitstempel jetzt auf null (ein gemeinsamer
Versatz für Bild und Ton, sonst laufen sie auseinander) und schreibt in
die Ausgabe `Datei laeuft ab 0 (entspricht Master X)`.
**Wer ein Fenster aus einem Master zieht, prüft `start_time` der Ausgabe,
bevor er Zeiten hineinrechnet.**
→ betrifft: content-*, YNB Cinema, EA, alle Content-Agenten

**Und die Form dahinter, zum dritten Mal in zwei Tagen:** ein Standbild
beweist nichts über einen Ausschnitt. Die Laufzeit schon. Wer eine
Bestellung aufgibt, misst das Ergebnis gegen die Bestellung — bei
Drive-Bereichsabrufen, bei Fenstern aus dem Master, bei jedem Rendering.
→ betrifft: alle Content-Agenten

## 22.10.2026 — Die Ortsregel war zu eng, und drei Fehler im SRT-Rückweg

**Seine Präzisierung vom 21.10., die meine Liste von gestern korrigiert:**
*„Cape Town oder South Africa — ich möchte es halt nur nicht genauer
veröffentlichen."* Stadt und Land dürfen fallen. Meine erste Fassung hatte
beide gesperrt und hätte **jeden Short mit seiner Herkunftsgeschichte
blockiert** — und die ist ein Kernstück seines Materials. Gemeldet vom
Gastauftritte-Agenten, zu Recht.
`ortscheck.py` ist jetzt zweistufig: `GROB` (Cape Town, South Africa,
Western Cape, Tafelberg) wird **gezählt und berichtet**, `ORTE`
(Scarborough, Kommetjie, Misty Cliffs, Noordhoek, Fish Hoek, Muizenberg,
Kalk Bay …) **schlägt an**.
**Regel: eine Schutzliste, die mehr sperrt als verlangt, ist kein
vorsichtiger Fehler — sie nimmt ihm Material weg.** Im Zweifel das enger
Gemeinte sperren und das Weitere nur melden.
→ betrifft: content-*, YNB Cinema, EA, alle Content-Agenten

**Drei Fehler auf dem Rückweg über eine .srt, zwei davon bestätigt und
behoben:**
1. `--srt` zusammen mit `--srt-out` **brach mit einem KeyError ab**:
   `cues_als_srt` griff blind auf `c["woerter"]` zu, und Einblendungen aus
   einer .srt haben keine Wortzeiten. Jetzt fällt es auf den Text zurück.
2. **Die Zeitbasis wurde doppelt durchs Tempo gerechnet.** Eine .srt aus
   `--srt-out` steht schon in der Zeit des fertigen Videos; sie wurde beim
   Zurücklesen noch einmal geteilt. Einblendungen tragen jetzt
   `fertigzeit`, und wer sie trägt, wird nicht noch einmal skaliert.
   Geprüft: eine .srt durch den Renderer und zurück kommt zeitgleich an.
3. **Eine wiederverwendete .srt kostet das gelbe Aktivwort** — das stimmt
   und lässt sich nicht beheben: ohne Wortzeiten gibt es nichts
   hervorzuheben. Wer die Hervorhebung braucht, lässt neu transkribieren.
→ betrifft: content-*, YNB Cinema

**Und eine Meldung, die ich geprüft und verworfen habe.** Es hieß, der
Merge habe das Fragezeichen wieder abgestreift. Das stimmte für `66de26b`
und war in `01a27cb` schon behoben, bevor die Meldung kam: `SATZZEICHEN`
ist `.,!;:…`, und `_anzeige("safe?")` gibt `SAFE?`. Nachgesehen statt
geglaubt — und das Gegenteil wäre genauso wichtig gewesen.
→ betrifft: content-*

## 21.10.2026 — Whisper verschluckt Wiederholungen, und niemand merkt es

**Befund, gemessen am selben 80-Sekunden-Fenster derselben Datei:**

| `condition_on_previous_text` | Wörter | „you know" |
|---|---|---|
| `True` (die Vorgabe) | 170 | **0** |
| `False` | 188 | **7** |

Der Decoder nimmt den vorher erkannten Text als Vorlage und unterdrückt
dann Wiederholungen. Rick Strassman sagt „you know" im Sekundentakt —
eine ganze Fassung verlor dadurch **90 Wörter**, die Untertitel waren
lückenhaft, und **kein Werkzeug hat etwas gemeldet**. Aufgefallen ist es
nur, weil zufällig eine inhaltsgleiche zweite Fassung danebenlag: 612
Wörter gegen 520 bei identischer Tonspur und identischem Pegel.
**`condition_on_previous_text=False` steht jetzt in allen drei
Werkzeugen** (`shorts-render.py`, `fuellwoerter.py`, `schnittliste.py`).
→ betrifft: content-*, YNB Cinema, EA, alle Content-Agenten

**Die Folge davon ist schlimmer als der Fehler: eine Null, die durchläuft.**
`fuellwoerter.py` bekam dieses lückenhafte Transkript, fand **0 von 43**
Stellen, meldete „fertig" und legte eine Datei ab, die mit der Eingabe
identisch war. Der nächste Schritt rechnete damit weiter. Jetzt bricht es
bei null Funden ab und schreibt nichts.
**Regel: ein Werkzeug, das nichts gefunden hat, darf nicht „fertig"
melden.** Null ist ein Ergebnis, das begründet werden muss — bei
Füllwörtern, bei Schnittlisten, beim Ortscheck.
→ betrifft: alle Content-Agenten

**Und ein Fehler in der eigenen Messung, der die Spur fast verwischt hätte.**
Der erste Test sagte „kein Unterschied" (219 gegen 216 Wörter) und schien
die Vermutung zu widerlegen. Die Zählung war kaputt: `w.word` von
faster-whisper enthält ein führendes Leerzeichen, `" ".join(...)` macht
daraus zwei, und `"you know"` findet sich in `"you  know"` nie. Jede
Trefferzahl in dem Test war null, auch die richtige.
**Regel: eine Messung, die überall null zählt, misst nichts.** Bevor man
aus ihr schließt, prüft man sie an einem Fall, von dem man weiß, dass er
treffen muss.
→ betrifft: alle Content-Agenten

## 21.10.2026 — Gemeinsames Werkzeug gehört einem Branch

**`shorts-render.py` lag in drei Fassungen vor, keine davon vollständig:**
der Content-Assistant hatte Isabelles Preset, aber nicht die Kopfzeile;
der Chief of Staff hatte die Kopfzeile, aber nicht das Preset; der
cinematische Zweig keines von beidem. Zusammengeführt auf
`claude/content-assistant` — dort gehört es hin, und wer eine Erweiterung
baut, bringt sie zurück, **bevor** er weiterarbeitet.
→ betrifft: content-*, YNB Cinema, EA, alle Content-Agenten

**Beim Zusammenführen fiel etwas auf, das am Code nicht zu sehen ist:
Kopfzeile und Untertitel überlappen.** Das Feld sitzt mittig auf 68 % der
Höhe (1221–1390 px), die Zeile ohne gemessene Lippe auf 70 %
(1303–1385 px). In den ersten 4,5 Sekunden stehen sie übereinander — im
Testbild deutlich zu sehen, in beiden Quellfassungen unbemerkt, weil dort
nie beides zugleich lief.
**Der Renderer rechnet das jetzt aus und sagt es**, statt es zu riskieren:
er vergleicht das Feldband mit dem Band der Einblendungen, die während
der Kopfzeile laufen, und warnt mit beiden Zahlen. Verschoben wird von
Hand (`--kopfzeile-hoehe`) — wo die Kopfzeile sitzt, ist sein Geschmack,
nicht meine Messung.
→ betrifft: content-*, YNB Cinema

**Und die allgemeine Form davon:** zwei Einblendungen, die einzeln
richtig sitzen, können zusammen falsch sitzen. Wer ein zweites Element
ins Bild hängt, rechnet die Bänder gegeneinander — ein Blick auf ein
Standbild, in dem zufällig gerade keine Zeile steht, beweist nichts.
→ betrifft: alle Content-Agenten

## 21.10.2026 — Kein Short darf verraten, wo er wohnt

**Aus seinem eigenen Arbeits-Slack**, an seine Cutterin, 02.09.2026:
*„Vielleicht doch den Scarborough-Teil rausnehmen in diesem Short?
Gewisse Menschen müssen nicht so easy wissen wo wir wohnen."* Die Regel
stand in keinem unserer Werkzeuge und in keiner Prüfliste.

**Gilt für Bild, Ton und Untertitel:** Straßennamen, Viertel, erkennbare
Fassaden, Aussicht, Schilder, Ortsnamen im Gespräch.

**Der lesbare Teil ist jetzt geprüft, nicht nur versprochen.**
`video/ortscheck.py` sucht Untertitel und Transkripte nach Ortsnamen aus
seinem Umfeld ab, dazu nach zwei Formen, die eine Adresse verraten, ohne
einen bekannten Namen zu nennen (Hausnummer + Straßenname, „we live
in …"). Rückgabe 1 bei Fund, damit es in einem Lauf auffällt.
**Sechzehn Dateien durchlaufen — alle sauber:** die sechs
Meaningful-Shorts, das Sutcliffe-Stück, beide Rick-Fassungen und das
Aaronson-Transkript.

**Was das Skript nicht kann: das Bild.** Fassaden, Aussicht, Schilder
bleiben Augenarbeit vor jeder Abnahme. Ein grüner Lauf ist kein
Freibrief, sondern deckt genau die Hälfte ab, die sich lesen lässt.
→ betrifft: content-*, YNB Cinema, EA, alle Content-Agenten

**Und eine Zahl, die dagegen spricht und trotzdem hierhin gehört:** die
Ortsliste ist handgeschrieben. Sie findet, was sie kennt. Ein Ortsname,
den niemand eingetragen hat, läuft durch — der grüne Lauf oben beweist
also nicht, dass nichts drin ist, sondern nur, dass nichts Bekanntes
drin ist. Wer einen neuen Ort hört, trägt ihn nach.
→ betrifft: content-*

## 21.10.2026 — Sein Shorts-Preset ist der Maßstab, nicht unsere Messung

**Er hat den Ordner übergeben, mit dem seine Shorts bisher gebaut wurden**
(Schrift, Farbe, Maße, CapCut-Filter als LUT): *„ist jetzt der Filter und
die Schrift, die wir bisher für meine Shorts verwendet haben, kannst du das
jetzt ab sofort bitte auch einbauen und natürlich auch an YNB Cinema
Agenten und dann EA weitergeben."* Eingebaut in `video/shorts-render.py`,
dokumentiert in `video/preset-ynb.md`.

**Sechs Werte waren bei uns anders — und wir lagen sechsmal daneben:**

| | unsere Messung | sein Preset |
|---|---|---|
| Gelb | `#FFD530` | **`#F9F13A`** |
| Schriftgröße | 78 | **82** |
| Schrift | DejaVu Sans Bold | **Inter Black** (Ersatz für Eveleth aus CapCut) |
| Zeilenbreite | 1000 px | **777 px = 72 % der Breite** |
| Logo | 520 px, Höhe 0,845 | **302 px = 28 %, Höhe 0,87** |
| Gradation | warm, gesättigt | **entsättigt, kühl — Oppenheimer-Filter** |

Alle sechs waren an seinen veröffentlichten Shorts *abgelesen*, also an
komprimierten Vorschaubildern. Bei der Gradation drehte das Ergebnis sogar
die Richtung um: wir haben warm und gesättigt gemessen, sein Filter ist
entsättigt und kühl.
**Regel: an einem Ausgabebild abgelesene Stilwerte sind ein Notbehelf,
solange die Quelldatei des Stils nicht da ist. Bevor man misst, fragt man
nach der Vorlage.**
→ betrifft: content-*, YNB Cinema, EA, alle Content-Agenten

**Wer libass benutzt, darf die Zeilenbreite nicht mit PIL messen.** libass
legt die Schriftgröße nicht aufs Geviert, sondern auf Ober- plus
Unterlänge der Schrift — bei Inter Black 1,21 Geviert. Gemessen am
gerenderten Bild: `WHAT MAKES LIFE` ist bei 82 px **643 px** breit, PIL
sagt 776, Verhältnis 0,829; aus den Schriftmetriken errechnet 0,826.
Wer das übergeht, misst 21 % zu breit und teilt Dreizeiler, die längst
passen. Faktor: `groesse / sum(font.getmetrics())`.
→ betrifft: content-*, YNB Cinema, EA

**Die Zeilenhöhe hängt am Raum, nicht am Format.** Sein Preset setzt die
Untertitel fest auf 70 % der Bildhöhe. Für Rick Strassman (Webcam) war 50 %
richtig, im Just-Push-Record-Studio 57 %. Die 70 % sind deshalb hier der
Wert, wenn keine Lippe gemessen ist — die gemessene Lippe schlägt ihn.
→ betrifft: content-*, YNB Cinema

**Offen: die LUT selbst fehlt.** Übergeben wurden `make_lut.py` und die
Anleitung, nicht `luts/ynb_look.png` und nicht der CapCut-Export. Bis die
da ist, läuft eine Annäherung, und der Renderer schreibt das in die
Ausgabe, statt es zu verschweigen. `luts/hald_identity_1080.png` liegt
bereit und ist geprüft: durch `make_lut.py` zurückgerechnet kommt die
Identität pixelgenau wieder heraus.
→ betrifft: content-*, YNB Cinema, EA


## 21.10.2026 — Der Planer plant am Kameraschnitt nicht neu (Aaronson 01)

**Befund, gemessen.** `bildausschnitt.py` setzt einen Kasten und lässt ihn
laufen, bis sein eigenes Bewegungsmaß kippt. Im Aaronson-Short standen
**zwei** Einstellungen über 58 s, die zweite 56 s am Stück bei `650:0:608:1080`.
Solange die Regie auf Scotts Kamera bleibt, stimmt das. Schaltet das Studio auf
die Totale, zeigt derselbe Kasten Holzwand, Mikrofonarm und die Getränkedosen.

**Die Schnitte sind da, man muss sie nur holen.** `ffmpeg` mit
`select='gt(scene,0.25)'` fand im 110-s-Fenster **sechs** Kameraschnitte
(Fensterzeit 7,58 · 13,12 · 31,12 · 38,62 · 90,48 · 99,12). Die eigene
Bewegungsheuristik fand zwei.
**Regel: den Plan an jedem erkannten Kameraschnitt teilen, nicht an der
Bewegungsschwelle.**

**Scotts Position in der Totale, ausgemessen an zwei Totalen (Master 3361,5
und 3422,9) mit eingezeichnetem Raster:**

| | |
|---|---|
| Gesichtsmitte | **x ≈ 1467** im 1920er Bild (Nase 1393, Hinterkopf 1560) |
| Kopfoberkante | **y ≈ 413** |
| in der Nahaufnahme dagegen | x 930–970 |

**Die Position ist kamerafest** — in beiden Totalen dieselbe. Einmal
ausmessen reicht pro Folge.

**Zwei brauchbare Kästen, beide geprüft:**
- `1163:0:608:1080` — gleicher Maßstab wie die Nahaufnahmen, schärfste
  Variante, aber Scott sitzt tief im Bild (Kopf bei 0,38 der Höhe).
- `1242:280:450:800` — näher am Maßstab der Nahaufnahme davor, Kopf bei
  0,17. Hochskalierung 2,4× statt 1,78×.

**Einfrieren wäre hier falsch.** Die `tot`-Mechanik (Standbild überbrücken)
ist für Einstellungen gedacht, in denen die Person **nicht** zu sehen ist. In
der Totale ist sie zu sehen, nur woanders — dann folgt der Ausschnitt.
→ betrifft: content-*, alle Content-Agenten

**Zum Übergang: hier ist der harte Schnitt richtig, kein Schwenk.** Die Quelle
wechselt an dieser Stelle selbst die Kamera. Ein interpolierter Schwenk würde
eine Bewegung behaupten, die es im Bild nicht gibt, und über einen echten
Schnitt hinweglaufen. Ein Schwenk gehört nur dorthin, wo der Ausschnitt
**innerhalb** einer durchgehenden Einstellung wandert.
→ betrifft: content-*

**Und ein Verlust, der eine Regel wert ist.** Die Arbeitsdatei `clip_aa2.mp4`
lag in einem fremden Scratchpad und ist mit dessen Container verschwunden. Aus
der Dokumentation liess sich das Fenster rekonstruieren (Master 3340,7–3361,9
und 3375,3–3412,9, also die notierte „Rohzeit" minus 12,2 s), **aber nicht
exakt**: der Plan endet bei 58,145 s, die rekonstruierten Fenster ergeben
58,8 s. Die Differenz ist die von Hand entfernte 0,4-Sekunden-Einstellung,
deren Lage nirgends steht.
**Regel: wer eine Schnittfassung dokumentiert, notiert die Schnittliste in
Quellzeiten — jede entfernte Stelle mit Anfang und Ende.** Sonst ist die
Fassung nicht reproduzierbar, sobald der Container weg ist.
→ betrifft: alle Content-Agenten

**24.10. — Eine Kopfzeile ist keine Messung.** Die neun Tonstücke der
Logan-Folge lagen vollständig (zusammen 5159,1 s gegen 5159,5 s Quelle), aber
`ffmpeg -f concat -c copy` schrieb daraus eine FLAC, die im Header nur **ein**
Stück beschreibt. `ffprobe` meldete 10,0 Minuten für 86 Minuten Ton — und mein
eigener Lauf meldete dieselben 10 Minuten als „fertig". Die Daten waren alle
da; falsch war nur die Auskunft über sie.
**Regel: Laufzeit nie aus dem Header lesen, sondern durch einen Dekodierlauf
messen — und das Ergebnis gegen die Summe der Teile prüfen.** `ton_stueckweise.py`
kodiert jetzt beim Zusammenfügen neu und bricht ab, wenn Ergebnis und Summe mehr
als zwei Sekunden auseinanderliegen.
Das ist derselbe Fehler wie beim Wiederaufnehmen über Dateigrössen: eine Zahl,
die billig zu bekommen ist, beschreibt nicht das, wonach gefragt war.
→ betrifft: content-*, alle Content-Agenten

**Und noch eine, aus derselben Stunde: eine Bibliothek, die gestern ging, geht
heute nicht.** `faster-whisper` ruft intern `av.open(..., metadata_errors=...)`;
die hier installierte PyAV kennt den Parameter nicht und wirft `TypeError`.
Behoben, indem das Tonfenster mit ffmpeg selbst nach float32 dekodiert und als
Array übergeben wird — `transkript_stueckweise.py`. Das hängt an keiner
Bibliotheksversion mehr und macht die Fensterzeiten eindeutig, weil der Versatz
an einer Stelle im Code draufgerechnet wird.
→ betrifft: content-*

**Und die dritte aus derselben Stunde: ein abgekoppelter Prozess ist kein
laufender Prozess.** Der Transkriptlauf wurde mit `nohup … &` abgesetzt, lief
beim Nachsehen fünf Sekunden später nachweislich (zwei PIDs, Fenster 0 in
Arbeit) — und war 26 Minuten später samt leerem Log verschwunden, ohne ein
einziges fertiges Fenster. Grund: ein abgekoppelter Prozess wird nicht
mitgezählt, der Container wird eingezogen, sobald der Zug endet.
**Regel: lange Läufe nur als verfolgten Hintergrundlauf starten (`Bash` mit
`run_in_background`), nie mit `nohup … &`.** Nur der verfolgte Lauf hält den
Container und meldet sein Ende.
Dass der Lauf wiederaufnehmbar gebaut war, hat den Schaden auf 26 Minuten
begrenzt — fertige Fenster hätte er übersprungen. Es gab nur keine.
→ betrifft: content-*, alle Content-Agenten

**24.10. — Eine Schwelle, die an hellem Material geeicht wurde, findet im
dunklen Studio gar nichts.** `bildausschnitt.py` erklärte die ersten 85
Sekunden der Logan-Folge zu **einer** Einstellung; tatsächlich liegen darin
fünf Kameraschnitte. Die Regel verlangte, dass sich 45 % des Bildes ändern —
bei Sutcliffes hellem Set traf das zu (0,51–0,61 am Schnitt), in diesem fast
schwarzen Studio ändert sich beim Kamerawechsel nur der Bereich, in dem ein
Mensch sitzt: gemessen 0,26–0,29, alles andere höchstens 0,071. Der Renderer
bekam darum einen festen Ausschnitt und schnitt den Gast halb aus dem Bild.
**Regel: eine Schwelle, die aus einer Messung an einem Material stammt, gilt
für dieses Material.** Entweder sie wird am neuen Material nachgemessen, oder
sie wird relativ formuliert — hier: ein Sprung weit über das, was in *diesem*
Clip normal ist, neben der alten festen Schwelle, damit das helle Material
nichts verliert.

**Und im selben Zug eine Messung wieder ausgebaut, die nicht getrennt hat.**
Ich wollte die Stapel-Entscheidung („sind zwei Menschen im Bild?") auf eine
neue Grösse stützen: wie viel Bewegung in *einen* 9:16-Ausschnitt passt. Die
Werte über sechs Einstellungen, in denen nachweislich **immer nur eine**
Person sass: 0,60 · 0,63 · 0,71 · 0,78 · 0,81 · 0,90. Eine Grösse, die
denselben Fall über diese Spanne streut, trennt nichts — sie hätte nur
später falsch ausgesehen. Also raus, und stattdessen `--kein-stapel`
benutzt, das es für genau diesen Fall schon gibt.
→ betrifft: content-*, alle Content-Agenten

**24.10. — Eine halb umgesetzte Regel sieht aus wie eine umgesetzte.** Seine
Vorgabe vom 22.10.: die Schlussfrage „in einer Zeile, in einer Einblendung,
mit einem Fragezeichen". Eingebaut war dafür `FRAGE_BREITE` — eine breitere
Schranke für Zeilen, die auf `?` enden. Nur schlägt die Drei-Wort-Grenze diese
Schranke: „What makes life meaningful to you, Logan?" stand im Logan-Short in
**drei** Einblendungen. Die Regel war im Code, die Wirkung nicht.
Gemessen, statt geschätzt: die Zeile misst bei 82 px **1918 px**. In *eine*
Zeile passt sie nur bei rund 40 px — halbe Schriftgröße, und genau das hat er
für Einblendungen abgelehnt. Also ist „eine Zeile" hier nicht erreichbar; „eine
Einblendung mit dem Fragezeichen" ist es. Eine Frage läuft jetzt über bis zu
zwei Zeilen, bleibt aber **eine** Einblendung, bei voller Schriftgröße.
**Regel: eine Vorgabe ist erst erfüllt, wenn sie am fertigen Short nachgesehen
wurde — nicht, wenn der Code sie erwähnt.**
Und die Reparatur ging beim ersten Versuch daneben, auf dieselbe Art: ich habe
die Ausnahme ins Packen gebaut, nachgesehen — immer noch drei Einblendungen.
Erst die Messung an der echten Wortliste zeigte, wo es wirklich zerfällt: eine
Frage, die mit Sprechpausen gesprochen wird („What makes … life meaningful …
to you, Logan?"), ist **vor** dem Packen schon an den Pausen in drei Strecken
zerlegt; beim Packer kam nur noch `to you, Logan?` an. Die Ausnahme musste eine
Ebene früher stehen. **Wer eine Regel in die falsche Schicht baut, hat sie
nicht gebaut** — und merkt es nur, wenn er den Zwischenstand misst statt das
Ergebnis zu erwarten.
→ betrifft: content-*, alle Content-Agenten

**24.10. — Die Musikbett-Prüfung schlug an, und ich habe sie nicht
weichgeklopft.** Der Schwiegermutter-Short kam auf −64,7 dB im leisesten
Prozent, die Schwelle liegt bei −65. Der Sumo-Short aus derselben Folge kam
mit −65,3 durch. Der Unterschied ist keine Musik, sondern dass in den 45
Sekunden fast ohne Sprechpause geredet wird — der Boden wird nie tief.
Nachgemessen, **was** in diesem leisen Boden liegt: spektrale Flachheit 0,085,
gegen 0,078 und 0,088 bei den nachweislich sauberen Shorts derselben Folge.
Gleicher Raumton, kein tonales Bett.
**Die Schwelle bleibt trotzdem, wo sie ist, und der Short bleibt durchgefallen.**
Die Prüfung meldet die Flachheit jetzt zusätzlich — als Angabe, nicht als
Freispruch. Eine Sicherheitsregel lockert man nicht, weil die eigene Messung
das eigene Vorhaben stützt; sein Ohr entscheidet.
→ betrifft: content-*, alle Content-Agenten

**26.10. — Zwei Befunde aus der Kingsbury-Prüfung, die für jeden gelten.**

**Eine Sperre ist nur so gut wie ihre Grenze.** Die Stelle, die ohne sein Wort
nicht angefasst wird, war mit **71:01** notiert. Nachgemessen am Transkript
beginnt sie **70:54** — der Satz, mit dem er sie eröffnet, lag außerhalb der
eigenen Sperre, und ein Clip, der bei 71:00 endet, hätte ihn angeschnitten.
**Regel: wer eine Stelle sperrt, misst ihre Grenze am Text nach und fasst sie
breiter, nicht knapper.** Jetzt 70:45–73:30.
→ betrifft: alle Content-Agenten

**Eine Zeitmarke aus einem Plan ist ein Hinweis, keine Fundstelle.** Neun der
zehn Kingsbury-Short-Kandidaten sind wörtlich belegt — aber **teils 15 bis 30
Sekunden später als notiert** (Flow 10:00→10:15, „Not yet" 15:48→15:53, Erbe
36:34→37:13). Und ein Clip-Anfang lag im falschen Thema: Clip 3 war mit 53:16
notiert, dort läuft aber noch die Ayahuasca-Passage; der Kampf beginnt 54:09.
**Regel: jede notierte Zeit vor dem Schnitt am Transkript nachschlagen, auch
wenn der Plan vom selben Agenten stammt.**
→ betrifft: alle Content-Agenten

**26.10. — Und eine aus dem Renderer, gemessen statt übernommen.** Aus dem
Lernkanal kam: Bildstücke müssen ganzzahlig lang sein. An meinen fünf
Logan-Shorts nachgemessen, bevor ich es geglaubt habe: die Stücklängen hatten
bei 29,97 fps Reste von **0,13 bis 0,96 Bildern**, und an **zwei von drei**
Nahtstellen standen zwei Bildsprünge statt einem. Der Fehler war also da.
`bildausschnitt.py` legt jede Einstellungsgrenze jetzt auf ein Vielfaches von
1/fps; weil das Bildraster des Clips bei 0 beginnt, sind die Längen damit von
selbst ganzzahlig. **Entscheidend ist die Länge jedes Stücks, nicht die
absolute Quellzeit.**
Die zweite Regel von dort — unter etwa einer halben Sekunde keine eigene
Einstellung — war schon erfüllt: `mindestdauer` steht auf 0,6 s, und die
kürzeste Einstellung in meinen fünf Shorts ist 1,2 s. Geprüft, nicht
angenommen.
→ betrifft: content-*

**26.10. — Was im Protokoll steht, habe ich nicht gelesen.** Bei zwei der
fünf Logan-Shorts war das Kopfzeilenfeld **breiter als das Bild**: 1098 und
1123 px bei 1080. Der Renderer hatte die Zahl jedes Mal ausgegeben, ich hatte
sie jedes Mal überlesen — und die Dateien sind so rausgegangen. Gefunden habe
ich es erst beim dritten Rendergang, beim Nachlesen der Ausgabe.
`shorts-render.py` bricht jetzt ab, wenn das Feld breiter ist als Bild minus
Rand, **und nennt die Größe, die passt**. Eine Warnung hätte nichts geändert:
ich hatte ja schon eine Zahl und habe sie nicht angesehen.
**Regel: wenn ein Werkzeug eine Zahl ausgibt, die falsch sein kann, muss es
die Prüfung selbst machen. Eine Ausgabe, die niemand liest, ist keine
Prüfung.**
→ betrifft: content-*, alle Content-Agenten

**30.10. — Eine leere Antwort ist kein leerer Ordner.** Die tägliche
Kingsbury-Prüfung bekam auf `parentId = '1MsT1Cnp…'` plötzlich `{}` zurück —
gestern lag dort noch die `v1_LOW_RES`. Das hätte als „der Cutter hat die
Datei gelöscht" gemeldet werden können. Nachgefragt über die Datei-ID: sie
liegt unverändert dort, Stand 05.10. Die leere Antwort kam von der Suche,
nicht aus dem Ordner.
**Regel: eine Abwesenheit wird über einen zweiten Weg bestätigt, bevor sie
gemeldet wird.** Ein Treffer belegt sich selbst, ein Nicht-Treffer nie.
→ betrifft: alle Agenten, die Ordner überwachen

**30.10. — Die Luft über dem Kopf war genau so groß wie der Messfehler
darunter.** Bei der Kingsbury-Folge sitzen beide **nebeneinander im selben
Bild**; der 9:16-Ausschnitt folgt dann der Bewegung. Ergebnis im
Kontaktabzug: sobald Yannick spricht, ist sein Kopf oben angeschnitten.
Gemessen: der Ausschnitt lässt `0,10 × 1600 px = 160 px` Luft über der
erkannten Kopfoberkante — und die erkannte Kante lag **159 px zu tief**
(576 statt 417 bei 2160 Höhe). Die Bewegungsmessung findet nicht den Kopf,
sondern die stärkste Bewegung, und bei einem ruhig sitzenden Sprecher ist das
der Mund, nicht die Stirn.
`LUFT_OBEN` steht jetzt auf 0,22 — hergeleitet aus diesem gemessenen Fehler,
nicht geraten.
**Regel: ein Sicherheitsabstand, der genauso groß ist wie der typische Fehler
der Messung, ist kein Sicherheitsabstand.** Er muss den Fehler überschreiten,
und wie groß der ist, weiß man erst, wenn man ihn einmal an echtem Material
nachmisst.
Dass es bei Logan nie auffiel, liegt an der Quelle: dort sitzen die beiden
nicht im selben Bild, und die Exportfassung war schon auf den Sprechenden
geschnitten.
→ betrifft: content-*, alle Content-Agenten

**Und der Weg dorthin ist die eigentliche Lehre.** Die acht Shorts hatten alle
die messbare Abnahme bestanden — Format, Ton, Outro, Untertitel, Ortscheck,
Laufzeit auf die Zehntelsekunde. Gefunden habe ich den Fehler erst, als ich
**von jedem Short vier Standbilder nebeneinandergelegt** und sie angesehen
habe. Keine der automatischen Prüfungen kann einen angeschnittenen Kopf sehen.
**Regel: vor der Übergabe ein Kontaktabzug über alle Stücke, und zwar
angesehen.** Das kostet eine Minute und hat hier acht Dateien gerettet.
→ betrifft: content-*, alle Content-Agenten

**05.11. — Ein geklemmter Wert ist keine Messung.** Im Meaningful-Short der
Kingsbury-Folge zeigte eine Einstellung Kyles **Knie statt seines Kopfes**.
Im Plan stand dort `y = 560` — und 560 ist bei 2160 Quellhöhe und 1600
Ausschnitthöhe exakt das Maximum, also der an den unteren Rand geklemmte
Wert. Die erkannte Kopfoberkante lag so tief, dass der Ausschnitt unten
anschlug: in der Totale bewegen sich die Hände im Schoß, nicht das Gesicht,
und die Bewegungsmessung folgt der Bewegung.
`bildausschnitt.py` erkennt diesen Fall jetzt und fällt auf die Regel
zurück, die ohne Messung gilt — oberes Drittel.
**Regel: wenn ein berechneter Wert an seine Grenze stößt, ist das kein
gültiger Randfall, sondern der Hinweis, dass die Rechnung nicht trägt.**
Dann ist der Rückfall auf die einfache Annahme besser als der geklemmte
Wert, der plausibel aussieht und falsch ist.
→ betrifft: content-*, alle Content-Agenten

**05.11. — Eine Ausnahme, die zu weit greift, bricht die Regel, die sie
schützen sollte.** Für seine Schlussfrage hatte ich eingebaut, dass eine
**Frage** als eine Einblendung stehen bleibt. Im Englischen endet aber auch
jedes beiläufige „…you know?" auf ein Fragezeichen — im Kingsbury-Short stand
deshalb `I MEAN THAT'S REALLY IT YOU KNOW?` in einer Einblendung, gegen seine
Drei-Wort-Regel. Sein Einwand: „ich weiß nicht, was mit der Regel passiert
ist, dass maximal 3 Worte eingeblendet werden."
Die Ausnahme hängt jetzt am Muster der **Schlussfrage** selbst (dasselbe wie
in `frage_am_ende.py`), nicht am Satzzeichen.
**Regel: eine Ausnahme wird an dem festgemacht, wofür sie gedacht ist, nicht
an einem Merkmal, das zufällig mitläuft.** Das Fragezeichen war das
Merkmal, die Schlussfrage war der Zweck.
→ betrifft: content-*

**Und daneben: ein Parameter, den ich nach einer Änderung nicht nachgemessen
habe.** Nachdem ich die Ausschnitte von Hand gesetzt hatte, stand die
Untertitelhöhe weiter auf dem Wert aus dem alten Plan — die Schrift landete
auf der Brust statt am Kinn. Wer den Ausschnitt ändert, ändert damit, wo das
Kinn im Bild liegt.
→ betrifft: content-*

**05.11. — Was ein Agent lernt, bleibt auf seinem Branch liegen.** Er wollte
„In This Shirt" unter einen Short gelegt haben und fragte: *„Warum
funktioniert das Briefing untereinander nicht?"* Zu Recht. Das Werkzeug dafür
— `musik_drunter.py`, mit seinen Rückmeldungen vom 21., 22. und 24.10. im
Code — lag seit Tagen auf `claude/content-gastauftritte`, und die Song-Datei
war in einem Papier auf `claude/content-shorts-2` mit Drive-ID vermerkt.
Gefunden habe ich beides erst, als ich **alle Branches durchsucht** habe.
Niemand hat es weitergegeben, und ich habe nie nachgesehen.
**Regel: bevor man etwas baut, einmal `git grep` über alle Branches.** Die
anderen Agenten arbeiten im selben Repo; was man sucht, existiert oft schon
samt seiner Fehlerkorrekturen. Dasselbe gilt rückwärts: wer etwas baut, das
für andere gilt, schreibt es dorthin, wo andere es finden — in den Lernkanal,
nicht nur in den eigenen Branch.
→ betrifft: alle Agenten

**05.11. — Eine Bildschirmaufnahme bringt fremde Balken mit, und die sieht
er.** Drei Screenshots von ihm, einer davon mit einem hellen Streifen am
oberen Rand: *„da kam auch eine Notification rein."* Es war eine
macOS-Meldung („Claude needs your permission: Edit-Design"), die in der
abgefilmten YouTube-Seite über dem Trailer lag — genau in dem Fenster, aus
dem ich die Einstellung geholt hatte. Der Beschnitt, den ich gesetzt hatte,
begann 59 px zu tief.
**Regel: bei jeder Bildschirmaufnahme einmal den Rand über der Bildfläche
über die ganze Datei abtasten** (ein Graustreifen, 4 Bilder/s, Anteil heller
Pixel) und die gefundenen Zeitbereiche ausschließen. Bei dieser Datei waren
es drei: 0–7,8 s, 87,3–91,0 s, 183–184 s. Dasselbe am unteren Rand für die
eingebrannten Untertitel des Trailers.
→ betrifft: content-*

**05.11. — „Da sind nicht nur schwarze Bilder. Warst Du wieder zu faul."**
Ich hatte Interstellar mit einzelnen Stichproben abgetan. Bei 0,5-s-Abtastung
über die ganzen 44 s standen drei brauchbare Einstellungen da, die ich vorher
nie gesehen hatte. **Eine Quelle ist erst dann leer, wenn sie lückenlos
abgetastet ist** — Stichproben beweisen nichts, schon gar nicht das Fehlen.
Umgekehrt gilt: eine Einstellung, deren mittlere Helligkeit unter ~22 von 255
liegt, ist auf dem Handy schwarz, auch wenn auf dem Monitor Funken zu sehen
sind. Gemessen, nicht geschätzt.
→ betrifft: content-*

**05.11. — Ein 9:16-Ausschnitt braucht einen Ausschnitt je Einstellung.**
`--broll-fokus` gilt für alle Einsätze zugleich; aus einem 2,39:1-Trailer
bleiben senkrecht 23 % der Breite übrig. Wer das dem Renderer überlässt,
schneidet Gesichter an („da hast Du das Gesicht verpasst") und landet bei
nichtssagenden Flächen. Richtig ist, jedes Stück **vorher** als fertiges
9:16-Stück herauszuschneiden, mit von Hand gesetzter Mitte — und bei einer
Einstellung, in der sich das Motiv durchs Bild bewegt, mit einem Schwenk
(`crop=…:x='x0+(x1-x0)*min(t/d,1)'`).
→ betrifft: content-*

**05.11. — Die Schrifthöhe sprang eine Einstellung zu spät mit.** In
`shorts-render.py` steht die Lippenliste aus dem Plan in **Clipzeit**, die
Einblendungen aus `--srt` dagegen in der **Zeit des fertigen Videos** (so
kommen sie aus `--srt-out` zurück). Beides wurde ungerechnet verglichen: bei
Tempo 1,1 und einem Kameraschnitt bei 18,9 s griff der Höhenwechsel erst bei
20,8 s — fast zwei Sekunden lang stand die Schrift neben dem Mund statt am
Kinn. Derselbe Fehler wie am 20.10. bei der Stummschaltung. Gefixt: wer in
Fertigzeit rechnet, bekommt die Lippenliste durch das Tempo geteilt.
Mit `--auto-captions` war es immer richtig — deshalb ist es erst aufgefallen,
als ich eine `.srt` wiederverwendet habe, um den Whisper-Lauf zu sparen.
→ betrifft: content-*

**05.11. — Die Schnittgrenze aus `bildausschnitt.py` ist nicht der Schnitt.**
Sie lag 0,13 s bzw. 0,07 s hinter dem echten Kameraschnitt. In dieser Lücke
liegt der Ausschnitt der alten Einstellung über dem neuen Bild — ein Bild
lang sah man ein leeres Bücherregal, weil der Kasten auf einen Menschen
gesetzt war, der da nicht mehr steht. **Regel: die Grenzen aus dem Plan
gegen `select='gt(scene,0.12)'` nachmessen und auf das Bildraster der Quelle
runden** (hier 30000/1001, nicht 30 — sonst sind die Längen keine ganzen
Bilder).
→ betrifft: content-*

**06.11. — `lippe` ist eine Zeile im FERTIGEN Bild, nicht im Ausschnitt.**
`shorts-render.py:397` setzt den Wert direkt als `\pos(…, lippe)` ins
1080x1920-Bild. Solange der Ausschnitt 900x1600 war, fiel das nie auf: der
Faktor 1,2 ist klein genug, dass ein im Ausschnitt gemessenes Kinn plus 200
zufaellig passte. Bei einer Quelle, die schon 2160x3840 ist — seine eigene
Schnittfassung, zurueckgeliefert in doppelter Groesse — ist der Faktor 0,5,
und dieselbe Rechnung schob die Schrift an den unteren Bildrand oder ganz
aus dem Bild.
**Regel: Kinn im fertigen Bild messen (Quellhoehe mal 1920/Kastenhoehe),
dann rund 45 px dazu.** Nachgerechnet an der Fassung, die er abgenommen hat:
„Meaningful" lag bei Kinn + 38 px.
→ betrifft: content-*

**06.11. — Eine zurueckgelieferte Schnittfassung ist schon fertig gegraded.**
Wer sie noch einmal durch den Renderer schickt, legt den Look ein zweites
Mal drauf. `--look aus`, und Logo und Outro nicht noch einmal mitgeben: die
stecken schon im Bild.
→ betrifft: content-*

**06.11. — Eine Schrifthöhe pro Short, nicht eine pro Einstellung.** Seine
Worte: *„stell bitte sicher, dass die Schrift auf derselben Höhe bleibt. Ich
weiß nicht, warum ich das immer wieder sagen muss."* Der Renderer kann die
Höhe je Einstellung mitführen, und bei einem Gast, der zwischen Halbnah und
Totale wechselt, sieht das gemessen richtiger aus — es ist trotzdem falsch.
Die Schrift soll stehen. **Regel: `--lippe` setzen, einen Wert, 1010 px, und
die Höhen aus dem Plan damit überschreiben.** Der Renderer meldet dann
`Hoehen [1010]` — eine Zahl in der Klammer ist die Prüfung.
Das ist Geschmack, nicht Mechanik: nicht nachmessen, sondern machen.
→ betrifft: content-*

**06.11. — Für fremdes Bildmaterial zuerst nach CC0 suchen.** Für die
Einblendung von Gary Vaynerchuk lag auf Wikimedia Commons ein Bild, das
**Vaynermedia selbst** unter CC0 1.0 freigegeben hat — die eigene Firma des
Abgebildeten, keine Namensnennung nötig. Das ist eine andere Klasse als ein
Trailer-Ausschnitt oder ein Pressefoto. Die beiden Hosts
(`commons.wikimedia.org`, `upload.wikimedia.org`) stehen jetzt in der
Netzfreigabe der Umgebung.
→ betrifft: content-*

**24.11. — Die Quelle gehört jemand anderem, und sie kann verschwinden.**
Christophs Schnittfassung (39 GB, 129:50) ist aus dem Drive weg: die API
antwortet „not found", der Download-Link 404. Aus ihr stammt jeder gebaute
Kingsbury-Short. Die Rohdatei, die uns gehört, endet bei Endfassungszeit
≈ 74:40 — alles danach ist damit nicht mehr schneidbar.
Dazu kam, dass der Scratchpad mit dem Container gelöscht wurde: 61 Minuten
mühsam geholter Ton, alle Transkripte, alle Zwischenstände.
**Zwei Regeln daraus.** Erstens: was gemessen wurde, gehört ins Repo, nicht
in den Scratchpad — Zeiten, Versatzmodelle, Schnittpläne überleben dort
jeden Containerwechsel, Mediendateien nicht. Zweitens: wenn eine Folge auf
einer fremden Datei steht, einmal früh einen **eigenen Low-Res-Abzug**
anlegen und ablegen, statt bei jedem Short neu aus 39 GB zu lesen. Das wäre
hier billiger gewesen als die Summe aller Fensterabzüge — und es läge noch
da.
→ betrifft: alle Agenten

**25.11. — Zwei ffmpeg-Fallen, die diesen Short dreimal gekostet haben.**

*`-vn` beim Tonabzug.* `ffmpeg -i vierk.mp4 -ac 1 -ar 16000 ton.flac`
dekodiert die ganze 4K-HEVC-Spur mit, obwohl im FLAC kein Bild landet: für
222 s Fenster waren das **über 50 Minuten** bei 394 % CPU. Mit `-vn` davor:
**0,85 Sekunden.** Gemessen an derselben Datei, nacheinander.

*`-ss` gehört hinter `-i`, wenn der Schnitt sitzen muss.* Vor `-i`
springt ffmpeg aufs vorige Schlüsselbild — hier 0,9 s zu früh, und hinten
fiel der Schlusssatz "He's alive, I'm alive" aus dem Fenster. Hinter `-i`
dekodiert ffmpeg bis zur Stelle und schneidet bildgenau. Bei einem
Fenster, dessen Ende auf ein Wort fällt, ist das kein Detail.

*Und: Whispers Wortzeiten sind kein Maß.* Dieselbe Stelle kam im
225-s-Durchlauf 0,84 s später heraus als im 9-s-Durchlauf. Wo eine
Schnittkante auf ein Wort fällt, zählt die **Hüllkurve** — 20-ms-Fenster,
Pegel in dB —, nicht das Transkript.
→ betrifft: content-*

## Whisper erfindet am Tonanfang ein Fuellwort (26.11., Pilze)

Das Fenster fing hart auf dem ersten Laut an. Der Durchlauf ueber den ganzen
Clip schrieb davor ein "Um", das in der Aufnahme nicht steht: die Huellkurve
zeigt bei 0,04 s den sauberen Einsatz von "I", und ein zweiter Durchlauf
ueber dieselben sechs Sekunden hoert kein "Um". Das ist kein Hoerfehler,
sondern das Modell, das einen Anfang glattbuegelt.

Also: das erste Wort eines Fensters nie ungeprueft ins Bild lassen. Ein
kurzer zweiter Durchlauf ueber die ersten Sekunden kostet nichts und
entscheidet. Derselbe Durchlauf hat nebenbei "I thought it was dead" als
"I thought I was dead" entlarvt - der Satz war im Bild verdreht. Zwei
Durchlaeufe, die sich widersprechen, heissen: der laengere hat geraten.

## Eine Schrifthoehe heisst: notfalls einen kuerzeren Ausschnitt (26.11.)

Die Hoehe stand auf einem Wert, und sie sprang trotzdem - weil Kyles Kinn in
einer der vier Einstellungen 80 px hoeher sass als in den anderen. Der uebliche
Griff, den Ausschnitt nach oben zu ziehen, ging nicht: y lag schon auf 0.

Dann wird der Ausschnitt kuerzer, nicht verschoben. Das Kinn landet im
fertigen Bild bei kinn_quelle * 1920 / hoehe - also loest man nach der Hoehe
auf: 741 * 1920 / 969 = 1468, Breite 1468 * 9/16 = 826. Der Kopf rutscht
dabei nach unten statt aus dem Bild, der Ausschnitt wird nur enger. Die
Alternative - alle vier auf die niedrigste erreichbare Hoehe ziehen - haette
drei gute Einstellungen angefasst und oben am Kopf beschnitten.

Und: nach so einer Rechnung einen Ruler-Streifen rendern, Kinn-Ziel und
Schriftoberkante als Linien ins fertige Bildmass gelegt. Vier Standbilder,
zwanzig Sekunden - und man sieht vor dem Render, ob es stimmt, statt danach.

## Kinn messen heisst: im fertigen Bild messen, mehrfach, gross genug (26.11.)

Dritte Runde an derselben Beschwerde, und die ersten beiden Male habe ich die
falsche Zahl verrechnet. `kinn.py` zeichnet seinen Lineal in KASTENRELATIVEN
Quellpixeln - ich habe die abgelesenen Werte als absolute Quellpixel
weiterverrechnet. Ergebnis: vier Ausschnitte, die rechnerisch auf einer Hoehe
lagen und im Bild um 295 px auseinander (E1 790, E2 1005, E3 1085, E4 945 im
fertigen Bild). In E3 lief die Schrift ueber sein Kinn.

Was jetzt gilt:
* Gemessen wird im FERTIGEN Bildmass, nach crop UND scale - in derselben
  Zahl, in der auch `lippe` steht. Alles andere ist eine Umrechnung zu viel.
* Mehrere Proben je Einstellung, nicht eine. Er lehnt sich; eine Probe aus
  der Mitte der Einstellung sagt nichts ueber ihre Raender.
* Gross genug zum Ablesen: 270x480 pro Probe reicht nicht, da schaetzt man
  um 100 px daneben. Ein Fensterausschnitt (600-1250) auf 540 px Breite mit
  Lineal alle 25 px laesst sich auf etwa 10 px genau lesen (`kinn3.py`).
* Und danach GEGENMESSEN: `schriftlage.py` liest die Oberkante der Schrift
  Bild fuer Bild aus der fertigen Datei. Damit ist "springt die Schrift?"
  keine Meinung mehr. In der Fassung vom 26.11. stand sie auf 1024-1036 -
  die Schrift stand also still, Kyle nicht. Die Beschwerde galt dem Abstand
  zum Kinn, nicht der absoluten Hoehe. Beschwerde und Messung muessen auf
  dieselbe Groesse zeigen, sonst misst man an der Beschwerde vorbei.

## Nicht ablesen. Rechnen lassen. (26.11., dritter Anlauf)

Zweimal habe ich die Kinnhoehe von einem Kontaktblatt ABGELESEN und mich um
120-150 px vertan - beide Male, weil die Linealbeschriftung ueber hellem
Buecherregal stand und ich die Zuordnung Label->Zeile geschaetzt habe. Beide
Male war die Rechnung danach in sich stimmig und das Bild trotzdem falsch.
Eine falsche Eingangszahl macht jede saubere Rechnung dahinter wertlos, und
sie faellt nicht auf, weil nichts widerspricht.

Was stattdessen traegt:
* Die Kopfoberkante laesst sich maschinell holen und ist stabil: Hauttest
  (R>110, R-B>45, R-G>18) auf das fertige Bild, oberste Zeile mit genug
  Treffern. In E1 lag sie ueber 19 Sekunden bei 730-747, in E3 bei 586 -
  gleiche Kamera, also 149 px Versatz, und genau diese 149 px waren der
  Fehler. Eine Maschine, die stumpf dasselbe misst, schlaegt mein Auge.
* Wo ich doch hinsehen muss, gehoert eine LINIE ins Bild, keine Zahl: eine
  durchgezogene Linie auf der Schrift-Oberkante. Dann ist die Frage binaer
  ("liegt die Linie auf dem Kiefer oder darunter") statt eine Schaetzung.
* Und die Probe gehoert in die Einstellung mit dem TIEFSTEN Kinn, nicht in
  ihre Mitte. Er lehnt sich; der schlechteste Moment entscheidet.

## Nachtrag: das Kontrollblatt hatte selbst einen Fehler (26.11.)

Die rote Linie auf 1010 war mit `if v in (1010,1075)` innerhalb einer
`range(820,1180,25)` gezeichnet - und 1010 liegt nicht auf diesem Raster.
Also wurde sie nie gezeichnet, und ich habe auf dem Kontrollblatt wieder
geschaetzt, genau wie vorher. Ein Pruefwerkzeug, das stillschweigend nichts
prueft, ist schlimmer als keins: es gibt Sicherheit, ohne sie zu belegen.
Deshalb wird die Linie jetzt unabhaengig vom Raster gezeichnet, und das
Werkzeug liegt als `video/schriftband.py` im Repo.

Dazu eine zweite Lehre: auch der Hauttest (R>110, R-B>45) taugt NICHT als
Richter darueber, ob Schrift auf Haut liegt - an der Stelle, die er
beanstandet hat, lag Kinn und Hals im Schatten, und der Test meldete 0,0 %.
Ein Mass, das den bekannten Fehlerfall nicht findet, ist kein Mass. Vor dem
Einsatz an der bekannten schlechten Stelle eichen.

Und: dass eine Planaenderung im Bild ankommt, ist nachzurechnen, nicht zu
glauben - zwei Bilder derselben Sekunde aus alter und neuer Fassung
gegeneinander verschoben, Minimum der Differenz. Hier kamen exakt die
erwarteten 60 px heraus.

## Ein einziges Bild im falschen Ausschnitt sieht man (26.11.)

Er hat zwei Stellen gefunden, "so Millisekunden", und beide waren genau ein
Bild: die Einstellungsgrenze lag nicht auf dem ersten Bild der neuen Kamera,
also bekam ein Bild der alten Kamera schon den neuen Ausschnitt. Bei 1/30 s
ist das ein Zucken, das jeder sieht und niemand benennen kann.

Zwei Ursachen, beide vermeidbar:
* Die Bildzahl von Teil a war 936, gerechnet hatte ich 935 (31,1667 s statt
  31,2). Bei aneinandergehaengten Teilen wird nachgezaehlt, nicht gerechnet.
  Am Stoss fehlte im Zeitraster sogar ein Bild - die Luecke sieht man nur,
  wenn man die pts ausliest.
* `select=gt(scene,0.12)` meldet die Stelle um Zehntelsekunden daneben.
  Verlaesslich ist die Differenz zweier aufeinanderfolgender Bilder: am
  Schnitt Faktor 60 ueber dem Grundrauschen, eindeutig. Dafuer liegt jetzt
  `video/schnittgrenze.py` im Repo.

Und die stille Falle dahinter: rohe pts und das, was ffmpeg im Filtergraph
sieht, unterscheiden sich hier um 21 ms (start_time 328 Ticks). Die Grenze
muss in beiden Lesarten zwischen dem letzten alten und dem ersten neuen Bild
liegen, sonst verschiebt sich der Fehler nur um einen Film.

Nachtrag dazu: der Test, der das findet, heisst `video/nahtprobe.py` - zwei
dicht aufeinanderfolgende Spruenge statt einem. Geeicht an der kaputten
Fassung: dort zwei Spruenge an genau den beiden Grenzen, die er genannt hat,
und einer an der dritten, die er nicht genannt hat. Erst damit ist der Test
ein Beleg und nicht nur eine Zahl.

## 11.12.2026 — Die Schnittkante gehört auf den Kameraschnitt, bildgenau

Sein Befund zum Meaning-Short: *„die Übergänge mehrere Übergänge sind absolut
dilettantisch. Das musst du alles noch mal bitte auf die Millisekunde genau
checken."* Nachgemessen war es **ein** Übergang und er war um **15 Bilder**
daneben: der Kameraschnitt lag auf Bild 204 (6,8000 s), meine Schnittkante auf
Bild 219 (7,3000 s). Beide Teile zeigten denselben Sprecher in derselben
Einstellung — ein Jump Cut.

Das Maß dafür ist die mittlere Bilddifferenz zweier aufeinanderfolgender
Bilder (auf 64x36 graustufig, Skala 0-255):

| | Differenz |
|---|---|
| echter Kameraschnitt | **51-70** |
| meine Kante mitten in der Einstellung | **3,8** |
| Kante in der **Totale**, Pause herausgeschnitten | **unter 6** |

Daraus drei Regeln:
* Vor dem Schneiden die Kameraschnitte des Studiomaterials bildgenau messen,
  dann die eigene Kante **darauf** legen. Dann wechseln Bild und Ton im selben
  Moment und der Tonschnitt ist unsichtbar.
* Eine Differenz unter etwa 8 heisst: gleiche Einstellung, also Jump Cut.
  `select=gt(scene,...)` findet diese Stellen NICHT — bei Schwellwert 0,10
  meldete es im ganzen Fenster nichts.
* **In einer Totale ist ein Schnitt in der Einstellung unsichtbar** (Differenz
  unter 6). Eine Sprechpause lässt sich dort herausschneiden, in einer
  Nahaufnahme nicht.

Kontrolle am fertigen Short: die Kante lag 0,28 s nach seinem letzten Wort und
0,22 s vor dem ersten des Gastes, also mitten in der halben Sekunde Stille.
→ betrifft: content-*, YNB Cinema

## 11.12.2026 — Eine geteilte Einblendung verlor ihr letztes Wort

Sein Befund: *„er sagt I think und davor steht das I alleine. Steht halt
doppelt, das ist unnötig und amateurhaft."*

`cues_an_lippen` teilt eine Einblendung, die über einen Kameraschnitt läuft, in
zwei Teile — laut ihrem eigenen Kommentar *„derselbe Text, an zwei Höhen"*. Der
ASS-Bau filterte die Wörter aber auf den **Zeitabschnitt des Teils**:

    woerter = [w for w in c["woerter"]
               if w["end"] > c["start"] and w["start"] < c["end"]]

Die Einblendung `I think` lief von 1,10 bis 1,74 s und kreuzte den
Kameraschnitt bei 1,3333 s. `think` beginnt bei 1,60 — also **nach** der
Teilung — und fiel aus dem ersten Teil heraus. Im Bild: erst `I`, dann
`I THINK`. Jede Einblendung, die auf einen Kameraschnitt fällt, verlor so ihr
letztes Wort.

Behoben in `6a630f2`: die Zeit des Teils begrenzt nur noch, **wann** ein Wort
hervorgehoben wird, nicht mehr, **welche** dastehen.

**Zweiter, schlafender Fehler an derselben Stelle:** Füllwörter wurden aus der
Anzeigeliste entfernt, aber nicht aus der Wortliste. Die Hervorhebung
indizierte die eine, die Schleife die andere — sobald ein „uh" im Satz stand,
leuchtete das falsche Wort. Gleich mitbehoben.

**Die allgemeine Lehre:** wer eine Einblendung in Teile schneidet, muss prüfen,
dass **jedes** Wort in **jedem** Teil noch gezeichnet wird. Das sieht man nicht
im SRT — dort stand `I THINK` vollständig — sondern nur im Bild oder in der
erzeugten ASS.
→ betrifft: content-*, alle, die shorts-render benutzen

## 11.12.2026 — Eine zu breite Frage bricht auf zwei Zeilen um

`_packen` hält eine Frage bewusst zusammen (seine Ansage vom 22.10.: *„in einer
Zeile, in einer Einblendung, mit einem Fragezeichen"*). Der Zweig nahm sie aber
in **jeder** Länge ganz, obwohl sein eigener Kommentar sagt, die Breite
entscheide. `WHAT MAKES LIFE MEANINGFUL?` ist **1306 px** breit, erlaubt sind
für Fragen **907 px** (`FRAGE_BREITE`, 84 % von 1080) — libass brach um, gegen
seine Vorgabe einzeiliger Einblendungen.

Behoben in `9969efe`: passt die Frage nicht, wird normal gepackt
(`WHAT MAKES` + `LIFE MEANINGFUL?`). Eine Frage, die passt, bleibt ganz.

**Prüfung dafür, billig:** im fertigen SRT die längste Zeile zählen. Die
bewährte Kette liefert höchstens **3 Wörter / 18 Zeichen**; alles darüber ist
ein Kandidat für einen Umbruch.
→ betrifft: content-*

## 11.12.2026 — Whispers Wortzeiten: `medium` taugt nicht für die Hervorhebung

Drei seiner Beanstandungen an einem Short hatten dieselbe Ursache, und es war
nicht der Schnitt, sondern `medium`s Wortzeiten:

| Stelle | `medium` | was im Bild passierte |
|---|---|---|
| „I think" | `I@1,51` `think@1,51` — **identisch** | `I` hatte null Länge und wurde nie gezeichnet |
| „life" | `life@12,25` `we@12,58` | `LIFE` stand 0,33 s allein, dann `LIFE WE GET` |
| „a trip" | `a@16,29` `trip@16,72` | `A` stand 0,43 s allein, dann `A TRIP` |

Die Schrift baut sich Wort für Wort auf. Steht das erste Wort einer
Einblendung eine halbe Sekunde allein, liest er es als Wiederholung.

Mit `--model large-v3` an denselben Stellen: `I@1,00 think@1,45`,
`EXPERIENCE LIFE` als **eine** Einblendung, `IT'S A TRIP` als **eine**. Kostet
auf 33 s Material etwa 1 Minute mehr Rechenzeit.

**Und eine Warnung an mich selbst, die allgemein gilt:** ich hatte in einer
eigenen Kette die Wortzeiten „repariert", indem ich sie gleichmässig über die
Einblendung verteilt habe — **122 von 181 Wortzeiten** landeten so auf einem
Raster. Die Hervorhebung lief dann im Takt durch, unabhängig vom Gesprochenen.
Sein Urteil: *„absolut inkongruent"*. Wortzeiten dürfen nur dort angefasst
werden, wo sie nachweislich falsch sind, nie flächendeckend.
→ betrifft: content-*, alle, die Untertitel aus Whisper bauen

## 15.12.2026 — Rückfragerunden dürfen keinen vollen Render kosten

Sein Einwand, wörtlich: *„wenn es jetzt jedes Mal 20 Minuten braucht, bis das
Video neu fertig ist, das funktioniert nicht."* Gemessen auf der Arbeitskiste
(4 Kerne, Short von 1:49):

| Lauf | Zeit |
|---|---|
| Endfassung komplett, 1080×1920, `preset medium`, crf 20 | **3:17** |
| Vorschau komplett, 540×960, `--vorschau` (ultrafast, crf 30) | **1:04** |
| Strecke von 14 s als Vorschau | **0:22** |
| Transkript/Strike-Liste im Chat | **0 s** |

Der grössere Posten war aber gar nicht der Render, sondern die Transkription:
`large-v3` lief in dieser Lieferung **zweimal**, weil jede Textkorrektur einen
neuen Lauf auslöste. Das ist vermeidbar — `--cues-out` einmal, danach nur noch
`--cues-in`. Whisper läuft **einmal je Short**, nie je Runde.

Die Reihenfolge der Runden daraus:
1. Text (falsches Wort, Fragezeichen, Dopplung) → Korrekturliste ändern, Text
   im Chat zeigen. Kein Render.
2. Timing, Schrifthöhe, Framing an einer Stelle → `vorschau-ausschnitt.py`,
   rund 20 s.
3. „Läuft es rund?" → Vorschau komplett, gut eine Minute.
4. Endfassung einmal, wenn er ok sagt.
→ betrifft: content-*, alle, die lange Renders ausliefern

## 15.12.2026 — „keine Wörter einzeln": die Breite entscheidet, nicht der Wille

Seine Ansage: *„keine Wörter einzeln!!!"*. Umgesetzt als Nachpass auf der
Einblendungsliste (`einblendungen-nachpass.py`), nicht in der Kette: um ein
allein stehendes Wort wird ein Fenster aus den Nachbarn gebildet und neu
gepackt, Gruppen von 2–3 Wörtern, jede höchstens 907 px (dieselbe Grenze, die
für Fragen ohnehin gilt — gleiche Schrift, eine Zeile, nur der Rand wird
knapper). 14 von 15 Einzelwörtern liessen sich so auflösen.

Das fünfzehnte nicht, und das ist keine Nachlässigkeit, sondern Arithmetik:
`CHALLENGING SITUATIONS` misst **1087 px**, eine Zeile fasst 907. Dasselbe bei
`EVEREST AND KILIMANJARO` (1145 px) und `IN THE NON-ATTACHMENT` (1065 px).
Lange Wörter nebeneinander passen nicht — die Alternativen wären zwei Zeilen
(hat er am 26.11. ausgeschlossen) oder kleinere Schrift an der Stelle (am
20.10. ausgeschlossen: *fällt auf*). Also bleibt das Wort allein, und ich sage
ihm die Zahl dazu, statt es stillschweigend zu lassen.
→ betrifft: content-*

## 15.12.2026 — Wortzeiten nur dort anfassen, wo gemessene Stille liegt

Gegenprobe zur Warnung vom 11.12.: statt flächendeckend zu rastern, wird nur
ein Wort angefasst, dessen Anfang in **gemessener Stille** liegt (Pegel unter
−42 dB, Pausen ab 0,03 s). Das waren **29 von 355** Wörtern statt 122 von 181.

Woran man sieht, dass `large-v3` an solchen Stellen nichts gemessen hat: es
verteilt die Wörter gleichmässig. „If I was to sum" stand bei 14,18 / 14,62 /
15,06 / 15,50 — **exakt 0,44 s Abstand**, während der Ton erst bei 15,335
einsetzt. Eine solche Reihe wird als Ganzes auf die Strecke zwischen
Toneinsatz und dem nächsten sicher sitzenden Wort gelegt.

Ergebnis an der Lieferung: 148 von 150 Einblendungen beginnen mit dem Ton,
Median 0,000 s, grösster Vorlauf 0,469 s (vorher 1,155 s).
→ betrifft: content-*, alle, die Untertitel aus Whisper bauen

## 15.12.2026 — Beim `concat -c copy` muss der Tonkodierer derselbe sein

Ein Fensterstück neu geschnitten und dabei `-c:a flac` geschrieben, während die
beiden anderen Stücke `pcm_s16le` tragen. `ffmpeg -f concat -c copy` meldet
**nichts** und schreibt eine Datei, die sich normal öffnen lässt — nur klingt
alles ab dem zweiten Stück wie Rauschen: **−10 dB RMS, konstant über Sekunden**.
Sprache schwankt, ein konstanter Pegel ist nie Sprache.

Gefunden, weil die Sprechblöcke plötzlich absurd lang waren (2,87 s statt
0,6 s). Die Prüfung dafür kostet eine Zeile und gehört vor jede Messung auf
einer frisch zusammengesetzten Datei:

    ffprobe -v error -show_entries stream=codec_name -of csv=p=0 teil.mkv

Alle Teile müssen denselben Tonkodierer nennen. Und: RMS über 2 s an vier
Stellen messen — liegt er über −20 dB oder schwankt er nicht, stimmt etwas
nicht.
→ betrifft: content-*, alle, die Fenster aus mehreren Stücken bauen

## 15.12.2026 — Welcher Toneinsatz zu einem Wort gehört

Seine Beanstandung: *„bei 0:20 sagt er and und das Wort kommt viel zu spät"*.
Gemessen: „and" liegt als **eigener Sprechlauf von 0,62 s** im Ton, und auf
diesem Lauf lag **kein einziges Wort** — die Schrift stand 1,7 s später.

Ursache war meine eigene Regel vom Vormittag: *ein Wort, das in Stille
beginnt, wandert auf den nächsten Toneinsatz*. „Nächster" heisst dort
**hinter** der falschen Zeit — und die falsche Zeit lag schon hinter dem
richtigen Lauf. Die Regel hat das Wort also von seinem Ton **weg**geschoben.

Die Regel, die jetzt gilt, fasst zwei Dinge an und sonst nichts:
1. ein Sprechlauf **ohne ein Wort darauf** ist ein gesprochenes Wort ohne
   Schrift — die Wörter, die ihm näher sind als jedem anderen Lauf, kommen
   darauf;
2. ein Wort, das **vor** seinem Lauf beginnt, wird auf den Laufanfang gezogen
   (bis 0,80 s, eine ganze Reihe als Ganzes mit ihren Abständen).

Zahlen an dieser Lieferung: **20 von 347** Wortzeiten angefasst. Zum Vergleich
die beiden verworfenen Entwürfe: „nächster Einsatz" fasste 29 an und schob das
„and" falsch; „ganze Läufe neu verteilen" fasste **142 von 347** an, um 11
Wörter zu verbessern — das ist wieder die Umrasterung vom 12.12. in neuem
Gewand. Wenig anfassen ist hier kein Geiz, sondern die Bedingung dafür, dass
die richtigen Zeiten richtig bleiben.
→ betrifft: content-*, alle, die Untertitel aus Whisper bauen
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
