---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Systementwicklung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Transaktionskostenmodell


## Kurzdefinition

- Im ETF-Trick bestehen die Transaktionskosten aus einem Kostensatz je Dollar Umsatz, den daraus berechneten Rebalancing- und Spread-Kosten sowie ansetzbaren Margin- und Finanzierungskosten.
- Die Transaktionskosten eines Assets sind die mit einem horizonspezifischen Faktor skalierte Quadratwurzel aus der absoluten Änderung seiner Kapitalallokation.

## Kernaussagen

- Tau i ist der Kostensatz für einen Dollar Umsatz in Instrument i.
- Im Beispiel beträgt dieser Satz einen Basispunkt.
- Die Rebalancing-Kosten werden nicht in den Investitionswert K eingebettet.
- Im Code lassen sich diese Kosten als negative Dividende behandeln.
- Kauf oder Verkauf einer Einheit des virtuellen ETF wird mit den Kosten belastet, die dem Kreuzen seines Bid-Ask-Spreads entsprechen.
- Transaktionskostenfunktionen sind nicht notwendig linear.
- Nichtlineare Kosten kann die Strategie anhand der angegebenen Größen simulieren.
- Die Carry-Variable kann neben Dividende oder Kupon auch Marginkosten oder Finanzierungskosten belasten.
- Die Serie eines investierten Dollars berücksichtigt den Implementation Shortfall.
- Die Kostenfunktion τ[ω] darf jede funktionale Form annehmen.
- Die als Beispiel verwendete Form ist ohne Beschränkung der Allgemeinheit die Summe der mit cn,h skalierten Quadratwurzeln der absoluten Allokationsänderungen.
- Im ersten Horizont ist τ1 die Summe von cn,1 mal der Quadratwurzel aus dem absoluten Abstand zwischen ωn,1 und der Anfangsallokation ω*n.
- Ab dem zweiten Horizont ist τh die Summe von cn,h mal der Quadratwurzel aus dem absoluten Abstand zwischen ωn,h und ωn,h−1.
- τ[ω] ist ein Vektor der Länge H.
- Der Vektor Ch = {cn,h} bestimmt die relativen Transaktionskosten der Assets und ändert sich mit dem Horizont h.
- Die erwarteten Investmentrenditen sind r = diag[μ′ω] − τ[ω].
- Die Kosten sind unstetig, ändern sich mit h und sind in r eingebettet.
- Eine Lösung wird auch bei unstetigen Kostenfunktionen gefunden, ohne analytische Eigenschaften der Zielfunktion zu verwenden.
- In den Beispiel-Backtest-Codes sind keine Transaktionskosten enthalten, obwohl sie für einen aussagekräftigen Backtest entscheidend sind.
- Die Transaktionskosten von Forex sind stark venue-abhängig, weil die Bid-Ask-Spreads desselben Währungspaars zwischen den Plätzen erheblich variieren, und sie müssen im Backtest berücksichtigt werden.
- Hard to borrow kann beim Leerverkauf heißen, dass der Leerverkäufer dem Aktienverleiher Zinsen zahlt, statt wie im Normalfall Zinsen zu erhalten.
- Die Dezimalisierung der US-Aktienpreise verengte die Bid-Ask-Spreads drastisch, sodass Pair-Trader, die wie Market Maker agieren, auch geringere Market-Making-Gewinne erzielen (Serge, 2008).
- Handelskosten im Regeltest umfassen Brokerprovisionen und Slippage.
- Slippage kommt vom Bid-Ask-Spread und davon, dass die Order den Preis beim Kauf nach oben und beim Verkauf nach unten schiebt.
- Sollen Regeln als eigenständige Strategien verglichen werden, sind die Kosten anzusetzen, weil häufige Umkehrsignale höhere Kosten verursachen als seltene Signale.
- Dient der Test nur der Suche nach prognosestarken Signalen, können Kosten den Wert einer häufig umkehrenden Regel verdecken.
- In den Studien dieses Buches wurden keine Handelskosten angesetzt, weil das Ziel Regeln mit Prognosekraft waren und nicht Regeln für den eigenständigen Handel.

## Funktionsweise

- Zu einem Roll- oder Anpassungstermin werden je Instrument der alte Absolutbestand mal Schlusskurs und der neue Absolutbestand mal den nächsten Eröffnungskurs addiert, mit Punktwert und Kostensatz multipliziert und über die Instrumente summiert.
- Die Kosten für Kauf oder Verkauf einer Einheit des virtuellen ETF sind die Summe über den absoluten vorherigen Bestand mal Schlusskurs mal Punktwert mal Kostensatz.
- Der Punktwert ist der Dollarwert eines Punktes und schließt den Wechselkurs ein.
- Die Zahl handelbarer Korbeinheiten ist das Minimum der Quotienten aus Volumen und absolutem vorherigem Bestand und wird damit vom am wenigsten aktiven Glied bestimmt.
- Die Kosten gehen in den Zähler der Sharpe Ratio ein, weil sie von den erwarteten Überschussrenditen abgezogen werden.
- Für jede diskrete Trajektorie werden die Transaktionskosten über die Horizonte hinweg bewertet, bevor die Sharpe Ratio verglichen wird.
- Kauf oder Verkauf verursacht Transaktionskosten, die den anzulegenden Betrag senken. In der Portfolioselektion ließ sich das ignorieren, weil die Kosten unabhängig davon anfallen, was gekauft wird. Bei der Revision gilt das nicht.
- bi und si sind die Kauf- und Verkaufstransferkosten des i-ten Assets und werden der Bequemlichkeit halber proportional angenommen. Für Cash gilt b0 gleich s0 gleich 0.
- tc und tg sind die Steuersätze auf gewöhnliches Einkommen und auf Kapitalgewinne. Die Rendite ri ist die Bardividendenrendite rc,i plus die Kursgewinnrendite rg,i.
- Das Cashkonto am Jahresende ist β0 gleich α0 plus der Summe rc,i mal αi, multipliziert mit (1 minus tc). Der Bestand im i-ten Risikoasset vor der Revision ist βi gleich (1 plus rg,i) mal αi.
- Die Budgetnebenbedingung lautet: die Summe der Bestände nach der Revision γi ist gleich der Summe der Bestände βi minus der Summe von δi mal bi plus ωi mal [si plus (1 plus rg,i) hoch minus 1 mal (rg,i minus si minus rg,i mal si) mal tg].
- Die Zielfunktion maximiert die Summe (1 plus µi) mal γi minus λ mal der Doppelsumme γi mal γj mal Cij, bei nichtnegativen Beständen und ohne gleichzeitigen Kauf und Verkauf desselben Titels.

## Voraussetzungen

- Die Renditen sind je Horizont multivariat normal und über die Zeit unabhängig, aber nicht identisch verteilt.

## Anwendung im Trading

- Das Problem betrifft besonders große Asset Manager, weil übermäßiger Turnover und Implementation Shortfall die Profitabilität ihrer Strategien entscheidend schmälern können.
- Anders als bei Garleanu und Pedersen (2012) wird nicht vorausgesetzt, dass die Renditen aus einer identisch und unabhängig verteilten Normalverteilung stammen.

## Regeln und Kriterien

- Für jeden Wechsel in 90-Tage-Treasury-Bills oder aus ihnen heraus werden 20 Basispunkte Transaktionskosten abgezogen.
- Die Zahl dieser Transaktionen pro Jahr reicht von 0,33 bei REITs bis 1,08 bei High-Yield-Anleihen.
- Ein Formationszeitraum von zwölf Monaten soll die Transaktionskosten und zugleich das Risiko von Data Snooping begrenzen.
- Momentum auf Branchen oder Sektoren eng verwandter Branchen hat erheblich niedrigere Transaktionskosten als Einzelaktienmomentum und ist viel leichter umzusetzen, nach Moskowitz und Grinblatt (1999).

## Risiken und Grenzen

- Werden die Rebalancing-Kosten in den Investitionswert eingebettet, erzeugt das Shorten des Spreads beim Anpassen der Gewichte fiktive Gewinne.
- Die Handelszeiten der Bestandteile stimmen nicht exakt überein, deshalb ist der Spread nicht immer zum letzten veröffentlichten Kurs und ohne Latenzrisiko handelbar.
- Zusammen mit den unstetigen, horizonspezifischen Kosten ist die Aufgabe kein konvexes quadratisches Programm.
- Der Preis dieser allgemeinen Kostenfunktionen ist ein extrem hoher Rechenaufwand, vergleichbar mit der Bewertung aller Wege im Problem des Handlungsreisenden.
- Die Backtests dieses Buchs enthalten keine Transaktionskosten, weil diese empfindlich von der genauen Ausführungsmethode und vom genauen Aktienuniversum abhängen.
- Ein Backtest einer Aktienpaar-Strategie auf Trade- oder Quote-Preisen ist unrealistisch, wenn nicht nur 100 Stück gehandelt werden oder erhebliche Transaktionskosten angesetzt werden.
- Market Orders auf beiden Seiten, nachdem das Signal von den NBBO-Preisen kam, können erheblichen Slippage erzeugen.
- In der Open-to-Close-Variante des linearen Long-Short verdoppeln sich die Transaktionskosten gegenüber einmal täglichem Handel, weil zweimal am Tag gehandelt wird; auch diese Kosten fehlen im Backtest.
- Die Backtests dieses Buches setzen keine Transaktionskosten an. Die Kosten hängen empfindlich von der Ausführungsmethode und vom Aktienuniversum ab.
- Ein Paar-Backtest auf Trade- oder Quote-Preisen ist unrealistisch, wenn die NBBO-Größe wie bei AAPL oft nur 100 Aktien beträgt, außer es werden nur 100 Stück gehandelt oder erhebliche Kosten angesetzt.
- Market Orders auf beiden Beinen nach einem NBBO-Signal können erheblichen Slippage erzeugen. Die praktische Antwort sind Limit Orders mit Teilausführung und aktiver Nachsteuerung.
- Die Intraday-Variante des linearen Long-Short-Modells verdoppelt die Transaktionskosten gegenüber einem Handel pro Tag. Diese Kosten stecken nicht in den berichteten Renditen.
- MOO-, LOO-, MOC- und LOC-Fills liegen am Open oder Close der Primärbörse, der Backtest nutzt aber konsolidierte Eröffnungen und Schlüsse. Die tatsächlichen Renditen sind deshalb gewöhnlich niedriger.
- Ein mit Gewinn verkauftes Asset unterliegt der Steuer und senkt die reinvestierbaren Mittel. Eine leicht unterlegene Position zu halten kann wünschenswert sein, wenn die Kapitalertragsteuer jeden Vorteil aufzehrt.
- Die Modelle enthalten Steuern und Transaktionskosten, aber keine Informationskosten. Ohne Informationskosten könnte fortlaufend revidiert werden. Wie oft eine Revision zu prüfen ist, bleibt offen.
- Die Märkte für Wertpapiere sind hinsichtlich der Transaktionskosten verhältnismäßig effizient. Für alternative Anlagen gilt das nicht ebenso, und die individuelle Steuer- und Haltedauerstruktur erschwert die Renditeschätzung aus einem allgemeinen Index.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 343–362 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-019-p343-p362|S. 343–362]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 134–153 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-008-p134-p153|S. 134–153]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 495–514 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-027-p495-p514|S. 495–514]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]

## Verwandte Themen
