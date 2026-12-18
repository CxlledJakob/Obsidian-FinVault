---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Kanalindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Bollinger Bands


## Kurzdefinition

- Die Bänder liegen eine Standardabweichung über und unter dem Moving Average, der als wahrer Wert oder Mean gilt.
- Für den praktischen Handel wird eine Position erst eröffnet, wenn der Preis um mehr als entryZscore Standardabweichungen vom Mittel abweicht.
- Geschlossen wird, wenn der Preis auf exitZscore Standardabweichungen vom Mittel zurückgekehrt ist, mit exitZscore kleiner als entryZscore.

## Kernaussagen

- Die Bänder bestehen aus zwei Kanälen und einer Mittellinie, und diese Mittellinie ist ein Exponential Moving Average.
- Grundlage ist die Idee, dass der Preis zum Mean zurückkehrt.
- Oberes und unteres Band werden zu Kurszielen.
- Im Aufwärtstrend gilt die Rotation zum unteren Band als überverkauft und als Kaufgelegenheit.
- Auf dem GLD-USO-Preisspread mit entryZscore 1 und exitZscore 0 erreicht die Bollinger-Strategie 17,8 Prozent APR und eine Sharpe Ratio von 0,96, besser als die lineare Strategie auf demselben Spread. Die kumulierten Renditen zeigt Abbildung 3.3.
- Ist exitZscore gleich 0, wird am aktuellen Mittel geschlossen. Ist exitZscore gleich minus entryZscore, wird erst geschlossen, wenn das gegenüberliegende Band ein Signal der anderen Seite auslöst. Zu jedem Zeitpunkt wird null oder eine Einheit gehalten, long oder short.
- Ein kurzer Lookback und kleine Beträge von entryZscore und exitZscore verkürzen die Haltedauer, erhöhen die Zahl der Roundtrips und führen allgemein zu höheren Gewinnen.
- entryZscore wird auf einem Trainingsset optimiert. Mittel und Standardabweichung laufen über einen Lookback, der ebenfalls frei ist oder gleich der Halbwertszeit gesetzt wird.
- Schoenberg und Corwin (2010) zeigen, dass Ein- oder Ausstieg an zwei oder mehr Bollinger-Bändern nie optimal ist. Es gibt immer ein einzelnes Ein- und Ausstiegsniveau mit höherer durchschnittlicher Backtest-Rendite; sie nennen es all-in.
- Eine Bollinger-Band-ähnliche Strategie shortet das Portfolio long 0,3906 Kontrakte VX und long ein Kontrakt ES, sobald dessen Wert um eine Standardabweichung der im Trainingsset bestimmten Residuen abweicht.
- Die Standardabweichung dieser Residuen beträgt 2.047 Dollar.
- Die Koeffizienten und diese Residualstreuung stammen nur aus den ersten 500 Tagen nach August 2008.
- Auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 beträgt die annualisierte Rendite 12,3 Prozent bei einer Sharpe Ratio von 1,4.
- Besonders profitabel war die Strategie um die Herabstufung der US-Bonität durch Standard & Poor's.
- Die kumulierten Renditen zeigt Abbildung 5.12.
- John Bollinger entwickelte die Bollinger Bands in den 1980er Jahren: ein Band über und ein Band unter dem tatsächlichen Preis des Assets.
- Die zwei Bänder oder Envelopes werden mit zwei Standardabweichungen des gleitenden Durchschnitts der letzten 20 Tage berechnet.
- Zwei Standardabweichungen zielen auf ein 95-Prozent-Konfidenzintervall, dass die Daten in diese Spanne fallen.
- Trifft der Preis das obere Band, gilt das als überkauft; trifft er das untere Band, gilt das als überverkauft.
- Auf Bloomberg erzeugt man die Bänder mit BOLL <GO>.
- Abbildung 5.15 zeigt ein Bollinger-Band-Chart des S&P 500.
- Die meisten Umsetzungen setzen die Grenzen für Short und Long als Abstände von der Mitte des Spreads statt als Abstände von den Extremen. Bollinger-Bänder, Mittel plus oder minus eine Standardabweichung, sind das klassische Beispiel.
- Wie viel Stabilität dieser Wechsel wirklich bringt, ist bestreitbar: die Standardabweichung wird aus allen Daten gerechnet, die Extreme eingeschlossen, und weil die Beobachtungen quadriert werden, erhalten die Extremwerte proportional mehr Gewicht.
- Robuste Verfahren schließen die extremsten Werte aus oder, in anspruchsvolleren Anwendungen, gewichten sie herunter, bevor Mittel und Standardabweichung berechnet werden.
- Zwischen der Standardabweichung einer Verteilung und der Spannweite gibt es keine eindeutige Beziehung. Viele setzen, oft ohne es zu merken, eine Normalverteilung voraus und lesen Mittel plus oder minus eine Standardabweichung als Zwei-Drittel-Wahrscheinlichkeit und plus oder minus zwei Standardabweichungen als 95 Prozent.
- Finanzdaten sind typischerweise nicht normal, mit Asymmetrie und deutlich mehr Beobachtungen mehrere Standardabweichungen vom Mittel, den sogenannten schweren Rändern. Schwer sind diese Ränder nur im Vergleich zur Normalverteilung, nicht im Vergleich zu dem, was in Finanzdaten typisch ist.
- Schwanzwahrscheinlichkeiten der Normalverteilung sind eine häufige Ursache von Fehlrechnung und gewöhnlich einer Unterschätzung des Risikos.
- Credit Suisse First Boston bietet ein Werkzeug, das ein Paarhandelsmodell vom Bollinger-Typ optimal an ein vorgegebenes Aktienpaar anpasst: es sucht über Fenster fester Breite, simuliert ein Modell aus Mittel plus oder minus Standardabweichung, vergleicht die Modelle nach simuliertem Gewinn über Fensterlänge und Bandbreite und nennt das gewinnhöchste Modell.
- Ähnliche Werkzeuge bieten Goldman Sachs, Reynders Gray und Lehman Brothers. Sich allein auf eine so flache Datenanalyse zu verlassen, ist gefährlich.
- Als die Volatilität in manchen Branchen sank, der Versorgersektor ist das Beispiel von Gatev und anderen, wurden rohe Standardabweichungsregeln unbrauchbar, weil die erwartete Rendite eines Trades unter die Transaktionskosten fiel.
- In den späten 1980er- und frühen 1990er-Jahren war der praktische Wert dieser Feinheiten gering, weil die Reversion so breit und über so viele Aktien sichtbar war, dass gute Renditen nur durch absichtlich schlechte Praxis zu verfehlen waren. Dieses reiche Umfeld gibt es seit mehreren Jahren nicht mehr.

## Funktionsweise

- Ein Bollinger-Band-Modell schöpft Gewinne aus einer mean-revertierenden Preisreihe, indem verkauft wird, sobald der Preis eine Schwelle überschreitet, und gekauft wird, sobald er unter eine Schwelle fällt.
- Das lineare Gegenstück kauft oder verkauft bei jedem Preisschritt, sodass der gesamte Marktwert ungefähr proportional zur negativen Abweichung vom Mittel ist. Trader nennen das Averaging-in oder Scaling-in.
- Die Preisdynamik, die das Band abschöpfen soll, ist die Ornstein-Uhlenbeck-Formel dy(t) = (λy(t−1) + μ)dt + dε. Die Preisänderung im nächsten Zeitabschnitt ist proportional zur Differenz aus Mittelpreis und aktuellem Preis.
- Long-Einstieg, wenn der Z-Score unter minus entryZscore liegt, Long-Ausstieg, wenn er mindestens minus exitZscore erreicht; Short-Einstieg oberhalb von entryZscore, Short-Ausstieg bei höchstens exitZscore.
- Die Long-Stückzahl wird am Einstieg auf 1 und am Ausstieg auf 0 gesetzt, die Short-Stückzahl auf minus 1 beziehungsweise 0, und an Tagen ohne Signal wird der Vortageswert fortgeschrieben; die Nettostückzahl ist die Summe beider Seiten.
- Die lineare Strategie skaliert die Stückzahl fortlaufend mit der Abweichung und ist damit der Grenzfall ohne festes Band; sie ist fast parameterfrei und deshalb am wenigsten anfällig für Data Snooping, aber unpraktisch, weil die maximale Kapitalbindung unbekannt ist.
- Eine Bollinger-Band-ähnliche Mean-Reversion-Strategie shortet das Portfolio aus 0,3906 VX und einem ES, sobald dessen Wert um eine Standardabweichung der im Trainingsset bestimmten Residuen abweicht.
- Beim Bollinger Band hängt die Lage der Bänder von der jüngeren Volatilität der Zeitreihe ab; Bänder können stattdessen auch ein fester Prozentsatz über und unter dem gleitenden Durchschnitt sein.
- In der Bandregel setzt das Aufwärtsdurchstoßen des oberen Bandes die Ausgabe auf +1, und dieser Wert bleibt, bis das untere Band nach unten durchstoßen wird und die Ausgabe auf −1 wechselt.
- Zu einem nichtlinearen Modell liefert die Taylor-Entwicklung meist eine einfachere lineare Näherung; eine Begründung ist nötig, warum sie nicht genügt, außer in den seltenen Fällen, in denen die Terme niedriger Ordnung verschwinden und die realistische Finanzzeitreihen selten beschreiben.
- Eine einfache Mean-Reversion auf dem ES geht short, wenn der Preis plus zwei gleitende Standardabweichungen seines gleitenden Durchschnitts überschreitet, und kauft, wenn er minus zwei unterschreitet.
- Geschlossen wird, wenn der Preis wieder innerhalb einer gleitenden Standardabweichung um den gleitenden Durchschnitt liegt.
- Bollinger-Bänder weiten sich, wenn die Preise volatiler werden.
- Ein Standardabweichungskanal, manchmal Bollinger-Bänder genannt, verändert seine Breite mit der Volatilität. Ein symmetrischer Kanal um einen gleitenden Durchschnitt ist für Aktien und Futures nützlich, der Standardabweichungskanal für Optionshändler.
- Bollingers Schritte lauten: einen 21-Tage-EMA berechnen, von jedem Schlusskurs diesen EMA abziehen, jede Abweichung quadrieren und summieren, die Summe durch die EMA-Länge teilen und aus der mittleren quadrierten Abweichung die Quadratwurzel als Standardabweichung ziehen.
- Das Band wird breiter, wenn die Volatilität steigt, und enger, wenn sie fällt. Ein enges Band kennzeichnet einen schläfrigen, ruhigen Markt.

## Voraussetzungen


## Anwendung im Trading

- Auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 beträgt die annualisierte Rendite dieser Strategie 12,3 Prozent bei einer Sharpe Ratio von 1,4.
- Besonders profitabel war sie um die Herabstufung der US-Bonität durch Standard & Poor's.
- Die Standardabweichung der Residuen aus dem Trainingsset beträgt 2.047 Dollar; das Trainingsset sind die ersten 500 Tage nach August 2008.
- Große Marktbewegungen brechen tendenziell aus flachen Basen aus. Bollinger-Bänder helfen, den Übergang von ruhigen zu aktiven Märkten zu erkennen.
- Enge Bollinger-Bänder helfen, Optionen zu kaufen, wenn die Volatilität niedrig und die Optionen relativ billig sind. Weite Bänder helfen, Optionen zu schreiben, wenn die Volatilität hoch und die Optionen teuer sind.
- Der Kauf von Optionen ist ein Verliererspiel, Profis schreiben Optionen. Weite Bollinger-Bänder können anzeigen, wann das Schreiben aktiver sein soll.
- Wer Aktien oder Futures statt Optionen handelt, nimmt besser gewöhnliche Kanäle als Gewinnziele, weil ein Bollinger-Band ein bewegliches Ziel ist.
- Eine einfache Bollinger-Band-Strategie auf dem VIX verkauft zwei Standardabweichungen über einem EWMA und kauft zwei Standardabweichungen unter einem EWMA und steigt am Schluss des nächsten Tages aus.
- Seit Januar 1990 waren 62,2 Prozent der Geschäfte Gewinntrades. Der durchschnittliche Gewinner betrug 1,05 Punkte, der durchschnittliche Verlierer 0,93 Punkte.
- Die Strategie ließe sich verbessern, indem die Parameter angepasst und Kauf- und Verkaufsniveau getrennt gesetzt werden, um die Asymmetrie der Bewegungen zu berücksichtigen.
- In der Praxis ist das System unbrauchbar, weil der Kassa-VIX nicht gehandelt wird. Was sich leicht bepreisen lässt, ist gewöhnlich schwer zu handeln.
- Der wesentliche Gedanke bleibt: Große Bewegungen der impliziten Volatilität kehren sich oft um. Das ist beim Eingehen von Optionspositionen zu beachten.
- Sinclair kauft oder verkauft den VIX nach einer einfachen Bollinger-Band-Regel, sobald der VIX um einen bestimmten Betrag von seinem gleitenden Durchschnitt abgewichen ist.
- Die Abweichung des VIX vom einfachen gleitenden Durchschnitt sieht annähernd normal aus, ist aber deutlich fat-tailed und schief.
- Die Schiefe ließe sich durch getrennte Bänder für Kauf und Verkauf ansprechen; das Beispiel tut das nicht.
- Das VIX-Bollinger-Beispiel ist keine realistische Handelsidee. Es soll zeigen, dass Gleichung 8.46 auch dann etwas trägt, wenn die vereinfachenden Annahmen nicht gelten.

## Regeln und Kriterien

- entryZscore ist ein freier Parameter und wird auf einem Trainingsset optimiert; Mittel und Standardabweichung werden über einen Lookback gerechnet, der ebenfalls optimiert oder gleich der Halbwertszeit gesetzt werden kann.
- Ist exitZscore gleich 0, wird am aktuellen Mittel geschlossen.
- Ist exitZscore gleich minus entryZscore, wird geschlossen, wenn der Preis das gegenüberliegende Band so weit durchstößt, dass ein Signal mit umgekehrtem Vorzeichen entsteht.
- Zu jedem Zeitpunkt ist entweder null oder eine Einheit long oder short investiert, deshalb sind Kapitalzuteilung und Risikosteuerung einfach.
- Ein kurzer Lookback und kleine Beträge von entryZscore und exitZscore geben eine kürzere Haltedauer, mehr Round-Trips und in der Regel höhere Gewinne.
- Scaling-in mit mehreren Bändern benutzt entryZscore gleich 1, 2, 3 bis N und exitZscore gleich 0, 1, 2 bis N minus 1; N wird auf Trainingsdaten optimiert.
- Der Gipfel der Gewinn- und Verlustfunktion des VIX-Trades liegt nahe dem theoretischen Punkt von 0,75 Standardabweichungen.
- Aggressives Scalping kann mehr Gewinn erzeugen. Das linke Ende der Kurve fällt viel schneller ab, deshalb ist es wahrscheinlich sicherer, etwas seltener als optimal zu handeln.

## Risiken und Grenzen

- Der gleitende Durchschnitt beruht nur auf dem Preis und zeichnet die Wanderung des Means unvollständig.
- Zeit, Preis und Volumen im Marktprofil zeigen die Wanderung des Means vollständiger.
- Schoenberg und Corwin (2010) zeigen, dass Ein- oder Ausstieg an zwei oder mehr Bollinger-Bändern nie optimal ist: es gibt immer ein einzelnes Niveau, von ihnen all-in genannt, mit höherer durchschnittlicher Rendite im Backtest.
- Der Beweis nimmt an, dass die Wahrscheinlichkeit p, vor der Rückkehr zum Endpreis noch weiter abzuweichen, über die Zeit konstant ist.
- Ist die Volatilität nicht konstant, ist auch p nicht konstant, und Scaling-in liefert dann voraussichtlich eine bessere realisierte Sharpe Ratio, wenn schon nicht mehr Gewinn.
- Scaling-in ist in der Stichprobe nie optimal, kann die All-in-Methode außer Stichprobe aber übertreffen.
- Das Bollinger-Band als Schwellenmodell ist anfälliger für Data-Snooping-Bias als das lineare Gegenstück, weil nichtlineare Modelle komplizierter sind und gewöhnlich mehr freie Parameter haben.
- Ein hoher Standardabweichungsfaktor lässt die Bänder übermäßig vom Preis abweichen, sodass sie praktisch wenig nützen.

## Beispiele

- Auf dem Preis-Spread von GLD und USO mit entryZscore gleich 1 und exitZscore gleich 0 erreicht die Bollinger-Strategie 17,8 Prozent APR und eine Sharpe Ratio von 0,96 und verbessert damit die lineare Variante.
- Darf alle fünf Minuten ein- und ausgestiegen werden, liegt die Sharpe Ratio ohne Transaktionskosten bei etwa 3.
- Nach Abzug von 1 Basispunkt Transaktionskosten fällt die Sharpe Ratio auf minus 3, und die Strategie wird sehr unprofitabel.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 120–139 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-010-p120-p139|S. 120–139]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-005-p077-p096|S. 77–96]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 77–96 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-005-p077-p096|S. 77–96]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 163–175 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-013-p163-p175|S. 163–175]]

## Verwandte Themen
