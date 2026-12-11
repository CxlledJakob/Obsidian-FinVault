---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Risikoadjustierte Kennzahlen"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Sortino Ratio


## Kurzdefinition

- Die Sortino Ratio setzt die Überschussrendite ins Verhältnis zum Abwärtsrisiko und bestraft Aufwärtsvolatilität nicht. Sie ist der Sharpe Ratio ähnlich, nutzt aber die Downside-Semivarianz statt der gewöhnlichen Standardabweichung.
- Bloomberg definiert die Sortino Ratio als Rendite-Risiko-Maß, das gute und schlechte Volatilität in der Sharpe Ratio unterscheidet.
- Sie misst, wie effizient ein Fonds auf risikobereinigter Basis ist, statt nur auf absoluter Performance. Je höher die Ratio, desto größer die Rendite je Einheit Abwärtsvolatilität.
- Die Ratio ist der annualisierte Durchschnitt der Monatsrenditen des Vorjahres minus die Rendite einer risikofreien Anlage, geteilt durch die Downside-Abweichung desselben Zeitraums.

## Kernaussagen


## Funktionsweise

- Die Formel lautet S gleich (R minus Rf) geteilt durch Sigma d. R ist die Fondsrendite, Rf der risikofreie Satz, Sigma d die Standardabweichung nur der negativen Überschussrenditen.
- Die Downside-Semivarianz ist die Standardabweichung, berechnet allein mit den negativen Renditen. Das Maß erfasst Überschussrendite je Einheit Abwärtsrisiko.
- Eine Variante ersetzt den risikofreien Satz durch die Mindestakzeptanzrendite und misst das Risiko als Unterschreitung dieser geforderten Rendite. Montier hält das für ein halbwegs brauchbares Maß des geschaffenen Mehrwerts.

## Voraussetzungen


## Anwendung im Trading

- Weil Kapitalerhalt zentral ist, ist das Messen des Downsides eines Portfolios so wichtig wie das Kennen des Renditeprofils. Der Vorteil der Sortino Ratio ist, dass die Volatilität der Aufwärtstage entfällt.

## Regeln und Kriterien


## Risiken und Grenzen

- Wie die Sharpe Ratio unterstellt die Sortino Ratio eine Normalverteilung, obwohl nicht alle Renditen normalverteilt sind.
- Die Sortino Ratio ist über längere Renditezeiträume wirksamer.

## Beispiele

- Für den US-Markt seit 1953 liegt die Sharpe Ratio bei etwa 0,34 und die Sortino Ratio bei 0,46. Die Chance eines absoluten Verlusts gegenüber Cash ist kleiner, als die Sharpe Ratio nahelegt.
- Die rollierenden Fünfjahres-Sharpe- und Sortino-Ratios des S&P 500 zeigen zu verschiedenen Zeiten einen höheren Sortino-Wert für alle, denen Underperformance gegenüber Cash wichtig ist.
- Keine der beiden Varianten ist nach Montier höhere Mathematik, aber das Maß wird, soweit er sieht, nicht oft verwendet. Angesichts der Verlustaversion ergibt es deutlich mehr Sinn als die übliche Sharpe Ratio.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-007-p115-p134|S. 115–134]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-026-p476-p495|S. 476–495]]

## Verwandte Themen
