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

# Aggressive Sellers


## Kurzdefinition

- Der Aggressor eines Verkaufs ist die initiierende Seite: Der Verkäufer matcht ein Bid, und die Tick Rule labelt diesen Trade mit −1.

## Kernaussagen

- Jeder Trade hat einen Käufer und einen Verkäufer, doch nur eine Seite initiiert ihn.
- VS ist das Volumen der verkaufsinitiierten Trades, also das Volumen, das gegen das Bid gehandelt wird.
- Im Roll-Modell ist die Aggressorseite bt ein Element von {−1, 1}.
- Mehrere Studien, darunter Aitken und Frino (1996), finden für die Tick Rule eine hohe Klassifikationsgenauigkeit.
- Im Modell von Roll (1984) bedeutet I_t = −1 eine verkäuferinitiierte Transaktion und tritt mit Wahrscheinlichkeit 0,5 ein; I_t = 1 ist die käuferinitiierte Gegenseite, ebenfalls mit Wahrscheinlichkeit 0,5.
- Mit diesem Indikator gilt P_t = P*_t − S/2 bei einer verkäuferinitiierten Transaktion.
- Ändert sich der fundamentale Wert nicht und lag der vorherige Preis auf dem niedrigeren Bid, ist die nächste beobachtete Preisänderung entweder 0 oder +S.
- E(I_t) = 0 und Var(I_t) = 1, und die Folge {I_t} ist unabhängig.
- IBS_{i−v} = −1 markiert eine Transaktion unterhalb des Mittels aus Ask und Bid, also die verkäuferinitiierte Seite der geltenden Quote.
- Im Zerlegungsmodell ist D_i = −1 die Richtung eines Preisrückgangs, sofern A_i = 1 eine Preisänderung anzeigt.
- Die Wahrscheinlichkeit eines Preisanstiegs bei eingetretener Änderung fällt auf 0,085, wenn die vorherige Änderung ebenfalls ein Anstieg war, und steigt auf 0,904, wenn die vorherige Änderung ein Rückgang war.
- Damit der Markt fällt, müssen die Verkäufer mit größerer Entschlossenheit und mehr Antrieb handeln als die Käufer.
- An der Preisobergrenze halten die Verkäufer den Anstieg für übertrieben und sehen eine Verkaufsgelegenheit in der Erwartung, dass der Preis zu fallen beginnt.
- Steigt der Preis, werden Verkäufer motivierter zu verkaufen, weil sie den Preis als teuer sehen; fällt er, sinkt ihr Interesse, weil sie ihn als billig sehen.
- Halten die Teilnehmer ein Asset für teuer, verkaufen sie es, und der Preis fällt, bis er Niveaus erreicht, die sie nach ihren Bewertungen für fair halten.
- Eine Sell-Market-Order ist eine aggressive Order zum aktuellen Preis und dient dem Einstieg zum Verkauf sowie dem Schließen einer Kaufposition, mit Gewinn oder mit Verlust.
- Sie wird ausgeführt, sobald der beste Kauf- und Verkaufspreis, Best BID/ASK, verfügbar ist.
- Der NYSE TICK zeigt aggressives Verkaufen als Downticks, wenn Verkäufer dominieren und mit Dringlichkeit die Bids treffen.
- TICK-Werte nahe null zeigen keine besondere Dominanz der Verkäufer und sind in ruhigen Märkten üblich.
- Trendbewegungen setzen oft mit sehr niedrigen TICK-Werten ein.
- Extremes Verkaufen, während die Preise neue Tiefs erreichen, hilft einzuschätzen, wie viel Interesse und Beteiligung hinter der Abwärtsbewegung stehen.
- Ein NYSE TICK von -800 oder weniger bedeutet, dass ein großer Anteil der Aktien gleichzeitig abwärts tickt. Das ist eine Fußspur großer institutioneller Korbverkäufe.
- Sehr viele sehr niedrige TICK-Werte und wenige hohe machen einen Abwärts-Trendtag wahrscheinlich.
- An wichtigen Tiefs ist das großflächige Abstoßen von Aktien das, was längerfristige Value-Käufer anzieht. Sehr niedrige TICK-Werte, denen sehr hohe folgen, sind dort ein häufiges Muster.
- An einem Abwärts-Trendtag verbringt der TICK die meiste Zeit unter null, und der kumulative TICK fällt stetig.
- Der kumulative TICK gipfelt nicht selten vor dem Preis.
- Dow-TICK-Werte unter -18 zeigen, dass eine Mehrheit der Dow-Aktien gleichzeitig abwärts tickt, typischerweise durch Programmhandel.
- Ein leichter Weg, Aktien zu verkaufen, ist, die liquidesten Namen abzustoßen, direkt oder indirekt über Index-Futures oder ETFs. Beides kann die liquiden Namen gleichzeitig ticken lassen.
- Steenbarger verkauft auf Stärke des Dow TICK, die keine neuen Preishochs erzeugt, weil die Käufer den Markt dann nicht höher bewegen können.
- Über mehrere Tage war der Dow TICK ungewöhnlich schwach, während der kumulative NYSE TICK frische Hochs machte. Der Verkaufsdruck blieb auf die Large Caps begrenzt, und darunter lag breite Stärke.
- Aggressive Teilnehmer nehmen über Market-Orders Liquidität, greifen Best BID und Best ASK an und initiieren die Transaktionen; sie sind der Motor des Marktes.
- Damit der Preis fällt, müssen die Verkäufer alle auf diesem Niveau liegenden Kauforders aufnehmen und weiter nach unten drücken, damit der Preis Käufer auf tieferen Niveaus sucht.
- Passive Verkaufsorders bremsen den Anstieg, treiben den Preis aber nicht allein nach unten.
- Nach unten bewegen den Preis nur Market-Sells oder Crossing-Orders, die zu Market-Sells werden, etwa der Stop-Loss von Long-Positionen.
- Fehlende Nachfrage erleichtert den Fall: Zieht sie sich zurück, sinkt die Zahl der Kontrakte im BID, und der Preis kann mit sehr wenig Verkaufsinitiative tiefer laufen.
- Solange die Verkaufsinitiative im Bärenmarkt die gesamte Liquidität, die Nachfrage, auf tieferen Niveaus verbraucht, fällt der Preis weiter.
- Mit fallendem Preis sinkt das Verkäuferinteresse, und das Käuferinteresse steigt.
- Die Umkehr einer Aufwärtsbewegung verbindet die Erschöpfung der Käufer, den ersten passiven Verkauf der großen Akteure und die aggressive Initiative der Verkäufer.
- Eine Sell-Market-Order wird zum nächsten Preisniveau der BID-Spalte geführt und mit den dort wartenden Buy-Limits gematcht; angezeigt wird sie im BID, weil der aggressive Verkauf initiiert hat.
- Nicht alles, was im BID ausgeführt erscheint, ist Verkauf mit der Absicht, Verkaufsdruck auf den Markt zu legen.
- Das manuelle Schließen eines Longs, mit Verlust oder Gewinn, läuft über eine Sell-Market-Order und erscheint im BID.
- Der Stop-Loss eines Longs ist ein Sell-Stop und erscheint ebenfalls im BID.
- Der Hauptfehler der Orderflow-Analyse ist der Glaube, alles in der ASK habe eine Kaufinitiative und alles im BID eine Verkaufsinitiative.
- Eine Sell-Market-Order ist aggressiv zum aktuellen Preis und dient dem Verkaufs-Einstieg oder dem Schließen einer Kaufposition, mit Gewinn oder mit Verlust.
- In einer bestimmten Handelszone mit Kontextstütze wird die Initiative in der erwarteten Richtung wichtiger genommen als das Visualisieren der vorherigen Übernahme, weil diese nicht immer in der echtesten Form erscheint.
- Die Initiative ist für Order-Flow-Trader unverzichtbar, die Übernahme nicht, weil am Ende auf die Spekulanten gewartet wird, die die Kontrolle endgültig aus dem Gleichgewicht bringen.

## Funktionsweise

- Die Summe der Ausführungen näher am Best Bid oder am Best Offer zeigt über die Zeit, in welchem Grad Verkäufer ihre Anteile mit Dringlichkeit verteilen.
- Aus der Trade-für-Trade-Zeitreihe ließ sich mit einem bedeutsamen Grad an Genauigkeit erkennen, ob Verkäufer zu einem Zeitpunkt mit besonderer Dringlichkeit ausführten.
- Das Aggregieren ergab Maße des Verkaufsdrucks, die traditionelle Preis- und Volumencharts nicht lieferten.
- Die Fußabdrücke kamen von den Ausführungsalgorithmen, über die ein wachsender Anteil der Geschäfte großer diskretionärer Trader lief.
- Verkäufer treten ein, indem sie ihre Gebote auf dem ASK platzieren oder das BID mit Market-Orders angreifen.
- Verkaufsinitiative sind große Trades in der BID-Spalte. Objektiv ist das die Ausführung aggressiver Sell-Market-Orders, und im Kontext wird die Absicht gelesen, direktional Verkaufsdruck aufzubauen.
- Diese großen Trades sollen ideal oben im Footprint liegen. Folgt eine Abwärtsbewegung, erscheint das methodisch als Sign-of-Weakness-Bar.
- Bei einer Verkaufsinitiative soll der Schluss zugunsten der Imbalance liegen, und die Imbalances bleiben im oberen Teil der Kerze.

## Voraussetzungen


## Anwendung im Trading

- Maxwells Muster war, Pukes zu faden. Sah er den Markt eine wichtige Unterstützung brechen und Trader aus ihren Positionen flüchten, wusste er, dass Angst den Trade trieb und bald die Gelegenheit auf der Gegenseite lag.
- Konnten Verkäufer ein vorheriges Tief nicht nehmen, nahm er schnell die Gegenseite.
- Im Dollar-Beispiel trifft der Trader nach der unerwartet lockeren Fed Bids und steigt aus den langen Dollar-Positionen aus.
- Wer Aufwärts- und Abwärtsticks über alle den Tag handelnden Aktien aggregieren kann, hat einen möglichen Informationsvorsprung gegenüber dem Blick auf Balkencharts.
- Kevin erkannte die meiste Zeit handwerklich die Verkäufer in der Tiefe der Marktbildschirme.

## Regeln und Kriterien

- Die Tick Rule setzt bt auf −1, wenn die Preisänderung negativ ist, und übernimmt bei unverändertem Preis das Zeichen des vorherigen Trades.
- Steenbarger kauft den Markt erst, wenn die Verkäufer an der Reihe waren: der NYSE TICK muss negativ gewesen sein, und die letzten X Preisbalken müssen abwärts gezeigt haben.
- Der Einstieg nach diesem Verkäuferzug, nachdem Programmtrades den Markt nach unten gestoßen haben, senkt die Hitze.
- Gelegentlich wird ein Trade verpasst; die zusätzlichen Ticks auf den genommenen Trades wiegen das mehr als auf.
- Eine bärische Kontrolle sind Imbalances in der BID-Spalte auf einer bärischen Kerze mit hohem Volumen, die im unteren Drittel ihrer Spanne schließt. Je höher die Kerzenspanne, desto besser.

## Risiken und Grenzen


## Beispiele

- Etwa gleich viel Volumen am Markt-Bid wie am Offer, bei leichtem Gesamtvolumen am oberen Rand einer breiten Range und ohne Ausbruch vieler Sektoren, spricht gegen ausreichende Nachfrage, die Value Area höher zu schieben.
- Im bärischen Beispiel dreht das Delta von plus 197 auf minus 171. Die BID-Imbalance liegt auf der Hochseite, die Kerze schließt an den Tiefs.
- Die bärische Kontrolle entsteht auf einer Kerze mit großem Displacement, hohem Volumen und großem negativem Delta.
- Im Pfund/Dollar vom 3. August 2020 folgt auf die Übernahme der Käufe eine große Verkaufsbeteiligung, vor allem am großen negativen Delta, die eine Verkaufsinitiative und den möglichen Beginn des bärischen Ungleichgewichts nahelegt.
- Die nächste bärische Kerze bestätigt die Verkäuferkontrolle: weite Spanne, gutes Volumen und Schluss an den Tiefs, eine SOWbar.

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
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 21–40 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-002-p021-p040|S. 21–40]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 97–114 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-006-p097-p114|S. 97–114]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 316–335 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-019-p316-p335|S. 316–335]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 335–354 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-020-p335-p354|S. 335–354]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 134–153 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-008-p134-p153|S. 134–153]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 248–267 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-014-p248-p267|S. 248–267]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 324–342 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-018-p324-p342|S. 324–342]]

## Verwandte Themen
