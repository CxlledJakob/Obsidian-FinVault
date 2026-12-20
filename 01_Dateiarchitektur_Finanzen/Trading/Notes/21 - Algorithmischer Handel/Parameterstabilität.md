---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Parameterstabilität


## Kurzdefinition

- Instabilität heißt hier, dass kleine Änderungen der prognostizierten Renditen oder einzelner Matrixeinträge ganz andere Portfolio-Lösungen erzeugen.

## Kernaussagen

- Kleine Abweichungen der prognostizierten Renditen lassen den Critical Line Algorithm sehr unterschiedliche Portfolios erzeugen, wie Michaud (1998) zeigt.
- Der Verzicht auf Renditeprognosen mildert die Instabilität, beseitigt sie aber nicht.
- Die Ursache der verbleibenden Instabilität ist die Inversion einer schlecht konditionierten Kovarianzmatrix.
- Ein vollständiger Graph verstärkt kleine Schätzfehler zu falschen Lösungen.
- Fehlende Hierarchie lässt Gewichte frei variieren und ist eine Wurzel der Instabilität des Critical Line Algorithm.
- Hierarchical Risk Parity stellt die Stabilität der Gewichte wieder her, und die Lösung ist konstruktionsbedingt intuitiv.
- Robustheit, Anschaulichkeit und Flexibilität von Hierarchical Risk Parity folgen daraus, dass keine Kovarianz-Invertierbarkeit verlangt wird.
- Für einen gegebenen Momentumindikator gibt es gewöhnlich verschiedene Einstellungen für verschiedene Märkte und gewöhnlich verschiedene Einstellungen für verschiedene Zeitebenen desselben Marktes.
- Die für die jüngsten Daten eines Marktes und einer Zeitebene gefundenen besten Einstellungen ändern sich.
- Momentumtrends wechseln von niedriger Volatilität mit relativ seltenen Momentumumkehren zu hoher Volatilität mit relativ häufigen Momentumumkehren.
- Gelegentlich werden die Indikatoreinstellungen angepasst, damit sie die jüngste Momentumvolatilität abbilden.
- Sind nach einer Änderung von Trendgeschwindigkeit und Volatilität die früher besten Einstellungen nach einigen Momentumzyklen nicht mehr optimal, kann die Lookback-Periode verkürzt oder vergrößert werden.
- Hat man einen Indikator und einen Einstellungssatz gewählt, bleibt man dabei, bis ein sehr zwingender Grund zur Änderung vorliegt.
- Dieselben zuvor nützlichen Einstellungen blieben über die folgenden Monate nützlich, bis der Aufwärtstrend stärker und die Korrekturen in Zeit und Preis kleiner wurden und der Indikator die Oversold-Zone nicht mehr erreichte.
- Nach einigen weiteren Oszillationen ohne Erreichen der Oversold-Zone auf den Korrekturen würde man wahrscheinlich auf eine kürzere Lookback-Periode wechseln.
- Die mathematische Optimalität der Kelly-Allokation über das Gesamtportfolio setzt voraus, dass die erwarteten Renditen und die Volatilitäten der Strategien unverändert bleiben.
- Nach einem jüngeren schweren Drawdown ist zweifelhaft, ob diese Erwartungen noch gelten; die Erfahrung bevorzugt dann Kelly auf jede Strategie einzeln.
- Indikatoren nutzen Parameter, etwa die Länge eines gleitenden Durchschnitts; Handelsplattformen erlauben, sie zur Maximierung der Performance auf dem gewählten Datensatz zu variieren, was Optimierung heißt.
- Die Berechnungsperiode eines Oszillators kann für ein bestimmtes Symbol optimiert werden, um das beste Timing für Ein- und Ausstiege zu erhalten.
- Bei den wöchentlichen AT&T-Verlusten bleiben die Schätzungen von ξ über Schwellen, die zwischen 20 und 150 Überschreitungen liefern, ungefähr konstant um 0,2.
- Die Unsicherheit über ξ, gemessen an einem symmetrischen 95-Prozent-Intervall aus dem Standardfehler, nimmt ab, wenn die Schwelle gesenkt oder die Zahl der Schwellenüberschreitungen erhöht wird.
- Die Punktschätzungen des 99-Prozent-Value-at-Risk bleiben über diese Schwellen bemerkenswert konstant um etwa 12 %. Der 99-Prozent-Expected-Shortfall variiert mäßig und folgt im Wesentlichen der Variabilität von ξ.
- Verschiedene Schwellen führen bei den AT&T-Wochenverlusten nicht zu drastisch verschiedenen Schlüssen über ξ, den 99-Prozent-Value-at-Risk und den Expected Shortfall.
- Evolutionary Operation überwacht neben der gehandelten Kalibrierung weitere Frequenzen des Reversionsphänomens, um anhaltende Änderungen der Antwort von vorübergehendem Rauschen zu trennen.
- Eine Frequenz dominiert benachbarte Frequenzen nie Monat für Monat; ohne Kenntnis des normalen Rauschens wird eine kurze Unterperformance gegenüber einem benachbarten Modell fälschlich als nötiger Modellwechsel gelesen.
- Über mehrere Jahre heben sich Trends der Reversionsantwort von der lokalen Variation ab und sollen dann in die gehandelte Kalibrierung übernommen werden.
- Die Antwortkurve ist jedes Jahr ähnlich, deshalb funktionieren Strategien öfter als nicht, aber verschieden; die ursprünglich gute Parameterspanne liefert weiter brauchbare Ergebnisse und wird über mehrere Jahre weniger attraktiv, während die anzustrebende Spanne wandert.
- Vorübergehende Änderungen aktualisieren das Bild der normalen Systemvariation; anhaltende Änderungen der Systemantwort lassen sich anpassen und verbessern die langfristige Performance.
- Jahre sind willkürliche Fenster: Änderung kann abrupt innerhalb eines Kalenderjahres eintreten, wie am 11. September 2001, oder langsam über ein oder mehrere Jahre.
- Der Einfluss einer Parameteränderung hängt von den Einstellungen der anderen Parameter ab; die fortlaufende Bewertung alternativer Kalibrierungen muss diese Interaktionen ebenso zeigen wie die direkte Antwort auf einzelne Parameter.
- Ein kürzerer Lookback projiziert einen höheren Mittelwert, eine größere Amplitude und eine längere Phase und steigt zu früh aus; ein längerer Lookback hält den Standardgewinn über eine längere Dauer.
- Bessere Modelle kalibrieren eine anhaltende Volatilitätsänderung automatisch neu; ohne Anhalten des neuen Zustands scheitert die Anpassung, und Starrheit ist besser.
- Die Kalibrierung, bei der das Modell starr bleiben soll, ist eine Kunst.
- Häufige Anpassung hin und her, wiederholt in eine Richtung oder kumulativ zu stark, verlangt einen Eingriff.
- Überschießen und elastisches Zurückprallen fügen weitere Volatilität und damit Unsicherheit hinzu.
- Ab März 2003 zeigten die Modelle gleichzeitig positiven und negativen Bias, einzigartig in mehr als einem Jahrzehnt: die Struktur ist gemischt, ungefestigt und im Übergang.
- Die Versuchung zu basteln ist groß, und die Wahrscheinlichkeit des Scheiterns durch Basteln ist hoch.
- Die Tagesmuster des Handelsvolumens haben sich geändert: jüngere Kurven kumulieren früh am Tag und wieder spät am Tag schneller als die Muster von vor zehn Jahren.
- Die erste Reaktion ist, nur jüngere Daten zu nutzen; als jüngere Zeit werden 60 Tage angesetzt.
- Man kann ein rollierendes 60-Tage-Fenster wählen und die modellierten Beziehungen jeden Tag neu schätzen.
- Man kann das jüngste Tagesmuster mit der Verteilung der Muster aus der jüngeren Zeit oder aus weiter zurückliegender Zeit vergleichen und beurteilen, ob der Tag ungewöhnlich ist.
- Ist der Tag ungewöhnlich, kann ein Konservatismus-Filter auf die Prognosen gelegt werden.
- Ein Maß der Änderungsrate lässt sich aus Kennzahlen einschließlich der Momente bis hin zu integrierten Informationsmaßen für den Vergleich von Verteilungen bauen und daraus ein Updateschema, das flexibler ist als das feste 60-Tage-Fenster.
- Die Fragen nach Art der Änderung, Tempo der Evolution und Methoden der dynamischen Aktualisierung sind dieselben wie bei den Reversionsmodellen in Kapitel 2.
- Der lokale geglättete Trend vor einer Katastrophe wird verunreinigt.
- Im Cuscore-Beispiel ist die Steigungsänderung von 1,0 auf 1,3 mit dem Auge kaum zu sehen und mit Student-t-Rauschen auf fünf Freiheitsgraden praktisch unsichtbar, während die Statistik sie deutlich anzeigt.
- Die Rendite eines Wandel-Hedges ist vergleichsweise unempfindlich gegen Änderungen der geschätzten Parameter für Trend und Varianz des zugrunde liegenden lognormalen Preises.
- Bei Kaufman and Broad bleiben die hohe Rendite und das niedrige Risiko des Hedges unter weiten Änderungen von m und a erhalten.
- Die Ergebnisse des Beispiels bleiben im Wesentlichen unverändert, wenn statt der Lognormalverteilung irgendeine Verteilung verwendet wird, die die Beobachtung ungefähr trifft.
- Hohe Rendite und niedriges Risiko des Warrant-Hedges bleiben unter breiten Variationen der Wahl von m und σ erhalten.
- Der optimale Mix riskanter Anlagen ist invariant gegenüber Vermögen, Nichtkapitaleinkommen, Alter und Konsumgeduld. Er hängt nur von den Renditeverteilungen, dem Zinssatz und der Einperioden-Nutzenfunktion ab.
- Weichen Kredit- und Anlagezins voneinander ab, ist das Vorzeichen der Ableitung des optimalen Mix nach dem Zins nicht ohne Weiteres bestimmbar.
- In den Modellen I und II ist das Vorzeichen der Ableitung der Konsumneigung nach der relativen Risikoaversion unbestimmt. Eine Änderung der relativen Risikoaversion kann den Gegenwartskonsum senken oder erhöhen. In Modell IV steigt der optimale Konsum mit der absoluten Risikoaversion.
- Die MV-Optimierung ist sehr empfindlich gegen Fehler in den geschätzten Eingaben. Kleine Änderungen der Inputparameter können große Änderungen der Zusammensetzung des optimalen Portfolios erzeugen (Chopra 1993). Best und Grauer (1991) geben empirische und theoretische Resultate zur Sensitivität gegenüber Änderungen der Mittelwerte.
- Bei Risikotoleranz 50 ist der Cash-Equivalent-Verlust durch Fehler in den Mittelwerten etwa elfmal so groß wie durch Fehler in den Varianzen und über zwanzigmal so groß wie durch Fehler in den Kovarianzen.
- Im Mittel über die Fehlergrößen ist das Verhältnis der Verluste von Mittelwertfehlern zu Varianzfehlern 3,22 bei Risikotoleranz 25 und 21,42 bei Risikotoleranz 75. Das Verhältnis zu den Kovarianzfehlern ist 5,38, 22,50 und 56,84 bei den Toleranzen 25, 50 und 75.
- Bei höherer Risikotoleranz werden Mittelwertfehler relativ zu Varianz- und Kovarianzfehlern noch wichtiger. Bei niedrigerer Toleranz rücken die drei Fehlerarten näher zusammen. Unabhängig von der Toleranz bleiben Mittelwertfehler am wichtigsten, dann Varianzfehler, dann Kovarianzfehler.
- Die Risikotoleranz ist die inverse Steigung der Indifferenzkurve in der Mittelwert-Varianz-Ebene. Je größer sie ist, desto mehr Risiko nimmt der Anleger für etwas zusätzliche Rendite auf sich.
- Eine Risikotoleranz von 50, entsprechend dem Parameter a = 0,04, beschreibt unter recht allgemeinen Annahmen die typischen Allokationen großer US-Pensionsfonds und anderer institutioneller Anleger. 25 ist extrem konservativ, 75 extrem aggressiv.
- Die meisten großen institutionellen Anleger liegen bei einer Risikotoleranz zwischen 40 und 60. In diesem Bereich bleibt der Abstand der drei Fehlerarten erheblich.
- Die Regressionen müssen auf eine gegebene Bahn und ein gegebenes Startvermögen kalibriert werden.
- Die Koeffizienten der Erwartungswertregression ändern sich, wenn der erfasste Bereich von über 1,16 auf den Bereich ab 1,10 erweitert wird, damit hochwertige Bahnen und Pferde mitspielen.
- Für die ersetzte Gewinnwahrscheinlichkeit einer Coupled Entry ist das Vermögen ein hoch signifikanter Regressor und die Poolgröße statistisch insignifikant.
- Die Kopplungskorrektur ist gegen andere Gewichte als ein Drittel und zwei Drittel ziemlich robust; jedes Rennen genau zu gewichten, verlangte Handicapping, das das System nicht verwendet.
- Die Ableitungen des optimalen Einsatzes nach Q sind im Intervall 0,809 bis 0,859 vom Niveau von Q unabhängig.
- An schnellen Bahnen ist der Sieg-Markt effizienter als an langsamen, schlammigen, schweren, nassen oder rutschigen Bahnen, und das Weglassen der letzteren hebt die Nettorendite.
- Werden die GARCH-Parameter per Maximum Likelihood geschätzt und das Modell später neu geschätzt, zeigen die Parameterwerte wenig Persistenz.
- Diese geringe Persistenz spricht dagegen, dass das Modell die Wirklichkeit besonders gut beschreibt.
- Die Log-Likelihood eines GARCH(1,1) ist sehr flach: über einen weiten Parameterbereich ändert sich die Likelihood nur sehr wenig, und die Anpassung wird schwierig.
- Variance Targeting setzt ω gleich der unbedingten Stichprobenvarianz mal (1 − α − β) und variiert nur α und β.
- Schlechte Startwerte der Parameter sind ein eigener Grund, warum die Anpassung misslingen kann.

## Funktionsweise

- Der Nutzer kann Nebenbedingungen einführen oder den Baum verändern, ohne die Suche des Algorithmus zu gefährden.
- Werden die Parameter in einem gleitenden Lookback-Fenster dynamisch optimiert, sind sie keine festen Eingaben. Sie passen sich fortlaufend an, und der Data-Snooping-Bias bezüglich dieser Parameter entfällt.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Liefert die Optimierung keinen sanften Gipfel, sodass ein Parameter über einen Bereich von Einstellungen wirksam ist, ist die Strategie garantiert nicht robust.
- Fällt die Performance bei jeder Parameterwahl außer der optimalen so stark, dass sie inakzeptabel wird, leidet das Modell sehr wahrscheinlich unter Data-Snooping-Bias.
- Kleine Änderungen der Parameter und Bedingungen dürfen die Out-of-Sample-Performance nicht drastisch verändern.
- Das Handelskapital über verschiedene Parameterwerte und Bedingungssets zu teilen mittelt über die Parameter und hält die echte Performance näher am Backtestergebnis.
- Oft ist eine Entscheidung aus einem Mittel über verschiedene Parametersätze besser als die Wahl des einen Satzes mit der besten Backtest-Performance.
- Eine Optimierung auf dem Trainingsset senkt oft die Performance auf dem Testset. Gewählt wird dann ein Satz mit guter, nicht unbedingt bester Performance auf beiden Mengen.
- Bei weniger als etwa 1.000 Datenpunkten werden die Parameter oft so gewählt, dass sie richtig aussehen; dasselbe gilt für die willkürliche Wahl von λ im EWMA und für die willkürliche Fensterlänge der Schluss-zu-Schluss-Volatilität.
- Die retrospektive Kurvenanpassung ist ein Einwand gegen die übliche Implementierung von GARCH, nicht notwendig gegen das Modell selbst.

## Risiken und Grenzen

- CLA-Allokationen reagieren erratisch auf idiosynkratische und auf gemeinsame Schocks.
- Das Inverse-Varianz-Portfolio senkt nach einem Schock die betroffene Anlage und verteilt das Exposure auf alle übrigen, sodass deren Gewichte unabhängig von der Korrelation wachsen.
- Den renditemaximierenden Parameterwert aus einer als invariant behandelten Antwortkurve zu wählen ist riskant, weil die Kurve sich in manchen Jahren so verschiebt, dass die Performance von der Klippe fällt.
- Risikomanagement in der Kalibrierung heißt, von dieser Klippe zurückzutreten und allgemein gute Jahre bei kleinem Katastrophenrisiko zu nehmen statt gelegentlich herausragender Jahre und gelegentlicher Desaster; große Desasterwahrscheinlichkeiten aus beherrschbaren Faktoren gelten als unsolide.
- Modelle mit Hunderten oder Tausenden geschätzter Parameter haben oft keine handhabbare Deutung einzelner Parameter; die Frage, was eine Änderung von θ bedeutet, lässt sich dann nicht stellen, Gruppen von Parametern können aber gemeinsam und manchmal hierarchisch deutbar sein.
- Überwachung von Mechanik bis Handlung setzt voraus, dass man versteht, warum das ausgebeutete Phänomen existiert, was die Gelegenheiten treibt und wie die Ausbeutung im Modell funktioniert.
- In Modell I bricht die Lösung ab, sobald k hoch γ den Wert 1 geteilt durch α erreicht oder überschreitet. Gleichheit liefert einen Kandidaten, der die Funktionalgleichung nicht erfüllt.

## Beispiele

- Im März 2000 wurde ein seit 1996 angedeuteter Trend zu niedrigerer Frequenz als Signal gewertet: 1996 lag er in der lokalen Variation, 1997 war die Bewegung gering, 1998 machten internationale Kreditausfälle und LTCM die Beobachtung unzuverlässig, im vierten Jahr überwog das Signal das erwartete Rauschen.
- Die Strukturparameter des gehandelten Modells wurden damit zum ersten Mal in fünf Jahren neu gesetzt, mit erwarteten zwei bis drei zusätzlichen Renditepunkten über die folgenden Jahre; die Simulation 2000 bis 2002 übertraf das, weil höherfrequente Strategien gegenüber niederfrequenten nachließen.
- Für die MSFT-Tagesrenditen vom 21. Mai 2003 bis zum 21. Mai 2007 ergab die Schätzung ω = 0,00000505, α = 0,053 und β = 0,884.

## Unterschiedliche Quellenpositionen

- Kolanovic und Koautoren (2017) finden, dass Hierarchical Risk Parity Volatilitätsziele besser trifft als Mean-Variance-Portfolios, und bestätigen die Robustheit in Simulationsstudien.
- Raffinot (2017) bezeichnet hierarchisch geclusterte Portfolios als robust.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 248–267 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-014-p248-p267|S. 248–267]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-016-p286-p305|S. 286–305]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-007-p115-p134|S. 115–134]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-015-p267-p286|S. 267–286]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]

## Verwandte Themen
