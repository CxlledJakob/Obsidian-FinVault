---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Mikrostruktur"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-01
---

# Slippage


## Kurzdefinition

- Der durchschnittliche Slippage je Umschlag sind die Ausführungskosten eines Portfolioumschlags ohne Brokergebühren.
- Der Slippage je Umschlag sind die Ausführungskosten ohne Brokergebühren.
- Slippage entsteht durch den Bid-Ask-Spread und durch den Betrag, um den die Order des Anlegers den Preis schiebt, nach oben beim Kauf und nach unten beim Verkauf.

## Kernaussagen

- Slippage geht zusammen mit den Brokergebühren in die Dollar-Performance je Umschlag ein.
- Strategien scheitern oft an falschen Annahmen über Ausführungskosten.
- Slippage geht zusammen mit den Brokergebühren in die Dollar-Performance und in die Rendite auf die Ausführungskosten ein.
- Die Rendite auf die Ausführungskosten soll ein großes Vielfaches sein, sodass die Strategie eine schlechtere Ausführung übersteht.
- Die marktweise Auflösung einer am Geld liegenden Conversion oder Reversal zwingt dazu, jeden Kontrakt ungünstig zu handeln, zum Offer zu kaufen oder zum Bid zu verkaufen, und führt wahrscheinlich zu einem Verlust. Oft lässt sich die Position auf einmal zu einem fairen Preis gegen eine Gegenseite mit dem entgegengesetzten Pin-Risiko kreuzen, zu Even Money.
- Beinweises Ausführen birgt immer das Risiko einer adversen Preisänderung vor dem Abschluss. Wer zuerst Puts und den Basiswert kauft, kann den Call nicht mehr profitabel verkaufen, wenn die Callpreise fallen. Auch ein Börsenprofi kann Call-Kauf und Put-Verkauf für eine günstige synthetische Long-Position halten und den Basiswert danach billiger vorfinden als erwartet.
- Der Arbitragegewinn von 0,25 aus dem Unterschied 3,75 gegen 4,00 gilt nur, wenn Transaktionskosten ignoriert werden und alle Geschäfte wirklich zu diesen Preisen zustande kommen.
- Die synthetischen Futurespreise bei geschlossenem Future streuen von 133,20 bis 133,30, möglicherweise weil die Notierungen den Bid-Ask-Spread nicht abbilden oder nicht zeitgleich sind. Wäre der Future noch offen, läge er wahrscheinlich in dieser Spanne, und ein synthetischer Kauf oder Verkauf ist innerhalb dieser Spanne zu erwarten.
- Kann eine Firma kurzfristiges Geld nur über den Verkauf von Boxen aufnehmen, muss sie die Boxen wahrscheinlich unter dem theoretischen Wert verkaufen. Das erhöht die Kreditkosten. Margin und Transaktionskosten erhöhen sie weiter.
- Eine fehlbewertete Conversion oder Reversal ist klein und sehr kurzlebig. Daraus profitiert wahrscheinlich nur ein Berufshändler mit niedrigen Transaktionskosten und sofortigem Marktzugang.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Zu den Handelskosten im Regeltest gehören Brokerprovisionen und Slippage.
- Regeln mit häufigen Umkehrsignalen verursachen höhere Handelskosten als Regeln mit seltenen Signalen; das ist zu berücksichtigen, wenn sie als eigenständige Handelsregeln verglichen werden.
- Geht es nur darum, Signale mit Prognoseinformation zu finden, können Handelskosten den Wert einer häufig umkehrenden Regel verdecken.
- Die Regelstudien dieses Buches setzten keine Handelskosten an, weil sie Prognosekraft suchten und nicht eigenständige Handelsstrategien.

## Risiken und Grenzen

- Market Orders auf beiden Seiten, nachdem das Signal von den NBBO-Preisen kam, können erheblichen Slippage erzeugen. Stattdessen gehen Limit Orders auf eine oder beide Seiten, mit kleinen Teilmengen, vorübergehend ungedeckten Positionen und aktiver Storno- und Neueinreichung.
- Bei einer NBBO-Größe von oft nur 100 Aktien, wie bei AAPL, ist ein Backtest auf Trade- oder Quote-Preisen unrealistisch, außer die Strategie handelt nur 100 Stück oder setzt erhebliche Transaktionskosten an.
- Die Backtests enthalten keine Transaktionskosten. In der Intraday-Long-Short-Variante verdoppeln sie sich gegenüber der Fassung mit einem Handel pro Tag.

## Beispiele

- Dazu gehört der Verlust, der entsteht, wenn ein Wertpapier zu einem Fill-Preis über dem Mittelpreis im Zeitpunkt der Weitergabe an den ausführenden Broker gekauft wird.
- Ein Beispiel ist der Verlust aus einem Kauf zu einem Fill-Preis, der über dem Mittelpreis im Zeitpunkt der Order an den Broker liegt.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 286–305 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-016-p286-p305|S. 286–305]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]

## Verwandte Themen
