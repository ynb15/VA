# Job-Alert — gesehene Ausschreibungen

Jede Stelle, die der Dienstagslauf einmal geprüft hat, steht hier — **auch die,
die nicht passen**, damit sie nicht jede Woche neu geprüft werden.
Ablauf: `plan/job-alert.md`.

## Lauf 1 — Di 08.12.2026, 06:40 Kapstadt

| Firma | Stelle | Ort / Rahmen | Urteil |
|---|---|---|---|
| Viva con Agua | **Senior PR Manager\*in (m/w/d)** | Hamburg (hybrid), ab 20 Std./Woche, ab sofort | **gemeldet** |
| Viva con Agua | Project Manager\*in Data Fundraising & CRM (m/w/d) | Hamburg (hybrid), ab 20 Std./Woche | fällt raus — Daten/CRM-Projektarbeit, keine Marketing- oder Community-Verantwortung |
| Modern Wisdom | **General Manager** (aus dem 3MM-Newsletter vom 07.12., nicht von einer Karriereseite) | nicht genannt · Bewerbung an `hello@chriswillx.com` | **gemeldet** — Entwurf liegt seit 07.12. |
| Singita | Farm Manager · Distribution Coordinator · Commercial Systems & Training Lead · Environmental Manager · Technical Services Manager · Executive Chef · Lodge Manager · Assistant Head Homekeeper · Lodge Anchor/Duty Manager · Camp Manager | Südliches Afrika | **alle zehn fallen raus** — reine Lodge- und Betriebsrollen, keine Marketing-, Content- oder Community-Verantwortung |

### Abrufe, die gescheitert sind — nicht als „nichts offen" auslegen

| Firma | Was passiert ist |
|---|---|
| **Mindbloom** | `mindbloom.com/careers` lädt (HTTP 200), der Abschnitt „Open roles" ist aber leer: im Quelltext steht *„Loading open roles"*, und auch nach dem Rendern mit Playwright und 5 s Wartezeit erscheint keine einzige Stelle. **Ob dort etwas offen ist, weiß ich nicht.** |
| **Diary of a CEO / Flight Story** | `flightstory.com/careers` gibt **404**, und auf der Startseite steht **kein einziger** Link mit „career", „job", „work", „join" oder „hiring". **Karriereseite nicht gefunden.** |
| **Art of Mondays** | `artofmondays.com` enthält keine Stellen. Die Work-With-Us-Seite, die er am 01.12. geschickt hat, liegt auf **`artofmondays.notion.site`** — dieser Host ist **weiterhin nicht freigegeben**, seit dem 01.12. offen. |

### Was ich daraus für den nächsten Lauf mitnehme

- **Modern Wisdom hat keine Karriereseite.** Die GM-Stelle stand in einer
  Klammer mitten im Newsletter. **Künftig den 3MM lesen, nicht `chriswillx.com`
  abrufen** — dort steht nur das Podcast-Archiv.
- **Viva con Agua braucht Playwright**, die Stellenliste wird nachgeladen.
- **Singita listet zehn Rollen offen auf der Seite**, reiner HTML-Abruf reicht.

## Lauf 2 — Di 15.12.2026, 08:45 Kapstadt

| Firma | Stelle | Ort / Rahmen | Urteil |
|---|---|---|---|
| Viva con Agua | **Key Account Festivals & Volunteering (m/w/d)** | Hamburg, Vollzeit, ab sofort | **gemeldet** — Festivals und Ehrenamt ist Community-Arbeit, und Wasser steht auf seiner Missionsliste |
| Viva con Agua | Global Compliance & Data Protection Officer (m/w/d) | Hamburg, 30 Std./Woche, ab Februar 2027 | fällt raus — Compliance und Datenschutz |
| Mindbloom | **Psychedelic Guide (Integration Coach)** | United States – Remote, Part Time | **gemeldet** — Facilitation in seiner Missionsfläche, und er hat bei Unlock Your Self Hunderte Klienten durch Integration begleitet. **Vorbehalt:** US-Remote, also mit Arbeitserlaubnis; das O-1 ist ein Plan, keine Tatsache |
| Mindbloom | Psychiatric Clinician – All States (PMHNP/PA) · Collaborating Psychiatrist – All States · Psychiatric Clinician (PMHNP) Missouri · Psychiatrist – TMS (Austin) · Psychiatric Clinician (PMHNP/PA) Virginia · Psychiatric Clinician (PMHNP/PA) North Carolina | United States – Remote, Part Time | fallen raus — approbierte Klinikrollen |
| Mindbloom | Recruiter · „Don't See Your Role? Apply Here!" | United States – Remote, Full Time | fallen raus — Recruiting bzw. Initiativbewerbung |
| Singita | Payroll Administrator · Payroll Team Leader · Financial Administrator · Senior Sous Chef · Pastry Head Chef (Grumeti) · Head Chef (Grumeti) · Head Chef (Sabi Sand) · Senior Sommelier · Pastry Head Chef (Okavango) · Wellness Therapist | südliches Afrika | fallen raus — Lohnbuchhaltung, Küche, Service, Wellness |
| Singita | **Design Coordinator** | South Africa – Remote | fällt raus — die Seite beschreibt Gestaltung *„with sensitivity, beauty, and respect for the pristine natural environments in which our lodges exist"*, also Lodge-Design, kein Marketing. **Trotzdem notiert**, weil remote in Südafrika bei Singita selten ist |

**Nicht mehr ausgeschrieben** gegenüber Lauf 1: Singita *Commercial Systems & Training Lead*.

### Abrufe

| Firma | Stand |
|---|---|
| **Mindbloom — gelöst** | Die Liste wird von **`api.gem.com`** nachgeladen; der Host war gesperrt, deshalb stand dort seit dem 08.12. nur „Loading open roles". Am 15.12. freigegeben, seitdem lesbar — **neun Stellen**, gerendert mit Playwright. Reiner HTML-Abruf reicht weiterhin nicht. |
| **Diary of a CEO / Flight Story** | unverändert: `flightstory.com/careers` gibt **404**, keine Karriereseite auffindbar. |
| **Modern Wisdom** | kein neuer 3MM im Postfach der letzten acht Tage. Die GM-Stelle vom 07.12. ist weiter die einzige. |
| **Art of Mondays** | unverändert: `artofmondays.notion.site` **nicht freigegeben**, offen seit dem 01.12. |

## Lauf 3 — Di 22.12.2026, 06:45 Kapstadt

| Firma | Stelle | Ort / Rahmen | Urteil |
|---|---|---|---|
| Viva con Agua | **Project Manager*in Data Fundraising & CRM (m/w/d)** | Hamburg (Hybrid), ab 20 Std./Woche, ab sofort | **gemeldet** — Data Fundraising und CRM ist seine eigene Handschrift unter anderem Namen: Funnel, E-Mail, Retention, CRO. Wasser steht auf seiner Missionsliste, Hamburg steht auf seinem CV |
| Singita | fünfzehn Rollen, **alle schon aus Lauf 1 oder 2 bekannt** | südliches Afrika | nichts Neues |
| Mindbloom | neun Rollen, **identisch mit Lauf 2** | United States – Remote | nichts Neues |
| Modern Wisdom | kein neuer 3MM im Postfach der letzten neun Tage | — | nichts Neues |

**Nicht mehr ausgeschrieben** gegenüber Lauf 2: Singita *Financial Administrator*,
*Farm Manager*, *Commercial Systems & Training Lead*, *Technical Services Manager*.

### Abrufe

| Firma | Stand |
|---|---|
| **Diary of a CEO / Flight Story — geklärt, kein Abruffehler mehr** | `flightstory.com/careers` leitet auf `www.flightstory.com/careers` um, und **dort steht „Page Not Found"**. Die Startseite lädt sauber (140 KB) und enthält **keinen einzigen** internen Link auf Karriere, Jobs, Rollen oder Beitritt — nur `/contact-us`. Dritter Lauf mit demselben Ergebnis. **Das ist kein gescheiterter Abruf, sondern der Befund: Flight Story schreibt öffentlich nicht aus.** Künftig nur noch einmal im Monat nachsehen. |
| **Viva con Agua** | gerendert mit Playwright, drei Positionen lesbar. Reiner HTML-Abruf reicht weiterhin nicht. |
| **Mindbloom** | gerendert mit Playwright, neun Rollen über `api.gem.com`. Unverändert. |
| **Art of Mondays** | unverändert: `artofmondays.notion.site` **nicht freigegeben**, offen seit dem 01.12. |
| **EthicalJobs — neu im Auftrag seit dem 21.12.** | The Man Cave und Tomorrow Man, auf seine Ansage: *„kannst du bei Ethical Jobs ab sofort auch … in deinen regelmäßigen Job Dings reinschauen."* Am 21.12. geprüft: **nichts Passendes offen.** Bei Man Cave ist die jüngste 2026er Anzeige *Evaluations Coordinator* vom 16.06., die Facilitator-Anzeigen sind abgelaufen; bei Tomorrow Man eine Sydney-Anzeige vom 24.07.2025 ohne Schlussdatum. Methode im Handbuch unter dem 21.12.: Websuche auf die Domain beschränken, die Mitgliedswurzeln geben 404 und die Seitensuche filtert nicht. |

## Lauf 4 — Di 29.12.2026, 08:45 Kapstadt

| Firma | Stelle | Ort / Rahmen | Urteil |
|---|---|---|---|
| Singita | **Tailored Advisor** | Cape Town, Südafrika | fällt raus — Betreuung von Travel Advisors weltweit plus Umsatzverantwortung, also Reiseverkauf und Account-Betreuung. **Trotzdem notiert**, weil Kapstadt |
| Singita | **Reservations Consultant** | Cape Town, Südafrika | fällt raus — Buchungsabwicklung. **Notiert**, weil Kapstadt |
| Singita | siebzehn weitere Rollen, alle aus Lauf 1 bis 3 bekannt | südliches Afrika | nichts Neues |
| Viva con Agua | drei Positionen, identisch mit Lauf 3 | Hamburg | nichts Neues |
| Mindbloom | neun Rollen, identisch mit Lauf 2 und 3 | United States – Remote | nichts Neues |
| EthicalJobs | Man Cave und Tomorrow Man, jüngste Anzeige weiter vom 21.07.2025 | Melbourne / Sydney | nichts Neues |

**Nichts gemeldet.** Die beiden neuen Singita-Rollen sind Verkauf und
Reservierung, nicht Marketing oder Community.

### Abrufe

| Firma | Stand |
|---|---|
| **Singita** | reiner HTML-Abruf, HTTP 200, neunzehn Rollen lesbar. |
| **Viva con Agua** | mit Playwright gerendert, drei Positionen. Reiner Abruf reicht weiterhin nicht. |
| **Mindbloom** | mit Playwright gerendert. **Neu:** der Cookie-Banner muß erst weggeklickt werden (`Reject all`), sonst bleibt der Rollenabschnitt leer; danach neun Rollen. `api.mindbloom.com` ist gesperrt, für die Liste aber nicht nötig. |
| **Modern Wisdom** | kein neuer 3MM im Postfach der letzten acht Tage. |
| **Flight Story** | diese Woche nicht abgerufen — seit dem 22.12. auf monatlich gestellt, nächster Blick um den 22.01. |
| **Art of Mondays** | unverändert: `artofmondays.notion.site` **nicht freigegeben**, offen seit dem 01.12., das sind achtundzwanzig Tage. |

### Nachtrag zu Lauf 4 — The School of Life, neu im Auftrag am 29.12.

Auf seine Ansage: *„Bitte School of Life in die weekly Job Suche mit
reinnehmen: https://www.theschooloflife.com/jobs/"*.

Erster Abruf am 29.12.: **nicht lesbar.** Hosts sind freigegeben, die Seite
steht aber hinter einem Cloudflare-Bot-Check mit wechselnder Unterdomaene.
Ueber die Websuche: die Stellenseite sagt laut Schnappschuss **keine offenen
Rollen** — der Schnappschuss ist rund 56 Tage alt, also kein belastbarer Stand.
Gefunden wurden nur alte Anzeigen: *Client Coordinator* (London, hybrid,
28.000–30.000 GBP, Frist lange durch) und ein *Digital Director* als
Mutterschaftsvertretung auf einem fremden Jobboard.

**Nichts gemeldet** — nichts Aktuelles belegbar.
