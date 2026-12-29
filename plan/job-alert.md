# Job-Alert — sechs Firmen, dienstags

**Sein Auftrag vom 01.12.2026:** *„Ich möchte, dass du einen Alert einstellst,
dass du wöchentlich dienstags checkst, ob es bei diesen Firmen neue Jobs gibt,
die auf mich passen."*

**Geplante Aufgabe:** `trig_01PfsqRzi1z8DESuUoH8f96h` · `CRON_TZ=Africa/Johannesburg 40 8 * * 2`
(dienstags 08:40 Kapstadt), feuert in Alfreds Session.

---

## Die sechs

| Firma | Karriereseite | Vorgeschichte |
|---|---|---|
| **Singita** | `singita.com/careers/` | **Von ihm genannt, keine Vorgeschichte im Postfach.** Luxus-Conservation/Safari, Südafrika. |
| **Viva con Agua** | `vivaconagua.org` | Keine Bewerbung im Postfach gefunden. NGO, Wasser, Hamburg. |
| **Mindbloom** | `mindbloom.com` | **Beworben Jul/Aug 2026** — Dylan Beynon am 10.08.: *„This won't be a fit for any open roles we have right now"*. Also: nur **neue** Ausschreibungen melden. |
| **Modern Wisdom** | `chriswillx.com` | **Beworben 20.02.2026** (Social Media Manager). Gabby Ianniello am 10.11.: *„currently on pause with anything that's NOT our usual podcast operation"*, will ihn *„keep in mind in the new year"*. |
| **Diary of a CEO** | `flightstory.com` | **Zwei Bewerbungen** (03.03. Senior Guest Strategist, 22.05. Head of Community) plus vier Follow-ups am 25.11. Offen. |
| **The Man Cave** | `ethicaljobs.com.au` (Mitgliedsseite) | **Neu seit 21.12.** Beworben 10.12. bei Angela Gaylard, seitdem keine Antwort. Melbourne, Schulprogramme. |
| **Tomorrow Man** | `tomorrowman.com.au/careers` + `ethicaljobs.com.au` | **Neu seit 21.12.** Nimmt laut eigener Seite ein **Video-Intro auf Verdacht** an, auch ohne offene Stelle. |
| **The School of Life** | `theschooloflife.com/jobs/` | **Neu seit 29.12.** Von ihm genannt: *„Bitte School of Life in die weekly Job Suche mit reinnehmen"*. London, Philosophie und Lebenskunst, Kurse und Buecher. Keine Vorgeschichte im Postfach. |
| **Art of Mondays** | **Domain unbekannt** | **Achtung:** laut eigener Korrektur im Repo kein Arbeitgeber, sondern *Evans Newsletter*, den er sich selbst weiterleitet. **Ich brauche von ihm die Domain oder die Bestätigung, dass dort überhaupt Stellen ausgeschrieben werden.** |

**Netzfreigabe The School of Life:** am 29.12. aufgenommen — `theschooloflife.com`,
`www.theschooloflife.com`, `challenges.cloudflare.com`. **Reicht trotzdem nicht:**
die Seite steht hinter einem Cloudflare-Bot-Check, der ueber eine wechselnde
Unterdomaene laeuft (`brunhild.challenges.cloudflare.com` am 29.12.). Ein
reiner Abruf gibt 403, und auch mit Playwright bleibt die Pruefseite stehen.
**Verfahren bis auf weiteres:** Websuche auf die Domain beschraenkt, wie bei
EthicalJobs. Wer das direkt abrufen will, braucht eine Platzhalterfreigabe
fuer `*.challenges.cloudflare.com` — die stellt er selbst in den Einstellungen
ein, dieses Werkzeug nimmt keine Platzhalter.

**Netzfreigabe:** am 01.12. aufgenommen — `singita.com`, `www.singita.com`,
`vivaconagua.org`, `www.vivaconagua.org`, `mindbloom.com`, `www.mindbloom.com`,
`chriswillx.com`, `flightstory.com`, `www.flightstory.com`. Ohne sie scheiterte
jeder Abruf an der DNS-Auflösung.

---

## Was „passt auf mich" heißt — aus seinen eigenen Bewerbungen abgeleitet

**Seine Selbstbeschreibung**, wörtlich aus der Salt-Escapes-Mail vom 15.09.:
*„former college athlete, personal trainer, yoga teacher, community builder and
marketing strategist"* · *„Marketing is my craft. Community is where I come
alive."* · *„Launches, storytelling, CRO, paid acquisition, content creation —
you name it, I've done it."*

**Trifft zu:**
- Marketing in Verantwortung: Head of / Lead / CMO in kleinen Teams. **Er war
  sieben Jahre die ganze Abteilung**, nicht ein Rädchen darin.
- Copywriting, Launches, E-Mail und Retention, Brand und Storytelling.
- Community: Community Lead/Manager, Host, Facilitator, Chapter Host,
  Retreat Host.
- Podcast und Kanal: Producer, YouTube, Gäste-Strategie, Head of Community.
- **Ort:** remote, Kapstadt, oder reisend. London und Sydney hat er bei Salt
  selbst in Kauf genommen.
- **Mission:** Psychedelika, persönliche Entwicklung, Sinn, Männerarbeit,
  Reisen und Conservation, Wasser und Tiere.
- Deutsch und Englisch.

**Trifft nicht zu, nicht melden:**
- Reine Performance- oder Paid-Media-Rollen ohne Mission.
- B2B-SaaS, Enterprise, Agentur-Account-Management.
- Rollen, die ab Tag eins ein bestehendes Team in einem Büro brauchen, das er
  nicht erreicht.
- Praktika und Junior-Rollen.

---

## Ablauf je Dienstag

1. Jede der sechs Karriereseiten abrufen. **Scheitert ein Abruf, das sagen** —
   nicht raten, ob dort nichts ausgeschrieben ist.
2. Gegen `plan/job-alert-gesehen.md` abgleichen: **nur neue Ausschreibungen
   melden**, nicht die, die letzte Woche schon dastanden.
3. Jede neue Stelle gegen die Liste oben prüfen. **Passt sie nicht, fällt sie
   raus und wird trotzdem in `-gesehen.md` eingetragen**, damit sie nicht
   jede Woche neu geprüft wird.
4. **Im Chat nur, was passt** — Titel, Firma, Ort, Link, und in einem Satz,
   warum es passt. Passt nichts, steht im Chat nichts.
5. `plan/job-alert-gesehen.md` nachziehen, committen, pushen.

**Nichts geht raus.** Keine Bewerbung, keine Registrierung, kein Formular —
auch nicht in seinem Namen.

---

## Salt Escapes — die Rollen, gelesen am 03.12.2026

`salt-escapes.com/team/careers` leitet auf `salt-escapes.com/careers` um. Elf
offene Rollen, jede unter `/careers/<name>`: `chef`, `coach`, `host`,
`marketing-lead`, `product-development-executive`, `retreat-team-manager`,
`social-media-manager`, `ugc-content-creator`, `videographer`,
`yoga-instructor`.

**Er hat sich auf zwei beworben: `marketing-lead` und `host`** (seine Angabe
vom 03.12.). **Auf beide kam keine Bestätigungsmail.**

**Was die Host-Bewerbung verlangt:** CV · *„Your main social link (so we can
see how you show up)"* · ein paar Zeilen Erfahrung · **ein 2–3-Minuten-Video**.
**Ablauf:** Bewerbung → Recruitment Day in Person in **London, Okt/Nov** →
**Academy April/Mai** (4 Tage, 3 Nächte) → erste Retreats ab Sommer, mit
garantierter Mindestzahl. *„We review applications in windows, so you join the
next one after you apply."*

**Für den Dienstagslauf:** Salt Escapes steht nicht auf der Sechserliste, aber
`salt-escapes.com` ist freigegeben, und `/careers` ist die einzige Quelle —
Mikes eigener Hinweis vom 03.10. Drei der elf Rollen passen auf sein Profil,
ohne dass er sie beworben hätte: `social-media-manager`,
`ugc-content-creator`, `retreat-team-manager`. **Nicht gemeldet, nur notiert**
— er hat nicht darum gebeten.
