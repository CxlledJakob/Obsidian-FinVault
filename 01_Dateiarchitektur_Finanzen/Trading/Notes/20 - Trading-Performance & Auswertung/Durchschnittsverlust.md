---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Renditekennzahlen"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Durchschnittsverlust


## Kurzdefinition

- Der Durchschnittsverlust ist die mittlere Rendite der Wetten, die einen Verlust erzielt haben.
- Der mittlere Verlust je Wette ist der Erwartungswert der Wettenergebnisse, die kleiner oder gleich null sind.

## Kernaussagen

- Der Durchschnittsverlust gehört zu den Performance-Kennzahlen, die Dollarbeträge und Renditen ohne Risikoanpassung ausweisen.
- In der Formel der erwarteten Rendite wird derselbe Betrag von 3,97 Prozent, die mittlere absolute Monatsrendite des S&P 500, als durchschnittlicher Verlust abgezogen: ER gleich ppm mal 3,97 minus (1 minus ppm) mal 3,97.
- Bei einer Gewinnwahrscheinlichkeit von null beträgt die erwartete Rendite −3,97 Prozent pro Monat oder −47,6 Prozent pro Jahr.
- Zu den unverzichtbaren Kennzahlen gehört die durchschnittliche Größe der Verlierer, neben der durchschnittlichen Größe der Gewinner.
- Die durchschnittliche Verlustgröße zeigt, wie gut die Risikodisziplin eingehalten wird, besonders die Stop-Losses.
- Wachsen die Verlierer im Schnitt und die Gewinner nicht, soll geklärt werden, ob die Märkte falsch gelesen werden, ob Ausführung und Führung schlecht sind, oder beides.
- 60 Prozent Gewinntrades nützen nichts, wenn der durchschnittliche Verlierer doppelt so groß ist wie der Gewinner.
- Gleichzeitiges Wachsen oder Schrumpfen von durchschnittlichem Gewinn und durchschnittlichem Verlust kann Volatilität oder Positionsgröße spiegeln; die relativen Verschiebungen sind für die Führung des Geschäfts am wichtigsten.
- David Adler setzt die durchschnittliche Verlustgröße neben die durchschnittliche Gewinngröße, einmal für die Gruppe aller Verlierer und einmal je gehandeltem Markt.
- Die Stundenanalyse schlüsselt die Größe der Verlierer nach der Tageszeit des Trades auf.
- Je Markt erfasst er außerdem den größten Verlusttrade.
- Trendfolger werden oft gesägt, weil das Signal sich sofort gegen sie dreht, und es entstehen kleine Verluste. Viele Sägezähne summieren sich.
- Dreht die Richtung gegen die Position, wird sofort glattgestellt. Liegt die Position dann hinten, ist der Trade abgebrochen und ein ausufernder Verlust verhindert.
- Kurzfristige Modelle haben es schwer, die Kosten der vielen Trades zu überwinden. Zu den Kosten gehören Kommissionen und Slippage. Je weniger Trades, vorausgesetzt die Geduld reicht, desto weniger Transaktionskosten und desto leichter ein Gewinn.
- Je langfristiger die Trendfolge-Indikatoren, desto niedriger die gesamten Transaktionskosten.
- In Formel 6-1 ist AL der durchschnittliche Verlust.
- Im Beispielsystem über zwei Jahre beträgt der durchschnittliche Verlust 721,73 Dollar. Der ausgewiesene Gesamtverlust ist 43.304 Dollar bei 43 Verlusttrades.
- Der typische kleinste Verlust, nicht die Scratch-Trades, ist das, was man als Mindestrisiko eines Trades sucht. Scratch-Trades sind schnelle Ausstiege oder Ausstiege, nachdem der Stop auf Breakeven gezogen wurde.
- Ryan Worch stellt in der monatlichen Post-Analyse Average Win versus Loss neben den Prozentsatz Gewinner gegen Verlierer.
- Er fragt, welche Merkmale die Verlierer hatten und ob ein Muster erkennbar ist, und zeichnet das für spätere Märkte und Trades auf.
- Je Underlying wird die Größe der durchschnittlichen Verlusttage festgehalten.
- Die typische Wartezeit bis zur prognostizierten Bewegung hilft, sich nicht aus verlierenden Long-Volatilitäts-Positionen herauszustoppen. Die Frage lautet, wie lange man gewöhnlich auf die prognostizierte Explosion warten muss.

## Funktionsweise

- Im Algorithmus zur Ausfallwahrscheinlichkeit wird er als Mittel der historischen Ergebnisse kleiner oder gleich null geschätzt.
- Wird diese Verlustauszahlung bei gleichem Gewinnziel und gleicher Wettfrequenz negativer, steigt die Trefferwahrscheinlichkeit, die für eine Ziel-Sharpe-Ratio nötig ist.
- Wird die Wettfrequenz bei gleicher Verlustauszahlung kleiner, steigt ebenfalls die nötige Trefferwahrscheinlichkeit.
- In der Formel der mathematischen Erwartung wird der durchschnittliche Verlust mit dem Prozentsatz der Verluste multipliziert und vom Produkt aus Gewinnprozentsatz und durchschnittlichem Gewinn abgezogen.
- In den Rechenbeispielen zieht jeder Verlusttrade 1 ab, sowohl bei 80 Prozent Verlusten und einem Verhältnis über 4 als auch bei 70 Prozent Trefferquote und einem Verhältnis von 0,4.
- Die Vergleichstabellen der Managementmethoden setzen voraus, dass jeder Verlust 1 abzieht und jeder Gewinn 1 addiert.
- Die Formel für den Durchschnittsverlust ist die Summe der Verluste geteilt durch die Zahl der Verlusttrades.

## Voraussetzungen


## Anwendung im Trading

- Wer die Disziplin verliert und Verlierer zu lange hält, verschlechtert das Verhältnis der Größe durchschnittlicher Gewinner zu Verlierern; Carstens' zweites Tool simuliert, was dann mit den Renditen geschieht.
- In Steenbargers frühem Handel waren es wenige große Verlierer, die die Gesamtperformance beeinträchtigten, bis die Verlusttrades konsistent kleiner blieben als die Gewinner.

## Regeln und Kriterien

- Bei der Auswertung einzelner Trades gilt als Zeichen eines gesunden Systems, dass der größte Verlust kleiner ist als der kleinste Gewinn aus den Gewinntrades.

## Risiken und Grenzen

- Der größte bisher gesehene Verlust ist nicht notwendig so schlimm, wie es werden kann. Die Frage ist, ob man das aushält.
- Ein Short-Straddle gewinnt an mehr Tagen, als er verliert; die Verluste sind tendenziell größer als die Gewinne.

## Beispiele

- Im Rechenbeispiel beträgt die Verlustauszahlung minus 0,01 bei 260 Wetten pro Jahr.
- Ray Kelly hatte von dem Zeitpunkt, als die Arbeit mit ihm 1987 endete, bis Anfang 1994 nur einen Verlustmonat, und der betrug lediglich 2 Prozent.
- Der Floortrader im Butterfly kann oft einen Spread glatt kratzen und am anderen einen Tick verdienen. Im schlechtesten Fall kratzt er den ganzen Butterfly glatt.
- In Freds Tabelle liegt der Durchschnitt der elf Verluste bei 746,96 Dollar. Der Mindestverlust scheint etwa 150 Dollar zu betragen; Scratch-Trades unter 75 Dollar wurden gestrichen, sodass 18 Trades in der Matrix bleiben.
- In Ethels Tabelle liegt der Durchschnitt der acht Verluste bei 1.527,63 Dollar, die Verluste summieren sich auf 12.221 Dollar. Drei Mindestverluste lagen bei 477, 501 und 589 Dollar, das angenommene Mindestrisiko ist etwa 500 Dollar.
- Im Beispielsystem wurden Gewinne und Verluste in Spannen von 500 Dollar gruppiert, weil 500 Dollar den Mindestverlust am besten beschrieb. Ein einzelner Verlust von 3.221 Dollar fällt in die Gruppe um 3.000 Dollar.
- Bei 50 Prozent Gewinnquote ist der Edge negativ, wenn die durchschnittliche Gewinngröße 90 Prozent der durchschnittlichen Verlustgröße beträgt, und positiv, wenn sie 110 Prozent beträgt. Sind beide Größen gleich, liegt kein Edge vor.
- Über 100 Trades spielt sich dieser Edge aus. Auf dem Weg bleiben zufällige Schwankungen, auch wenn der Endpunkt bei konstantem Edge relativ konstant ist.
- Im IBM-Beispiel der Tabelle 9.1 ist der größte Tagesverlust 896 Dollar und der durchschnittliche Verlust 344 Dollar, bei 6 Verlusttagen.
- Im Beispiel mit 75 Prozent Trefferquote beträgt der Verlust je Verlusttrade 10 Dollar und fällt in 25 Prozent der Fälle an; über 1.000 Trades entsteht ein Verlust von 1.750 Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 319–338 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-021-p319-p338|S. 319–338]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 438–457 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-024-p438-p457|S. 438–457]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 176–195 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-014-p176-p195|S. 176–195]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]

## Verwandte Themen
