---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsmessung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Implizite Volatilität


## Kurzdefinition

- Die implizite Varianz einer Option ist diejenige Varianz, bei der der aus dem Modell geschätzte Wert gleich dem Marktpreis ist.

## Kernaussagen

- Volatilität ist mit dem Aktienindex antikorreliert: fällt der Markt, schießt die Volatilität nach oben, und in geringerem Maß gilt das auch umgekehrt.
- Das Streudiagramm der Front-Month-Preise von ES gegen VX zeigt zwei Hauptregime, 2004 bis Mai 2008 und August 2008 bis 2012.
- Im zweiten Regime ist die Volatilität bei gegebenem Aktienindexstand deutlich niedriger, die Spannweite der Volatilitäten aber größer, sodass extremere Volatilitätstage vorkommen als zuvor.
- Kürzere Abschnitte können Übergangsregime sein und werden in der Analyse ignoriert; das zweite Regime reicht bis zum Zeitpunkt des Schreibens.
- VIX ist kein gehandelter Basiswert, deshalb gilt Gleichung 5.7 für den VX-Future nicht, und die Log-Preise der VX-Futures gegen die Restlaufzeit liegen nicht auf einer Geraden.
- Um die Finanzkrise 2008 ändern VIX und seine Futures das Verhalten, was mit dem Leistungssprung der VX-Kalenderspread-Strategie um Oktober 2008 zusammenhängen kann.
- Eine Regression oder ein Johansen-Test auf der Mischung beider Regime wäre ein Fehler; verwendet wird nur das zweite Regime.
- Akzeptiert man, dass Optionspreise einem Modell wie Black-Scholes folgen, lässt sich aus dem Preis die implizite Volatilität gewinnen.
- Für einen europäischen Call ist sigma t diejenige annualisierte bedingte Standardabweichung, die in der Black-Scholes-Formel den beobachteten Preis erzeugt.
- Die Formel lautet ct gleich Pt mal Phi von x minus K mal e hoch minus r ell mal Phi von (x minus sigma t mal Wurzel ell), mit x gleich [ln von Pt durch K plus r ell] durch (sigma t mal Wurzel ell) plus ein halb sigma t mal Wurzel ell.
- Pt ist der aktuelle Aktienkurs, K der Ausübungspreis, ell die Restlaufzeit in Jahren, r der stetig verzinste risikofreie Zins und Phi die Verteilungsfunktion der Standardnormalverteilung.
- Diese implizite Volatilität setzt voraus, dass der Basiswert einer geometrischen Brownschen Bewegung folgt, und kann von der tatsächlichen Volatilität abweichen; der Ansatz wird kritisiert, weil die Modellannahmen in der Praxis nicht gelten müssen.
- Erfahrungsgemäß liegt die implizite Volatilität einer Anlagerendite über der aus einem GARCH-artigen Modell, möglicherweise wegen einer Volatilitätsrisikoprämie oder wegen der Berechnung der Tagesrenditen.
- Der VIX der CBOE ist eine implizite Volatilität.
- Ein amerikanischer Call darf jederzeit am oder vor dem Verfall ausgeübt werden; die Black-Scholes-Formel im Text gilt dem europäischen Call, der nur am Verfall ausübbar ist.
- Das auf der Brownschen Bewegung beruhende Diffusionsmodell erklärt manche Eigenschaften von Asset-Renditen und Derivatepreisen nicht, darunter das Volatility Smile der impliziten Volatilitäten (Bakshi, Cao und Chen 1997).
- Aus dem Geld und im Geld liegende Optionen haben tendenziell höhere implizite Volatilitäten als am Geld liegende Optionen, besonders an den Devisenmärkten.
- Bei Aktienoptionen ist dieses Smile der impliziten Volatilität weniger ausgeprägt.
- Jump-Diffusion- und stochastische Volatilitätsmodelle wurden vorgeschlagen, um diese Unzulänglichkeit zu beheben (Merton 1976, Duffie 1995).
- Das Sprungdiffusionsmodell von Kou (2002) kann das Smile der impliziten Volatilitäten nachbilden.
- GARCH-Modelle neigen dazu, die Volatilität im Vergleich zur impliziten Volatilität aus der Derivatebewertung zu unterschätzen; ein Grund ist, dass sie die Parameter als fest gegeben behandeln, während die MCMC-Prognose eines stochastischen Volatilitätsmodells die Parameterunsicherheit einbezieht.
- Alle Optionsbewertungen nutzen fünf Variablen: Projektwert S, Ausübungskosten X, Volatilität Sigma, Optionsfrist T und risikolosen Zins r. Die Black-Scholes-Gleichung ist das bekannteste Werkzeug für Finanzoptionen. Sigma misst die mögliche Variabilität des künftigen Projektwerts.
- Eine Call-Option hat eingebauten Abwärtsschutz. Ihr Wert steigt, wenn der mögliche Wert von S steigt, fällt aber nicht für niedrigere mögliche Werte von S, weil nicht ausgeübt wird, sobald S niedrig genug ist. Höhere Volatilität führt deshalb zu höherem Optionswert.
- Im Vertriebsbeispiel sind S 30 Millionen Dollar, X 40 Millionen Dollar, Sigma 50 Prozent pro Jahr, T zwei Jahre und r 0,15 Prozent pro Jahr. S/X beträgt 0,75; Panel A der Tabelle 8.2 gibt einen Optionswert von 18,2 Prozent von S, also 5,4 Millionen Dollar.
- Tabelle 8.2, Optionswerte in Prozent von S, r gleich 0,15 Prozent, europäische Option. Panel A, zwei Jahre, Spalten S/X 0,50, 0,75, 1,00, 1,25 und 1,50: bei jährlicher Volatilität 0,25 die Werte 0,5, 4,8, 14,2, 25,2 und 35,3 Prozent; bei 0,50 die Werte 8,4, 18,2, 27,7, 36,2 und 43,3; bei 0,75 die Werte 21,5, 32,1, 40,5, 47,2 und 52,6; bei 1,00 die Werte 35,5, 45,2, 52,1, 57,4 und 61,6; bei 1,25 die Werte 48,7, 56,8, 62,4, 66,5 und 69,7.
- Panel B, drei Jahre, dieselben S/X-Spalten: bei Volatilität 0,25 die Werte 1,4, 7,6, 17,3, 27,6 und 36,8 Prozent; bei 0,50 die Werte 14,0, 24,5, 33,6, 41,2 und 47,5; bei 0,75 die Werte 31,0, 41,1, 48,5, 54,2 und 58,8; bei 1,00 die Werte 47,5, 55,8, 61,4, 65,6 und 68,9; bei 1,25 die Werte 61,7, 68,0, 72,2, 75,2 und 77,5.
- Der Optionswert steigt mit S relativ zu X, mit der Volatilität und mit der Optionsfrist. Kein Tabellenwert übersteigt den Wert des Basiswerts S. Auch bei S weit unter X, also S/X von 0,50 oder 0,75, bleibt die Option wertvoll.
- Die Volatilität künftiger Aktienrenditen lässt sich aus gehandelten Aktienoptionen ableiten. Für Projekte, die vom aktuellen Modell deutlich abweichen, muss die verwendete Volatilität zur Wertspanne des neuen Geschäfts passen.
- Die zum Handelspreis passende Volatilität erhält man, indem man den Optionspreis und die übrigen vier Eingaben in die Bewertungsformel einsetzt und nach der Volatilität auflöst.
- Dividendenzahlungen beeinflussen ebenfalls den Optionswert. Im vereinfachten Beispiel werden Dividenden beiseitegelassen.
- Kaufen Anleger häufig aus dem Geld liegende Puts und finanzieren sie durch den Verkauf aus dem Geld liegender Calls, steigt die implizite Volatilität der Puts relativ zu der der Calls, und die Beziehung wird zunehmend negativ.
- Für das britische Pfund ist diese Beziehung negativ und läuft hoch korreliert zur Währung, Abbildung 7.11, GBP/USD gegen das Drei-Monats-Risk-Reversal, Bloomberg.
- Das Drei-Monats-Risk-Reversal ist währungsweise zu backtesten. Manche Währungen korrelieren in ruhigen Phasen schlecht mit dem Indikator und in Stressphasen stärker. Ein Overlay der gesamten Aktienmarktperformance kann die Wirksamkeit des Faktors verbessern.
- Der VIX nutzt den S&P 500 als Referenz und wird aus verschiedenen Strikes der impliziten Volatilität mit einem Monat Laufzeit hochgerechnet. Er beobachtet die Änderung der impliziten Volatilität des S&P 500. Der Spot läuft unter VIX Index und wird täglich relativ zur Aktienperformance verglichen.
- Bei großen Verkäufen kann der VIX in wenigen Tagen von den mittleren Zehnern auf 30 steigen.
- VIX-Futures handeln typischerweise in Contango. Man kann sie outright handeln oder Basisgeschäfte machen, einen Future kaufen und einen anderen Monat verkaufen, sodass die Basis enger oder weiter wird und zusätzlich Carry anfällt.
- Bei scharfem Ausverkauf und Spike des VIX-Spot handeln die VIX-Futures typischerweise in Backwardation, in Erwartung, dass der Spot schließlich zurückkommt.
- VIX-Optionen sind die implizite Volatilität des gehandelten Abschnitts der VIX-Kurve, also die Volatilität der Volatilität und das Derivat eines Derivats. Sie sind eine stärkere Sicht auf Kurtosis und Skew und können in beide Richtungen sehr aggressiv laufen, Abbildung 8.5.
- Abbildung 8.4, CBOE und Bloomberg, Korrelation der Tagesrenditen von VIX und S&P 500 sowie durchschnittlicher täglicher VIX-Schluss, in der gedruckten Reihenfolge zu den Jahren 2004 bis 2011: −0,76 und 15,5, −0,83 und 12,8, −0,82 und 12,8, −0,85 und 17,5, −0,84 und 32,7, −0,75 und 31,5, −0,84 und 22,5, −0,86 und 24,2.
- In relativen Termen ist die Wurzel aus 252 gleich 15,87. Grob 16 Volatilitätspunkte entsprechen einer täglichen Bewegung von 1 Prozent. Bei einem Niveau von 24 ist die erwartete tägliche Bewegung 1,5 Prozent, weil 24 geteilt durch 16 gleich 1,5 ist.
- Wer eine Option kauft, zahlt implizit die implizite Volatilität, die meist über der realisierten Volatilität liegt.
- Die implizite Drei-Monats-Volatilität von AUD/USD, at the money, ist hoch mit dem VIX korreliert und invers zur Performance des S&P 500, Abbildung 8.18, Bloomberg. Die Änderungsrate ist am nützlichsten, weil sie in Stress plötzlich und aggressiv springt.
- Der VIX ist der wirksamere Faktor. Beide zusammen auf absoluter Basis glätten Fehler und ergeben ein nützlicheres Maß. Der australische Dollar dient dabei als Barometer, weil er sich oft im Gleichlauf mit den Aktienkursen bewegt.
- Die Varianz ist der einzige Input des Black-Scholes-Modells, über den unter Anlegern erheblicher Dissens bestehen kann.
- Wird die Varianz aus historischen Daten geschätzt, können die daraus errechneten Optionswerte von den Marktpreisen abweichen.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Für die monatlichen S&P-500-Logrenditen mit Prognoseursprung Dezember 1999 liegen die GARCH(1,1)-Volatilitätsprognosen der Horizonte 1 bis 5 bei 17,98, 18,12, 18,24, 18,34 und 18,42, die des stochastischen Volatilitätsmodells höher bei 19,31, 19,36, 19,35, 19,65 und 20,13.
- Der Cisco-Call vom 6. März 2001, Strike 15 Dollar, Laufzeit 103 Tage, Aktie 13,62 Dollar, risikoloser Satz 4,63 Prozent, wird bei 81 Prozent Standardabweichung auf 1,87 Dollar geschätzt und handelt bei 2 Dollar.
- Bei einer Standardabweichung von 85,40 Prozent trifft der Modellwert den Marktpreis von 2 Dollar; das ist die implizite Standardabweichung oder implizite Volatilität.
- Der zugehörige Cisco-Put wird über Put-Call-Parität auf 3,06 Dollar geschätzt und handelt bei 3,38 Dollar.
- Der langfristige AT&T-Call, Strike 20 Dollar, 1,8333 Jahre, Dividendenrendite 2,51 Prozent, risikoloser Satz 4,85 Prozent, wird auf 6,63 Dollar geschätzt und handelt am 8. März 2001 bei 5,80 Dollar; der Put wird auf 5,35 Dollar geschätzt und handelt bei 3,80 Dollar.
- Dass Call und Put von den Schätzungen abweichen, kann darauf hindeuten, dass die Volatilität der Aktie nicht korrekt geschätzt wurde.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-008-p134-p153|S. 134–153]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-018-p324-p343|S. 324–343]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-037-p685-p704|S. 685–704]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 134–153 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-008-p134-p153|S. 134–153]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 229–248 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-013-p229-p248|S. 229–248]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-007-p115-p134|S. 115–134]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-007-p115-p134|S. 115–134]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-006-p096-p115|S. 96–115]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-007-p115-p134|S. 115–134]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-008-p134-p153|S. 134–153]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-011-p191-p210|S. 191–210]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 229–248 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-013-p229-p248|S. 229–248]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 324–343 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-018-p324-p343|S. 324–343]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 343–362 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-019-p343-p362|S. 343–362]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 381–400 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-021-p381-p400|S. 381–400]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]

## Verwandte Themen
