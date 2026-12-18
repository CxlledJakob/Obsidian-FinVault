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
aktualisiert: 2026-12-17
---

# Aggressive Buyers


## Kurzdefinition

- Der Aggressor eines Kaufs ist die initiierende Seite: Der Käufer matcht ein Offer, und die Tick Rule labelt diesen Trade mit 1.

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

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Aus der Zeichenreihe {bt} lassen sich Features bilden, darunter ein Kalman-Filter auf den erwarteten Folgezustand, Strukturbrüche, die Entropie der Folge, t-Werte aus Wald-Wolfowitz-Runs-Tests und die fraktionale Differenzierung der kumulierten Zeichen.

## Regeln und Kriterien

- Die Tick Rule setzt bt auf 1, wenn die Preisänderung positiv ist, auf −1, wenn sie negativ ist, und auf bt−1, wenn der Preis unverändert bleibt.
- Der Startwert b0 wird willkürlich auf 1 gesetzt.
- Steenbarger verkauft den Markt erst, wenn die Käufer an der Reihe waren: der NYSE TICK muss positiv gewesen sein, und die jüngsten X Preisbalken müssen aufwärts gezeigt haben.
- Der Einstieg nach diesem Käuferzug, also nachdem Short-Eindeckungen und Programmtrades den Markt nach oben gestoßen haben, senkt die Hitze auf dem Trade.
- Gelegentlich wird dadurch ein Trade verpasst; die zusätzlichen Ticks auf den Trades, die zustande kommen, wiegen das mehr als auf.

## Risiken und Grenzen


## Beispiele

- Oben an einer breiten Wochenrange, bei leichtem Volumen, ohne Ausbruch vieler Sektoren und bei etwa gleich viel Volumen am Bid wie am Offer, schließt der kurzfristige Trader, dass die Nachfrage nicht reicht, die Value Area höher zu schieben, und verkauft in Erwartung der Rückkehr in die Mitte der Range.
- Market Delta, das Volumen der ES-Futures zum Offer minus dem Volumen zum Bid, zeigt zusammen mit dem NYSE TICK, ob die Käufer am Offer in der eigenen Richtung aggressiver sind.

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

## Verwandte Themen
