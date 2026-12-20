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

# Treynor Ratio


## Kurzdefinition

- Die Treynor Ratio, Reward to Volatility, hat denselben Zähler wie die Sharpe Ratio, die Rendite über dem risikofreien Satz, im Nenner aber das systematische Risiko in Form des Betas: (rP minus rF) geteilt durch βP.

## Kernaussagen

- Ist das Portfolio voll diversifiziert und ohne spezifisches Risiko, erzeugen Treynor Ratio und Sharpe Ratio dieselbe Rangfolge.
- Die modifizierte Treynor Ratio setzt im Nenner das systematische Risiko σS gleich Beta mal Marktrisiko ein, (rP minus rF) geteilt durch σS, und liegt damit näher an der Form der Sharpe Ratio.
- In der Übersicht steht die Treynor Ratio als Reward to Volatility: Rendite über dem risikofreien Satz geteilt durch systematisches Risiko oder Volatilität. Sie wurde vor der Sharpe Ratio definiert und wird in der Praxis selten genutzt.
- Reward to Duration ist die Treynor Ratio für Rentenportfolios, wobei die modifizierte Duration das Beta als Maß des systematischen Risikos ersetzt: (rP minus rF) geteilt durch die modifizierte Duration.
- Das Duration-Beta ist die Duration des Portfolios geteilt durch die Duration der Benchmark und misst die Sensitivität gegenüber Renditeänderungen im Verhältnis zur Benchmark, analog zum Beta.

## Funktionsweise

- Treynors Maß ist (µi minus reiner Zins) geteilt durch bi. Die Linie im (Beta, Rendite)-Raum, reiner Zins plus (µi minus reiner Zins) geteilt durch bi, wird als charakteristische Linie des Wertpapiers oder Portfolios i bezeichnet. Siehe Treynor (1965) und Treynor und Mazuy (1966).
- Die Methode ähnelt der von Sharpe, nutzt aber die Security Market Line statt der Capital Market Line und kann deshalb einzelne Wertpapierpositionen ebenso bewerten wie Portfolios.
- Die Treynor Ratio misst die Überschussrendite je Einheit systematischen Risikos. Die Sharpe Ratio misst sie je Einheit Gesamtrisiko, der Standardabweichung.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Die Treynor Ratio ist durch MBA-Lehrpläne sehr bekannt und wird seltener genutzt, weil sie das spezifische Risiko ausblendet.
- Sharpe bevorzugte die Treynor Ratio, weil er den Mehrwert unvollständiger Diversifikation für vorübergehend hielt. Der Performance-Analyst kann spezifisches Risiko bei historischen Renditen nicht ignorieren.
- Die Genauigkeit der Rangfolge hängt teilweise von der in der Security Market Line enthaltenen Annahme ab, der bewertete Fonds wäre in einem ansonsten vollkommen diversifizierten Portfolio gehalten worden.
- Wie Sharpe- und Jensen-Maß ist das Treynor-Maß gegen Portfolios mit hohem Risiko verzerrt, weil es die Ungleichheit von Aufnahme- und Anlagezins und die resultierende Nichtlinearität von Security Market Line und Capital Market Line nicht anerkennt.

## Beispiele

- In der charakteristischen Linie lässt sich die relative Performance der Portfolios J und K erst beurteilen, nachdem diese Linien eingezeichnet sind. Die Richtung zunehmender Wünschbarkeit folgt der größeren Steigung.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 77–96 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-005-p077-p096|S. 77–96]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-007-p115-p134|S. 115–134]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-026-p476-p495|S. 476–495]]

## Verwandte Themen

- Die Appraisal Ratio, auch Treynor-Black-Ratio, von Treynor und Black (1973) teilt Jensens Alpha durch das spezifische Risiko und misst die um systematisches Risiko bereinigte Belohnung je Einheit spezifischen Risikos. Sie wird selten genutzt; Bacon hält sie für erwägenswert.
- Modified Jensen nach Smith und Tito (1969) teilt Jensens Alpha durch das systematische Risiko Beta und misst die systematisch bereinigte Rendite je Einheit systematischen Risikos. Die naheliegende Alternative teilt Alpha durch σS.
- Fama (1972) erweitert die Treynor Ratio in „Components of investment performance“ zu einer weiteren Zerlegung der Portfoliorendite.
