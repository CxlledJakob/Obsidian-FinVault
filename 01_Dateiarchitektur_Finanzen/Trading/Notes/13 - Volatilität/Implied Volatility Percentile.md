---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Optionsvolatilität"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Implied Volatility Percentile


## Kurzdefinition


## Kernaussagen

- Eine Einmonats-Implizite von 35 Prozent zu verkaufen, weil dieser Wert im 90. Perzentil der Einmonatsvolatilität der letzten zwei Jahre liegt, kann die Grundlage eines vernünftigen Handelsplans sein.
- Dieselbe 35 Prozent zu verkaufen, weil ein GARCH-Modell 20 Prozent realisierte Volatilität prognostiziert, ist weniger vernünftig; die Punktprognose wiegt weniger als die mögliche Verteilung der Ergebnisse.
- Der Volatility Cone setzt die aktuelle realisierte Volatilität, die implizite Volatilität und die Spanne dazwischen in den historischen Kontext der zu jedem Horizont erfahrenen Volatilitätsbereiche.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Ein Positionstrader kann mit einem kontextbereinigten Cone warten, bis die Volatilität die Hochs erreicht; Market Maker wollen ihre Positionen dort gewöhnlich abbauen.

## Regeln und Kriterien

- Die implizite-zu-realisierte Spanne des Index kann als Benchmark für den Edge dienen, der in allen Trades gesucht wird.
- Citigroups implizite Volatilität von 39 Prozent bei 26 Prozent realisierter Volatilität bietet prozentual nicht viel mehr Edge als die implizite Volatilität des S&P 500 von 24 Prozent bei 18 Prozent realisierter Volatilität.

## Risiken und Grenzen

- Der Cone stellt die Implizite in die Historie, nicht in den aktuellen Gesamtmarkt.
- Für Market Maker ist der Cone oft hinderlich: meldet er eine historisch hohe Implizite, sind sie sie gewöhnlich schon short, weil sie auf dem Weg nach oben verkauft haben, und ein Allzeithoch ist dann kein guter Zeitpunkt zum Eindecken.

## Beispiele

- Tabelle 4.1, MSFT, vier Jahre Schlusskurse bis 30. April 2007, nicht überlappende Schluss-zu-Schluss-Fenster: 20 Tage Maximum 0,465, 75-Prozent-Quantil 0,213, Median 0,159, 25-Prozent-Quantil 0,123, Minimum 0,062.
- Dieselbe Tabelle: 40 Tage 0,352, 0,213, 0,172, 0,149 und 0,096; 60 Tage 0,287, 0,225, 0,169, 0,147 und 0,091; 120 Tage 0,258, 0,200, 0,181, 0,161 und 0,136, jeweils Maximum, 75 Prozent, Median, 25 Prozent und Minimum.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]

## Verwandte Themen
