---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Risikomessung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Expected Shortfall


## Kurzdefinition

- Die dritte Auflage nimmt den Expected Shortfall, auch Conditional Value at Risk, zur Messung des finanziellen Risikos in das neu gefasste Kapitel 7 auf.
- Der Expected Shortfall ist der Erwartungswert der Verlustfunktion, gegeben dass der Value at Risk überschritten wird.
- Der Expected Shortfall heißt auch Conditional Value at Risk.
- Der Expected Shortfall zu einem gegebenen VaR ist der erwartete Verlust gegeben, dass der VaR überschritten wird.
- Der Conditional VaR heißt auch Expected Shortfall, Mean Expected Loss, Tail VaR und Tail Loss und berücksichtigt die Form des Randes.

## Kernaussagen

- Kapitel 7 gibt einen einheitlichen Zugang zum Value at Risk über eine Verlustfunktion und behandelt den Expected Shortfall, gleichbedeutend mit dem Conditional Value at Risk.
- Kapitel 7 behandelt Methoden zur Berechnung des Value at Risk und des Expected Shortfall einer Finanzposition, zusammen mit Extreme-Value-Theorie und Verteilungen mit schweren Rändern im Risikomanagement.
- Der tatsächliche Verlust kann größer als der VaR sein; der Expected Shortfall bewertet den Verlust gerade für den Fall, dass der VaR überschritten wird.
- Unter RiskMetrics ist die Verlustfunktion normalverteilt, sodass die bedingte Verteilung gegeben einer VaR-Überschreitung eine von unten gestutzte Normalverteilung ist.
- Für die Standardnormalverteilung X und die obere Schwanzwahrscheinlichkeit p ist E(X gegeben X > VaRq) = f(VaRq) / p, mit q = 1 minus p und f als Dichte von X.
- Für eine Logrendite mit bedingter Verteilung N(0, σ zum Quadrat von t) ist der Expected Shortfall ESq = [f(VaRq) / p] mal σt.
- Bei p = 0,05 ist VaR0,95 ungefähr 1,645 und f(VaRq) / p = 2,0627, also beträgt ES0,95 = 2,0627 σt.
- Bei p = 0,01 beträgt ES0,99 = 2,6652 σt.
- Conditional Value at Risk, auch Expected Shortfall, nutzt die tatsächliche Renditeverteilung, um den erwarteten Verlust eines Portfolios für den Fall zu bestimmen, dass ein Verlust eintritt.
- Expected Shortfall ist schwer zu berechnen, und die Ergebnisse sind nicht intuitiv eingängig.
- Der Autor kann mit den CVaR-Werten wenig anfangen und bevorzugt ein Boxplot, das auf einem Vergleichschart Medianrenditen, Interquartilsabstände und erwartete Extremwerte zeigt.
- Der VaR sagt nichts über die Form des Randes und nichts über die erwartete Verlustgröße jenseits des Konfidenzniveaus. In diesem Sinn ist er ein unbefriedigendes Risikomaß; interessanter ist der Conditional VaR.
- Historische Simulation, die keine Normalverteilungsannahme trifft, eignet sich besonders zur Berechnung des Conditional VaR.
- Die Conditional Sharpe Ratio ersetzt im Nenner der Reward-to-VaR-Ratio den VaR durch den Conditional VaR: (rP minus rF) geteilt durch CVaR. Ist der Expected Shortfall das Hauptanliegen, ist sie der Reward-to-VaR-Ratio vorzuziehen.

## Funktionsweise

- Ist die Logrendite bedingt N(μt, σ zum Quadrat von t), gilt ESq = μt plus [f(xq) / p] mal σt, wobei q = 1 minus p und xq das q-Quantil der Standardnormalverteilung ist.
- Für p = 0,01 wird daraus μt plus 2,6652 σt.
- Der empirische Expected Shortfall ist der Mittelwert aller Stichprobenwerte, die über dem empirischen Quantil x Dach q liegen.
- Für die verallgemeinerte Pareto-Verteilung mit 0 < ξ < 1 ist ESq = VaRq / (1 minus ξ) plus [ψ(η) minus ξ η] / (1 minus ξ).
- Der bedingte Exzess über den VaR ist [ψ(η) plus ξ mal (VaRq minus η)] geteilt durch (1 minus ξ).

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Für die negativen täglichen IBM-Logrenditen, in Prozent gerechnet, ist bei p = 0,01 das empirische Quantil 3,630 und der Expected Shortfall 5,097.
- Für die negativen IBM-Tageslogrenditen bei Schwelle 2,5 Prozent liefert riskmeasures der GPD die Expected Shortfalls 0,03162619, 0,05075390 und 0,09699565 zu den Wahrscheinlichkeiten 0,95, 0,99 und 0,999.
- Auf eine Position von 10 Millionen Dollar sind das 316.272 Dollar bei Schwanzwahrscheinlichkeit 0,05 und 507.576 Dollar bei 0,01.
- Dieselben Shortfalls aus dem pot-Befehl lauten 0,03162728, 0,05075740 und 0,09699513 zu denselben drei Wahrscheinlichkeiten.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 1–20 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-001-p001-p020|S. 1–20]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-002-p020-p039|S. 20–39]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-020-p362-p381|S. 362–381]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-021-p381-p400|S. 381–400]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 20–39 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-002-p020-p039|S. 20–39]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 172–191 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-010-p172-p191|S. 172–191]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-011-p191-p210|S. 191–210]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 248–267 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-014-p248-p267|S. 248–267]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 267–286 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-015-p267-p286|S. 267–286]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-016-p286-p305|S. 286–305]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 305–324 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-017-p305-p324|S. 305–324]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 324–343 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-018-p324-p343|S. 324–343]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 381–400 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-021-p381-p400|S. 381–400]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 419–438 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-023-p419-p438|S. 419–438]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-026-p476-p495|S. 476–495]]

## Verwandte Themen
