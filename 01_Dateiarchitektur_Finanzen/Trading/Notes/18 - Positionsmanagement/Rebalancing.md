---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Portfolioführung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Rebalancing


## Kurzdefinition

- Rebalancing versucht, das Portfolio auf seine ursprüngliche Asset-Allokation zurückzuführen.

## Kernaussagen

- Das Portfolio muss nicht jeden Tag aus derselben festen Instrumentenmenge oder denselben Gewichten bestehen; bei vielen Aktienportfolio-Strategien kommt der Vorteil gerade aus der täglichen Auswahl oder Neugewichtung.
- Das tägliche Rebalancing gehebelter ETFs erzeugt kurzfristiges Momentum.
- Nahe dem Schluss verkauft der Sponsor bei negativer Portfoliorendite die Komponenten und kauft bei positiver.
- Eine große Indexänderung erzeugt Momentum in derselben Richtung für gehebelte Long- und Short-ETFs, weil der Short-ETF bei steigendem Index Shorts abbaut und damit kauft.
- Indexänderungen erzwingen Käufe bei Aufnahme und Verkäufe bei Löschung und erzeugen unmittelbar danach Momentum.
- Das Schlusskapitel nennt das Rebalancing gehebelter ETFs zum Handelsschluss als ausnutzbare Unvollkommenheit, neben der Regression zum Mittel und den Roll Returns bei Futures.
- Kelly auf jede Strategie einzeln enthebelt schlecht laufende Strategien schnell.
- Die Allokation über das Gesamtportfolio lässt gute Strategien schlechte kurzfristig subventionieren und ist mathematisch nur bei unveränderten Erwartungen optimal.
- Mean-Reversion-Handel mit Preisspreads ist einfacher als mit Logpreisspreads, weil nur die Logversion die Kapitalgewichte konstant halten muss und deshalb fortlaufendes Rebalancing erzwingt.
- Im GLD-USO-Vergleich liegt der Logpreisspread bei 9 Prozent APR und einer Sharpe Ratio von 0,5, unter den etwa 10,9 Prozent und 0,59 des Preisspreads, und das bevor die zusätzlichen Transaktionskosten des täglichen Rebalancings abgezogen sind.
- Die lineare Strategie selbst ist unpraktisch, weil sie ständig infinitesimal rebalanciert und unbegrenzte Kaufkraft verlangt.
- Konstanter Hebel 3 auf einem Portfolio, das den MSCI US REIT Index RMZ abbildet, erzwingt nach einem starken Tagesverlust Verkäufe über das Buch und nach einem Anstieg Käufe, besonders zum Handelsschluss.
- Die Teststrategie kauft DRN, wenn die Rendite vom Vortagesschluss bis 15 Minuten vor Schluss größer als 2 Prozent ist, und verkauft unter minus 2 Prozent, mit Ausstieg am Schluss.
- Vom 12. Oktober 2011 bis 25. Oktober 2012 beträgt die APR 15 Prozent und die Sharpe Ratio 1,8.
- Das Momentum stammt aus den zugrunde liegenden Aktien und sollte auch ungehebelte ETFs wie SPY nahe dem Schluss treffen; der gehebelte ETF vergrößert nur den Effekt.
- Die Rendite sollte mit dem aggregierten Vermögen aller gehebelten ETFs steigen; Ende Januar 2009 betrug es 19 Milliarden Dollar, Long und Short, nach Cheng und Madhavan 2009.
- Eine Bewegung des SPX um 1 Prozent erzwingt Käufe oder Verkäufe von etwa 17 Prozent des Market-on-Close-Volumens.
- Ein großer Mittelzufluss in gehebelte Long-ETFs erzeugt positives Momentum der Aktien, ein Zufluss in inverse ETFs negatives.
- Ein Verkauf gehebelter Long-ETFs am Tag eines starken Indexanstiegs könnte das Momentum neutralisieren; die Backtests zeigen, dass das nicht oft geschah.
- Eine aktuellere Analyse veröffentlichten Rodier, Haryanto, Shum und Hejazi 2012.
- Konstanter Hebel 5 auf zunächst 100.000 Dollar verlangt nach einem Verlust von 10.000 Dollar die Liquidation weiterer 40.000 Dollar, damit der Marktwert 450.000 Dollar beträgt, und nach einem anschließenden Gewinn von 20.000 Dollar den Zukauf von 80.000 Dollar, damit er 550.000 Dollar beträgt.
- Dieses Verkaufen in die Verluste wird als Ansteckungskanal der Quant-Krise vom August 2007 genannt, nach Khandani und Lo 2007: Fonds mit ähnlichen Positionen liquidieren nacheinander und verstärken die Verluste.
- Unter einer Bruttohebel-Grenze, die weit unter der Summe der Kelly-Hebel liegt, ist das proportionale Herunterskalieren aller Strategien oft nicht wachstumsmaximal; dann geht die Kaufkraft in die Strategie mit der höchsten Wachstumsrate.
- CPPI setzt das Handels-Unterkonto nur bei einem neuen High Water Mark wieder auf den Anteil D auf und überträgt bei Verlusten kein Cash; die Ordergröße fällt dadurch schneller als bei einem festen Hebel f mal D auf dem Gesamtkonto.
- CPPI auf einem Mehrstrategien-Konto kann dazu führen, dass profitable Strategien unprofitable subventionieren und der Drawdown das ganze Bündel nie abschaltet.
- Die Gewichte gleichgewichteter Portfolios laufen fortlaufend von ihren Zielwerten weg und erzwingen häufiges Rebalancing mit deutlich höheren Transaktionskosten.
- Häufiges Rebalancing verkauft jüngste Gewinner und kauft jüngste Verlierer und läuft damit dem Momentum-Effekt entgegen.
- West und Larson (2014) schreiben, Smart Beta verdiene rund 2 Prozent mehr als kapitalisierungsgewichtete Indizes, und das Rebalancing, nicht die Gewichtungsmethode, erzeuge den größten Teil dieser Mehrrendite.
- Booth und Fama (1992) zeigen allgemein, dass Rebalancing-Gewinne aus Mean Reversion zu jährlichen Gewinnen von 2 Prozent über Benchmark-Portfolios führen.
- Smart-Beta-Anleger können dieselbe Zusatzrendite daher möglicherweise schon mit einem rebalancierten Aktien-Anleihe- oder Sektorportfolio erzielen.
- Zinsänderungen beeinflussen Aktienkurse, weil sie die Diskontsätze ändern, und erklären Kursbewegungen oft eher als Revisionen der Leistungserwartungen. Sie treffen alle Aktien, wenn auch in unterschiedlichem Maß.
- Wer eine starke Meinung zur Richtung der Zinsen hat, soll den Mix aus Aktien, Anleihen und Kasse neu gewichten, statt Zinsprognosen für die Auswahl einzelner Aktien zu nutzen.
- Sich bei der Einzelaktienauswahl auf Zinsprognosen zu stützen ist ein Verlustspiel, weil Zinsverschiebungen alle Aktien treffen, wenn auch in unterschiedlichem Maß.
- Oft erklären Änderungen der Zinsen und nicht Revisionen der Leistungserwartungen die Aktienkursbewegungen.
- Das traditionelle Portfolio aus 60 Prozent S&P 500 und 40 Prozent Barclays U.S. Aggregate ist statisch alloziert und hat kein Volatilitäts-Rebalancing, was weniger optimal sein kann.
- Eine Methode, die erwartete Rendite eines Risk-Parity-Portfolios zu heben, ist das Balancieren nach Risiko: die Größen werden auf eine feste Risikoallokation rebalanciert.
- Mit einem festen Volatilitätsziel bleibt das Portfolio systematisch und wird dynamischer, optimiert die Renditen und kann Drawdowns in turbulenten Zeiten senken.
- Backtests zeigen, dass eine Ausweitung über Aktien und Festzins hinaus zusammen mit dynamischer Positionsverschiebung und dem Halten einer festen Volatilität Sharpe Ratios maximieren und Drawdowns minimieren kann.
- Der Benchmark dieses Risk Parity ist 60 Prozent S&P 500 und 40 Prozent Barclays U.S. Aggregate Bond Index; Abbildung 6.3 zeigt die historische indexierte Gesamtrendite unter der Annahme von Compounding.
- Im klassischen Gewicht von etwa 60 Prozent Aktien stecken grob 90 Prozent des Risikos, deshalb reicht die statische Gewichtsaufteilung als Risikoausgleich nicht.
- Ein gleichgewichteter Index gibt jeder Aktie anfangs denselben prozentualen Anteil, im ABC-Beispiel Summe aus Preis geteilt durch sich selbst gleich 3, also je 33,33 Prozent. Sobald einzelne Aktien andere schlagen, verschieben sich die Gewichte, und der Index ist nicht mehr gleichgewichtet.
- Gleichgewichtete Indizes werden periodisch rebalanciert, damit jede Aktie wieder ungefähr denselben Wertanteil hat.
- Beispiel: Startkurse 80, 20 und 50, später 76, 25 und 51. Der Index steht bei 76/80 + 25/20 + 51/50 = 0,95 + 1,25 + 1,02 = 3,22, B hat den größten Anteil. Das Rebalancing setzt 76/76 + 25/25 + 51/51 = 3,00.
- Damit die Reihe stetig bleibt, wird der Index nach dem Rebalancing mit dem Zuwachs der vorigen Periode multipliziert. Im Beispiel ist der Faktor 3,22/3,00 = 1,0733, weil der Index um 7,33 Prozent gestiegen ist.
- Eine seltenere Variante gewichtet geometrisch. Der Wert eines Index aus n Aktien ist die n-te Wurzel des Produkts der Preisverhältnisse. Der Startwert des ABC-Index ist (80/80 × 20/20 × 50/50) hoch 1/3 = 1,00; danach ist er das Produkt aus heutigem durch gestrigem Kurs, gezogen zur Potenz 1/n.
- Ein Portfoliomanager, der ein Portfolio periodisch rebalancieren muss, trägt mit Näherrücken der Rebalancing-Periode eine Short-Volatilitäts-Position. Die Kosten des Rebalancings sind typischerweise höher bei hoher Volatilität, weil sich die Bid-Ask-Spreads weiten.
- Diese Short-Volatilitäts-Position lässt sich absichern, indem eine Long-Volatilitäts-Position im VIX eingegangen wird.
- Dynamisches Hedging kauft oder verkauft den Basiswert periodisch, um eine gewünschte Position zu halten, am häufigsten eine delta-neutrale Optionsposition.
- Bei der theoretischen VIX-Nachbildung heben sich die Gammas der gekauften und der verkauften Strip ungefähr auf. Das Gesamtgamma liegt nahe null, und ein delta-neutrales Nachsichern ist nicht nötig. Die Position kann bis zum Verfall des VIX-Kontrakts getragen werden.
- Darf das anfängliche feste Gewicht mit der Performance der Kategorien gleiten, kann der Unterschied zu einem echt festen Gewicht erheblich sein.
- Der quartalsweise auf die festen Gewichte zurückgesetzte Index schlägt den Index mit gleitenden Gewichten. Der größte Teil dieser Outperformance entsteht im dritten Quartal.
- Das feste Gewicht senkt das Aktienexposure zu Beginn der Periode unmittelbar vor einem starken Marktrückgang.
- Die Jahresrendite aus festen 50-zu-50-Gewichten auf den Jahresrenditen der Kategorien wird quartalsweise nur mit gleitenden Gewichten nachgebildet, nicht mit in jedem Quartal erneut festen 50-zu-50-Gewichten.
- Bei der Renditeattribution und bei der Risikoattribution sind die Rebalancing-Regeln der Benchmark offenzulegen. Bei einem Benchmarkwechsel sind die alte Benchmark und das Datum anzugeben.
- Im Beispiel wird monatlich rebalanciert. Die Benchmark besteht aus 5 Prozent EUR Cash Index Z, 60 Prozent EUR Stock Index X und 35 Prozent World Stock Index Y.
- Für die Ex-ante-Risikoanalyse wird angenommen, dass die strategische Asset-Struktur des Portfolios bei monatlichem Rebalancing über die Zeit stabil bleibt.
- Firmen müssen den Einfluss des Portfolioumschlags offenlegen und wie dieser Umschlag ihre Annahme über die Stabilität der künftigen Asset-Struktur beeinflusst.
- Portfoliorevision ist der allgemeine Fall von Erwerb und Veräußerung. Die Portfolioselektion ist der Spezialfall der Revision eines reinen Cash-Portfolios und teilt alle Probleme der Selektion plus weitere.
- Erwartungen an Ertragskraft, Dividendenpotenzial, Risiko, Kovarianz mit anderen Papieren, der Kurs, das Zinsniveau oder die Nutzenfunktion und die vom Vermögen abhängige Risikoaversion können sich ändern. Jeder dieser Faktoren kann das Portfolio suboptimal machen und eine Revision nötig machen.
- Ein mit Gewinn verkauftes Asset wird besteuert und senkt die reinvestierbaren Mittel. Eine leicht unterlegene Position zu halten kann besser sein, wenn die Kapitalertragsteuer jeden Vorteil aufzehrt.
- Kauf oder Verkauf verursacht Transaktionskosten. In der Selektion ließ sich das ignorieren, weil die Kosten unabhängig von der Auswahl anfallen sollten. Bei der Revision nicht.
- Die Kelly-Allokation bleibt nur optimal, wenn das Kapital fortlaufend an das jeweils neue Eigenkapital angepasst wird.
- Praktisch erfolgt diese Anpassung mindestens einmal am Ende jedes Handelstags.
- Zusätzlich wird F* selbst periodisch neu geschätzt, aus dem jüngsten nachlaufenden Mittel der Rendite und der nachlaufenden Standardabweichung.
- Die Lookback-Länge richtet sich nach der mittleren Haltedauer. Bei Positionen von etwa einem Tag ist die Faustregel ein Lookback von sechs Monaten. Ein kurzes Lookback nimmt Strategien, deren Performance nachlässt, das Exposure allmählich.
- F* täglich zu aktualisieren, ist keine Last, sobald ein Programm dafür vorliegt.
- Das enge Folgen der Kelly-Formel erzwingt häufiges Rebalancing und das Realisieren von Verlusten. Die meisten Händler bevorzugen deshalb Half-Kelly. Der niedrigere Hebel verkleinert die Verkäufe des Risikomanagements.
- Latané: In jedem der n Jahre ein Portfolio zu wählen ist nicht dasselbe, wie zu Beginn ein Portfolio für alle n Jahre festzulegen.
- Bleibt die gewünschte Mischung bei 40 Prozent Anleihen und 60 Prozent Aktien, haben sich aber die relativen Preise geändert, muss der Verwalter kaufen und verkaufen, um die Anteile wiederherzustellen.
- In der wirklichen Welt ändert sich das Spektrum der Lagen fortlaufend, und eine im Grenzfall stetige Portfolioumschichtung gehört zu einem optimalen Vorgehen. Wegen der Transaktionskosten erfolgt die Umschichtung praktisch in diskreten Schritten.
- Transaktionskosten, Marge und Steuern lassen sich in die Theorie aufnehmen. Dafür wird Bellmans dynamische Programmierung benutzt.
- Der Kaufman-and-Broad-Hedge wurde nicht bis zum Verfall unverändert gehalten, sondern in den folgenden Monaten in Stufen geschlossen, während sich die Preise von der Gegend (38, 17) nach etwa (58, 36) bewegten.
- Weil die Renditen bis zum Abschnitt über serielle Korrelation als zeitlich unabhängig angenommen werden, wird zu jedem Entscheidungspunkt dasselbe Problem gelöst und das Portfolio auf die optimalen Anteile des dann vorhandenen Kapitals zurückgesetzt.
- Bei serieller Abhängigkeit bleibt diese periodenweise Neuoptimierung ohne Kenntnis späterer Renditen nur für den logarithmischen Endnutzen optimal. Hakansson und Liu zeigen zusätzlich, dass die optimale Investitionsfolge auch dann von der Folge der Vermögensstände unabhängig ist.
- Im nichtstationären Fall dürfen Geduld, Zahl der Anlagen, Renditen, Zins und Nichtkapitaleinkommen von Periode zu Periode wechseln. Die Lösung bleibt qualitativ die stationäre, das Portfolio wird aber mit den periodenbezogenen Parametern neu bestimmt.
- Bei endlichem Horizont steigt der konsumierte Anteil mit der Zeit, und am letzten Entscheidungspunkt wird das gesamte Kapital konsumiert und nichts reinvestiert.
- Das universelle Portfolio ist in jeder Periode das erfolgsgewichtete Mittel aller konstant rebalancierten Portfolios und erreicht asymptotisch die Wachstumsrate des besten konstant rebalancierten Portfolios bei Vorauskenntnis der realisierten Preisrelativfolge. In der ersten Periode ist es gleichgewichtet. Transaktionskosten sind null.
- Ein Buy-and-Hold-Index wie der S&P ändert seine Gewichte mit den relativen Preisen. Evans sowie Cheng und Deets zeigen, dass er sich empirisch deutlich von einem Index mit festen Investitionsanteilen unterscheidet. Rolls Wiederholung der Tests mit einem rebalancierten, wöchentlich gleichgewichteten Index ergab keinen Unterschied in den Schlüssen.
- Die Growth-Optimum-Regel ist myopisch, es wird nur zwischen aufeinanderfolgenden Perioden optimiert. Nach dem Separationstheorem von Hakansson und Liu ist die optimale Investitionsfolge auch bei zeitlich abhängigen Renditen unabhängig von der Folge der Vermögensniveaus.
- MacLean, Ziemba und Li ersetzen die übliche Umschichtung an festen oder variablen Zeitpunkten durch eine Regel, die umschichtet, sobald das Vermögen eine obere oder untere Schranke erreicht.
- MacLean, Ziemba und Li (2005) rebalancieren nicht zu festen oder variablen diskreten Zeitpunkten, sondern wenn das Vermögen eine obere oder eine untere Grenze erreicht.
- Dieses Rebalancing an den Kontrollgrenzen gibt mehr Kontrolle über Abwärtsrisiko und Aufwärtswachstum als ein Erwartungsnutzenansatz mit festen Rebalancing-Zeiten bei Aktien, Anleihen und Cash.
- Ein konstant rebalanciertes Portfolio hält in jeder Periode dieselben Gewichte b und erzielt auf einer Kursfolge das Vermögen S_n(b) = Π b′x_i, bei Startvermögen 1.
- Ziel ist das Maximum S* dieser Vermögen über alle konstanten Rebalancing-Portfolios, gewählt mit Kenntnis der gesamten Folge. Das universelle Portfolio ist der leistungsgewichtete Durchschnitt aller solcher Portfolios und verwendet dabei nur die Vergangenheit.
- Für jede beschränkte Kursfolge haben S_n und S* denselben exponentiellen Exponenten erster Ordnung: (1/n) ln S_n − (1/n) ln S* geht gegen 0.
- Der Durchschnitt von Exponentialfunktionen hat unter Glattheitsbedingungen dieselbe asymptotische Wachstumsrate wie das Maximum. Deshalb kommt das Gemisch aller konstanten Rebalancing-Strategien an das beste einzelne heran.
- Ein konstant rebalanciertes Portfolio legt in jeder Periode dieselben Anteile an. Bei Startvermögen 1 ist S_n(b) = Π_{i=1}^n b′x_i, und S* ist das Maximum davon, gleich exp(n W*(F_n)) mit der empirischen Verteilung F_n der Masse 1/n.
- Das universelle Vermögen ist der Durchschnitt von S_n(b) über den Simplex. Das Volumen des (m − 1)-dimensionalen Parameterbereichs ist 1/(m − 1)!.
- S_n und S* bleiben unverändert, wenn die Reihenfolge der Kursvektoren vertauscht wird. Ein Crash ändert S_n deshalb nicht stärker, als wären seine schlechten Tage unter die guten gemischt, obwohl die Zwischenportfolios b_k von der Reihenfolge abhängen.
- Jedem Rebalancing-Portfolio b wird die Anfangsmasse db geteilt durch das Volumen gegeben. Am Ende wird das Vermögen gepoolt. Teilen und Zusammenlegen geschehen nur auf dem Papier und ergeben das nächste b_k.
- Ein konstant rebalanciertes Portfolio bringt die Vermögensanteile an jedem Tag auf dieselben Proportionen zurück.
- In der Praxis würde nicht täglich gehandelt, sondern nur, wenn die aktuellen empirischen Bestände weit genug vom empfohlenen Portfolio b_k entfernt sind.
- Eine Faustregel handelt nur, wenn der Zuwachs von W größer ist als der Logarithmus der normierten Transaktionskosten.
- Liegt das beste rebalancierte Portfolio im Inneren einer k-dimensionalen Randfläche des Simplex, sind nur k Aktien aktiv, und die bisherigen Schranken für S_n/S* gelten mit m ersetzt durch k.
- Das verallgemeinerte universelle Portfolio mischt die Gleichverteilungen auf allen nichtleeren Seiten des Simplex, damit auf jeder Seite anfangs Masse liegt.
- Das universelle Folgeportfolio entsteht, indem das Skalarprodukt der Spalten S_n(b) durch die Summe dieser Spalte geteilt wird.
- Die Hindsight-Allocation-Option zahlt das Vermögen aus einem Dollar, angelegt nach dem besten konstant rebalancierten Portfolio für die beobachtete Marktfolge.
- Der Preis dieser Option soll höchstens H-quer_n = 1/V_n sein. Liegt er darüber, ist der Verkauf der Option und die Anlage von nur diesem Betrag in die nichtantizipierende Strategie eine Arbitrage, sofern ein risikoloses Asset den Überschuss aufnimmt. Die Schranke gilt für jedes Marktmodell mit risikolosem Asset.
- H-quer_n wächst wie die Wurzel aus n und ist gegenüber dem exponentiell wachsenden Vermögen des besten konstant rebalancierten Portfolios asymptotisch vernachlässigbar.
- H-quer_n als Preis passt, wenn über das Marktverhalten nichts angenommen werden kann. In weniger volatilen Märkten soll der Preis niedriger sein.
- Im Binomialgitter mit einer riskanten Aktie und einer risikolosen Anleihe nimmt der Preisrelativ einen der Werte (1+u, 1+r) oder (1+d, 1+r) an, mit r ≥ 0 und u > r > d. Der No-Arbitrage-Preis der Option verhält sich für feste Parameter asymptotisch wie c mal der Wurzel aus n, wobei c nur von den Parametern abhängt.
- Das eindeutige äquivalente Martingalmaß ist eine Bernoulli-Verteilung mit Auf-Wahrscheinlichkeit (r − d)/(u − d) und Ab-Wahrscheinlichkeit (u − r)/(u − d).
- Im geometrischen Brownschen Modell gilt dX_t = μ X_t dt + σ X_t dB_t für die Aktie und dβ_t = r β_t dt für die Anleihe, also β_t = e hoch (r t) mal β_0. Bei festem σ² und r hängt das Vermögen eines konstant rebalancierten Portfolios vom Aktienpfad nur über den Endkurs ab.
- Der im Nachhinein beste Aktienanteil ist die Projektion von (log(X_T/X_0) − r T) geteilt durch (σ² T) plus 1/2 auf das Intervall von 0 bis 1.
- Der No-Arbitrage-Preis der Hindsight-Allocation-Option steigt affin in der Volatilität σ und wie die Wurzel der Laufzeit T. Wird der Payoff als Überschuss des besten konstant rebalancierten Portfolios über e hoch (r T) definiert, ist der Preis σ mal der Wurzel aus (T geteilt durch 2π), eine Prämie für Volatilität.
- In den Binomial- und Wiener-Modellen hängen die Kosten, das beste Portfolio im Nachhinein zu erreichen, monoton von der Marktvolatilität ab.
- Bei MacLean, Ziemba und Li erfolgen Preisaktualisierung und Vermögensumschichtung, wenn Kontrollgrenzen des Vermögensprozesses erreicht sind.
- Eine bayesianische Fractional-Kelly-Strategie ist bei jedem solchen Rebalancing optimal, sofern die riskanten Assets gemeinsam lognormal verteilt sind.
- Der Ansatz mit zufälligen Rebalancing-Zeitpunkten wird mit dem Erwartungsnutzenansatz bei festen Rebalancing-Zeitpunkten verglichen, in einer Allokation auf Aktien, Anleihen und Cash.
- Das Rebalancing beim Erreichen der Kontrollgrenzen gibt mehr Kontrolle über das Abwärtsrisiko und das Aufwärtswachstum als feste Zeitpunkte.
- Finkelstein und Whitley lassen zu, dass der Spieler nach jeder Runde reinvestiert und die Kapitalanteile ändert. Die Kelly-Breiman-Strategie hält dieselben Brüche in jeder Periode fest.
- Preisupdate und Umschichtung erfolgen, wenn Kontrollgrenzen des Vermögens erreicht werden, also zu zufälligen Zeiten statt an festen Terminen.
- Stetiges Rebalancing ist praktisch unmöglich; ein realistischer Ersatz sind feste diskrete Intervalle (Rogers 2000).
- Solange die Vermögensbahn innerhalb der Grenzen liegt, gilt der Prozess als unter Kontrolle; erst eine Grenze löst neue Schätzung, neue Grenzen und eine neue Strategie aus.
- Der Eingriff erfolgt, wenn die Bahn nicht mehr zur Prognose passt und die alte Entscheidung den wahren Preisprozess verfehlt.
- Beim Rebalancing werden drei Dinge neu bestimmt: die Renditeverteilung, die nächsten Vermögensgrenzen oder die nächste Haltedauer, und die Strategie aus diesen Schätzungen.
- Zwischen den Grenzen wird Fixed Mix gehalten; zwischenzeitliche Preise werden erst verwendet, wenn eine Grenze anzeigt, dass die Prognose erheblich falsch ist.
- Erwartungsnutzen beurteilt das Risiko am Horizont, die Vermögenszielmethode entlang der Bahn; der Strategieunterschied entsteht durch die verschiedenen Rebalancing-Zeiten und damit anderen Parameterschätzungen.
- Der Vorsprung der zufälligen Grenzen kommt daher, dass die Strategie das Vermögen genau an der Kontrollgrenze verwendet.
- Rebalancing nach dem Kalender, während das Vermögen wie erwartet läuft, entspricht dem Tampering der Prozesskontrolle und erzeugt typischerweise zusätzliches Risiko.
- Fixed-Mix-Strategien sind selbstfinanzierend und stellen an jedem Entscheidungspunkt die Vermögensanteile wieder auf konstante Proportionen (Dempster, Evstigneev und Schenk-Hoppe 2009).
- Durch dieses Rebalancing wächst das Vermögen infolge der Volatilität auch bei Assets ohne strikt positive Mittel. Das verallgemeinert Buy low, sell high; die Analyse kommt ohne Nutzenannahme aus und vergleicht Fixed Mix mit Buy and Hold.
- Die periodenweisen Renditen werden als stationär angenommen. Wachstum mit Mitteln von null ist ein ausdrücklich diskutiertes Beispiel. Bei hinreichend kleinen Transaktionskosten bleibt das Wachstum erhalten.
- Höhere Volatilität erzeugt nicht allgemein eine höhere induzierte Wachstumsrate. Entscheidend ist das Rebalancing auf ein beliebiges festes Mix.
- MacLean, Sanegre, Zhao und Ziemba bestimmen die Gewichte an diskreten Zeitpunkten neu: erwarteter Log unter einer Pfadwahrscheinlichkeit, zerlegt in eine Folge bedingter Einperiodenprobleme.
- In Brownes sicherer Region kann der Aktienbetrag null bleiben, also ohne Umschichtung in die riskante Aktie, bei Ruinwahrscheinlichkeit null.
- Der Planhorizont wird kurz gewählt. Am Ende werden die Saatparameter der Renditeverteilung, Mittelwerte und Kovarianzen, mit den beobachteten Preisen revidiert, und der nächste Zyklus startet mit der neuen Verteilung.
- Die Revision erzeugt im nächsten Planzyklus ein rebalanciertes Portfolio im Licht der neuen Preisinformation.
- Die Bayessche Formel für den aktualisierten Mittelwert zeigt eine Rückkehr zum großen Mittel. Angesichts der Wirkung von Fehlern in den Mittelwertschätzungen führen die verbesserten Schätzungen zu verlässlicheren Entscheidungen.
- Alternativ wird der neue Mittelwert mit der vorherigen Bayesschen Schätzung gemischt. Die volle Preishistorie geht dann mit Gewichten wie bei exponentieller Glättung ein, die Vergangenheit abnehmend.
- Innerhalb eines Planzyklus werden die Drei-Perioden-Entscheidungen zum Horizont hin konservativer. Die Abhängigkeit von der Preishistorie läuft nur über die Schätzung der Verteilung und ist von der Optimierung getrennt.
- Eine Constant-Proportion- oder Constant-Mix-Strategie wird stetig so rebalanciert, dass der Vermögensanteil jeder Assetklasse konstant bleibt, unabhängig vom Vermögensniveau.
- Ist der Anteil einer Assetklasse positiv, wird das Asset verkauft, wenn sein Preis relativ zu den anderen steigt, und gekauft, wenn sein Preis relativ fällt.
- Für das gebrochene Ziel aus Erfolgswahrscheinlichkeit und erwarteter Zeit gegenüber einem Benchmark ist die optimale Politik nicht mehr eine konstante Proportion, sondern zustandsabhängig im Verhältnis aus Vermögen und Benchmark.
- Ein Benchmark kann die Logrendite eines Constant-Proportion-Portfolios sein, mit riskantem Allokationsvektor v und dem Rest 1 minus 1'v im Geldmarkt. Die Anteile dieser Benchmark-Mischung bleiben konstant.
- Ein Benchmark nur aus gehandelten Assets folgt ebenfalls einer Constant-Proportion-Strategie, mit der Budgetgleichung 1'v gleich 1.
- Weil der Benchmark über sein Risikoprofil und nicht über sein Renditeprofil nachgebildet wird, ändert ein reines Alpha-Ziel die Allokation des Investors nicht, auch nicht die Mischung, die den Benchmark repliziert.
- Fixed-Mix-Strategien sind selbstfinanzierend und schichten das Portfolio über die Zeit so um, dass die Anteile des Vermögens in den verschiedenen Assets konstant bleiben.
- Umschichten heißt, Assets zu verkaufen, deren Portfoliowert die Gewichtsvorgabe übersteigt, und damit Assets zu kaufen, deren Gewicht zu niedrig ist.
- Das Hauptergebnis ist, dass Vermögen aus Volatilität wachsen kann. Die Untersuchung zeigt den Nutzen aktiver Portfolioverwaltung und das Potential des Financial Engineering.
- Die Übersicht lässt Fragen der Optimalität und den erwarteten Nutzen beiseite. Untersucht werden generische Eigenschaften beliebiger, nicht notwendig optimaler Fixed-Mix-Strategien und ihre Performance gegenüber Buy-and-hold.
- Optimal gewählte Rebalancing-Strategien schneiden mindestens so gut ab wie jedes Buy-and-hold-Portfolio.
- Constant Proportions rebalanciert zu jedem Zeitpunkt so, dass die Vermögensanteile konstant bleiben, und ist selbstfinanzierend: Der Marktwert nach dem Handel überschreitet den Wert des gestrigen Portfolios zu heutigen Preisen nicht.
- Bei stationären Preisen nutzt das Rebalancing die anhaltende Schwankung: Es verkauft relativ teure und kauft relativ billige Assets und hat eine strikt positive erwartete Wachstumsrate, obwohl jeder Einzelpreis die Wachstumsrate null hat.
- Bei stationären Preisen kauft dieses Rebalancing im Durchschnitt tief und verkauft hoch. Bei stationären Renditen ist diese Deutung der Fehlschluss des Spielers.
- Fixed-Mix verschiebt in jeder Periode feste Anteile zwischen den Positionen und bleibt selbstfinanzierend. Vermögen und alle Positionen wachsen fast sicher mit derselben strikt positiven exponentiellen Rate, wenn die normierten Preise nicht entartet sind.
- Das Wachstumsresultat bleibt unter hinreichend kleinen proportionalen Transaktionskosten gültig.
- Volatility Pumping, der Begriff wurde anscheinend zuerst von Luenberger (1998) verwendet, bedeutet: Seit dem letzten Rebalancing gestiegene Assets sind übergewichtet und werden reduziert, gefallene werden aufgestockt. Das erzeugt Wachstum, wenn die Renditen Stationaritätseigenschaften haben. Für stationäre Preise trifft die Erklärung zu, für einen geometrischen Random Walk nicht.
- Eine Regel, die alle Gewinner vollständig verkauft und nur Verlierer kauft, hat im Zwei-Asset-Beispiel mit sicherem Preis 1 und riskanter Bruttorendite 2 oder 1/2 die Wachstumsrate null und liegt strikt unter jeder vollständig gemischten Constant-Proportions-Strategie.
- Im Münzwurfbeispiel stellt der Anleger nach jeder Wertänderung das Verhältnis 50:50 wieder her. Jede feste Mischung beider Assets schlägt beide passiven Buy-and-hold-Strategien.
- Im Binomialmodell wird jede Periode auf 50:50 zurückgesetzt. Der risikolose Titel ist kostenfrei; auf dem riskanten Titel gilt ein proportionaler Satz ε im Intervall von 0 einschließlich bis 1 ausschließlich.
- Nach einem Anstieg auf das u-fache wird riskantes Volumen im Wert A verkauft, bestimmt durch v + (1−ε)A = vu − A, also A = v(u−1)/(2−ε). Der Kasse zufließende Erlös ist (1−ε)A.
- Nach einem Rückgang auf v/u wird riskantes Volumen gekauft. Aus v − (1+ε)B = v/u + B folgt −B = v(1/u − 1)/(2+ε).
- Die asymptotische Wachstumsrate bleibt positiv, wenn jede Periode rebalanciert wird und 0 ≤ ε < (u−1)/(u+1) gilt. Diese Schwelle heißt die kritische Transaktionskostenrate ε*(u).
- Ist ε positiv und die Volatilität klein, schneidet das ständige Rebalancing schlechter ab als jedes Einzelasset. Die Wachstumsrate ist minimal bei u*(ε) = (1−ε)^{−1/2}(1+ε)^{1/2} und steigt für größere u.
- Das Beispiel, alle Gewinner zu verkaufen und nur Verlierer zu kaufen, zeigt, dass das Mehrwachstum entscheidend vom Zurücksetzen auf eine beliebige feste Mischung abhängt. Jede solche Mischung legt die relativen Größen der aus der Volatilität realisierten Einzelrenditen fest.
- Die Befunde gelten unter hinreichend kleinen proportionalen Transaktionskosten. Die Kostenhöhe in realen Märkten ist nur empirisch zu klären, und der Anlagezeitraum ist nicht unendlich.
- Das Grundmodell der Wiederanlage ignoriert Kapitaleinlagen und Ausschüttungen und setzt das Portfolio an diskreten Zeitpunkten neu.
- Weil die Transaktionskosten im vollkommenen Markt null sind, wird der Abstand zwischen den Wiederanlageentscheidungen verkürzt. Im Grenzwert wird kontinuierlich reinvestiert. Bei Diffusionsrenditen sind die optimalen Portfolios dann momentan mittelwert-varianz-effizient, weil die ersten beiden Momente dominieren (Samuelson 1970).
- Myopie bedeutet, dass die Renditestrukturen späterer Perioden die heutige optimale Entscheidung nicht beeinflussen. Das gilt für die wachstumsoptimale Strategie auch bei einem Markov-Prozess. Mit fernerem Horizont konvergiert die optimale Politik eines gegebenen Endnutzens auf die Familie, zu der Kelly gehört.
- Geschlossene Lösungen fehlen in der Regel, wenn Einkommen, Zahlungsverpflichtungen und Zinsen stochastisch sind. Dann helfen mehrstufige stochastische Programme (Mulvey und Ziemba 1995).
- Der nichtparametrische Schätzer bildet die historische Portfoliorendite mit konstant rebalancierten Gewichten: Rp(t) ist die Summe pj mal Rj(t), und die Summe der pj ist 1.
- Im stetigen Beispiel wird ein konstanter Anteil p des Vermögens in der Aktie gehalten und der Rest im risikolosen Papier; der Anteil hängt nicht von der seit der Anlage verstrichenen Zeit ab.
- Die verglichenen Sharpe-, Log- und Decay-Rate-Portfolios auf den zehn Fama-French-Branchen sind sämtlich konstant rebalanciert.
- Die diskrete Mehrperioden-Theorie ist auf das Wiederanpassen von Portfolios über viele Perioden zugeschnitten; die Studie umfasst 200 Quartale.
- Bei vierteljährlicher Revision gehen in Quartal t der beobachtbare risikolose Satz, der Call-Money-Satz plus 1 Prozent und die realisierten Renditen der vorangegangenen n Quartale ein; jede dieser gemeinsamen Realisationen erhält die Wahrscheinlichkeit 1/n.
- Die Gewichte und der Kreditanteil werden zu Beginn der Periode per nichtlinearer Programmierung bestimmt, am Ende wird die realisierte Portfoliorendite mit diesen Gewichten festgehalten, und der Zyklus wiederholt sich.
- Die realisierte Kreditrate kann vom Entscheidungssatz abweichen.
- Gerechnet wird mit vierteljährlicher und mit jährlicher Revision.
- Bei jährlicher Revision ist der risikolose Satz die Rendite derjenigen US-Staatsobligation, die zu Jahresbeginn am nächsten am Jahresende fällig wird.
- Bei einem Fenster von 32 Quartalen ist das erste wählbare Quartal das erste Quartal 1934, weil 1926 bis 1933 für die Verteilung benötigt werden.
- Für die isoelastische Familie muss nicht über künftige Perioden hinaus geplant werden, weil die optimale Politik myopisch und proportional zum Vermögen ist.
- Eine Revision nur einmal im Jahr statt vierteljährlich, mit Schätzperioden von 8 und 10 Jahren, verändert Renditen und Portfoliozusammensetzungen nur gering.
- Auch der Wechsel des Schätzfensters von 32 Quartalen auf 24 oder 40 Quartale führt nur zu geringen Unterschieden.
- Die Leverage-Ergebnisse unterstellen vierteljährliche Reinvestition.
- Die Grundlagen des Rebalancing-Gewinns, auch Excess Growth oder Volatility Pumping, stammen von Merton (1969) und Samuelson (1969); Fernholz und Shay (1982) und Luenberger (1998) führen sie weiter.
- Ein gleich gewichtetes, rebalanciertes Portfolio schlägt in vielen Fällen einen kapitalisierungsgewichteten Buy-and-Hold-Index.
- Institutionelle Asset-Allocation- oder Asset-Liability-Studien laufen oft nur alle zwei bis drei Jahre; für Capital Growth sind deutlich kürzere Abstände nötig.
- Die Rebalancing-Gewinne können erheblich sein und lassen sich wegen der Liquidität von ETFs und Futures umsetzen.
- Der Kelly-Investor schichtet dynamisch um, weil sich die Prognosen von m, r und s² und die Preise der Portfoliotitel ändern; ein langfristiger S&P-Indexfonds braucht ein Verfahren, f* und den gewünschten Hebel oder die Kasse periodisch neu zu schätzen.
- Im stetigen Modell wird der Bestand instantan angepasst, in der Praxis in winzigen Schritten bei jeder kleinen Änderung von V. Dieselbe Idealisierung trägt die Optionstheorie und verhindert die Anwendung nicht.
- Die optimale Politik im Fallbeispiel hat drei wirksame Teile: Hebel, Anfangsallokation und mögliches Rebalancing über die Zeit.
- Ohne Rebalancing spielten die relativen Anfangsanteile von Berkshire und BioTime in der kurzen Phase wenig Rolle, weil beide ähnlich stark stiegen; das Rebalancing der relativen Anteile und das Nachführen der Margin bei schnell steigenden Kursen waren dagegen wichtig.
- Stetiges Rebalancing, um die maximale Margin zu halten, hat eine potenziell große Wirkung; sie wird im Anhang von Thorp und Kassouf 1967 als Avalanche Effect illustriert.
- Im Crash kann vor dem Verkauf nicht stetig angepasst werden: ein Tagesminus von 23 Prozent hebt den Hebel von 2,0 auf 2,85, erst danach wird verkauft.
- Mit der Zeit wachsen manche Anlagen stärker als andere, wodurch die Gewichte von den gesetzten Zielen abweichen; Rebalancing hält das Portfolio im anfangs festgelegten Risikoniveau.
- Eine Möglichkeit ist, Assets mit zu hohem Gewicht zu verkaufen und das Geld für die mit geringerem Gewicht zu verwenden.
- Eine andere ist, die Einzahlungen zu ändern und den Kauf der untergewichteten Assets zu bevorzugen.
- Welche Methode passt, hängt davon ab, wie stark die Allokation abgewichen ist; hat ein Asset stark aufgewertet, kann die zweite Methode lange dauern, und ein Teilverkauf ist bequemer.
- Der Teilverkauf verursacht Kosten, die vermieden werden, wenn die Einzahlungen geändert und ganz oder überwiegend in die untergewichteten Assets fließen.
- Wann rebalanciert wird, liegt im Ermessen des Anlegers; am sinnvollsten ist es bei einem erheblichen Ungleichgewicht, das zu größeren Risiken führen könnte.
- Geld aus einer gut laufenden Assetklasse abzuziehen zugunsten einer schlecht laufenden zwingt dazu, tief zu kaufen und hoch zu verkaufen, eine der zentralen Prämissen für Anleger.

## Funktionsweise

- Werden die Kapitalgewichte eines Log-Preis-Portfolios konstant gehalten, muss bei t rebalanciert werden: Gewinne oder Verluste werden realisiert und der Kasse zu- oder abgebucht.
- Von t minus 1 nach t ändert die Kasse ihren Marktwert durch die Marktbewegung nicht; sie ändert sich erst im Rebalancing.
- Den Marktwert dieses Portfolios stationär, aber nicht konstant zu halten, verlangt deshalb fortlaufendes Rebalancing, und das folgt aus der Verwendung der Logpreise.
- Konstanter Hebel erzwingt nach positivem Gewinn und Verlust Nachkäufe und nach negativem Verkäufe in den Verlust.
- Im Beispiel mit 100.000 Dollar Startkapital, Hebel 5 und Tagesverlust von 10.000 Dollar werden zusätzlich 40.000 Dollar liquidiert, damit der Marktwert 450.000 Dollar beträgt.
- Nach anschließendem Gewinn von 20.000 Dollar werden 80.000 Dollar Wertpapiere ergänzt, um auf 550.000 Dollar Marktwert zu kommen.
- Bei CPPI wird das Handels-Subkonto nur bei einem neuen High Water Mark wieder auf den Anteil D des Gesamtkapitals aufgefüllt; bei Verlusten fließt kein Cash zurück.
- Um die Jahresrendite nachzubilden, die aus 50 zu 50 Prozent auf den Jahresrenditen der Kategorien entsteht, müssen die Gewichte jedes Quartal mit der Marktentwicklung gleiten. 50 Prozent mal 8,56 Prozent plus 50 Prozent mal 14,22 Prozent ergibt 11,39 Prozent.
- Nach dem ersten Quartal werden 50 Prozent mal 1,104 = 55,2 Prozent Aktien und 50 Prozent mal 1,023 = 51,15 Prozent Renten auf die Summe 106,35 Prozent normiert, also 51,9 und 48,1 Prozent.
- Nach dem zweiten Quartal werden 51,9 Prozent mal 1,035 = 53,72 Prozent und 48,1 Prozent mal 1,013 = 48,72 Prozent auf die Summe 102,44 Prozent normiert, also 52,44 und 47,56 Prozent.
- Nach dem dritten Quartal werden 52,44 Prozent mal (1 minus 0,157) = 44,21 Prozent und 47,56 Prozent mal 1,014 = 48,23 Prozent auf die Summe 92,43 Prozent normiert, also 47,83 und 52,17 Prozent für das vierte Quartal.
- Mit diesen gleitenden Gewichten zinsen sich die Quartals-Benchmarkrenditen auf 11,39 Prozent auf. Mit festen Quartalsgewichten zinsen sie sich auf 11,94 Prozent auf.
- µi ist die erwartete Rendite, Cij die Kovarianz zwischen i und j, αi der Bestand am Periodenanfang, βi der Bestand am Periodenende vor der Revision, γi der Bestand danach. δi und ωi sind Zu- und Abnahme. bi und si sind proportionale Kauf- und Verkaufstransferkosten, für Cash beide null.
- Die realisierte Rendite ri ist Bardividendenrendite rc,i plus Kursgewinnrendite rg,i. tc und tg sind die Steuersätze auf gewöhnliches Einkommen und auf Kapitalgewinne.
- Das Cashkonto am Jahresende ist β0 gleich α0 plus der Summe der rc,i mal αi, multipliziert mit (1 minus tc). Der Bestand im i-ten Risikoasset ist βi gleich (1 plus rg,i) mal αi.
- Leerverkäufe und Kreditaufnahme sind ausgeschlossen, αi, βi und γi sind nichtnegativ. Die Nettoänderung erfüllt δi minus ωi gleich γi minus βi, beide Änderungen sind nichtnegativ, und mindestens eine ist null.
- Die Budgetnebenbedingung setzt die Summe der γi gleich der Summe der βi minus der Summe von δi mal bi plus ωi mal [si plus (1 plus rg,i) hoch minus 1 mal (rg,i minus si minus rg,i mal si) mal tg].
- Unter diesen Nebenbedingungen wird Z maximiert: Summe von (1 plus µi) mal γi minus λ mal der Doppelsumme γi mal γj mal Cij.
- Weil die Renditeverteilungen über die Zeit unabhängig und das Problem stationär ist, ist die Entscheidung zu Beginn jeder Periode dieselbe. Die Positionen werden jeweils neu auf die Anteile v-Stern des dann vorhandenen x plus Y gesetzt.
- Erhält das Individuum den Barwert Y des Nichtkapitaleinkommens im Voraus statt in Raten, bleibt die Lösung bis auf den Abzug von Y aus der risikofreien Position unverändert. Als Zustandsvariable kann dann x plus Y dienen.
- Bei wiederholten unabhängigen Anlagen wird das laufende Vermögen in jeder Periode nach dem log-optimalen Portfolio b* neu aufgeteilt. Das Vermögen nach n Perioden ist das Produkt der einzelnen Faktoren b*′X_j.
- Der hypothetische Langfristinvestor legt jede Periode das gesamte Vermögen neu an, ohne Kommissionen, ohne Konsum und ohne neue Einzahlung.
- Dieselbe Strategie in allen Perioden heißt, die Anteile w konstant zu halten und das Portfolio jede Periode auf diese Gewichte zurückzuführen. Das ist genau für Potenznutzen und für log x optimal.
- Für andere Nutzenfunktionen verlangt das Optimum in jeder Zwischenperiode einen anderen Anteilsvektor, also kein starres Zurückführen auf feste Gewichte.
- Ein Fixed-Mix in stetiger Zeit hält die Gewichte konstant; die momentane Portfoliorendite ist der gewichtete Durchschnitt der momentanen Einzelrenditen.
- Buy-and-Hold rebalanciert nicht, die Stückzahlen bleiben konstant, und bei gleich rentierlichen Anlagen fehlt die Überschusswachstumskomponente.
- Der Fixed-Mix schichtet aus der Aktie um, wenn sie gut läuft, und in die Aktie, wenn sie schlecht läuft; dadurch liegt die Wachstumsrate über der jeder Einzelanlage.
- Bei gleichem Wachstum von Aktie und risikofreiem Titel ist die Fixed-Mix-Wachstumsrate r plus (η minus η²) mal σ²/2 und damit für η zwischen 0 und 1 größer als r; der Überschuss wächst mit der Varianz.
- Gleichgewichtung ist die optimale Lösung eines dynamischen Portfoliomodells, wenn die Renditen der Komponenten gleich und unabhängig sind.
- Der Cash-VIX lässt sich augenblicklich replizieren, müsste aber fortlaufend rebalanciert werden, sowohl um die Laufzeit bei 30 Tagen zu halten als auch wegen der Konkavität durch die Quadratwurzel.
- VXX bildet einen rollierenden 30-Tage-VIX-Future ab: jeden Tag wird ein Dreißigstel des Front-Futures gerollt und der zweite Future gekauft.
- Ist der zweite Future teurer als der erste, verliert VXX am Rollen; Contango lässt VXX deshalb verfallen.
- Gleichung 13.1, dL = L λ dS/S, gilt streng für eine stetig rebalancierte Strategie und ist eine brauchbare Näherung für tägliches Rebalancing.
- Die grobe Idee der Rebalancing-Strategie ist ein Payoff der Form (S/S_0)^λ.
- Itôs Lemma auf den Ansatz L = L_0 (S/S_0)^λ ergibt dL = L [λ dS/S + 1/2 λ(λ−1) σ² dt] und damit nicht die gewünschte Lösung.
- Die um den Varianzterm ergänzte Entwicklung L = L_0 (S/S_0)^λ exp(−1/2 λ(λ−1) σ² t) bildet die von Gleichung 13.1 verlangte Handelsstrategie nach.

## Voraussetzungen

- Die Resultate gelten unter der Annahme, dass die Märkte ein gewisses Maß an Stationarität entweder der relativen Preise oder der Renditen aufweisen. Diese Annahme lässt erwartetes exponentielles Preiswachstum, Mean-Reversion, Volatilitätscluster und lange Gedächtniseffekte der Renditen zu.
- Die Bedeutung konstanter Proportionen für die Investmentwissenschaft wurde mit Kelly (1956) begründet, angeregt durch Claude Shannons Vorlesungen über Anlageprobleme. Shannon veröffentlichte dazu nicht (Cover 1998). Die vorliegende Übersicht stützt sich auf Evstigneev und Schenk-Hoppé (2002) sowie Dempster, Evstigneev und Schenk-Hoppé (2003, 2007, 2008).

## Anwendung im Trading

- Constant-Proportion-Politiken sind in der Asset-Allokation weit verbreitet (Perold und Sharpe 1988, Black und Perold 1992) und haben für das gewöhnliche Portfolioproblem mehrere Optimalitätseigenschaften (Merton 1990, Browne 1998).
- Im vollständigen Markt mit endlichem Horizont und einem Ziel, das eine Wahrscheinlichkeit maximiert, hängen die optimalen Politiken mit Absicherungsstrategien für bestimmte Optionen zusammen und sind zeit- und zustandsabhängig (Browne 1999b, 1999c).

## Regeln und Kriterien

- Sobald die Shorts 25 Prozent oder 35 Prozent erreichen, wird auf 70 Prozent long und 30 Prozent short umgeschichtet.
- Das SPY-Portfolio wird jeden Tag rebalanciert, sodass das Kapital je Aktie konstant bleibt; deshalb läuft der zweite Johansen-Test auf Logpreisen.
- Das lineare Long-Short investiert jeden Tag dasselbe Bruttokapital von 1 Dollar, neu gewichtet nach den relativen Tagesrenditen.
- Ein vollständigerer Backtest der SPY-Arbitrage kann die Hedge Ratios dynamisch aktualisieren und dabei neue Bestandteilaktien wählen.
- Ein RMZ-Portfolio mit konstantem Hebel 3 muss nach einem starken Fall Aktien verkaufen und nach einem Anstieg kaufen, besonders zum Marktschluss.
- Die Teststrategie kauft DRN bei mehr als 2 Prozent Rendite vom Vortagesschluss bis 15 Minuten vor Schluss und verkauft bei weniger als minus 2 Prozent; der Exit liegt am Schluss.
- Die Kurs-Gewinn-Dezile des MSCI-World-Tests von 1980 bis 2005 werden jährlich zu Jahresbeginn neu gebildet und ein Jahr gehalten. Die Kosten dieser Rechnung werden ignoriert und wegen des jährlichen Rebalancings als niedrig eingeschätzt.
- Regelbasiertes Momentum kauft die stärksten 10 bis 30 Prozent über 6 bis 12 Monate, hält 1 bis 3 Monate und bewertet das Portfolio dann neu und rebalanciert es.
- DWA bewertet und rebalanciert seine Momentum-Portfolios vierteljährlich, AQR gewöhnlich vierteljährlich, der iShares-ETF auf den MSCI USA Momentum Index halbjährlich bei Gewichtung nach Volatilität.
- Wer eine klare Meinung zur Richtung der Zinsen hat, soll die Mischung aus Aktien, Anleihen und Cash neu gewichten. Zinsprognosen für die Auswahl einzelner Aktien sind ein Verlustspiel.
- Maßgeschneiderte Indizes werden oft mit festen Gewichten für Anlagekategorien definiert. Die Häufigkeit des Rebalancings dieser festen Gewichte muss in der Benchmarkdefinition stehen, weil die Kategorieperformance auseinanderläuft und die ursprüngliche strategische Allokation verschiebt.
- Wegen Aufsicht oder Kundenwunsch enthalten maßgeschneiderte Indizes oft Höchstgrenzen für Titel, Länder oder Branchen. Diese Grenzen werden als feste Gewichte abgebildet, entweder an der Höchstgrenze oder auf einem festen Niveau darunter, damit der Manager ein Übergewicht halten kann.
- Yale legt einen Teil seiner Mittel in Equities an, definiert als Stammaktien und nicht zahlende Senior-Titel. Der Anteil folgt einer festen Formel, ungefähr so, wie Laurence G. Tighe, Associate Treasurer der Yale University, sie am 14. Februar 1940 vor der Trust Division der American Bankers Association beschrieb. Der Titel des Vortrags lautet „Present Day Investment Problems of Endowed Institutions“, zusammengefasst im New York Sun vom 20. Februar 1940.
- Der Anfangsanteil der Equities beträgt 30 Prozent des Gesamtvermögens.
- Hebt ein Anstieg des Marktniveaus diesen Anteil auf 40 Prozent, wird ein Achtel jedes Aktienbestands in Anleihen getauscht.
- Senkt ein Marktrückgang den Anteil auf 15 Prozent, werden Anleihen verkauft und von jeder Aktie ein zusätzliches Drittel gekauft.
- Nach größeren Läufen der Aktien im Buch sieht Allen die relativen Positionsgrößen an und entscheidet, ob das Portfolio neu gewichtet werden muss.
- Auch wenn Trades im Portfolio bleiben, wird das Buch ständig angepasst, um verschobene Korrelationen und Faktorexposures auszugleichen.

## Risiken und Grenzen

- Die lineare Strategie ist wegen des ständigen infinitesimalen Rebalancings und der unbegrenzten Kaufkraft unpraktisch.
- Die ausgewiesenen 9 Prozent APR und die Sharpe Ratio von 0,5 des Log-Preis-Spreads gelten vor den zusätzlichen Transaktionskosten des täglichen Rebalancings, das die Kapitalzuteilung je ETF erhält.
- Preis-Spreads sind einfacher als Log-Preis-Spreads, weil sie dieses ständige Rebalancing nicht erzwingen.
- Große Mittelzuflüsse in gehebelte Long-ETFs erzeugen positives Momentum der Basiswerte, Zuflüsse in inverse ETFs negatives Momentum.
- Verkäufe der Long-ETFs an einem starken Aufwärtstag könnten das Rebalancing-Momentum neutralisieren; die Backtests zeigen, dass das nicht oft geschah.
- Der Effekt trifft auch ungehebelte ETFs wie SPY nahe dem Schluss; der gehebelte ETF vergrößert ihn nur.
- Dieses Verkaufen in Verluste gilt als Ansteckungskanal von Krisen, unter anderem für den Quant-Einbruch im August 2007, weil ähnliche Bücher vieler Fonds eine Liquidationsspirale auslösen.
- Ein gleichgewichteter Index muss zur Erhaltung der gleichen Gewichte positiv gelaufene Titel verkaufen und negativ gelaufene kaufen. Das erzeugt Transaktionskosten. Sind die Titelrenditen anhaltend, ist das fortlaufende Verkaufen eines gut laufenden Titels keine gute Strategie. Solche Indizes sind für passive Manager schwer nachzubilden.
- Mehrperiodenmodelle nutzen dynamische Programmierung, optimieren zuerst die letzte Periode und arbeiten rückwärts zur Gegenwart. Praktische Anwendungen scheiterten außer bei sehr kleinen Portfolios über eine begrenzte Zahl von Perioden.
- Einperiodenplanung ist über viele Perioden kurzsichtig, sofern die Nutzenfunktion keine Log- oder Potenzfunktion ist. Bei risikoaversen Anlegern und vollkommenen Märkten ist sie mit der langfristigen Optimierung vereinbar.
- Die Modelle enthalten Steuern und Transaktionskosten, aber keine Informationskosten. Ohne diese könnte fortlaufend revidiert werden. Wie oft eine Revision zu prüfen ist, bleibt offen, weil Information und Rechnung Zeit und Geld kosten.
- Bei exponentiellem Nutzen bleibt der riskante Dollarbetrag Z* fest, das Gewicht am Vermögen ändert sich, und das Endvermögen ist Anfangsvermögen minus T mal Z* plus der Summe der riskanten Renditen mal Z*. Die Entwicklung ist additiv und keine konstante Mischung.
- Sind die Kommissionen buchstäblich null, wird die Zahl der Umschichtungsperioden auch bei kurzem Kalenderhorizont beliebig groß. Zugleich wird die Annahme unabhängiger Perioden dann unrealistisch.

## Beispiele

- Ende Januar 2009 lag das Vermögen gehebelter ETFs bei 19 Milliarden Dollar; 1 Prozent Bewegung im SPX erzwingt Käufe oder Verkäufe von etwa 17 Prozent des Market-on-Close-Volumens.
- DRN selbst lieferte vom 12. Oktober 2011 bis 25. Oktober 2012 eine APR von 15 Prozent und eine Sharpe Ratio von 1,8.
- Hsu, Kaleshik und Li (2012) nennen jährliche Umschlagraten von 6,7 Prozent für S&P-500-Indexing, 14 Prozent für Fundamentalindexierung, 22,9 Prozent für Equal Weight und 49,2 Prozent für Minimum Variance, Daten 1967 bis 2000.
- In Tabelle 3.3 bleiben die festen Gewichte bei je 50 Prozent Aktien und Renten. Die Jahresrenditen der Kategorien sind 8,56 Prozent Aktien und 14,22 Prozent Renten, die Jahresrendite des festen Index 11,94 Prozent. Beim gleitenden Gewicht ist die Jahresrendite 11,39 Prozent. Die Aktiengewichte gleiten über die vier Quartale von 50 über 51,90 und 52,44 auf 47,83 Prozent, die Rentengewichte von 50 über 48,10 und 47,56 auf 52,17 Prozent.
- Ein Kelly-SPY-Portfolio von 252.800 Dollar auf 100.000 Dollar Eigenkapital verliert 10 Prozent und ist noch 227.520 Dollar wert, das Eigenkapital 74.720 Dollar. Die sofortige Neugröße ist 2,528 mal 74.720 Dollar = 188.892 Dollar.
- Der Warrant-Hedge wurde nicht auf einmal geschlossen. Nach dem Einstieg nahe (38, 17) wurde die Position in Stufen liquidiert, zuletzt etwa bei (58, 36).
- Iroquois Brands gegen Kin Ark, 22 Jahre bis 1985: Buy-and-hold erreicht 8,9151 beziehungsweise 4,1276. Tägliches Rebalancing mit 0,80/0,20 erreicht 37,5, das beste konstante Rebalancing 0,55/0,45 erreicht 73,619, das universelle Portfolio 38,6727.
- Im Versuch werden 200 Bahnen von je 260 Handelstagen erzeugt; Erwartungsnutzen rebalanciert alle 30 Tage, Prozesskontrolle nur an den Grenzen. Startschätzungen sind die mittleren Tagesrenditen von 1979.
- Auf der volatilen Beispielbahn rebalanciert die Prozesskontrolle anfangs häufiger und lässt den Fixed Mix danach unverändert; Jahresrendite 42 Prozent gegen 24 Prozent bei Erwartungsnutzen mit 1−β = 1,1.
- Die mittleren Verhältnisse des Jahresendvermögens, Prozesskontrolle geteilt durch Erwartungsnutzen, liegen in Tabelle 4 je nach 1−β und 1−γ zwischen 1,264 und 1,608 und fallen, wenn die Sicherheitsanforderung sinkt.
- Grauer und Hakansson rechnen mit vierteljährlicher und mit jährlicher Portfoliorevision und mit bis zu 16 Risikoeinstellungen. Das Schätzfenster im Inlandsvergleich umfasst 32 Quartale.
- Bei vierteljährlicher Revision nähert das Mittelwert-Varianz-Modell die exakten Potenzpolitiken sehr gut an. Bei jährlicher Revision weichen Zusammensetzung und Rendite der risikoscheueren Potenzstrategien stark von den Mittelwert-Varianz-Näherungen und noch stärker von den quadratischen Näherungen ab (Grauer und Hakansson 1993).
- Mulvey (1993) nimmt Transaktionskosten und Preiseinfluss in ein Mehrperiodenmodell mit allgemeiner konkaver Nutzenfunktion auf. Mulvey und Vladimirou (1992) maximieren den erwarteten isoelastischen Nutzen des Endvermögens. Mit Daten von 1979 bis 1988 entstehen gegenüber myopischen Modellen Effizienzgewinne, wenn Transaktionskosten vorliegen.
- Über 14,42 Jahre, 1. Januar 1995 bis 1. Juli 2009, liegt die geometrische Rendite des alle fünf Tage gleich gewichteten Emerging-Markets-Portfolios bei 11,70 Prozent gegen 6,61 Prozent für den kapitalisierungsgewichteten EEM; 130/20 erreicht 13,61 Prozent.
- Die annualisierten Standardabweichungen in diesem Fenster betragen 25,86 Prozent für EEM, 25,11 Prozent für das rebalancierte Portfolio und 27,71 Prozent für 130/20; die Sharpe Ratios sind 0,10, 0,31 und 0,35.
- Über 4,42 Jahre ab 1. Januar 2005 betragen die geometrischen Renditen 10,80, 12,80 und 13,90 Prozent, die Standardabweichungen 36,90, 33,30 und 36,10 Prozent, die Sharpe Ratios 0,18, 0,27 und 0,27, und die schlechtesten Monate −26,10, −25,70 und −28,20 Prozent.
- Das Rohstoffportfolio des PUI wird zweimal im Monat rebalanciert, die Overlay-Zielanteile monatlich.
- Die 50-Prozent-Margin-Allokation wurde dem XYZ-Board am 17. August 1997 empfohlen. Die tatsächliche Politik, einschließlich eines Teilverkaufs von BioTime am 9. Oktober 1997 in Cash und eines späteren Kaufs von 10 Berkshire-Aktien, ergab +73,5 Prozent.
- Die empfohlene Politik ohne Rebalancing hätte +117,6 Prozent gebracht, mit einem Rebalancing am 6. Oktober 1997 +199,4 Prozent; die Mehrgewinne gegen die Board-Politik betragen 475.935 und 1.359.826 Dollar.
- In 0,62 Jahren stieg Berkshire um 60,4 Prozent und BioTime um 62,9 Prozent.
- Der erwartete Medianunterschied zwischen 50 Prozent Margin und keinem Kredit beträgt 1.080.736 Dollar mal [exp(0,62 × 0,62) − exp(0,36 × 0,62)] = 236.316 Dollar oder 21,9 Prozent.
- Die unerwünschte implizite Wette, long Midcaps und short Large Caps, wurde schnell rebalanciert.
- Am 1. Juni 2011 handelte der Front-Future bei 17,9 und der zweite bei 19,5, der tägliche Rollverlust war (1/30) mal (19,5 minus 17,9) gleich 0,05.
- Die VXX-VXZ-Strategie wird jeden Tag zum Schluss angepasst; ab 100 Dollar und mit voller Wiederanlage von Mitte August 2010 bis Mitte August 2012 betrug die annualisierte Rendite 99 Prozent, der maximale Drawdown 12 Prozent und die Sharpe Ratio 2,62.

## Unterschiedliche Quellenpositionen

- Manche Forscher sahen den Drift nach Indexänderungen über viele Tage; jüngere Tests des Autors sehen ihn nur noch intraday (Shankar und Miller, 2006).

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 214–225 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-016-p214-p225|S. 214–225]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 20–39 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-002-p020-p039|S. 20–39]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 96–115 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-006-p096-p115|S. 96–115]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 115–134 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-007-p115-p134|S. 115–134]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 457–476 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-025-p457-p476|S. 457–476]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-003-p039-p058|S. 39–58]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 58–77 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-004-p058-p077|S. 58–77]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 286–305 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-016-p286-p305|S. 286–305]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 495–514 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-027-p495-p514|S. 495–514]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 761–780 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-041-p761-p780|S. 761–780]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-004-p058-p077|S. 58–77]]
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
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-022-p400-p419|S. 400–419]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-023-p419-p438|S. 419–438]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 438–457 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-024-p438-p457|S. 438–457]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-025-p457-p476|S. 457–476]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-028-p514-p533|S. 514–533]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 742–761 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-040-p742-p761|S. 742–761]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 381–400 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-021-p381-p400|S. 381–400]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 219–238 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-013-p219-p238|S. 219–238]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 235–242 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-027-p235-p242|S. 235–242]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 245 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-030-p245-p245|S. 245]]

## Verwandte Themen

- Diversifikation
- Exposure-Limit
