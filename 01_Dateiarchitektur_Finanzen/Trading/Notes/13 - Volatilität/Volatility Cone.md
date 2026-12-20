---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsmessung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Volatility Cone


## Kurzdefinition

- Graphen aus Minimum, Maximum und Durchschnitt der realisierten Volatilität über verschieden lange Fenster haben typischerweise Kegelform: kurze Fenster variieren stark, lange Fenster eng.
- Nach Burghart und Lane (1990) soll ein Volatility Cone die Spannweiten der Volatilitätserfahrung für verschiedene Handelshorizonte zeigen.

## Kernaussagen

- Solche Graphen dienen dazu, die Termstruktur der Volatilität zu zeigen, also wie wahrscheinlich die Volatilität über eine gesetzte Frist in eine gegebene Spanne fällt.
- Mit längerem Fenster laufen die Ergebnisse auf eine mittlere Volatilität zu.
- Wegen der Kegelform ist langfristige Volatilität oft leichter zu prognostizieren als kurzfristige.
- Volatilität ist eine durchschnittliche Schwankung. Über lange Fristen gleichen sich große und kleine Preisbewegungen aus.
- Das widerspricht der Erwartung, über lange Fristen sei die Schwankung größer als über kurze.
- Zur Vertiefung nennen die Autoren Galen Burghardt und Morton Lane, „How to Tell If Options Are Cheap“, Journal of Portfolio Management, Winter 1990, Seiten 72–78.
- Der Cone für MSFT aus den vier Jahren bis zum 30. April 2007 verwendet den Schluss-zu-Schluss-Schätzer, ein anderer Schätzer wäre ebenso zulässig, über nicht überlappende Fenster von 20, 40, 60, 120 und 240 Handelstagen.
- Große Bewegungen werden auf langen Horizonten herausgemittelt; zugleich trifft der Stichprobenfehler kurze Messperioden dramatischer, Tabelle 2.3.
- Überlappende Daten liefern mehr Information aus derselben Preisreihe, induzieren aber künstliche Korrelation und verzerren die Volatilitätsschätzungen.
- Hodges und Tompkins (2002) multiplizieren die Varianz überlappender Teilreihen mit m = 1 / (1 − h/n + (h² − 1)/(3n²)), wobei h die Länge der Teilreihe und n = T − h + 1 ist; für 60-Tage-Fenster aus 1.006 Punkten ist der Faktor 1,06 und auf die Volatilität etwa 1,03.
- Mit dieser Korrektur werden rollierende Fenster brauchbar, und der Cone wird ein Handelswerkzeug.
- Die Tabellen Volatility Cones und Skew and Kurtosis Cones erzeugen aus historischen Daten verschiedene Kegel der Volatilität, der Schiefe und der Kurtosis.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Bei Aktien und vielen Futures dominiert die Nachricht die Projektion der realisierten Volatilität; die Implizite wird deshalb mit der historischen Cone-Verteilung verglichen.
- 35 Prozent Einmonats-Implizite im 90. Perzentil der Einmonatsvolatilität der vergangenen zwei Jahre können einen vernünftigen Verkaufsplan tragen; ein Verkauf, weil GARCH 20 Prozent prognostiziert, wiegt weniger.
- Der Cone setzt realisierte Volatilität, implizite Volatilität und ihre Spanne in die Historie; der aktuelle Gesamtmarkt bleibt eine zusätzliche Prüfung, und die implizite-zu-realisierte Spanne des Index kann die Benchmark für den gesuchten Edge aller Trades sein.
- Citigroup bei 39 Prozent implizit und 26 Prozent realisiert bietet prozentual nicht viel mehr Edge als der S&P 500 bei 24 Prozent implizit und 18 Prozent realisiert.
- Cones lassen sich auch aus den anderen Volatilitätsschätzern bauen.
- Ein Positionstrader kann mit einem kontextbereinigten Cone warten, bis die Volatilität die Hochs erreicht, und muss nicht ständig eine Position halten; der Edge soll klar, messbar und verständlich sein.
- Abbildung 14.6 verwendet den Volatility Cone, um die aktuelle Lage in einen historischen Zusammenhang zu stellen.

## Regeln und Kriterien

- Die historischen Kurse für diese Kegel beginnen vier Jahre vor dem Enddatum.

## Risiken und Grenzen

- Langfristige Optionen haben größeres Vega. Ein Fehler von zwei oder drei Punkten bei langer Laufzeit kann mehr wirken als ein Fehler von fünf oder sechs Punkten bei kurzer Laufzeit.
- Für Market Maker ist der Cone oft ärgerlich, weil sie die Implizite auf dem Weg nach oben bereits verkauft haben, wenn der Cone ein historisches Hoch meldet, und dieses Hoch dann kein guter Eindeckzeitpunkt ist.

## Beispiele

- Beim S&P 500, 2001 bis 2010, lag über alle Zweiwochefenster das Minimum bei etwa 5 Prozent, das Maximum knapp über 100 Prozent und der Durchschnitt bei etwa 18 Prozent.
- Über alle 300-Wochen-Fenster lagen Minimum, Maximum und Durchschnitt bei etwa 14, 24 und 19 Prozent.
- Gold-Futures und Bund-Futures 2001 bis 2010 zeigen über 2 bis 300 Wochen dieselbe Verengung zum Mittel.
- Tabelle 4.1, MSFT: 20-Tage-Volatilität Maximum 0,465, 75 Prozent 0,213, Median 0,159, 25 Prozent 0,123, Minimum 0,062; 40 Tage 0,352, 0,213, 0,172, 0,149, 0,096; 60 Tage 0,287, 0,225, 0,169, 0,147, 0,091; 120 Tage 0,258, 0,200, 0,181, 0,161, 0,136.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 251 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-036-p251-p251|S. 251]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 283 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-047-p283-p283|S. 283]]

## Verwandte Themen
