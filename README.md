# Farsi-Lernpfad · Lern Farsi mit Arash

Lernplattform für Persisch (für deutschsprachige Studierende) – läuft auf **GitHub Pages**, speichert den Fortschritt im eigenen Firebase-Projekt `lern-farsi-arash` (Bereich `farsi`).

## Dateien

| Datei | Zweck |
|---|---|
| `index.html` | Lernpfad für Studierende: Code-Login, Lektionsübersicht mit Fortschritt |
| `lektion.html` | spielt eine Lektion ab (`lektion.html?id=01`) |
| `konsole.html` | deine Konsole: Klassen, Codes, Freigaben, Fortschritt |
| `assets/` | Design, Firebase-Verbindung, Übungs-Engine |
| `lektionen/index.json` | Liste aller Lektionen (Reihenfolge, Titel, Status) |
| `lektionen/01-alphabet.json` | Lektion 1: das Alphabet |
| `firebase-regeln.json` | Sicherheitsregeln für den Bereich `farsi` |

## Einrichten (einmalig)

1. **Ordner hochladen**: den ganzen Ordner `farsi` in dein GitHub-Pages-Repo legen (z. B. `arashguitoo.github.io/farsi/`). Der Link für Studierende ist dann `…/farsi/index.html`.
2. **Firebase-Regeln**: Firebase-Konsole → Realtime Database → Regeln. Inhalt von `firebase-regeln.json` komplett einfügen → Veröffentlichen.
3. **Konsole öffnen** (`…/farsi/konsole.html`), mit deinem Konto aus Firebase → Authentication anmelden, Klassen anlegen (z. B. „Klasse A“, „Klasse B“), Namen eintragen → Codes entstehen automatisch.
4. Codes verteilen: 🖨 Zettel drucken oder 📋 Anleitung pro Person kopieren.

**Nur mit Code:** Lernpfad, Lektionen und Wortschatz-Trainer öffnen sich nur mit einem gültigen persönlichen Code (kein Gast-Modus). Wird ein Code in der Konsole gelöscht oder deaktiviert, wird die Person beim nächsten Öffnen abgemeldet. Lehrkräfte, die in Konsole oder Lehrer-Übersicht angemeldet sind, können Lektionen auf diesem Gerät 30 Tage lang auch ohne Schülercode öffnen. Hinweis: Das ist eine Zugangssperre der Oberfläche – die Lektionsdateien liegen weiterhin öffentlich im GitHub-Repository.

> Die Seiten laufen über GitHub Pages bzw. einen Webserver, **nicht** per Doppelklick auf die Datei (die Lektionen werden als JSON nachgeladen).

## Bereiche: Anfänger · Fortgeschritten 1 · Fortgeschritten 2 · Konversation

Die Startseite zeigt vier Knöpfe. Jede Lektion gehört zu einem Bereich (Feld `"bereich"` in `lektionen/index.json`: `a`, `f1`, `f2`, `k`). Die Bereiche selbst stehen oben in `index.json` unter `"bereiche"`.

In der Konsole unter **🔓 Freigaben** schaltest du pro Klasse
- den **ganzen Bereich** (fette Zeile) – gesperrt heißt: alle Lektionen darin sind zu,
- und darunter **jede Lektion einzeln** frei.

### Aufteilung

- **Anfänger (Persisch I / Grundkurs):** alle Lektionen 1–26 – vom Alphabet über Passiv und Relativsätze bis zu den Bedingungssätzen.
- **Fortgeschritten 1:** beginnt mit dem Einstufungstest, danach 15 Lektionen (`f101`–`f115`) zum Lernen zu Hause. Jede Lektion hat einen **Alltagstext** und einen **Sachtext** (z. B. Frühstück heute ↔ Essgewohnheiten früher), einen Dialog, zwei Grammatikteile, „Wer passt zu wem?“ und Umgangssprache. Die Texte werden von ca. 150 auf ca. 350 Wörter länger.
  Themen: 1 Frühstück · 2 Wohnen · 3 Zeit · 4 Familie · 5 Arbeit & Geld · 6 Gesundheit · 7 Medien & Finglisch · 8 Kalender & Nouruz · 9 Yazd & Qanate · 10 Umwelt · 11 Literatur · 12 Teppich & Handwerk · 13 Geschichte · 14 Zwischen zwei Ländern · 15 KI & Übersetzen.
  Gebaut mit `f1_bauen.py` aus `f1_daten1.py`–`f1_daten5.py`; `index_bauen.py` erkennt `f1NN-*.json` automatisch (Bereich f1, Voraussetzung f1test).
- **Fortgeschritten 2:** 15 Lektionen (`f201`–`f215`), **ohne Umschrift** (der „abc“-Knopf ist ausgeblendet, die Aussprache-Spiele im Wortschatz-Trainer überspringen F2-Wörter). Pro Lektion ca. 2.200 Wörter Lesestoff:
  ausführlicher **Sachtext** (ca. 800–900 Wörter, mit Wortschatz im Kontext und Zusammenfassung), **Alltagstext** (ca. 450–550 Wörter), **drei Dialoge** (je 13–16 Zeilen, feste Figuren: Jonas, Leyla, Dr. Sadeghi, Bardia, Herr Rahimi), **„Gut zu wissen“** (drei Infotexte), vier Wortfelder (ca. 53 Wörter), Synonyme & Gegensätze, zwei Grammatikteile, Redemittel mit Schreibaufgabe und „Wer passt zu wem?“.
  Themen: 1 Persisch in drei Ländern · 2 Teheran · 3 Persischer Garten · 4 Kino · 5 Musik · 6 Mirzakhani & Frauen in der Wissenschaft · 7 Safran & Pistazien · 8 Taarof · 9 Asiatischer Gepard · 10 Wissenschaftsgeschichte · 11 Pressesprache · 12 Iraner in Deutschland · 13 Wüste Lut & Klima · 14 Kalligrafie · 15 Was ist ein gutes Leben?
  Gebaut mit `f2_bauen.py` aus `f2_daten1.py`–`f2_daten5.py` (Grundlage) und `f2_plus1.py`–`f2_plus5.py` (Erweiterungen); Baukasten `f2.py`.
- **Konversation:** 15 Sitzungen (K1–K15), je ca. 80 Karten: Lernpfad (Worum geht’s → 3–4 Wortfelder mit je ~12 Wörtern → Verben & Wiederholung → Redemittel → Situationen & Reaktionen → Modelldialog → Lesen → Gut zu wissen → Vorbereitung), Texte & Dialoge (2. Dialog, 2. Text) und Trainingspaket (Wort-Marathon, Redemittel, Lückensätze, Satzbau). Rund 60 Wörter pro Sitzung im Wortschatz-Trainer. Kein Hörverstehen. Erzeugt mit `farsi-werkzeuge/k_bauen.py` aus `k_daten1–3.py` + `k_plus1–3.py`.

### Einstufungstest vor Fortgeschritten 1

`f1-test.json` („Großer Test Persisch I“, 20 Abschnitte, über 200 Aufgaben – deckt den ganzen Grundkurs ab) steht am Anfang von Fortgeschritten 1. Die Lektionen von Fortgeschritten 1 haben in `index.json` `"voraussetzung": "f1test"` und öffnen sich erst, wenn **alle Abschnitte** gemacht sind und **insgesamt ≥ 70 %** (`"bestehen": 70`) erreicht sind. Der Stand hängt am persönlichen Code. Stellst du eine Lektion in der Konsole ausdrücklich auf „🔓 offen“, ist sie auch ohne Test offen.

## Zwei (oder mehr) Klassen

Jede Person hat einen eigenen Code und gehört zu einer Klasse. Unter **Freigaben** stellst du pro Klasse ein, welche Lektion offen ist – so kann Klasse A schon Lektion 2 haben, während Klasse B noch bei Lektion 1 ist. „Standard“ richtet sich nach `standard` in `lektionen/index.json`.

## Neue Lektion hinzufügen

1. Datei `lektionen/02-….json` anlegen (Aufbau wie Lektion 1).
2. In `lektionen/index.json` beim Eintrag `"datei": "02-….json"` ergänzen und `"standard": "offen"` oder `"bald"` setzen.
3. Hochladen – fertig. Die Konsole erkennt die Lektion automatisch.

## Lehrer-Übersicht (`lehrer.html`)

Passwortgeschützt (gleiches Konto wie die Konsole), erreichbar über **📖 Lehrer-Übersicht** in der Konsole. Zeigt alle Lektionen mit Zusatz- und Umgangssprache-Teil und Wortschatz – jede Karte lesbar mit **Lösungen**, Umschrift, Übersetzung, Ablenkern.

- Jede Karte hat eine Nummer, z. B. **L3·S8·K4** = Lektion 3, Station 8, Karte 4 (Z = Zusatz, U = Umgangssprache, WS = Wortschatz).
- **▶ ausprobieren** öffnet die Station direkt so, wie die Studierenden sie sehen.
- **✏️ Korrektur** speichert eine Notiz zur Karte. Über den Knopf unten rechts kannst du alle offenen Korrekturen **kopieren** und an Claude schicken – mit Nummer und Inhalt, damit sie gezielt eingearbeitet werden.
- Suche über alle Lektionen (Persisch, Umschrift, Deutsch) und Druckansicht.
- Damit die Korrekturen auf allen Geräten gespeichert werden, braucht Firebase die Regel `korrekturen` (in `firebase-regeln.json` enthalten). Ohne sie bleiben die Notizen im Browser.

## Wortschatz-Trainer (`wortschatz.html`)
- **🔍 Wörterbuch** oben auf der Seite: sucht in allen für die Person offenen Lektionen – Deutsch (Umlaute/Artikel egal, exakte Treffer zuerst), Persisch (auch ohne Vokalzeichen, ي/ك egal) und Umschrift. Treffer mit Lektion, Präsensstamm; antippen = vorlesen.
  Dazu das **allgemeine Wörterbuch** `assets/woerterbuch/grund.json` (~5.800 Einträge inkl. ~1.150 Nomen-Verb-Verbindungen, deutscher Grundwortschatz A1–B2 abgedeckt; immer verfügbar, auch ohne freigeschaltete Lektion; Format wie `ws-*.json`: fa, tr, de, kat, emoji, bei Verben stamm/stammTr). Einträge, die es mit gleicher Schrift und Bedeutung schon in einer Lektion gibt, werden nicht doppelt gezeigt. Ohne Suchbegriff: nach Thema durchblättern. Ergänzen/korrigieren: JSON-Datei bearbeiten, danach **`python3 werkzeuge/woerterbuch-bauen.py`** ausführen – das baut `assets/woerterbuch/suche.json` (alle Lektionswörter + Wörterbuch in einer kompakten Datei, ~110 KB gezippt) und trägt die Version in `assets/woerterbuch.js` ein. Das gilt auch nach neuen/geänderten `ws-*.json`. Die Suchleiste steht auf der Startseite (nach dem Anmelden) und im Wortschatz-Trainer.

Eigene Seite mit dem **gesamten Wortschatz** aller Lektionen, die für die Klasse freigeschaltet sind – er wächst also automatisch mit. Spiele: Paare (Bedeutung / Aussprache), Memory, Blitzlesen, Karteikarten, Abschreiben, Wortliste. Filter: „bis Lektion X“ oder „nur Lektion X“ und nach Kategorie.

Jede Lektion hat dafür eine Datei `lektionen/ws-0X.json`, eingetragen in `index.json` unter `"wortschatz"`:

```json
{ "lektion": "03", "woerter": [
  { "fa": "پِدَر", "tr": "pedar", "de": "Vater", "emoji": "👨", "kat": "Menschen & Familie" },
  { "fa": "داشتَن", "tr": "dāschtan", "de": "haben", "kat": "Verben", "stamm": "دار", "stammTr": "dār" } ] }
```

**Regel:** Verben stehen im Wortschatz **nie konjugiert**, sondern nur als Infinitiv mit Präsensstamm (`stamm`). Kategorien: Menschen & Familie, Berufe, Gefühle & Zustände, Körper, Natur & Wetter, Essen & Trinken, Dinge, Orte, Tiere, Zahlen, Zeit, Verben, Kleine Wörter, Wendungen.

## Aufbau jeder Lektion

1. **Lernpfad** – die Stationen in `lektionen/0X-….json`
2. **Texte & Dialoge** – Paket mit `"art": "texte"` (`0X-texte.json`): kurzer Lesetext mit Richtig/Falsch- und Multiple-Choice-Fragen, zwei Dialoge zum Ordnen, weitere Lesetexte
3. **Übungen** – Trainingspaket (`0X-zusatz-1.json`)
4. **Extra: Umgangssprache** – Paket mit `"art": "umgangssprache"` (eingeklappt)

In `index.json` stehen die Pakete unter `"zusatz"` in dieser Reihenfolge. Die Übersicht der Lektion zeigt die Teile als aufklappbare Listen; geöffnet ist immer der Teil mit der nächsten offenen Station.

## Zusatzaufgaben nachreichen (für jede Lektion)

Zusätzliche Übungen kommen als **eigene JSON-Datei** – die Lektion selbst bleibt unverändert:

1. Datei anlegen, z. B. `lektionen/01-zusatz-2.json`:
   ```json
   { "id": "z2", "titel": "Trainingspaket 2", "beschreibung": "…",
     "stationen": [ { "id": "a", "titel": "…", "vorschau": "…", "karten": [ … ] } ] }
   ```
2. In `lektionen/index.json` beim Eintrag der Lektion ergänzen:
   `"zusatz": ["01-zusatz-1.json", "01-zusatz-2.json"]`
3. Hochladen – die Pakete erscheinen in der Lektion unter „Zusatzübungen“, der Fortschritt wird gespeichert und in der Konsole mit „+Z“ angezeigt.

**Umgangssprache** kommt immer in ein eigenes Paket mit `"art": "umgangssprache"` (z. B. `02-umgangssprache.json`). Es erscheint dann rot abgesetzt als „Extra: Umgangssprache“ mit dem Hinweis, dass man so nicht schreibt. Die Lektionen selbst bleiben reine Schriftsprache.

Wichtig: Jedes Paket braucht eine **eigene `id`** (z1, z2, …), und die Stations-`id`s darin nie nachträglich ändern.

### Aufbau einer Lektion

```json
{ "id": "02", "titel": "…", "titelFa": "…", "einleitung": "…",
  "stationen": [ { "id": "s01", "titel": "…", "vorschau": "مَن تو او", "karten": [ … ] } ] }
```

Die `id` einer Station nie nachträglich ändern – daran hängt der gespeicherte Fortschritt.

### Kartentypen

| Typ | Wofür | Wichtigste Felder |
|---|---|---|
| `info` | Erklärung, „Merke“-Kasten (`"stil":"merke"`) | `titel`, `text` (HTML), `beispiele:[{fa,tr,de,emoji}]` |
| `buchstaben` | Buchstaben mit allen 4 Formen | `buchstaben:[{fa,name,nameFa,laut,verbindet,hinweis,beispiel}]`, Vokalzeichen mit `"typ":"vokal"` + `traeger` |
| `paare` | Paare zuordnen | `paare:[{fa,de,tr,emoji}]`, `links`: `"de"` / `"tr"` / `"emoji"` |
| `wahl` | Multiple Choice | `fragen:[{frage,fa,emoji,optionen,richtig,erkl,optFa,fest}]` |
| `bauen` | Wort aus Buchstaben-Kacheln bauen | `woerter:[{fa,tr,de,emoji,teile:[…],extra:[…]}]` |
| `sortieren` | Kategorien zuordnen | `kategorien:[…]`, `items:[{fa,k,e}]` (`k` = Index der richtigen Kategorie) |
| `finden` | alle passenden Wörter antippen | `frage`, `woerter:[{fa,ja}]` |
| `lesen` | Karteikarten (lesen → aufdecken) | `karten:[{fa,tr,de,emoji}]` |
| `memory` | Memory-Spiel (Karten aufdecken) | `paare:[{fa,tr,de,emoji}]`, `links`: `"tr"` / `"de"` / `"emoji"` |
| `tempo` | Blitzlesen auf Zeit | `woerter:[{fa,tr,de}]`, `modus`: `"tr"` oder `"de"`, `sekunden`, `ziel` |
| `bauen` + `"zeigen": true` | Abschreiben: Wort wird gezeigt, aus Buchstaben nachbauen | wie `bauen` |
| `bauen` + `"trenner": " "` | Satzbau: Wörter in die richtige Reihenfolge bringen | `woerter:[{fa,tr,de,teile:[Wörter],extra:[…]}]` |
| `text` | Lesetext, Zeile antippen → Umschrift + Übersetzung | `zeilen:[{fa,tr,de}]` |
| `ordnen` | Sätze in die richtige Reihenfolge bringen | `items:[{fa,tr,de}]` (in richtiger Reihenfolge angeben) |

Bei `paare` und `memory` kann mit `"links": "x"` auf beiden Seiten Persisch stehen (Feld `x`, z. B. Pronomen ↔ Verbform). Bei `tempo` kann jedes Wort mit `a` eine eigene Antwort haben (`"optFa": true` für persische Antworten).

`richtig` zählt ab 0. In `bauen` müssen die `teile` genau die Buchstaben des Wortes ohne Vokalzeichen sein.

## ⚑ Problem melden (überall)
Auf jeder Seite für Teilnehmende steht unten links „⚑ Problem melden“ (aus `assets/core.js`; nicht in Konsole, Lehrer-Ansicht und auf der Leinwand mit `?leitung=1`). Arten: 🔤 sprachlich · 🛠️ technisch · ❓ unklar · 💡 Idee. Mitgeschickt werden markierter Text, Seite, sichtbare Überschrift, Name/Code (falls angemeldet) und Gerät. Gespeichert unter `meldungen/` (Regel `meldungen` in `firebase-regeln.json` – TN dürfen nur neue Meldungen anlegen). Lehrkraft: Konsole → „⚑ Meldungen (n)“ (`meldungen.html`): filtern, ✓ erledigt, Notiz, löschen und „📋 Offene für Claude kopieren“.

## Aussprache / Audio

Überall, wo 🔊 erscheint, spielt die Seite eine **fertige Aufnahme** aus `assets/audio/` – das geht in jedem Browser, auch auf iPhone und Android. Die Aufnahmen sind mit den Microsoft-Stimmen Dilara und Farid erzeugt, in sechs Varianten (Tempo und Tonhöhe verändert: W1–W3, M1–M3), damit es nach verschiedenen Menschen klingt. Dialogzeilen wechseln zwischen zwei Stimmen; im Detektiv-Fall hat jede Person ihre eigene.
- Dateiname = FNV-Hash des normalisierten Textes (ohne Vokalzeichen, Satzzeichen, ZWNJ) – gebildet in `assets/core.js` (`audioPfad`) und in `werkzeuge/audio-texte.py` (`schluessel`) auf dieselbe Weise.
- **Neue oder geänderte Texte vertonen:** `pip install edge-tts`, dann `python3 werkzeuge/audio-erzeugen.py`. Vorhandene Dateien werden übersprungen, nicht mehr gebrauchte gelöscht. (Braucht Zugriff auf `speech.platform.bing.com`.)
- **Aussprache-Hilfe nur für die Sprachausgabe** (`fuer_tts` in `werkzeuge/audio-texte.py`, der angezeigte Text bleibt gleich): stummes End-ه bekommt ein Kasra (نَوه → نَوِه, هفته → هفتِه); in teilvokalisierten Texten werden fehlende Vokale aus dem Wörterbuch ergänzt (nur eindeutige Formen). `werkzeuge/audio-signaturen.json` merkt sich, was gesprochen wurde – ändert sich die Aussprache-Hilfe, werden nur die betroffenen Dateien neu erzeugt.
- Gibt es zu einem Text keine Aufnahme, nimmt die Seite die Gerätestimme (am zuverlässigsten in Edge). Eine eigene Aufnahme kann man weiterhin mit `"audio": "pfad.mp3"` beim Eintrag angeben.

**Aussprache-Korrekturen** (nur fürs Vorlesen, die Anzeige bleibt; in `werkzeuge/audio-texte.py`, per Hörprobe von Arash gewählt): Possessiv- und andere Endungen nach stummem ه werden abgetrennt (خانه‌ام → خانه اَم, هفته‌ای → هفته ای, کتابِمان → کتاب ِمان – nur bei Nomen/Adjektiven, nicht bei Verben); کیک → „cake“ nur mit Männerstimme; پانزده/هفده ohne Vokalzeichen (`AUSSPRACHE`); Uhrzeit-Sätze „ساعت … است.“: Frauenstimme nur die Uhrzeit, Männerstimme „ساعت، … است.“. Weitere Wörter: in `AUSSPRACHE` eintragen und Audio neu erzeugen.

## Schreibweise

Persisches `ی` und `ک` (nicht arabisch `ي`/`ك`), Schrift Vazirmatn, Lektion 1 voll vokalisiert. Umschrift deutschfreundlich: ā, sch, ch, tsch, dsch, z = weiches s, zh, gh, y = j.

## Kalender & Anwesenheit (Konsole)

- **📅 Kalender:** Unterrichtstage pro Klasse eintragen (Datum, Uhrzeit, Thema, Notiz, „fällt aus“), als **Serie** anlegen (z. B. jeden Mo + Mi bis Semesterende) und als **.ics** in Outlook/Google/Apple-Kalender übernehmen.
- **✋ Anwesenheit:** Am Unterrichtstag tippen die Teilnehmenden auf der Startseite „✋ Ich bin da“. In der Konsole erscheinen sie live gelb; die Lehrkraft bestätigt (✓) oder setzt „fehlt“ / „entschuldigt“. Anwesenheitsliste mit Quote, CSV-Export und Druckansicht. Auf der Übersicht steht ein Hinweis, wenn heute Unterricht ist.
- **Startseite der Teilnehmenden:** nächste Termine, Ausfälle und die eigene Anwesenheitsquote.
- Firebase: `farsi/termine/{klasse}/{termin}` und `farsi/anwesenheit/{klasse}/{termin}/{code}`. Teilnehmende dürfen nur „gemeldet“ schreiben – bestätigen kann nur die Lehrkraft. **Nach dem Update die Regeln aus `firebase-regeln.json` in Firebase → Realtime Database → Regeln einfügen und veröffentlichen.**

## Mein Bereich (`mein.html`)

Persönliche Seite für Teilnehmende (nur mit Code), erreichbar über „👤 Mein Bereich“ auf der Startseite:
Kennzahlen (Stationen, Erfolgsquote, Lernserie, Anwesenheit), „Weiterlernen“ (zuletzt geübte bzw. nächste offene Lektion), alle Termine mit Thema und Notiz – auch vergangene mit eigenem Anwesenheitsstatus, damit man Verpasstes nachholen kann –, Aktivität der letzten 4 Wochen, Abzeichen und der Lernfortschritt je Bereich und Lektion.
`index.json` enthält dafür je Lektion die Station-IDs des Lernpfads (`haupt`) und die Zahl der Zusatz-Stationen (`zusatzAnz`); beides erzeugt `index_bauen.py`.

## Aktivitäten (`aktivitaeten.html`)
- **🎮 Gemeinsamer Spielcode (`code.html`):** TN geben nur den vierstelligen Code ein und landen automatisch in der richtigen
  Aktivität (Truhe, Geschenk, Gespräch, Chat, Quiz, Vokabelspiele, Buzzer). Auch erreichbar über „🎮 Spielcode“ auf der Startseite,
  das Feld oben in 🎲 Aktivitäten und `code.html?c=1234` (z. B. als Link/QR). Neue Codes sind über alle Aktivitäten eindeutig
  (`LIVE_TOOLS.neueRunde`), die Zuordnung steht in `LIVE_TOOLS.SPIELE` (assets/live-tools.js) – neue Aktivität dort eintragen.
  Der alte Weg (Code direkt bei der Aktivität) bleibt.

Sammelstelle für **Live-Aktivitäten** (die Lehrkraft startet eine Runde und bekommt einen Spielcode) und **zusätzliches Material** (z. B. `material/persisch-schreiben-uebungsheft.pdf`). Neue Einträge oben in `aktivitaeten.html` im Objekt `AKTIVITAETEN` ergänzen. Erreichbar über „🎲 Aktivitäten“ auf der Startseite, in „Mein Bereich“ und in der Konsole.

### Live: „Das Geheimnis von Omas Truhe“ (`live-truhe.html`, Inhalte in `assets/live-truhe-daten.js`)
Schatzsuche für Zweierteams (Person A / B), ca. 120 Minuten, Wiederholung Grundkurs ab Fortgeschritten 1. Jede Person sieht nur ihre Hälfte der Hinweise – ohne Sprechen auf Persisch geht es nicht weiter.
1. **Der Brief** – 10 Abschnitte ordnen (A hat 5, B hat 5), dann Fragen → Ziffer 7
2. **Das Fotoalbum** – B liest die Beschreibung, A findet das Foto; A beschreibt, B hakt ab → Ziffer 4
3. **Der Stadtplan** – Wegbeschreibung im Imperativ, zwei Wege mit Rollentausch → Ziffer 2
4. **Das Telefonat** – Dialog ordnen, mit verteilten Rollen lesen → Ziffer 5
5. **Das Schloss** – A stellt Ziffer 1–2 ein, B Ziffer 3–4 → Truhe öffnet sich, Omas Brief + Sprechaufgabe „Eure Erinnerungstruhe“ fürs Plenum
Leitung: `live-truhe.html?leitung=1` (nur angemeldet in der Konsole) – Teams automatisch einteilen, Live-Stand, Beamer-Ansicht, Nachrichten an alle, Lösungen. Firebase: `farsi/live/truhe/{code}` (Regeln in `firebase-regeln.json`).


**Eigene Runden (ohne Lehrkraft):** Bei allen Live-Aktivitäten gibt es für TN „👥 Eigene Runde starten“. Wer eröffnet, ist Host 👑
(Teams einteilen bzw. Lobby, Start, Beenden). Einleitungen sind nur auf Deutsch; gelesen wird ab der eigentlichen Geschichte.

### Live: „Das Geburtstagsgeschenk“ (`live-truhe.html?spiel=geschenk`, Inhalte in `assets/live-geschenk-daten.js`)
Leichte, kurze Schnitzeljagd (ca. 45 Min.) mit derselben Technik wie Omas Truhe: Saras Nachricht ordnen (6 Teile), Foto finden,
Stadtplan (2 Wege), Schloss mit 3 Ziffern (8-5-7). Einfache Sätze, vokalisiert, pro Station ein aufklappbares 📖 Wörterbuch (`lexikon`).
Weitere Schatzsuchen: neue Datei `assets/live-<id>-daten.js` mit `window.SCHATZSUCHEN.<id>` (Format wie diese), in
`live-truhe.html` als Script einbinden und in `aktivitaeten.html` mit `datei: "live-truhe.html?spiel=<id>"` eintragen.

### Werkzeuge in allen Live-Aktivitäten (`assets/live-tools.js`)
- **Lang/Kurz:** Truhe (120/60 Min., kurz ohne Telefonat, weniger Fragen, ohne Beschreiben/Rollenspiel), Geschenk (45/25 Min.),
  Gespräch über „Länge“ (kurz/mittel/lang = Antworten pro Frage).
- **👀 Bildschirme ansehen:** Lehrkraft sieht live, was A und B (bzw. jedes Gerät im Gespräch: „📱 Geräte ansehen“) gerade sehen.
- **✋ Hilfe rufen**, **⏱ Timer für alle**, **📢 Nachricht**, **🔄 Alle Geräte neu laden** (gegen alte Versionen auf Tablets),
  ⚪ Offline-Anzeige, Warnbalken bei Verbindungsverlust.
- **Truhe:** ⏭ Station freigeben (wenn ein Team feststeckt), Teams/Rollen auch während des Spiels ändern, Dreierteam bei ungerader Zahl,
  Startprüfung (jedes Team braucht A und B), 📖 Wörterbuch an jeder Station.
- **Gespräch:** ⏸ Pause während des Spiels, Doppelklick-Schutz, ✓-Knopf auf der Leinwand, Ja/Nein/Vielleicht nur auf Persisch mit Emoji.

### Live: Gesprächs-Simulation (`live-gespraech.html`)
Reihum-Gespräch für 2–8 Personen mit verzweigter Geschichte. Wer dran ist, übersetzt einen deutschen Satz ins Persische,
die anderen reagieren (Ja / Nein mit Alternative / Vielleicht oder Auswahl), die Mehrheit bestimmt den Verlauf.
Zwischen den Gesprächen erzählen kurze Episoden, was passiert; am Ende gibt es das Protokoll (drucken / als PDF / kopieren).
- **Stufen** (für alle oder pro Person): 1 = vier persische Sätze zur Auswahl, 2 = Satz aus Wort-Kacheln bauen,
  3 = frei sprechen, die Lehrkraft bestätigt (✓ / Lösung zeigen / weiter ohne Punkte). In Stufe 3 gibt es „Hilfe“ (Auswahl, weniger Punkte).
- **Lobby:** Reihenfolge, persische Namen (werden beim TN gespeichert, auch in der Konsole über den Knopf **فا**),
  Stufe pro Person, Pause, „Antworten pro Frage höchstens“ (steuert die Dauer), Vokalisierung an/aus.
- **Szenarien** (`assets/gespraeche/*.js`, Liste in `assets/gespraeche/index.js`): Was essen wir heute? (≈30 Min.),
  Unsere WG (≈35), Wie hast du Arbeit gefunden? (≈45), Wo machen wir Urlaub? (≈45), Wir planen einen Tag (≈60),
  Wir bekommen Besuch! (≈60), Wenn das Wetter mitspielt … (≈40, Bedingungssätze). Alle Persisch-Texte sind vokalisiert.
- **Neues Szenario:** Format wie `tag-planen.js` (Kommentar oben), prüfen mit
  `node farsi-werkzeuge/gespraech_pruefen.js <id>` (Struktur, verbotene Wörter, ZWNJ, Länge), dann in `index.js` eintragen.
- **Ohne Lehrkraft:** TN klicken in 🎲 Aktivitäten auf „👥 Eigene Runde starten“, wählen ein Szenario und sind Host 👑
  (Lobby, Start, Beenden). Weitere TN können per 👑 Co-Host werden. In Stufe 3 prüfen Host/Co-Hosts die freien Antworten
  (nie die eigene); gibt es keinen anderen Co-Host, dürfen alle anderen prüfen.
- **Co-Host in Lehrkraft-Runden:** 👑 in der Lobby – die Person prüft Stufe 3, darf überspringen und „Dran ist“ ändern.
- **Szenario mit Grammatik-Fokus:** „Wenn das Wetter mitspielt …“ (Lektion 22, reale Bedingungen, ≈40 Min.).
- Firebase: `live/gespraech/{code}`; Regeln aus `firebase-regeln.json` (TN dürfen eigene Runden anlegen, wenn ihr Code existiert).

### Live: Quiz (`live-quiz.html`)
Kahoot-artiges Quiz für die ganze Gruppe. Lehrkraft: „▶ Leitung starten“ → Kurz- oder Langfassung, Zeit pro Frage
(20/30/45 Sek. oder ohne), Spielcode + QR-Code auf der Leinwand. TN öffnen `live-quiz.html` (oder scannen den QR-Code)
und geben nur **Spielcode + Vornamen** ein – kein Zugangscode nötig (gut für die erste Sitzung).
- Fragetypen: Auswahl, wahr/falsch, „Tippe auf …“ (Satzglied antippen), Umfrage (ohne richtige Antwort, für Reflexion).
- Punkte: richtig = 500–1000 je nach Schnelligkeit (ohne Zeit: 1000). Auflösung automatisch, wenn alle geantwortet haben
  oder die Zeit um ist; sonst „⏩ Auflösen“. Leertaste = weiter. Nach jeder Frage Erklärung + Kasten „Und im Persischen?“.
- 📊 Zwischenstand jederzeit, am Ende Podest, Rangliste und **Auswertung pro Frage** (% richtig, drucken).
- „⚙️ Steuerung“ zeigt, wer schon geantwortet hat, und „Alle Geräte neu laden“. Allein üben: `live-quiz.html?solo=1`.
- Quiz „Sprache verstehen“ (`assets/quiz/sprache-verstehen.js`): Satzglieder, Präpositionen, Wechselpräpositionen,
  Partizip/Aktiv/Passiv, erster Blick aufs Persische (33 Fragen, Kurzfassung 19 = `kurz:true`).
  Weitere Quizze: neue Datei nach diesem Muster, im `<script>`-Kopf von `live-quiz.html` einbinden, Aufruf mit `?quiz=<id>`.
- Firebase: `live/quiz/{code}` (keine Regeländerung nötig).

### Live: Blitz-Übersetzung mit Buzzer (`live-buzzer.html`)
Nur mit Lehrkraft (Moderation). Ein Satz erscheint (Leinwand/Bildschirm teilen und auf den Handys), TN drücken den
**Buzzer** auf dem Handy (Reihenfolge nach Server-Zeit, mit +x s Abstand). Die erste Person ist automatisch 🎤 dran und
übersetzt **mündlich**; Bewertung: ✅ richtig +2, 🤏 fast +1, ❌ falsch −1 (oder 0) → nächste Person in der Reihe.
🎲 zufällig aufrufen, 💡 Lösung zeigen (mit „auch richtig“-Varianten, Satztyp und Regel), Buzzer sperren.
Tasten: R richtig · H fast · F falsch · L Lösung · Z zufällig · Leertaste weiter. „👁 Lösung spicken“ nur aufklappen,
wenn der Bildschirm nicht geteilt wird (oder „🖥️ Leinwand“ blendet es aus).
- Einstellungen: Richtung (DE → FA, FA → DE, abwechselnd), Satztypen, Anzahl (10/15/20/alle, gleichmäßig über die Typen), gemischt oder nach Typ, Minuspunkte an/aus.
- Satz-Set `assets/buzzer/wenn-real.js` (Lektion 22, 36 Sätze): agar + Präsens (10), + Konjunktiv (12, mit Präteritum als
  Alternative), + Präteritum (9, Zukunftsbedeutung), selbst wenn / sonst (5). Weitere Sets nach diesem Muster, Aufruf `?set=<id>`.
- TN brauchen nur Spielcode + Vornamen. Firebase: `live/buzzer/{code}` (keine Regeländerung nötig).

### Live: Vokabelspiele (`live-vokabel.html`)
Zwei Spiele mit dem Wortschatz (`ws-*.json`) aus **frei wählbaren Lektionen aller Bereiche** (Häkchen pro Lektion,
„alle/keine“ pro Bereich; Link mit Vorauswahl: `live-vokabel.html?leitung=1&leks=04,05`).
- **🎯 Wort-Duell** (`?spiel=duell`): Wer dran ist, wählt aus 5 Handkarten ein Wort und wirft es; die anderen tippen die
  Übersetzung unter 3/4/6 Möglichkeiten (Ablenker oft aus demselben Thema). Richtung wechselt jede Runde
  (Deutsch → Persisch, Persisch → Deutsch). +1 pro richtige Antwort. Aufgelöst wird, wenn alle geantwortet haben (oder „⏩ jetzt auflösen“).
- **🃏 Karte in die Mitte** (`?spiel=karte`): Reihum legt eine Person eine von 3 Themenkarten (Kategorie aus dem Wortschatz,
  z. B. Menschen & Familie, Essen & Trinken, Orte, Berufe …). Alle werfen gleichzeitig passende Wörter aus ihren 8 Handkarten:
  richtig +1, falsch −1. Runde endet, wenn alle „nichts mehr“ gemeldet haben oder nichts Passendes mehr da ist; dann wird gezeigt,
  was noch gepasst hätte, und die Hände werden aufgefüllt. Geprüft wird über das Feld `kat` im Wortschatz.
- **🔤 Buchstaben-Karte** (`?spiel=buchstabe`, Alphabetisierung L1): wie „Karte in die Mitte“, aber in der Mitte liegt ein
  **Buchstabe** (groß, mit Name und Laut). Passend sind Wörter, in denen er vorkommt – oder (Regel „Wortanfang“) die mit ihm
  beginnen. Buchstaben **einzeln wählbar** (1× tippen = gelernt, 2× = ★ neu/Fokus, 3× = aus; „bis n ✓“ markiert alle bis Station n;
  die Auswahl wird im Browser gespeichert). Es kommen nur Wörter (max. 8 Buchstaben, ein Wort) vor, die ganz aus gelernten
  Buchstaben bestehen – aus L1, allen Lektionen und dem Wörterbuch (`suche.json`); in die Mitte kommen nur die ★-Buchstaben
  (ohne ★: alle gelernten). Schon mit ا ب د م ر gibt es ~50 Wörter. آ zählt als ا.
  Für echte Leseübung: Stufe „schwer“ (ohne Bedeutung) oder „ohne Hilfe“ (nur Schrift, keine Umschrift).
- **✍️ Schreib-Quiz in Teams** (`?spiel=schreib`): Jedes Team (= Tisch) sieht ein deutsches Wort (+ Umschrift in Stufe „leicht“)
  und wählt unter 4 Schreibweisen die richtige. Falschschreibungen werden automatisch aus ähnlichen Buchstaben (ب/پ/ت/ث, س/ش/ص,
  ر/ز, …), vertauschten, fehlenden oder zusätzlichen Buchstaben gebaut – nur mit gelernten Buchstaben. Wer zuerst tippt, antwortet
  fürs Team; danach sehen alle die Lösung. 8/10/15/20 Wörter pro Team, Team-Wertung live und am Ende. Buchstabenwahl wie bei der Buchstaben-Karte (★-Buchstaben kommen zuerst dran).
- **Stufen:** leicht / schwer (Umschrift bzw. deutsche Bedeutung auf den Handkarten) / **ohne Hilfe**:
  keine Umschrift, keine Bilder, keine deutsche Bedeutung. Im Duell wird Persisch → Deutsch **frei getippt**
  (tolerant: Artikel, Groß/klein, ae/ä, 1 Tippfehler, „Lehrer/in“ = „Lehrerin“); Deutsch → Persisch bleibt Auswahl ohne Umschrift.
  Bei „Karte in die Mitte“ steht die Themenkarte dann nur auf Persisch.
- **Lehrkraft:** Tische zu 2/3/4/6 Personen werden beim Start gebildet, Nachzügler kommen an den kleinsten Tisch.
  Übersicht aller Tische, 👀 Bildschirme eines Tisches ansehen, Timer, Nachricht, alle neu laden. Am Ende Rangliste und
  „Diese Wörter waren schwierig“ (für jede Person: „… solltest du noch einmal üben“).
- **🔤 Buchstaben & Laute** (aufklappbar unter dem Spiel): alle Buchstaben mit Formen (allein/Anfang/Mitte/Ende), Name, Laut,
  Nicht-Verbinder ocker, Vokalzeichen; antippen = Name hören. Erscheint bei der Buchstaben-Karte (noch nicht gelernte blass) und
  bei Wort-Duell/Karte, wenn Lektionen 1–5 dabei sind; in der Lobby an/aus, bei Stufe „ohne Hilfe“ aus.
- **📊 Statistik (Lehrkraft):** während des Spiels einblendbar, am Ende automatisch: pro Person richtig/falsch/übersehen + Quote,
  pro Buchstabe bzw. Themenkarte (schwierigste zuerst), falsch geworfene Wörter, Duell: Quote je Richtung; druckbar.
  **Frühere Runden** (auch eigene Runden der TN ohne Lehrkraft) stehen auf der Einrichten-Seite der Leitung → „ansehen“.
- **Eigene Runde:** „👥 Eigene Runde starten“ (mit Zugangscode, ein Tisch für alle). Mitspielen geht auch ohne Zugangscode (Code + Vorname).
- Firebase: `live/vokabel/{code}` (keine Regeländerung nötig).

### ✍️ Schreibwerkstatt (`schreibwerkstatt.html`)
Eigener Bereich (Startseite → ✍️ Schreibwerkstatt; Lehrkraft: Konsole → ✍️ Schreibwerkstatt bzw. `?leitung=1`).
- **TN:** Aufgabe wählen → Auftrag (Persisch + Deutsch), Checkliste, Satzanfänge und Wörter zum Einfügen, persische Bildschirmtastatur (mit Halbabstand), Beispieltext zum Aufklappen. Der Text wird automatisch gespeichert (Firebase + Gerät).
- **🔍 Text prüfen (ohne KI, `assets/schreiben/werkzeuge.js`):** arabisches ي/ك, Halbabstand bei می‌ und ‌ها, persische Satzzeichen, Leerzeichen, Wortanzahl, Satzende, Wörter, die das Wörterbuch nicht kennt (mit Vorschlägen). Vieles mit „✓ automatisch korrigieren“.
- **Abgeben → Lehrkraft korrigiert:** Text direkt verbessern (Vorschau wie bei den TN), „👍 Das ist gut“, „🎯 Darauf achten“ mit Fehler-Bausteinen (Ezāfe, Verbendung, را …), speichern, **freigeben**. Erst dann sehen die TN die Korrektur (rot/grün) und schreiben den Text als neue Version selbst neu (leerer Editor, Korrektur bleibt sichtbar; „🔍 Text prüfen“ vergleicht mit der Korrektur).
- **Neue Aufgabe:** Eintrag in `assets/schreiben/aufgaben.json` (id nie ändern).
- **Firebase:** braucht die Regel `schreiben` aus `firebase-regeln.json` (einmal in der Firebase-Konsole veröffentlichen). Daten: `schreiben/{tn-code}/{aufgabe}/tn` (TN: Versionen, Status) und `/lk/{version}` (Lehrkraft: Korrektur, Freigabe).
- **🤖 KI-Entwurf:** Knopf ist vorbereitet; sobald ein Weg eingerichtet ist (eigener API-Schlüssel + kleiner Vermittlungsdienst, oder geplante Claude-Aufgabe), füllt er „Korrigierter Text“ und die Kommentare vor.

### Klassen-Netz (`klassen-netz.html`)
Kleines soziales Netzwerk auf Persisch (nach dem Vorbild des Klassen-Netzes der Plöner Liga). TN: Raum-Code + Vorname → Beitrag posten (Foto + persische Sätze; Typen: Wochenende als Foto-Story, Lieblingsdinge, Essen, Zimmer/Stadt, Kinderfoto raten, Rate mal) mit Satzanfängen, Bildschirmtastatur und Wörterbuch (Antippen fügt das Wort ein). Leitung (`?leitung=1`): Eingang prüfen, Sätze korrigieren, Kommentar, freigeben/ablehnen; TN sehen ihre Korrektur als Diff unter „Meine“; Beamer-Modus. Reaktionen/Kommentare nur fest. Firebase: `farsi/netz/{RAUM}` – braucht den Regel-Abschnitt `netz` aus `firebase-regeln.json`.

### Online-Test (`online-test.html`)
Einzeltest mit Test-Code (Konsole → 📝 Online-Test). Aufgaben in `assets/test/*.json` (Liste: `assets/test/index.json`; aktuell `persisch1-v2.json` mit Präteritum-Zuordnung und Lückentext – alte Tests werden weiter mit ihrer eigenen Version ausgewertet; Typen: Auswahl, `bauen`, `paare` (Subjekt ↔ Verbform, Punkt je Paar), `luecke` (Punkt je Lücke), `schreiben`) (Persisch I, L1–L6: Schrift, Hören, Wortschatz, Grammatik, Satzbau, Lesen, Schreiben; 52 automatisch bewertete Punkte + 5 Punkte Schreiben von Hand).
- Ablauf: Test anlegen (Dauer, „Ergebnis zeigen“) → TN melden sich mit Code + Vorname an → „▶ Test freigeben“ → jede/r startet selbst; die Uhr läuft ab „Test beginnen“ und gibt bei 0 automatisch ab. Antworten werden sofort gespeichert (Neuladen ist sicher). Hören: max. 3× pro Aufnahme.
- Leitung: Live-Tabelle (Status, Restzeit, Teil, beantwortet, +5 Min., Abgabe erzwingen) und Bericht (Durchschnitt/Median, Themen, Übersicht pro Person, Aufgabenanalyse mit häufigstem Fehler, Einzelberichte mit allen Antworten, Schreibteil bewerten, Drucken/PDF, CSV).
- **Testarchiv** auf der Startseite (`online-test.html?leitung=1`): alle Tests mit Datum, Bezeichnung, Ø und Spanne, Link zum Bericht (`&ansicht=bericht`) und CSV aller Ergebnisse.
- Antwortreihenfolge ist pro Person gemischt. Vorschau: `online-test.html?probe=1`. Firebase: `live/test/{code}`.

### Live-Unterricht (`live-unterricht.html`)
Zentrale Stelle für den Unterricht mit Lektionen (Konsole → 🎓 Live-Unterricht). Lektion wählen → Plan wählen → Runde anlegen; TN treten mit Spielcode + Vorname bei (auch über `code.html`).
- **Pläne:** ausgearbeitete Pläne in `assets/unterricht/*.json` (Liste in `assets/unterricht/index.json`), sonst ein **automatischer 90-Minuten-Plan** aus den Stationen: Lehrtafel = info/text-Karten, Aufgaben = Übungskarten, Texte ab 5 Zeilen zusätzlich als „Vorlesen & ordnen“, Erklärkarten mit Fragen als Partnergespräch. Persisch I beginnt mit 10 Min. Wiederholung der vorigen Lektion, Fortgeschrittene/Konversation ohne.
- **Block-Format:** `{id, icon, titel, minuten, tafel:[{ref:"lek/station/idx"} | Karte], aufgaben:[{ref} | {typ:"interview", vorlage} | {typ:"puzzle", quelle, gruppen} | {typ:"sprechen", saetze} | {typ:"partner", fragen, bericht}]}`.
- **Leitung:** Zeitleiste (Soll/Ist, geplantes Ende, ± Minuten je Block), Lehrtafel blättern (optional auch auf den Handys), Aufgaben 📲 freigeben / ⏹ beenden mit Fortschritt, 🖥️ Leinwand-Modus.
- **Interview:** Jede/r bekommt eine eigene Familienkarte (Antworten), fragt die Partnerin / den Partner und tippt die gehörten Antworten an → ✔ prüfen vergleicht mit der Karte des Gegenübers.
- **Vorlesen & ordnen:** Der Text wird in Abschnitte geteilt und verteilt; alle lesen laut, die Gruppe einigt sich auf die Reihenfolge, die Lehrkraft tippt sie auf der Leinwand an → auflösen.
- **Teams (2 oder 3):** Punktetafel mit ±-Knöpfen; Übungen zählen als Ø des Teams (nur 1. Versuch, max. 10 je Übung).
- **Stadtplan-Spiel (`typ: "weg"`):** Pro Team ist eine Person Guide, sieht das Ziel und beschreibt den Weg; die anderen tippen an. Guide wechselt jede Runde.
- **Rollenspiel mit Geheimauftrag (`typ: "rolle"`):** Rollen + je 2 Geheimaufträge; das Publikum hakt Gehörtes an, Punkte für beide Seiten.
- **📱 Einsicht:** Live-Ansicht jedes TN-Handys (nur lesen) und 👁-Vorschau jeder Aufgabe als Handy – auch ohne TN (`?spiegel=1&probe=Block.Aufgabe&lek=…&plan=…`).
- **Dialog rekonstruieren (`typ: "dialog"`):** Gruppen zu 2–3 (ohne Teams = Paare, bei ungerader Zahl ein Dreier); jede/r sieht nur einen Teil der Sätze, wer den nächsten Satz hat, tippt ihn an (falsche Tipps = Fehlversuche), danach mit verteilten Rollen vorspielen und weiter zum nächsten Dialog. Dialoge direkt im Plan oder `{quelle: "lek/station/idx"}` aus einem Lektionsdialog („Name: Satz“).
- **Vorlesen & entscheiden (`typ: "vorlesen"`):** Reihum liest eine Person einen Text vor (sieht nur den Text), alle anderen wählen die passende Option; Auflösung zeigt Text mit Übersetzung, Teampunkte für richtige Wahl und für gutes Vorlesen.
- **Quiz für alle (`typ: "quiz"`, wie Kahoot):** Frage auf der Leinwand, Antwort (Farbe + Symbol) auf dem Handy, Countdown, schnell + richtig = bis 1000 Punkte, löst automatisch auf, Zwischenstand und Endstand.
- Ausgearbeitete Pläne: 03 (L4 haben), 04 (L5 mögen + mein/dein), 05 (L6 Präteritum), 06 (L7: Dialoge rekonstruieren + mein/dein & را), 07-08 (L8+L9: Grammatik-Training Plural & Präsens), f101, f102 (Wohnen: Vorlesen & entscheiden), k07 (Reise: Konflikt-Rollenspiele), k03 (Wohnen & Nachbarn), k05 (Teamduell). Der automatische Plan ist nur noch ein versteckter Rohentwurf.
- Firebase: `live/unterricht/{code}` (gleiche Regeln wie die anderen Live-Spiele).

### Live: Scharade · Erklären · Malen (`live-scharade.html`)
Teamspiel wie Activity, Begriffe in `assets/scharade/berufe.json` (Berufe & Berufswelt, je zwei verbotene Wörter). 2–4 Teams; wer dran ist, sieht die Begriffe auf dem eigenen Handy, würfelt die Art (🎭 Pantomime · 🗣️ auf Persisch erklären mit Tabu-Wörtern · ✏️ malen) und startet den Timer (45–120 s). ✓ erraten = 1 Punkt fürs Team, ⏭ weiter. Leinwand: Punkte, Timer, wer dran ist (ohne Begriff). Neues Thema = neue JSON-Datei nach demselben Muster.

### Live: Vorstellungsgespräch-Speeddating (`live-bewerbung.html`)
Konversationskurs, Lektion „Arbeit, Studium & Vorstellungsgespräch“. Inhalte in `assets/bewerbung/daten.json` (Firmen, Profile, Fragen, Redemittel, Wortschatz). Ablauf: Lehrkraft legt die Runde an → TN mit Code + Vornamen → **Vorbereitung** an einem Tisch (🧠 Wortschatz, 🗣️ „Wer sagt das?“, 🧩 Sätze bauen, ✅ Checkliste für beide Rollen; Tisch-Übersicht zeigt, wer fertig ist) → sind alle fertig (oder „⏩ Rollen jetzt verteilen“), verteilt das Spiel automatisch 50 % 👔 Arbeitgeber/innen (Firma) und 50 % 🙋 Bewerber/innen (Profil) → **Speeddating**: Arbeitgeber/innen bleiben sitzen, Bewerber/innen rücken weiter, Timer pro Runde, ⭐-Bewertung beidseitig; die nächste Runde startet, wenn alle bewertet haben → **Ergebnis**: Wer bekommt den Job, 💼 Match bei gegenseitiger Bestnote.

### Live: Tischspiel „sein“ (`live-sein.html`)
Wiederholung von Lektion 1 und „sein“ an Tischen. Jeder Tisch hat seinen eigenen Kartenstapel; alle am Tisch sehen dieselbe Karte und antworten auf dem eigenen Gerät. Wenn alle geantwortet haben: Auflösung, +1 Punkt pro richtiger Antwort, die Person mit 📢 liest den Satz laut vor (die anderen: 👍 = +1), dann ist die nächste dran. Kartenarten (`assets/sein/karten.json`, gebaut mit `werkzeuge/sein-karten.py` aus ws-01/ws-02): 🟰 Satz mit هَستَم … · ✗ verneint mit نیستَم … · ✂️ Kurzformen (خوبَم) · 🔎 Person an der Endung erkennen (Satz ohne Pronomen) · 🔤 Wort aus Lektion 1 lesen. Mit/ohne Hilfe (Umschrift + Deutsch), mit/ohne Vokalzeichen. Leitung: Tische 1–6, automatisch verteilen, Ergebnis nach Tisch. Auch als eigene Runde (👑) oder allein.

### Lese-Prüfung (`lese-pruefung.html`)
Mündliche Prüfung der Lesefähigkeit für die Alphabetisierung, mit Moderation über die Leinwand: Ein Wort erscheint groß, die Person liest vor; dann Auflösung (Umschrift, deutsche Bedeutung, 🔊) und Bewertung ✓ / ½ / ✗ (Tasten Leertaste, 1, 2, 3, H, ←/→). Namen eingeben → jede Person bekommt eigene Wörter. Quellen: Wörter aus Lektion 1 und den ersten Lektionen, Pronomen, „sein“ und „haben“ im Präsens (`assets/lesen/grammatik.json`, ca. ein Drittel der Wörter), optional Wörterbuch. Buchstaben wie im Vokabelspiel wählbar (gleiche Auswahl, ★ = neu). Ergebnis mit „noch üben“ zum Drucken; frühere Prüfungen bleiben auf dem Gerät gespeichert.

### Selbstlernen: Detektiv-Fall „Wo ist Pashmak?“ (`live-detektiv.html`)
Selbstlern-Lektion für 1–4 Personen (Niveau: Beginn Fortgeschritten, ohne Bedingungssätze). Nedas Katze Pashmak ist verschwunden. Die TN befragen fünf Personen im Haus (Neda, Kaveh, Shirin, Herr Rahimi, Bahar), notieren Hinweise im gemeinsamen Notizbuch und klagen am Ende an: **Wer? Was? Wann? Wo?**
- **Start:** TN öffnen den Fall selbst (Aktivitäten → „🕵️ Fall öffnen / weiterspielen“), wählen *mit Hilfe* (deutsche Übersetzungen auf Knopfdruck) oder *ohne Hilfe* (nur Persisch; Wortliste und Wörterbuch bleiben) und bekommen einen Spielcode. Die anderen geben ihn ein (auch über `code.html`).
- **Zwei Spielweisen:** *getrennt* (Standard – jede/r sieht nur die eigenen Gespräche; Ergebnisse gehen als persische Notiz ins Notizbuch, die man vorher aus Wörtern ordnet; dazu 💬 Team-Chat mit persischen Schnellsätzen) oder *zusammen* (alle lesen alles mit).
- **Anleitung:** Vor dem Start (Lobby und einmal nach dem Start) erklärt „Bevor wir beginnen …“ das Spiel auf Persisch (vorgelesen) und Deutsch, dazu kurze Bedienhinweise.
- **🎧 Erst hören (Standard):** Antworten und Bitten werden vorgelesen; der Text erscheint erst mit „📄 Text einblenden“. Die Verständnisfragen beim Notieren werden so zu Hörverstehen. Alternativ „📖 gleich lesen“.
- **Erst helfen, dann fragen:** Jede Person hat zuerst eine Bitte mit eigener Aufgabenart – Neda: Suchplakat (Lückentext), Kaveh: Sprachnachricht mit Uhrzeiten (Hören; „📄 Text“ als Notlösung), Shirin: Einkaufsliste (Wort ↔ Bild), Herr Rahimi: Dialog ordnen, Bahar: zwei Sätze bauen. Daten: `personen[].bitte` in `assets/detektiv/pashmak.js`.
- **Audio:** Alle Texte des Falls haben Aufnahmen (siehe „Aussprache / Audio“), jede Person mit eigener Stimme.
- **Aufgaben teilen:** Die fünf Personen werden beim Start reihum verteilt (3 TN → 2/2/1). Jede/r fragt die eigenen Personen, bei den anderen kann man mitlesen; „🔄 übernehmen“ und „🔀 neu verteilen“, falls jemand fehlt.
- **Zusammenarbeit:** Manche Fragen sind gesperrt, bis ein passender Hinweis im Notizbuch steht – oft aus dem Gespräch einer anderen Person.
- **Notieren:** Steckt in einer Antwort ein Hinweis, erscheint „📝 Notieren“. Vorher kommt eine kurze Verständnisfrage (Deutsch); erst bei richtiger Antwort landet der Hinweis im Notizbuch.
- **Wörterbuch:** Jedes persische Wort ist antippbar und wird – auch mit Endungen wie می‌…‌َم, ‌ها, ‌ش – in der Grundform nachgeschlagen (`assets/detektiv/engine.js`, `nachschlagen`). Dazu pro Person eine Wortliste und der Reiter 🔎 Wörterbuch.
- **Speichern:** Alles liegt in Firebase unter `live/detektiv/{code}` und wird sofort gespeichert. Auf der Startseite der Aktivität erscheinen „Deine letzten Fälle“ zum Weiterspielen.
- **Ende:** Lösung, Nachricht von Neda (Persisch) und ein Abschlussbericht: drei Sätze aus Wörtern bauen, auf die Spieler verteilt. Druckbar.
- **Lehrkraft:** `live-detektiv.html?leitung=1` (in der Konsole angemeldet) zeigt alle Fälle mit Fortschritt (Hinweise, Fragen, Lösungsversuche, Fehler beim Notieren) und öffnet jeden Fall zum Mitlesen.
- **Neuer Fall:** Datei nach dem Muster von `assets/detektiv/pashmak.js` anlegen (Personen mit Fragen/Antworten, `hinweis`, `braucht`, Hinweise mit Verständnisfrage, Anklage, Ende, Bericht) und in `live-detektiv.html` einbinden.

### Live: Wortsalat-Chat (`live-chat.html`)
Gruppenchat im WhatsApp-Stil für 2–8 Personen (oder allein). Wer dran ist, bekommt ca. 28 persische Wort-Kacheln
(alle Wörter der möglichen Nachrichten + Ablenkungswörter) und baut daraus eine Nachricht. Oben stehen die Möglichkeiten
(❓ Frage, 💡 Vorschlag, 👍 Zusage, 👎 Absage, ℹ️ Info). Je nach gesendeter Nachricht geht der Chat anders weiter.
- **Automatische Korrektur:** genau richtig → gesendet (10 / 6 / 3 Punkte je nach Versuch); gleiche Wörter, falsche
  Reihenfolge → „nur die Reihenfolge noch nicht“; ein bis zwei Wörter daneben → „Fast!“; sonst „passt hier nicht“.
  Manche Nachrichten erlauben mehrere Wortstellungen (`alt`). 💡 Tipp: 1. Bedeutungen zeigen, 2. nächstes Wort setzen.
- **Stufen:** leicht (Ideen mit deutscher Bedeutung) / schwer (nur die Absicht, z. B. „❓ Frage“). Vokale an/aus.
- **Lehrkraft:** 🖥️ Leinwand, 📱 Geräte ansehen, „Dran ist“ ändern, ⏸ Pause, ⏭ Zug überspringen (das Spiel schreibt),
  Timer, Nachricht, alle neu laden. Am Ende: 🔁 noch ein Chat (Punkte bleiben, andere Person beginnt), drucken, kopieren.
- **Ohne Lehrkraft:** „👥 Eigene Runde starten“ (Host 👑) oder **„🎧 Allein üben“** (`?solo=1`, ohne Firebase):
  drei Chat-Freunde (Nima, Sara, Kian) antworten automatisch und zufällig.
- **Szenarien:** `assets/chats/*.js`, Liste in `assets/chats/index.js`. Beispiel: „Was machen wir am Samstag?“
  (Kino / Park / Kochen, 5–9 Nachrichten pro Chat). Format: `knoten` mit `aufgabe`, `optionen` (`art`, `fa`, `alt`, `de`,
  `um` = Umgangssprache, `weiter`) und `extra` (Ablenkungswörter).
- Firebase: `live/chat/{code}` (keine Regeländerung nötig).


## 🎵 Lied-Werkstatt (lied.html)

Infrastruktur für Lieder im Unterricht – jedes Lied wird von der Lehrkraft selbst eingetragen.

- **Leitung:** `lied.html?leitung=1` → „Neues Lied“ → Titel, Interpret:in, YouTube-Link; drei Textfelder Original · Hochpersisch · Deutsch (Zeile = Zeile, Leerzeile = neue Strophe, optional `[m:ss]` am Zeilenanfang im Original); Vokabeln je Zeile `umgangssprachlich = hochpersisch = deutsch` oder `persisch = deutsch`. Zeilenzahl wird geprüft.
- **TN:** `lied.html?code=XXXX` – Video (YouTube, ohne Cookies) + Mitlesen (Spalten ein-/ausblendbar, mit Zeitmarken: Zeile antippen springt, aktuelle Zeile leuchtet), 🧩 Streifen ordnen (je Strophe, nie in Lösungsreihenfolge gemischt), 🔤 Vokabelpaare, ✍️ Lücken.
- **Daten:** `live/lied/{code}/info` = `{titel, kuenstler, yt, zeilen:[{t,o,h,d}|{leer}], vok:[{u,h,d}]}`.
- Liedtexte nur für die eigene Gruppe verwenden, Link nicht öffentlich teilen.

## 🌙 Winter-Challenge Persisch I (winter.html)

Türchen-Kalender vom 18.12.2026 bis 06.01.2027 zur Wiederholung von Lektion 1–11 (Persisch I), individuell mit Rangliste.

- **Leitung:** `winter.html?leitung=1` (Konsole-Anmeldung) → Gruppe freischalten → Code, Link, QR, Einladungstext; Rangliste und Matrix „wer hat welchen Tag gemacht“ (Zelle antippen = Details je Aufgabe). Vorschau mit allen Türchen: `winter.html?probe=1` (speichert nichts).
- **TN:** Code + Vorname. Ein Türchen öffnet sich an seinem Datum (lokales Datum des Geräts), frühere bleiben offen.
- **Jeden Tag 3 Aufgaben:** 📚 Wortschatz (nur Persisch), 🧩 Grammatik & Satzbau (nur Persisch), 🔁 Übersetzen (Deutsch ↔ Persisch). Formate: Paare finden, Sortieren in Kisten, Reihenfolge (bei Buchstaben: Wort bauen), Satz aus Kacheln. Pro Schritt 10 Punkte (1 Fehler 6, mehr 3, Lösung gezeigt 2).
- **Zeitbonus:** am Tag des Türchens ×2, am Tag danach ×1, dann ×½, später ×¼. Gewertet wird der erste Durchgang; danach ist Üben ohne Punkte möglich.
- **Satzbau:** Subjekt ↔ Zeitangabe und Sätze ohne Pronomen werden als richtig gewertet (Marker `P:`/`S:`/`Z:` im Generator). Kacheln und Paare werden pro Person anders gemischt, nie in Lösungsreihenfolge.
- **Inhalte:** `python3 werkzeuge/winter-bauen.py` → `assets/winter/winter-2026.json` (prüft gesperrte Wörter, keine Bedingungssätze, eindeutige Paare). Danach Audio wie üblich (`audio-texte.py` sammelt `assets/winter/`).
- **Daten:** `live/winter/{code}` – `info`, `spieler/{pid}/d/{tag}/{ws|gr|ue}` = `{p, max, datum, ts}`.

## ❄️ Ferien-Challenge (ferien.html)

Selbst organisierte Ferienumgebung für eine Gruppe. Konsole → „❄️ Ferien-Challenge“ (`?leitung=1`): Gruppe freischalten → Code (legt automatisch eine große Wiederholung mit Abgabe am letzten Ferientag an). TN: Code + Vorname. Inhalte: `assets/ferien/winter-2026.json`, gebaut mit `python3 werkzeuge/ferien-bauen.py` (20 Tage, danach Audio erzeugen).
- **Pro Tag:** Wort des Tages (eigener Satz wird erkannt), Schritt der Wiederholung (Fortschritt aus `live/wiederholung/{whCode}`), Team-Challenge (`runde`: Antworten der anderen erst nach der eigenen sichtbar + Warteliste · `sammeln`: Ziel N, keine Doppelten, optional Plural/Infinitiv · `kette`: nicht zweimal hintereinander · `wortkette`: Anfangsbuchstabe wird geprüft), optional Spiel mit Moderation (reihum nach Beitritt, „Ich übernehme“; Moderationskarte mit Material; ✅ durch Moderation oder Autor/in der beantworteten Nachricht), Gruppenchat.
- **Ferienblog:** Foto (im Browser auf max. 1000 px / ~330 KB JPEG verkleinert) + persischer Text, ❤️, Kommentare. Fotos sieht die Gruppe erst nach Freigabe (Leitung oder Moderationsansicht), außer „Fotos sofort sichtbar“ ist an.
- **Leitung:** Freigabe-Liste, Matrix Person × Tag (erledigte Tagesaufgaben), 🔥 Tage aktiv, ✅, persische Wörter, Blogbeiträge, Wiederholungs-Schritte; „👀 Gruppe ansehen & moderieren“ (`?code=…&lk=1`, alle Tage offen, löschen, als Lehrkraft schreiben).
- **Daten:** `live/ferien/{code}`: `info` (gruppe, whCode, fotosFrei), `spieler/{pid}`, `teams/d/{tag}/{team|spiel|chat}/{id}`, `teams/blog`, `teams/bild/{id}` (Foto getrennt, wird einzeln geladen), `teams/like`, `teams/komm`, `teams/mod/{tag}`. Regeln `live/$spiel` genügen. `code.html` lädt bei großen Runden nur `phase`/`erstellt`.

## 🔁 Große Wiederholung als Hausaufgabe (wiederholung.html)

Selbstständige Wiederholung mit Fortschritt für die Lehrkraft. Konsole → „🔁 Wiederholung (HA)“ (`?leitung=1`): Wiederholung wählen, Abgabe (Standard: nächster Montag 10:00) → Code, QR, „📋 Text für die Gruppe kopieren“. TN: Code + Vorname (Fortschritt hängt am Vornamen → geht auch auf einem anderen Gerät weiter). Vorschau mit allem offen: `wiederholung.html?probe=1`.
- **Inhalt:** `assets/wiederholung/a-l1-10.json` (Anfänger L1–L10, 12 Schritte, 58 Aufgaben, ~490 Items), gebaut mit **`python3 werkzeuge/wiederholung-bauen.py`** – handgeschriebene Aufgaben im Skript, Hör-Wortsalat/Diktat aus den Satzbau- bzw. Buchstabenkarten der Lektionen (fester Seed). Danach Audio erzeugen (`audio-texte.py`, `audio-erzeugen.py`; der Ordner ist eingetragen). Weitere Sets: neue JSON-Datei + Eintrag in `assets/wiederholung/index.json`.
- **Set L1–L24:** `assets/wiederholung/a-l1-24.json` (27 Schritte: 1–12 identisch mit L1–L10, gleiche Aufgaben-IDs; 13–26 je eine Lektion L11–L24 mit Hören, Grammatik, Hör-Wortsalat aus der Lektion und Übersetzen; 27 = Abschluss-Check L11–L24), gebaut mit **`python3 werkzeuge/wiederholung-l24-bauen.py`** (baut a-l1-10 mit). In der Leitung einer laufenden Hausaufgabe lässt sich der **Umfang umstellen** (📚 Umfang) – der bisherige Fortschritt bleibt, weil die IDs gleich sind. Die Ferien-Challenge liest das tatsächliche Set der Wiederholung und verteilt bei L1–L24 die 27 Schritte gleichmäßig auf die 20 Ferientage.
- **Übersetzen** (`uebersetzen`, in Schritt 2–10): Deutsch → Persisch und Persisch → Deutsch mit Wortkacheln. Persisch: Subjekt und Zeitangabe dürfen tauschen, Subjektpronomen darf fehlen (im Skript markiert mit `P:` / `S:` / `Z:`, daraus werden alle richtigen Reihenfolgen in `ok` erzeugt; gilt auch für die Umbau-Aufgaben).
- **Aufgabentypen:** `hoerwahl` (Wort/Satz hören → Wort, Ziffer, Uhrzeit oder Bild), `diktat` (Wort hören → Buchstaben), `salat` (Satz hören → Wörter in Reihenfolge, mit Ablenkern), `bildwahl`, `wahl` (Lücke, richtige Form, Frage → Antwort), `paare` (Persisch ↔ Persisch), `bauen` (Satz lesen → umgeformt bauen, z. B. verneinen, Frage zur Antwort), `sort` (Kategorie), `text` (Lese- bzw. Hörtext mit Fragen; beim Hörtext erscheint der Text erst am Ende). Nur Persisch – keine Umschrift, keine Übersetzung; Anleitungen auf Deutsch. 🔊 / 🐢 (langsam) beliebig oft.
- **Ablauf:** Schritte öffnen sich nacheinander; falsche Items kommen am Ende der Aufgabe noch einmal (gezählt wird der erste Versuch). Richtige Antwort steht in den Daten immer zuerst, die Seite mischt pro Person ohne Muster (nie zweimal hintereinander gleicher Platz); درست/نادرست und را/— in fester Reihenfolge.
- **Leitung:** Matrix Person × Schritt (% erster Versuch, farbig; x/y = angefangen), Aufgaben, Ø, Verlauf (Quote je Schritt als Linie), Lernzeit, Tage bis zur Abgabe (Minuten je Tag), zuletzt aktiv; Klick → Fehler mit gegebener Antwort; Gruppe: Ø je Schritt und die 15 häufigsten Fehler.
- **Daten:** `live/wiederholung/{code}` (Regeln `live/$spiel` genügen): `set`, `bis`, `spieler/{pid}/a/{aufgabe}` = `{i, q, r, f, sek, done}`, `tage/{JJJJ-MM-TT}` = Sekunden, `sek`, `last`.

## 🏆 Vokabel-Challenge (vokabel-challenge.html)

Live-Duelle mit dem ganzen Wörterbuch (`assets/woerterbuch/suche.json`). Konsole → „🏆 Vokabel-Challenge“ (`?leitung=1`), Teilnehmende über `code.html` oder QR.
- **Formate:** Blitzrunde (alle gleichzeitig, 500 + Tempo-Bonus), Wer bleibt übrig? (Leben, Comeback-Training: 5 richtig in Folge = 1 Leben, einmal), Duell-Turnier (K.-o., bis 2/3/5 Punkte, Freilos, Trainingsecke), Tauziehen (2 Teams, Durchschnitt pro Person), Wettrennen (eigenes Tempo, Ziel X Schritte).
- **Wortschatz:** Lektionen aller Kurse (Anfänger, F1, F2, Konversation; „alle“, „keine“, „bis Lektion …“) + optional allgemeiner Wortschatz; Themen (Kategorien des Wörterbuchs).
- **Niveau:** Stufen Leicht/Mittel/Schwer/Profi + Feineinstellung: Fragearten (Persisch→Deutsch, Deutsch→Persisch, Hören, Präsensstamm, Rechtschreibung, Tippen), 3/4/6 Antworten, Ablenker (bunt/Thema/ähnlich), Umschrift, Vokalzeichen, Zeit.
- **Regeln:** Verben immer Infinitiv + Präsensstamm in Klammern; Stamm-Ablenker = Vergangenheitsstamm und andere Stämme (bei zusammengesetzten Verben andere Hilfsverben). Gesperrte Wörter (Religion inkl. خدا in Wörtern, Hochzeit/Verlobung, Krieg/Waffen, Kopftuch) werden herausgefiltert. Richtige Antwort nie zweimal hintereinander an derselben Stelle.
- **Daten:** `live/challenge/{code}` (Regeln `live/$spiel` genügen): `cfg`, `seed`, `fragen`, `sync`/`duell`/`lauf`, `punkte`, `leben`; Antworten unter `spieler/{pid}/a|d|sc|tr|log`. Ende: Rangliste + „Wörter zum Wiederholen“ (kopierbar), Revanche mit gleichem Code.

## 🧩 Jeopardy (jeopardy.html)

Ein Spiel, viele Fragenkataloge. Show: `jeopardy.html?show=1` (Konsole → 🧩 Jeopardy, Anmeldung nötig), Handys: `jeopardy.html` + Code.

- **Kataloge**: Liste in `assets/jeopardy/kataloge.js`, je Katalog eine Datei in `assets/jeopardy/`. Neuer Katalog = neue Datei + ein Eintrag in der Liste.
- **Spielarten**: `praesenz` (mündliche Aufgaben 🗣️, Lehrkraft bestätigt ✅/❌, wählt bei ❌ aus, wer klaut) und `online` (nur Handy-Aufgaben, automatische Auswertung).
- **Aufgabentypen**: Auswahl (o[0] richtig), `lesen`, `satz` (Bausteine), `reihe` (Reihenfolge), `sprechen` (f, w = Wortvorgaben, hinweis, l = Musterlösung).
- **Faustregel**: 100–200 leichter (Auswahl), 300–500 komplexer (Sätze bauen/ordnen, sprechen, mehrere Sätze).
- Brett mit persischen Zahlen; persische Texte werden automatisch richtig (RTL) gesetzt.
- Alte Adresse `grammatik-jeopardy.html` leitet weiter.
