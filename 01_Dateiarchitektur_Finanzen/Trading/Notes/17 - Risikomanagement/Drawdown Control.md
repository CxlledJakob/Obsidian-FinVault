---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Drawdown Control


## Kurzdefinition


## Kernaussagen

- Manchmal zwingt die Realität, den maximalen Drawdown eines Kontos zu begrenzen.
- Ein Weg ist der Stop-Loss, der oft problematisch ist; der andere ist Constant Proportion Portfolio Insurance, die neben der Begrenzung großer Drawdowns die Upside maximieren will.
- Kunden oder Arbeitgeber geben oft vor, dass der Betrag des Drawdowns vom historischen Höchststand ein Maximum nie überschreitet.
- Diese Vorgabe ist eine zusätzliche Nebenbedingung der Hebeloptimierung.
- Sie lässt sich nicht umsetzen, indem der unbeschränkte Optimalhebel einfach mit dem Verhältnis aus erlaubtem und ursprünglichem maximalem Drawdown multipliziert wird.
- Im Simulationsbeispiel ist der maximale Drawdown minus 0,999 beim unbeschränkten optimalen Hebel 19,2. Der halbe Hebel 9,6 erzeugt immer noch minus 0,963; erst eine Kürzung um den Faktor 7 auf etwa 2,7 senkt den Betrag auf etwa 0,5. Die Zahlen hängen von der simulierten Reihe ab und sind nicht genau reproduzierbar.
- Auf den historischen Strategierenditen genügt eine Kürzung des unbeschränkten optimalen Hebels um den Faktor 1,5 auf 13, um den maximalen Drawdown unter minus 0,49 zu drücken.
- Simulierte Renditen ähneln dem Value-at-Risk großer Banken und Hedgefonds und haben höhere Signifikanz. Der simulierte Drawdown kann so selten sein, dass er in einer Million Jahren kaum eintritt, und serielle Korrelationen der Historie fehlen, die den realen Drawdown senken können.
- Historische Renditen erfassen diese Korrelationen und eine realistische Lebensdauer, enthalten aber zu wenig Daten für den Worst Case; ein Kompromisshebel liegt zwischen beiden Schätzungen.
- In einer Simulation mit D gleich 0,5 bleibt der Drawdown von CPPI konstruktionsbedingt unter 0,5, während das alternative Schema ohne Stop-Loss selbst mit halbem Optimalhebel 0,9 erreicht.
- Durch den Kelly-Hebel auf dem Unterkonto senkt CPPI die Ordergröße so schnell, dass das Konto sich dem maximalen Drawdown minus D fast nicht nähern kann.
- CPPI gilt nur für ein Konto mit einer Strategie. Bei mehreren Strategien können profitable die unprofitablen subventionieren, sodass der Drawdown nie groß genug wird, um das ganze Bündel abzuschalten, außer die verlierende Strategie gesundet wieder.
- Es gibt zwei Stop-Loss-Gebräuche zur Drawdown-Begrenzung: der übliche verlässt nur die Position, wenn der unrealisierte Gewinn und Verlust unter eine Schwelle fällt, und erlaubt später einen neuen Einstieg; der seltenere verlässt die ganze Strategie einmalig, wenn der Drawdown unter eine Schwelle fällt, und CPPI ist für diesen Schutz vorzuziehen.
- Am Flash Crash des 6. Mai 2010 zogen die Liquiditätsanbieter zugleich die Liquidität ab; moderne Market Maker mussten nur ein Bid von 0,01 Dollar halten, und eine Sell-Stop-Order auf Accenture wurde zu 0,01 Dollar je Aktie ausgeführt.
- Beim S&P 500 fällt der maximale Drawdown durch zwölfmonatiges absolutes Momentum von über 50 Prozent auf unter 30 Prozent, bei mehr als 200 Basispunkten höherer Jahresrendite und mehr als 3 Prozent niedrigerer Standardabweichung.
- Auf den ACWI senkt absolutes Momentum den maximalen Drawdown um mehr als 60 Prozent und die Standardabweichung um 3,6 Prozent, bei 381 Basispunkten höherer Rendite.
- GEM hat über den 40-Jahres-Zeitraum 1974 bis 2013 einen maximalen Drawdown von 22,7 Prozent, fast zwei Drittel weniger als der ACWI.
- In jeder der vier Dekaden hatte GEM höhere Sharpe Ratios und niedrigere maximale Drawdowns als der ACWI.
- Bärenmarktverluste nicht aufholen zu müssen trug stark zu den außergewöhnlichen Renditen bei.
- Alle GEM-Lookbacks von 3 bis 12 Monaten sind dem ACWI bei Sharpe Ratio und maximalem Drawdown überlegen.
- Die rollierenden 12-Monats-Renditen zeigen, dass GEM konsistenter positive Renditen erzielt und weniger extreme Abwärtsausschläge hat als der ACWI.
- Das niedrige Risikoprofil macht emotional begründete Ausstiege zu ungünstigen Zeitpunkten weniger wahrscheinlich.
- Zwölfmonatiges absolutes Momentum auf dem 60/40 senkt den Maximum Drawdown um mehr als 70 Prozent und behält dieselbe Rendite wie der normale MSCI-US-Index bei nur halber Volatilität, 1974 bis 2012.
- MSCI US mit absolutem Momentum senkt den Drawdown besser als das einfache 60/40 und liefert zugleich höhere Renditen. Seine Korrelation zum S&P 500 beträgt 0,74 gegenüber 0,92 für das 60/40.
- Von 1900 bis 2012 lag der reale Maximum Drawdown des traditionellen 60/40 bei 66 Prozent. Die Wahrscheinlichkeit einer negativen Realrendite betrug 35 Prozent in einem Jahr, 20 Prozent über fünf Jahre und 10 Prozent über zehn Jahre.
- Das Overlay aus zwölfmonatigem absolutem Momentum bringt das 60/40 auf Marktrenditen bei einem vernünftigeren Abwärtsrisiko.
- Das Parity-Portfolio mit absolutem Momentum hat über die gesamten Daten und je Dekade den niedrigsten Drawdown. Die Abschwächung des Abwärtsrisikos erlaubt Risk Parity, obwohl Festverzinsliche auf höchstens 40 Prozent begrenzt bleiben.
- Abbildung B.13 zeigt den maximalen Drawdown über 1, 3, 6 und 12 Monate für MSCI US und die 60/40-Portfolios, mit und ohne zwölfmonatiges absolutes Momentum. Abbildung B.14 zeigt den rollierenden Fünfjahres-Maximum-Drawdown, 1979 bis 2012.
- Jedes einzelne Asset hat über 1974 bis 2012 mit zwölfmonatigem absolutem Momentum einen niedrigeren maximalen Monats-Drawdown.
- Jede Strategie hat Drawdowns. Sie dauern Minuten oder Jahre. Das Risiko ist so zu führen, dass die Drawdowns erträglich bleiben und der Hebel zugleich das langfristige Vermögenswachstum maximiert.
- Für Verluste außerhalb der Gauß-Verteilung liefert der Backtest eine grobe Schätzung des größten historischen Einperiodenverlusts. Die Periode ist diejenige, an deren Ende nach Kelly rebalanciert wird, also Woche, Tag oder Stunde.
- Der größte noch hingenommene Einperioden-Drawdown des Eigenkapitals, geteilt durch diesen historischen Maximalverlust, zeigt, ob selbst Half-Kelly zu groß ist. Genutzt wird stets der kleinere Wert aus Half-Kelly und dem Hebel aus dem schlimmsten historischen Verlust.
- Der S&P 500 verlor am 19. Oktober 1987, Black Monday, an einem Tag etwa 20,47 Prozent. Wer nur 20 Prozent Tages-Drawdown auf das Eigenkapital hinnimmt, kommt auf einen Höchsthebel von etwa 1. Half-Kelly liegt bei 1,26 und hätte Black Monday nicht überstanden.
- Das wirklich gefährliche Szenario ist eines, das historisch noch nicht vorgekommen ist. Darüber schweigen die theoretischen Modelle.
- Ein Stop-Loss verhindert einen katastrophalen Portfolioverlust nicht. Bei einem Katastrophenereignis springen die Kurse unstetig, und die Stop-Orders werden zu viel schlechteren Preisen gefüllt. Der Ausstieg realisiert den Verlust.

## Funktionsweise

- Bei CPPI wird der Anteil D des Anfangskapitals für den Handel reserviert und mit dem Kelly-Hebel f gehebelt; 1 minus D bleibt Cash.
- Damit ist der Drawdown des Gesamtkontos auf minus D begrenzt, und bei null im Handels-Subkonto wird die Strategie aufgegeben.
- Erreicht das Gesamtkonto ein neues High Water Mark, wird das Subkonto wieder auf den Anteil D aufgefüllt; bei Verlusten fließt kein Cash zwischen Cash- und Handelskonto.
- Das ist ein geordneter Weg, eine verlierende Strategie herunterzufahren, statt über den emotionalen Zusammenbruch des Managers.
- Solange ein Drawdown besteht, senkt CPPI die Ordergröße viel schneller als der gesenkte Hebel auf dem Gesamtkonto.
- Absolutes Momentum verlässt Aktien früh im Bärenmarkt und parkt das Kapital im Barclays US Aggregate Bond Index, der sich seit 1976 in jedem Aktienbärenmarkt gehalten hat.
- In Bullenmärkten bleibt die Regel ruhend wie ein Stop und steigt wieder ein, sobald der Trend positiv wird, statt auf kurze Korrekturen wie im Oktober 1987 zu reagieren.
- Vor den Ausstiegen 1981, 1989, 2000 und 2007 wurde relativ wenig der aufgelaufenen Gewinne zurückgegeben.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Für diskretionäre Trader kann ein festes Drawdown-Limit zum Prozess gehören. Im Beispiel schließen sie bei 5 Prozent Drawdown alle Positionen und nehmen eine Auszeit.
- Im Backtest einer erfolgreichen Strategie soll der maximale Drawdown bekannt sein, damit der maximal mögliche Verlust feststeht.
- Bei CTAs, die mit Trendfolge über die Zeit verdienen, aber großen Drawdowns ausgesetzt sind, ist es nützlich, mögliche Drawdowns aus Vergangenheitsdaten zu projizieren.

## Risiken und Grenzen

- Der aus der Simulation abgeleitete Höchsthebel verhindert nur, dass der simulierte Drawdown das Maximum überschreitet, nicht der künftige.
- Garantieren, dass der künftige Drawdown das Maximum nicht überschreitet, lässt sich nur mit CPPI oder mit einem Stop-Loss.
- CPPI ist nicht dasselbe wie der Hebel f mal D auf dem Gesamtkonto; selbst ein Stop bei minus D erzeugt nicht dieselbe zusammengesetzte Rendite, außer jede Periode ist positiv.
- CPPI gilt nur für ein Konto mit einer Strategie; bei mehreren können profitable Strategien unprofitable so subventionieren, dass der Drawdown das Bündel nie abschaltet.
- CPPI und Stop-Loss verhindern einen großen Drawdown über das Overnight-Gap oder bei ausgesetztem Handel nicht; Out-of-the-Money-Optionen vor einem erwarteten Schluss können einen Teil dieses Risikos beseitigen.

## Beispiele

- Im Simulationsbeispiel ist der maximale Drawdown bei unbeschränktem f von 19,2 gleich minus 0,999; der halbe Hebel 9,6 erzeugt noch minus 0,963.
- Erst eine Senkung um den Faktor 7 auf etwa 2,7 drückt den Betrag auf etwa 0,5; die Zahlen hängen von der simulierten Reihe ab und sind nicht exakt reproduzierbar.
- An historischen Strategierenditen reichte der Faktor 1,5, also Hebel 13, für einen maximalen Drawdown unter minus 0,49.
- Nach 100.000 Tagen bleibt der CPPI-Drawdown bei D gleich 0,5 betragsmäßig unter 0,5, während die Alternative ohne Stop-Loss selbst mit halbem Optimalhebel auf 0,9 kommt.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 42–52 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-004-p042-p052|S. 42–52]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 72–86 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-006-p072-p086|S. 72–86]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 106–118 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-008-p106-p118|S. 106–118]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 138–150 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-010-p138-p150|S. 138–150]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 215–234 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-015-p215-p234|S. 215–234]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 281–300 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-019-p281-p300|S. 281–300]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-022-p400-p419|S. 400–419]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]

## Verwandte Themen
