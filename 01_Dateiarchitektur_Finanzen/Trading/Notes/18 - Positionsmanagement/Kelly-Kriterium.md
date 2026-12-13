---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Positionsgröße"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Kelly-Kriterium


## Kurzdefinition

- Die Kelly-Formel bestimmt den optimalen Hebel und die optimale Kapitalallokation und wägt dabei Renditen gegen Risiken ab.
- Bei gaußverteilten Renditen ist der optimale Hebel f gleich dem mittleren Excess Return m geteilt durch die Varianz s hoch 2 der Excess Returns.

## Kernaussagen

- Das Risikomanagement dieses Buches beruht weiter auf der Kelly-Formel, wird aber durch praktische Erfahrung mit schwarzen Schwänen, Constant Proportion Portfolio Insurance und Stop-Losses gemildert.
- Der Autor bezieht auf die Kelly-Formel das Wort von Robert H. Jackson, doktrinäre Logik sei mit etwas praktischer Weisheit zu mäßigen.
- Gesucht wird der optimale Hebel in realistischen Situationen, in denen keine Gauß-Verteilung der Renditen mehr angenommen werden kann.
- Zusätzlich wird geprüft, ob Risikoindikatoren ein nützlicher Bestandteil eines umfassenden Risikomanagements sein können.
- Das vorherige Buch Quantitative Trading behandelte das Risikomanagement über die Kelly-Formel, neben dem Finden von Strategieideen, dem Backtesting und grundlegenden Fragen der automatisierten Ausführung.
- Thorp (1997) legt die Formel dar, und Chan (2009) widmet ihr in Quantitative Trading ein Kapitel.
- Ist die Gauß-Annahme eine gute Näherung und werden alle Gewinne reinvestiert, erzeugt f die höchste zusammengesetzte Wachstumsrate.
- Schätzfehler bei wahrem Mittelwert und wahrer Varianz sind unvermeidlich, und die künftigen Werte müssen nicht den historischen entsprechen.
- Ein überschätzter Mittelwert oder eine unterschätzte Varianz kann über einen zu hohen Hebel zum Ruin führen; ein zu niedriger Hebel senkt nur die Wachstumsrate.
- Viele Händler nutzen deshalb den halben Kelly-Hebel, und in der Praxis gilt der Kelly-Hebel als Obergrenze.
- Die Formel teilt auch die Kaufkraft optimal auf mehrere Portfolios oder Strategien auf, nicht nur den Hebel einer Strategie.
- Die Mathematik nennt die Allokation über das Gesamtportfolio optimal, unter der Annahme unveränderter erwarteter Renditen und Volatilitäten.
- Nach einem schweren Drawdown ist zweifelhaft, ob diese Erwartungen unverändert sind.
- Die Kelly-Formel, ausgearbeitet von Kelly, einem Elektroingenieur bei Bell Labs in den 1950er Jahren, gibt den optimalen Kapitalanteil je Wette an, der die Wachstumsrate des Kapitals maximiert.
- Der optimale Anteil hängt von der Gewinnwahrscheinlichkeit und vom Verhältnis des durchschnittlichen Gewinns zum durchschnittlichen Verlust ab.
- Für Wetten mit positiver Erwartung gibt es einen optimalen Hebel. Wird dieses Niveau überschritten, steigt die Ruinwahrscheinlichkeit trotz der positiven Erwartung.
- Im Münzwurf der Casino Night starten alle mit imaginären 100 Dollar. Vor jedem Wurf bestimmen sie den Kapitalanteil. Bei Kopf beträgt die Auszahlung das Doppelte des Einsatzes, bei Zahl ist nur der Einsatz verloren. Das Spiel läuft über 75 Würfe.
- Das Spiel hat eine sehr günstige Erwartung. Trotzdem verlieren viele Studenten Geld, weil sie zu aggressiv setzen, also einen zu großen Teil des Kapitals auf eine Wette setzen.
- In diesem Spiel ist der optimale Anteil je Wette 0,25. Wird er überschritten, trägt der Wettende mehr Risiko, ohne dass das Kapital schneller wächst.
- Bei einem Einsatzanteil von 0,58 ist es wahrscheinlich, dass das gesamte Kapital verloren geht, trotz der günstigen Erwartung.
- Dasselbe widerfährt einem Arbitrageur mit guter Information, der zu viel Hebel einsetzt.
- Für mehrere Portfolios aus einem gemeinsamen Eigenkapital ist der Vektor der optimalen Hebel F gleich C hoch minus 1 mal M, wobei C die Kovarianzmatrix der Portfoliorenditen und M der Vektor der mittleren Excess Returns ist.
- Bei einem Dollar Eigenkapital bedeutet F gleich [3,2 1,5] transponiert, dass das erste Portfolio einen Marktwert von 3,2 Dollar und das zweite von 1,5 Dollar haben soll.
- Die Broker-Nebenbedingung betrifft den Bruttohebel, die Summe der Beträge von Long- und Short-Marktwert geteilt durch das Eigenkapital, nicht den Nettohebel aus der Differenz von Long und Short.
- Liegt Fmax unter der Summe der Beträge der Kelly-Hebel, ist die übliche proportionale Kürzung aller Fi unter der Nebenbedingung nicht mehr wachstumsoptimal.
- Im Beispiel unkorrelierter Strategien mit 30 und 60 Prozent annualisierter Überschussrendite und 26 und 35 Prozent Volatilität sind die Kelly-Hebel 4,4 und 4,9. Bei Fmax gleich 2 ergibt die proportionale Kürzung g gleich 0,82, die Konzentration auf die zweite Strategie g gleich 0,96.
- Bei sehr verschiedenen unabhängigen Wachstumsraten und einem Fmax weit unter dem Kelly-Hebel ist es oft optimal, die ganze Kaufkraft in die Strategie mit der höchsten Wachstumsrate zu legen.
- Ersetzt man die Gauß-Annahme durch eine andere Form mit endlich vielen Momenten, etwa die Student-t, folgt aus Thorps Herleitung ein anderer optimaler Hebel, nicht mehr f gleich m geteilt durch s hoch 2. Die Pareto-Levy-Verteilung hat keine endliche Zahl von Momenten; wo keine analytische Lösung existiert, hilft Monte Carlo.
- Für die Mean-Reversion-Strategie aus Beispiel 5.1 ist der Kelly-Hebel 18,4, die Pearson-Monte-Carlo-Optimierung ergibt 19 und die historische Optimierung wieder 18,4.
- Die Erfahrung des Autors zur zweiten Ermessensfrage ist, dass Kelly auf jede Strategie einzeln, sodass Underperformer schnell eingehen, praktischer ist als die Allokation über alle Strategien, obwohl die Mathematik die Gesamtallokation bei unveränderten Erwartungen als optimal ausweist.
- Vor einem großen bevorstehenden Ereignis bleibt die Ermessensfrage, ob das Modell wie im Backtest weiterläuft oder der Hebel gesenkt oder das Modell vorübergehend abgeschaltet wird.
- Hat das Modell frühere Stressphasen im Backtest überstanden, gibt es nach der Erfahrung keinen Grund, den Hebel vor der kommenden Krise zu senken; besser ist ein von Anfang an konservativerer Hebel in guten Zeiten.
- Die unbekannten Unbekannten schaden, nicht die bekannten Unbekannten, und vor den unbekannten lässt sich das Modell nicht abschalten.
- Ziel ist die Maximierung des langfristigen Reichtums, gleich der langfristigen zusammengesetzten Wachstumsrate g, bei voller Reinvestition der Gewinne. Ist Ruin mit positiver Wahrscheinlichkeit erreichbar, sind langfristiger Reichtum und g sicher null.
- Die optimale Allokation auf n Strategien ist der Spaltenvektor F* = C hoch −1 mal M. Cij ist die Kovarianz der Renditen von Strategie i und j, M der Vektor der mittleren Renditen. Die Renditen sind einperiodig, einfach, nicht zusammengesetzt, ungehebelt und Überschussrenditen nach Finanzierungskosten.
- Long 1 Dollar in A und short 1 Dollar in B mit 0,10 Dollar Gewinn ergeben m = 0,05, unabhängig vom Kontostand.
- Sind die Strategien statistisch unabhängig, ist C diagonal mit den Varianzen, und es gilt fi = mi / si hoch 2. Das ist die Kelly-Formel für stetige Finanzmärkte, im Unterschied zu Glücksspielen mit diskreten Ausgängen.
- Stetig heißt, Gewinne und Verluste liegen auf einem Kontinuum und nicht in diskreten Fällen wie bei Karten.
- Die maximale Wachstumsrate ist g = r + S hoch 2 / 2, mit S als Sharpe Ratio des Portfolios. Für mehrere gaußsche Strategien gilt g(F*) = r + F* transponiert C F* / 2 und S = Wurzel aus F* transponiert C F*.
- Der Kelly-Hebel hängt nicht von der Zeitskala ab, die Sharpe Ratio schon.
- Kelly verlangt, die Kapitalallokation fortlaufend an das neue Eigenkapital anzupassen. Praktisch geschieht das mindestens einmal am Ende jedes Handelstags. Zusätzlich wird F* aus dem jüngsten nachlaufenden Mittel und der nachlaufenden Standardabweichung neu geschätzt.
- Die Lookback-Länge hängt von der mittleren Haltedauer ab. Bei Haltedauern von etwa einem Tag ist die Faustregel sechs Monate. Ein kurzes Lookback senkt das Exposure von Strategien, deren Performance nachlässt, allmählich. F* täglich neu zu rechnen, ist nach dem Programmieren keine Last.
- Bei täglich wechselnder Zahl von Signalen setzt Kelly die maximale Positionszahl und damit das maximale Kapital. Ein Hebel unter der Kelly-Empfehlung ist stets sicherer.
- Auf Retail-Konten ist der Gesamt-Hebel 2 bei Overnight und 4 bei Intraday. Jedes fi wird mit l geteilt durch die Summe der Beträge aller fi skaliert. Gegeneinander laufende, mit T-Bills ausgeglichene Positionen können mehr Hebel erlauben.
- Unter Gauß-Annahme ist g(f) = r + f m − s hoch 2 mal f hoch 2 / 2. Die Ableitung nach f, gleich m − s hoch 2 mal f, wird null gesetzt.
- Sinkt die nachlaufende mittlere Rendite im Lookback gegen null, geht der Kelly-Hebel gegen null. Das ist einem abrupten Abschalten nach einem großen Drawdown vorzuziehen.
- Kelly bestimmt neben dem Hebel die optimale Kapitalaufteilung zwischen Strategien anhand der Kovarianz ihrer Renditen.
- Verluste zwingen unter Kelly zur Verkleinerung des Portfolios. Dieses Verkaufen in die Verluste ist das übliche Ergebnis von Risikomanagement und gilt manchen Analysten als Ursache finanzieller Ansteckung.
- Die langfristige zusammengesetzte Wachstumsrate bei Verwendung des Kelly-Hebels ist proportional zum Quadrat der Sharpe Ratio und nicht zur durchschnittlichen Rendite.
- Bei gleicher Durchschnittsrendite ist deshalb das Portfolio mit dem kleineren Risiko vorzuziehen. Empirisch haben Niedrig-Beta-Portfolios im Allgemeinen geringeres Risiko und eine höhere Sharpe Ratio.
- Das vorzuziehende Niedrig-Beta-Portfolio wird gehebelt, um die maximale zusammengesetzte Wachstumsrate zu erreichen.
- Das Argument beruht auf der Gauß-Annahme. Weil die tatsächlichen Renditen dicke Ränder haben, ist zu viel Hebel auf gewöhnlich niedrig-beta Aktien mit Vorsicht zu verwenden.
- Mit der Kelly-Formel lässt sich exponentielles Wachstum des Eigenkapitals erreichen, aber nur bis zur gesamten Kapazität der Strategien.
- Ist diese Kapazität ausgeschöpft, muss weiteres Wachstum aus einer größeren Zahl von Strategien kommen.
- Liegt die Kapazität höher, als es die Kelly-Formel als umsichtig nutzbar ausweist, kann es Zeit sein, Anleger aufzunehmen.
- Diese Anleger tragen zumindest die Infrastrukturkosten, wenn nicht eine Performance Fee. Alternativ lassen sich Strategie und vor allem die Erfolgsbilanz einem größeren Hedgefonds für einen Gewinnbeteiligungsvertrag anbieten.

## Funktionsweise

- Für mehrere Portfolios ist der Vektor F gleich C hoch minus 1 mal M, mit der Kovarianzmatrix C der Portfoliorenditen und dem Vektor M der mittleren Excess Returns.
- Bei einem Dollar Eigenkapital und F gleich 3,2 und 1,5 hat das erste Portfolio den Marktwert 3,2 Dollar und das zweite 1,5 Dollar.
- Liegt die Summe der Beträge der Fi über dem Höchsthebel Fmax, ist es nicht wachstumsoptimal, alle Fi proportional auf Fmax zu kürzen.
- Ist Fmax viel kleiner als diese Summe, ist oft die gesamte Kaufkraft auf die Strategie mit dem höchsten mittleren Excess Return optimal.
- Die Formel g gleich F transponiert C F durch 2 gilt nur, wenn die verwendeten Hebel optimal sind; der risikofreie Zins ist im Beispiel null.
- Bei einem Bündel von Strategien ist zu entscheiden, ob das Kapital nach dem Eigenkapital des Gesamtportfolios zugeteilt wird, sodass gute Strategien schlechte kurzfristig subventionieren.
- Die Alternative wendet Kelly auf jede Strategie für sich an, sodass kürzlich schwache Strategien schnell enthebelt werden.

## Voraussetzungen


## Anwendung im Trading

- Ein Teil der Gewinne wird in Daten, Infrastruktur und Personal reinvestiert, analog zum Wachstum eines anderen Geschäfts.
- Höhere Frequenz verlangt technische Aufrüstung und teure historische Hochfrequenzdaten. Längere Haltedauern vergrößern die Kapazität stark, haben aber typischerweise niedrigere Sharpe Ratios und brauchen oft teure historische Fundamentaldaten.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Strategie 1 hat 30 Prozent mittleren Excess Return und 26 Prozent Volatilität, Strategie 2 hat 60 und 35 Prozent, bei Korrelation null und Gauß-Verteilung; die Kelly-Hebel sind 4,4 und 4,9, die Summe 9,3, und g beträgt 2,1.
- Bei Fmax gleich 2 werden sie proportional auf 0,95 und 1,05 gekürzt und g fällt auf 0,82; das Optimum ist F2 gleich 2 mit g gleich 0,96.
- Die Mean-Reversion-Strategie aus Beispiel 5.1 hat auf den Tagesrenditen des Testsets den Kelly-Hebel 18,4; Monte Carlo ergibt etwa 19, die historische Optimierung wieder 18,4.
- Russell 1000 und Russell 2000 haben einen Kelly-Hebel von etwa 1,8; die 3-fach-ETFs BGU und TNA liegen per Konstruktion darüber, und ihr Nettoinventarwert kann auf null gehen.
- SPY, Jahresmittel 11,23 Prozent, annualisierte Standardabweichung 16,91 Prozent, risikofreier Satz 4 Prozent, Überschussrendite 7,231 Prozent, Sharpe Ratio 0,4275, f = 0,07231 / 0,1691 hoch 2 = 2,528. Gehebeltes zusammengesetztes Wachstum 13,14 Prozent einschließlich Finanzierung. Ungehebelt 9,8 Prozent, nicht 11,23 Prozent. 100.000 Dollar Cash bedeuten einen Kauf von 252.800 Dollar SPY.
- Nach einem Verlust von 10 Prozent auf dieses SPY-Portfolio ist es noch 227.520 Dollar wert und das Eigenkapital 74.720 Dollar. Kelly verlangt die sofortige Kürzung auf 2,528 mal 74.720 Dollar = 188.892 Dollar.
- OIH, RKH und RTH, annualisierte mittlere Überschussrenditen 0,1396, 0,0294 und −0,0073. Das negative Mittel von RTH führt zum Kelly-Short. Die optimalen Hebel sind 1,2919, 1,1723 und −1,4882. Die annualisierte Kovarianzmatrix hat die Diagonale 0,1109, 0,0372 und 0,0420 sowie die Nebendiagonalen 0,0200, 0,0183 und 0,0269. Daraus folgen g = 15,29 Prozent und Sharpe Ratio 0,4751, über den 12,78 Prozent zusammengesetztem Wachstum von OIH allein. Der risikofreie Satz in der Rechnung ist 4 Prozent, täglich 0,04/252.
- Ein geometrischer Random Walk mit je 50 Prozent auf plus oder minus 1 Prozent pro Minute verliert ungehebelt und ohne Finanzierung 0,5 Basispunkte pro Minute, weil g = m − s hoch 2 / 2 bei m = 0 negativ ist.
- Global Alpha von Goldman Sachs verlor im August 2007 22,5 Prozent, Renaissance Technologies 8,7 Prozent in der ersten Augusthälfte und holte das meiste später auf. Mehrere Milliarden Dollar verschwanden in einer Woche. Kaum eines dieser Fonds hielt Mortgage-backed Securities. Der Verlust eines Fonds erzwang den Verkauf liquider Aktien, die Preise fielen, andere Statistical-Arbitrage-Fonds ohne solche Papiere verloren mit und verkauften ebenfalls.
- Qian empfiehlt, statt 60 zu 40 eine Aufteilung von 23 zu 77 zu wählen und das ganze Portfolio mit 1,8 zu hebeln, um bei gleichem Risiko eine höhere Sharpe Ratio zu erreichen.

## Unterschiedliche Quellenpositionen

- Mathematisch ist Kelly auf das gesamte Portfolio optimal, solange erwartete Renditen und Volatilitäten unverändert bleiben.
- Der Autor hält die getrennte Anwendung je Strategie für praktischer, damit eine underperformende Strategie schnell ausläuft; nach einem schweren Drawdown ist unklar, ob die Erwartungen noch dieselben sind.
- Die Erfahrung des Autors ist, dass Kelly je Strategie praktischer ist, damit jede bei Underperformance schnell verkümmert, als die Kelly-Allokation über alle Strategien.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 206–225 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-015-p206-p225|S. 206–225]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 343–362 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-019-p343-p362|S. 343–362]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 175–178 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-012-p175-p178|S. 175–178]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 179–198 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-013-p179-p198|S. 179–198]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-001-p001-p020|S. 1–20]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-002-p020-p039|S. 20–39]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-003-p039-p058|S. 39–58]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-004-p058-p077|S. 58–77]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-005-p077-p096|S. 77–96]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-007-p115-p134|S. 115–134]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-008-p134-p153|S. 134–153]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-009-p153-p172|S. 153–172]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-010-p172-p191|S. 172–191]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-011-p191-p210|S. 191–210]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-012-p210-p229|S. 210–229]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-014-p248-p267|S. 248–267]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-015-p267-p286|S. 267–286]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-016-p286-p305|S. 286–305]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-017-p305-p324|S. 305–324]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-022-p400-p419|S. 400–419]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-023-p419-p438|S. 419–438]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 438–457 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-024-p438-p457|S. 438–457]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-025-p457-p476|S. 457–476]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-027-p495-p514|S. 495–514]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-028-p514-p533|S. 514–533]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-029-p533-p552|S. 533–552]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-030-p552-p571|S. 552–571]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-031-p571-p590|S. 571–590]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-034-p628-p647|S. 628–647]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 856–875 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-046-p856-p875|S. 856–875]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 875–883 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-047-p875-p883|S. 875–883]]

## Verwandte Themen
