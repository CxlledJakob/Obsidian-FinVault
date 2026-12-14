---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Trendindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Moving Average Convergence Divergence


## Kurzdefinition

- Der MACD misst die Differenz zwischen zwei gleitenden Durchschnitten und wird gewöhnlich im Indikatorfenster als Histogramm aus senkrechten Balken dargestellt.
- Der MACD ist eine Form eines Trendabweichungsindikators.

## Kernaussagen

- Viele Trader stützen Momentumentscheidungen auf den MACD, und viele Systeme und Strategien sind um MACD-Signale und MACD-Muster gebaut.
- Stochastic und MACD liefern ungefähr dieselbe Momentuminformation, weil beide Preisindikatoren ungefähr dasselbe darstellen, eine Änderung der Rate-of-Change des Preistrends.
- Der Autor bevorzugt einen Indikator mit Overbought- und Oversold-Zonen, etwa den DTosc aus Stochastic und RSI oder einen Stochastic, doch der MACD oder ein anderer vertrauter Indikator kann ebenso nützlich sein.
- Der MACD, Moving-Average-Convergence-Divergence-Oszillator, wurde von Gerald Appel in den 1970er Jahren entwickelt.
- Er beobachtet zwei exponentiell gewichtete gleitende Durchschnitte und vergleicht die Linien.
- Die schnellere Linie ist die Differenz der exponentiell gewichteten Durchschnitte von 12 und 26 Tagen, genannt 12/26; die langsamere Linie ist der 9-Tage-Durchschnitt und wird manchmal Signallinie genannt.
- Kreuzt die schnelle Linie 12/26 über die langsame Linie 9, ist das ein bullisches Signal; kreuzt sie darunter, ist es bärisch.
- Auf Bloomberg erzeugt man den MACD mit MACD <GO>.
- Oszillatoren sind für sich nicht so kraftvoll wie ein Preischart oder die Trendanalyse und müssen mit anderen Indikatoren kombiniert werden.

## Funktionsweise

- Ein kürzerer Balken als der vorherige bedeutet eine engere Spanne zwischen den zwei gleitenden Durchschnitten und einen Verlust an Momentum.
- Entsteht ein Balken auf der anderen Seite der Mittellinie, auch Signallinie genannt, hat der schnellere gleitende Durchschnitt den langsameren nach oben oder unten gekreuzt.
- Eine bärische Momentumumkehr liegt vor, wenn ein Balken oberhalb der Mittellinie kürzer ist als der vorherige Balken.
- Eine bullische Momentumumkehr liegt vor, wenn ein Balken unterhalb der Mittellinie kürzer ist als der vorherige Balken.
- Jede dieser Lagen ist eine engere Spanne zwischen kürzerfristigem und längerfristigem Durchschnitt, also eine Abnahme des Momentums, und damit eine Änderung der Preis-Rate-of-Change.
- Gewöhnlich fällt diese Momentumänderung mit einer Änderung des Preistrends zusammen, manchmal nicht.
- Der MACD hat keine Overbought- und Oversold-Zonen; für Dual-Time-Frame-Momentum-Strategien genügt die Änderung der Balkenhöhe.
- Ein Trendabweichungsindikator wird berechnet, indem zwei einfache gleitende Durchschnitte verglichen werden, indem zwei exponentielle gleitende Durchschnitte verglichen werden, oder indem der Schlusskurs als Abweichung von einem gewichteten gleitenden Durchschnitt ausgedrückt wird.

## Voraussetzungen


## Anwendung im Trading

- Für den MACD sind die Regeln selbst abzuleiten: Zuerst wird festgelegt, welche Indikatoraktivität eine Momentumänderung ist, etwa ein höherer oder tieferer Histogrammbalken, und dann werden Regeln für die vier Lagen des Momentums der höheren Zeitebene gebildet.
- Nach dem Text wird der MACD am besten über Trendlinienverletzungen und über Kreuze der Overbought- und Oversold-Marken gedeutet.
- Der MACD auf dem Monatschart ist ein brauchbarer Ersatz für den KST und unterliegt dabei vielen Whipsaws.

## Regeln und Kriterien

- Weil der MACD keine Overbought- und Oversold-Zonen hat, wird auf eine Momentumumkehr gewartet, bevor ein Setup der höheren Zeitebene gilt.
- Ein kürzerer Bar von unterhalb der Signallinie ist die bullische MACD-Umkehr der höheren Zeitebene.
- Ein längerer Bar von oberhalb der Signallinie ist die bullische MACD-Umkehr der kleineren Zeitebene.
- Der Trailing-One-Bar-High der kleineren Zeitebene wird nur ausgeführt, solange das Momentum der höheren Zeitebene in der gesetzten Richtung bleibt.

## Risiken und Grenzen

- Signallinien-Kreuze gelten vielen als brauchbare Signale, besonders wenn die Parameter einen geglätteten Indikator ergeben. Mit den Standardwerten auf Tagescharts lösen sie zahlreiche Whipsaws aus.
- Ein Mega-Reverse-Divergence gibt es als Konzept nicht.

## Beispiele

- Am selben S&P-Tagesabschnitt wie beim Stochastic lag jede MACD-Momentumumkehr innerhalb eines Bars zur Stochastic-Umkehr.
- In einem starken Aufwärtstrend mit nur wenige Tage dauernden kleinen Korrekturen machte der MACD bullische und bärische Momentumumkehren innerhalb von ein oder zwei Bars zu jedem kleinen Preishoch und -tief.
- In diesem Aufwärtstrend der größeren Zeitebene wäre der MACD sehr wirksam gewesen, um Einstiegssignale zu identifizieren.
- Beim Wochen-EUR/USD machte der MACD am letzten Bar einen kürzeren Bar von unterhalb der Signallinie, die bullische Umkehr der höheren Zeitebene, in der Woche zum 20. Oktober.
- Drei Tagesbars nach dem 20. Oktober machte der Tages-MACD eine bullische Umkehr, einen längeren Bar von oberhalb der Signallinie. Am Folgetag wurde der Long einen Tick über dem Hoch des Vortags ausgeführt, solange das Wochenmomentum bullisch blieb.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 77–96 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 96–115 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-007-p115-p134|S. 115–134]]
- The New Trading For a Living.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-010-p172-p191|S. 172–191]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- The New Trading For a Living.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-018-p324-p343|S. 324–343]]

## Verwandte Themen
