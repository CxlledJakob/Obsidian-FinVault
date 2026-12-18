---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Transaktionsfluss"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Aggressive Buyers


## Kurzdefinition

- Der Aggressor eines Kaufs ist die initiierende Seite: Der Käufer matcht ein Offer, und die Tick Rule labelt diesen Trade mit 1.
- Aggressive Käufer sind Liquidity Taker: Sie nutzen Market-Orders, haben Eile einzusteigen und greifen Best BID und Best ASK an, wo die Limit-Orders liegen.

## Kernaussagen

- Jeder Trade hat einen Käufer und einen Verkäufer, doch nur eine Seite initiiert ihn.
- Das Volumen der kaufinitiierten Trades, also das gegen das Ask gehandelte Volumen, heißt VB.
- Mehrere Studien, darunter Aitken und Frino (1996), finden für die Tick Rule trotz ihrer Einfachheit eine hohe Klassifikationsgenauigkeit.
- Als konkurrierende Klassifikationsverfahren nennt der Text Lee und Ready (1991) sowie Easley et al. (2016).
- Im Modell von Roll (1984) ist I_t ein Indikator des Auftragstyps: I_t = 1 mit Wahrscheinlichkeit 0,5 bei einer käuferinitiierten Transaktion und I_t = −1 mit Wahrscheinlichkeit 0,5 bei einer verkäuferinitiierten Transaktion.
- Der beobachtete Marktpreis erfüllt P_t = P*_t + I_t S/2, wobei S = P_a − P_b der Bid-Ask-Spread und P*_t der fundamentale Wert in einem friktionslosen Markt ist.
- Ändert sich P*_t nicht, ist die beobachtete Preisänderung ΔP_t = (I_t − I_{t−1}) S/2.
- Liegt der vorherige beobachtete Preis auf dem höheren Ask, ist die nächste beobachtete Preisänderung entweder 0 oder −S.
- Der Indikator IBS_{i−v} ist 1, wenn der Transaktionspreis über dem Mittel aus Ask und Bid liegt, 0, wenn er genau auf diesem Mittel liegt, und −1, wenn er darunter liegt.
- Ein Preis über (P^a + P^b)/2 wird damit als käuferinitiierte Seite der Quote klassifiziert und geht mit drei Lags in den bedingten Mittelwert des Ordered-Probit-Modells ein.
- Im Zerlegungsmodell ist D_i = 1 die Richtung eines Preisanstiegs, gegeben dass überhaupt eine Preisänderung eintritt.
- Damit der Markt steigt, müssen die Käufer aggressiver sein als die Verkäufer.
- Steigt der Preis weiter, besteht noch Handelsinteresse in dieser Zone, insbesondere bei Käufern mit Initiative und Aggressivität, die auch bei steigendem Preis weiterkaufen, weil sie einen weiteren Anstieg erwarten.
- An der Preisobergrenze endet die Preisfindung: Die Käufer wollen nicht weiterkaufen, möglicherweise weil sie den Preis nicht mehr als billig sehen.
- Steigt der Preis, wollen immer weniger Käufer weiterkaufen, weil sie ihn zusammen mit den Verkäufern als teuer zu sehen beginnen.
- Eine Buy-Market-Order ist eine aggressive Order zum aktuellen Preis und dient dem Einstieg zum Kauf sowie dem Schließen einer Verkaufsposition, mit Gewinn oder mit Verlust.
- Aggressive Market Orders heißen Sweeps, weil sie die verfügbare Liquidität verbrauchen, auch wenn die Order in Blöcken auf verschiedenen Preisniveaus stückweise gefüllt wird, bis sie vollständig ausgeführt ist; das kann höhere Transaktionskosten erzeugen.
- Eine Market Order garantiert die Ausführung, nicht den konkreten Preis, wegen der ständigen Preisänderung und des Spreads.
- Einmal gesendet, lässt sich eine Market Order nicht mehr stornieren, weil sie automatisch ausgeführt wird.
- Ob der Preis steigt oder fällt, entscheidet die aggressive oder passive Haltung der Teilnehmer. Die Seite, die mit mehr Überzeugung Druck ausübt, bewegt den Markt.
- Fehlendes Interesse einer Seite kann die Bewegung in die Gegenrichtung erleichtern. Zum Schieben des Preises bleibt die Aggressivität der anderen Seite nötig.
- Fehlendes Angebot kann einen Anstieg erleichtern. Ohne aggressive Käufer, die die zur Ausführung anstehenden Orders in der Ask-Spalte aufnehmen, kann der Preis nicht höher laufen.
- Die bloße Zahl der Käufer gegen die Zahl der Verkäufer erklärt die Bewegung nicht. Beide Seiten sind immer gleich zahlreich, weil jeder Kauf einen verkaufsbereiten Kontrahenten braucht.
- Der NYSE TICK zeigt, ob Käufer oder Verkäufer zu einem Zeitpunkt aggressiver sind.
- Der NYSE TICK betrachtet jede Sekunde des Handelstags die Aktien des NYSE Composite Index. Sein Wert ist die Summe aller Upticks minus aller Downticks.
- TICK-Werte nahe null zeigen keine besondere Dominanz von Käufern oder Verkäufern und sind in ruhigen Märkten üblich.
- Trendbewegungen setzen oft mit sehr hohen oder sehr niedrigen TICK-Werten ein.
- Extremes Kaufen, während die Preise neue Hochs erreichen, hilft einzuschätzen, wie viel Interesse und Beteiligung hinter der Bewegung stehen.
- Steenbarger verfolgt den NYSE TICK bei der Ausführung in Echtzeit und für die Analyse auf Ein- und Fünf-Minuten-Basis.
- Ein NYSE TICK von +800 oder mehr bedeutet, dass ein großer Anteil der Aktien gleichzeitig aufwärts tickt, und ist eine Fußspur institutioneller Korbkäufe, die einzelne Trader und kleine Firmen nicht tragen können.
- Sehr viele sehr hohe TICK-Werte und nicht viele niedrige machen einen Aufwärts-Trendtag wahrscheinlich.
- An wichtigen Markttiefs folgen auf sehr niedrige TICK-Werte oft sehr hohe. Das großflächige Abstoßen zieht längerfristige Teilnehmer an, die Value suchen.
- Addiert man den TICK jeder Minute zu einer kumulierten Summe, dominieren die Käufer über die Zeit, wenn der TICK an einem Trendtag die meiste Zeit über null verbringt und der kumulative TICK stetig steigt.
- Einzelne TICK-Werte bilden nicht selten vor dem Preis einen Boden.
- Ein kurzfristiges Momentum des kumulativen TICK, die Änderung über x Tage, neigt dazu, in mittleren Marktzyklen vor dem Preis zu gipfeln und zu boden.
- Werte des Dow TICK über +18 bedeuten, dass eine Mehrheit der Dow-Aktien gleichzeitig aufwärts tickt, typischerweise wegen Programmhandels, also Korbausführungen großer Teilnehmer.
- Steenbarger kauft auf Schwäche des Dow TICK, die keine frischen Preistiefs bringt, weil die Verkäufer den Markt dann nicht tiefer bewegen können.
- Bei einem Rückprall waren die Dow-TICK-Werte stark, der NYSE TICK überschritt aber nie +500. Das zeigte Short-Eindeckung unter den Large Caps und keine Aufnahme frischen Kaufens über das breite Universum.
- Diese aggressiven Orders sind der eigentliche Motor des Marktes, weil sie die Transaktionen initiieren.
- Damit der Preis steigt, müssen die Käufer alle auf diesem Niveau liegenden Verkaufsorders aufnehmen und zusätzlich aggressiv weiterkaufen, um den Preis ein Niveau höher zu neuen Verkäufern zu zwingen.
- Passive Kauforders bremsen die Abwärtsbewegung, können den Preis aber nicht allein nach oben treiben.
- Nach oben bewegen den Preis nur Buy-to-Market-Orders oder Crossing-Orders, die zu Buy-to-Market werden, etwa Stop-Losses auf Short-Positionen.
- Fehlendes Angebot erleichtert den Anstieg: Zieht es sich zurück, liegen weniger Kontrakte in der ASK-Spalte, und der Preis kann mit sehr wenig Kaufkraft nach oben laufen.
- Solange die Kaufinitiative im steigenden Markt die gesamte Liquidität, das Angebot, auf höheren Niveaus verbraucht, steigt der Preis weiter.
- Mit steigendem Preis sinkt das Käuferinteresse, weil der Preis zunehmend teuer wirkt, und das Verkäuferinteresse steigt, weil er zunehmend billig wirkt.
- Bei der bullischen Wende kommt die Kaufinitiative mit Aggression im ASK, nach der Erschöpfung der Verkäufer und der passiven Absorption der Verkäufe.
- Eine Buy-Market-Order wird mit der ersten Sell-Limit-Order in der ASK gematcht und in der ASK-Spalte angezeigt, weil der aggressive Kauf die Transaktion initiiert hat.
- Nicht alles, was in der ASK ausgeführt erscheint, ist Kauf mit der Absicht, Kaufdruck auf den Markt zu legen.
- Das manuelle Schließen eines Shorts, mit Verlust oder Gewinn, läuft über eine Buy-Market-Order und erscheint in der ASK.
- Der Stop-Loss eines Shorts ist ein Buy-Stop und erscheint ebenfalls in der ASK.
- Viele aggressive Käufer können die ASK drücken und dennoch von den Sell-Limits einer Iceberg-Order aufgehalten werden, sodass der Preis nicht steigt.
- Die Software bildet immer nur die Kreuzung von aggressiv und passiv ab und kann die Absicht hinter der Buy-Market-Order nicht kennen.
- Erscheinen in einer potenziellen Spring-Test-Position aggressive Käufer und drücken den Preis nach oben, ist das der Fußabdruck, der die Analyse zu bestätigen scheint und eine Handelsgelegenheit bietet.
- Dass dieser Einstiegstrigger über der vorgeschlagenen Zone erscheint, sagt nichts darüber, ob der Trade im Gewinn oder Verlust endet, weil neue Information jederzeit die Wahrnehmung der Teilnehmer ändern kann.

## Funktionsweise

- Jede Transaktion einer Aktie liegt näher am damaligen Best Bid oder am Best Offer. Über die Zeit summiert, zeigt diese Ausführungsinformation, wie stark Käufer oder Verkäufer ihre Stücke mit Dringlichkeit akkumulieren oder verteilen.
- Ein wachsender Anteil der Geschäfte großer diskretionärer Trader lief über Ausführungsalgorithmen, und die meisten dieser Algorithmen hinterließen deutliche Fußabdrücke in den Märkten.
- Aus der Abfolge der Transaktionen in einer Trade-für-Trade-Zeitreihe ließ sich mit einem bedeutsamen Grad an Genauigkeit erkennen, ob Käufer zu einem Zeitpunkt mit besonderer Dringlichkeit ausführten.
- Das Aggregieren dieser Information ergab Maße des Kaufdrucks, die Einsichten gaben, die aus traditionellen Preis- und Volumencharts nicht möglich waren.
- Alles Interessante geschah innerhalb der Ein-Minuten-Bar, weil andere Marktdaten angesehen wurden als zuvor.
- Käufer beteiligen sich passiv, indem sie ihre Nachfrage auf dem BID liegen lassen, oder aktiv, indem sie das ASK angreifen.
- Kaufinitiative sind große Trades mit Market-Orders in der ASK-Spalte, wenn der Einstieg long gesucht wird.
- Bei einer Kaufinitiative soll der Schlusskurs zugunsten der Imbalance liegen, und die Imbalances sollen im unteren Teil der Kerze bleiben.

## Voraussetzungen


## Anwendung im Trading

- Aus der Zeichenreihe {bt} lassen sich Features bilden, darunter ein Kalman-Filter auf den erwarteten Folgezustand, Strukturbrüche, die Entropie der Folge, t-Werte aus Wald-Wolfowitz-Runs-Tests und die fraktionale Differenzierung der kumulierten Zeichen.
- Der Vorschlag an den fundamentalen Long/Short-Manager lautete, Positionen in fundamental starken Aktien erst aufzustocken, wenn frühe Zeichen der Akkumulation sichtbar sind. Das kann die Drawdowns begrenzen und die Wetten wirksamer hebeln.
- Maxwell las am Depth-of-Market-Schirm, wann Käufer auf einem Niveau hereinkamen oder es verließen. Konnten die Käufer ein vorheriges Hoch nicht nehmen, nahm er schnell die Gegenseite.
- Wer Aufwärts- und Abwärtsticks über alle den Tag handelnden Aktien aggregieren kann, hat einen möglichen Informationsvorsprung gegenüber Tradern, die nur Balkencharts ansehen.
- Kevin erkannte die meiste Zeit handwerklich die Käufer in der Tiefe der Marktbildschirme.

## Regeln und Kriterien

- Die Tick Rule setzt bt auf 1, wenn die Preisänderung positiv ist, auf −1, wenn sie negativ ist, und auf bt−1, wenn der Preis unverändert bleibt.
- Der Startwert b0 wird willkürlich auf 1 gesetzt.
- Steenbarger verkauft den Markt erst, wenn die Käufer an der Reihe waren: der NYSE TICK muss positiv gewesen sein, und die jüngsten X Preisbalken müssen aufwärts gezeigt haben.
- Der Einstieg nach diesem Käuferzug, also nachdem Short-Eindeckungen und Programmtrades den Markt nach oben gestoßen haben, senkt die Hitze auf dem Trade.
- Gelegentlich wird dadurch ein Trade verpasst; die zusätzlichen Ticks auf den Trades, die zustande kommen, wiegen das mehr als auf.
- Eine bullische Kontrolle sind Imbalances in der ASK-Spalte auf einer Kerze mit gutem Volumen, die im oberen Drittel der Gesamtspanne schließt. Je weiter unten in der Kerzenspanne die Imbalances liegen, desto stärker ist die Aktion.
- Die Seite hat die aggressiv gehandelten Kontrakte gegenüber der Gegenspalte übertrieben übertroffen und genug Momentum für drei Imbalances hintereinander auf verschiedenen Preisniveaus.

## Risiken und Grenzen


## Beispiele

- Oben an einer breiten Wochenrange, bei leichtem Volumen, ohne Ausbruch vieler Sektoren und bei etwa gleich viel Volumen am Bid wie am Offer, schließt der kurzfristige Trader, dass die Nachfrage nicht reicht, die Value Area höher zu schieben, und verkauft in Erwartung der Rückkehr in die Mitte der Range.
- Market Delta, das Volumen der ES-Futures zum Offer minus dem Volumen zum Bid, zeigt zusammen mit dem NYSE TICK, ob die Käufer am Offer in der eigenen Richtung aggressiver sind.
- Im bullischen Zwei-Kerzen-Muster folgt eine Initiative-Kerze mit ASK-Imbalances, relativ hohem Volumen und einem Delta von plus 607.
- Die bullische Kontrollkerze hat weite Spanne, gutes Volumen und positives Delta. Das Imbalance-Niveau fällt mit dem VPOC der Kerze zusammen.
- Im Euro/Dollar vom 2. bis 6. Juli 2020 stellt die Rotation des Delta von minus 240 auf plus 183 auf dem Footprint das Drehmuster zugunsten der Käufer dar.
- Im Pfund/Dollar der Woche vom 29. Juni bis 3. Juli 2020 zeigen zwei Kerzen aggressive Käufer mit positivem Delta von 685 und 793 und hinterlassen Ungleichgewichte in der ASK-Spalte.
- Im S&P 500 vom 17. Juli 2020 hat die bullische Kerze ein im Vergleich sehr positives Delta und relativ höheres Volumen als der Durchschnitt. Dieses Ungleichgewicht wiegt schwerer als die bloß visuelle Übernahme, und danach wird die Kauforder gesendet.
- Im US-Dollar/Kanadischer Dollar vom 22. Juli 2020 muss über der Zone des potenziellen Spring der aggressive Kauf gesehen werden, bevor das Aufwärtsungleichgewicht beginnt, weil der Preis noch etwas weiter laufen oder die bärische Entwicklung fortsetzen kann.
- Genau dort erscheint das Ungleichgewicht in der ASK-Spalte, was einen spekulativen Kauf nahelegen kann. Das ist das Signal, bevor Orders gesendet werden.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-015-p267-p286|S. 267–286]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 96–115 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-006-p096-p115|S. 96–115]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 115–134 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-007-p115-p134|S. 115–134]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 305–324 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-017-p305-p324|S. 305–324]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 21–40 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-002-p021-p040|S. 21–40]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 97–114 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-006-p097-p114|S. 97–114]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 316–335 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-019-p316-p335|S. 316–335]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 335–354 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-020-p335-p354|S. 335–354]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 134–153 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-008-p134-p153|S. 134–153]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 248–267 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-014-p248-p267|S. 248–267]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 305–324 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-017-p305-p324|S. 305–324]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 324–342 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-018-p324-p342|S. 324–342]]

## Verwandte Themen
