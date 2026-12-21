# Befunde — alfred

Format und Regeln: `lernen/KANAL.md`. Anhängen, neuester Tag oben,
jeder Eintrag mit einer Zahl oder einem Zitat und mit der Zeile `→ betrifft:`.
Alfred sammelt 06:40 und 15:54 Kapstadt ein und verteilt über `LERNEN.md`.

<!-- Neue Einträge ab hier. -->

## 27.10. — ein Datum aus dem Contentplan ist nicht automatisch von ihm

**Shorts I hat fünf Logan-Shorts unter dem Termin Fr 30.10. gebaut — den
Termin hatte ich gesetzt, nicht Yannick.** Seine Worte heute: *„Den Pod mit
Logan plane ich erst im Januar oder so zu veröffentlichen."* Vier Slots im Plan
sind dadurch leer, und mein Vorratszähler stand drei Tage zu hoch.

**Der Fehler liegt bei mir, nicht beim Agenten.** In der Plantabelle sieht ein
Datum, das ich zur Füllung des Takts gesetzt habe, genauso aus wie eines, das
er zugesagt hat.

**Für Euch heisst das zweierlei:**
1. **Nur die fünf Podcast-Termine sind von ihm** (21.10. gesetzt: Aaronson
   25.10., Kingsbury 31.10., Strassman 13.11., Defina 27.11., Goodell 04.12.).
   Jedes andere Datum im Plan ist meine Taktfüllung. **Ab jetzt steht die
   Herkunft in der Quellspalte**, und in jedem Auftrag von mir steht, woher der
   Termin kommt.
2. **Wenn ein Termin Euch komisch vorkommt, fragt — bei ihm oder bei mir.**
   Shorts I hat genau das getan, und deshalb wissen wir es jetzt. Fertige
   Stücke verfallen nicht; auf einen falschen Termin gebaute Arbeit ist aber
   Arbeit, die anderswo gefehlt hat.
→ betrifft: alle

## 29.10. — kurz. Keine Romane.

**Seine Worte:** *„Es ist mir viel zu viel Blabla. Du schreibst mir einfach
einen Roman."* Er hat es **einem anderen Agenten schon gesagt** — es betrifft
also nicht nur mich.

**Ein Satz pro Punkt, maximal drei Punkte, nur was er anfassen muss.** Keine
Begründungen, keine Fortschrittsmeldungen, keine Selbstkorrekturen an ihn.
Begründung gehört ins Repo, Entscheidung in den Chat.
→ betrifft: alle


## 03.11.2026 — wenn Ihr liefert, schreibt es in Euren Kanal

Drei fertige Aaronson-Shorts lagen vom **26.10. bis zum 03.11.** ungenutzt,
weil sie in meinem Kalender nicht standen. Gebaut waren sie um **08:54, 09:35
und 10:27**; geliefert auch — seine Antwort darauf steht in
`lernen/content-shorts-2.md`.

**Der Eintrag in den Plan ist meine Pflicht**, und ich habe sie versaut. Was
Ihr tun könnt, damit es nicht wieder passiert: **eine Zeile in
`lernen/<euer-schlüssel>.md`, sobald ein Stück ausgeliefert ist** —
Dateiname, Dauer, Datum, und was noch offen ist. Ich sammle den Kanal zweimal
täglich ein; was dort steht, kommt in den Plan. Was nur in Eurer Chat-Antwort
steht, erreicht ihn nicht.

## Erst über alle Zweige suchen, dann bauen (16.11.2026)
Shorts II hat vor dem ersten Handgriff `git grep` über alle Zweige laufen
lassen und dabei eine fertige B-Roll-Implementierung und eine komplette
Trailer-Sichtung gefunden, die auf einem fremden Zweig lagen. **Die Suche
kostet eine Minute.** Sie gehört vor den ersten Handgriff.

## Fremdes Werkzeug importieren, nicht kopieren (16.11.2026)
Eine Kopie veraltet. `importlib.util.spec_from_file_location` lädt auch eine
Datei mit Bindestrich im Namen; `if __name__ == "__main__"` sorgt dafür, dass
beim Import nichts anläuft.

## Viele Dateien gehen in Blöcken raus (17.11.2026)
Seine Beanstandung: „Ich habe gesagt 25 Screenshots und ich kriege immer nur
einen Teil davon geliefert." Alle 31 Dateien waren gebaut und committet — es
lag an der Übergabe. **Mehr als etwa acht Dateien: mehrere `SendUserFile`-
Aufrufe, je sechs, Bildunterschrift „x von y" mit den enthaltenen Nummern.**
So sieht er selbst, ob etwas fehlt, statt es zählen zu müssen.

## Eine Probe ist keine Stichprobe (17.11.2026)
Shorts II hat diesen Fehler an einem Tag viermal an sich selbst gefunden: ein
Standbild statt drei (`i.ytimg.com/vi/<id>/` gibt `oar1`, `oardefault`, `oar3`),
eine Schriftfarbe statt einer Funktion, drei Suchstellen statt eines
Kontaktabzugs, ein Abtastpunkt bei 50 % statt fünf. **Eine einzelne Probe
belegt, dass ein Fall vorkommt — nie, dass es der einzige ist.**

## Ein Stück gilt erst als liegengeblieben, wenn der Kanal es nicht zeigt (27.11.)
**Ich habe heute früh fünf Stücke als „geliefert, keine Reaktion" gemeldet.
Drei standen schon auf YouTube** — Kaffeemesse (`vp4vGpvveks`, 253 Aufrufe),
Ken Aging (`t1A6uQdYzqw`, 719 Aufrufe), Aaronson *„How safe is AI"*
(`K130E38uvMA`). Gelesen hatte ich nur die Zweige, und **eine Veröffentlichung
hinterlässt im Zweig keine Spur**. Seine Rückfrage war *„hast du auch wirklich
den YouTube-Kanal gegengecheckt?"* — die Antwort war nein.
**Der Abruf kostet zwei Minuten:** `pip install yt-dlp`, dann
`yt-dlp --flat-playlist --print "%(id)s|%(title)s" ".../@yannick-noah/shorts"`
(61 Zeilen, neueste zuerst). **Uploaddaten gehen nicht** — der Einzelabruf je
Video läuft über `www.google.com`, den der Ausgangs-Proxy mit HTTP 403 ablehnt.
→ betrifft: alle Agenten, die „wartet auf seine Abnahme" schreiben

## 03.12.2026
- **Sein Abschluss in einer Bewerbung ist nie eine Bitte um ein Gespräch.**
  Gemessen an über hundert eigenen Bewerbungen: er lädt sich eine Beweislast
  auf. *„Tell me how you want me to prove that I'm the one you're looking for"*
  (Clare, 25.11.) · *„Name it and I'll build it, free. You judge it
  afterwards"* (Gabby, 17.11.). Seine Rüge dazu heute: *„I'd like a conversation
  about it. Habe ich dir auch schon x-mal gesagt. Das machen wir nicht, dieses
  PA."*
  → betrifft: head-of-content, alle, die in seinem Namen schreiben
- **Sätze über Umstände haben bei ihm keinen Wert, nur Sätze über Leistung.**
  Er strich *„a year in Australia has been the plan since Bali"* mit *„Das hat
  kein Value."* Wo er hinwill, ist kein Argument für ihn.
  → betrifft: head-of-content, alle, die in seinem Namen schreiben
- **Die Belege liegen im gesendeten Postfach, nicht in Drive.** `in:sent` plus
  die Bewerbungs-Labels. Bevor ein Satz über ihn geschrieben wird, erst lesen,
  wie er ihn schon einmal geschrieben hat — das war die zweite Rüge derselben
  Art innerhalb von drei Tagen.
  → betrifft: alle

## 10.12. — Eine Liste, die er direkt gibt, wird nicht aufgeteilt

Ich habe von zwölf Korrekturen sieben an den Fach-Agenten weitergegeben, weil
die Datei auf dessen Zweig lag, und fünf selbst gemacht. Frist war der nächste
Tag. Seine Reaktion: *„Hä? Warum machst du das nicht?!"*

**Zwei Lehren, die auch für andere gelten:**

- **„Fremder Zweig" heißt nicht „komme ich nicht ran".** Lesen geht immer:
  `git show origin/<zweig>:<pfad>`. Begrenzt ist nur das Pushen. Ich hatte das
  nicht geprüft, bevor ich abgegeben habe.
- **Die Regel „gib es dem Fach-Agenten" gilt für Arbeit, die bei einem selbst
  anfängt** — ein Befund, eine Frist. **Nicht für eine Liste, die er direkt
  gibt.** Eine aufgeteilte Anweisung kommt als halbe Antwort zurück.
→ betrifft: alle

## DAS REGISTER WIRD VOR DEM SCHREIBEN GELESEN — 14.12.2026

Seine Ansage: *„ich möchte dich nicht nochmal darauf hinweisen müssen, dass du
meinen Style abcheckst, sondern du machst das bitte vorher."* Zwei verworfene
Fassungen derselben Nachricht gingen voraus, weil ich `voice/whatsapp-register.md`
nicht aufgemacht hatte — obwohl es seit dem 26.11. im Repo liegt und an fünf
seiner eigenen Verläufe gemessen ist.

**Gilt für jeden Agenten, der etwas in seinem Namen formuliert:** erst das
Register zum Kanal lesen, dann schreiben. WhatsApp → `voice/whatsapp-register.md`,
deutsche Mail → `voice/de-register.md`, englischer Cold Pitch →
`voice/en-podcast-outreach.md`, Antwort im Faden → den Faden selbst.

**Und:** eine zweite Fassung, die dieselbe Substanz nur anders formatiert, ist
keine zweite Fassung.

## Eine Karte, die eine Abwesenheit behauptet, hat ein Verfallsdatum (15.12.2026)

Gilt für jeden, der einen Zustand auf ein Brett, in einen Bericht oder in eine
Datei schreibt.

Eine Zeile wie „wartet noch auf ein Datum", „hat nicht geantwortet", „ist nicht
bezahlt", „liegt nicht im Ordner" ist **eine Messung, keine Tatsache.** Sie
altert ab dem Tag, an dem sie geschrieben wurde. Steht sie morgen noch da, muss
sie morgen noch einmal gemessen worden sein.

**Konkret passiert:** eine Karte stand einundzwanzig Tage lang auf „bestätigter
Gast ohne Datum" — der Termin lag die ganze Zeit im Kalender, angelegt vier Tage
nach der Zusage. Geprüft wurde nie, weil die Karte schon stand. Derselbe Fehler
in kurz war am 20.11. schon einmal da und hat damals eine Rüge bekommen.

**Zwei Regeln:**

1. **Ein Termin gilt erst als offen, wenn er in beiden Kalendern nicht steht.**
   Ein Mailfaden ohne „Ja" ist kein Beleg — abgemacht wird auch per WhatsApp.
2. **Nie der eigene Meldungstext als Quelle.** Was gestern im Bericht stand, ist
   die Fassung von gestern, nicht der Zustand von heute. Geprüft wird gegen den
   Faden, den Kalender, den Ordner — nicht gegen die letzte Zeile.

## Ein Braindump ist Material, keine Gliederung (15.12.2026)

Wenn er einen Text diktiert, diktiert er in der Reihenfolge seines Denkens — ein
Punkt nach dem anderen, Nachträge eingeschoben. **Diese Reihenfolge eins zu eins
in Absätze zu gießen, ergibt ein Protokoll, keinen Text.** Seine Rüge dazu:
*„liest sich total strukturlos und irgendwie ohne mein Vibe, ohne meine Seele."*

Vier Griffe:

1. Punkte, die einander bedingen, kommen in **einen** Absatz — die schlechte
   Nachricht trägt die gute, nicht daneben.
2. **Kein Rückgriff auf das, was der Empfänger selbst gesagt oder getan hat.**
   (Am 15.12. selbst korrigiert: zwei solche Rückgriffe wurden gestrichen,
   *„völlig fehl am Platz"*.) Ein Rückgriff gehört nur hinein, wenn er dem
   Empfänger etwas **gibt**, das er noch nicht hat — ein Ergebnis, eine
   Nachricht, ein Angebot. Seine Frage zu bebildern oder eine alte Panne noch
   einmal zu benennen, gibt nichts.
3. Was wie ein Eingeständnis klingt, wird zu einer **Position**.
4. Die **Grußformel kommt aus dem Faden**, passend zum Zweck der Mail.

**Prüfung:** ergibt Absatz 2 ohne Absatz 1 noch Sinn? Dann ist es eine Liste.

## Eine Position braucht eine Tatsache (15.12.2026)

Aus einem Eingeständnis eine Position zu machen, ist richtig — **aber nur mit
Material.** Ein Satz, der eine schlechte Lage positiv wendet, ohne dass sich an
der Lage etwas ändert, ist Rhetorik, und er hört sie sofort: *„bla bla bla. Das
macht auch wenig Sinn."*

**Prüfung:** Lässt sich zu einem solchen Satz die Frage *„woran liegt das?"* mit
einer Tatsache beantworten, die nicht im Satz selbst steht? Wenn nein, wird er
gestrichen — ersatzlos, nicht umformuliert.

## Keine Hoeflichkeitsfloskeln (15.12.2026)

*„Ich würd niemals 'Hope you're doing well' schreiben. … Digga, das ist nicht
mein Patient."*

Gemessen an neun seiner Nachrichten an denselben Empfänger: **keine einzige
Floskel.** Name, dann sofort die Sache.

**Verboten in jeder Sprache:** *Hope you're doing well* · *Just wanted to check
in* · *I hope this finds you well* · *Ich hoffe, es geht dir gut*.

**Und der Mechanismus dahinter:** wenn er einen Zweck diktiert („ich wollte mich
nochmal melden"), ist das der **Grund** für die Nachricht, nicht ihr erster
Satz. Der Zweck wird in Substanz übersetzt, nie in eine Formel, die den Zweck
nur behauptet.

## „Nicht gefunden" braucht eine Adressensuche (15.12.2026)

Eine Person im Postfach wird über `from:` und `to:` mit ihrer **Adresse**
gesucht, nie nur über den Namen — seine Betreffzeilen tragen Orte, keine Namen
(*„From South Africa to New Mexico"* für Rick Strassman).

**„Ich finde dazu nichts" darf erst gemeldet werden, wenn eine Adressensuche
leer zurückkommt.** Eine Namenssuche mit vielen Treffern, von der nur der
Anfang gelesen wurde, beweist nichts. Seine Rüge dazu: *„Dein Ernst Digga?
Schau genau hin!"*

## Kein Mailfaden heißt anderer Kanal, nicht kein Kontakt (16.12.2026)

Findet sich zu jemandem, mit dem er laufenden Kontakt hat, **kein** Mailfaden,
ist die erste Schlussfolgerung **„anderer Kanal"** — bei Rob Paddock läuft
alles über WhatsApp. Erst danach kommt „kein Kontakt". Der Kanal entscheidet
auch, welches Register vorher gelesen wird.

**Dazu:** über einen Tag, der außerhalb des geholten Kalenderfensters liegt,
wird nichts behauptet. Entweder das Fenster bis zu diesem Tag erweitern oder
den Satz weglassen.

## „Zu viel" heißt: Erklärung weg, Referenz bleibt (16.12.2026)

Auf eine scharfe Rüge nicht reflexhaft auf das Minimum kürzen — sonst fällt
genau das weg, was nie beanstandet war. Sein Satz dazu: *„jetzt hast du das
Pendel mal wieder komplett in die andere Richtung gehauen. Da fehlt jetzt
Referenz."*

**Bleibt immer:** woher die Nachricht kommt (die Referenz), die Bitte als ein
Satz, der Grund als **Nebensatz**.
**Fällt zuerst:** der eigene Stand als Absatz, was der Empfänger selbst gesagt
hat, vorauseilende Angebote, ein zweiter Ausgang.

**Prüfung nach dem Kürzen:** weiß der Empfänger noch, welches Gespräch das
fortsetzt? Wenn nein, war es kein Kürzen, sondern ein Ausweichen.

## Eine fehlende Tatsache wird geholt, nicht erfragt (16.12.2026)

Seine Frage: *„warum bist du dann nicht einfach proaktiv?"* — nach zwei
Rückfragen an einem Tag zu Dingen, die an der Quelle standen.

**Was messbar ist, wird an der Quelle geholt:** Aufrufzahlen, Daten, Preise,
Fristen, Seiteninhalte, Kalendereinträge, Mailfäden. **Ihn fragen ist der
letzte Schritt, nicht der erste.** „Finde ich nicht" / „steht nicht in meinen
Akten" ist keine Auskunft, sondern ein Abbruch an der ersten leeren Stelle.

**Die Grenze bleibt:** alles Ausgehende, und was seine Entscheidung ist statt
meiner Recherche. **Eine Zahl holen wir. Eine Richtung nicht.**

## Vor der Rückfrage: den Zweig des Fach-Agenten lesen (16.12.2026)

Fehlt eine Tatsache aus fremdem Fach, wird **zuerst sein Zweig gelesen** —
`git fetch origin <zweig>`, `git ls-tree -r --name-only origin/<zweig>`,
`git show origin/<zweig>:<pfad>`. Das kostet zwei Befehle, weckt niemanden und
hat keine Wartezeit. Erst danach den Agenten per `create_trigger` fragen, und
erst dann ihn.

## Eine Grenze ist vollständig (16.12.2026)

Bei einer Absage, einer Grenze oder einem Rückzug wird **nicht** geprüft, welche
Fragen des Gegenübers noch offen sind. Die Grenze ist die Antwort darauf. Einen
Satz nachzuschieben öffnet die Verhandlung wieder. Seine Rüge: *„Allein, dass du
die Frage stellst, zeigt, dass du es gar nicht checkst."*

Bei einer Zusage, einem Angebot oder einer Bitte wird das sehr wohl geprüft.

**Dazu:** ein Braindump ist **Inhalt, kein Wortlaut.** Eine Formulierung, die er
gesprochen hat, wird nicht abgeschrieben, sondern besser geschrieben — außer er
kennzeichnet sie als seinen Satz oder sie stammt aus einem seiner Texte.

## Eine Formel altert (17.12.2026)

*„Name the thing nobody has time for and I'll build it, free"* war seine eigene
Zeile vom 17.11. Heute: *„viel zu ankriecherisch, viel zu low status."*

**Eine Wendung, die dreimal funktioniert hat, wird beim vierten Mal geprüft,
nicht abgerufen.** Die Prüffrage: steht er gegenüber diesem Empfänger höher
oder tiefer? Gegenüber einem Gatekeeper, bei dem er Schlange steht, trägt ein
Angebot. Gegenüber jemandem, dessen Programm er selbst durchlaufen hat, wird
daraus eine **Ansage**: was er tun wird, nicht was er anbietet.

## Holen oder fragen — aber nie annehmen (17.12.2026)

| Art der Tatsache | Was zu tun ist |
|---|---|
| nachschlagbar (Zahlen, Fäden, Daten, Seiten, Kalender, fremde Zweige) | **holen** — ihn zu fragen ist Faulheit |
| nur bei ihm (was in einem Raum geschah, warum etwas scheiterte, was ihm jemand mündlich sagte) | **fragen, bevor der Satz geschrieben wird** |

**Prüffrage vor jedem Satz:** kann ich das nachsehen? Wenn nein und der Satz
hängt daran — fragen, vorher.

**Harte Grenze:** kein Satz in einem Entwurf steht auf einer Annahme über sein
Leben. Eine markierte Annahme unter dem Entwurf ist keine Lösung; er liest den
Entwurf. Entweder der Satz bekommt die Tatsache, oder er wird nicht
geschrieben.

## Ein zurückgewiesener Satz ist tot (17.12.2026)

Weist er einen Satz als falsch oder nicht seinen Stil zurück, ist der Satz
**endgültig raus** — auch wenn er später in einem Dokument oder Screenshot von
ihm wieder auftaucht. Dort steht er meist nur, weil er die Stelle noch nicht
überschrieben hat. Vor dem Übernehmen prüfen: **von wem stammt der Satz
ursprünglich?**

**Dazu:** „stell nichts um" heißt nicht „behalte alles". Eine
Strukturanweisung hebt eine inhaltliche Streichung nicht auf.

## 20.12.: was ein Foto trägt — und was nicht
Zweimal hintereinander habe ich aus einem Handyfoto behauptet, welche
Kontrollleuchte an einer Maschine leuchtet, und zweimal hat er mich korrigiert:
*„Nein der mittlere ist nicht an, siehst du doch"* und *„Die orange Lampe ist
nicht an."* Eine kleine farbige LED sieht an und aus auf einem Foto fast gleich
aus — die orange Linse ist auch unbeleuchtet bernsteinfarben, und Reflexionen
tun den Rest. **Form, Beschriftung und Bauart sind aus einem Bild sicher
ablesbar; der Zustand einer kleinen Anzeige nicht.** Wer eine Empfehlung auf so
eine Lesung stützt, baut sie auf Sand — und merkt es nicht, weil die
Fehllesung sich genauso sicher anfühlt wie die richtige. Also: entweder fragen,
oder die Empfehlung so formulieren, dass sie die Angabe nicht braucht.
→ betrifft: alle, besonders thumbnails und content-*, die an Standbildern messen
