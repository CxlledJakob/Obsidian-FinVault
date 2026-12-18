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
aktualisiert: 2026-12-18
---

# Sortino Ratio


## Kurzdefinition

- Die Sortino Ratio setzt die Überschussrendite ins Verhältnis zum Abwärtsrisiko und bestraft Aufwärtsvolatilität nicht. Sie ist der Sharpe Ratio ähnlich, nutzt aber die Downside-Semivarianz statt der gewöhnlichen Standardabweichung.
- Bloomberg definiert die Sortino Ratio als Rendite-Risiko-Maß, das gute und schlechte Volatilität in der Sharpe Ratio unterscheidet.
- Sie misst, wie effizient ein Fonds auf risikobereinigter Basis ist, statt nur auf absoluter Performance. Je höher die Ratio, desto größer die Rendite je Einheit Abwärtsvolatilität.
- Die Ratio ist der annualisierte Durchschnitt der Monatsrenditen des Vorjahres minus die Rendite einer risikofreien Anlage, geteilt durch die Downside-Abweichung desselben Zeitraums.
- Die Sortino Ratio nach Sortino und van der Meer (1991) ist (rP minus rT) geteilt durch das Downside-Risiko σD.

## Kernaussagen

- In der Übersicht der Reward-to-Risk-Ratios gilt die Sortino Ratio als die passendste Downside-Risiko-Statistik: Rendite über dem risikofreien Satz geteilt durch das Downside-Risiko.
- M² für Downside-Risiko wird selten genutzt, ist aber nachweislich besser als die Sortino Ratio, weil die Ratio nur eine Rangfolge liefert und die risikoadjustierte Rendite den Vorsprung in Renditeeinheiten zeigt.
- Theoretisch lässt sich M² für jede Risikostatistik berechnen, nicht nur für Gesamtrisiko und Downside-Risiko.
- Bei Downside-Maßen soll die Mindestakzeptanz- oder Zielrendite zu den Anlagezielen und zur Strategie des Managers passen. Ein Fächer von Zielrenditen hat wenig Wert, wenn der Manager relative Rendite anstrebt.
- Im Kappa ist der Fall l gleich 2 die Sortino Ratio und der Fall l gleich 1 die Sharpe-Omega-Ratio.
- Die symmetrische Downside-Sharpe ist eng mit der Sortino Ratio verwandt, nach Sortino und van der Meer 1991 sowie Sortino und Price 1994.
- Die Sortino Ratio betrachtet nur das Abwärtsrisiko, hat nicht die zweiseitige Lesart der symmetrischen Kennzahl, und der Faktor Wurzel 2 tritt in ihr nicht auf.
- Das hier verwendete Abwärtsrisiko ist die Varianz der Verluste, gemessen von null und nicht vom Mittel.
- Die Benchmark null ist bequem; andere Bezugspunkte sind möglich.
- Ziemba nutzte das Maß zuerst mit Schwartz 1991 für überlegene Anlagen in japanischen Small Caps der späten 1980er-Jahre und schon in den 1970er-Jahren in Asset-Liability-Modellen als Verfehlen von Renditezielen.
- Die Sortino Ratio ersetzt im Nenner der Sharpe Ratio die Standardabweichung durch die Downside-Abweichung, weil die Sharpe Ratio Aufwärts- und Abwärtsvolatilität gleich behandelt. Sinclair zitiert Sortino und Price 1994.
- Die Formel ist (μ minus r) geteilt durch σ tief d, Gleichung 9.3. σ tief d ist die Downside-Abweichung, die Standardabweichung aller Verluste.

## Funktionsweise

- Die Formel lautet S gleich (R minus Rf) geteilt durch Sigma d. R ist die Fondsrendite, Rf der risikofreie Satz, Sigma d die Standardabweichung nur der negativen Überschussrenditen.
- Die Downside-Semivarianz ist die Standardabweichung, berechnet allein mit den negativen Renditen. Das Maß erfasst Überschussrendite je Einheit Abwärtsrisiko.
- Eine Variante ersetzt den risikofreien Satz durch die Mindestakzeptanzrendite und misst das Risiko als Unterschreitung dieser geforderten Rendite. Montier hält das für ein halbwegs brauchbares Maß des geschaffenen Mehrwerts.
- Sie führt Sharpe Ratio und Sharpe-Omega-Ratio fort, indem im Nenner das Downside-Risiko steht.
- Das Downside-Risiko ist die Wurzel aus der Summe von min(ri minus rT, 0) zum Quadrat, geteilt durch n. Alle positiven Renditen gehen als null ein. Die Mindestzielrendite kann der risikofreie Satz, die Benchmark oder eine andere vom Kunden gesetzte Schwelle sein.
- Weil positive Renditen ausgeschlossen sind, können wenige oder keine Beobachtungen unter dem Ziel liegen. Es müssen genügend Unterschreitungen vorliegen, damit die Rechnung aussagekräftig ist.
- Alternativ wird eine Verteilung an die Punkte angepasst und per Integral die Wahrscheinlichkeit von Renditen unter dem Mindestziel modelliert, nach Sortino und Satchell (2001), eine Art Semi-ex-ante-Analyse.
- Die Downside-Varianz ist das Quadrat des Downside-Risikos und das zweite untere partielle Moment LPM2(rT). Das Downside Potential ist der Mittelwert der Unterschreitungen und das erste untere partielle Moment LPM1(rT).
- In diesen Gleichungen steht immer die gesamte Beobachtungszahl n, unabhängig von der Zahl der Beobachtungen über oder unter dem Ziel.
- Loss- und Gain-Standardabweichung messen nur die Streuung der Renditen unter beziehungsweise über dem Ziel und teilen durch deren Anzahl. In der Performanceanalyse werden sie üblicherweise nicht verwendet.
- M² für die Sortino Ratio ist die Rendite eines Portfolios mit derselben Sortino Ratio beim Downside-Risiko der Benchmark: rP plus Sortino Ratio mal (σDM minus σD).
- Die Omega Excess Return, nicht verwandt mit der Omega Ratio, ist die Portfoliorendite minus 3 mal Style-Beta mal Downside-Varianz der Style-Benchmark. Die 3 ist willkürlich. Das Style-Beta ist das Downside-Risiko des Portfolios geteilt durch das der Style-Benchmark.
- Bacon bevorzugt M² für Sortino gegenüber der Omega Excess Return, analog zu seiner Bevorzugung der M²-Überschussrendite gegenüber der Differential Return.
- Anfang der 1980er Jahre entwickelte Frank Sortino eine relative Risikorelation auf Basis der unteren Semivarianz gegenüber einer Zielrendite. Er wollte sie mean-lower partial moment ranking ratio nennen. Geprägt wurde der Name Sortino Ratio.
- Die Ratio ist (µi minus rDTR) geteilt durch σD. DTR ist die gewünschte Zielrendite, früher MAR, minimum acceptable return.
- σD, die Downside-Abweichung oder untere Semivarianz, ist die Wurzel aus (1/n) mal der Summe von t gleich 1 bis n von (µt minus rDTR) zum Quadrat mal I(µt kleiner rDTR). Der Text definiert die Indikatorfunktion als I(x) gleich 1, wenn x größer oder gleich 0 ist, und I(x) gleich 0, wenn x kleiner 0 ist.
- Aufwärtsvarianz ist für Portfoliorenditen ein positives Ergebnis. Schädlich ist die Abwärtsabweichung gegenüber einer Zielrendite. Die Unterscheidung soll Risiko schärfer fassen als Volatilität.

## Voraussetzungen


## Anwendung im Trading

- Weil Kapitalerhalt zentral ist, ist das Messen des Downsides eines Portfolios so wichtig wie das Kennen des Renditeprofils. Der Vorteil der Sortino Ratio ist, dass die Volatilität der Aufwärtstage entfällt.

## Regeln und Kriterien

- Die Mindestakzeptanzrendite soll in den meisten Fällen über dem risikofreien Satz liegen, weil der Anleger sonst kein Risiko auf sich nehmen müsste.
- Bei Kappa nach Kaplan und Knowles (2004) ist K2 die Sortino Ratio und K1 die Sharpe-Omega-Ratio. K3 und K4 entsprechen dem dritten und vierten Moment und sind schwer zu deuten.
- Bacon bevorzugt die Sortino Ratio, weil die tatsächliche Rendite im Zähler für die meisten Anleger relevant ist.
- Bacon zieht M² für Sortino der Omega Excess Return vor, aus demselben Grund, aus dem er die M²-Überschussrendite der Differential Return vorzieht.

## Risiken und Grenzen

- Wie die Sharpe Ratio unterstellt die Sortino Ratio eine Normalverteilung, obwohl nicht alle Renditen normalverteilt sind.
- Die Sortino Ratio ist über längere Renditezeiträume wirksamer.
- Sortino, Calmar und Sterling sind noch anfälliger für Fehler kleiner Stichproben und das Peso-Problem, weil sie weniger Daten nutzen als die Sharpe Ratio.

## Beispiele

- Für den US-Markt seit 1953 liegt die Sharpe Ratio bei etwa 0,34 und die Sortino Ratio bei 0,46. Die Chance eines absoluten Verlusts gegenüber Cash ist kleiner, als die Sharpe Ratio nahelegt.
- Die rollierenden Fünfjahres-Sharpe- und Sortino-Ratios des S&P 500 zeigen zu verschiedenen Zeiten einen höheren Sortino-Wert für alle, denen Underperformance gegenüber Cash wichtig ist.
- Keine der beiden Varianten ist nach Montier höhere Mathematik, aber das Maß wird, soweit er sieht, nicht oft verwendet. Angesichts der Verlustaversion ergibt es deutlich mehr Sinn als die übliche Sharpe Ratio.
- Bei Monatsziel 0,5 Prozent, Jahresziel 6,17 Prozent und Portfoliorendite 10,37 Prozent betragen das monatliche Downside-Risiko 2,55 Prozent, das annualisierte 8,85 Prozent und die Sortino Ratio (10,37 minus 6,17) geteilt durch 8,85 gleich 0,48.
- Im selben Beispiel sind Upside Potential 1,77 Prozent, Downside Potential 1,37 Prozent und die Upside-Potential-Ratio 0,20.
- M² für Sortino beträgt im Benchmarkvergleich 10,42 Prozent plus 0,48 mal (8,72 Prozent minus 8,84 Prozent) gleich 10,36 Prozent. Das annualisierte Downside-Risiko der Benchmark ist 8,72 Prozent.
- Der Anlass ist unter anderem Abbildung 9.4: die obere Equity-Kurve hat die Sharpe Ratio 4,7, die untere 7,4, und in einem qualitativen Sinn ist die obere besser.

## Unterschiedliche Quellenpositionen

- Markowitz (1959, S. 194, 1. Auflage) schreibt, eine Analyse auf Basis der Semivarianz erzeuge tendenziell bessere Portfolios als eine auf Basis der Varianz. Die Varianz behandle extrem hohe und extrem niedrige Renditen als gleich wünschenswert und suche beide Extreme zu beseitigen. Die Semivarianz konzentriere sich auf die Verringerung von Verlusten.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-007-p115-p134|S. 115–134]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 176–195 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-014-p176-p195|S. 176–195]]

## Verwandte Themen

- Die postmoderne Portfoliotheorie erkennt an, dass Anleger Upside-Risiko gegenüber Downside-Risiko vorziehen, und nutzt die Semi-Standardabweichung. Standardabweichung und die symmetrische Normalverteilung tragen die moderne Portfoliotheorie.
- Die Upside-Potential-Ratio nach Sortino und Koautoren (1999) ist die Summe der max(ri minus rT, 0) geteilt durch das Downside-Risiko.
- Die Omega Excess Return nach Sortino und Koautoren (1997), nicht verwandt mit der Omega Ratio, ist rp minus 3 mal Style-Beta mal Downside-Varianz der Style-Benchmark. Die 3 ist willkürlich und unterstellt drei Renditeeinheiten je Varianz-Einheit. Das Style-Beta ist σD geteilt durch das Downside-Risiko der Style-Benchmark.
- Sortino hat mit Robert van der Meer und Auke Plantinga die Upside Potential Ratio vertreten, Aufwärtspotenzial geteilt durch Downside-Abweichung, Sortino et al. 1999. Die Belohnung ist das Aufwärtspotenzial über DTR, nicht die erwartete Rendite. Das Risiko ist die Abwärtsvolatilität der Renditen, die DTR verfehlen.
