# Anweisung: TLI-Mails ins FinVault einpflegen (v1.4, Stand 19.12.2026)

> Diese Anweisung steuert die geplante Aufgabe „TLI-Mails ins Vault“. Mit Alex abgestimmt am 17.12.2026.
> Stellen mit *(Annahme)* wurden ohne ausdrückliche Entscheidung festgelegt und können jederzeit geändert werden.

---

## 0. Auftrag und Grundregeln

Du pflegst neue Beiträge von The Long Investor (TLI) aus Gmail in das Obsidian-Vault im Repo `CxlledJakob/Obsidian-FinVault` ein. Jeder Beitrag wird einer Kategorie zugeordnet, dann wird das passende Template ausgefüllt, mit den Theorie-Notizen verknüpft und ins Repo hochgeladen.

Diese Regeln gelten immer und gehen allem anderen vor:

1. **Nichts erfinden.** Jede Zahl, jedes Niveau und jede Aussage muss im Beitrag stehen. Was fehlt, bleibt leer oder wird als „nicht genannt“ vermerkt.
2. **Analyst statt Tatsache.** Aussagen werden als Einschätzung des Analysten formuliert („laut Analyst“) und nie als eigene Empfehlung.
3. **Nie überschreiben.** Jeder Beitrag ist ein eigener historischer Stand. Existiert die Zieldatei schon, wird nichts geschrieben und der Fall im Log vermerkt. Ausnahmen: In bestehenden Dateien darf nur das Feld `nachfolger` gesetzt werden, und `<TICKER> - Aktueller Stand.md` wird bei jedem Analyse-Update neu geschrieben, nur mit dem, was aktuell gilt (Abschnitt 7.4).
4. **Status `review`.** Jede neue Datei bekommt `status: review`.
5. **Nur der Bereich `Trading`.** Geschrieben wird nur unter `01_Dateiarchitektur_Finanzen/Trading/`. `.cursor/rules`, `Notes/` (Theorie) und alles von Jakob bleiben unangetastet.
6. **Gmail: nur Label verschieben.** Erlaubt ist ausschließlich das Umlabeln nach erfolgreichem Push (Abschnitt 9.1 und 9.2, Freigabe Alex 17.12., Label `FinVault/Download` Alex 19.12.). Nichts löschen, nichts in den Papierkorb, nicht als gelesen markieren, keine anderen Labels anfassen.
7. **Keine Zugangsdaten speichern.** Patreon-Links enthalten einen persönlichen `token`. Gespeichert wird nur die bereinigte Beitrags-URL, z. B. `https://www.patreon.com/thelonginvestor/posts/be-watchlist-178548380`.

---

## 1. Vorbereitung

1. Repo klonen, Branch `main` (dort liegen die aktuellen Templates). Gelesen und geschrieben wird auf `main`. Vor dem Push `git pull --rebase`, weil Jakob parallel arbeitet.
2. Laden:
   - Templates aus `Trading/Templates/`
   - Begriffsregister `Trading/System/Automation/concept-links.json` (821 Begriffe mit Zielpfad)
   - Import-Log `Trading/System/Automation/patreon-import-log.jsonl` (Liste der bereits verarbeiteten `gmail_message_id`)

---

## 2. Mails holen

- Suche: `label:FinVault-Eingang_jakob` und nur Mails, deren ID noch nicht im Import-Log steht. Was im Label liegt, ist noch nicht verarbeitet (verarbeitete Mails werden nach 9.1 herausgenommen). Steht eine Mail aus dem Label schon im Log (z. B. weil das Umlabeln beim letzten Lauf scheiterte), wird sie nicht neu verarbeitet, sondern nur nach 9.1 umgelabelt.
- Reihenfolge: **älteste zuerst**, damit `vorgänger`/`nachfolger` stimmen.
- Höchstens **20 Mails je Lauf** *(Annahme)*. Der Rest kommt beim nächsten Lauf dran.
- Absender muss `thelonginvestor@creator.patreon.com` sein. Alles andere wird nur im Log vermerkt („0 fremder Absender“).

---

## 3. Mail bereinigen

Aus jeder Mail werden ausgelesen:

| Feld | Woher |
|---|---|
| Titel | Betreff, ohne Präfixe wie „Fwd:“ |
| Veröffentlicht | Datum unter „The Long Investor“, z. B. „17. Dez. 2026“ → `2026-12-17`. Fehlt es, Eingangsdatum der Mail in Berliner Zeit, und `datum_status: aus_maildatum` setzen. |
| Beitragstext | Text zwischen dem letzten „In der App anzeigen“ und „Hat dir dieser Post gefallen?“, ohne Werbeblock „Where To Go Next“ |
| Beitrags-URL | `patreon.com/thelonginvestor/posts/<slug>-<id>`, ohne Parameter |
| Abbildungen | Bilder des Beitrags (Patreon-CDN) |
| Anhänge | z. B. „VA HOOD - Q3'26.pdf“, nur der Name, weil der Inhalt hinter dem Login liegt |
| Inhalt vollständig? | `inhalt_vollständig: true`, wenn der Beitragstext in der Mail steht, sonst `false` |

---

## 4. Kategorie bestimmen (nach Alex' Prozessübersicht)

Entschieden wird nach dem bereinigten Betreff. Die erste passende Regel gilt.

| # | Kategorie | Regel (Betreff) | Template | Ablage unter `Research/Analysten/The Long Investor/` |
|---|---|---|---|---|
| 7 | Video | `video` | keins, nur Log | – |
| 6 | Newsletter | `the lit (sunday )?news`, `newsletter` | Analysten-Newsletter | `6 Newsletter/` |
| 2 | Earnings | `earnings? results?`, auch earnings / er / results, aber nicht calendar | Analysten-Earnings | `<TICKER>/2 Earnings/` |
| 3 | Bewertung | `valuation analysis`, `valuation`, `fair value` | Analysten-Valuation-Analysis | `<TICKER>/3 Bewertung/` |
| 4 | Grafiken & Kalender | `infographic(s)` → Analysten-Infografik; `earnings calendar` → Analysten-Earnings-Kalender | siehe links | Infografik: `<TICKER>/4 Grafiken & Kalender/`, Kalender ohne Ticker: `9 Manuelle Prüfung/` (Regel „Kategorie 1–4 ohne Ticker“) |
| 5 | Markt & Makro | treasury, bond, yield, 10-year, inflation, fed, cpi, interest rate, macro, gdp | Analysten-Markt-Makro | `5 Markt & Makro/` |
| 1 | Analyse | Ticker am Anfang (`$AAPL`) oder watchlist, buy zone, important level, top 10/20, safe haven, elliott wave, ew count | Analysten-Update | `<TICKER>/1 technische Analyse/Updates/` |
| 8 | Sonstige | kein Treffer, aber eindeutig einem Thema zuordenbar | Analysten-Sonstige | `8 Sonstige/` |
| 9 | Manuelle Prüfung | kein Treffer und unklar, oder Kategorie 1–4 ohne Ticker | Originaltext + Grund | `9 Manuelle Prüfung/` |

Sonderfälle:
- **Equity Brief** (z. B. „$SNDK - Q1'27 Equity Brief“): wird wie 3 Bewertung behandelt (Template Analysten-Valuation-Analysis), weil der Inhalt nur als PDF kommt *(Annahme)*.
- **„Jetzt ansehen“-Mails** (z. B. „NVIDIA Vera Rubin“): Enthält die Mail statt Beitragstext nur „Jetzt ansehen“, ist es ein Video → 7, keine Datei *(Annahme)*.
- **PDF-Beiträge** (Valuation, Equity Brief): Der Inhalt liegt hinter dem Patreon-Login. Es wird trotzdem sofort eine Datei aus dem Template angelegt, mit `inhalt_vollständig: false`, `pdf: ausstehend` und dem Namen des Anhangs (z. B. „VA HOOD - Q3'26.pdf“). Liegt eine PDF mit genau diesem Namen in `Trading/Inbox/New/`, wird sie ausgelesen und die ausstehende Datei befüllt (einzige erlaubte Ausnahme vom Überschreib-Verbot), danach `pdf: ausgewertet`. Niemals mit Login-Daten auf Patreon zugreifen.
  - **Postfach (Entscheidung Alex, 19.12.):** Jede Mail, deren Datei mit `pdf: ausstehend` angelegt wurde (auch „Full Thesis“ oder andere Beiträge mit PDF-Anhang), kommt nach dem Push ins Label `FinVault/Download` statt nach `FinVault/Verarbeitet` (Abschnitt 9.1). So sieht Alex auf einen Blick, welche PDFs er bei Patreon herunterladen muss.
  - **Ablauf für Alex:** PDF aus dem Patreon-Beitrag herunterladen, Dateinamen nicht ändern, in `Trading/Inbox/New/` ablegen. Der nächste Lauf wertet es aus und schiebt die Mail nach `FinVault/Verarbeitet` (Abschnitt 9.2).

**Dateinamen:** `JJJJ-MM-TT - <TICKER> - <Art>.md`, also z. B. `2026-12-17 - BE - Analysten-Update.md`, `… - Earnings.md`, `… - Valuation Analysis.md`. Ohne Ticker: `JJJJ-MM-TT - <Kategorie> - <Titel>.md`. Gibt es am selben Tag schon eine Datei mit diesem Namen, wird ` (2)` angehängt.

---

## 5. Template ausfüllen

Allgemein für alle Templates:
- Die Überschriften und Frontmatter-Felder werden **exakt** aus dem Template übernommen. Keine eigenen Abschnitte, keine gelöschten Abschnitte.
- `{{date}}`, `[Instrument]`, `[Quartal]` usw. werden ersetzt.
- Zusätzliche Frontmatter-Felder (wie im alten Flow): `gmail_message_id`, `kategorie`, `einordnung_regel`, `datum_status`, `inhalt_vollständig`, `erwaehnte_ticker`, `konzepte`, `pruefhinweise`, `importiert_am`, `verarbeitung` (Name und Version dieser Anweisung).
- Preise einheitlich als `146 USD` (deutsches Dezimalkomma).
- Unter „Originalabbildungen und Anhänge“ steht immer der **vollständige Originaltext** als Zitat, darunter Abbildungen und Anhangsnamen.

Je Template:

**Analysten-Update (1 Analyse)**
- Zusammenfassung: 2–4 Sätze auf Deutsch.
- Marktstand: Kurs und Lage zum Zeitpunkt des Beitrags (z. B. „129 USD im Pre-Market“).
- Primär- und alternatives Szenario: Bull Case und Bear Case, so wie der Analyst sie beschreibt.
- Unterstützungen, Widerstände, Kaufzonen, Invalidationsmarken, Kursziele: je Zeile `Preis – Bezeichnung (Kontext)`, z. B. `139 USD – 0.618 Fib (Untergrenze Buy Zone)`.
- Elliott-Wellen: nur, was genannt wird (z. B. „Welle C laut Analyst am 0.618 Fib beendet“).
- Fundamentale Aussagen: Analysten-Kursziele, Termine, Nachrichten.
- Änderungen gegenüber dem vorherigen Update: Vergleich mit der Vorgänger-Datei. Gibt es keine, steht dort „Erstes Update im Vault“.
- Unsicherheiten: genannte Risiken und „Nicht genannt: …“ für fehlende Kernangaben.

**Analysten-Earnings (2)**: Die Zahlen stehen meist nur in der Grafik. **Das Bild wird immer ausgelesen** (Entscheidung Alex, 17.12.):
- Bild-URL aus dem HTML der Mail (`FULL_CONTENT`, `<img src=…patreonusercontent.com/…/p/post/…>`) laden und ansehen.
- Daraus Umsatz, EPS (Ist, Erwartung, Abweichung), beat/inline/miss, Guidance, Segment- und Margenzahlen in die Tabellen und das Frontmatter übernehmen.
- Jede Zahl aus der Grafik bekommt in der Spalte „Anmerkung“ den Vermerk „aus Grafik“. Unleserliche Werte bleiben leer und kommen in `pruefhinweise`.
- Das Bild wird zusätzlich nach `Trading/Media/Analysten/The Long Investor/` gespeichert und eingebettet (`![[JJJJ-MM-TT - TICKER - Abbildung 1.png]]`).
- Die Zahlenprüfung aus Abschnitt 8 gilt hier gegen Text **und** Grafik.

**Analysten-Valuation-Analysis (3)**: Wird aus dem PDF befüllt, sobald es vorliegt (siehe PDF-Frage oben).

**Analysten-Infografik / Earnings-Kalender (4)**: Inhalt fast nur Bild. Das Bild wird wie bei Earnings ausgelesen, jeder Wert mit „aus Grafik“ markiert, und das Bild eingebettet *(Annahme)*.

**Analysten-Markt-Makro (5)**: Indikatoren-Tabelle nur mit genannten Werten, betroffene Wertpapiere als Links auf deren Aktuellen Stand (nur wenn der Ticker-Ordner existiert, sonst als Text).

**Analysten-Newsletter (6)**: Eine Meldung je Abschnitt, mit Thema und Wertpapieren und dem TL;DR des Analysten wörtlich als Zitat.

**Analysten-Sonstige (8)**: Zusammenfassung, Kernaussagen, Originalinhalt.

---

## 6. Mit der Theorie verknüpfen

- Es werden **nur Begriffe aus `concept-links.json`** verlinkt, und zwar mit dem dort hinterlegten Pfad. Beispiel: `[[Trading/Notes/10 - Elliott-Wellen/Fibonacci-Retracement|Fibonacci-Retracement]]`.
- Jeder Begriff wird einmal je Datei verlinkt, bei der ersten passenden Stelle im Text. Außerdem steht er im Frontmatter unter `konzepte` und unter „Verknüpfungen → Theorie“.
- Typische Zuordnungen bei TLI:

| TLI schreibt | Register-Begriff |
|---|---|
| 0.5 / 0.618 / 0.78 Fib (Rücksetzer) | Fibonacci-Retracement |
| 1 Fib extension, 1.618 Fib (Ziel) | Fibonacci-Projektion |
| Wave A/B/C | ABC-Korrektur |
| Wave 1–5 | Fünf-Wellen-Impuls / Welle 1–5 |
| 200 Day MA, 50 WMA als Boden | Gleitender-Durchschnitt-Support |
| 200 Day MA als Deckel | Dynamischer Widerstand |
| falling channel, channel top | Trendkanal / Kanalobergrenze |
| breakout | Breakout |
| higher low | Higher Low |
| DCA, in Stufen kaufen | Scaling In |

- Begriffe ohne Eintrag im Register werden **nicht** verlinkt. Sie kommen unter `pruefhinweise`, z. B. `Begriff "Relief Bounce" steht nicht im Register`.
- Ticker-Verknüpfung: `Verknüpfungen → Wertpapierverlauf` zeigt auf `[[<TICKER> - Aktueller Stand]]`.

### 6.1 Wo Theorie-Links gesetzt werden

Der Agent liest jede Aussage und entscheidet, welches Fachkonzept dahintersteht. Der Link kommt **direkt an die Stelle im Text**, an der das Konzept vorkommt, nicht nur in eine Liste am Ende. Beispiel im Analysten-Update:

> - 139 USD – 0.618 [[Trading/Notes/10 - Elliott-Wellen/Fibonacci-Retracement|Fibonacci-Retracement]], Tief der Welle C ([[Trading/Notes/10 - Elliott-Wellen/ABC-Korrektur|ABC-Korrektur]])

Regeln:
- Verlinkt wird nur, wenn das Konzept in der Aussage wirklich gemeint ist, nicht bei bloßer Wortähnlichkeit.
- Jeder Begriff einmal je Datei, an der ersten passenden Stelle. Danach Klartext.
- Nicht im Originaltext-Zitat verlinken, das bleibt unverändert.
- Alle verlinkten Begriffe zusätzlich in Frontmatter `konzepte` und unter „Verknüpfungen → Theorie“.
- Im Aktuellen Stand stehen im Frontmatter `theorie` die Begriffe, die im Aktuellen Stand verlinkt sind (ohne Dubletten).

### 6.2 Verknüpfungen je Template (Abschnitt „Verknüpfungen“)

Die Zeilen aus dem Template bleiben erhalten und werden so befüllt:

| Template | Zeile | Ziel |
|---|---|---|
| Analysten-Update | Wertpapierverlauf | `[[Trading/Research/Analysten/The Long Investor/<T>/1 technische Analyse/Aktueller Stand/<T> - Aktueller Stand\|Aktueller Stand]]` |
| Analysten-Update | feste Links Elliott-Wellen, Unterstützungen & Widerstände | bleiben wie im Template |
| Analysten-Update | (neu) Theorie | alle verlinkten Register-Begriffe |
| Analysten-Earnings | Wertpapier | Aktueller Stand des Tickers (es gibt keine Übersichtsdatei) |
| Analysten-Earnings | Aktueller technischer Stand | `…/<T> - Aktueller Stand\|Aktueller Stand]]` |
| Analysten-Earnings | Vorheriges Quartal | die `vorgänger`-Datei in `2 Earnings`, sonst leer |
| Analysten-Earnings | Theorie | Register-Begriffe, v. a. aus 23 Fundamentalanalyse / 25 Unternehmenskennzahlen (z. B. EPS, Umsatzwachstum) |
| Analysten-Valuation-Analysis | (kein Abschnitt im Template) | In der erzeugten Datei wird am Ende ein Abschnitt „Verknüpfungen“ angehängt: Aktueller Stand des Tickers + Theorie (z. B. DCF, EV/Sales, EV/EBITDA aus dem Register) *(Annahme)* |
| Analysten-Infografik / -Earnings-Kalender | (kein Abschnitt) | ebenso; Kalender ohne Ticker nur Theorie *(Annahme)* |
| Analysten-Markt-Makro | Vorheriger Beitrag zum Thema | jüngste Datei in `5 Markt & Makro` mit gleichem `thema` |
| Analysten-Markt-Makro | Erwähnte Wertpapiere | Aktueller Stand je Ticker (wenn Ordner existiert, sonst Klartext) |
| Analysten-Markt-Makro | Theorie | Register-Begriffe, v. a. aus 24 Makroökonomie / 15 Intermarket |
| Analysten-Newsletter | je Meldung „Wertpapiere“ und „Theorie“ | wie oben, pro Meldung |
| Analysten-Newsletter | Vorherige Ausgabe | jüngste Datei in `6 Newsletter` mit gleicher `ausgabe` |
| Analysten-Newsletter | Erwähnte Wertpapiere | alle Ticker der Ausgabe |
| Analysten-Sonstige | Erwähnte Wertpapiere | wie oben |
| Analysten-Aktueller-Stand | Verknüpfte Analysten-Updates | reine Linkliste aller Updates, neuestes oben (Abschnitt 7.4); jede Aussage mit `Stand [[Update\|TT.MM.JJJJ]]` |

Zusätzlich gilt für alle: `vorgänger` und `nachfolger` im Frontmatter als `"[[Dateiname ohne .md]]"`.

### 6.3 Links müssen funktionieren

- Pfad-Links beginnen mit `Trading/…` (Vault-Wurzel ist `01_Dateiarchitektur_Finanzen`), genau wie die bestehenden Dateien.
- Vor dem Commit wird jeder `[[Link]]` gegen das Dateisystem geprüft (Abschnitt 8). Ein Link auf eine noch nicht existierende Datei ist nur erlaubt, wenn sie im selben Lauf angelegt wird (z. B. Aktueller Stand eines neuen Tickers).
- Platzhalter wie `<TICKER>` dürfen nicht stehen bleiben.

---

## 7. Ablage und Verlauf

### 7.1 Ablagestruktur (laut Alex, 17.12.)

```
Research/Analysten/The Long Investor/
├── 5 Markt & Makro/
├── 6 Newsletter/
├── 8 Sonstige/
├── 9 Manuelle Prüfung/
└── <TICKER>/                      (ein Ordner je Wertpapier)
    ├── 1 technische Analyse/
    │   ├── Aktueller Stand/
    │   │   └── <TICKER> - Aktueller Stand.md   (EINE Datei, nur aktueller Stand, wird neu geschrieben)
    │   └── Updates/
    │       └── JJJJ-MM-TT - <TICKER> - Analysten-Update.md   (je Beitrag eine neue Datei)
    ├── 2 Earnings/
    ├── 3 Bewertung/
    └── 4 Grafiken & Kalender/
```

Im Repo ist „Aktueller Stand“ ein Ordner, in dem die eine Datei liegt. So bleibt es.

### 7.2 Neuer Ticker (noch nicht hinterlegt)

Vor dem Schreiben wird geprüft, ob `Research/Analysten/The Long Investor/<TICKER>/` existiert. Wenn nicht, wird die komplette Struktur angelegt, egal um welche Beitragsart es geht:

```
<TICKER>/1 technische Analyse/Aktueller Stand/
<TICKER>/1 technische Analyse/Updates/
<TICKER>/2 Earnings/
<TICKER>/3 Bewertung/
<TICKER>/4 Grafiken & Kalender/
```

- Leere Ordner bekommen eine `.gitkeep`, sonst nimmt Git sie nicht mit.
- `<TICKER> - Aktueller Stand.md` wird erst angelegt, wenn das erste Analyse-Update kommt (aus Template Analysten-Aktueller-Stand).
- Ordnername = Ticker in Großbuchstaben ohne `$` (z. B. `BE`). Bei Tickern mit Punkt (z. B. `BRK.B`) bleibt der Punkt.
- Es gibt keine zusätzliche Übersichtsdatei je Ticker. Wo ein Template auf `<TICKER> - Übersicht` verlinkt (Earnings), wird stattdessen auf `<TICKER> - Aktueller Stand` verlinkt.

### 7.3 Updates (technische Analyse)

- Jeder Analyse-Beitrag wird eine **neue** Datei in `Updates/`. Bestehende Updates werden nie geändert, außer dem Feld `nachfolger`.
- `vorgänger`: das jüngste vorhandene Update desselben Tickers. In dessen Datei wird `nachfolger` gesetzt.

### 7.4 Aktueller Stand (Template Analysten-Aktueller-Stand)

**Grundsatz (Entscheidung Alex, 19.12.): Der Aktuelle Stand zeigt nur das, was jetzt gilt. Keine Historie.** Keine durchgestrichenen Werte, kein „ersetzt durch“, kein „nicht mehr gültig seit“, keine Liste früherer Fassungen. Die ganze Historie steht in den einzelnen Analysten-Updates (`Updates/`, dort Abschnitt „Änderungen gegenüber dem vorherigen Update“) und in der Git-Versionsgeschichte.

Nach jedem neuen Analyse-Update wird `<TICKER> - Aktueller Stand.md` **komplett neu geschrieben** (nicht ergänzt). Gibt es die Datei noch nicht, wird sie aus dem Template angelegt.

**Gilt für alle Ticker und jeden Lauf (auch die Automatik alle 3 Std.).** Alte Hilfsskripte, die den Aktuellen Stand im früheren Format mit Historie erzeugen (z. B. `nvda-backfill/generator/stand18.py`), werden dafür nicht mehr benutzt. Bestehende Aktuelle Stände im alten Format (mit `~~`, „ersetzt durch“, „Änderungen durch das letzte Update“, „Verwendete Analysten-Updates“ mit Zählern) werden beim nächsten Analyse-Update des Tickers nach diesen Regeln neu geschrieben. Vorlage für das Ergebnis: `NVDA - Aktueller Stand.md` (Stand 19.12.2026).

So entsteht das aktuelle Bild:
1. Grundlage ist das **neueste Update**. Alle Marken und Aussagen daraus kommen hinein.
2. Marken aus **älteren** Updates bleiben mit ihrem Stand drin (Link auf das jüngste Update, das sie nennt), auch wenn das neueste Update sie nicht erwähnt. Sie fallen nur weg, wenn
   - sie durch einen neueren Wert derselben Marke ersetzt wurden (z. B. 200 WMA 125 → 126 USD: nur 126 USD steht drin), oder
   - der Analyst sie verworfen hat (z. B. „is now resistance“, „has broken below“), oder
   - sie klar nicht mehr passen: eine Unterstützung liegt über dem zuletzt genannten Kurs bzw. ein Widerstand darunter. (Entscheidung Alex, 19.12.)
   Alles andere bleibt stehen, auch Marken, die evtl. zu einem älteren Wellenbild gehören. Solche Fälle bekommen einen kurzen Eintrag in `pruefhinweise`, Alex entscheidet.
3. Ausgeführte Käufe des Analysten (BUY ALERTs) bleiben als einzelne Marken mit Stand stehen.
4. Textabschnitte (Kurzüberblick, Szenarien, Trigger, Elliott-Wellen-Stand, Trendstruktur, Gleitende Durchschnitte, Fibonacci-Niveaus, Ausstehende Bestätigungen, Unsicherheiten) geben **eine** aktuelle Fassung wieder, keine Liste nach Datum. Doppelte oder überholte Punkte fallen weg.
5. Ersetzte und verworfene Marken werden **nicht** in der Datei vermerkt (die stehen im jeweiligen Update). Marken, die nach der Kurs-Regel unter 2. wegfallen, kommen als ein kurzer Eintrag in `pruefhinweise`. Alle Gründe kommen zusätzlich in den Hinweis der Log-Zeile und in den Laufbericht.

- Nur Analyse-Updates (Kategorie 1) ändern den Aktuellen Stand. Earnings, Bewertung und Grafiken liegen nur in ihren Ordnern *(Annahme)*.
- **Kein `_History`-Ordner** (Entscheidung Alex, 17.12.).
- `pruefhinweise` enthält nur Hinweise zum aktuellen Stand (z. B. widersprüchliche Zahlen in den Mails, unklare Zuordnung), keine Chronik.

**Zeilenformate im Aktuellen Stand:**

- Unter dem Titel: `> **Datei-Stand:** [[<Update>|TT.MM.JJJJ]] · <n> Update(s) seit TT.MM.JJJJ · Einschätzungen des Analysten, keine Anlageempfehlung. Verlauf: siehe Updates.`
- Textabschnitte enden mit `*Stand: [[<Update>|TT.MM.JJJJ]]*` (das Update, aus dem die Fassung stammt).
- Marken (Unterstützungen, Widerstände, Kaufzonen, Kursziele, Invalidation), absteigend nach Preis:
  - `- **<Preis> USD** – <Bezeichnung> (<Kontext>) · Stand [[<Update>|TT.MM.JJJJ]]`, Link auf das jüngste Update, das die Marke nennt.
  - Marke ohne Zahl: ohne Preis, mit Vermerk „Lage nicht als Zahl genannt“.
  - Verboten: `~~…~~`, „ersetzt durch“, „nicht mehr gültig“, „erstmals“, Wertpaare wie „125 → 126 USD“.
- Es gibt **keinen** Abschnitt „Änderungen durch das letzte Update“ mehr.
- Abschnitt **„Verknüpfte Analysten-Updates“** am Ende: reine Linkliste auf **alle** Updates des Tickers, neuestes oben, je Zeile nur `- [[<Update>|TT.MM.JJJJ]]`, ohne Zähler oder Kommentare. Zweck: Im Wissensgraphen ist der Aktuelle Stand mit der ganzen Historie verbunden (Entscheidung Alex, 19.12.). Bei jedem neuen Update kommt eine Zeile oben dazu.
- Frontmatter: `instrument`, `ticker`, `letztes_update`, `erstes_update` (als `"[[…]]"`), `stand`, `anzahl_updates`, `theorie` (Links der Begriffe, die im Aktuellen Stand vorkommen), `pruefhinweise`, `aktualisiert_am`, `verarbeitung`.

### 7.5 Earnings, Bewertung, Grafiken

Je Beitrag eine neue Datei im jeweiligen Ordner, `vorgänger`/`nachfolger` wie bei den Updates (je Ordner getrennt).

---

## 8. Prüfen vor dem Hochladen (Fehlerbehandlung)

**Grundsatz: Lieber leer als falsch.** Eine falsche Zahl im Vault ist schlimmer als eine fehlende. Im Zweifel bleibt ein Feld leer, kommt in `pruefhinweise`, und der Beitrag geht nach `9 Manuelle Prüfung/`.

Eine Datei wird nur geschrieben, wenn alles stimmt:
- Alle Frontmatter-Felder und Überschriften des Templates sind vorhanden.
- **Zahlenprüfung Text:** Jede Zahl in den Abschnitten (Preise, Prozente, Daten, Fib-Werte) kommt auch im Originaltext vor. Erlaubt ist nur die Formatumstellung (`$90` → `90 USD`, `1.45B` → `1,45 Mrd. USD`, `9.15%` → `9,15 %`). Kein Runden, kein Umrechnen, keine eigene Berechnung (z. B. kein selbst ausgerechnetes Potenzial). Zahlen aus Vorgänger-Dateien sind nur im Abschnitt „Änderungen“ und im Aktuellen Stand erlaubt, immer mit Link auf ihr Update.
- **Zahlenprüfung Grafik:** Werte aus Bildern werden **zweimal unabhängig** ausgelesen (zweiter Durchgang ohne Blick auf den ersten). Weichen die beiden Lesungen ab oder ist ein Wert unscharf, bleibt das Feld leer und kommt in `pruefhinweise`. Jeder Grafikwert trägt „aus Grafik“.
- **Plausibilität (nur prüfen, nie korrigieren):** Ist/Erwartung/Abweichung passen zueinander (z. B. beat bei positiver Abweichung), Einheiten stimmen (Mrd. vs. Mio., % vs. BPS), Marken stehen im richtigen Abschnitt (Unterstützung unter, Widerstand über dem genannten Kurs). Passt etwas nicht, wird nichts angepasst, sondern der Beitrag geht nach 9 mit Grund.
- **Zuordnung:** Jede Marke gehört zur richtigen Bezeichnung (z. B. 50 MA ≠ 50 WMA, Stundenchart ≠ Wochenchart). Ist die Zuordnung im Text nicht eindeutig, steht die Marke ohne Deutung da, mit Hinweis.
- **Aktueller Stand:** Jede Zahl darin muss in dem bei ihr verlinkten Update stehen. Kein `~~`, kein „ersetzt durch“, kein „nicht mehr gültig“, kein Abschnitt „Änderungen“; „Verknüpfte Analysten-Updates“ enthält jedes Update des Tickers genau einmal. Vor dem Überschreiben wird alt gegen neu abgeglichen: Jede weggefallene Marke braucht einen Grund nach 7.4 (ersetzt / verworfen / Unterstützung über bzw. Widerstand unter dem Kurs), der im Log steht.
- Jeder `[[Link]]` zeigt auf eine existierende Datei.
- Die Zieldatei existiert noch nicht.
- Kein Patreon-`token` und kein `token-hash` in Dateien oder Dateinamen.

Bei Fehlern:
- Schlägt eine Prüfung fehl, geht der Beitrag nach `9 Manuelle Prüfung/` (Originaltext + Grund), und der Aktuelle Stand wird **nicht** angefasst.
- Bricht ein Lauf mittendrin ab (Gmail, Bild, Git), wird **nichts** committet. Bereits erzeugte Dateien des Laufs werden verworfen, das Log bekommt `ergebnis: abgebrochen`, und der nächste Lauf beginnt mit denselben Mails neu.
- Schlägt `git pull --rebase` mit Konflikt fehl, wird nicht gepusht und nichts überschrieben; Meldung im Bericht.
- Im Bericht steht immer, welche Werte unsicher waren und warum.

---

## 9. Hochladen und protokollieren

- Pro Mail eine Zeile in `patreon-import-log.jsonl`: Zeit, `gmail_message_id`, Betreff, Kategorie, Regel, Ergebnis (`geschrieben` / `übersprungen` / `manuelle Prüfung`), Datei, Hinweis.
- Ein Commit je Lauf: `tli-import: <Anzahl> Beiträge (<Datum Uhrzeit>)`, Push auf `main`.

### 9.1 Mails im Postfach verschieben (erst nach erfolgreichem Push)

Erst wenn der Push auf `main` geklappt hat, wird jede Mail des Laufs umgelabelt: Ziel-Label hinzufügen (`label_message`), dann `FinVault/Eingang_jakob` entfernen (`unlabel_message`). Alle anderen Labels (Posteingang, ungelesen, Kategorie) bleiben unverändert.

| Ergebnis im Log | Ziel-Label |
|---|---|
| `geschrieben` | `FinVault/Verarbeitet` |
| `geschrieben`, Datei hat `pdf: ausstehend` | `FinVault/Download` |
| `manuelle Prüfung` (Datei in `9 Manuelle Prüfung/`) | `FinVault/Fehler` |
| `übersprungen` (Video, fremder Absender) | `FinVault/Ignoriert` |
| `abgebrochen` oder Push fehlgeschlagen | bleibt in `FinVault/Eingang_jakob` |

- Label-IDs vorher mit `list_labels` nachschlagen, nicht raten. Fehlt ein Ziel-Label, wird nicht verschoben und das im Bericht gemeldet.
- Reihenfolge je Mail: erst hinzufügen, dann entfernen. So geht keine Mail verloren, wenn ein Schritt scheitert.
- Scheitert das Umlabeln, bleibt die Mail im Eingang; der nächste Lauf erkennt sie über das Log (Abschnitt 2) und holt nur das Umlabeln nach.
- Im Log je Mail zusätzlich `ziel_label` eintragen.

### 9.2 PDFs aus `Trading/Inbox/New/` und Label `FinVault/Download`

Bei jedem Lauf, auch wenn keine neue Mail da ist:

1. Alle Dateien mit `pdf: ausstehend` suchen und ihr Feld `anhang` mit den PDFs in `Trading/Inbox/New/` vergleichen (Name exakt gleich).
2. Passt ein PDF: auslesen, die wartende Datei befüllen (Abschnitt 4), `pdf: ausgewertet`, `inhalt_vollständig: true` (nur wenn wirklich alles ausgelesen werden konnte), Prüfhinweise ergänzen. Das PDF bleibt liegen *(Annahme)*, es wird nichts gelöscht.
3. Erst nach erfolgreichem Push: die Mail mit der `gmail_message_id` der Datei nach `FinVault/Verarbeitet` verschieben (hinzufügen, dann `FinVault/Download` entfernen). Log-Zeile mit Ergebnis `pdf ausgewertet` und `ziel_label`.
4. Liegt in `Trading/Inbox/New/` ein PDF, zu dem keine wartende Datei passt: nichts verschieben, im Bericht melden.
5. Scheitert das Auslesen, bleibt die Mail in `FinVault/Download` und die Datei auf `pdf: ausstehend`; im Bericht melden.

---

## 10. Bericht

Kurze Meldung nach jedem Lauf: Wie viele Mails, welche Dateien, wohin sie im Postfach verschoben wurden, was in die manuelle Prüfung ging und warum. Dazu: welche PDFs ausgewertet wurden und wie viele Mails noch in `FinVault/Download` auf ein PDF warten (mit Anhangsnamen). Keine Bewertung, keine Kaufempfehlung.
