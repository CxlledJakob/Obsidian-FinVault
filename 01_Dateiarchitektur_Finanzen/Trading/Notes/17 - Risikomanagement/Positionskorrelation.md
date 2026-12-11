---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Positionskorrelation


## Kurzdefinition

- Die Korrelation der Positionen geht in das gemeinsame VaR ein: das Gesamt-VaR zweier Long-Positionen ist die Wurzel aus VaR1 zum Quadrat plus VaR2 zum Quadrat plus 2 ρ mal VaR1 mal VaR2.

## Kernaussagen

- Das Beispiel hält je 1 Million Dollar long in Cisco Systems und in Intel. Gerechnet wird das tägliche 5-Prozent-VaR aus Tages-Logrenditen vom 2. Januar 1991 bis 31. Dezember 1999.
- Drei Korrelationen werden verwendet: die Stichprobenkorrelation 0,473, die gemeinsam geschätzte konstante Korrelation 0,475 und die prognostizierte zeitvariable Korrelation 0,345 am Ursprung t gleich 2275.
- Die zugehörigen Gesamt-VaR betragen 57.117 Dollar, 58.180 Dollar und 57.648 Dollar. Die Spanne ist etwa 1.100 Dollar.
- Die Einzel-VaR betragen univariat 27.360 Dollar für Cisco und 38.840 Dollar für Intel, bei konstanter Korrelation 30.432 und 37.195 Dollar, bei zeitvariabler Korrelation 30.504 und 39.512 Dollar.
- Diversifikation bemisst sich nicht nach der Zahl der Positionen, sondern danach, wie verschieden die Risiken sind, die sie tragen; die Streuung von Junk Bonds über mehrere Branchen schützte nicht vor einem breiten Abschwung oder einer Kreditkontraktion.
- Schon zehn bis fünfzehn verschiedene Positionen genügen gewöhnlich, um das Portfoliorisiko auf ein akzeptables Niveau zu senken.
- Das gemeinsame Marktrisiko der Positionen lässt sich nicht wegdiversifizieren, aber durch den Verkauf von Index-Futures begrenzen; danach bleibt die relative Performance der eigenen Bestände gegenüber dem Markt.
- Insolvente Schuldtitel schwanken eher mit dem Fortschritt der Reorganisation als mit dem Gesamtmarkt und damit eher miteinander entlang dieses Verfahrens als mit den Aktien- und Anleiheindizes.
- Die Varianz eines Portfolios aus zwei Positionen mit Anteilen α ist αy² σy² + αx² σx² + 2 αy αx ρxy σy σx. Die Korrelation der Positionen bestimmt den gemeinsamen Term.
- In Kovarianzform ist das αy² V(Y) + αx² V(X) + 2 αy αx Cov(Y, X).

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Nach dem Einfaktor-Marktmodell bleiben zwischen den 13 Aktien große residuale Kreuzkorrelationen, darunter 0,45 zwischen Caterpillar und Alcoa und 0,48 zwischen General Motors und Ford.
- Im BARRA-Modell mit drei Branchenfaktoren ist die modellierte Korrelation innerhalb der Branche höher als die Stichprobenkorrelation. Caterpillar und Procter & Gamble korrelieren in der Stichprobe mit 0,1 und im angepassten Modell mit 0,6.
- Die zweite Hauptkomponente der fünf Monatsrenditen von IBM, Hewlett-Packard, Intel, J.P. Morgan Chase und Bank of America trennt die Technologiewerte von den Finanzwerten und wird als Branchenkomponente gelesen. Die erste ist eine ungefähr gleich gewichtete Marktkomponente.
- Der Kauf der nachrangigen Anleihen der Bank of New England und der gleich große Leerverkauf der Aktie stellt die beiden Positionen gegeneinander: Bei Insolvenz wird die Aktie wertlos und gleicht den Anleiheverlust mindestens aus, bei einer überraschenden Erholung steigt die Anleihe prozentual voraussichtlich stärker, und bei einem Tausch in Aktien würde die Aktie durch die Verwässerung fallen, während die Anleihe von der Tauschprämie profitierte.
- Bei den Aktien X und Y erzwingt die Rechnung mit nur zwei Marktzuständen je Position eine Korrelation von 1. Die gemeinsame Varianz ist 9.000.000 + 250.000 + 2 mal 1.500.000 = 12.250.000, der Kovarianzterm geht also voll ein.
- Dieselbe Streuung auf beide Positionen senkt die Varianz gegenüber einem verdoppelten Einsatz nur in X, 36.000.000, und senkt zugleich den erwarteten Gewinn von 2.000 auf 1.500 Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-031-p571-p590|S. 571–590]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-012-p210-p229|S. 210–229]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 552–571 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-030-p552-p571|S. 552–571]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 343–362 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-019-p343-p362|S. 343–362]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-020-p362-p381|S. 362–381]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 381–400 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-021-p381-p400|S. 381–400]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 419–438 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-023-p419-p438|S. 419–438]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 438–457 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-024-p438-p457|S. 438–457]]

## Verwandte Themen
