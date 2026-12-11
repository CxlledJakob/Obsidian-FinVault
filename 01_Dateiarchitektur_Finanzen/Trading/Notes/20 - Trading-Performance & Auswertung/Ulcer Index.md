---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Risikoadjustierte Kennzahlen"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Ulcer Index


## Kurzdefinition

- Der Ulcer Index ist ein alternatives und möglicherweise überlegenes Risikomaß, das die Größe der Equity-Rücksetzer betrachtet, die die Sharpe Ratio nicht direkt berücksichtigt.
- Die Standardabweichung, das von der Sharpe Ratio verwendete Risikomaß, berücksichtigt die Abfolge von Gewinn- und Verlustperioden nicht.
- Der Ulcer Index wurde 1987 von Peter G. Martin entwickelt (Martin und McCann, 1987) und heißt so wegen der Sorge, die er bei Portfolio-Manager und Anleger auslöst.

## Kernaussagen

- Die mittlere Rendite geteilt durch den Ulcer Index wird neben der Sharpe Ratio und dem Profit Factor als mögliches Performancemaß genannt.
- Die Stichprobenverteilung dieses Verhältnisses unterscheidet sich von der Stichprobenverteilung des Mittelwerts.
- Das Verhältnis der mittleren Rendite zum Ulcer Index kann einen lang gezogenen rechten Schwanz haben. Die Verfahren für die Stichprobenverteilung des Mittelwerts können dafür nur begrenzt taugen.
- Der Logarithmus des Verhältnisses verkürzt den rechten Schwanz und mildert diese Grenze.

## Funktionsweise

- Er ähnelt der Drawdown-Abweichung, bindet aber die Dauer ein, indem je Periode die negative Rendite unter dem vorherigen Hoch, der High-Water-Mark, gewählt wird.
- Die Formel ist die Wurzel aus der Summe der quadrierten Drawdowns seit dem vorherigen Hoch, geteilt durch n. Lange, tiefe Drawdowns wirken stark, weil die Underperformance seit dem letzten Hoch quadriert wird.
- Das Maß hängt von der Frequenz der Zeitperiode ab und bestraft Manager, die lange brauchen, um frühere Hochs wieder zu erreichen; es berücksichtigt Tiefe und Dauer.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Im Beispiel ist der Ulcer Index die Wurzel aus 898,44 geteilt durch 24 gleich 6,12. Die Martin Ratio, auch Ulcer Performance Index, ist (10,37 minus 0) geteilt durch 6,12 gleich 1,69.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 191–210 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-011-p191-p210|S. 191–210]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 476–495 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-026-p476-p495|S. 476–495]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]

## Verwandte Themen

- Die Definition des Ulcer Index steht bei Martin und McCann, The Investor's Guide to Fidelity Funds (1989), Seiten 75–79.
- Ein verwandtes Konzept, die Return-to-Retracement-Ratio, beschreibt Schwager in Schwager on Futures — Technical Analysis.
- Ohne Quadrieren entsteht der Pain Index, eng verwandt mit dem diskreten Zephyr Pain Index von Thomas Becker (2006): Summe der Drawdowns seit dem vorherigen Hoch geteilt durch n. Im Beispiel 95,98 geteilt durch 24 gleich 4,0, die Pain Ratio 10,37 geteilt durch 4,0 gleich 2,59.
- Pain Ratio und Martin Ratio bestrafen frühe High-Water-Marks, sodass ein späterer Peak günstiger ist. Die Lake Ratio gleicht frühe hohe Peaks zum Teil aus.
