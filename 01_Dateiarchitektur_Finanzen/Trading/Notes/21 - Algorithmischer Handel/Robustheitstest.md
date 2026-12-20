---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Robustheitstest


## Kurzdefinition


## Kernaussagen

- Die Analyse wurde sowohl in Preisen als auch in Gesamtrenditen gerechnet, und die Ergebnisse waren gegenüber dieser Spezifikation invariant.
- Ähnliche Muster zeigten sich in den regionalen Aufteilungen; Abbildung 26.2 zeigt eine stark konsistente Value-Prämie über die untersuchten Länder und Regionen beim Kauf der untersten 20 Prozent nach trailing PE.
- Der Anteil der niedrigsten KGV-Aktien mit relativer Underperformance beträgt global 30 Prozent, in den USA 57 Prozent, in Europa 32 Prozent und in Japan 35 Prozent.
- Keines der Value-Portfolios erzeugt eine negative absolute Rendite; Tabelle 26.3 weist für Global, USA, Europa und Japan jeweils 0 Prozent aus.
- Die gleich gewichtete Low-PE-Outperformance von 9,7 Prozent pro Jahr bleibt bestehen, wenn die Renditen mit der tatsächlichen Verteilung der Firmen gewichtet werden; dann liegt die Outperformance bei fast 6 Prozent pro Jahr.
- Vom erreichbaren Wachstum der Perfect-Foresight-Strategie fangen hohe Analystenprognosen global 24 Prozent, in Europa 41 Prozent, in den USA 70 Prozent und in Japan minus 220 Prozent ein.
- Nur in den USA übersteigt die Rendite aus den Wachstumsprognosen der Analysten die Rendite aus billigen Aktien; risikobereinigt schlägt Value dort trotzdem, weil die Standardabweichung 17,7 Prozent gegen 25,1 Prozent beträgt.
- Die Little-Book-Strategie wird in den USA, in Europa ohne Großbritannien, in Großbritannien und in Japan von 1993 bis 2005 geprüft und ist damit kein reiner US-Befund: sie schlägt den Markt in allen vier Regionen bei niedrigerer Volatilität.
- Das gleich gewichtete Long/Short-Portfolio auf das zehnjährige Graham-und-Dodd-Kurs-Gewinn-Verhältnis hat selbst in der Technologieblase kein einziges negatives Jahr.
- Die Differenz zwischen niedrigem und hohem Kurs-Gewinn-Dezil steigt über die Fenster von einem, drei, fünf, sieben und zehn Jahren monoton auf 11, 15, 18, 22 und 25 Prozentpunkte p.a. und hängt damit nicht an einem einzelnen Fenster.
- Der Test in Europa ohne Großbritannien, in Großbritannien und in Japan ist ausdrücklich ein Robustheitscheck dafür, ob der Little-Book-Screen außerhalb der USA trägt.
- Die Nachbildung mit Standard-Earnings-Yield und Rendite auf die Aktiva liefert eine ähnliche Größenordnung und lässt die Little-Book-Befunde robust erscheinen.
- Die US-Dezilreihenfolge ist nicht monoton wie bei Greenblatt. Das kleinere Universum von rund 750 Titeln und einzelne Titel in einem Jahr schränken die glatte Dezilgeschichte ein.
- Ähnliche Renditen in Europa seit 1995, Value-Rückkäufe mit 5 % p.a. Überschuss und Growth-Emittenten mit 5 % p.a. Underperformance, stützen den US-Befund von Bali, Demirtas und Hovakimian und sprechen gegen einen reinen statistischen Zufall der europäischen Horizontverlängerung.
- Eine einfache Strategie mit wenigen Parametern ist eher über mehrere Symbole und mehrere Zeitebenen robust.
- Ein fest eingebauter Stop-Loss zerstört nach Ehlers' Erfahrung die Robustheit einer Strategie; nur als Schutz vor extrem großen Verlusten eingesetzt, bleibt die Robustheit der Kernstrategie erhalten.
- Als Robustheitshinweis war GEM über die Daten konsistent und hatte in jeder der vier Dekaden deutlich höhere Sharpe Ratios und niedrigere maximale Drawdowns als der ACWI.
- Als Robustheitsprüfung zeigt Tabelle 8.5 GEM mit Lookbacks von 3 bis 12 Monaten, und alle Varianten sind dem ACWI bei Sharpe Ratio und maximalem Drawdown überlegen.
- Die Ergebnisse bleiben nahezu identisch, wenn statt des S&P 500 ein breiterer US-Index wie der Russell 3000 oder der MSCI US Broad Market Index verwendet wird.
- Die bessere Systemwahl ist eine profitabel konsistente, unvollkommene Passung über viele Wertpapiere, nicht die perfekte Passung an einem Papier und nicht der Gewinn aus ein oder zwei Signalen.
- Backtesting simuliert nicht notwendig das tatsächliche Geschehen.
- Auch die besten Systeme versagen über lange Zeiträume.
- Zufallsereignisse können ein schlecht konzipiertes System gefährden.
- Ein großer Gewinn zu Beginn der Echtzeit sichert das System nicht.
- Befunde sind am robustesten, wenn der Lookback steigende, fallende, seitwärts laufende sowie hoch- und niedrigvolatile Marktbedingungen enthält.
- Zu viele Bedingungen auf einmal machen die Stichprobe klein; unter 20 Anlässen sind die Kriterien zu lockern oder zu reduzieren.
- Ein einzelner Kontextvergleich, der nur suggestiv ist, trägt eine Hypothese nicht allein; weitere Untersuchungen sollen folgen.
- Weichen die letzten etwa fünf Fälle vom historischen Muster ab, und das über viele Variablen und Zeiträume, kann sich das Muster verschoben haben und der alte Befund nicht mehr halten.
- Die Ausnahmen des Musters sind mitzuprüfen, weil sie die Drawdowns eines mechanischen Einsatzes und oft die großen Bewegungen enthalten.
- Am saubersten bleiben die Beobachtungen unabhängig, wenn die Vorperiode auf die unmittelbar nächste Periode wirkt und die Fenster nicht überlappen.
- Ergebnisse sind nur so gültig wie die Daten und die Transformationen, die man ihnen auferlegt.
- Die Größenverteilung der Einsätze aus exakter Lösung und Regressionsnäherung ist bemerkenswert ähnlich.
- Die an Exhibition Park geschätzten Koeffizienten werden ohne Neutsschätzung auf Santa Anita angewendet und bleiben profitabel.
- Das Entfernen der Tage ohne schnelle Bahn in Exhibition Park 1978 senkt den Einsatz von 49.991 auf 32.811 Dollar und hebt den Gewinn von 5.198 auf 5.863 Dollar, die Rendite von 10,4 auf 17,9 Prozent.
- Dieselbe Bereinigung hebt die Rendite über alle untersuchten Bahnen von 11,4 auf 13,2 Prozent.
- Der zusätzliche Nutzen einer Entry mit drei oder mehr Pferden über die Zweipferdekorrektur hinaus ist klein.
- Die Ergebnisse stammen aus Bahnen und Saisons mit Takes von 15 bis 18,1 Prozent und mit Schwellen von 1,10 bis 1,20.
- Die Ergebnisse werden für 1936 bis 1947, 1948 bis 1965, 1966 bis 1983 und die Gesamtperiode berichtet, jeweils mit und ohne Small Stocks und mit und ohne Hebel.
- Ohne Hebel heben Small Stocks 1936 bis 1947 bei allen 16 Strategien geometrisches Mittel und Standardabweichung, schwach bei den Potenzen minus 75 bis minus 10 und stark ab Potenz minus 1; 1966 bis 1983 ist das Muster ähnlich und schwächer.
- 1948 bis 1965 heben Small Stocks ohne Hebel die Standardabweichungen und senken die geometrischen Mittel, bei kleinen Differenzen.
- Über die volle Periode ohne Hebel steigen Standardabweichungen und geometrische Mittel.
- Mit Hebel ist der Effekt 1934 bis 1947 auf die meisten geometrischen Mittel sehr groß und auf die Standardabweichungen klein, 1948 bis 1965 minimal und über die ganzen 50 Jahre erheblich.
- Zum Vergleich dienen zehn Fixed-Weight-Portfolios mit festen Anteilen in Aktien, Staatsanleihen, Unternehmensanleihen, Small Stocks und dem risikolosen Asset.
- Für 1936 bis 1947 hat das reine Small-Stock-Investment ein geometrisches Mittel von 14,65 Prozent bei einer Standardabweichung von ln(1 plus r) von 41,68, gewöhnliche Aktien 6,71 bei 22,28 und das risikolose Asset 0,24 bei 0,18.
- Jährliche statt vierteljährliche Revision mit Schätzperioden von 8 und 10 Jahren ändert Renditen und Zusammensetzungen nur gering, ebenso Schätzfenster von 24 und 40 statt 32 Quartalen.
- Dieselben Power-Strategien werden mit und ohne Small Stocks und in den Teilzeiträumen 1934 bis 1947, 1948 bis 1965 und 1966 bis 1983 sowie über 1934 bis 1983 gerechnet.
- Der Renditebeitrag der Small Stocks ist 1934 bis 1947 für die mittleren Powers von −15 bis 0,25 besonders signifikant und über den vollen Zeitraum 1934 bis 1983 statistisch schwächer.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Eine Faustregel verlangt mindestens 30 Trades pro Parameter der Strategie, bei vier Parametern also mindestens 120 Trades; Ehlers hält diese Zahl für eher zu niedrig.
- Liefert die Optimierung keinen sanften Gipfel über einen Bereich von Parametereinstellungen, ist die Strategie garantiert nicht robust.
- Bringt der Out-of-Sample-Test ohne Parameteränderung zufriedenstellende Ergebnisse, ist die Strategie robust.
- Nach einer noch vernünftigen Testset-Performance werden die Parameter variiert und kleine qualitative Änderungen geprüft. Wird jeder Satz außer dem Optimum inakzeptabel, ist Data-Snooping-Bias wahrscheinlich.
- Bedingungen werden einzeln gestrichen. Entscheidend ist, ob die Performance auf dem Testset mit sinkt, nicht nur, wann das Training inakzeptabel wird.
- Gestrichen wird, solange das Testset nicht wesentlich leidet, auch wenn das Training schlechter wird. Hinzugefügt wird nichts, um das Testset zu verbessern.
- Die Verfeinerung soll ökonomisch oder durch ein untersuchtes Marktphänomen begründet sein. Willkürliches Probieren lässt Data-Snooping-Bias drohen.
- Eine Strategie mit starker Sharpe Ratio auf Trainings- und Testset zugleich gilt hier als frei von Data-Snooping-Bias.

## Risiken und Grenzen


## Beispiele

- GLD gegen GDX hat bei Einstieg 2 und Ausstieg 1 Standardabweichung etwa 2,3 im Training und etwa 1,5 im Test, bei Einstieg 1 und Ausstieg 0,5 etwa 2,9 und etwa 2,1.
- Die Ein-Tages-Umkehr ist auf Small Caps stark und auf dem S&P 500 schwach: etwa 0,25 ohne Kosten statt der berichteten 4,47, und etwa −3,19 mit 5 Basispunkten. Der Wechsel vom Schluss zur Eröffnung hebt die S&P-500-Fassung auf 4,43 vor Kosten und 0,78 nach Kosten.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 324–343 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-018-p324-p343|S. 324–343]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 362–381 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-020-p362-p381|S. 362–381]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 210–225 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-012-p210-p225|S. 210–225]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 338–357 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-022-p338-p357|S. 338–357]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 742–761 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-040-p742-p761|S. 742–761]]

## Verwandte Themen
