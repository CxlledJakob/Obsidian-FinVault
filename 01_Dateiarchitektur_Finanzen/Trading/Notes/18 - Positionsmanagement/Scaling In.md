---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Trade Management"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Scaling In


## Kurzdefinition

- Scaling-in, in der Tradersprache auch Averaging-in, heißt bei einem linearen mean-revertierenden Modell, bei jedem Preisschritt zu kaufen oder zu verkaufen.
- Scaling-in, auch averaging-in, vergrößert das investierte Kapital, je weiter der Preis eines Assets, eines Spreads oder eines Portfolios vom Mittel abweicht, weil der mögliche Gewinn aus der späteren Umkehr mitwächst.
- Genau das tut die lineare Mean-Reversion-Strategie.
- Average-down heißt, mehr von einem Wertpapier unter den früheren Kaufpreisen zu kaufen, sodass die durchschnittlichen Kosten sinken.
- Scaling-in ist hier, mit relativ kleiner Anfangsgröße einzusteigen und zuzukaufen, sobald frische Information die Trade-Idee bestätigt.
- Averaging heißt, zu verschiedenen Preisen einzusteigen, jeder besser als der vorige: beim Kauf jedes Mal tiefer, wodurch ein besserer Durchschnittspreis entsteht, und beim Aufbau einer Short-Position jedes Mal höher zu verkaufen.

## Kernaussagen

- Die Vor- und Nachteile des Scaling-in werden erörtert.
- Der Kontext ist der Handel mean-revertierender Portfolios.
- Besonders bei Mean-Reversion-Strategien, die mit Spreads arbeiten, wird die Gefahr von Datenfehlern hervorgehoben.
- Gleitender Durchschnitt und gleitende Standardabweichung sollen einen sich langsam ändernden Mittelwert und eine mit der Zeit steigende Varianz mitnehmen und den Gewinn schneller realisieren. Dieser Punkt wird in Kapitel 3 im Zusammenhang mit Scaling-in ausgeführt.
- Schoenberg und Corwin (2010) zeigen, dass Ein- oder Ausstieg an zwei oder mehr Bollinger-Bändern nie optimal ist. Ein einzelnes Niveau, all-in, erzielt im Backtest immer eine höhere durchschnittliche Rendite.
- Die erwarteten Punktgewinne sind 2(F minus L1) für all-in bei L1, 2p(F minus L2) für all-in bei L2 und (F minus L1) plus p(F minus L2) für average-in. Mit p-Dach gleich (F minus L1)/(F minus L2) ist average-in nie am profitabelsten, solange p konstant ist und die Rückkehr nach F sicher ist.
- Ist die Volatilität nicht konstant, ist auch p nicht konstant. Dann kann Scaling-in eine bessere realisierte Sharpe Ratio liefern, auch ohne den höchsten Gewinn, und out of sample das in-sample optimale all-in schlagen.
- Schrittweises Aussteigen muss nicht auf die volle Rückkehr warten. Selbst wenn die Reihe nicht stationär ist und den Mittelwert nie erreicht, lassen sich fortlaufend kleine Gewinne realisieren. Bei großen Größen sinkt zusätzlich der Market Impact.
- Im Zahlenbeispiel von Schoenberg und Corwin wird trotz average-in erst bei F alles geschlossen, und die Kaufkraft deckt genau zwei Kontrakte.
- Regel 3 ist ein Verdopplungsschema: eine Spread-Wette wird verdoppelt, wenn der Spread hinreichend groß wird.
- Die Regel entstand aus der Fehleranalyse schon formulierter Regeln 1 oder 2, also aus beobachteten Spreadmustern, nicht aus der bloßen Festlegung von Ein- und Ausstieg.
- Die typische Bahn der kumulierten Rendite der Ursprungswette ist eine J-Kurve: zuerst Verluste, dann Aufholung, und in der Verdopplungsphase Gewinne.
- Die Dynamik der Wette, nicht die Identifikation von Eröffnungs- und Auflösungsbedingungen, zeigt die Gelegenheit zur Verdopplung; dieselbe Musteranalyse ist bei Modellen beliebiger Komplexität möglich, an echten oder simulierten Trades.
- Drei archetypische Bahnen sind Gewinn von der Eröffnung bis zur Auflösung, Verlust von der Eröffnung bis zur Streichung und die J-Kurve.
- Die Unit-Sizing-Regel startet mit einer Einheit bei einem Maximum von drei. Läuft die Position in die eigene Richtung und erfährt dann einen normalen Rücksetzer, wird eine zweite Einheit hinzugefügt.
- Läuft die Position nicht in die eigene Richtung, bleibt es bei der einen Einheit und einem definierten Stop-Loss, sodass der Verlust klein bleibt, weil die Größe ein Drittel des Maximums ist.
- Der Trader, der Belohnung erwartet, stockt auf dem Rücksetzer auf; der andere nimmt aus Angst um den Buchgewinn den kleinen Gewinn.
- Das Gegenteil von geplantem Aufstocken war, an der Hochwassermarke reduzieren zu wollen und dann auf dem ersten Rebound ganz auszusteigen.
- Mike Bellafiore hat aus den Trading-Tapes Stellen identifiziert, an denen das Aufstocken ein günstiges Chance-Risiko bot, und daraus die Liste When to Add Size gemacht.
- Sieht er einen Trade von dieser Liste, stockt er auf; an diesen Stellen keine Größe hinzuzufügen hält er für unverantwortlich.
- Aufstocken war neben dem vorzeitigen Schließen von Gewinnern eine seiner zwei größten Schwächen, bis die Tapes ihm die Regeln und das Vertrauen dafür gaben.
- Bei mittelfristigen Swing-Positionen ist der Autor eher geneigt, eine Long-Position nach einem täglichen Marktrückgang aufzustocken als nach einem starken Tagesanstieg.
- Das folgt aus dem Befund, dass die Folgerenditen nach schwachen Tagen im S&P 500 positiver und nach starken Tagen gebremster waren.
- Steenbarger steigt in längerfristige Trades mit einem Bruchteil seiner maximalen Positionsgröße ein.
- Wenn er falsch liegt, liegt er gewöhnlich früh im Trade falsch. Das kleinere Anfangsrisiko verliert dann weniger, falls er schnell ausgestoppt wird.
- Läuft das Szenario wie geplant, kauft er zur Position dazu.
- Ist die Position von Anfang an maximal bemessen, wird eine Bewegung dagegen zur Bedrohung.
- Ist sie maßvoller bemessen, kann dieselbe Bewegung gegen die Position weitere Gelegenheit bieten.
- In einem Positionstrade will er nie so groß sein, dass er die normale und erwartbare Hitze gegen die Position nicht aushält.
- Gus Joury startet mit ein bis zwei Kontrakten und erhöht die Größe erst im folgenden Trade, nachdem ein Gewinntrade gezeigt hat, dass er im Einklang mit dem Markt ist.
- Läuft der Markt in seine Richtung, kauft oder verkauft er mit Buy- oder Sell-Stops zur Position nach.
- Je größer die Abweichung vom fairen Wert, desto mehr wird von dem Trade getan. Die Faustregel lautet: in der Klemme verdoppeln. Das gilt nur bis zu einem Punkt.
- Im stetigen Handel verliert man auf der schon aufgebauten Position Geld, während die Preise besser werden. Irgendwann hat dieser Verlust das Kapital so weit verringert, dass eine kleinere Position gewollt ist.
- Für den Log-Vermögens-Fall eines Ornstein-Uhlenbeck-Prozesses wird unterhalb der Wurzel aus 2 zugekauft, wenn der Trade gegen einen läuft. Die maximale Position liegt bei dieser Abweichung. Darüber dominiert der Vermögensverlust.
- Die Theorie zeigt, dass die optimale Handelsregel hier lautet, zu Verlierern zuzukaufen. Die Gefahr liegt nicht in dem Satz, nur Verlierer kauften zu Verlierern zu, sondern darin, dass sich das Mittel fundamental verschiebt.
- Ist etwas fehlbewertet, kann es noch stärker fehlbewertet werden, und man will mehr tun, wenn der Trade Geld verliert.
- In einem mean-revertierenden Umfeld wird die Begründung für den Trade stärker, wenn kleine Beträge verloren werden. In einem Trendumfeld wachsen die Verluste, und Verluste zu schneiden passt dazu, falsch zu liegen.
- Einen Trade erst klein aufzusetzen, um zu sehen, ob er funktioniert, bevor mehr Kapital eingesetzt wird, ist gefährlich ohne vollständiges Verständnis der erwarteten Verteilung von Gewinn- und Verlusttagen.

## Funktionsweise

- Der gesamte Marktwert ist dann ungefähr proportional zur negativen Abweichung vom Mittel.
- Die zugrunde liegende Dynamik ist die Ornstein-Uhlenbeck-Formel dy(t) = (λy(t−1) + μ)dt + dε, also eine Preisänderung proportional zur Differenz aus Mittelpreis und aktuellem Preis.
- Das Bollinger-Band handelt dagegen erst, wenn der Preis eine Schwelle über- oder unterschreitet.
- Die Technik wird in Kapitel 3 behandelt.
- Mit Bollinger-Bändern wird Scaling-in über mehrere Einstiege umgesetzt, entryZscore gleich 1, 2, 3 bis N und exitZscore gleich 0, 1, 2 bis N minus 1, und N wird auf Trainingsdaten optimiert.
- Dieselben Strategien skalieren auch schrittweise aus und müssen den Gewinn nicht bis zur vollen Rückkehr zum Mittel aufschieben.
- In der Modellrechnung gibt es zwei Kontrakte Kaufkraft und drei Verfahren: beide bei L1, beide bei L2, oder einer bei L1 und einer bei L2.
- Die erwarteten Gewinne, bei Ausstieg erst in F, sind 2 mal (F minus L1), 2 mal p mal (F minus L2) und (F minus L1) plus p mal (F minus L2).
- Steenbarger teilt das Kapital je Idee in sechs Einheiten, steigt mit einer oder zwei ein und nimmt eine dritte oder vierte nur, wenn die Idee Unterstützung findet.
- Sind die Trades falsch, dann meist früh in ihrer Lebensdauer; die minimale Einstiegsgröße hält den Drawdown im Irrtumsfall klein, und das Zukaufen bei Unterstützung maximiert die Gewinne der guten Trades.
- Diese Führung ist für die Performance vieler Trader ebenso wichtig wie die Qualität der ersten Ideen.
- Jedes zugekaufte Stück braucht eine eigene Bewertung von Chance und Risiko.
- Zugekauft wird nach normalen Rücksetzern auf günstigen Niveaus. Bei Longs im Aufwärtstrend liegen diese Rücksetzer auf sukzessive höheren Preisen.
- Der Operator sammelt zuerst, was er im Markt bekommen kann, indem er Kauforders auf einer Skala legt, im Beispiel von 33 hinunter auf 30.
- Danach drückt er den Preis durch große Angebote auf etwa 30. Dabei kann er 10.000 Stück verkaufen und 20.000 kaufen und ist am unteren Ende der Akkumulationsspanne mit 10.000 Stück long.
- Die Aktie niedrig und gedrückt zu halten entmutigt andere Käufer, lockt mehr Leerverkauf und kann durch bärische Berichte verstärkt werden. All das hilft ihm, auf der Skala weiter zu kaufen, bis die Linie vollständig ist.
- Wirksamer als ein Nachkauf ohne Methode ist, die Gesamtposition in Pakete zu teilen und über verschiedene Einstiege zu vervollständigen, immer abhängig von Kontext und Strategie des Trades.
- Ist das Asset noch nicht am optimalen Punkt, aber schon in einer Handelszone, und ein weiterer Rückgang möglich, zugleich aber die Angst da, der Markt lasse einen zurück, wird am ersten Niveau mit Einstiegstrigger ein Teil eingesetzt und ein anderer Teil für die tiefere Zone zurückgehalten.
- Im Beispiel nach einer Akkumulationsstruktur sind die erste Zone ein Pivot und die zweite die Creek-Zone, und jeder werden 50 Prozent zugewiesen.
- Erscheint in der zweiten Zone kein Trigger und kehrt der Preis in die Range zurück, war es ein False Breakout; die maximale Wiedereintrittszone muss vorher feststehen, und dort wird ohne Zögern geschlossen.

## Voraussetzungen


## Anwendung im Trading

- Die Fähigkeit lässt sich in der Simulation und mit kleinen Zusätzen zu Trades üben.
- Während des Trades wird die Zeit so strukturiert, dass die für die jeweilige Idee relevante Information hervorgehoben bleibt.
- Eine Übung ist, nach dem Echtgeld-Einstieg jede Position mindestens einmal auf dem Papier aufzustocken und Ausführung, Profitabilität und Hitze dieses Stücks zu verfolgen.
- Das schrittweise Einsteigen in Trades wird im Positions- und Risikomanagement geführt, zusammen mit Stops, Gewinnzielen, der Positionsgröße und dem schrittweisen Aussteigen; dieses Management ist eine der sieben Grundtätigkeiten auf dem Weg von Best Practices zu Best Processes.

## Regeln und Kriterien

- Ist p gleich 0, ist all-in bei L1 am besten, ist p gleich 1, ist all-in bei L2 am besten.
- Die Schwelle p-Dach ist (F minus L1) geteilt durch (F minus L2); darunter schlägt all-in bei L1 sowohl all-in bei L2 als auch average-in, darüber schlägt all-in bei L2 die beiden anderen.
- Es gibt damit keinen Fall, in dem average-in bei konstantem p den höchsten erwarteten Gewinn hat.
- Die Rechnung nimmt an, dass die Rückkehr nach F auf die eine oder andere Weise sicher ist.
- Eine Teilposition lässt die Reserve, bei fallenden Kursen den Durchschnitt zu verbilligen.
- Die eigene Bereitschaft, nachzukaufen, hilft, eine künftige Anlage von einer Spekulation zu unterscheiden.
- Ist das Papier wirklich eine gute Anlage und keine Spekulation, will man es bei niedrigeren Preisen in größerer Menge besitzen.
- Wer schon vor dem Kauf merkt, dass er bei tieferen Kursen nicht nachkaufen will, sollte den Kauf wahrscheinlich unterlassen.
- Über diese fehlende Bereitschaft lassen sich schlecht geführte, hoch gehebelte, in unattraktiven Geschäften tätige oder unverständliche Firmen erkennen und ablehnen.
- Stop-Loss-Orders knapp unter dem Einstand nutzen den Kursrückgang nicht, um die Bestände zu erhöhen.
- Gesamtkäufe einer diversifizierten Liste führender Stammaktien können erfolgen, wenn die Aktien mit erheblichem Abschlag vom angezeigten Normalwert zu haben sind, etwa zu zwei Dritteln dieses Werts. Oder die Käufe erfolgen auf einer Abwärtsskala, beginnend bei etwa 80 Prozent des Normalwerts.
- Der Normalwert entsteht durch einen Multiplikator auf Durchschnittsgewinne von gewöhnlich sieben bis zehn Jahren. Der Multiplikator kann die Gewinne zum etwa Zweifachen des aktuellen Zinses erstklassiger Industrieanleihen kapitalisieren.
- Der Volleigentümer muss erwarten, zu früh zu kaufen und den Markt nach dem Kauf weiter fallen zu sehen. Auf Margin ist das schrittweise Hineingehen in diese Schwünge undurchführbar, weil unmittelbare Ergebnisse verlangt werden.
- Längerfristige Trades werden auf Rücksetzern aufgestockt, nachdem sie in die richtige Richtung gelaufen sind und profitabel bleiben.
- Diese Regel wird mental geprobt und später im kleinen Live-Handel.
- Das Aufstocken erfolgt, weil der Trade bereits profitabel in die richtige Richtung gelaufen ist, und nicht, um einen Verlust zu verbilligen.
- Ist unklar, ob ein Ausbruch im Vorgriff, im Ausbruch selbst oder auf dem Rücksetzer nach einem gültigen Ausbruch gekauft wird, wird die geplante Position gedrittelt: ein Drittel vorher, ein Drittel beim Ausbruch, ein Drittel auf dem Rücksetzer.
- In einer langfristig bullischen Kampagne ist ein nach unten zeigender Kangaroo Tail eine Stelle, an der Longs aufgestockt werden. Ein nach oben zeigender Tail legt eher Gewinnmitnahme nahe als einen Nachkauf.
- Calvin und sein Assistent durften Positionen nur auf Rücksetzern aufstocken. Die Ersteinstiege mussten eine Schwellengröße haben, damit Gewinner sich wirklich wie Gewinner anfühlten.
- Im Paarhandel stockte der Händler Positionen oft auf, die gegen ihn liefen, weil sie besseren Wert boten.
- Die alte Market-Maker-Leiter verkauft 100 auf der ersten Stufe, dann 200 und dann 300. Wird der Markt noch weiter vom fairen Wert weggedrückt, kauft er die Short-Position von 600 zurück, weil sie im Verhältnis zur neuen Kontogröße zu groß ist, nicht notwendig weil sich die Fair-Value-Schätzung geändert hat.
- Einen steigenden Markt zu verkaufen und einen fallenden zu kaufen repliziert eine Short-Option. In jeden mean-reverting Wert hineinzuskalieren verkauft dieselbe Versicherung gegen noch nie eingetretene Ereignisse. Das Aufstocken muss gestoppt werden können, auch wenn es besser aussieht als je zuvor.
- Illiquidität, Transaktionskosten, nicht kontinuierlicher Handel, Positionslimits und Orderbeschränkungen verhindern die exakte Position. Gleichung 8.44 ist ein Leitfaden.

## Risiken und Grenzen

- Die implizite Annahme ist, dass die Wahrscheinlichkeit, vor F noch nach L2 zu fallen, über die Zeit konstant ist; in der Realität ist die Volatilität meist nicht konstant, also auch p nicht.
- Dann liefert Scaling-in voraussichtlich eine bessere realisierte Sharpe Ratio, wenn schon nicht mehr Gewinn.
- In der Stichprobe ist Scaling-in nie optimal, außer Stichprobe kann es die All-in-Methode übertreffen (Schoenberg und Corwin, 2010).
- Bei großen Größen verringert Scaling-in zusammen mit Scaling-out die Marktauswirkung der Trades.
- Der Vorteil des schrittweisen Ausstiegs bleibt auch, wenn die Reihe nicht wirklich stationär ist und nie zum Mittel zurückkehrt, weil kleine Gewinne fortlaufend realisiert werden.
- Scaling-in ist im Backtest oft nicht optimal, im Live-Handel aber häufig nützlich, weil Volatilitäten und Wahrscheinlichkeiten sich ändern.
- Wird der Kursrückgang nach dem Einstieg wegrationalisiert, kann der Fehler verstärkt werden, indem beim weiteren Fallen zusätzliche Stücke gekauft werden, um den Mut der Überzeugung zu zeigen.
- Das Modell wird oft ohne Methode genutzt: ohne Stop-Loss in der Position gefangen, aus Hoffnung auf Erholung erneut einsteigen, um den Durchschnitt zu verbessern.
- Unklar bleibt, warum der Markt sich erholen sollte, was bei weiterem Gegenlauf geschieht und wann das Averaging endet; es ergibt wenig Sinn, solange die Arbeitshypothese nicht bestehen bleibt.
- Averaging um des Averaging willen ist wenig sinnvoll; folgt es einer Methode und ist es Teil des Tradingplans, ist es etwas anderes.
- Das Zerdrücken der Volatilität durch aktivistische Zentralbanken war besonders bedrohlich für Trader, die in Positionen hineinzuskalieren neigten.
- Gerade wenn sie Gewinntrades aufstockten, drehten die Märkte und machten die Gewinn- und Verlustrechnung negativ.
- Über mehrere Jahre fehlte dabei die Fortsetzung, auf die sich Momentum- und Preisausweitungs-Trader verließen.
- Im direktionalen Handel desselben Händlers führte ein Lauf gegen die Position nicht zum Aufstocken, sondern zum hastigen Ausstieg.
- Noch nie gesehene große Abweichungen sind kein Beleg, dass dies der beste Trade ist. Die alte Erfahrung kann irrelevant sein. Defensiv genutzt sucht Erfahrung nach dem, was nicht zum früheren Bild passt, und wird dann vorsichtiger.

## Beispiele

- LabCorp fiel nach dem Kauf zu 34 Dollar im Oktober 2002 bis auf 18 Dollar; Chieftain verdreifachte die Position zu diesen Preisen, nachdem die Research die günstigen Eigenschaften des Geschäfts bestätigt hatte.
- Vor der Regel wartete der Trader, bis der Markt sich in die erwartete Richtung bewegte, und stieg dann mit voller Größe ein. Bis er ein Angebot hob oder ein Bid traf, war die Kurzfristbewegung schon gelaufen und reif für Gewinnmitnahmen der Scalper. Die volle Größe machte die Gegentrendbewegung unerträglich und nahm der Idee die Ausdauer.
- Die Marktbewegung ließ sich nicht kontrollieren, die Positionsgröße schon. Der Prozessfokus stellte das Gefühl der Selbstwirksamkeit wieder her.
- Joes Hochskalieren der Positionen trug einen großen Teil seiner Verluste; Scalps in moderater Größe waren viel wahrscheinlicher profitabel.
- Kevin stockte in der Euphorie auf übergroße Größe auf und hielt dann weit über die gewöhnlichen Stop-Niveaus hinaus.
- Die Gespräche zum Emerging-Market-Thema zeigten, wann diese Märkte mehr Beachtung fanden, und erlaubten, auf guten Niveaus zu den Positionen zuzukaufen.
- Steigt die implizite Volatilität von 20 auf 22 Prozent, weil an einem ruhigen Tag wenige große Orders kommen, und liegt der faire Wert bei 13 Prozent, ist weiteres Verkaufen nach Sinclair wahrscheinlich gerechtfertigt.
- Bei InterOil am 26. Juni 2007, Sturz von 40,2 auf 26,5 Dollar ohne Nachrichten und Sprung der Juli-Implizitvolatilität von etwa 94 auf 120 Prozent bei 6 Millionen Aktien in einer Stunde gegen 600.000 im Tagesdurchschnitt, wäre weiteres Verkaufen von Volatilität leichtsinnig. Jeder Fall ist im Kontext zu prüfen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 229–248 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-013-p229-p248|S. 229–248]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 438–457 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-024-p438-p457|S. 438–457]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-039-p723-p742|S. 723–742]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 42–52 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-004-p042-p052|S. 42–52]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 338–357 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-022-p338-p357|S. 338–357]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-006-p096-p115|S. 96–115]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 58–77 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-004-p058-p077|S. 58–77]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 381–400 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-021-p381-p400|S. 381–400]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 97–114 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-006-p097-p114|S. 97–114]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-010-p172-p191|S. 172–191]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 238–257 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-014-p238-p257|S. 238–257]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 354–373 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-021-p354-p373|S. 354–373]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 430–449 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-025-p430-p449|S. 430–449]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 163–175 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-013-p163-p175|S. 163–175]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 199–218 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-016-p199-p218|S. 199–218]]

## Verwandte Themen
