---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Trade-Auswertung"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-17
---

# Drawdown-Duration


## Kurzdefinition

- Die Drawdown-Dauer, Time under Water, ist die Zeit zwischen einem Höchststand und dem Moment, in dem der Gewinn den vorherigen Höchststand wieder übertrifft.
- Bacon nennt die Drawdown-Dauer Recovery Time: die Zeit, bis ein einzelner Drawdown oder der Maximum Drawdown wieder auf das Ausgangsniveau zurückgeholt ist.
- Die Maximum-Drawdown-Duration ist die längste Zeit, die die Equity-Kurve brauchte, um Verluste wieder aufzuholen.

## Kernaussagen

- Häufige Runs gleichen Vorzeichens erhöhen das Abwärtsrisiko, und die Time under Water ist eine Kennzahl für dieses Risiko.
- Der Ulcer Index bindet die Dauer ein, indem je Periode die negative Rendite unter dem vorherigen Hoch, der High-Water-Mark, verwendet wird. Lange und tiefe Drawdowns wirken stark, weil die Underperformance seit dem letzten Hoch quadriert wird.
- Dieses Vorgehen hängt von der Frequenz der Zeitperiode ab und bestraft Manager, die lange brauchen, um frühere Hochs wieder zu erreichen; es berücksichtigt Tiefe und Dauer zugleich.
- Pain Ratio und Martin Ratio bestrafen Manager mit frühem High-Water-Mark. Bei diesen Ratios ist ein späterer Höchststand günstiger als ein früher.
- Die Lake Ratio von Seykota (2003) verbindet Drawdown-Größe und Drawdown-Dauer: das Volumen der Täler der Performancekurve geteilt durch das Gesamtvolumen unter der kumulierten Rendite. Niedrigere Lake Ratios sind besser.
- Die Lake Ratio gleicht frühe hohe Peaks zum Teil aus, weil sie Dauer und Zeitpunkt der Peaks berücksichtigt.
- Das Talvolumen der Lake Ratio entspricht dem Pain Index. Die Peak Ratio ist die Inverse der Lake Ratio und liegt näher an den üblichen Rendite-Risiko-Ratios.
- Maximum Drawdown und Maximum-Drawdown-Duration fallen typischerweise nicht auf denselben Zeitraum.
- In Abbildung 2.1 läuft der längste Drawdown von etwa Februar 2001 bis etwa Oktober 2002, die Maximum-Drawdown-Duration beträgt also etwa 20 Monate.
- Neben der prozentualen Fallstrecke ist die Dauer ein wichtiger Faktor bei der Analyse des Drawdowns.

## Funktionsweise

- Die Dauer wird in Jahren gemessen.
- Die Time under Water wird zusammen mit der Drawdown-Reihe aus einer Renditefolge oder aus einer Dollar-Performance berechnet.
- Die Dauer des laufenden Drawdowns ist 0, wenn der Drawdown an diesem Tag 0 ist, sonst die Dauer des Vortags plus 1. Die maximale Drawdown-Dauer ist das Maximum dieser Reihe.
- Die High-Watermark zum Tagesende ist die bis dahin maximale kumulierte Rendite der Strategie.
- High-Watermark und Drawdown aus der Kurve der kumulierten Rendite sind gleichwertig zur Rechnung aus der Equity-Kurve, weil das Eigenkapital das Anfangskapital mal eins plus die kumulierte Rendite ist.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Als Kennzahl wird das 95-Prozent-Perzentil der Time-under-Water-Reihe berichtet.
- Modelle mit hoher Sharpe Ratio und kurzer maximaler Drawdown-Dauer werden bevorzugt, weil das fast automatisch sicherstellt, dass sie die Cross-Validation bestehen. Durchfallen tun sie nur auf den seltenen Drawdown-Perioden.
- Sehr wenige Trader, im Unterschied zu Investoren, ertragen eine Strategie, die zwei Jahre unter Wasser bleibt.
- Eine niedrige Sharpe Ratio zusammen mit einer langen Drawdown-Dauer zeigt, dass die Strategie nicht konsistent ist.
- Die lange Drawdown-Dauer macht es unwahrscheinlich, dass die Strategie eine Cross-Validation besteht.
- Strategien, deren maximale Drawdown-Dauer länger ist, als man selbst oder die Investoren aushalten können, lohnen den Backtest nicht.
- Als Faustregel gilt: dauert ein Drawdown vier Monate oder länger, ist eine hohe Sharpe Ratio unwahrscheinlich.
- Auch ohne veröffentlichte Zahlen lässt sich die Dauer an der Equity-Kurve schätzen.

## Risiken und Grenzen


## Beispiele

- Das Beispiel nennt 30 Prozent annualisierte Backtest-Rendite, eine Sharpe Ratio von 0,3 und eine maximale Drawdown-Dauer von zwei Jahren. Die hohe Durchschnittsrendite kann ein Zufall sein und wiederholt sich live wahrscheinlich nicht.
- Im Beispiel long IGE und short ein gleich großer Dollarbetrag SPY, vom Schluss des 26. November 2001 bis zum Schluss des 14. November 2007, beträgt die maximale Drawdown-Dauer 497 Handelstage.
- Abbildung 3.1 markiert an der Kurve der kumulierten Renditen diese Dauer von 497 Tagen zusammen mit einem maximalen Drawdown von 10,53 Prozent.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 50–52 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-004-p050-p052|S. 50–52]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 53–72 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-005-p053-p072|S. 53–72]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]

## Verwandte Themen
