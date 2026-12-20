---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Kanalindikatoren"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Moving-Average-Envelopes


## Kurzdefinition

- Die Moving-Average-Band-Regel umgibt den gleitenden Durchschnitt mit einem oberen und einem unteren Band.
- Ein Kanal besteht aus zwei Linien, die parallel zu einem gleitenden Durchschnitt gezogen werden.
- Der Abstand zwischen oberer und unterer Kanallinie heißt mal Höhe und mal Breite und meint dasselbe Maß.

## Kernaussagen


## Funktionsweise

- Die Bänder können ein fester Prozentsatz über und unter dem Durchschnitt sein, oder ihre Abweichung variiert mit der jüngeren Volatilität, wie beim Bollinger Band.
- Das Aufwärtsdurchstoßen des oberen Bandes setzt die Ausgabe auf +1, und dieser Wert bleibt, bis das untere Band nach unten durchstoßen wird und die Ausgabe auf −1 wechselt.
- Diese Logik heißt Flip-Flop: ein Ereignis kippt die Ausgabe in eine Richtung, das gegenseitig ausschließende zweite Ereignis kippt sie zurück, bei festen wie bei variablen Schwellen.
- Bei einer oberen und einer unteren Schwelle hat die Eingabe drei mögliche Zustände: darüber, darunter oder dazwischen.
- Ein Ereignis ist das Kreuzen einer bestimmten Schwelle in einer bestimmten Richtung; das Aufwärtskreuzen der oberen Schwelle setzt +1, das Abwärtskreuzen der unteren Schwelle setzt −1.
- Ein Kanal entsteht, indem zwei Linien parallel zu einem gleitenden Durchschnitt gezogen werden, eine darüber und eine darunter. Der Abstand kann zusätzlich mit der Volatilität variieren, als Standardabweichungskanal.
- Ein symmetrischer Kanal um einen Durchschnitt ist für Aktien und Futures nützlich. Ein Standardabweichungskanal, manchmal Bollinger-Bänder genannt, ist für Optionshändler geeignet.
- Bei einem EMA-Paar ist der langsamere das Rückgrat. Bei 13- und 26-Tage-EMAs laufen die Linien parallel zum 26-Tage-EMA.
- Obere Linie gleich EMA plus Kanalkoeffizient mal EMA, untere Linie gleich EMA minus Kanalkoeffizient mal EMA. Der Koeffizient ist gewöhnlich ein Prozentsatz des EMA.
- Start bei 3 oder 5 Prozent des EMA, dann anpassen, bis der Kanal ungefähr 95 Prozent aller Preise der letzten 100 Bars enthält, auf Tagesbasis etwa fünf Monate. Nur die extremen Preise ragen wie Handgelenke und Hals aus einem gut sitzenden Hemd.
- Volatile Märkte brauchen breitere, ruhige engere Kanäle. Billigere Aktien haben höhere Koeffizienten als teure. Langfristcharts brauchen breitere Kanäle. Wochenkoeffizienten sind als Faustregel doppelt so groß wie Tageskoeffizienten.
- Autoenvelope zeichnet passende Kanäle für jedes Vehikel und jede Zeitebene automatisch und ist auf den elder-disks enthalten.
- Kerry Lovvorn zeichnet drei ATR-Kanäle im Abstand von einer, zwei und drei Average True Ranges um den Durchschnitt.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Wo eine Hülle gezeichnet wird, hängt von der Volatilität des Titels und von der Zeitspanne des gleitenden Durchschnitts ab, aus dem die Hülle gebaut wird.
- Hüllen werden am besten durch Versuch und Irrtum und durch das Studium der bisherigen Historie des betreffenden Titels konstruiert.
- Ein gut gezeichneter Kanal soll ungefähr 95 Prozent aller Preise der letzten 100 Bars enthalten.
- Längerfristige Märkte haben breitere Kanäle, weil Preise in 100 Wochen größere Strecken zurücklegen können als in 100 Tagen.
- Volatile Märkte haben breitere oder höhere Kanäle als ruhige, schläfrige Märkte.
- Kanäle dienen dem Handel und der Leistungsmessung; Handelssysteme auf Kanälen stehen in Kapitel 41, die Messung im Tagebuch in Kapitel 59.
- Überbewertete und unterbewertete Lagen werden bei Preis-Kanälen oder Envelopes im Channel Trading System wieder aufgegriffen.
- Innerhalb eines gut gezeichneten Kanals ist die Preisaktion normal. Darunter ist der Markt unterbewertet, darüber überbewertet.
- Nie über der oberen Linie kaufen und nie unter der unteren Linie shorten.
- Futures sind viel transparenter als undurchsichtige Forex-Geschäfte. Wann immer Elder Währungen handelt, nutzt er Währungs-Futures. Abbildung 41.1 zeigt den Euro-Future ESH14, März 2014.

## Risiken und Grenzen


## Beispiele

- Ein Beispiel legt Bänder von +3 Prozent und −3 Prozent um den gleitenden Durchschnitt des Dow Jones Transportation Average und ist im S&P 500 short, solange der Index unter dem unteren Band liegt, und sonst long.
- Die Hülle des Goldman-Sachs-Software-ETF ist zu weit gezeichnet, um regelmäßig und verlässlich nützlich zu sein. In etwa 19 Monaten Daten dient die obere Hülle nur einmal als Widerstandszone.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 77–96 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-005-p077-p096|S. 77–96]]
- The New Trading For a Living.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-007-p115-p134|S. 115–134]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]

## Verwandte Themen
