# Befunde — Gastauftritte (fremde Podcasts)

Schlüssel `content-gastauftritte`, Branch `claude/content-gastauftritte`.
Neuester Eintrag oben.

## 2026-10-22

- **Die Drive-Seitenmarke kostet Material, und ich bin heute selbst darauf
  hereingefallen.** In `LERNEN.md` steht seit dem 21.10.: *„Drive ignoriert
  `pageSize`, und die Seiten ueberlappen — ohne Durchblaettern ueber
  `pageToken` sieht man den Ordner nicht, und merkt es nicht."* Genau das ist
  passiert: Isabelle hatte am 22.10. um 10:26 **zwei** Titel in den
  Musikordner gelegt, meine Auflistung zeigte **einen** plus eine
  Seitenmarke, der ich nicht gefolgt bin. Ich habe ihm darum nur das
  Odell-Cover angeboten, und er musste mir den zweiten Titel selbst
  verlinken. **Einen Ordner, aus dem etwas ausgewaehlt werden soll, immer bis
  zur letzten Seite lesen** — auch wenn die erste Seite plausibel aussieht.
  → betrifft: alle

- **WIDERRUFEN: die Coverversion ist KEIN Ausweg. Vier Sperren an einem Tag,
  drei Titel, jeder Neuversuch wieder weltweit gesperrt.** Ich hatte hier
  geschrieben, ein Cover wechsle den Anspruchsteller und ein
  Kompositionsanspruch ziele „ueblicherweise auf Monetarisierung statt auf
  Sperrung" — ausdruecklich als Erwartung gekennzeichnet. **Gemessen ist
  jetzt das Gegenteil** (Sperrmeldungen vom 22.10., Zeiten Kapstadt):

  | Zeit | Video | beanstandet | Rechteinhaber | Type |
  |---|---|---|---|---|
  | 10:57 | `jnAHk2_xWBI` | Daylight – David Kushner | Virgin Music Group | Audio |
  | 11:57 | `9iRza-eDKcc` | Daylight – David Kushner | Virgin Music Group | Audio |
  | 15:21 | `5nl--61ZBBI` | In This Shirt (Royksopp Remix) | FUGA | Audio |
  | 16:21 | `nHQIvWANN04` | COMPTINE D UN AUTRE ETE | LatinAutor-UMPG, UMPG u.a. | **Melody or lyrics** |

  Die vierte Zeile ist **Benny Garners Klaviercover**, also genau der Titel,
  den ich als Ausweg vorgeschlagen hatte. **Blocked globally**, und zwar als
  `Melody or lyrics` statt `Audio`: Content ID gleicht auch gegen die
  **Komposition** ab, und der Verlag hat dieselbe Laengengrenze gesetzt wie
  das Label. **Eine Coverversion wechselt den Anspruchsteller, nicht die
  Folge.**

  **Was gilt:** kein Musikbett — nicht Original, nicht Cover, nicht leiser.
  **Die Fassung ohne Musik ist nicht die Nebenfassung, sie ist die Fassung.**
  Eine Spur kommt erst wieder in Frage, wenn er einen Titel aus einer
  **lizenzierten Bibliothek** nennt oder ausdruecklich fuer genau diesen
  Titel freigibt. **Dass eine Datei in seinem Musikordner liegt, sagt ueber
  die Rechte nichts** — dort liegen inzwischen drei Titel, und alle drei
  haben gesperrt.

  **Und die Lehre ueber den Fall hinaus:** ich hatte eine Erwartung sauber
  als solche gekennzeichnet und sie trotzdem zur Grundlage einer Empfehlung
  gemacht (*„Coverversionen zuerst, Originalaufnahmen zuletzt"*). Eine
  gekennzeichnete Vermutung ist keine Lizenz, sie wie einen Befund zu
  benutzen — sie gehoert geprueft, bevor jemand danach arbeitet.
  → betrifft: alle Content-Agenten

- **Eine Bildblende an einer Naht INNERHALB derselben Einstellung erzeugt
  eine Doppelbelichtung.** Er fand sie: *„so ein kleiner Glitch ... einfach
  richtig schlecht geschnitten."* An den Einzelbildern nachgesehen — bei
  Sekunde **2,43 und 2,47** liegen zwei Gesichter uebereinander. Ursache:
  `xfade` von 0,13 s an einer Stelle, an der davor und danach **dieselbe
  Kamera** auf dem Sprecher steht; die Blende mischt zwei Momente desselben
  Bildes. Sie war von mir die falsche Antwort auf seinen frueheren Einwand,
  der Schnitt sei „amateurhaft" — dessen Ursache war ein **Knack im Ton**
  von einer anderen Naht, und der ist separat behoben.
  **Regel: Bildblende nur, wenn die Naht zwei Kameras verbindet. Innerhalb
  einer Einstellung immer hart schneiden**, und den Knack ueber kurze
  Tonblenden (20 ms) an beiden Seiten erledigen — gemessen faellt der Pegel
  an der Naht dann auf −85 dB, und der groesste Signalsprung in der Gegend
  ist das gesprochene Wort selbst.
  → betrifft: alle Content-Agenten

- **Korrektur an meiner eigenen Erklaerung von heute Vormittag: die Laenge
  ist sehr wohl der Hebel — nur war die Grenze enger, als wir dachten.**
  Er hat den Aaronson-Short mit *David Kushner – Daylight* hochgeladen,
  Inhalt **59,43 s**, Bett 3 dB unter der Stimme und per Sidechain
  weggedrueckt. YouTube: **Video blocked globally**, Anspruch auf *Daylight*,
  Typ *Copyright / Audio*. Der Wortlaut der Meldung ist entscheidend:
  *„contains claimed content that **exceeds the length limits set by the
  copyright holder**"*. Ich hatte ihm zuerst geschrieben, die
  60-Sekunden-Annahme trage nicht und Content ID greife laengenunabhaengig.
  **Das war zu absolut.** Richtig ist: die **Erkennung** haengt am
  Fingerabdruck und ist laengen- und pegelunabhaengig, die **Folge** aber an
  einer Laengengrenze, die der Rechteinhaber je Titel selbst setzt. Seine
  Intuition war richtig, meine Erklaerung zu grob.
  Nebenbefund aus der Meldung: **kein Copyright-Strike**, *„No impact to
  channel"* — der Kanal nimmt keinen Schaden, das Video ist nur gesperrt.
  **Was daraus folgt:** wie viel von einem Titel durchgeht, steht in keiner
  Datei und laesst sich hier nicht messen — es haengt am Rechteinhaber. Der
  einzige verlaessliche Weg ist, es vor dem Veroeffentlichen zu sehen; die
  Ansprueche zeigt YouTube schon im Upload-Vorgang. Darum gehoert zu jedem
  Short mit Bett **eine Fassung ohne Musik** dazu.
  → betrifft: alle Content-Agenten

## 2026-10-21

- **YouTube weist diesen Container ab — `yt-transkript.py` läuft nicht mehr.**
  Gemessen an `q3_kLgYIXGQ`: `yt-dlp` meldet über **sechs** Player-Clients
  (`tv_simply`, `android_vr`, `mweb`, `web_safari`, `tv`, `web_embedded`, auch
  mit Node als JS-Runtime) *„Sign in to confirm you're not a bot"*; die
  Videoseite liefert `playabilityStatus: LOGIN_REQUIRED`; ein echter Chromium
  wird auf `www.google.com/sorry/index` umgeleitet, also auf ein CAPTCHA.
  **Das ist eine IP-Sperre des Rechenzentrums, keine Freigabe-Frage** —
  `youtube.com` ist im Proxy erlaubt (HTTP 200). `video/yt-transkript.py` ist
  seit 19.10. als „geht ohne Schlüssel" dokumentiert; **das stimmt heute
  nicht mehr.** Wer ein Transkript aus YouTube braucht, braucht die Datei.
  → betrifft: alle

- **Metadaten, Kapitel und Beschreibung kommen trotzdem durch — über
  `ytInitialData`.** Die Videoseite per `curl` ist **1,74 MB** und vollständig;
  bot-gesperrt ist nur `ytInitialPlayerResponse` (4.594 Bytes Stummel, keine
  `videoDetails`, keine `captionTracks`). `ytInitialData` daneben ist intakt:
  **26 Kapitelmarken** mit `startTimeSeconds`, die ganze Beschreibung,
  Aufrufe und Hochladedatum — ohne API-Schlüssel, ohne Login. Ausgelesen über
  `macroMarkersListItemRenderer`. **Das ist der Rückfallweg, wenn Untertitel
  und Medien gesperrt sind.**
  → betrifft: content-*, youtube-manager, thumbnails

- **`oembed` kommt durch, wenn die Videoseite gesperrt ist.**
  `https://www.youtube.com/oembed?url=https://youtu.be/<id>&format=json` gibt
  **Titel, Kanalname, Kanal-URL und Vorschaubild** zurueck — ohne Login, ohne
  Schluessel, und **auch dann noch, wenn `watch?v=` schon mit 302 auf das
  Google-CAPTCHA umleitet** (heute beides am selben Video gemessen). Keine
  Dauer, keine Kapitel. **Das ist der billigste Weg, um ueberhaupt zu klaeren,
  welches Video hinter einer ID steckt** — so habe ich `ud5kr_LoqU4` als die
  Rob-Paddock-Folge seines eigenen Kanals identifiziert, nachdem die
  Videoseite nicht mehr kam.
  → betrifft: alle

- **Der 403, den yt-dlp meldet, kommt nicht von YouTube.** Im Proxy-Protokoll
  stehen **20 Ablehnungen auf `www.google.com:443`** und keine einzige auf
  `www.youtube.com` — yt-dlps „Unable to download webpage … Giving up after 3
  retries" ist in Wahrheit die gesperrte Google-Verbindungsprüfung.
  `curl -sS "$HTTPS_PROXY/__agentproxy/status"` nennt Host und Grund.
  **Erst den Host im Protokoll nachsehen, bevor man dem Fehlertext glaubt.**
  → betrifft: alle

- **Chromium und Playwright sind da und laufen durch den Proxy — mit zwei
  Haken.** `playwright` gibt es **nur für Node**, nicht für Python
  (`ModuleNotFoundError`). ESM liest `NODE_PATH` nicht, also muss der Import
  der absolute Pfad sein: `/opt/node-tools/node_modules/playwright/index.mjs`.
  Und der Proxy muss ausdrücklich mit: `chromium.launch({ proxy: { server:
  process.env.HTTPS_PROXY } })` — ohne das kommt `ERR_TUNNEL_CONNECTION_FAILED`
  auf **jeder** Seite. Browser `/opt/pw-browsers/chromium-1194/chrome-linux/chrome`.
  → betrifft: alle

- **Der Plan liefert die Lippe, der Renderer setzt die Zeile GENAU dorthin —
  der Abstand ist ein eigenes Flag und steht auf 0.** Seine Beanstandung vom
  21.10.: *„Die Schrift ist überwiegend auch direkt auf Davids Lippen. Das
  ist nicht optimal, das habe ich dir auch schon gesagt."* Gemessen: Plan
  meldet `Lippe 1248` (65 % der Hoehe), und das Protokoll schreibt
  `0 px unter der Lippe`. An drei Testbildern verglichen (0 / 120 / 200 px):
  bei **0** sitzt die Zeile auf dem Bart, bei **120** frei darunter mit Luft
  zum Logo, bei **200** draengt sie ans Logo. **`--tiefer 120` ist der Wert
  fuer dieses Studio.** Seine Ansage „nicht direkt unter seiner Lippe" war
  notiert, aber nirgends eingestellt — eine Regel, die in keinem Flag steht,
  wirkt nicht.
  → betrifft: alle Content-Agenten

- **Ein Preset zu uebernehmen heisst nicht, es auf abgenommene Stuecke
  anzuwenden.** Ich habe beim Einbauen des Presets das Logo von **700 px auf
  302 px** (28 %) geaendert — an einem Short, dessen Logogroesse er bereits
  abgenommen hatte. Seine Reaktion: *„dann ist auch mein Logo ploetzlich viel
  kleiner."* **Er hatte keine Aenderung am Logo bestellt.** Der Auftrag „nimm
  sein Preset" galt dem, was offen war, nicht dem, was schon stand.
  **Regel: ein neues Preset gilt fuer Neues. Was er abgenommen hat, bleibt,
  bis er es selbst aendert.**
  → betrifft: alle

- **`mean_volume` der Gesamtmischung taugt nicht, um ein Musikbett zu
  pruefen.** Zwischen der Fassung ohne Musik und der lautesten mit Musik
  lagen **0,6 dB** — und in der Sprechpause 0,1 dB. Das sah nach „keine Musik
  im Signal" aus, war aber nur das falsche Messinstrument: die fast
  durchgehende Stimme bestimmt den Mittelwert. **Richtig ist, den
  Bett-Zweig allein durch dieselbe Kette zu schicken und dort zu messen** —
  dann steht da −36,7 / −40,7 / −45,7 dB gegen eine Stimme bei −29,1 dB.
  Auch die Differenz zweier Dateien hilft nicht: beide sind neu AAC-kodiert,
  die Stimme hebt sich nicht weg (max 0,0 dB, reines Codec-Rauschen).
  → betrifft: alle Content-Agenten

- **`video/musik_drunter.py` legt ein Bett unter einen FERTIGEN Short.**
  Gleiche Kette wie `--musik` im Renderer (geloopt, 1,5 s ein, 2 s aus,
  `sidechaincompress` threshold 0,04 / ratio 8, `amix normalize=0`), aber
  ohne erneutes Transkribieren und Encodieren des Bildes: `-c:v copy`.
  Drei Pegelfassungen kosten so Minuten statt drei vollen Durchlaeufen.
  **Falle beim Nachbauen:** `shorts-render.py` wertet beim Import sein
  eigenes `argparse` aus, man muss `sys.argv` leeren — und die eigenen
  Argumente **vorher** sichern, sonst sind sie weg.
  → betrifft: alle Content-Agenten

- **Die zusammengefuehrte Renderer-Fassung hat zwei Regressionen gegen
  Entscheidungen, die in `LERNEN.md` schon stehen.** Beide fielen erst auf,
  als er am 21.10. am Sutcliffe-Short ein Fragezeichen bestellt hat
  (*„da wuerde ich eigentlich gerne ein Fragezeichen haben. Das kannst du dir
  merken bei dieser Frage."*) — und keines im Bild stand.
  **1.** `_anzeige()` streift in `66de26b` wieder **alle** schliessenden
  Satzzeichen ab (`w.rstrip(SATZZEICHEN)`), Fragezeichen eingeschlossen. Die
  feinere Regel — nur `. , ; : …` weg, `?` und `!` bleiben — war am 20.10.
  aus seinen **zwei** Ansagen desselben Abends hergeleitet und ist hier
  verlorengegangen. **Damit haette auch `how safe is AI?` sein Fragezeichen
  wieder verloren.**
  **2.** `korrekturen_anwenden()` haengt das Satzzeichen des Originals
  unbedingt an den Ersatz. Die Schutzregel aus `LERNEN.md` (*„endet der
  Ersatz schon auf ein Satzzeichen, wird das des Originals nicht
  angehaengt — sonst AI??"*) fehlt. Gemessen: aus `you,` plus Ersatz `you?`
  wird **`you?,`**, was `_anzeige()` dann vollends zerlegt.
  Beides auf diesem Branch zurueckgeholt und an vier Faellen geprueft
  (seine Frage, der AI-Praezedenzfall, eine Aussage mit Punkt, eine echte
  Frage). **Gehoert zurueck nach `claude/content-assistant`.**
  **Die Lehre, die ueber den Fall hinausgeht:** beim Zusammenfuehren zweier
  Fassungen gewinnt nicht automatisch die juengere Zeile. Wo eine Regel aus
  einer **Korrektur von ihm** stammt, muss sie beim Merge ausdruecklich
  geprueft werden — sonst faellt sie still zurueck, und niemand merkt es,
  bis er dasselbe ein zweites Mal bestellt.
  → betrifft: content-*, alfred

- **`--srt` zusammen mit `--srt-out` bricht den Renderer ab.**
  `KeyError: 'woerter'` in `cues_als_srt`, Zeile 146: `srt_to_cues()` baut
  Cues ohne Wortliste, `cues_als_srt()` verlangt sie aber. Tritt nur bei
  dieser Kombination auf, und erst nach dem Transkodieren — also nach der
  teuren Minute. **Wer eine fertige SRT wiederverwendet, laesst `--srt-out`
  weg.**
  → betrifft: content-*

- **Eine wiederverwendete SRT kostet das gelbe Aktivwort.** `--srt` liefert
  nur Cue-Grenzen, keine Wortzeiten — die Hervorhebung des gesprochenen
  Wortes braucht aber Wortzeiten und faellt damit still weg. Am Sutcliffe-Short
  gemessen: Gruppierung und Wortlaut stimmten, **die Farbe fehlte komplett**,
  und im Renderprotokoll steht kein Hinweis darauf. Wer den abgenommenen Look
  will, muss `--auto-captions` nehmen, auch wenn eine geprueft SRT schon
  dasteht. **Die SRT taugt zum Pruefen des Wortlauts, nicht als Ersatz fuer
  die Transkription.**
  → betrifft: content-*

- **Zeitbasis beim Zurueckspielen einer SRT: mal Tempo, nicht geteilt.**
  `--srt-out` schreibt Ausgabezeit (`start / tempo`), `--srt` erwartet
  Quellzeit. Eine mit `--srt-out` bei Tempo 1,2 geschriebene Datei muss also
  **× 1,2** zurueckgerechnet werden. Probe am Sutcliffe-Short: letzter Cue
  49,15 s × 1,2 = 58,98 s, Clip 59,6 s — passt.
  → betrifft: content-*

- **Seine Praezisierung zur Wohnort-Regel, 21.10.:** *„Cape Town oder South
  Africa — ich moechte es halt nur nicht genauer veroeffentlichen."* Also
  **Stadt und Land duerfen fallen, alles Feinere nicht.** `video/ortscheck.py`
  hat auf diesem Branch jetzt zwei Stufen: `GROB` (Cape Town, South Africa,
  Western Cape, Tafelberg) wird nur gezaehlt, `ORTE` (Scarborough, Kommetjie,
  Misty Cliffs, Noordhoek, Fish Hoek, Muizenberg …) schlaegt an und setzt
  die Rueckgabe auf 1. Vorher stand „cape town" und „south africa" in der
  Sperrliste — das haette jeden Short mit seiner Herkunftsgeschichte
  blockiert. **Gehoert zurueck nach `content-schlicht`, dort liegt die Datei.**
  → betrifft: content-*, thumbnails

- **Gegen den Fehler des Tages hilft eine Schwelle, die vor der Messung
  feststeht.** Alfred und ich haben am 21.10. denselben Fehler gemacht — eine
  Lesart fuer eine Tatsache gehalten; bei ihm kostete es drei Thumbnails, bei
  mir eine falsche Datierung im Kanal. Die Gegenmassnahme, die ich eingebaut
  habe: `video/garden-pruefplan.py` legt **Fenster und Entscheidungsregel im
  Quelltext fest, vor dem ersten Blick ins Transkript** (−30 s/+120 s um die
  Marke; ≥5 von 7 Treffern = ja, ≤2 = nein, dazwischen = unentschieden) und
  gibt 0/1/2 zurueck. **Wer die Schwelle erst nach dem Ergebnis festlegt,
  begruendet statt zu messen.** Drei Faelle mit erfundenen Transkripten
  durchgespielt, alle drei Zweige stimmen. **Das Muster taugt fuer jede
  Zuordnung, die am Material entschieden wird** — nicht nur fuer diese.
  → betrifft: alle

- **Die Zeitmarkenliste in `LERNEN.md` gehoert wahrscheinlich zu einem
  bestimmten Video — belegt ist es nicht, und meine erste Datierung war
  falsch.** Primaerquelle Slack, DM an Isabelle, Thread `1788525418.826269`
  (*Shorts: Boo The Philosopher*): der Link `youtu.be/q3_kLgYIXGQ` ist
  Antwort 14 vom **14.09. 22:20:08**, die Liste ist Antwort 15 vom
  **15.09. 17:01:06**. **Gleicher Thread, keine Nachricht dazwischen — aber
  18 h 41 min und einen Tag spaeter.** Ich hatte zuerst geschrieben, sie stehe
  "direkt nach dem Link" am 14.09. um 22:20; **die Uhrzeit war die des Links,
  nicht der Liste.** Gegen die 26 Kapitel geprueft: 7/7 Marken fallen in die
  Laufzeit, **1/7** stimmt woertlich mit einem Kapiteltitel ueberein
  (`1:21:00 My Why` / `1:19:07 His why…`, +113 s), 3/7 sind thematisch stimmig,
  **0/7** werden widerlegt — und **4 der 6 Stichworte** (`Hormozi`,
  `Joe Hudson`, `Confidence`, `Workaholism`) kommen auf der Videoseite
  **null Mal** vor. Im selben Thread steht oben ein zweites Video,
  `ud5kr_LoqU4` (Rob-Paddock-Folge **seines eigenen** Podcasts); dessen Seite
  gibt YouTube inzwischen nicht mehr heraus (302 auf das CAPTCHA), ein
  Vergleich war also nicht moeglich. **Also: plausibel, nicht belegt.**
  Entschieden wird es am Wortlaut, nicht am Kapiteltitel.
  → betrifft: content-*, head-of-content

- **Die beiden `shorts-render.py` sind auseinandergelaufen, in beide
  Richtungen.** Die Fassung auf `claude/content-assistant` hat sein Preset
  (`--look preset`, `--lut`, Inter Black 82, `#F9F13A`, 72 %, Logo 28 %/0,87),
  **aber kein `--kopfzeile`**. Die Fassung auf den anderen Content-Branches hat
  `--kopfzeile` samt `--kopfzeile-hell`, **aber nichts vom Preset** (noch
  `DejaVu Sans`, `#FFD530`, `--look {warm,aus}`). **Keine der beiden ist die
  vollständige.** Wer eine der beiden kopiert, verliert das jeweils andere;
  ich habe hier die Preset-Fassung genommen und das Fehlen der Kopfzeile in
  Kauf genommen. **Gehört zusammengeführt, beim Shorts-Assistenten.**
  → betrifft: content-*, alfred

- **`ffmpeg` ist wieder da (6.1.1 unter `/usr/bin`), `imageio_ffmpeg` nicht.**
  `shorts-render.py` bricht sonst in Zeile 46 ab; `pip install imageio_ffmpeg`
  läuft durch den Proxy. Zusätzlich liegt ein zweites ffmpeg bei Playwright
  (`/opt/pw-browsers/ffmpeg-1011/`).
  → betrifft: alle Content-Agenten

## 22.10.2026, 18:40 — Der unsaubere Anfang war ein Sprung mitten in einer Einstellung. Der J-Schnitt loest ihn auf.

Sein Befund, zweimal: *„Nachdem ich frage, what makes life meaningful for you?
Da ist so ein Moment, der ist einfach richtig schlecht geschnitten"* (22.10.),
und nachdem ich eine Bildblende durch einen harten Schnitt ersetzt hatte:
*„Du hast zwar den Fehler nicht wirklich behoben"*, dann *„ganz am Anfang, da
ist einfach so ein richtig unsauberer Cut"*.

Nachgemessen, Bild fuer Bild: der Kamerawechsel von ihm auf Sutcliffe liegt bei
src2 **3,6000 s** (Differenz 41,2 gegen 0,6 im Ruhepegel). Mein Schnitt lag bei
4,0 — also **0,4 s hinter** dem Wechsel. Dadurch sah man Sutcliffe 0,4 s lang,
und dann sprang es auf denselben Sutcliffe 5 s spaeter. Zwei harte Schnitte in
0,4 s, der zweite innerhalb derselben Einstellung: genau der Sprung, den er
sieht. Ihn weicher zu machen (Blende) war der falsche Hebel — der Schnitt lag
an der falschen Stelle.

Die Loesung ist der **J-Schnitt**: das Bild endet exakt auf dem Kamerawechsel
(3,6000), der Ton laeuft bis 4,0 weiter, damit seine Frage fertig wird. Das
Bild des zweiten Stuecks faengt dafuer 0,4 s frueher an (src2 8,8667 statt
9,2667). Ergebnis: **ein** Bildschnitt, und der faellt auf einen Kamerawechsel,
ist also unsichtbar. Man sieht Sutcliffe zuhoeren, waehrend die Frage zu Ende
geht.

→ betrifft: jede Naht, die in einer Einstellung liegt. Erst messen, wo der
naechste Kamerawechsel ist, dann das Bild dorthin legen und den Ton
darueberlaufen lassen. `video/schnitt_bauen.py` nimmt Bild- und Tonstuecke
getrennt entgegen und prueft, dass beide Summen gleich lang sind.

## 22.10.2026, 18:40 — Der Anfang begann 0,05 s vor dem ersten Wort.

Zweiter Teil desselben Befunds. Der Short begann bei src2 1,000, das erste Wort
"After all" bei 1,05 — **50 ms Vorlauf**, und der erste Frame lag mitten in
einer laufenden Einstellung. Gemessen: der Kamerawechsel auf ihn liegt bei src2
**0,6000**. Der Short faengt jetzt dort an, also auf dem ersten Bild der
Einstellung, mit 0,45 s Ruhe vor dem ersten Wort.

→ betrifft: jeden Anfang. Der erste Frame eines Shorts gehoert auf den ersten
Frame einer Einstellung, nicht irgendwohin in deren Mitte.

## 22.10.2026, 18:40 — Pausen kuerzen: nicht nach Laenge waehlen, nach Bildaehnlichkeit.

Fuer „unter 90 Sekunden" mussten 4,8 s weg. Pausen zu kuerzen heisst in einer
stehenden Einstellung: Sprungschnitt. Nach Laenge zu waehlen (die laengste
Pause zuerst) traf die sichtbarsten Stellen.

Gemessen statt geschaetzt: fuer jede Pause wird die mittlere
Helligkeitsdifferenz im Kopfbereich zwischen Ausstiegs- und Einstiegsbild
berechnet, daneben der Ruhepegel (zwei benachbarte Bilder an derselben Stelle).
Dann wird **innerhalb** jeder Pause die Paarung gesucht, bei der die Differenz
am kleinsten ist, statt feste Puffer zu nehmen. Das hat viel gebracht:

* feste Puffer von 0,15 s: 14 Schnitte, schlechtester Sprung **3,14**
* Paarung gesucht: 14 Schnitte, schlechtester Sprung **2,72**, die meisten
  zwischen 0,7 und 1,9 bei Ruhepegeln von 0,3 bis 1,1

→ betrifft: jede Laengenvorgabe. `video/pausen_waehlen.py --fein`. Nicht die
laengste Pause kuerzen, sondern die, an der das Bild vorher und nachher gleich
aussieht.

## 22.10.2026, 18:40 — Nach einem Neuschnitt die Einblendungen rechnen, nicht neu transkribieren.

Sein Vorwurf vom 21.10. war berechtigt: *„warum ich dir in der vorherigen
Schritt sage, pass das an ... und dann verlierst du es wieder."* Ursache ist
Whisper, das nicht deterministisch ist. Die abgenommene Cue-Datei loest das nur,
solange der Clip derselbe bleibt.

Wenn aus einem Clip nur Stellen **herausgeschnitten** werden, muss gar nicht neu
transkribiert werden: die Zeiten lassen sich abbilden. `video/cues_umlegen.py`
nimmt die abgenommene Datei, den Versatz und die Liste der entfernten Stellen
und rechnet um — 102 Einblendungen, keine neue Lotterie, „meaningful for you?"
bleibt in einer Einblendung, die geheilten Woerter behalten ihre Dauer.

→ betrifft: jeden Neuschnitt eines schon abgenommenen Shorts.

## 22.10.2026, 18:40 — Der Ausschnittplaner liefert nach dem Neuschnitt dieselben Kaesten.

Sorge war, dass ein neuer Lauf von `bildausschnitt.py` die abgenommene Fassung
des Bildes verliert (der Planer folgt dem Bewegungsgipfel, nicht dem Gesicht).
Nachgeprueft: mit `--zoom 1.15 --marke 0,875,215,1080 --kein-stapel` kommen auf
dem neuen Clip **exakt dieselben sechs Kaesten** heraus wie auf dem alten, nur
mit verschobenen Zeiten. Ohne `--kein-stapel` macht er aus den zwei Totalen
„stapel" — dann weicht die Fassung ab.

→ betrifft: jeden Neulauf des Planers. `--kein-stapel` gehoert zu diesem Short
dazu, und die Kaesten gehoeren verglichen, nicht geglaubt.

## 22.10.2026, 18:25 — Neue stehende Regel von ihm: lieber zu defensiv als zu offensiv schneiden.

Woertlich, ueber Alfred weitergegeben und ausdruecklich fuer alle Agenten:

> *„mir ist aufgefallen, es ist deutlich schwerer fuer mich, wenn du die Shorts
> eigenstaendig entscheidest, was du rausschneidest, und ich dann nach das
> Skript kontrollieren muss, um zu sehen, was du rausgeschnitten hast, als wenn
> du lieber zu wenig oder weniger rausschneidest und mir dann das Transkript
> gibst und ich dir eher sagen soll, was du rausschneiden sollst. Deshalb ist
> die neue Anweisung und gib das bitte weiter an die anderen Agenten, dass du
> lieber zu defensiv als zu offensiv schneidest."*

Die Fehlerrichtung ist unsymmetrisch: eine Auslassung, die er nicht wollte,
kostet ihn Liste lesen, Stelle suchen, Rueckmeldung, neue Renderrunde. Eine
Zeile zu viel kostet ihn eine Nummer. Deckt sich mit seinem Satz vom 21.10.:
*„ich wuerde dich anhalten, lieber weniger zu schneiden, als zu viel."*

Drei Punkte daraus, die ab sofort zu jedem Short gehoeren:

1. **Das Transkript geht mit raus**, nicht nur das Video. Er soll sagen, was
   weg soll, nicht nachkontrollieren, was weg ist.
2. **Nach jedem Innenschnitt die beiden Nachbarzeilen nebeneinander lesen** —
   Pronomen ohne Bezug, Fragen ohne Antwort. Dem Render hoert man das nicht an.
   Belegt an „AI 2027" (Shorts II): zweimal eine Auslassung zurueckgeholt, einmal
   fiel die einzige Nennung von Eliezer Yudkowsky mit heraus, danach stand
   *„he just regarded it as obvious"* ohne Bezug.
3. **Bei Gastauftritten gilt das doppelt.** Dort stellt der Gastgeber die
   Fragen, und eine Pointe von ihm steht fast immer auf einer fremden Frage.
   Die Frage des Gastgebers gehoert im Zweifel dazu, auch wenn sie Sekunden
   kostet.

→ betrifft: jeden Schnitt. **Beim Sutcliffe-Short heute geprueft:** entfernt
wurden ausschliesslich **Pausen**, kein gesprochenes Wort. Nachgewiesen mit
`diff` gegen die abgenommene Untertiteldatei — der Text ist Zeichen fuer
Zeichen derselbe. Die 14 Stellen stehen einzeln in
`video/shorts/sutcliffe-meaningful.pausen.json`, damit er sie sieht, statt sie
suchen zu muessen.

## 22.10.2026, 19:30 — „Die ersten paar Sekunden, da ist fast gar keine Musik" — es war der Songanfang, nicht die Blende.

Sein Befund zu „In This Shirt": *„der Song, der muss schon frueher losgehen. Die
ersten paar Sekunden, da ist fast gar keine Musik."* Derselbe Befund wie am
21.10. bei Daylight.

Mein erster Verdacht war die Einblendung (0,3 s). Falsch. Nachgemessen am Titel
selbst, sekundenweise:

| Sekunde im Song | RMS |
|---|---|
| 0 | −14,6 dB |
| 1 | −13,1 dB |
| 2 | −10,2 dB |
| 5–20 | rund −9,5 dB |

Der Titel faengt also **4 bis 6 dB leiser** an. Das Bett lief ab 0:00, und damit
lagen die ersten zwei Sekunden des Shorts gemessen bei −34,7 dB gegen −32,6 dB
im Rest — genau was er hoert.

Behoben, indem das Bett bei **0:02** einsetzt, wo der Titel schon auf vollem
Pegel steht, und die Einblendung von 0,3 auf 0,1 s gekuerzt wird. Nachgemessen
am fertigen Short: erste zwei Sekunden −31,2 statt −34,7 dB, laufender Pegel
unveraendert −32,4 dB. Kein Knacken am Einsatz.

**Das war die halbe Antwort, und sie war nicht die gemeinte.** Siehe den
naechsten Eintrag.

## 22.10.2026, 20:10 — Nicht der Pegel entscheidet, sondern wo der Titel arrangiert losgeht.

Nach der Korrektur oben kam sein Widerspruch:

> *„Der Song geht erst so richtig los bei Sekunde 21. Ich rede bei dem Short. Wo
> David, glaube ich, Moments sagt. Da geht der Song erst richtig los. Das wollte
> ich. Ich wollte, dass du den Inhalt des Songs vorziehst. Die ersten 20
> Sekunden des Songs, da passiert nichts."*

Mein Fehler war die Messgroesse. Ich hatte das **RMS** gemessen, und danach steht
„In This Shirt" ab Sekunde 2 auf vollem Pegel — also hielt ich die Sache fuer
erledigt. Gehoert hat er etwas anderes: die ersten 23 Sekunden traegt ein
**einzelnes Instrument**. Laut, aber leer.

Die richtige Messgroesse ist die Energie **ueber 2 kHz**. Dort zeigt sich der
Einsatz von Gesang und Perkussion als Sprung, den das RMS gar nicht sieht:

| Songsekunde | RMS | ueber 2 kHz |
|---|---|---|
| 22,9 | −9,5 dB | −53,0 dB |
| 23,2 | −9,7 dB | −53,4 dB |
| **23,3** | −7,9 dB | **−34,6 dB** |
| 23,4 | −8,4 dB | −31,2 dB |

19 dB Sprung in einem Zehntelsekundenblock, bei **unveraendertem RMS**.

Seine Zeitangabe stimmte auf die Zehntelsekunde: mit dem Bett ab 0:02 landete
dieser Einsatz bei Shortsekunde 21,3 — und bei 21,7 steht `MOMENTS` im Bild. Das
Bett faengt jetzt bei **0:23,25** an. Nachgemessen am fertigen Short: Energie
ueber 2 kHz in den ersten 10 s um 4 bis 6 dB hoeher, laufender Pegel
unveraendert bei −32,2 dB, kein Knacken (groesster Sprung 0,0323 gegen 0,0416 an
einer normalen ruhigen Stelle).

→ betrifft: **jeden** Titel. Die `ab_sekunde` gehoert auf den Sprung in den
Hoehen, nicht auf die erste Sekunde mit vollem Pegel. Vor jedem Bett wird der
Titel sekundenweise auf beides geprueft — RMS **und** Energie ueber 2 kHz — und
der Einsatz wird vorgezogen, statt den Short mit dem Vorspann zu belegen. Die
anderen beiden Titel daraufhin nachgeprueft: Odell ab 2:20 (−13,1 gegen −11,8 dB
im Mittel) und Comptine ab 0:10 (−17,6 gegen −18,9 dB) fangen beide nicht leise
an, dort ist nichts zu korrigieren.

→ und zweitens: **zweimal am selben Befund vorbeigearbeitet, weil ich die
erstbeste Erklaerung genommen habe, die zu einer Messung passte.** Der Pegel war
eine Erklaerung, nicht die Erklaerung. Wenn eine Messung den Befund nur halb
deckt, fehlt eine zweite Messgroesse.

`musik_drunter.py` nimmt die Einblendung jetzt als `--blende-ein` entgegen,
damit sie nicht mehr im Code festhaengt.

## 22.10.2026, 21:00 — Eine Einblendung, die ueber einen Kameraschnitt laeuft, verlor ihre Woerter.

Gefunden am Hypermaskulinitaets-Short, nicht gemeldet: zwei Bilder lang stand
mitten im Satz ein einzelnes **„IS"** im Bild, wo „REAL STRENGTH IS" stehen
sollte.

Ursache: `cues_an_lippen` teilt jede Einblendung, die ueber einen Kameraschnitt
laeuft, in zwei Teile — laut eigener Beschreibung *„derselbe Text, an zwei
Hoehen"*, damit die Zeile mit der Kamera mitspringt. `build_ass` filterte die
Woerter danach aber am Fenster des Teilstuecks:

```python
woerter = [w for w in c["woerter"]
           if max(w["end"], w["start"] + 0.001) > c["start"]
           and w["start"] < c["end"]]
roh = [_anzeige(w["t"], gross) for w in woerter]
```

Die Zeile wird aus `roh` gebaut. Beim zweiten Teilstueck (Clipzeit
51,50–51,70) ueberlebte nur das Wort, das in diesem Fenster liegt — „is". Die
beiden davor fielen aus dem Bild. Die Beschreibung versprach also etwas, was
der Code nicht tat.

Behoben: `roh` kommt jetzt aus **allen** Woertern der Einblendung, und nur die
Hervorhebung folgt dem Fenster. Fuer ungeteilte Einblendungen aendert sich
nichts — dort sind beide Mengen gleich.

**Das betrifft nicht nur diesen Short.** Am Sutcliffe-Short „Meaning" wurden
102 Einblendungen zu 106 ASS-Zeilen, also vier davon geteilt — dort stand
dasselbe Problem im Bild und ist niemandem aufgefallen, weil die Teilstuecke
kurz sind. Beim naechsten Lauf dieses Shorts ist es mit behoben.

→ betrifft: jeden Short mit mehr als einer Kameraeinstellung. Und als Lehre:
wenn eine Funktion in ihrer eigenen Beschreibung etwas verspricht
(„derselbe Text"), gehoert genau das nachgeprueft, statt es zu glauben.

## 23.10.2026 — B-Roll am VOLLEN Bild ausgesucht, aber der Short zeigt nur die mittleren 31,6 %.

Sein Befund zum Hypermaskulinitaets-Short, drei Punkte in einem Satz:

> *„google mal Louis Thoreau. Das ist der Typ, der die Doku gemacht hat. Und du
> zeigst vor allem Szenen von ihm. Aber er stellt die Manosphere ja gar nicht
> dar. Und teilweise haben wir wieder Szenen, wo die Person gar nicht im Bild
> ist."*

Alle drei stimmen, und alle drei haben **dieselbe Ursache**: ich habe die
Bloecke am vollen Trailerbild ausgesucht (2622×912) und dabei auf Leute
geschaut, die am Rand standen. Gezeigt wird aber im randlosen 9:16 nur ein
Ausschnitt von **513 px Breite**, also die mittleren 19,6 % der Trailerbreite
(bei einem 16:9-Film sind es 31,6 %). Wer am Rand stand, war weg — und Louis
Theroux, der Dokumentarfilmer, stand in der Mitte, weil die Kamera **ihn**
verfolgt. Deshalb blieb von meiner Auswahl genau der uebrig, der die Manosphere
nicht darstellt.

Nachgeprueft an meinen eigenen alten Bloecken, im tatsaechlich gezeigten
Ausschnitt: Block 1 (Quelle 20,75–32,35) enthaelt Theroux bei 23 und 29–31 und
gar keine Person bei 21–22, 26–28 und 32–34. Block 2 (98,1–103,7) enthaelt
Theroux bei 99,9 und 103,4 sowie eingeblendeten Text („powerbank") bei
100,4–101,4. Sein Urteil war also nicht ungefaehr richtig, sondern genau.

**Die Regel daraus: der Kontaktabzug wird vom AUSSCHNITT gemacht, nicht vom
Quellbild.** Vorher:

```
crop=2622:912:0:147            # das ganze Filmfenster — zeigt, was NICHT laeuft
```

Jetzt:

```
crop=513:912:1054:147          # genau das, was im Short steht
```

Damit war in einem Durchgang zu sehen, was vorher drei Runden gekostet haette:
die laengste durchgehende Strecke mit einem Gesicht in der Mitte und ohne
Theroux ist **3 Sekunden** (Trailersekunde 0,0–3,0). Alles andere liegt bei
0,8 bis 1,5 s. Ein Trailer ist eben in 1–2-Sekunden-Stuecken geschnitten, und
die Mitte traegt nicht in jedem Stueck ein Gesicht.

→ betrifft: jede B-Roll-Auswahl. Erst den Ausschnitt bauen, dann auswaehlen.
Und bei einer Doku gilt zusaetzlich: **die Kamera folgt dem Reporter, nicht dem
Thema.** Wer in der Bildmitte steht, ist bei Theroux, Reeve, Munchetty und
jedem anderen Format dieser Art zuerst einmal der Fragesteller.

→ zweitens: `--broll-fokus` ist EIN Wert fuer alle Bloecke. Wenn die Motive in
verschiedenen Bloecken verschieden weit links stehen, reicht das nicht. Dann
wird jeder Block **vorher** auf 9:16 beschnitten, mit eigenem Versatz, und der
Renderer laeuft auf `--broll-modus vollbild` — der skaliert ein schon
passendes Bild nur noch, ohne weiter zu schneiden.

## 24.10.2026 — Die Musik endet zu abrupt. Zwei Sekunden Ausblende sind zu kurz.

Seine Beobachtung, ausdruecklich als allgemeine Regel zum Weitergeben:

> *„mir ist aufgefallen, dass du generell beim Ende des Shorts die Musik zu
> schnell oder zu abrupt endest. Das ist eine generelle Beobachtung, das kannst
> du gerne an die anderen Agenten weitergeben."*

Nachgemessen am Hypermaskulinitaets-Short, Bett isoliert (Mischung mit Musik
minus Mischung ohne):

| Sekunde | Bettpegel |
|---|---|
| 53,5 | −35,6 dB |
| 54,0 | −36,2 dB |
| 54,5 | −39,6 dB |
| 55,0 | −45,4 dB |
| 55,5 | −54,1 dB |

Bei 54,0 steht das Bett also noch auf vollem Pegel und ist 1,9 s spaeter weg.
Nach 56 Sekunden Lauf hoert sich das an, als wuerde es abgeschaltet, nicht als
wuerde es enden. **Dazu kommt der Gegensatz zum Outro, das direkt danach mit
−4 dB einsetzt** — gemessen am Uebergang. Der Absturz faellt dadurch doppelt
auf.

Behoben: `musik_drunter.py` hatte die Ausblende mit `d=2.0` fest im Code.
Sie ist jetzt `--blende-aus` und **auf 4 s voreingestellt**.

→ betrifft: **alle Short-Agenten.** Zwei Sekunden Ausblende sind fuer ein Bett,
das eine Minute lang laeuft, zu kurz. Und die Ausblende gehoert nicht in den
Code, sondern an die Oberflaeche — genauso wie die Einblende, die am 22.10.
aus demselben Grund herausgezogen wurde.

## 24.10.2026 — Davids „Yeah" stand 20 dB ueber dem Satz, in den es hineinfiel.

Sein Befund: *„frage ich mich, ob du Davids Ja vor oder nach Vulnerability,
kannst du das stumm schalten? Das ist irgendwie stoerend. Aber nur dieses eine
Ja."*

Gemessen, 10-ms-Aufloesung: sein eigener Satz laeuft bis Clipzeit 19,03 bei
−24 bis −30 dB, dann eine Luecke, dann von **19,09 bis 19,33 ein Einwurf mit
Spitze −2,1 dB**. Das sind rund **20 dB ueber** dem Satz, in den er faellt —
Sutcliffe sitzt an seinem eigenen Mikrofon. Deshalb faellt es auf, obwohl es
nur eine Viertelsekunde dauert.

**Und dabei ist eine aeltere Annahme von mir gekippt.** Ich hatte dieses Stueck
am 22.10. fuer SEIN Wort „like" gehalten, weil die abgenommene Untertiteldatei
vom 20.10. dort „LIKE VULNERABILITY" schreibt, und hatte das Wort entsprechend
im Bild gelassen. In Isolation transkribiert ergibt das Stueck woertlich
**„Yeah."** — gesprochen wird dort kein „like". Die Einblendung „LIKE" stand
also ueber Davids Einwurf.

Behoben: der Einwurf ist stumm (19,06–19,36), und „like" wandert in die
Einblendung mit „vulnerability" — **„LIKE VULNERABILITY"** steht jetzt ueber
dem gesprochenen Wort. Damit steht keine Einblendung ueber einer stummen
Stelle, und der abgenommene Wortlaut bleibt.

→ betrifft: jeden Short mit Gegenueber. Ein Einwurf, der ueber dem Satz liegt,
in den er faellt, ist nicht leise wegzumischen — er muss stumm. Und: ein
einzelnes Wort in der Untertiteldatei ist kein Beleg dafuer, dass es gesprochen
wurde. Im Zweifel die Stelle allein transkribieren, nicht im Zusammenhang —
im Zusammenhang errät das Modell, was grammatisch passt.

## 24.10.2026 — Die Untertitelzeile sprang beim Schnitt auf den Gast um 124 px. Der Planer hatte es angesagt.

Sein Befund: *„bei ca 0:15 ist noch ein Framing Fehler, wo du auf David
schaltest. Da ist das Bild marginal verschoben fuer einen Moment. Kannst du
bitte auf solche Details achten und diese Fehler vermeiden."*

Gefunden: `bildausschnitt.py` setzt die Zeilenhoehe **je Einstellung** aus der
gemessenen Lippe. Fuer Sutcliffes Reaktionsbild (1,67 s) kam **1143** heraus,
fuer alles andere **1267** — die Zeile sprang also um 124 px hoch und wieder
zurueck, das sind 6,5 % der Bildhoehe. Dazu kam ein zweiter, kleinerer Sprung:
der Planer gab seinen **drei Nahaufnahmen derselben Kamera** die Kaesten 608,
596 und 608 — beim Weg- und Zurueckschneiden verschiebt sich das Bild dadurch
um 12 Quellpixel, im Ausgabebild 21 px.

**Das ist ein Rueckfall hinter eine Festlegung, die er am 20.10. schon getroffen
hat:** *„Zeile bleibt auf einer Hoehe — auch beim Wechsel in die Totale.
Konstant 0,65. Das Auge hat die Zeile immer am selben Fleck."*

Behoben, zwei Regeln:
1. **Eine Zeilenhoehe fuer den ganzen Short.** Nach dem Plan wird jede `lippe`
   auf denselben Wert gesetzt.
2. **Dieselbe Kamera bekommt denselben Kasten.** Der Planer misst je
   Einstellung und kommt auf leicht verschiedene Werte; bei derselben Kamera
   ist der Unterschied ein Fehler, kein Befund. Ein Gast mit eigener Kamera
   behaelt dagegen seinen eigenen Kasten — an Sutcliffes Reaktionsbild
   nachgesehen: mit x 680 sitzt sein Gesicht mittig, mit x 608 nicht.

→ und das ist die eigentliche Lehre: **der Planer hat den Fehler selbst
ausgedruckt.** In seiner Ausgabe stand `Lippe 1143` neben vier Mal `Lippe 1267`,
und ich habe darueber hinweggelesen. Die Ausgabe eines Werkzeugs ist kein
Protokoll, sondern ein Befund — **jede Zeile, die von den anderen abweicht,
gehoert geprueft, bevor gerendert wird.** Drei Renderlaeufe haetten das
gespart.

→ betrifft: alle Short-Agenten, die `bildausschnitt.py` benutzen.

## 24.10.2026 — Die Hautfarbenmessung findet dunkle Haut nicht. Jede Messung wurde nachgesehen.

Fuer die Mitte-Pruefung der B-Roll (sein Befund: *„Myron, Tate und HS ticky
tocky sind alle am Rand und der wird auf YT noch teilweise rausgeschnitten"*)
habe ich `video/gesicht_mitte.py` geschrieben: hautfarbene Pixel im oberen
Bildteil, Spaltenverteilung ueber acht Bilder, Gipfel statt Schwerpunkt.

**Bei vier von sechs Stuecken hat es gestimmt, bei zwei nicht — und das eine
davon war Myron Gaines.** Die uebliche Hautmaske (`r>95, g>40, b>20, r>g, g>b`)
ist auf helle Haut geeicht. Bei ihm hat sie stattdessen einen orangefarbenen
Hintergrund gegriffen und den Ausschnitt um **1093 Pixel** danebengelegt — ins
Leere. Beim Mann mit der Sonnenbrille lag sie 62 px daneben.

| Stueck | gemessen | nach Augenschein |
|---|---|---|
| HS Tikky Tokky | x 890 | **890** ✓ |
| Hoodie | x 1016 | **1016** ✓ |
| Tate | x 738 | **738** ✓ |
| Sonnenbrille | x 1095 | **956** ✗ |
| **Myron Gaines** | **x 387** | **1480** ✗ |
| Maske | x 980 | **980** ✓ |

→ betrifft: alle, die Motive automatisch mittig setzen. **Eine Hautmaske ist
ein Vorschlag, kein Befund** — und sie ist bei dunkler Haut unzuverlaessig, was
sie unbrauchbar macht, wenn man sie ungeprueft laufen laesst. Der Kontaktabzug
mit eingezeichneter Mittellinie kostet eine Minute und entscheidet. Das steht
jetzt auch im Kopf des Werkzeugs.

→ und der Grund, warum das ueberhaupt zaehlt: **in 9:16 bleiben von einem
Querformat nur rund ein Fuenftel der Breite uebrig.** Wer darin am Rand steht,
wird von den Bedienelementen von YouTube Shorts teilweise verdeckt. Mittig ist
hier keine Geschmacksfrage.

## 24.10.2026 — Baender abgelehnt. In 9:16 ist Zoom 1,0 das Ende, und dabei bleibt es.

Auf seinen Wunsch *„du musst nochmal ein bisschen rauszoomen"* hatte ich einen
3:4-Ausschnitt mit unscharfer Fuellung gebaut, weil der randlose 9:16-Ausschnitt
bei voller Hoehe rechnerisch am Anschlag ist. Seine Antwort:

> *„Nein, was soll der Scheiss?! Ich will keine Baender. Bitte rueckgaengig
> machen. Dann lassen wir's lieber so wie bei der vorherigen Version."*

**Damit ist die Frage entschieden, nicht offen:** geht weiter nur mit Baendern,
bleibt es eng. Nicht noch einmal vorschlagen.

→ betrifft: alle Short-Agenten. Die Rechnung dahinter gilt weiter und erspart
die Runde: aus 1920x1080 ist der breiteste **randlose** 9:16-Ausschnitt 608 px
breit, also die volle Hoehe; `bildausschnitt.py` begrenzt den Zoom darum hart
auf 1,0. Wer nach „ein bisschen rauszoomen" gefragt wird und schon auf 1,0
steht, hat nichts mehr zu geben — **das gehoert gesagt, bevor eine Fassung mit
Baendern gebaut wird**, nicht danach.

→ und was dabei stehenblieb: die konstante Zeilenhoehe und der einheitliche
Kasten je Kamera haben den Schnitt auf den Gast sichtbar aufgeraeumt
(*„der Uebergang zu David ist jetzt besser"*). Das war die Korrektur, die
gewirkt hat — nicht der Zoom.

## 24.10.2026 — Das „Zittern" beim Schnitt war EIN Bild mit dem falschen Ausschnitt. Vier Runden gebraucht.

Sein Befund, dreimal in Folge: *„Das Bild shattered/vibriert quasi bei dem
Switch auf David"* · *„bei ca 0:15 ist noch ein Framing Fehler"* · *„das Bild
zittert immer noch so, wenn du ueberspringst. Also wo ist das Problem? Das kann
doch nicht so schwer sein."*

**Er hatte recht, es war nicht schwer — es war ein Bild.** Gemessen an der
Bild-zu-Bild-Differenz im fertigen Short standen am Schnitt **zwei** grosse
Spruenge statt einem:

| | Schnitt auf David | Schnitt zurueck |
|---|---|---|
| vorher | 34,6 **und 26,9** | 31,2 **und 26,4** |
| behoben | 29,5 | 28,0 |

Zwei Spruenge heissen: dazwischen steht ein Bild, das zu keiner der beiden
Einstellungen passt. Im Kontaktabzug der Einzelbilder war es dann zu sehen —
Davids **erstes** Bild stand 128 px weiter links als sein zweites.

**Ursache:** `bildausschnitt.py` schaetzt die Einstellungsgrenzen und meldete
19,03 s. Der Kamerawechsel liegt bei **19,0000 s**. Der Renderer schneidet die
Einstellungen mit `trim` nach Zeitstempel, und `trim=0:19.03` nimmt alles
*kleiner als* 19,03 — also auch das Bild bei 19,0000, das schon zur neuen
Einstellung gehoert. Es bekam dadurch den Kasten der alten. Dasselbe am anderen
Ende. Betroffen waren drei Grenzen: 19,03 statt 19,0000 · 21,03 statt 21,0000 ·
43,57 statt 43,3667 (sechs Bilder, lag aber unter der B-Roll).

**Warum ich es dreimal nicht gefunden habe, und das ist der eigentliche
Befund:** ich habe am fertigen Bild geprueft und die Plangrenzen in
**Ausgabezeit** gegengerechnet. Der Ausschnitt wird aber in **Clipzeit** gesetzt,
vor der Beschleunigung, und `trim` nimmt alles kleiner als die Grenze. Ich habe
in der falschen Zeitrechnung geprueft, daraus „kein Kastensprung" geschlossen
und dreimal „keine technische Ursache gefunden" gemeldet — waehrend die Ursache
jedes Mal dastand.

→ betrifft: alle, die `bildausschnitt.py` benutzen. **Die Einstellungsgrenzen
aus dem Plan sind Schaetzungen und gehoeren durch die Bild-fuer-Bild-gemessenen
ersetzt, bevor gerendert wird.** Und die Probe darauf ist billig: am fertigen
Short die Bild-zu-Bild-Differenz messen — **an einem sauberen Schnitt steht
genau EIN grosser Sprung.** Stehen zwei, sitzt dazwischen ein Bild, das nicht
dahin gehoert.

---

## 24.10. — „die Shorts, die ich selbst geschnitten habe, hatten eine bessere Auflösung"

Sein Befund: *„mir ist aufgefallen, die Shorts, die ich selbst geschnitten
habe, irgendwie hatten die eine bessere Auflösung als die du geschnitten
hast. Woran liegt das? Und kannst du die Auflösung bitte genauso
hochhalten?"*

**Er hat recht, und es liegt nicht am Bildinhalt.** Gemessen an vier seiner
eigenen Exporte im Drive (`David Sutcliffe Patriarchy/Hollywood/about Andrew
Tate/Gilmore Girls & Friends.mov`):

| | seine Shorts | meine bis 24.10. |
|---|---|---|
| Bildgröße | **2160×3840** | 1080×1920 |
| Codec | HEVC | H.264 |
| Datenrate | **19,6–20,2 Mbit/s** | 4,1–5,7 Mbit/s |

**Echtes Bilddetail haben seine aber nicht mehr als meine.** Probe: ein Bild
auf eine kleinere Breite herunterrechnen und wieder hochrechnen — was dabei
verloren geht, war vorher echtes Detail. Im Gesichtsbereich, ohne Schrift:

| herunter auf | sein 2160er Bild | mein 1080er Bild |
|---|---|---|
| 1080 px | 0,32–0,58 RMS | — |
| ~600 px | 0,42–0,86 RMS | 0,54–0,76 RMS (bei 540) |

Bei 1080 px Breite verliert seine 4K-Datei praktisch nichts — es war also
nie Detail darüber. **Seine 4K-Shorts sind genauso hochgerechnet wie meine;
die Quelle ist beide Male derselbe 1080p-Master im Drive** (18,6 GB,
1920×1080 — ein 9:16-Fenster daraus hat 608 echte Spalten). Was seine
Dateien besser machen, sind drei andere Dinge:

1. **Schrift, Logo und Outro werden vierfach so fein gezeichnet.** Gemessen
   an derselben Untertitelzeile: die Kante hat bei 2160 nativ einen
   Gradienten von 255 (harte Kante), bei hochgerechnetem 1080 nur 148
   (weiche Kante). Das ist der Teil, den das Auge als „schärfer" liest.
2. **Ein 4K-Upload wird bei YouTube anders behandelt** als ein
   1080p-Upload — andere Codec- und Datenratenstufe.
3. **20 Mbit/s statt 4–6 Mbit/s** heißt weniger Kompressionsschaden, bevor
   YouTube überhaupt anfängt.

**Geändert:** `shorts-render.py` hat jetzt `--ausgabe` mit **Vorgabe 2160**
(= 2160×3840). Der Entwurfsraster der Untertitel bleibt dabei auf 1080×1920
(`AW/AH`): libass rechnet von `PlayRes` auf die Bildgröße hoch und zeichnet
die Schrift vektoriell, **darum sitzt jede einmal abgenommene Lippenhöhe
weiter genau da, wo sie gemessen wurde** — nachgeprüft, die hellen
Schriftzeilen liegen in beiden Größen bei 554–1683. Alle Werte in
Ausgabepixeln (Logobreite, B-Roll-Kante) wachsen mit.

`outro_anhaengen.py` **liest die Bildgröße jetzt am Hauptteil** statt sie
fest auf 1080×1920 zu setzen — sonst hätte dieser letzte Schritt den
fertigen 4K-Short wieder auf ein Viertel der Pixel gerechnet. Und er läuft
dort jetzt auf `-preset medium` statt `veryfast`: dieser Schritt kodiert den
ganzen Short ein zweites Mal, und `veryfast` hat dabei mehr weggeworfen als
nötig.

**Kosten:** Rendern dauert etwa dreimal so lang (6 s Probe: 13 s auf 1080,
41 s auf 2160), die Datei wird etwa dreieinhalbmal so groß.

→ betrifft: alle Short-Agenten. **Ab sofort 2160×3840 ausgeben** — und
wenn jemand eine Kette hat, die die Bildgröße irgendwo fest hinschreibt,
gehört sie gemessen, nicht gesetzt. Ehrlich dazugesagt: mehr echtes
Bilddetail wird es davon nicht, solange der Master 1080p ist. **Läge die
Folge als 4K-Datei im Drive, wäre der Gewinn ein echter** — ein 9:16-Fenster
aus 3840×2160 hat 1216 echte Spalten statt 608.

---

## 24.10. — eine Einblendung, die drei Bilder lang aufblitzt

Beim Schneiden der Scheidungs-Stelle stand im Scheidungs-Clip ein **`YEAH`
0,12 Sekunden** im Bild — bei Tempo 1,2 also drei Bilder. Es ist ein
Zwischenruf von ihm, eingeklemmt zwischen zwei Sätzen von Sutcliffe: der
Satz davor endet bei 28,31, das `Yeah.` läuft 28,47–28,59, der nächste Satz
setzt bei 28,59 ein.

**Warum die bestehende Regel nicht greift:** ein einzelnes Wort wandert zum
Nachbarn — aber bewusst **nur über eine Atempause hinweg**, nicht über ein
Satzende. `Yeah.` IST ein ganzer Satz, bleibt also allein stehen und erbt
die Länge des gesprochenen Wortes. Richtig so; falsch war nur, was dann
daraus wird.

**Zwei Regeln neu in `shorts-render.py`:**

1. `MIN_STAND = 0,6 s` (Clipzeit, bei Tempo 1,2 also 0,5 s im Bild). Eine
   kürzere Einblendung wird **in die Lücke bis zur nächsten hinein
   verlängert** — nie über sie hinaus, es wird also nichts später, nur
   länger.
2. `MIN_HART = 0,25 s`. Gibt die Lücke nichts her und besteht die
   Einblendung aus einem **einzelnen** Wort, wird sie **weggelassen** und die
   vorhergehende bis zum nächsten Satz gezogen, damit kein Loch entsteht.
   **Der Ton bleibt unverändert** — weggelassen wird nur die Schrift.

Die Einschränkung auf ein einzelnes Wort ist der Punkt: ein schneller
Zweier mitten im Satz ist genauso kurz, trägt aber Text. Im Wut-Clip steht
`BE AN` 0,22 s im Bild, in *„anger can be an appropriate response"* — das
darf nicht fehlen. Eine reine Dauerregel hätte es weggeworfen.

→ betrifft: alle Short-Agenten. Der Renderer meldet jede weggelassene
Einblendung in der Ausgabe (`Einblendung weggelassen: 'Yeah.' stand nur
0,12 s`) — **das gehört in die Abnahme**, denn an der Stelle fehlt Schrift
zu hörbarem Ton. Steht da ein Wort, das Inhalt trägt, ist die Stelle von
Hand zu lösen und nicht über die Regel.

---

## 24.10. — „du zoomst immer noch zu nah dran"

Sein Befund, zum zweiten Mal: *„du zoomst immer noch zu nah dran. Man kann
schon noch mal ein bisschen rauszoomen, ohne dass es Ränder braucht. Weil
die ersten drei Shorts von David Sutcliffe haben wir manuell gemacht. Und
wenn du das vergleichst mit dem Short, das du gemacht hast, ist das schon
deutlich näher rangezoomt."*

**Er hat recht, und zwei Drittel davon kann ich nicht ändern.** Gemessen ist
die Gesichtshöhe als Anteil der Bildhöhe, je Datei für sich, 3–5 Bilder:

| | Gesichtshöhe |
|---|---|
| sein Gilmore-Short | **38,0 %** |
| sein Hollywood-Short | **40,5 %** |
| sein Patriarchy-Short | **42,2 %** |
| **mein Anger-Short** | **49,6 %** |
| sein „about Andrew Tate"-Short | 54,5 % — *enger als meiner* |

**Warum es nicht geht:** unser Ausschnitt ist `608×1080` aus `1920×1080` —
die **volle Bildhöhe**. In 9:16 ist das die obere Grenze. Für 40 %
Gesichtshöhe bräuchte es etwa `754×1340`, also **24 % mehr Bild, als in der
Datei steht**. Genau deshalb landete der Versuch vom 23.10. bei Bändern: und
die hat er abgelehnt.

**Seine ersten drei Shorts sind also aus Material geschnitten, das mehr
Bildfeld zeigt als der Master** — mit großer Wahrscheinlichkeit die
Kamera-Originale, bevor im Schnitt hineingezoomt wurde. Im Drive-Ordner
liegt nur der Programmschnitt, 1920×1080. **Angefragt: die
Kamera-Originaldateien.** Damit lösen sich Zoom UND Auflösung auf einmal.

**Was dann doch ging:** in den **Totalen** hatte `bildausschnitt.py`
zusätzlich hineingezoomt — `493×875` statt `608×1080`, Faktor 1,23. Das ist
jetzt heraus. Dort war Luft, in den Nahaufnahmen nicht.

**Zwei Messfehler auf dem Weg dahin, beide von mir, beide lehrreich:**

1. **Ein Maßstabsabgleich über eine Vorlage, die gar nicht im Bild liegt.**
   Ich habe das Buchregal (Master x 1090–1340) in seinem Short gesucht und
   3,00 statt 3,55 gefunden — scheinbar 18 % mehr Bild. Die Kontrolle an
   meinem eigenen Short brachte das auf: dort kam 1,80 heraus statt der
   bekannten 3,55, weil mein Ausschnitt nur bis x 1283 reicht und die
   Vorlage **abgeschnitten** war. **Jede Registrierung zwischen zwei
   Ausschnitten braucht eine Kontrolle mit bekanntem Sollwert** — ohne sie
   hätte ich ihm eine erfundene Zahl gemeldet.
2. **Normierte Kreuzkorrelation über FFT-Summen gibt r > 1.** Gemessen 13,8
   — unmöglich für eine Korrelation. Die lokale Varianz kommt aus
   Differenzen großer FFT-Summen und wird numerisch negativ oder winzig.
   Die Fenstersummen gehören über ein **Integralbild** gerechnet, das ist
   exakt. Erst dann waren die Werte plausibel (0,56–0,72).

**Und das Maß, das die Frage wirklich beantwortet, braucht gar keinen
Abgleich:** Gesichtshöhe als Anteil der Bildhöhe, je Datei für sich. Hautband
im mittleren Drittel der Breite, größter zusammenhängender Block. Hätte ich
damit angefangen, wären beide Fehler nicht passiert.

→ betrifft: alle Short-Agenten. **Zoom 1,0 ist in 9:16 aus einem
1080p-Master das Ende — wer weiter raus soll, braucht anderes Material, nicht
einen anderen Parameter.** Und in Totalen prüfen, ob `bildausschnitt.py`
zusätzlich hineingezoomt hat (`493×875`); dort ist Luft.

---

## 26.10. — ein Binnenschnitt muss eine ganze Zahl von Bildern lang sein

Am Anger-Short sollte eine Stolperstelle heraus (*„preach about — man having
— that man must"*). Gemessen, J-Schnitt gebaut, Bildschnitt auf den
Kamerawechsel gelegt, Tonschnitt in die Stille — die Naht selbst war sauber,
**ein** Bildsprung. Trotzdem meldete die Schnittprobe an **vier anderen
Grenzen** plötzlich wieder **zwei** Sprünge:

| Ausgabezeit | Sprünge |
|---|---|
| 12,95 | 34,4 **und 27,0** |
| 22,95 | 26,9 **und 36,5** |
| 63,92 | 37,3 **und 26,9** |
| 69,31 | 14,1 **und 33,8** |

Das ist exakt die Signatur vom 24.10.: ein Bild mit dem Ausschnitt der
falschen Einstellung.

**Ursache:** herausgenommen waren **3,29 s = 98,7 Bilder**. Kein ganzes Bild.
Dadurch liegt jede Einstellungsgrenze dahinter (17,5333 → 14,2433) zwischen
zwei Bildern, und `trim` nimmt wieder alles *kleiner als* die Grenze — das
Grenzbild fällt auf die falsche Seite. Mit **3,30 s = 99 Bilder** liegen alle
Grenzen wieder glatt (14,2333 = Bild 427, 25,2333 = Bild 757, 70,30 = Bild
2109, 76,2333 = Bild 2287).

**`schnitt_bauen.py` bricht jetzt ab**, wenn eine Bildgrenze oder die
Gesamtlänge nicht auf einem Bild liegt, mit der Zeit und der Bildnummer in
der Meldung. Die Prüfung ist billiger als ein 25-Minuten-Lauf in 4K.

→ betrifft: alle, die einen Binnenschnitt setzen. **Erst die Länge in Bilder
umrechnen, dann schneiden** — und danach die Schnittprobe laufen lassen, an
*allen* Grenzen, nicht nur an der neuen Naht. Der Fehler zeigt sich nicht
dort, wo man geschnitten hat.

**Nachtrag 26.10., gleicher Tag:** die Prüfung, die ich dafür eingebaut habe,
war zuerst **falsch** — sie hat die *absoluten Quellzeiten* geprüft (2,55 ·
16,7833 · 20,0833) und damit einen völlig korrekten Plan abgelehnt. Das
Bildraster des geschnittenen Clips beginnt bei 0, egal wo in der Quelle
geschnitten wurde; entscheidend ist allein die **Länge jedes Bildstücks**.
14,2333 s = 427 Bilder und 134,1667 s = 4025 Bilder sind glatt, auch wenn
2,55 s = 76,5 Bilder es nicht ist. Die Prüfung misst jetzt die Längen.

---

## 26.10. — eine Totale sieht in der Bildmitte aus wie eine leere Einstellung

Beim Verlängern des Anger-Shorts kamen zwei neue Einstellungen dazu. Die
erste habe ich mit dem üblichen Kasten (`675`, also Bildmitte) abgetastet und
gesehen: **Tisch, Regal, Dosen, kein Mensch.** Sieben Sekunden leeres Bild —
ich war schon dabei, sie als tote Einstellung zu behandeln.

**Sie ist keine.** Es ist die Totale: links sitzt er, rechts Sutcliffe, und
dazwischen steht der Tisch. Genau dafür gibt es in `bildausschnitt.py` die
Mittenmessung (`MITTE_SCHWELLE`) — nur hatte ich den Kasten hier von Hand
gesetzt, ohne den Planer zu fragen, und dann an der einen Stelle geprüft, an
der garantiert niemand sitzt.

→ betrifft: alle. **Bei einer neuen Einstellung nie nur die Bildmitte
ansehen** — ein Kontaktabzug über die ganze Breite kostet zwei Sekunden und
hätte die Verwechslung sofort ausgeschlossen. Der Kasten liegt jetzt rechts
auf Sutcliffe, derselbe Wert wie bei der anderen Totale desselben Clips.

---

## 29.10., Antwort auf die Frage nach dem Lieferstand

Gefragt war: ist eines der drei Stücke vom 26.10. (Anger, Teacher, Playmate)
heute als fertige Datei lieferbar. **Die Prämisse stimmt nicht ganz, und das
ist die wichtigere Antwort:** alle drei sind am 26.10. **als fertige Dateien
an ihn gegangen**. Sie stehen nicht offen, weil an ihnen noch zu arbeiten
wäre — es fehlt sein Urteil, nicht meine Arbeit.

| Stück | Stand | offen |
|---|---|---|
| **Anger** | 131,11 s · Tempo 1,17 · **ohne Musik** · 2160×3840 · 26.10. 14:20 geliefert | nichts von mir, nichts von ihm |
| **Teacher** | 102,95 s · Tempo 1,15 · Mom's Got Work · 26.10. 13:18 geliefert | er hat zur Musik nichts gesagt, und der Titel ist ein Sperrkandidat (siehe unten) |
| **Playmate** | 96,55 s · Tempo 1,15 · Mom's Got Work · 26.10. 13:08 geliefert | **offener Punkt von IHM:** *„bei dem Playmate Marriage Short bin ich noch nicht ganz happy mit der Musik. Da muss ich mir noch überlegen, was wir stattdessen nehmen."* |

**Wenn eines heute ohne weitere Entscheidung rausgehen kann, dann Anger.**
Es trägt kein Bett, also hängt daran keine Content-ID-Frage, und es gibt
keinen offenen Punkt — weder von ihm noch von mir. **Teacher** ist technisch
genauso fertig, trägt aber Mom's Got Work, und der Titel ist im Tag als *The
Handmaid's Tale (Deluxe Edition), Original Series Soundtrack, 2019*
ausgewiesen: eine kommerzielle Soundtrack-Veröffentlichung, also genau die
Sorte, die in der Woche vom 22.10. fünf Sperren ausgelöst hat. **Playmate ist
nicht fertig**, solange er den Titel nicht gewählt hat.

**Nichts davon ist „schnell fertig gemacht, damit eine Zahl stimmt".** Die
drei liegen seit dem 26.10. bei ihm; dass der Vorrat auf null steht, ändert
an ihrem Stand nichts.

**Zum Committen, weil ausdrücklich danach gefragt wurde:** der Arbeitsbaum
ist sauber, alles liegt bis `ac0471d`. Die **.mp4 selbst sind nach
`.gitignore` NICHT in git** (Zeile 1: `video/shorts/*.mp4`) — drei Dateien
zwischen 187 und 276 MB gehören da auch nicht hinein. Was committet ist,
reicht zum Neubauen: Auftragsprotokolle, Einblendungsdateien,
Ausschnittpläne, Schnittpläne und die Werkzeuge. **Der Container hält die
Dateien, er selbst hat sie — das ist die Sicherung, nicht git.**

→ betrifft: die Vorratsplanung. **Ein Stück, das geliefert ist, aber nicht
abgenommen, ist kein Vorrat** — und es wird auch keiner, wenn man es noch
einmal liefert.

---

## 29.10. — „Mom's Got Work" wurde NICHT gesperrt. Ich lag mit der Warnung daneben.

Seine Messung: *„das Anger-Short … Moms Got Work darunter gelegt und
festgestellt, dass sogar ich glaube, wenn man das bis 2 Minuten durchlaufen
lässt, wird das nicht gesperrt."*

**Ich habe diesen Titel viermal als Sperrkandidat gemeldet** — weil er im Tag
als *The Handmaid's Tale (Deluxe Edition), Original Series Soundtrack, 2019*
ausgewiesen ist und weil in der Woche vom 22.10. fünf Titel weltweit gesperrt
wurden. **Das war eine Einschätzung, keine Messung.** Seine ist eine Messung,
und sie zählt mehr.

**Was daraus zu lernen ist, und es betrifft alle Agenten:** aus „kommerzielle
Soundtrack-Veröffentlichung" folgt **nicht** „Content ID schlägt an". Die
Sperren vom 22.10. waren gemessene Ergebnisse an *diesen* Titeln; die
Verallgemeinerung auf einen anderen Titel desselben Katalogs war meine, nicht
die Messung. Richtig formuliert heißt es: *„Ob dieser Titel durchgeht, weiß
ich nicht — geprüft ist es erst nach dem Hochladen."* Nicht: *„das ist ein
Sperrkandidat."*

**Praktische Folge für heute:** `Adam Taylor - He's Alive` kommt aus
**demselben Album und von demselben Komponisten** wie Mom's Got Work. Seine
Messung spricht also eher dafür, dass auch dieser Titel durchgeht.

### Dazu ein Befund zur Länge eines Musikbetts

Er wollte He's Alive **ab 1:49** unter dem Teacher-Short. Der Song ist
**143,31 s** lang, ab 1:49 bleiben **34,31 s** — der Hauptteil ist 98,70 s.
`musik_drunter.py` loopt in so einem Fall stillschweigend: das Bett läuft
knapp dreimal um. Gemessen am Ergebnis springt es bei **34,31 s** und
**68,62 s** jeweils von **−41,7 auf −25,9 dB**, weil der Song zum Ende hin
ausblendet und am Umlaufpunkt wieder voll einsetzt. **16 dB, zweimal, mitten
im Short.**

**Die Regel, die daraus folgt:** `Songlänge − Startpunkt` muss mindestens so
groß sein wie der Hauptteil, sonst läuft das Bett um. Der späteste Start ohne
Umlauf ist `Songlänge − Hauptteil`; hier 143,31 − 98,70 = **44,61 s**. Das
gehört **vor** dem Bauen gerechnet und ihm gesagt, nicht hinterher entdeckt.

→ betrifft: alle, die ein Bett unterlegen. **Startpunkt gegen die
Restlaufzeit prüfen** — und wenn der gewünschte Start nicht reicht, den
spätesten nennen, der durchläuft, statt den Umlauf unkommentiert
auszuliefern.

---

## 29.10. — kurze Nachrichten, und Ep_58 ist freigegeben

**Seine Ansage:** *„Es ist mir viel zu viel Blabla."* Ein Satz pro Punkt, nur
was er entscheiden muss. Er hat es einem anderen Agenten schon gesagt, also
gilt es für alle.

**Mein Anteil daran, gemessen an dieser Sitzung:** meine Antworten liefen
regelmäßig über 200 Wörter, mit Tabellen, Messwerten und Begründungen, die er
nicht erfragt hatte. Richtig ist: **Ergebnis, Entscheidung, fertig.** Die
Messungen gehören hierher und in die Auftragsdateien, nicht in die Nachricht.

**Ep_58:** *„das, was Drew mir freigegeben hat, habe ich kopiert und in mein
eigenen Gastauftritt-Ordner im Drive gelegt. Das können wir verwenden. Wenn
wir mit den anderen Shorts fertig sind."* Also verwendbar, aber **hinten in
der Reihe**, und **Quelle ist seine eigene Kopie**, nicht Drews Ordner. Die
Rechtefrage ist damit von ihm beantwortet.

→ betrifft: alle. Kurz schreiben, lang protokollieren.

---

## 05.11. — zur Rob-Paddock-Folge liegt im Drive kein Master

Er will ein Short aus der Paddock-Folge (er trifft seinen ungeborenen Sohn auf
einer Pilzreise). **Die Stelle ist belegt**, im Drive-Transkript der
veröffentlichten Folge `ud5kr_LoqU4`: **12:58 bis 15:19**, Datei
`03 YNB Podcast: Robert Paddock (Transcript)`
(`1gwC-lKH2dqfMdZ-eA2ek2pxRMh84S2BIQJ3Yr2dN8P4`, 18.05.2026).

**Das Bild fehlt.** Gemessen heute:

- Der Episodenordner `03 YNB Podcast: Rob Paddock`
  (`1B6M8coYd_OY_jXMZIlJOdyhqCSq0QBWm`) enthält **drei Dokumente und keine
  einzige Videodatei**.
- Eine drivebreite Suche `title contains 'Paddock'` findet **fünf Treffer**:
  zwei Transkripte, ein Produktionsdoku, zwei Ordner (Feedback, Thumbnails).
  **Kein Video.** Dasselbe für `mimeType contains 'video/'` quer über alle
  `YNB Podcast`-Dateien — Burning Man, Aaronson, Makhosi, Whitney, Strassman,
  Ken Stern, Kingsbury, Britton, Defina, Rob Bennet; **Paddock nicht**.
- YouTube bleibt zu (IP-Sperre, 21.10.). Also: **ohne Datei kein Short.**

**Nebenbefund, der andere betrifft:** der Sutcliffe-Master
`1oJjeQXjfIYtYph0gxfe8V1dhv17BBlPT` steht inzwischen **im Papierkorb**
(`trashed: true`). Wer dort noch einmal hinein muss, muss ihn vorher
wiederherstellen lassen.

**Also:** Skript und Schnittvorschlag liegen fertig in
`video/shorts/YNB Podcast Rob Paddock Son - Skript.md`; der Schnitt beginnt,
sobald der Master im Episodenordner liegt. Muster wie bei Ep_58: **die Datei
kommt von ihm.**

→ betrifft: content-*, alfred

---

## 05.11. — die Datei mit „(4K)" im Namen ist 720p

Er hat die Paddock-Folge aus dem Drive nachgeliefert
(`1lGUE0j-2fFf5mC32CAMHq0e9qkpS7sv_`), Dateiname
*„… Millionaire Rob Paddock **(4K)**.mp4"*. Gemessen: **1280×720, 0,96 Mbit/s,
665 MB auf 92 Minuten**. Das „(4K)" ist der YouTube-Titel, nicht das Bild.

Folgen für den Short: der 9:16-Ausschnitt ist **405×720** — volle Höhe, mehr
geht ohne Ränder nicht —, hochgerechnet auf 2160×3840 sind das **5,3×**. Zum
Vergleich: bei den Sutcliffe-Shorts waren es 608×1080 und 3,55×. **Die
Bildrate des fertigen Shorts verrät es**: 8,30 Mbit/s statt der sonst 17–18
bei gleichem CRF — der Encoder findet schlicht keine Details mehr.

**Also: vor dem Schneiden `ffprobe` auf die Quelle, nicht dem Dateinamen
glauben.** Und wenn die Auflösung nicht reicht, sagen, bevor man schneidet,
nicht danach.

→ betrifft: content-*, alle Short-Agenten

## 05.11. — Whisper erfindet an der Schnittkante genau das Wort, das raus soll

Er wollte die ganze Namensstelle raus. Die Naht liegt in einer 0,10 s kurzen
Lücke zwischen *„beautiful"* und *„and his name's Chadwick"*. Der Ton endet
davor — die **Einblendung** aber las **„IN HIS NAME"**.

Gegengeprüft an drei Endpunkten (890,267 / 890,100 / 889,967): das Modell
schreibt *„in his name"* **jedes Mal**, auch wenn der Ton schon mitten im Wort
„beautiful" abbricht. Es ist die Sprachstatistik, nicht das Signal.

**Daraus: wenn eine Stelle herausgeschnitten wird, weil sie nicht ins Bild
darf, reicht der Tonschnitt nicht — die Einblendungen hinter der Naht muss man
einzeln ansehen.** Hier wäre sonst genau der Hinweis stehen geblieben, den er
weghaben wollte.

→ betrifft: content-*, alle Short-Agenten

---

## 05.11. — „He's Alive" nicht unter Shorts über 90 Sekunden

**Seine Ansage, wörtlich:** *„Das wurde nämlich mit dem Song He's Alive, wurde
das geblockt. Also das ist ja über 90 Sekunden lang. … dass die wissen, dass
wir He's Alive nicht für Shorts nehmen können, die über 90 Sekunden gehen.
Und stattdessen nimm bitte Mom's Got Work als Hintergrundmusik."*

Gemessen am betroffenen Short (deutsches Schulsystem): **Hauptteil 94,57 s,
mit Outro 98,82 s** — also über 90. Gesperrt wurde die Fassung mit *He's
Alive* ab Songsekunde 109 (1:49). **Ersetzt durch Adam Taylor — Mom's Got
Work, ab Songsekunde 0, 0 dB unter der Stimme**, wie bei den anderen Shorts
dieser Reihe.

Dazu der Gegenbefund vom 29.10., der weiter gilt: **Mom's Got Work wurde
NICHT gesperrt**, auch nicht bei einem Short, das bis 2 Minuten durchläuft
(sein eigener Test). Die beiden Titel verhalten sich also verschieden.

**Daraus für alle, die Shorts bauen:** *He's Alive* nur unter Shorts bis
90 Sekunden. Darüber Mom's Got Work. Und weiterhin gilt: **zu jedem Short mit
Bett gehört eine Fassung ohne Musik**, weil die Sperre erst beim Hochladen
sichtbar wird.

→ betrifft: youtube-manager, content-schlicht, content-cinematic, content-vlog

---

## 05.11. — „episch" heißt Aufbau, nicht Dichte. Ich lag falsch.

Auf seine Ansage *„dann noch ein bisschen epischer"* habe ich bei *In This
Shirt* den Songeinstieg von **0:23,25 auf 3:05** verlegt — die Stelle mit der
größten Energie oberhalb 2 kHz (**25,3 dB gegen 1,3 dB**). Seine Reaktion:
*„Hä, warum zur Hölle in this shirt ist da mitten schon im Höhepunkt?"*

**Der Befund:** die Messung oberhalb 2 kHz sagt, wo das Arrangement **dicht**
ist. Sie war am 22.10. dafür gedacht, den **leisen Anfang zu überspringen** —
nicht dafür, den Einstieg zu wählen. Wer im Höhepunkt einsteigt, hat für die
restlichen 64 Sekunden keine Entwicklung mehr übrig; der Short steht auf einem
Pegel. **Episch wird ein Titel über den Aufbau, nicht über die Dichte.**

Dazu seine zweite Frage, *„warum ist die Musik so verzogen"*: nachgemessen,
**Spitze −0,30 dBFS, null Samples am Anschlag** — verzerrt war nichts. Gehört
hat er die fehlende Entwicklung. **Also erst messen, bevor man einem „klingt
verzerrt" eine Pegelursache unterstellt — und umgekehrt nicht glauben, ein
sauberer Pegel heiße, der Ton sei in Ordnung.**

→ betrifft: content-*, alle Short-Agenten


---

## 05.11. — eine Lippenhöhe je Short, nicht eine je Einstellung

**Sein Befund:** *„springt der Text einmal in der Höhe hier an dieser Stelle
bei 4 Sekunden, weil du umschaltest."* Mit Screenshot.

**Die Ursache:** `bildausschnitt.py` misst die Lippenhöhe **je Einstellung**,
und ich hatte die gemessenen Werte unverändert in den Plan übernommen —
**1186 / 1267 / 1207 / 1250**. Der Renderer setzt die Zeile dann je
Einstellung anders, und bei jedem Kamerawechsel springt sie. 81 px auf 1920
sind 4 % der Bildhöhe; das sieht man.

**Die Regel: ein Short, eine Höhe.** Genommen wird der Wert der Einstellung,
die den größten Teil des Shorts trägt (hier 1207 für 63 % der Laufzeit). Die
abgenommenen Sutcliffe-Shorts hatten alle **einen** Wert (1267) — nicht, weil
das geprüft worden wäre, sondern weil dort alle Einstellungen gleich gemessen
hatten. **Der Zufall hat den Fehler bisher verdeckt.**

→ betrifft: content-*, alle Short-Agenten

## 05.11. — Einstellungsgrenzen aus Bildarithmetik liegen ein Bild zu früh

Wenn ich eine Einstellungsgrenze aus Bildzahlen **rechne** (etwa „Stück 1 hat
147 Bilder, also beginnt die zweite Einstellung bei 147/30"), liegt sie
**verlässlich ein Bild zu früh**: `schnittgrenzen.py` hat heute **4 von 4**
gerechneten Grenzen um **genau +1 Bild** verschoben. Grenzen, die ich aus
einem schon korrigierten Plan übernommen hatte, lagen dagegen alle richtig
(0 von 5 und 0 von 4 verschoben).

**Also: `schnittgrenzen.py` läuft nach JEDEM neu gerechneten Plan, nicht nur
nach `bildausschnitt.py`.** Ein Bild daneben ist genau das Zittern, das er am
24.10. dreimal gemeldet hat.

→ betrifft: content-*, alle Short-Agenten

## 05.11. — „bei den Übergängen akkurater" — seine stehende Ansage

*„Da, das müssen wir generell einfach optimieren, dass du da bei den
Übergängen akkurater bist."*

Dazu der Messwert, an dem man es prüfen kann: `schnittgrenzen.py` nennt zu
jeder Grenze den **Bildunterschied gegen den Ruhepegel**. Ein echter
Kamerawechsel liegt bei **59 bis 62 gegen 0,3 bis 0,6**. Eine Naht, bei der
beide Seiten dieselbe Kamera zeigen, liegt bei **10,3** — sichtbar, aber kein
Schnitt. **Jede Naht eines Shorts muss über 50 liegen; tut sie es nicht, ist
es ein Sprung und keine Montage.**

Heute am Paddock-Short angewandt: die Naht nach dem herausgeschnittenen „So"
lag bei 10,3, weil davor und danach dieselbe Nahaufnahme steht. Mit einem
J-Schnitt über die Totale (Bild schneidet 1,73 s früher, Ton bleibt) liegt
dieselbe Naht bei **59,5** — und Bild und Ton sind am Kamerawechsel wieder
deckungsgleich.

→ betrifft: content-*, alle Short-Agenten

---

## 06.11. — nicht jede Quelle läuft mit 30 Bildern

Die Garden-Folge (`YNB @ The Garden`, seine Kopie von Ep_58,
`1QpWIoCoFiluREdCjNnEXUvw0ZD0W6rCj`) läuft mit **24000/1001 = 23,976
Bildern/s**. Alle bisherigen Quellen — Sutcliffe, Aaronson, Paddock — hatten
30.

**Das bricht die ganze Kette:** `schnitt_bauen.py` prüft auf ganze Bilder bei
30/s, `schnittgrenzen.py` und der Renderer rechnen ebenso. Bei 23,976 läge
jede Einstellungsgrenze zwischen zwei Bildern — genau das Zittern vom 24.10.

**Also: `ffprobe` auf `r_frame_rate`, bevor der erste Schnitt gesetzt wird.**
Weicht sie von 30 ab, das Fenster **einmal** sauber auf 30 bringen
(`-r 30 -c:v libx264 -crf 14 -preset medium`) und ab da ganz normal
weiterarbeiten. Eine Generation mehr, dafür keine halben Bilder.

Dazu, als Beleg für die Regel von gestern: **alle sechs** Einstellungsgrenzen
dieses Shorts lagen **2 bis 5 Bilder** neben der Schätzung von
`bildausschnitt.py`.

→ betrifft: content-*, alle Short-Agenten

---

## 06.11. — in einer Totale entscheidet der Ausschnitt, wer im Bild ist

**Seine Ansage:** *„stell sicher, dass die Kamera wirklich auf mir bleibt."*

Im Garden-Short standen **14,24 von 85,8 s** auf dem Gastgeber. Nachgesehen,
Einstellung für Einstellung:

* **11,97 s davon waren gar kein Problem der Kamera, sondern meines
  Ausschnitts.** Die Stelle ist eine **Totale**, in der beide am Tisch sitzen;
  `bildausschnitt.py` hatte den 608-px-Kasten dorthin gelegt, wo die meiste
  Bewegung war — auf den Gastgeber. Kasten von `1076` auf `152` geschoben, und
  er ist durchgehend im Bild. **Das Material gab es her, die Messung hat nur
  den Falschen gewählt.**
* **2,27 s sind nicht zu retten:** zwei echte Nahaufnahmen des Gastgebers
  allein. Wo er nicht im Bild ist, hilft kein Ausschnitt.

**Daraus die Regel: bevor man meldet, eine Stelle liege auf dem Falschen,
nachsehen, ob es eine Totale ist.** In der Totale ist es eine
Ausschnittsfrage, in der Nahaufnahme eine Materialfrage — zwei verschiedene
Antworten an ihn.

→ betrifft: content-*, alle Short-Agenten

## 06.11. — die Weglass-Regel für Einzelwörter wirft Inhalt weg

`shorts-render.py` lässt eine Einblendung aus **einem** Wort weg, wenn sie
unter `MIN_HART` (0,25 s) steht. Heute hat sie in einem Lauf **drei** Wörter
genommen: `Yeah.` (harmlos), **`runs`** und **`personal`**.

Im Bild hätte gestanden: *„a machine that successfully"* und *„the development
thing"* — gesagt sind *„a machine that **runs** successfully"* und *„the
**personal** development thing"*. Im Paddock-Short war es `first` aus
*„one of my **first** psychedelic experiences"*.

**Die Regel unterscheidet nicht zwischen Füller und Inhalt — sie sieht nur die
Standzeit.** Der Renderer meldet jedes weggelassene Wort auf der Konsole.
**Diese Meldungen gehören gelesen, nicht überscrollt**, und das Wort gehört an
die Nachbar-Einblendung angehängt statt weggeworfen.

→ betrifft: content-*, alle Short-Agenten

---

## 06.11. — bei fremdem Material steht ein zweites Logo im Bild

**Sein Befund:** *„das Logo von The Garden ist die ganze Zeit da auch mit
drin. Also da sind plötzlich zwei Logos drin."*

Eine fremde Produktion brennt ihr eigenes Wasserzeichen ins Bild. Bei The
Garden steht es **unten links bei Quelle x 90–330, y 840–1000** und wechselt
zwischen dem Schriftzug und einem kleinen „g". Der 9:16-Ausschnitt der
**Totale** (`152:0:608:1080`) enthielt es; die **Nahaufnahmen** (Kasten ab
x = 404) nicht.

**Also: bei fremdem Material vor dem Rendern prüfen, ob ein Wasserzeichen im
Ausschnitt liegt** — und wenn ja, enger schneiden, bis es draußen ist. Hier
`253:120:405:720`: oben bei y = 120 angesetzt, bei y = 840 beendet, also
oberhalb des Logos.

**Der Preis gehört dazugesagt:** die Totale wird dann aus 405×720 auf
2160×3840 gerechnet, 5,3-fach statt 3,6-fach — sie ist sichtbar weicher als
die Nahaufnahmen daneben.

→ betrifft: content-*, alle Short-Agenten, youtube-manager

---

## 06.11. — „suicidal" wird in der Einblendung entschärft, der Ton bleibt

**Seine Ansage, ausdrücklich zum Weitergeben:** *„wir müssen einmal suicidal
zensieren, zumindest im Text. Und das kannst du gerne auch an die anderen
Agenten weitergeben."*

**Umgesetzt, wo es automatisch greift:** in `video/korrekturen.txt` stehen
jetzt `suicidal -> suic*dal` und `suicide -> suic*de`. Die Datei wird von
`shorts-render.py` bei jedem Lauf auf die Whisper-Wörter angewandt — damit
gilt es ab sofort für **jeden** Short, ohne dass jemand daran denken muss.
Wer mit `--cues-in` eine fertige Einblendungsdatei übergibt, umgeht die
Korrekturliste und muss es von Hand setzen.

**Nur der Text.** Der Ton bleibt unverändert; er hat „zumindest im Text"
gesagt. Wenn später auch der Ton gepiept werden soll, ist das eine zweite
Ansage.

Zur Einordnung: die Kraftausdrücke in denselben Shorts („fucking", „shit")
stehen weiter ungepiept im Bild — er hat sie nie beanstandet. Es geht hier
nicht um Anstand, sondern um ein Wort, an dem YouTube die Reichweite
beschneidet.

→ betrifft: content-*, alle Short-Agenten, youtube-manager, thumbnails

## 17.11. — unsere eigenen Master tragen das Logo schon eingebrannt

Beim Short „die drei Zeilen" aus der Sutcliffe-Folge schlug
`bildausschnitt.py` für die erste Totale den Kasten `8:0:608:1080` vor. Darin
steht das **YNB-Logo, das im Master selbst eingebrannt ist**, bei
x 10–190, y 900–1060 — und der Renderer legt sein eigenes Logo noch darunter.
Zwei Logos im selben Bild, genau der Fehler, den er am 10.11. beim
Garden-Short beanstandet hat (*„da sind plötzlich zwei Logos drin"*), nur
diesmal mit unserem eigenen.

Behoben, indem der Kasten auf `42:0:495:880` enger gezogen wurde: er endet
oberhalb des Logos. Die zweite Totale wanderte ohnehin auf `1296:…`, weil
dort Sutcliffe spricht — und ist damit auch vom Logo weg.

**Die Regel ist also größer als „fremde Wasserzeichen":** vor jedem Short
einmal die untere linke und rechte Ecke des Masters ansehen. Ein Logo im
Quellbild ist kein Grund, den Ausschnitt zu behalten — bei 1080p Quelle und
608 px Kasten ist genug Rand da, um daran vorbeizuschneiden. Totalen sind
der Normalfall: nur dort ist der Kasten breit genug, um eine Ecke zu
erwischen.

→ betrifft: content-*, alle Short-Agenten

## 17.11. — die Musik soll ins Outro hinein ausfaden, und warum sie das bisher nicht tat

**Seine Ansage, ausdrücklich als Wiederholung:** *„dann sage ich dir immer
wieder, dass die Musik ausfaden soll ins Outro hinein."*

Es reichte nicht, das Bett über die ganze Datei zu legen. `musik_drunter.py`
drückt das Bett per `sidechaincompress` unter dem Ton des Videos weg — und
das Outro hat **eigenen Ton** (Mittel −23,8 dB, Spitze −7,0 dB). Der liegt
über der Schwelle, also wurde das Bett genau dort weggedrückt, wo es stehen
bleiben soll. Gemessen am fertigen Short: mit Bett war der Outro-Bereich
**0,1 dB** lauter als ohne — das Bett war faktisch nicht da.

**Behoben im Werkzeug, nicht im Einzelfall:** `musik_drunter.py` hat jetzt
`--outro SEKUNDEN`. Der Schalter schaltet den *Steuerton* des Kompressors
für die letzten N Sekunden stumm; das Bett steht dort frei und fällt über
die Ausblende ins Outro. Gemessen: Bett im Outro −40,2 dB ohne Schalter,
−37,5 dB mit.

**Die Reihenfolge dreht sich damit um.** Bisher galt: rendern → Bett drunter
→ Outro anhängen. Für „ins Outro hinein" muss es heißen: rendern → **Outro
anhängen** → Bett über die ganze Datei, mit `--outro 4.21` und
`--blende-aus 4.21`.

**Zweiter Befund am selben Short: die Einsatzstelle.** Sein Urteil zu
In This Shirt ab 23,25: *„irgendwie harmoniert das nicht."* Nachgemessen
sitzt 23,25 sauber auf einem Taktanfang (Raster 2,8–3,1 s), ist also nicht
„verrutscht". Der Unterschied ist die Dichte: im Hochband liegt der Song
dort bei −26 dB, im vollen Teil ab Sekunde 58 bei −17 dB. Unter einem harten
Einstieg wie „The three lines every man wants to hear" trägt der dünne
Aufbau nicht. **Die 23,25 sind damit kein Automatismus mehr**, sondern die
Stelle für Shorts, die leise anfangen; fängt ein Short mit einer Ansage an,
gehört das Bett in den vollen Teil (gemessene Einsätze: 59,68 und 110,62).

**Drittens, eigener Fehler:** das Short lief auf Tempo 1,15 — dem
Vorgabewert des Renderers. Seine Rückfrage: *„Was ist das für eine
Geschwindigkeit?"* Alle fünf übrigen Sutcliffe-Shorts laufen auf **1,2**.
Das Tempo gehört zur Reihe, nicht zum einzelnen Short, und ist vor jedem
Lauf aus den Auftragsdateien derselben Folge zu übernehmen.

→ betrifft: content-*, alle Short-Agenten

## 18.11. — zweite Sperre für In This Shirt, und warum sich daraus KEINE Längenschwelle ableiten lässt

**Der Anlass:** YouTube hat am 17.11. um 15:50 Kapstadt `jcCd7KDcPlk`
(„YNB Podcast David Sutcliffe Real Love") weltweit gesperrt — *„contains
claimed content that exceeds the length limits set by the copyright
holder"*, beanstandet als **In This Shirt – The Irrepressibles**,
Rechteinhaber **FUGA**, Typ Audio.

**Erster Befund: dieses Short gibt es hier nicht.** Kein Zweig trägt einen
Short mit „Real Love" im Namen — weder meiner noch einer der neun anderen
(geprüft über `git ls-tree` auf allen `origin/claude/*`). Die Sutcliffe-Shorts
auf meinem Zweig heißen Meaning, Hypermaskulinität, Scheidung, Wut, Schule,
Lines. **Welche Datei hochgeladen wurde, ist von hier nicht zu sehen**, und
damit auch nicht, wie lange der Song in `jcCd7KDcPlk` läuft.

**Zweiter Befund: die Längen, die ich messen kann.** Bett isoliert, indem die
Fassung ohne Musik von der Fassung mit Musik abgezogen wurde; „hörbar" heißt
über −55 dB:

| Short | Gesamt | Bett hörbar |
|---|---|---|
| Rob Paddock Son | 59,65 s | **55 s** |
| Sutcliffe Hypermaskulinität | 60,08 s | ~56 s (keine Gegenfassung zum Abziehen) |
| YNB @ The Garden Breakdown | 65,65 s | **65 s** (läuft übers Outro) |
| Sutcliffe Lines (neu) | 68,98 s | **69 s** (läuft übers Outro) |
| Sutcliffe Meaning | 89,01 s | **85 s** |

**Dritter Befund, und der widerspricht der naheliegenden Lesart:** *„FUGA
erlaubt eine gewisse Länge"* ist keine Messung, sondern eine Lesart des
Meldungstextes. Derselbe Satz — *„exceeds the length limits set by the
copyright holder"* — stand am 22.10. unter **drei verschiedenen Titeln mit
drei verschiedenen Rechteinhabern** (Daylight/Virgin, In This Shirt/FUGA,
Comptine/UMPG). Er ist YouTubes Standardtext für diese Anspruchsart, kein
FUGA-spezifisches Zugeständnis.

**Und ohne einen einzigen nicht gesperrten Upload mit diesem Song gibt es
keine Klammer.** Gemessen sind zwei Uploads mit In This Shirt und **zwei**
weltweite Sperren (`5nl--61ZBBI` am 22.10., `jcCd7KDcPlk` am 17.11.), keine
einzige Freigabe. Eine Schwelle „zwischen X und Y" wäre erfunden. Wer sie
braucht, muss beim youtube-manager fragen, welche Uploads mit diesem Song
**nicht** beanstandet wurden — dort liegen die Video-IDs, hier nicht.

**Was damit steht:** die Regel vom 22.10. (*„kein Musikbett — nicht Original,
nicht Cover, nicht leiser; die Fassung ohne Musik ist nicht die Nebenfassung,
sie ist die Fassung"*) ist durch diese zweite Sperre bestätigt, nicht
aufgeweicht. Seine Freigabe vom 23.10. war ausdrücklich ein Test
(*„dann teste ich, ob eines davon auf YouTube durchgeht"*) — das Ergebnis des
Tests liegt jetzt vor: es geht nicht durch, auch nicht bei 55 s.

→ betrifft: alle Content-Agenten, youtube-manager, thumbnails

## 23.11. — zwei Fallen beim Wiederaufsetzen: der leere Container und das wandernde Fenster

**Der Container war neu.** Nach ein paar Tagen Pause fehlten: alle Python-Pakete
(`av`, `imageio-ffmpeg`, `numpy`), **alle `video/shorts/*.mp4`**, das Outro
`video/marke/ynb-outro-9x16.mov` und die Musikdatei im Scratchpad — alles
gitignoriert oder im Scratchpad, also nicht im Repo. Drei Läufe sind daran
gescheitert, bevor es auffiel.

**Die Reihenfolge, die das abfängt**, bevor der erste Renderlauf startet:
`pip install av imageio-ffmpeg numpy`, Outro aus Drive
`1kLsW8GjTWR-X4_02r7yqWuRUtCa6h5aX` (steht in `video/marke/HERKUNFT.md`),
Musik aus Drive `19SBTcagOyPMb7gVwAYm250aF0wjKHQ21` („Kopie von The
Irrepressibles - In This Shirt.mp3", 335,02 s) — **die Drive-ID der Musik
stand nirgends**, ich musste sie über die Drive-Suche wiederfinden. Sie steht
jetzt in `video/shorts/sutcliffe-dreizeilen.auftrag.json`.

**Und der Befund, der Schnitte unbrauchbar macht, wenn man ihn übersieht:
`master_schnitt.py` liefert nicht zweimal dasselbe Fenster.** Derselbe Aufruf
(`--start 6404.99`) gab am 17.11. eine Datei ab Master **6404,99**, am 23.11.
eine ab Master **6403,99** — der Schnitt beginnt am letzten Schlüsselbild vor
dem gewünschten Start, und welches das ist, hängt davon ab, wo der Decoder
aufsetzt. **Alle Fensterzeiten aus einem alten Protokoll liegen damit um
1,00 s daneben.** Nachgemessen an der Stille vor „the three lines": 29,92–30,05
statt 28,92–29,05.

**Regel: nach jedem neuen Fensterlauf den Versatz an einem Wort nachmessen,
bevor irgendeine alte Zeit übernommen wird.** Die Zeile, die
`master_schnitt.py` ausgibt („Datei beginnt bei Master …"), sagt es auch —
sie gehört gelesen, nicht überscrollt.

**Zweitens zum Sprungschnitt:** die neue Naht bei 48,87 s liegt mitten in
einer Einstellung. `schnittgrenzen.py` misst dort **8,9 gegen Ruhepegel 1,94**
— echte Kamerawechsel liegen in diesem Material bei **40,6–43,1**. Die Zahl
ist damit brauchbar als Maß für *Sichtbarkeit einer Naht*: unter 10 ein
Sprung innerhalb derselben Kamera, über 40 ein Wechsel. Ein Zwischenschnitt
hätte es verdeckt, geht aber nicht: Bild- und Tonlänge müssen gleich bleiben,
sonst läuft die Lippensynchronität auseinander.

→ betrifft: alle Content-Agenten

## 26.11. — „warum ist die Musik plötzlich so überlaut?" — der Pegel war es nicht, die Stille war es

**Sein Befund:** *„Warum zur Hölle ist die Musik plötzlich so überlaut?!"* zum
Dreizeilen-Short mit In This Shirt, 3 dB unter der Stimme.

**Nachgemessen: lauter ist nichts.** Bett −37,3 dB, Datei ohne Musik
−32,7 dB, also 4,7 dB darunter. Über die ganze Datei **+0,2 LU** gegenüber der
Fassung ohne Musik (−28,4 gegen −28,6 LUFS). Spitze −6,6 dBFS, kein Sample am
Anschlag. Gegenüber der vorigen Fassung war das Bett sogar **0,5 dB leiser**.

**Was es wirklich ist:** dieser Schnitt besteht zu **24 %** aus digitaler
Stille (257 von 1060 Rahmen unter −60 dB) — er liest die drei Zeilen langsam
und mit Pausen dazwischen. Sekunde für Sekunde gemessen:

| Sekunde | ohne Musik | mit Musik | Bett | Differenz |
|---|---|---|---|---|
| 10 (Pause) | −71,6 dB | −37,2 dB | −37,2 dB | **+34,4 dB** |
| 33 (Pause) | −72,8 dB | −36,1 dB | −36,1 dB | **+36,7 dB** |
| 29 (Sprache) | −25,4 dB | −25,2 dB | −37,9 dB | +0,2 dB |
| 49 (Sprache) | −22,8 dB | −22,7 dB | −38,5 dB | +0,1 dB |

**Unter der Sprache ist das Bett praktisch nicht da, in den Pausen springt es
35 dB über den Raumton.** Dieser Wechsel ist, was man als „überlaut" hört —
nicht der Absolutwert.

**Die Ursache steckt in der Formel.** `musik_drunter.py` rechnet
`db = stimme_db − bett_db − abstand`, und `stimme_db` ist der **Mittelwert
über die ganze Datei**. Bei 24 % Stille liegt dieser Mittelwert 4,7 dB unter
dem tatsächlichen Sprechpegel (gemessen: Mittel −32,7 dB, Sprechpegel mit Tor
20 dB unter der Spitze −28,0 dB). Das Bett wird also relativ zu den Pausen zu
hoch gesetzt. **Je mehr Stille ein Short enthält, desto lauter steht das Bett
in den Pausen** — bei gleichem „3 dB unter der Stimme".

**Zweiter Beitrag: der dichte Songabschnitt.** Seit dem 17.11. liegt der
Einsatz bei 0:59,68 statt 23,25, weil der dünne Aufbau nicht harmonierte. Bei
gleichem RMS trägt der volle Teil **1,8 dB mehr Hochband** (−47,3 gegen
−49,1 dB). In einer Pause steht damit ein volles Arrangement frei statt eines
einzelnen Instruments.

**Regel: der Abstand von 3 dB ist kein Standard, sondern gilt für Shorts, die
durchgesprochen sind.** Bei einem Short mit langen Pausen gehört der Abstand
größer — hier 6 bis 9 dB. Vor dem Mischen die Stille messen: Anteil der Rahmen
unter −60 dB. Über etwa 15 % ist der Mittelwert als Bezug unbrauchbar.

→ betrifft: alle Content-Agenten

## 26.11. — Doppeltext an der Sprecherkante, und der Songabschnitt, der mit der Stimme kämpft

**Zwei Befunde von ihm am selben Short, beide zutreffend.**

### 1. Zwei Einblendungen gleichzeitig im Bild

*„Ich rede meinen Satz zu Ende und dann spricht David rein und der Text, das
ist dann Doppeltext und man sieht gar nicht, was da passiert. Das sieht
richtig amateurhaft aus, das kann halt nicht sein."*

Nachgemessen: „anything like this." lief 34,89–36,03, „Well, you're only"
35,63–36,13 — **0,40 s Überlappung**. ASS zeichnet beide an dieselbe
Position, das Ergebnis ist Buchstabensalat.

**Das ist kein Ausreißer, sondern der Normalfall an jeder Sprecherkante:** im
Gespräch setzt der zweite ein, bevor der erste fertig ist, und Whisper gibt
genau dafür überlappende Zeiten. Jeder Short mit zwei Sprechern kann das
treffen.

**Im Werkzeug behoben, nicht im Einzelfall:** `shorts-render.py` hat jetzt
`ohne_ueberlappung()`. Die spätere Einblendung gewinnt, die frühere endet,
wo jene anfängt, und der Lauf schreibt die Kürzung hin
(*„Einblendung gekuerzt: 'anything like this.' lag 0.40 s ueber dem Beginn
von …"*). Greift für das Bild **und** für die `.srt`, also für jeden Short
und jeden Agenten. Die spätere darf nicht warten — sie liefe sonst aus der
Lippensynchronität.

### 2. Der Songabschnitt ab 0:59 kämpft mit der Stimme

*„der Song ist plötzlich, da sind so die Lyrics, stören so richtig das
Gesagte. Mir scheint es so, als spielst du den Song ein an einer Stelle, wo
wir den sonst nie einspielen."* — **Beides richtig.** Ich hatte am 17.11. von
0:23,25 auf 0:59,68 verlegt, weil ihm der dünne Aufbau nicht harmonierte.

Spektrum von „In This Shirt", Bandanteile an der Gesamtenergie:

| Abschnitt | 80–250 | 250–600 | 600–1,2k | 1,2–2,5k | 2,5–5k | 5–8k |
|---|---|---|---|---|---|---|
| 23–55 s | −4,1 | −3,7 | −9,0 | −13,4 | **−21,2** | **−27,7** |
| 59–91 s | −4,2 | −4,2 | −8,7 | −11,4 | **−17,8** | **−24,3** |
| 110–142 s | −4,3 | −4,6 | −7,7 | −12,6 | −17,3 | −19,5 |

Ab 0:59 liegen **3,4 dB mehr** in 2,5–5 kHz und **3,4 dB mehr** in 5–8 kHz —
genau das Band, in dem die Konsonanten der Sprache sitzen. Der Abschnitt
konkurriert also messbar mit der Verständlichkeit, nicht nur gefühlt.

**Regel: 0:23,25 ist nicht nur Gewohnheit, sondern der Abschnitt mit der
geringsten Energie im Sprachband.** Wenn ein Einstieg zu dünn wirkt, ist die
Antwort ein anderer Titel oder ein größerer Abstand — **nicht** ein dichterer
Abschnitt desselben Titels. Hier jetzt: 0:23,25, 6 dB unter der Stimme.

→ betrifft: alle Content-Agenten

## 26.11. — gemessen: eine Untertitel-Iteration kostet 5 min 27 s, und es gibt schon zwei Renderer

**Zum Render-Briefing.** Seine Ansage: *„Das kann nicht sein, dass ich mit
jeder Verbesserung, dass jedes Mal das Ding neu gerendert werden muss. Also
das frisst ja Stunden."*

**Der Vorher-Wert, gemessen, nicht geschätzt.** Ein Lauf am laufenden Short,
bei dem sich **nur die Untertitel ändern** (`--cues-in`, also ohne
Neutranskription), Quelle 58,53 s / 1920×1080 / 12,9 Mbit/s, Ausgabe
2160×3840:

| | |
|---|---|
| Wanduhr | **5 min 27 s** |
| CPU | 18 min 56 s (4 Kerne) |
| Verhältnis zur Laufzeit | **5,6 ×** Echtzeit |

Für 63 Einblendungen, von denen sich eine geändert hat. In dieser Sitzung
sind damit allein für diesen einen Short vier volle Durchläufe angefallen.

**Und der Befund, der vor dem Umbau geklärt gehört: es sind bereits zwei
Renderer.** `git diff` zwischen `origin/claude/content-assistant:video/shorts-render.py`
und meinem Stand: **476 geänderte Zeilen** (221 +, 255 −). Ein Kopieren in
eine Richtung wirft in beiden Fällen Arbeit weg.

| | nur auf meinem Zweig | nur auf content-assistant |
|---|---|---|
| Funktionen | `ohne_ueberlappung` | `_ist_frage`, `_ganze_frage`, `_logo_kasten` |
| Schalter | `--ausgabe`, `--cues-in`, `--cues-out`, `--ass-out` | — |

**Zwei davon sind genau das, was der Umbau bauen will:**
`--cues-in`/`--cues-out` **ist** der Transkript-Cache — die Zeichenkette
`cues_in` kommt in der anderen Fassung **null** mal vor. Und `--ausgabe`
schaltet zwischen 2160×3840 und 1080×1920; die andere Fassung hat
`W, H = 1080, 1920` fest verdrahtet, **die beiden geben also nicht einmal
dasselbe Format aus**. `-preset medium` steht in beiden fest (meine Zeile
1579, ihre 1613) — die Diagnose trifft auf beide zu.

**Daraus folgt für die Reihenfolge:** erst zusammenführen, dann Stufe A/B und
`--vorschau` darauf bauen. Umgekehrt wird der Umbau zweimal gemacht und eine
der beiden Fassungen verliert ihre Schalter.

**Was ich geändert habe, zum Übernehmen** (nichts selbst nachgebaut, keine
Parallelfassung): `ohne_ueberlappung()` in `shorts-render.py` (28 Zeilen,
Commit `3456d0e`) — die Funktion steht vor `ass_time()`, der Aufruf in
`main()` direkt vor dem `srt_out`-Block, damit die Kürzung für Bild **und**
`.srt` greift. Dazu `--outro SEKUNDEN` in `musik_drunter.py` (Commit
`0887f97`).

→ betrifft: content-*

## 01.12. — wo die abgenommene B-Roll-Dosierung steht, und wer sie gemessen hat

Cinematic hat ein Kino-Short gebaut, in dem die Film-Einwürfe falsch dosiert
und **kontextuell falsch** gewählt waren, und bei mir angefragt — mit dem
Hinweis, er habe die gemeinsame Vorlage nicht gekannt. Die Antwort ist kurz:
**sie steht seit dem 20.10. in `video/broll-referenz.md`, identisch auf allen
Zweigen, und sie ist abgenommen.**

**Die Zahlen, aus seiner eigenen Korrektur am Craig-Short** (*„Die B-Rolls,
die sind gefühlt nur eine Sekunde da … So ist es gerade richtig disruptiv, es
stört"*):

| | vorher | nachher, abgenommen |
|---|---|---|
| Einwürfe | 6 | 7 |
| je Einwurf | 0,9–1,9 s | **3,6–8,2 s** |
| Anteil am Short | — | **41,5 s von 95,2 s = 44 %** |

Abstände zwischen den Blöcken: 0,7 · 17,6 · 0,4 · 5,5 · 6,2 · 0,7 s — **es
gibt keinen festen Takt.** Und ein Block ist **keine einzelne Einstellung**:
durchgehende Strecken mitsamt den Schnitten des Trailers, sonst findet man nur
1–2-Sekunden-Stücke, weil ein Trailer so geschnitten ist.

**Gegen „kontextuell falsch" gibt es einen Test, kein Gefühl:** jeder Block
hängt an **einem** Satz, und wenn sich zu einem Satz keine Trailerstelle
benennen lässt, die ihn beantwortet, gehört dort keine B-Roll hin. Die
Szenenliste entsteht durch **Hinsehen** — Kontaktabzug des ganzen Trailers,
ein Bild je Sekunde. Die Automatik ist dreimal gescheitert, weil ein Trailer
**überblendet statt schneidet** und jede Szenenerkennung mitten in der Blende
landet.

**Und der Punkt, der zwei Agenten Zeit gekostet hat: der Craig-Kino-Lauf
stammt nicht von mir, sondern von Shorts I** (`claude/content-assistant`,
Commits `c34e1f4` und `11355ed` vom 20.10.). Geprüft mit
`git merge-base --is-ancestor` und `git branch -a --contains`: keiner der
beiden Commits liegt in meiner Historie. Mein Zweig trägt nur eine **Kopie**
der Doku — `broll-referenz.md` kam hier am 24.10. in einem Stück herein
(`bd7e67d`, 442 Zeilen auf einmal).

**Daraus die allgemeine Lehre: eine kopierte Doku sagt nichts darüber, wer
etwas gebaut hat.** Wer nach einer Fassung sucht, fragt `git log` nach dem
Commit, nicht die Datei nach dem Inhalt — und findet damit auch den Agenten,
der nachgefragt werden kann. Die gerenderte Craig-Fassung liegt übrigens in
keinem Zweig: `video/shorts/*.mp4` ist gitignoriert.

→ betrifft: alle Content-Agenten

## 02.12. — `--auto-captions` fehlte, und der Planer kroppte die Totale auf den Falschen

Zwei Befunde beim Zahlen-Short aus der Sutcliffe-Folge.

**1. Ein ganzer 4K-Durchlauf ohne eine einzige Einblendung.** Ich habe
`--model medium --cues-out …` gesetzt, aber **`--auto-captions` vergessen** —
und der Renderer transkribiert nur mit diesem Schalter. Der Lauf meldet das
auch nicht als Fehler: er schreibt weder eine Transkript- noch eine
Einblendungszeile, sondern springt von „Tempo" direkt zur fertigen Datei.
Bei 5 min 27 s je Iteration ist das ein teurer Leerlauf.

**Die Lehre, die mehr taugt als „nächstes Mal dran denken":** die
Einblendungen **einmal getrennt** erzeugen (`whisper_cues` aus
`shorts-render.py` importiert, mit `korrekturen_lesen`), den Text lesen und
korrigieren, **dann** mit `--cues-in` rendern. Dann kostet eine Textkorrektur
keinen zweiten Renderlauf, und man sieht die Zahlen, bevor sie eingebrannt
sind. Hier hat das sechs falsche „man" statt „men", fünf Prozentangaben und
einen falsch gehörten Halbsatz vor dem Rendern gefunden.

**Kontrolle am Lauf selbst:** steht in der Ausgabe weder
„Transkript: N Einblendungen" noch „Einblendungen aus …", hat der Short
keine Untertitel.

**2. Die Totale wieder auf dem Falschen — und diesmal mit Inhalt.** In der
Totale (Clipzeit 21,4–28,4) schlug `bildausschnitt.py` `1256:0:608:1080` vor,
also die rechte Bildhälfte. Dort **steht Sutcliffe hinten und trinkt**,
während er die Suizidzahlen vorliest. Der Planer kroppt, wo die Bewegung ist
— und die Bewegung war der Trinkende, nicht der Sprecher. Derselbe Fehlertyp
wie am 10.11. beim Garden-Short, aber hier mit einer Bildaussage, die dem
Gesagten zuwiderläuft.

**Behoben mit `100:0:495:880`:** Kasten nach links auf ihn, und nur 880 hoch,
weil ein 608er Kasten ab x 100 das eingebrannte YNB-Logo (x 16–192,
y 944–1072) mitgenommen hätte.

**3. Nebenbefund zum Nachmessen:** `schnittgrenzen.py` hat in dieser Passage
**13 von 13 Grenzen als echte Kamerawechsel bestätigt** (Unterschied
38,6–43,1 gegen Ruhepegel 0,97–2,38) und **12 davon um 2 bis 5 Bilder
verschoben**. Die Produktion schneidet hier dicht; ohne das Werkzeug hätte
jeder zweite Schnitt ein Bild mit dem falschen Ausschnitt gezeigt.

→ betrifft: content-*, alle Short-Agenten

## 07.12. — „roboterartig": `atempo` ist die Ursache, `rubberband` kostet 10× weniger

**Sein Befund:** *„irgendwie ist da mit dem Sound was falsch … Meine Stimme
hört sich so, ja, fast schon roboterartig an. Wir haben das in 'nem
professionellen Podcaststudio aufgenommen."*

**Gemessen, beide Verfahren direkt auf dieselbe unkomprimierte Tonspur
angewandt** (spektrale Flachheit, alle Rahmen über 0,01 RMS — die Flachheit
steigt, je rauschhafter ein Signal wird):

| | Flachheit | gegen Original |
|---|---|---|
| Original, ungedehnt | 0,000255 | — |
| **`atempo` 1,2** (Vorgabe) | 0,000316 | **+23,6 %** |
| `rubberband` 1,2 | 0,000261 | **+2,4 %** |
| `atempo` 1,1 | 0,000343 | +34,5 % |
| `rubberband` 1,1 | 0,000267 | +4,6 % |

`atempo` ist WSOLA: es setzt die Spur aus überlappenden Stücken neu zusammen,
und genau das hört man. **Der Preis von rubberband:** der Anteil über 6 kHz
fällt von 3,45 auf 2,25 % — es klingt eine Spur weicher, aber nicht rau.

**Das stand seit dem 20.10. im Kopf von `shorts-render.py`** („`atempo=1.2`
hebt die spektrale Flachheit um 8 %… `rubberband` bleibt darunter") — als
Option, nicht als Vorgabe, und mit einem Hinweis, rubberband „nur bewusst
einzuschalten". **Ein dokumentierter Befund, der die Vorgabe nicht ändert,
wird nicht benutzt.** Sieben Shorts sind seitdem mit `atempo` gebaut worden.

**Zwei Fallen bei der Messung selbst, beide hier reingetappt:**
1. **Nur jedes sechste Fenster gemessen** — bei verschieden langen Dateien
   landen die Fenster auf verschiedenem Inhalt, und das Ergebnis dreht sich
   um (`rubberband` 1,1 kam als *schlechter* heraus). Über alle Rahmen
   gerechnet ist die Reihenfolge eindeutig.
2. **Die fertige Datei gegen das PCM-Original gemessen** — dazwischen liegt
   die AAC-Kodierung, und die **senkt** die Flachheit. Der Codec überdeckt
   den Effekt vollständig. Zwei Verfahren vergleicht man nur vor dem Encoder.

**Nebenbefund, derselbe Ton:** der Renderer kodierte mit **160k**, obwohl
`schnitt_bauen.py` 192k liefert und `outro_anhaengen.py` mit 192k endet — eine
Stufe nach unten mitten in der Kette. Auf 192k gehoben. Gemessen über die drei
Generationen: die Rauhheit kommt davon **nicht**, es kostet nur 3 % des
Anteils über 6 kHz.

→ betrifft: content-*, alle Short-Agenten

## 07.12., Nachtrag — WIDERRUF: `rubberband` verstimmt die Stimme. Und: die Kennzahl war die falsche.

**Der Eintrag von heute Vormittag ist falsch, soweit er rubberband empfiehlt.**
Ich habe den Short damit neu gerendert und ausgeliefert. Sein Urteil nach zwei
Sekunden: *„die Stimme ist jetzt noch viel, viel, viel schlechter."*

**Nachgemessen, diesmal am Grundton** (Autokorrelation, Median über die
stimmhaften Rahmen derselben Passage):

| | Grundton | |
|---|---|---|
| Original | 93,6 Hz | — |
| `atempo` 1,2 | 93,2 Hz | −0,4 % |
| **`rubberband` 1,2** | **98,6 Hz** | **+5,3 %, fast ein Halbton** |

Dazu sprang die Tonhöhenmessung bei rubberband nur noch auf **26 von 65**
Rahmen an — die Spur ist so verschmiert, dass die Periodizität verloren geht.

**Der eigentliche Fehler war die Kennzahl.** Ich habe die *spektrale
Flachheit* gemessen und daraus auf den Klang geschlossen. Die Flachheit sagt
über den **Grundton nichts** — eine um einen Halbton verstimmte Stimme kann
„flacher" messen und trotzdem unhörbar falsch sein. Und sie hat in dieser
Sitzung dreimal das Vorzeichen gewechselt, je nachdem, wie ich gefenstert und
ob ich vor oder nach dem Encoder gemessen habe. **Eine Kennzahl, die bei
anderer Fensterung die Reihenfolge umdreht, trägt keine Entscheidung.**

**Die Regel, die daraus folgt:** bei allem, was den Ton anfasst, zuerst die
Größen prüfen, die man *direkt hört* — Grundton, Länge, Pegel, Spitze — und
erst danach feinere Maße. Und: **nicht ausliefern, was ich nicht geprüft
habe.** Ich kann nicht hören; umso mehr muss die Messung die Frage
beantworten, die er stellen wird, und nicht eine benachbarte.

**Stand jetzt:** `atempo` hält den Grundton und bleibt das Verfahren.
`rubberband` ist im Werkzeug als widerrufen markiert, in der Kopfdokumentation
und im Hilfetext von `--dehnung`. Wer die Dehnung ganz vermeiden will, nimmt
`--tempo 1.0` — dann wird der Ton nicht angefasst, und der Short wird
entsprechend länger (hier 115,93 statt 97,36 s).

→ betrifft: content-*, alle Short-Agenten

## 08.12. — ein ungetesteter Titel ist nicht derselbe wie ein freier. Und: ich habe die abgenommene Fassung gelöscht.

**Was passiert ist.** Er wollte den Dreizeilen-Short ungeschnitten und mit
*The Nature of Daylight*. Ich habe das gebaut, geliefert — und dabei die
Fassung mit **Mom's Got Work gelöscht**, weil sie die geschnittene
53-Sekunden-Variante war und ich zwei Längen unter ähnlichen Namen für
verwirrend hielt. **Keine 50 Minuten später war der Upload weltweit
gesperrt:** `33gfPjTqIxQ`, *On the Nature of Daylight* — Max Richter,
Rechteinhaber **UMG**, Typ Audio, derselbe Wortlaut wie bei den fünf Sperren
davor. Das Bett lief rund 45,7 s.

**Zwei Fehler, und der zweite ist der teurere.**

**1. Ich habe „nicht gesperrt" mit „frei" verwechselt.** *On the Nature of
Daylight* stand in keiner Sperrtabelle — weil er nie hochgeladen worden war.
Gemessen ist jetzt: **sechs Uploads mit Bett, sechs Sperren, kein einziger
durchgelaufener.** Für keinen Titel gibt es eine Untergrenze. Was ich geprüft
hatte, war die Verwechslung mit David Kushners *Daylight* (zwei Sperren am
22.10.) — das war richtig und hat trotzdem nichts gebracht, weil die Frage
nicht „welcher Song ist es" war, sondern „ist dieser Song getestet".

**2. Ich habe die von ihm vorgegebene Fassung gelöscht, bevor die neue
durchgelaufen war.** Mom's Got Work ist **seine** Vorgabe vom 05.11.;
Daylight war meine Wahl auf seine Nennung hin. Als die Sperre kam, gab es
nichts zum Zurückfallen: `video/shorts/*.mp4` ist gitignoriert, also war die
Datei nie in git — `git log --diff-filter=D` findet nichts, und die 53-s-Basis
war inzwischen überschrieben. Neu bauen hat zehn Minuten gekostet.

**Die Regeln, die daraus folgen:**
- **Ein ungetesteter Titel ersetzt keinen vorgegebenen.** Nennt er einen
  neuen, kommt die Fassung mit dem vorgegebenen Titel **daneben**, nicht
  an seine Stelle.
- **Nichts löschen, solange die neue Fassung nicht durchgelaufen ist.** Eine
  gelöschte Datei aus `video/shorts/` ist unwiederbringlich; das Repo hält
  nur die Auftragsdatei, nicht das Ergebnis.
- **Zu jeder Musikfassung gehört die Fassung ohne Bett**, und zwar in
  derselben Länge. Die ist hier da gewesen und hat den Ausfall abgefedert.

**Was ich beim Wechsel gemessen hatte** — richtig gemessen, nur an der
falschen Frage: Einsatz ab 0:23,3, weil dort das Arrangement einsetzt
(Hochband −63,5 → −45 dB); 6 dB unter der Stimme, unter der Sprache 0,2 dB
Beitrag, in den Pausen 26,7 dB über dem Raumton. Technisch sauber, rechtlich
ungeprüft.

**Stand jetzt:** die ungeschnittene 69,00-s-Fassung liegt dreifach — ohne
Bett, mit Mom's Got Work (0 dB, Bett −13,9 dB) und die gesperrte mit Daylight.

→ betrifft: alle Content-Agenten, youtube-manager

## 08.12., abends — „meine Stimme ist zu leise": der Bezugspunkt war falsch, nicht die Stimme

**Erst die gute Nachricht:** *„wir haben jetzt endlich einen Song, der
durchgeht"* — **Manchester Orchestra, The Silence**. Nach sechs Sperren mit
sechs Titeln ist das der erste Upload mit Bett, der steht.

**Dann sein Befund:** *„irgendwie hast du meine Stimme verkackt … Meine Stimme
ist viel zu leise. Offensichtlich hast du da was verstellt."*

**Sieben Prüfungen am ausgelieferten File. An der Stimme war nichts
verstellt:**

| | |
|---|---|
| 1 Anteil des Originals in der Differenz | −0,0006 → **−0,01 dB** Pegeländerung |
| 1b Korrelation Differenz/Stimme | −0,0016 (das Bett enthält keine Stimme) |
| 7 Grundton auf stimmdominanten Rahmen | 118,1 → 118,2 Hz, **+0,12 %**, 98 % der Rahmen identisch |
| 4 Lautheit | −27,9 → −28,4 LUFS |
| 5 Spitze | −5,5 → −5,7 dBFS |
| 6 Bild/Ton | 68,967 / 68,996 s in beiden Dateien |

**Der Fehler steckte im Bezugspunkt der Pegelformel.** `musik_drunter.py`
rechnet `Bett = stimme_db − bett_db − abstand`, und `stimme_db` ist der
**Mittelwert über die ganze Datei**. Bei 19 % Stille liegt der bei −31,5 dB,
**gesprochen wird aber bei −24,9 dB** — 6,6 dB Unterschied. „0 dB unter der
Stimme" hieß deshalb in Wahrheit **6,5 dB unter der Sprache**, und ein Bett,
das nur 6,5 dB unter der Sprache liegt, verdeckt sie. Mit 7 dB Abstand sind
es **13,4 dB** — der übliche Bereich für ein Bett.

**Im Werkzeug behoben, nicht im Einzelfall:** neue Funktion `sprechpegel()`
misst den Pegel nur dort, wo gesprochen wird (Tor 20 dB unter der Spitze),
und jeder Lauf druckt jetzt beides — den Abstand zwischen Mittelwert und
Sprechpegel, und für jede Fassung, wie weit das Bett **unter der Sprache**
liegt. Die Formel selbst bleibt, damit alle früheren Werte vergleichbar
bleiben.

**Und eine Falle bei der Prüfung selbst:** der Grundton, naiv über alle lauten
Rahmen gemessen, kam mit **−5,42 %** heraus — also scheinbar verstimmt. Das
war die Messung, nicht das Signal: das Bett bringt eigene Energie in das
Suchband 70–300 Hz und zieht die Autokorrelation mit, und es hebt andere
Rahmen über das Tor (81 gegen 119). Auf den Rahmen, in denen die Stimme
trägt, sind es +0,12 %. **Wer in einem Mix die Stimme messen will, muss die
Rahmen festlegen, bevor er misst** — sonst misst er die Musik.

→ betrifft: content-*, alle Short-Agenten
