---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Trendindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-17
---

# Directional Movement Index


## Kurzdefinition

- +DI steht für Positive Directional Movement.
- Directional Movement ist der Teil der heutigen Spanne, der außerhalb der Spanne des Vortags liegt, und zwar das größte solche Stück.
- DM ist immer eine positive Zahl; +DM und −DM bezeichnen nur die Bewegung über oder unter die Spanne des Vortags.

## Kernaussagen


## Funktionsweise

- Reicht die heutige Spanne über die des Vortags, ist Directional Movement positiv (+DM); reicht sie darunter, ist es negativ (−DM).
- Liegt die heutige Spanne innerhalb der Spanne des Vortags oder ragt sie nach oben und unten um gleiche Beträge hinaus, ist DM = 0; ragt sie nach beiden Seiten, ist DM positiv oder negativ, je nachdem welcher Teil der Outside-Range größer ist.
- An einem Limit-up-Tag entspricht +DM dem Abstand vom heutigen Schluss zum Hoch des Vortags; an einem Limit-down-Tag entspricht −DM dem Abstand vom heutigen Schluss zum Tief des Vortags.
- Die True Range ist immer positiv und das größte von drei Stücken: Abstand vom heutigen Hoch zum heutigen Tief, vom heutigen Hoch zum Schluss des Vortags, vom heutigen Tief zum Schluss des Vortags.
- +DI = +DM ÷ TR und −DI = −DM ÷ TR; jeder DI ist eine positive Zahl. +DI ist null an einem Tag ohne Aufwärts-DM, −DI ist null an einem Tag ohne Abwärts-DM.
- Die Directional Indicators drücken die direktionale Bewegung als Prozentsatz der True Range aus und machen damit verschiedene Märkte vergleichbar.
- Geglättete Linien +DI13 und −DI13 entstehen per gleitendem Durchschnitt; die meisten Programme erlauben jede Glättungsperiode, etwa 13 Tage. Beide Zahlen sind positiv und werden gewöhnlich in verschiedenen Farben gezeichnet.
- Liegt das heutige Hoch über dem Hoch des Vortags, ist die Menge bullischer; liegt das heutige Tief unter dem Tief des Vortags, ist sie bärischer.
- Die Grundannahmen lauten: Im Aufwärtstrend soll das heutige Hoch über dem Hoch von gestern liegen, die Differenz ist die Aufwärts-Directional-Movement. Im Abwärtstrend soll das heutige Tief unter dem Tief von gestern liegen, die Differenz ist die Abwärts-Directional-Movement.
- Inside Days, an denen Hoch und Tief von heute nicht außerhalb der Spanne von gestern liegen, werden im Wesentlichen ignoriert.
- An Outside Days, an denen Hoch und Tief beide außerhalb der Spanne von gestern liegen, werden Aufwärts- und Abwärts-Directional-Movement beide erfasst, verwendet wird nur der größere Wert.
- Wilder schlägt 14 Tage vor. Die Aufwärts- und die Abwärtstagesummen werden jeweils durch die Average True Range derselben Tageszahl geteilt.
- Die DI-Differenz ist der Absolutbetrag aus Aufwärtssumme minus Abwärtssumme. Die DI-Summe ist Aufwärtssumme plus Abwärtssumme. Der Directional Movement Index ist DI-Differenz geteilt durch DI-Summe, mal 100, und liegt damit zwischen 0 und 100.
- LeBeau und Lucas berichten, dass 14 bis 20 Tage alle gut sind und 18 Tage optimal.

## Voraussetzungen


## Anwendung im Trading

- Nimmt die direktionale Bewegung wahrscheinlich zu, zeigen +DI und −DI die Richtung, bevor gehandelt wird.
- Ein Kreuz von +DI unter −DI ist ein Momentum-Verkaufssignal. Vollendet der Preis dazu ein Kopf-Schulter-Top, wird verkauft. Auf einen ADX-Gipfel oder ein Kreuz geglätteter DIs wird nicht gewartet.
- Babcocks Maß der Trendigkeit ist die Profitabilität, mit einem 28-Tage-Directional-Movement-Index zu handeln: Long, wenn die Netto-Directional-Movement aufwärts zeigt, Short, wenn sie abwärts zeigt.

## Regeln und Kriterien

- Bleibt +DI über −DI, stützt das zusammen mit einem ADX-Ausbruch und dem Ausbruch aus einem umgekehrten Kopf-Schulter im Preis die Fortsetzung des steigenden Trends.
- Liegt +DI13 oben, ist der Trend aufwärts; liegt −DI13 oben, ist der Trend abwärts. Die Kreuzungen von +DI13 und −DI13 geben Kauf- und Verkaufssignale.
- Nur long handeln, wenn die positive Directional Line über der negativen liegt, und nur short, wenn die negative über der positiven liegt; gehandelt wird mit der oberen Directional Line.
- Die komplexen Berechnungen gehören auf den Computer; das Directional System ist in den meisten Programmen für technische Analyse enthalten.
- Das beste Einzelsignal entsteht, nachdem der ADX unter beide Directional Lines gefallen ist und dann steigt. Welche Linie oben liegt, entscheidet, ob ein neuer Bullen- oder Bärenmarkt geboren wird.
- Steigt der ADX um vier Stufen von seinem Tief unter beiden Linien, läutet er den neuen Trend ein.
- Das Kaufsignal liegt vor, wenn die bullische Directional Line über der bärischen liegt und der ADX die bärische Linie nach oben durchstößt.
- Wilders ursprüngliche Verwendung steigt nach Kreuzungen von DI+ und DI− ein. Long, nachdem DI+ über DI− steigt und das Hoch des Vortags durchstoßen wird. Short, nachdem DI− über DI+ steigt und das Tief des Vortags durchstoßen wird. Die Preisdurchdringung ist für ihn ein wichtiger Teil des Signals.

## Risiken und Grenzen

- Nicht jedes Signal wird gehandelt, und ein bereits sehr alter Trend wird nicht hinterhergehandelt.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 96–115 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-007-p115-p134|S. 115–134]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]

## Verwandte Themen
