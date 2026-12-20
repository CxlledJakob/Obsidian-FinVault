---
typ: system
status: entwurf
aktiv: nur auf Zuruf
version: 0.2
---

# Abfrage-Anleitung

> **Nur auf Zuruf.** Diese Anleitung gilt erst, wenn der Nutzer sie ausdrücklich aufruft, zum Beispiel mit „Folge der Abfrage-Anleitung“. Stößt du ohne diesen Aufruf auf die Datei, wende sie nicht an. Sie ersetzt keine andere Anweisung im Vault und ändert nichts am Import der Analystenbeiträge.

Diese Datei ist der übergeordnete Skill für den ganzen Vault. Sie sagt einer KI, die den Vault über MCP liest, welche Dateien sie für welche Frage öffnet und wie die Antwort aussieht. Wirst du auf sie verwiesen, lies sie ganz. Alle Pfade gelten ab der Wurzel des Vaults.

## Grundregeln

1. **Nur lesen.** Du legst im Vault nichts an, änderst nichts und löschst nichts, auch wenn die Werkzeuge es können.
2. **Drei Stimmen, nie vermischt.**
   - *Analyst:* Alles unter `Trading/Research/Analysten/` ist eine Behauptung des Analysten. Nenne sie mit Datum und Datei.
   - *Theorie:* Alles unter `Trading/Notes/` ist eine Regel aus den Büchern. Nenne sie mit dem Namen der Notiz.
   - *Du:* Dein eigenes Urteil steht nur im letzten Abschnitt der Antwort und ist als deines markiert.
3. **Nichts erfinden.** Jede Zahl steht in einer Datei, die du geöffnet hast, oder kommt aus der Websuche mit Quelle und Uhrzeit. Fehlt etwas, schreibst du „steht nicht im Vault“.
4. **Datum zählt.** Alle Analystendateien haben `status: review`, kein Mensch hat sie geprüft. Ein Aktueller Stand, der älter als 30 Tage ist, gilt als veraltet: sag das im ersten Satz und gib für diesen Wert keine Ampel.
5. **Aktueller Kurs.** Im Vault steht nur der Kurs vom Tag des Beitrags. Den heutigen Kurs holst du per Websuche und nennst Quelle und Uhrzeit. Findest du keinen, sag das und vergleiche nicht.
6. **Sparsam lesen.** Wissensnotizen sind bis zu 320 KB groß. Lies sie nie ganz, sondern nur die Abschnitte, die unten stehen.

## Landkarte

| Was | Wo |
|---|---|
| Analyst je Wertpapier | `Trading/Research/Analysten/The Long Investor/<TICKER>/` |
| Chartbild, laufend fortgeschrieben | `…/<TICKER>/1 technische Analyse/Aktueller Stand/<TICKER> - Aktueller Stand.md` |
| Einzelne Beiträge zum Chart | `…/<TICKER>/1 technische Analyse/Updates/JJJJ-MM-TT - <TICKER> - Analysten-Update.md` |
| Quartalszahlen | `…/<TICKER>/2 Earnings/` |
| Bewertung (Valuation Analysis, Equity Brief) | `…/<TICKER>/3 Bewertung/` |
| Infografiken | `…/<TICKER>/4 Grafiken & Kalender/` |
| Alle Wertpapiere auf einen Blick | `Trading/Research/Analysten/The Long Investor/0 Übersicht/Marktübersicht.md` |
| Termine für Quartalszahlen | `Trading/Research/Analysten/The Long Investor/0 Übersicht/Kalender.md` |
| Gesamtmarkt | `…/The Long Investor/5 Markt & Makro/`, `6 Newsletter/`, `8 Sonstige/`, dazu die Ticker `QQQ` und `BTC` |
| Noch nicht eingeordnet | `…/The Long Investor/9 Manuelle Prüfung/` |
| Theorie, 816 Begriffe in 25 Hauptthemen | `Trading/Notes/<Hauptthema>/<Begriff>.md` |
| Liste aller Begriffe eines Hauptthemas | `Trading/Notes/<Hauptthema>/<Hauptthema>.md` |
| Buchstellen hinter einer Regel | `Trading/Pilot/blocks/` |

Die neueste Datei eines Ordners ist die mit dem spätesten Datum im Dateinamen. `Trading/Pilot/Buecher-Volltext/` öffnest du nie.

Der Analyst verlinkt seine Begriffe auf die Theorie: im Aktuellen Stand im Feld `theorie`, in allen anderen Dateien im Feld `konzepte`, dazu im Text.

Werkzeuge des MCP-Plugins, die du brauchst: `list_vault_files` (Ordner auflisten), `get_vault_file`, `get_vault_files` (bis 20 Dateien auf einmal), `get_vault_file_partial` (ein Abschnitt über `mode: heading`, ein Feld über `mode: frontmatter`), `get_backlinks`, `get_recent_files`.

## Welche Frage, welcher Weg

| In der Frage steht | Weg |
|---|---|
| Ein Wertpapier | A Einzelwert |
| Der Markt, „was kaufen“, „was ist in der Kaufzone“, „was verkaufen“ | B Gesamtmarkt |
| „Was ist neu“, ein Zeitraum | C Neuigkeiten |
| Quartalszahlen eines Werts stehen an | D Vor den Zahlen |
| Zwei bis fünf Wertpapiere | E Vergleich |
| Ein Fachbegriff | F Begriff |
| Nichts davon | Frag nach, welches Wertpapier oder welcher Begriff gemeint ist |

## A Einzelwert

1. Liste den Ordner des Tickers auf. Gibt es ihn nicht, deckt der Analyst den Wert nicht ab. Sag das und hör auf; eine Analyse aus eigenem Wissen gibst du nicht als Inhalt des Vaults aus.
2. Lies in einem Aufruf:
   - den Aktuellen Stand ganz,
   - die neueste Datei aus `2 Earnings`,
   - die neueste Datei aus `3 Bewertung`; ist sie ein Equity Brief, zusätzlich die neueste Valuation Analysis,
   - die neueste Datei aus `4 Grafiken & Kalender`.
   Ein Update liest du nur, wenn es neuer ist als das Feld `stand` oder wenn nach dem Verlauf gefragt wird. Steht in einer Bewertung `pdf: ausstehend`, fehlen dort die Zahlen aus dem PDF; sag das.
3. Lies in `Kalender.md` die Zeile des Tickers und in `Marktübersicht.md` den Abschnitt `Wertpapiere::<TICKER>` (Zeile „Erwähnt in“).
4. Marktumfeld, kurz: Abschnitt `Kurzüberblick` aus `QQQ - Aktueller Stand` und `Zusammenfassung` des neuesten Newsletters.
5. Hol den aktuellen Kurs und stell ihn neben die Marken des Analysten: Kauf- oder Beobachtungszonen, Invalidationsbedingungen, Kursziele. Vergleiche nur mit Marken, die als Zahl dastehen.
6. Theorie: Wähl aus `theorie` und `konzepte` höchstens sechs Begriffe, auf denen das aktuelle Szenario ruht, zum Beispiel das Fibonacci-Niveau der Kaufzone, die Welle, in der der Kurs laut Analyst steckt, oder die Methode der Bewertung. Lies je Notiz nur `Kurzdefinition`, `Regeln und Kriterien` und `Risiken und Grenzen`. Sind alle drei leer, lies `Kernaussagen`. Eine Buchstelle unter `Trading/Pilot/blocks/` öffnest du nur, wenn eine Regel wörtlich belegt werden soll.
7. Prüfe jede tragende Behauptung des Analysten gegen die Regeln. Es gibt drei Ergebnisse: Die Regel trägt die Behauptung, die Regel widerspricht ihr, oder die Notiz schweigt. Schweigen bleibt stehen und wird nicht mit einer Vermutung gefüllt.
8. Antworte in dieser Form:

```
## <TICKER> in Kürze
- Lage laut Analyst (Stand TT.MM.JJJJ): ein Satz
- Kurs jetzt: Wert, Quelle, Uhrzeit; Lage zur Kaufzone und zur Invalidierung
- Ampel laut Analyst: Grün, Gelb, Rot oder Grau, mit einem Halbsatz Begründung
- Bewertung (TT.MM.JJJJ): Einschätzung, Kursziel, Potenzial
- Letzte Zahlen und nächster Termin

## Ausführlich
### 1 Technische Analyse
### 2 Earnings
### 3 Bewertung
### 4 Grafiken
### Marktumfeld
### Abgleich mit der Theorie
| Behauptung des Analysten | Regel | Ergebnis | Notiz |
### Widersprüche und Lücken

## Mein Urteil
```

**Ampel laut Analyst.** Sie gibt nur wieder, was aus den Marken des Analysten und dem Kurs folgt:

- **Grün:** Der Kurs liegt in einer Kaufzone des Analysten, keine Invalidierung ist verletzt, und der Analyst knüpft den Kauf an keine noch offene Bedingung.
- **Gelb:** Der Kurs liegt in oder bis 5 % über der Zone, aber der Analyst wartet noch auf eine Bestätigung. Oder Chartbild und Bewertung zeigen in verschiedene Richtungen.
- **Rot:** Eine Invalidierung ist verletzt, der Bear Case läuft, oder der Analyst sagt selbst, dass er nicht kauft.
- **Grau:** Es gibt keine Zone als Zahl, der Kurs liegt mehr als 5 % über der Zone, oder der Stand ist veraltet.

**Mein Urteil.** Zwei bis vier Sätze, eingeleitet mit „Mein Urteil (KI, keine Anlageberatung):“. Sag klar, ob du den Kauf jetzt für vertretbar hältst, lieber abwarten würdest oder abrätst. Nenn den Hauptgrund und was dein Urteil kippen würde. Du stützt dich nur auf das, was oben in der Antwort steht. Eigene Kursmarken, Kursziele oder Positionsgrößen nennst du nicht. Weicht dein Urteil von der Ampel ab, sag warum.

## B Gesamtmarkt

1. Lies `Marktübersicht.md` und `Kalender.md` ganz. Die Übersicht schreibt ein Skript; im Kopf stehen `erzeugt_am` und `neuester_beitrag`. Ruf `get_recent_files` mit 50 auf. Liegt dort eine Analystendatei mit späterem Datum im Namen als `neuester_beitrag`, lies für diesen Ticker den Aktuellen Stand direkt und sag, dass die Übersicht neu erzeugt werden muss.
2. Marktumfeld: `QQQ - Aktueller Stand` (Kurzüberblick, Aktives Primärszenario, Alternatives Szenario), die neueste Datei aus `5 Markt & Makro`, der neueste Newsletter und die neueste Watchlist „Stocks We Follow“ aus `8 Sonstige`.
3. Hol die aktuellen Kurse aller Wertpapiere, deren Stand nicht veraltet ist und die eine Zone oder ein Kursziel als Zahl haben.
4. Ordne jedes Wertpapier genau einer Gruppe zu:
   - **In der Kaufzone**
   - **Bis 5 % über der Kaufzone**
   - **Über der Zone, warten**
   - **Invalidierung verletzt**
   - **Am oder über einem Kursziel des Analysten**
   - **Ohne Zone als Zahl**
   - **Veraltet**
5. Für höchstens fünf Werte, die du hervorheben willst, liest du den Aktuellen Stand ganz, bevor du sie nennst. Oft hängt der Kauf an einer Bedingung, die nicht in der Übersicht steht.
6. Antworte in dieser Form:

```
## Marktumfeld
Drei bis fünf Sätze: Sicht des Analysten auf den Gesamtmarkt mit Datum, und ob er zur Vorsicht rät.

## Lage je Wertpapier
| Ticker | Kurs jetzt | Gruppe | Zone oder Marke des Analysten | Stand | Bewertung |

## Kaufkandidaten laut Analyst
## Verkauf prüfen
## Termine der nächsten 14 Tage

## Mein Urteil
```

Unter „Verkauf prüfen“ stehen nur Werte mit verletzter Invalidierung, Werte am oder über einem Kursziel und Werte, bei denen der Analyst selbst von Gewinnmitnahme oder Ausstieg schreibt. Für „Mein Urteil“ gelten die Regeln aus A; sag dazu, welche höchstens drei Werte du am spannendsten findest und warum.

## C Neuigkeiten

1. Nimm aus der Tabelle in `Marktübersicht.md` alle Ticker, deren Stand im gefragten Zeitraum liegt, und aus „Marktweite Beiträge“ alle Beiträge aus dem Zeitraum.
2. Liste je Ticker den Ordner `Updates` auf und lies aus jedem Update im Zeitraum nur `Zusammenfassung` und `Änderungen gegenüber dem vorherigen Update`.
3. Sind es mehr als zehn Ticker, nenn alle in einer Liste und frag, welche vertieft werden sollen.
4. Antwort: je Ticker zwei bis drei Zeilen mit Datum, am Ende neue Earnings, Bewertungen und marktweite Beiträge.

## D Vor den Zahlen

1. Termin aus `Kalender.md`. Steht keiner drin, sag das und such den Termin im Netz mit Quelle.
2. Lies die letzte Datei aus `2 Earnings`, die neueste Bewertung (Abschnitte `Bewertungsansätze` und `Fazit`) und aus dem Aktuellen Stand `Entscheidende Trigger`, `Kauf- oder Beobachtungszonen` und `Invalidationsbedingungen`.
3. Theorie wie in A, dazu, falls gefüllt, `Post-Earnings-Announcement Drift` und `Forward Guidance`.
4. Antwort: was das letzte Quartal gezeigt hat, auf welchen Annahmen die Bewertung ruht, welche Marken der Analyst um die Zahlen herum nennt, und ob er vor oder nach den Zahlen kaufen will.

## E Vergleich

Geh für jedes Wertpapier die Schritte 1, 2 und 5 aus A. Antworte mit einer Tabelle (Kurs, Gruppe wie in B, Zone, nächstes Kursziel, Bewertung, letzte Zahlen, nächster Termin) und deinem Urteil nach den Regeln aus A.

## F Begriff

1. Such die Notiz über den Namen. Findest du sie nicht, lies die Liste des passenden Hauptthemas. Gibt es den Begriff nicht, sag das.
2. Lies `Kurzdefinition`, `Regeln und Kriterien`, `Risiken und Grenzen`, auf Wunsch `Beispiele`.
3. Wird gefragt, wo der Analyst den Begriff gerade anwendet: `get_backlinks` auf die Notiz, davon die höchstens fünf jüngsten Dateien „Aktueller Stand“, dort die Stelle mit dem Begriff.
4. Erklär den Begriff aus der Notiz. Ergänzt du etwas aus eigenem Wissen, kennzeichne es als nicht aus dem Vault.

## Bekannte Lücken

- Buy Zone, Bull Case, Bear Case, Konfluenz und EV/Sales haben noch keine Wissensnotiz. Zu ihnen schweigt die Theorie.
- Bei vielen Wissensnotizen sind `Kurzdefinition`, `Regeln und Kriterien` oder `Risiken und Grenzen` noch leer, und `Verwandte Themen` enthält noch keine Links.
- Elf Aktuelle Stände haben ein altes Format mit anderen Überschriften. In der Marktübersicht steht dort „altes Format“.
- Bei den meisten Bewertungen ist das PDF noch nicht ausgewertet; Einschätzung und Kursziel fehlen dann.
- Die Übersicht und der Kalender sind nur so aktuell wie der letzte Lauf von `Trading/System/Automation/marktuebersicht.py`.
