---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: ["[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"]
unterthema: "Kanalindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Average True Range


## Kurzdefinition

- Bei den Turtle Tradern ist N der 20-Tage-exponentielle gleitende Durchschnitt der True Range und steht für die durchschnittliche Preisbewegung des Assets über 20 Tage, also seine Volatilität.

## Kernaussagen

- Faktoren der Average True Range gehören zu den Ansätzen, mit denen über 20 Jahre versucht wurde, Zyklushochs und -tiefs automatisch zu erkennen, neben prozentualer Preisänderung, Gann-Swing-Charts und Momentumzyklen.
- Keiner dieser Ansätze erwies sich als zufriedenstellend. Jeder verfehlt relevante Pivots oder schließt irrelevante ein.
- Faktoren der Average True Range gehören zu den über etwa 20 Jahre getesteten automatischen Verfahren für Zyklushochs und -tiefs, zusammen mit prozentualer Preisänderung, Gann-Swing-Charts und Momentumzyklen. Keines erwies sich als zufriedenstellend.
- Jeder dieser Ansätze hat Schwächen, die relevante Pivots verfehlen oder irrelevante einschließen.

## Funktionsweise

- Die Dynamic-Trader-Software hat einen Auto-Swing-Modus, der Hochs und Tiefs entweder nach prozentualer Preisänderung oder nach Faktoren der Average True Range auswählt.
- Der Modus spart beim ersten Durchlauf Zeit. Fast immer muss die Swing-Datei danach bearbeitet werden, weil nicht alle relevanten Pivots erfasst wurden.
- Er spart beim ersten Durchlauf Zeit. Fast in jedem Fall muss die Swing-Datei danach bearbeitet werden, weil nicht alle relevanten Pivots gewählt wurden.
- Die True Range ist das Maximum aus Tageshoch minus Tagestief, Tageshoch minus Schluss des Vortags und Schluss des Vortags minus Tagestief.
- N wird fortgeschrieben als 19 mal N des Vortags plus die heutige True Range, das Ganze geteilt durch 20.
- N gilt als die Volatilität einer Bewegung von einer Standardabweichung.

## Voraussetzungen


## Anwendung im Trading

- Ein Stop bei 1N hat an einem Tag etwa 16 Prozent Wahrscheinlichkeit auszulösen, nur die linke Seite der Verteilung als Verluste gezählt, ungefähr einmal alle 6,25 Tage.
- Ein Stop bei 2N, zwei Standardabweichungen, hat nur rund 2 Prozent Chance, 2,3 von 100 Tagen oder einmal alle 43,5 Tage.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 125–144 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-010-p125-p144|S. 125–144]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 144–152 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-011-p144-p152|S. 144–152]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]

## Verwandte Themen
