---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Portfolioführung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Nettoexposure


## Kurzdefinition

- Der Nettomarktwert yport des Portfolios ist die Summe aus Stückzahl mal Kurs über alle ETFs und dient als Preis des Einheitsportfolios.
- Dollar-neutral bedeutet, dass der Marktwert der Long-Positionen dem Marktwert der Short-Positionen gleicht.
- Marktneutral bedeutet, dass das Beta des Portfolios gegenüber einem Marktindex nahe null ist.
- Beta misst dabei das Verhältnis der erwarteten Portfoliorendite zur erwarteten Rendite des Marktindex.

## Kernaussagen

- Ein marktneutraler Fonds besteht theoretisch aus 100 Prozent Long, ausgeglichen durch 100 Prozent Short im selben Markt. Das resultierende Exposure soll 100 Prozent Cash plus die Überschussrendite der Titelauswahl auf der Long- und der Short-Seite sein.
- Im Zahlenbeispiel heben sich Long und Short in UK-Aktien auf. Übrig bleibt ein Netto-Long von 10 Prozent in japanischen Aktien, 70 Prozent Long gegen 60 Prozent Short, mit einer Allokationswirkung von −0,68 Prozent.
- Ein 130/30-Fonds hält 130 Prozent Long gegen 30 Prozent Short und behält damit ein Netto-Marktexposure. Im Beispiel bleibt die Benchmark bei netto 100 Prozent UK-Aktien: 130 Prozent Long, 30 Prozent Short und 0 Prozent Cash.
- Das für die Attribution maßgebliche ökonomische Exposure einer Option wird über das Delta bestimmt und ändert sich laufend. Im Long-Call-Beispiel ist das Delta 50 Prozent, der ökonomische Wert 5.000 und der Optionsmarktwert 1.000, sodass 4.000 notionelles Cash die Differenz schließen.
- Bei einem Long Call liegt das Delta aus dem Geld unter 50 Prozent und geht tief aus dem Geld gegen null, am Geld bei etwa 50 Prozent und im Geld über 50 Prozent, tief im Geld gegen 100 Prozent, sodass die Option dann mit dem Underlying mitläuft.
- Risikokontrolle über Ereigniskorrelationen baut das Portfolio dollar-für-dollar long und short aus dollar-gematchten Teilportfolios von Aktiengruppen mit ähnlichen Event Betas.
- Täglich nachgeführte Liquiditätsschätzungen ändern die Größe der einzelnen Geschäfte und die Konzentration des Portfolios.
- Der Long-Short-Hedgefonds H hat Nettogewicht null: die Summe aller Long-Positionen wird genau durch die Summe der Short-Positionen ausgeglichen, und H erfüllt die Budgetgleichung. Er ist ein makroorientiertes Overlay.
- Besteht der Benchmark nur aus gehandelten Assets, gilt 1'v gleich 1, und der Geldmarktanteil des Indexfonds ist 0. Enthält der Benchmark den Geldmarkt, gilt 1'v gleich 1 minus dem Geldmarktanteil des Benchmarks, und der Geldmarktanteil von H ist 0.
- Bei θ gleich 0 liegt das Gewicht auf dem Kelly-Fonds, ohne Nachbildung des Benchmarks. Bei extrem hohem θ ist der Investor passiv und bildet den Index nach. Der Anteil θ geteilt durch (θ plus 1) ist das Gewicht der Benchmark-Nachbildung.
- Ein Geldmarkt-plus-Alpha-Benchmark hat kein direktes Risiko und damit keine Kombewegung mit den Assets. Die Allokation entsteht ohne Rücksicht auf diesen Benchmark.
- Der Vektor u gleich (ΣΣ') hoch minus 1 mal Σξ ist das systematische Exposure, die Betas, der Assets gegenüber dem Benchmark.

## Funktionsweise

- Hat das Einheitsportfolio nur eine Long- und eine Short-Position, heißt dieser Nettomarktwert gewöhnlich Spread.
- Die Strategie handelt Vielfache dieses Nettomarktwerts proportional zu dessen negativem Z-Score.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Ein dollarneutrales oder marktneutrales Portfolio braucht doppelt so viel Kapital oder Hebel wie ein reines Long- oder Short-Portfolio.
- Ob direktionale Trades oder dollarneutrale Pair-Trades möglich sind, hängt vom verfügbaren Kapital oder Hebel ab; niedriges Kapital spricht für direktionale Trades, hohes Kapital auch für marktneutrale.
- Bei einer long-short dollarneutralen Strategie ist die Benchmark ein risikoloser Titel; 10 Prozent Rendite sind dann recht gut gegenüber etwa 4 Prozent der dreimonatigen US-Treasury Bill zum Zeitpunkt des Schreibens.

## Risiken und Grenzen


## Beispiele

- Für EWA, EWC und IGE wird der Nettomarktwert mit dem ersten Johansen-Eigenvektor gebildet und hat eine Halbwertszeit von 23 Tagen.
- Event-Beta-neutrale Large-Cap-Portfolios dieser Bauart zeigten nach den Anschlägen 2001 nur alltägliche Bewertungsschwankung trotz dramatischem Marktverfall.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 248–267 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-014-p248-p267|S. 248–267]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-023-p419-p438|S. 419–438]]

## Verwandte Themen
