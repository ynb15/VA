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
