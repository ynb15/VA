# Rick Strassman — fünf Shorts, Schnitte fertig (28.11.)

**Short 1 ist gebaut** (28.11., 53,03 s) — Liste in
`video/shorts/YNB Podcast Rick Strassman Jealousy Envy-liste.txt`,
Plan in `video/plaene/rick-jealousy-envy-plan.json`.
Die anderen vier sind geschnitten, aber nicht gebaut.

Der Drive-Abruf ist gelöst: die Drosselung war zeitabhängig, nicht
größenabhängig, und `drive_fenster.py` regelt die Stückgröße jetzt selbst
(609 MB in 56 s, 16-MB-Stücke). Siehe `lernen/content-shorts-2.md`.

Alle Zeiten sind **Rohzeit des 15,5-GB-Masters** vom 29.09. (7252 s), aus
`strassman-roh.transkript.json` (Zweig `claude/content-cinematic`).

Rechenweg für jede Länge: Rohzeit ÷ Tempo 1,2 + Outro 3,8 s. Alles muss
unter 60 s bleiben, sonst sperrt YouTube bei Musik.

| | Short | Rohzeit | fertig |
|---|---|---:|---:|
| 1 | **Jealousy vs. Envy** | 66,5 s | **59,2 s** |
| 2 | **Enlightenment** | 54,3 s | **49,1 s** |
| 3 | **Die Zahl 49** | 58,5 s | **52,6 s** |
| 4 | **Warum ich den Buddhismus aufgab** | 58,6 s | **52,6 s** |
| 5 | **What do you believe in** | 60,5 s | **54,2 s** |

Vier von fünf hat er selbst in seinem Vorbereitungsdokument markiert
(`13 YNB Podcast: Rick Strassman`).

---

## 1 · Jealousy vs. Envy — „1:30h Short: Jealousy vs. Envy"

| # | von | bis | s | wer | Text |
|---|---|---|---:|---|---|
| 1 | 5373,8 | 5383,85 | 10,1 | **Du** | „…between jealousy and envy. I thought that they were of the same cloth. How do you differentiate them nowadays?" |
| 2 | 5392,37 | 5403,77 | 11,4 | **Rick** | „Jealousy is you want something that somebody has. An envy is the wish to destroy that good thing that somebody has." |
| 3 | 5403,77 | 5414,29 | 10,5 | **Rick** | „It's along the lines: if I can't have it, nobody will — as opposed to jealousy, which is I want that thing. And once you've got that thing, you're happy." |
| 4 | 5426,12 | 5436,12 | 10,0 | **Du** | „If I translate it into the German language, jealousy means kind of something like… **ambition addiction**" |
| 5 | 5436,88 | 5446,80 | 9,9 | **Du** | „…which I would translate into some kind of drive — like if I'm jealous at you, it can give me the fuel to…" |
| 6 | 5449,12 | 5463,68 | 14,6 | **beide** | „…pursue what you have achieved." — „Right. And envy is a much more destructive force. It's like a distillation of anger." |

**Der Dreh:** Rick definiert — Eifersucht *will haben*, Neid *will
zerstören*. Du drehst es ins Deutsche: *Eifersucht* als Eifer plus Sucht,
ein Antrieb. Das ist die Pointe und steht am Ende.

**Raus:** Fehlstart „what is the difference between anger?" · 9,6 s Pause ·
Versprecher „jealousy, I'm an envy" · unverständlich „And the rather
focuses on" · Anlauf „Like dichotomy is like…" · Ausklang.

**Vorbehalt erledigt (28.11.).** Am Bild nachgemessen, Wortzeiten aus
Whisper mit `word_timestamps`: der Fehlstart ist „I mean between, you know,
between, you know" von 5365,00 bis 5373,90. Das erste saubere Wort ist
**„jealousy" bei 5373,90** — die Schätzung lag 0,10 s daneben. Alle sechs
Grenzen sind jetzt gemessen, der größte Versatz zur Schätzung war 0,62 s
(Ende Stück 4). Die endgültigen Grenzen stehen in der Liste.

**Beim Bauen kam dazu:** der Master ist mehrkamerig. Im Fenster liegen
sechs Einstellungen (Schnitte bei 5387,20 / 5405,07 / 5421,70 / 5424,53 /
5460,10). Drei Kameras: Rick-Nah, YNB-Nah, Totale. Der Beschnitt auf den
Kasten muss deshalb **pro Einstellung** sitzen, nicht pro Sprecher — aus
sechs Textstücken wurden sieben Bildstücke.

---

## 2 · Enlightenment — „31:31 Enlightenment Short"

| # | von | bis | s | wer | Text |
|---|---|---|---:|---|---|
| 1 | 1885,31 | 1897,07 | 11,8 | **Rick** | „The most important stage in Buddhist training is what's called bodhicitta, which is the flash that you could be enlightened — that there is the possibility of enlightenment." |
| 2 | 1897,07 | 1902,20 | 5,1 | **Rick** | „And I think a lot of people get that on psychedelics." |
| 3 | 1908,15 | 1917,55 | 9,4 | **Rick** | „It shows you that there's another level of reality that's right in front of you. If you just change your perspective." |
| 4 | 1930,91 | 1936,51 | 5,6 | **Rick** | „The Dalai Lama wrote a book called *A Flash of Lightning*, and it's all about bodhicitta." |
| 5 | 1949,55 | 1961,00 | 11,5 | **Du** | „I'm convinced that enlightenment isn't a final state we achieve after decades of sitting in Lotus position, but it's accessible in everyday life." |
| 6 | 1971,38 | 1976,42 | 5,0 | **Du** | „And we can tap into moments of enlightenment." |
| 7 | 1977,70 | 1979,58 | 1,9 | **Rick** | „Yeah, I think that's true." |
| 8 | 1979,78 | 1983,78 | 4,0 | **Rick** | „DT Suzuki used to talk about **the little moments that make us dance**." |

**Der Schluss trägt ihn.** „The little moments that make us dance" ist das
letzte Bild — danach kommt nichts mehr.

---

## 3 · Die Zahl 49 — „1:01:15 The Crazy Meaning Behind Number 49"

| # | von | bis | s | wer | Text |
|---|---|---|---:|---|---|
| 1 | 3670,96 | 3673,56 | 2,6 | **Du** | „That's a big number actually in quite a few traditions. Talk to me about that." |
| 2 | 3674,56 | 3687,44 | 12,9 | **Rick** | „49 days is when the Tibetans think the soul of the departed enters a new body." |
| 3 | 3833,76 | 3854,24 | 20,5 | **Rick** | „When I was taking my embryology class in medical school, I learned that **49 days of fetal life** is when the first appearance of pineal tissue makes its appearance…" |
| 4 | 3854,24 | 3860,64 | 6,4 | **Rick** | „…as also when the differentiation of the gonads into female and male occurs." |
| 5 | 3907,36 | 3923,50 | 16,1 | **Rick** | „Later on I learned that **49 days elapsed between the Exodus from Egypt and the Revelation on Mount Sinai**." |

**Tod → Zeugung → Exodus**, genau die drei, die er in seinem Dokument
genannt hat. Zwischen Stück 2 und 3 liegen im Master zweieinhalb Minuten:
draußen heulen Sirenen, das Gespräch kippt auf Fentanyl in Albuquerque und
kommt erst bei 3825 zurück („But going back to the notorious number 49").
Der Sprung ist im Short unsichtbar, weil beide Stücke Rick in derselben
Einstellung zeigen — **am Bild zu prüfen**.

---

## 4 · Warum ich den Buddhismus aufgab — „1:20h Clip"

| # | von | bis | s | wer | Text |
|---|---|---|---:|---|---|
| 1 | 5106,95 | 5114,51 | 7,6 | **Rick** | „Once I began writing about these things, I was subject to an inquiry, like a board of inquisition." |
| 2 | 5119,11 | 5128,87 | 9,8 | **Rick** | „Personal letters I'd written to monks surfaced, which were kind of embarrassing." |
| 3 | 5128,87 | 5135,83 | 7,0 | **Rick** | „And it was determined that I was **selling the wine of delusion**, which is against the precepts." |
| 4 | 5135,83 | 5141,31 | 5,5 | **Rick** | „So I said, well, maybe I should look elsewhere." |
| 5 | 5141,31 | 5148,63 | 7,3 | **Rick** | „But it was quite painful, because they had basically **saved my life** and had anchored me for a long, long time." |
| 6 | 5213,75 | 5226,67 | 12,9 | **Rick** | „And I said, I've had it with Eastern religion… so I gravitated towards the small Jewish section of the bookstore." |
| 7 | 5238,51 | 5247,03 | 8,5 | **Rick** | „And I thought, well, **if anybody is feeling envy and anger and rage and jealousy, it's me**." |

**Kalter Einstieg** auf „board of inquisition", kein Vorlauf. Endet auf dem
Geständnis — und das ist zugleich die Brücke zu Short 1.

---

## 5 · What do you believe in — „1:41h → Short"

| # | von | bis | s | wer | Text |
|---|---|---|---:|---|---|
| 1 | 6082,73 | 6085,93 | 3,2 | **Du** | „What do you believe in, after all?" |
| 2 | 6085,93 | 6092,80 | 6,9 | **Rick** | „I think there is a God who created and sustained cause and effect." |
| 3 | 6111,77 | 6135,09 | 23,3 | **Rick** | „I was struggling — what is God? Who is God? Is God like a male? Is God jealous? Is God petty? Does God want people to suffer? What's reward and punishment? All those things that are front and center in the text." |
| 4 | 6135,09 | 6148,00 | 12,9 | **Rick** | „So I used my understanding of **karma, cause and effect**, as a way to get a foothold in an understanding of God." |
| 5 | 6150,81 | 6155,01 | 4,2 | **Du** | „Karma implies good and evil, right?" |
| 6 | 6155,01 | 6165,01 | 10,0 | **Rick** | „Well, it implies **cause and effect**. Things are the way now because of how things were before. Things will be in the future because of how things are now." |

Stück 3 ist die Kette der Fragen — sie trägt den Short und braucht keine
Kürzung, die Wiederholung *ist* der Effekt.

---

## Format

Ich nehme den **Kasten** wie bei Ken: 980×980 bei 50/470, silberne Schrift
links unten, geschwungene Kursive auf den Schlagwörtern, Fotoblitze nur auf
den Sprecherwechseln. Zwei Sprecher ohne B-Roll tragen das Format gut.

Falls Du den schlichten Stand willst (randlos, Versalien, gelbes
Aktivwort) — ein Durchlauf je Short.

## Was fehlt: das Bild

Drive liefert „Quota exceeded" **als HTTP 200 mit 2040 Bytes HTML**, nicht
als Fehlercode. Gemessen am Master:

| Stückgröße | bedient |
|---|---|
| 64 KB | 3/3 |
| 256 KB | 2/3 |
| 1 MB | 3/3 |
| 4 MB | 1/3 |
| 16 MB | **0/3** |

`drive_fenster.py` daraufhin umgebaut: Stückgröße 16 MB → 1 MB, plus acht
Wiederholungen mit wachsender Wartezeit. Half zunächst und kippte dann auch
bei 1 MB. **Der zweite Master (28,2 GB, vom 27.11.) wird ebenso abgelehnt.**
Also das kontoweite Tageslimit, nicht die Datei. Google setzt es nach rund
24 Stunden zurück. Weiteres Anklopfen macht es schlimmer.

**Sobald ein Abruf durchgeht**, sind das fünf Fenster von je rund 220 s —
zusammen etwa 2,3 GB statt 15,5. Die Schnitte stehen, der Rest ist
Handwerk.

## Was zu klären ist

**Es gibt zwei Master.** Meine Zeiten stammen aus dem 15,5-GB vom 29.09.
Seit dem 27.11. liegt `YNB Podcast Rick Strassman(1).mp4` mit **28,2 GB**
daneben. Gleicher Schnitt in höherer Qualität — dann stimmen die Zeiten;
anderer Export — dann nicht. Wird am Anker nachgemessen, sobald es geht.

## Noch nicht geschnitten

Aus seinem Dokument, für später: `bis 7:50` How I became the DMT Professor ·
`bis 14:41` I Was Psychotically Depressed · `23:30–27:00` How My First DMT
Trip Made Me Become The DMT Professor · `32:00–41:41` How Terence McKenna
and I Tricked The War on Drugs · `bis 47:53` How DMT Was Discovered ·
`1:11–1:20h` What Nobody Tells You About Judaism
