---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Positionskorrelation


## Kurzdefinition

- Die Korrelation der Positionen geht in das gemeinsame VaR ein: das Gesamt-VaR zweier Long-Positionen ist die Wurzel aus VaR1 zum Quadrat plus VaR2 zum Quadrat plus 2 ρ mal VaR1 mal VaR2.

## Kernaussagen

- Das Beispiel hält je 1 Million Dollar long in Cisco Systems und in Intel. Gerechnet wird das tägliche 5-Prozent-VaR aus Tages-Logrenditen vom 2. Januar 1991 bis 31. Dezember 1999.
- Drei Korrelationen werden verwendet: die Stichprobenkorrelation 0,473, die gemeinsam geschätzte konstante Korrelation 0,475 und die prognostizierte zeitvariable Korrelation 0,345 am Ursprung t gleich 2275.
- Die zugehörigen Gesamt-VaR betragen 57.117 Dollar, 58.180 Dollar und 57.648 Dollar. Die Spanne ist etwa 1.100 Dollar.
- Die Einzel-VaR betragen univariat 27.360 Dollar für Cisco und 38.840 Dollar für Intel, bei konstanter Korrelation 30.432 und 37.195 Dollar, bei zeitvariabler Korrelation 30.504 und 39.512 Dollar.
- Diversifikation bemisst sich nicht nach der Zahl der Positionen, sondern danach, wie verschieden die Risiken sind, die sie tragen; die Streuung von Junk Bonds über mehrere Branchen schützte nicht vor einem breiten Abschwung oder einer Kreditkontraktion.
- Schon zehn bis fünfzehn verschiedene Positionen genügen gewöhnlich, um das Portfoliorisiko auf ein akzeptables Niveau zu senken.
- Das gemeinsame Marktrisiko der Positionen lässt sich nicht wegdiversifizieren, aber durch den Verkauf von Index-Futures begrenzen; danach bleibt die relative Performance der eigenen Bestände gegenüber dem Markt.
- Insolvente Schuldtitel schwanken eher mit dem Fortschritt der Reorganisation als mit dem Gesamtmarkt und damit eher miteinander entlang dieses Verfahrens als mit den Aktien- und Anleiheindizes.
- Die Varianz eines Portfolios aus zwei Positionen mit Anteilen α ist αy² σy² + αx² σx² + 2 αy αx ρxy σy σx. Die Korrelation der Positionen bestimmt den gemeinsamen Term.
- In Kovarianzform ist das αy² V(Y) + αx² V(X) + 2 αy αx Cov(Y, X).
- Im Einperioden-Portfoliomodell mit m Schuldnern ist Yi der Ausfallindikator, M = Σ Yi die Zahl der Ausfälle und L = Σ δi ei Yi der Verlust, mit Exposure ei und Verlustanteil 0 ≤ δi ≤ 1.
- Austauschbarkeit des Zustandsvektors formalisiert homogene Gruppen: für jedes k stimmen alle k-dimensionalen Randverteilungen überein. π ist die Ausfallwahrscheinlichkeit jeder Firma, πk die gemeinsame Ausfallwahrscheinlichkeit einer beliebigen Teilgruppe von k Firmen.
- Bei austauschbaren Ausfallindikatoren gilt cov(Yi, Yj) = π2 − π² und damit ρY = (π2 − π²)/(π − π²).
- Die Abhängigkeit der Positionen entsteht aus der Abhängigkeit der kritischen Variablen. Direkte Kreditgeber-Kreditnehmer-Beziehungen tragen dazu bei, treten bei sehr großen Kreditportfolios aber hinter die gemeinsamen Faktoren zurück.
- Zwei Modelle heißen äquivalent, wenn ihre Zustandsvektoren dieselbe Verteilung haben. Verschiedene Kreditrisikomodelle können dieselbe multivariate Verteilung der Ausfallindikatoren erzeugen.
- Im Beispiel zweier homogener Portfolios aus je 1000 Krediten mit Ausfallwahrscheinlichkeit 1 Prozent hat das Portfolio mit Ausfallkorrelation 0,5 Prozent den deutlich schwereren rechten Rand der Verlustverteilung.
- Die Portfolioversionen von KMV und CreditMetrics modellieren die gemeinsame Ausfallverteilung mit demselben Gauß-Copula-Mechanismus und unterscheiden sich in der Bestimmung der individuellen Ausfallwahrscheinlichkeiten.
- Bei 10 000 Gegenparteien und einer Ausfallwahrscheinlichkeit von 0,50 Prozent steigt das 99-Prozent-Quantil der Ausfallzahl von 133 auf 250, wenn die Asset-Korrelation von 2,58 Prozent auf 9,21 Prozent steigt.
- In austauschbaren Bernoulli-Mischungen ist die Ausfallkorrelation zwischen verschiedenen Schuldnern stets nichtnegativ und kann jeden Wert in [0, 1] annehmen.
- Bedingte Ausfallwahrscheinlichkeiten eines Einfaktor-Modells mit steigendem Link sind komonoton: ein Zustand mit hoher Ausfallwahrscheinlichkeit einer Gegenpartei ist ein Zustand mit hoher Ausfallwahrscheinlichkeit aller Gegenparteien.
- Für große Portfolios konvergiert der Verlust je Position bedingt auf die Faktoren fast sicher gegen eine Funktion nur dieser Faktoren.
- Im homogenen Clayton-Modell bestimmen π und θ gemeinsam den abhängigen Ausfallmechanismus der ganzen Gruppe.
- Die aus dem S&P-Einfaktormodell 1981 bis 2000 geschätzten Ausfallkorrelationen derselben Klasse steigen mit fallender Bonität: 0,00040 für A, 0,00149 für BBB, 0,00440 für BB, 0,01328 für B und 0,02788 für CCC.
- Diese Korrelationen betreffen Indikatoren sehr seltener Ereignisse und sind notwendig sehr klein. Die Kreuzkorrelation von A und CCC beträgt 0,00304, die von B und CCC 0,01906.
- Der Diversity Score von Moody’s ersetzt m abhängige Gegenparteien durch d < m unabhängige Gegenparteien mit angepassten Exposures und derselben Ausfallwahrscheinlichkeit.
- Für die Konsistenz des Momentenschätzers der gemeinsamen Ausfallwahrscheinlichkeiten und damit der Ausfallkorrelation braucht es viele Jahre. Ein großer Pool in einem einzigen Jahr genügt nicht, wenn die Mischungsvariable zufällig ist.
- In der Simulationsstudie steigt der relative Schätzfehler der Ausfallkorrelation mit der Kreditqualität. Bei BB und wahrer Logit-Normal-Mischung beträgt der relative RMSE der Momentenschätzung 0,752 und der der Beta-Maximum-Likelihood 0,517.
- Ein großer Kredit, der fast unabhängig vom Gesamtportfolio ist, kann weniger zum Gesamtrisiko beitragen als ein kleinerer Kredit, der wahrscheinlich in genau den Umständen ausfällt, in denen das Portfolio große Verluste erzeugt.
- Die Kapitalallokation bildet diese Beiträge formal über Prinzipien wie Standardabweichungsbeiträge oder Expected-Shortfall-Beiträge ab.
- Bei bedingt unabhängigen doppelt stochastischen Ausfallzeiten ist die Ausfallinformation über die übrigen Schuldner für die Prognose des Ausfalls einer bestimmten Firma nutzlos; Martingalintensität und Hazard Rate stimmen deshalb auch unter der gemeinsamen Information überein.
- In Copula-Modellen gilt das im Allgemeinen nicht: Der kompensierte Ausfallindikator ist bezüglich der eigenen Firmeninformation ein Martingal, bezüglich der Information über die Ausfälle der anderen Schuldner aber nur, wenn die Copula die Unabhängigkeitscopula ist.
- Die erste Ausfallzeit ist doppelt stochastisch mit Hazard Rate gleich der Summe der einzelnen Hazard Rates; die bedingte Wahrscheinlichkeit, dass Firma i die erste ist, gegeben diese Zeit und die volle Hintergrundinformation, ist ihre Hazard Rate zu diesem Zeitpunkt geteilt durch die Summe.
- Verschwindet der idiosynkratische Faktor, folgt der Vektor der Ausfallindikatoren zu einem festen Zeitpunkt einem Bernoulli-Mischmodell, dessen Faktoren die Integrale der systematischen Prozesse bis zu diesem Zeitpunkt sind.
- Im homogenen Duffie-Gârleanu-Modell ohne idiosynkratischen Faktor ist dieser Vektor ein austauschbares Bernoulli-Mischmodell; die Mischvariable ist 1 minus exp des negativen Integrals des systematischen Faktors.
- Sind die Ausfallzahlungen eines First-to-Default-Swaps für alle Firmen gleich, lässt er sich wie ein Single-Name-CDS bewerten, dessen Hazard Rate die Summe der einzelnen Hazard Rates ist.
- Preisformeln für Single-Name-Produkte aus einem Einzelfirmenmodell bleiben im Portfolio gültig, solange die Ausfälle bedingt unabhängig sind, und verlieren diese Gültigkeit, sobald man bedingte Unabhängigkeit verlässt.
- Drei gleichzeitig mit voller Größe gehandelte Positionen, die hoch korreliert sind, bündeln das Risiko auf eine Idee, auch wenn es wie drei getrennte Positionen aussieht.
- Aktien derselben Sektorgruppe liefen korreliert, und jeden Namen zu kaufen war keine Diversifikation.
- Der Sektor-ETF hätte ähnlich gelegen und Kommissionen gespart.
- Unabhängige Ideen heißen hier unkorrelierte Ideen.
- Viele Trader glauben sich diversifiziert und handeln dieselbe Strategie oder Idee über mehrere verwandte Instrumente; sie nehmen damit mehr Risiko, als sie merken.
- Ein Dow-Trade zusätzlich zu einem S&P-500-Trade fügt keine eigene Streuung der Positionen hinzu.
- In Phasen hoher Risikoaversion bewegen sich Positionen in Aktien, Anleihen und Gold hoch korreliert, sodass das Kapital über die drei Klassen faktisch eine Wette ist.
- Bei einer Korrelation der Strategierenditen von 0,20 teilen die Ergebnisse 4 Prozent Varianz; springt sie auf 0,70, liegt die Überlappung nahe 50 Prozent, und die Positionen laufen kaum noch unabhängig.
- Für einen diversifizierten Daytrader sollen die Korrelationen der Renditen aus verschiedenen Setups und die seriellen Korrelationen der Renditen unter den Trades und über die Tageszeiten über die Zeit relativ bescheiden sein.
- Feste Meinungen, die alle Trades in eine Richtung verzerren, sind das Risiko des Daytraders.
- Ob das Geschäft ausreichend diversifiziert ist und ob die Diversifikation sich ausweitet oder verengt, sieht man, indem die Trades nach Strategie geteilt, die Tagesergebnisse in Excel eingetragen und die Korrelationen über verschiedene Perioden berechnet werden.
- Bei Positionen, die über Tage gehalten werden, wird die Rendite jeder Strategie so gerechnet, als wäre am Ende jedes Handelstags alles verkauft worden; das zeigt, ob die Positionen sich im Gleichschritt oder unabhängig bewegen.
- X1 und X2 sind vollständig korreliert und haben Payoffs mit entgegengesetztem Vorzeichen. Das wachstumsoptimale Verhältnis auf der Kante Summe 1 ist etwa 0,54 zu 0,46.
- Dieser Mix senkt den Erwartungswert von 49,5 für die stärkere Variable allein auf etwa 24,7 und glättet die Rate des Kapitalwachstums.
- Die Situationen dürfen abhängig sein. Die zeitlichen Wiederholungen einer einzelnen Situation bleiben unabhängig und identisch verteilt.
- Gleichzeitige Blackjack-Hände am selben Tisch haben eine geschätzte paarweise Korrelation von etwa 0,5 und sollen den Kelly-Bruch je Hand deutlich senken; an verschiedenen Tischen sind sie unabhängig.
- Positive Korrelation der Auszahlungen am selben Tisch liegt zwischen dem Fall derselben Sequenz und dem Fall unabhängiger Sequenzen.
- Bei zwei gleichen Wetten steigt der optimale Bruch je Position, wenn die Korrelation sinkt: m/2 bei Korrelation 1, m/(1 + m²) bei Korrelation 0, 1/2 bei Korrelation −(1 − m)/(1 + m).
- Wertpapierpositionen können nahezu perfekt gleich- oder gegenläufig sein; die gegenläufige Kombination kann einen sehr großen optimalen Bruch tragen.
- Die negative Korrelation von Berkshire und BioTime, −0,1581 in den Monatsdaten, macht eine Beimischung von BioTime besser als Berkshire allein, obwohl Berkshire höheres Mittel und niedrigere Standardabweichung hat.
- Korrelation oder Kovarianz reichen für das exakte simultane Optimum nicht; gebraucht wird die gemeinsame Verteilung.
- Bei Korrelation −1 wird so viel wie möglich gesetzt, weil die Kombination risikolos ist.
- Zwei Titel mit fest gekoppeltem Preis, BRKA und BRKB im Verhältnis 30, hätten identische Kovarianzen zu allen übrigen Titeln und machten die Kovarianzmatrix singulär.
- Die Streuung eines Portfolios prüft über den Korrelationskoeffizienten, wie ein Markt sich relativ zu einem anderen bewegt.
- Bei +1 bewegen sich die Assets im Allgemeinen gleichgerichtet, bei −1 entgegengesetzt, bei 0 sind sie unkorreliert und ihre Bewegungen haben nichts miteinander zu tun.
- Die ideale Korrelation der Anlagen ist null; je näher an 0, desto unabhängiger bewegt sich das Portfolio vom Marktgeschehen.
- Historisch steigen und fallen die Märkte nicht alle gleichzeitig, sodass ein schlecht laufender Markt neben einem unkorrelierten stehen kann, der sich verbessert.
- Diese Streuung garantiert keine Verlustvermeidung, kann die Verluste auf Portfolioebene aber erheblich senken.
- Weil niemand das Gesamtportfolio streng beaufsichtigte, gingen die großen Trader zeitweise überlappende oder identische Positionen ein.
- Durch diese überlappenden Positionen trug die Firma weit mehr Risiko, als die Manager erkannten.
- Die verdeckte Häufung derselben Risiken endete in einem steilen Verlust und der Entlassung vieler Trader.
- Die meisten Tokens an zentralen Börsen folgen BTC. Wer identische Muster handelt, die den BTC-Move auf demselben Timeframe und zur selben Zeit spiegeln, setzt das Geld doppelt auf die Strategie.
- Altcoins korrelieren nicht immer wie erwartet. Fällt BTC, fallen sie oft weiter. Erholt sich BTC, erholen sie sich oft stärker.

## Funktionsweise

- Bei zwei Positionen mit gleich großen Dollar-Einsätzen, eine long und eine short, entscheidet die Kovarianz der beiden Renditen, ob die Volatilität der gemeinsamen Spread-Wette unter, über oder auf der Volatilität einer Einzelposition liegt.
- Sind die beiden Positionen dieselbe Aktie, ist die Korrelation vollkommen positiv, die Kovarianz gleich der Varianz und die Spread-Volatilität null.
- Sind die Positionen unkorreliert, ist die Spread-Volatilität die Wurzel aus der Summe der Varianzen und größer als jede Einzelposition. Bei ähnlicher Volatilität beträgt der Aufschlag etwa 40 Prozent.
- Bei perfekt negativer Korrelation der beiden Positionen ist die Spread-Volatilität doppelt so groß wie die der Einzelposition.

## Voraussetzungen


## Anwendung im Trading

- Emotional ausgeglichene Trader konstruieren relativ ausgeglichene Positionen und Portfolios, indem sie Hedges, unkorrelierte Positionen und Optionen nutzen, um das Risiko zu begrenzen und das Drama hoher Risikobereitschaft und volatiler Märkte zu meiden.
- Das Portfolio mit unabhängigen Wetten auszubalancieren gilt Allen als Schlüsselbestandteil; dafür kommen Themen in Bullpen und Buch.
- Das Portfolio- und Risikomanagement, eine der sieben Grundtätigkeiten auf dem Weg von Best Practices zu Best Processes, kombiniert unkorrelierte oder negativ korrelierte Trades, um zu diversifizieren und die Renditen zu glätten, und steuert das Risiko über mehrere Trades.

## Regeln und Kriterien

- Long Gold und gleichzeitig ein Short in einer anderen Aktie oder einem anderen Sektor nach schlechten Nachrichten zählen als verschiedene Ideen.
- Ohne vier unkorrelierte Ideen wird nicht die ganze Kaufkraft eingesetzt.
- Liegen vier unkorrelierte Ideen vor, wird das Kapital gleichmäßig über die Setups verteilt, darunter kurze Scalps und längere Zeitebenen sowie Long und Short.
- Jede Woche prüfen Allen und Misha das Portfolio und besonders die Korrelationen unter den Positionen.
- Auch wenn Trades im Buch bleiben, wird das Buch fortlaufend angepasst, um verschobene Korrelationen und Faktorexposures auszugleichen.

## Risiken und Grenzen

- Als die Märkte korrelierter wurden und alles Risk-off oder Risk-on schien, verdiente Nolan entweder an allen seinen Trades oder verlor an allen. Die Streuung über mehrere Märkte, die ihm lange genutzt hatte, half nicht mehr, und die risikoadjustierten Renditen erodierten.
- Steigende Korrelationen in Risk-off-Phasen können die Diversifikation im Buch stark senken.
- Die meisten Trades in Eileens Firma waren hoch mit dem Gesamtaktienmarkt korreliert, besonders mit den Small-Cap- und NASDAQ-Indizes, die in soliden Aufwärtstrends lagen.
- Korrelationen innerhalb von Handelsfirmen und zwischen ihnen sind nach Steenbargers Erfahrung erschreckend hoch, wenn alle aus derselben Echtzeit-Informationsbasis schöpfen.
- Fehlende Aufsicht über das Gesamtportfolio erlaubte, dass große Trader zeitweise überlappende oder identische Positionen eingingen.
- Jeder einzelne hatte Grenzen der Positionsgröße, damit Verluste nicht außer Kontrolle geraten.
- In den Phasen überlappender Positionen trug die Firma weit mehr Risiko, als die Manager erkannten.
- Das endete in einem steilen Verlust und der Entlassung vieler Trader.
- Ohne strenge Aufsicht über das Risiko und ohne Best Practices wurde die Verwundbarkeit zu spät erkannt.
- Token, die BTC spiegeln, auf demselben Muster zu handeln, multipliziert das Investment und das Risiko.

## Beispiele

- Nach dem Einfaktor-Marktmodell bleiben zwischen den 13 Aktien große residuale Kreuzkorrelationen, darunter 0,45 zwischen Caterpillar und Alcoa und 0,48 zwischen General Motors und Ford.
- Im BARRA-Modell mit drei Branchenfaktoren ist die modellierte Korrelation innerhalb der Branche höher als die Stichprobenkorrelation. Caterpillar und Procter & Gamble korrelieren in der Stichprobe mit 0,1 und im angepassten Modell mit 0,6.
- Die zweite Hauptkomponente der fünf Monatsrenditen von IBM, Hewlett-Packard, Intel, J.P. Morgan Chase und Bank of America trennt die Technologiewerte von den Finanzwerten und wird als Branchenkomponente gelesen. Die erste ist eine ungefähr gleich gewichtete Marktkomponente.
- Der Kauf der nachrangigen Anleihen der Bank of New England und der gleich große Leerverkauf der Aktie stellt die beiden Positionen gegeneinander: Bei Insolvenz wird die Aktie wertlos und gleicht den Anleiheverlust mindestens aus, bei einer überraschenden Erholung steigt die Anleihe prozentual voraussichtlich stärker, und bei einem Tausch in Aktien würde die Aktie durch die Verwässerung fallen, während die Anleihe von der Tauschprämie profitierte.
- Bei den Aktien X und Y erzwingt die Rechnung mit nur zwei Marktzuständen je Position eine Korrelation von 1. Die gemeinsame Varianz ist 9.000.000 + 250.000 + 2 mal 1.500.000 = 12.250.000, der Kovarianzterm geht also voll ein.
- Dieselbe Streuung auf beide Positionen senkt die Varianz gegenüber einem verdoppelten Einsatz nur in X, 36.000.000, und senkt zugleich den erwarteten Gewinn von 2.000 auf 1.500 Dollar.
- ENL und RUK sind auf der kurzen Renditeskala negativ korreliert, deshalb liegt ihre Spread-Volatilität über beiden Einzelpositionen.
- General Motors und Ford, erste sechs Monate 1999: durchschnittliche Korrelation 0,58, maximale 20-Tage-Korrelation 0,86, minimale minus 0,15. Für die Spread-Ausnutzung zählen die Wechsel der lokalen Korrelation der beiden Positionen.
- Ein Trader verlor viel mehr, als er sollte und als sein Plan vorsah, weil er gleichzeitig drei hoch korrelierte Positionen in voller Größe handelte. Er lag falsch und wurde ausgeblasen.
- Prüft man die Unit-Größe nach Trade-Idee statt nur nach Position, war klar, dass er sich nicht sicher war, kleinere Einsätze zu wollen. Er war aufgebracht, weil er mit der Idee falsch lag, nicht weil er die Risikomanagement-Disziplin verletzt hatte.
- Ein Händler mit vielen Titeln und Optionen für Hedging und Richtung war oberflächlich breit aufgestellt, aber alle Positionen hingen vom Aufwärtstrend ab; in der Range und im Bärenmarkt endeten die Gewinne.
- Hochfrequente Daytrader senken die Gleichläufigkeit durch eine relativ ausgeglichene Mischung aus Long- und Short-Positionen, durch verschiedene Zeitrahmen oder durch verschiedene Aktien.
- Im Paarbeispiel stehen der Russell 2000 und der Dow Jones Industrial in gleichen Dollarbeträgen gegeneinander, ausgelöst durch relative Stärke des NYSE TICK gegenüber dem Dow TICK, sodass die beiden Seiten nicht dieselbe Wette auf die Richtung des S&P 500 sind.
- Der ETH-Trade war ein Hedge gegen den Trend, weil bereits eine Long-Position in BTC lief.
- DATA/BUSD und GRT/BUSD spiegelten einander. Zwei solche Trades sind keine zwei unabhängigen Ergebnisse, sondern eine Verdopplung auf demselben Ereignis, und hätten beide Verluste sein können.
- In der Zwischenbilanz der ersten Trades waren es zwei riskante Gewinne und ein Teilgewinn. Der verpasste zweite Trade zählt neutral. Vier Gewinne waren es nicht.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-031-p571-p590|S. 571–590]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-012-p210-p229|S. 210–229]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 552–571 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-030-p552-p571|S. 552–571]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 343–362 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-019-p343-p362|S. 343–362]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-020-p362-p381|S. 362–381]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 381–400 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-021-p381-p400|S. 381–400]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 419–438 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-023-p419-p438|S. 419–438]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 438–457 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-024-p438-p457|S. 438–457]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-007-p115-p134|S. 115–134]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 42–52 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-004-p042-p052|S. 42–52]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 202–214 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-014-p202-p214|S. 202–214]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-014-p248-p267|S. 248–267]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 381–400 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-021-p381-p400|S. 381–400]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-009-p153-p172|S. 153–172]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-011-p191-p210|S. 191–210]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 219–238 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-013-p219-p238|S. 219–238]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 297–316 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-018-p297-p316|S. 297–316]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 316–335 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-019-p316-p335|S. 316–335]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 430–449 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-025-p430-p449|S. 430–449]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 229–248 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-013-p229-p248|S. 229–248]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 267–286 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-015-p267-p286|S. 267–286]]

## Verwandte Themen
