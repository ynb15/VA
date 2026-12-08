# Tagesdurchgang 08.12.2026, 15:54 Kapstadt

## Teil 1 — Post und Kalender

**Eine Sache braucht ihn:** YouTube hat heute 13:14 UTC den Short
`33gfPjTqIxQ` („YNB Podcast David Sutcliffe Lines On The Nature Of Daylight 1")
**global gesperrt**. Rechteinhaber UMG, Typ Audio, Titel *On the Nature of
Daylight* (Max Richter u. a.). Das ist die **sechste** Sperre bei sechs
Hochladungen mit Musikbett.

Sonst im Posteingang seit 06.12. nichts, was ihn heute anfassen muss: Newsletter
(Boyd Varty, Arthur Brooks, Peterson Academy, Viva con Agua, ATX Writing Club),
eine Stripe-Quittung, eine Canva-Kommentarmeldung zu „YNB Podcast Matt Defina".
**Angela Gaylards Mail vom 07.12. 23:47 steht weiter ungelesen im Posteingang** —
die Mappe dazu ist in Arbeit (Deckblatt, Anschreiben, Testimonials liegen).

Kalender: Token weiter abgelaufen, kein Abruf. Nicht erneut versucht.

## Teil 2 — Contentplan

`bin/plan-pruefen.py`:
- Heute raus: Short, **Zustand „er sagt an"**.
- Keine Frist in den nächsten drei Tagen.
- Angehalten: **Marian Goodell** bis 31.12.2027 (seine Ansage 26.11.), **Matt
  Defina** bis 31.12.2026 (seine Ansage 16.11.).
- **Vorrat 0** — Zahl, keine Meldung; er sagt an, was rausgeht (16.11.).

**Ausgelöst:** `trig_01JubnCHWzeJ4MqxUwzQ1JPa` an **content-gastauftritte**
(`session_01YTs5D1g2jbQmSNEd2Fcg7h`), Lauf 13:59 UTC. Auftrag: die gelöschte
„Mom's Got Work"-Fassung zurückholen oder neu rendern, zusätzlich eine Fassung
ohne Bett, und in den Lernkanal schreiben. Der Zweig hatte um 12:27 Kapstadt
gemeldet, er habe die Daylight-Fassung geliefert **und die Mom's-Got-Work-Fassung
gelöscht** — 47 Minuten vor der Sperre.

## Teil 3 — Lernkanal

`bin/lernen-sammeln.sh`: ein Zweig hat geschrieben (**youtube-manager**, 7
Commits), zwei haben gearbeitet und nichts geschrieben
(**content-gastauftritte** 3 Commits, **content-shorts-2** 2 Commits). Die
Erinnerung an content-gastauftritte hängt im Auftrag oben mit drin.

**Ausgabe 71** geschrieben, fünf Einträge: die sechste Musiksperre, seine Regel
zu ungeraden Bullet-Zahlen, vier Sorten Füllsatz, das Muster im freigestellten
Logo, der vermessene Kreisausschnitt.

## Teil 4 — Board

**Wieder zurückgestellt.** Er arbeitet seit dem Morgen an der Man-Cave-Mappe
(Frist COB Freitag 11.12.); das Board anzufassen hätte heute nichts geändert,
was er anfassen muss. Gleiche Entscheidung wie am 07.12., und sie steht hier,
damit sie nicht unbemerkt zur Gewohnheit wird.

## Was heute sonst lief (nicht Teil des Durchgangs)

Man-Cave-Mappe: Deckblatt in dritter Fassung mit den echten Logos, Seite 2
(Anschreiben) in sechs Durchgängen nach seinen Korrekturen, Seite 5
(Testimonials) neu. Zwei Rügen von ihm: eigener Text statt seines eigenen
Wortlauts im Anschreiben, und die GM-Entscheidung vom 07.12. bei der
Gabby-Mail wieder fallengelassen.

## Nachtrag 16:12 Kapstadt — Antwort von content-gastauftritte

Beide Fassungen liegen bei ihm: **ohne Bett seit 12:27** (dieselbe Datei wie die
Grundfassung), **mit „Mom's Got Work" seit 16:02** (69,00 s, Bett −13,9 dB unter
der Stimme, Spitze −5,7 dBFS). Die gesperrte Daylight-Datei wurde nicht
gelöscht. Nichts ging raus.

**Die harte Tatsache aus der Wiederherstellung:** `video/shorts/*.mp4` ist
gitignoriert, die gelöschte Fassung war nie in git. Ein gelöschter Render ist
endgültig weg. Der Zweig hat es in seinen Kanal geschrieben (`75351c9`), die
Einsammlung morgen 06:40 holt es.

**Bewusste Abweichung:** neu gebaut wurde die ungeschnittene 69-s-Fassung, nicht
die gelöschte 53-s-Fassung — seine Ansage von heute 12:0x *„ich will die
ungeschnittene Variante"*. Die 53 s sind auf Zuruf in zehn Minuten da.
