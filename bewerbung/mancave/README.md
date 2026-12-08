# Bewerbungsmappe The Man Cave — Dezember 2026

**Angelas Auftrag vom 07.12., 23:47 Kapstadt, wörtlich:** *„can you send me
across your resume and a cover letter telling us about you, and why this job is
made for you. Include the story of a piece of content you're proud of: what you
made, what your part was, why it worked, and what you'd do differently - by COB
Friday 11th December"*

**Vier Seiten, seine Festlegung:** 1 Deckblatt · 2 Anschreiben ·
3 Content-Geschichte · 4 Lebenslauf.

## Die Farben sind gemessen, nicht geraten

Am 08.12. von `themancave.life` abgelesen (Playwright, berechnete Stile plus
Bildschirmfoto):

| | Wert | Vorkommen |
|---|---|---|
| **Grün** | `#00904D` | ihr Seitenhintergrund, 95 Elemente |
| **Schwarz** | `#000000` | Wortmarke und Überschriften, 460 Elemente |
| **Weiß** | `#FFFFFF` | Text auf Bild, 185 Elemente |

**Das Rot ihres Donate-Knopfes habe ich NICHT übernommen** — es liegt in einem
Bild, nicht im Stylesheet, und wäre geraten.

**Schrift:** ihre Seite nutzt **ABC Camera Plain Medium** (Dinamo, lizenziert,
nicht frei verfügbar). Ersatz ist **Figtree** — dieselbe geometrische Grotesk
mit engem Schwarzschnitt. **Das ist meine Wahl, keine Messung.**

## Bauen

```
node bewerbung/mancave/render.js /home/user/VA/bewerbung/mancave/01-deckblatt.html
```
erzeugt neben der HTML-Datei je eine `.pdf` (A4, randlos) und eine `.png`
zur Sichtkontrolle.

## Stand

- [x] **01 Deckblatt** — grünes Vollbild, seine eigene Zeile vom 03.08. als
      Überschrift (*„Boys don't need perfect role models. They need present
      ones."*), darunter Rolle, Absender, Empfängerin.
- [ ] 02 Anschreiben
- [ ] 03 Content-Geschichte
- [ ] 04 Lebenslauf
