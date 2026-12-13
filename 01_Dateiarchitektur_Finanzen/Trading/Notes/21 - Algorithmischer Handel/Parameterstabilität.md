---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Parameterstabilität


## Kurzdefinition

- Instabilität heißt hier, dass kleine Änderungen der prognostizierten Renditen oder einzelner Matrixeinträge ganz andere Portfolio-Lösungen erzeugen.

## Kernaussagen

- Kleine Abweichungen der prognostizierten Renditen lassen den Critical Line Algorithm sehr unterschiedliche Portfolios erzeugen, wie Michaud (1998) zeigt.
- Der Verzicht auf Renditeprognosen mildert die Instabilität, beseitigt sie aber nicht.
- Die Ursache der verbleibenden Instabilität ist die Inversion einer schlecht konditionierten Kovarianzmatrix.
- Ein vollständiger Graph verstärkt kleine Schätzfehler zu falschen Lösungen.
- Fehlende Hierarchie lässt Gewichte frei variieren und ist eine Wurzel der Instabilität des Critical Line Algorithm.
- Hierarchical Risk Parity stellt die Stabilität der Gewichte wieder her, und die Lösung ist konstruktionsbedingt intuitiv.
- Robustheit, Anschaulichkeit und Flexibilität von Hierarchical Risk Parity folgen daraus, dass keine Kovarianz-Invertierbarkeit verlangt wird.
- Für einen gegebenen Momentumindikator gibt es gewöhnlich verschiedene Einstellungen für verschiedene Märkte und gewöhnlich verschiedene Einstellungen für verschiedene Zeitebenen desselben Marktes.
- Die für die jüngsten Daten eines Marktes und einer Zeitebene gefundenen besten Einstellungen ändern sich.
- Momentumtrends wechseln von niedriger Volatilität mit relativ seltenen Momentumumkehren zu hoher Volatilität mit relativ häufigen Momentumumkehren.
- Gelegentlich werden die Indikatoreinstellungen angepasst, damit sie die jüngste Momentumvolatilität abbilden.
- Sind nach einer Änderung von Trendgeschwindigkeit und Volatilität die früher besten Einstellungen nach einigen Momentumzyklen nicht mehr optimal, kann die Lookback-Periode verkürzt oder vergrößert werden.
- Hat man einen Indikator und einen Einstellungssatz gewählt, bleibt man dabei, bis ein sehr zwingender Grund zur Änderung vorliegt.
- Dieselben zuvor nützlichen Einstellungen blieben über die folgenden Monate nützlich, bis der Aufwärtstrend stärker und die Korrekturen in Zeit und Preis kleiner wurden und der Indikator die Oversold-Zone nicht mehr erreichte.
- Nach einigen weiteren Oszillationen ohne Erreichen der Oversold-Zone auf den Korrekturen würde man wahrscheinlich auf eine kürzere Lookback-Periode wechseln.
- Die mathematische Optimalität der Kelly-Allokation über das Gesamtportfolio setzt voraus, dass die erwarteten Renditen und die Volatilitäten der Strategien unverändert bleiben.
- Nach einem jüngeren schweren Drawdown ist zweifelhaft, ob diese Erwartungen noch gelten; die Erfahrung bevorzugt dann Kelly auf jede Strategie einzeln.
- Indikatoren nutzen Parameter, etwa die Länge eines gleitenden Durchschnitts; Handelsplattformen erlauben, sie zur Maximierung der Performance auf dem gewählten Datensatz zu variieren, was Optimierung heißt.
- Die Berechnungsperiode eines Oszillators kann für ein bestimmtes Symbol optimiert werden, um das beste Timing für Ein- und Ausstiege zu erhalten.
- Bei den wöchentlichen AT&T-Verlusten bleiben die Schätzungen von ξ über Schwellen, die zwischen 20 und 150 Überschreitungen liefern, ungefähr konstant um 0,2.
- Die Unsicherheit über ξ, gemessen an einem symmetrischen 95-Prozent-Intervall aus dem Standardfehler, nimmt ab, wenn die Schwelle gesenkt oder die Zahl der Schwellenüberschreitungen erhöht wird.
- Die Punktschätzungen des 99-Prozent-Value-at-Risk bleiben über diese Schwellen bemerkenswert konstant um etwa 12 %. Der 99-Prozent-Expected-Shortfall variiert mäßig und folgt im Wesentlichen der Variabilität von ξ.
- Verschiedene Schwellen führen bei den AT&T-Wochenverlusten nicht zu drastisch verschiedenen Schlüssen über ξ, den 99-Prozent-Value-at-Risk und den Expected Shortfall.

## Funktionsweise

- Der Nutzer kann Nebenbedingungen einführen oder den Baum verändern, ohne die Suche des Algorithmus zu gefährden.
- Werden die Parameter in einem gleitenden Lookback-Fenster dynamisch optimiert, sind sie keine festen Eingaben. Sie passen sich fortlaufend an, und der Data-Snooping-Bias bezüglich dieser Parameter entfällt.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Liefert die Optimierung keinen sanften Gipfel, sodass ein Parameter über einen Bereich von Einstellungen wirksam ist, ist die Strategie garantiert nicht robust.
- Fällt die Performance bei jeder Parameterwahl außer der optimalen so stark, dass sie inakzeptabel wird, leidet das Modell sehr wahrscheinlich unter Data-Snooping-Bias.
- Kleine Änderungen der Parameter und Bedingungen dürfen die Out-of-Sample-Performance nicht drastisch verändern.
- Das Handelskapital über verschiedene Parameterwerte und Bedingungssets zu teilen mittelt über die Parameter und hält die echte Performance näher am Backtestergebnis.
- Oft ist eine Entscheidung aus einem Mittel über verschiedene Parametersätze besser als die Wahl des einen Satzes mit der besten Backtest-Performance.
- Eine Optimierung auf dem Trainingsset senkt oft die Performance auf dem Testset. Gewählt wird dann ein Satz mit guter, nicht unbedingt bester Performance auf beiden Mengen.

## Risiken und Grenzen

- CLA-Allokationen reagieren erratisch auf idiosynkratische und auf gemeinsame Schocks.
- Das Inverse-Varianz-Portfolio senkt nach einem Schock die betroffene Anlage und verteilt das Exposure auf alle übrigen, sodass deren Gewichte unabhängig von der Korrelation wachsen.

## Beispiele


## Unterschiedliche Quellenpositionen

- Kolanovic und Koautoren (2017) finden, dass Hierarchical Risk Parity Volatilitätsziele besser trifft als Mean-Variance-Portfolios, und bestätigen die Robustheit in Simulationsstudien.
- Raffinot (2017) bezeichnet hierarchisch geclusterte Portfolios als robust.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 248–267 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-014-p248-p267|S. 248–267]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-016-p286-p305|S. 286–305]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]

## Verwandte Themen
