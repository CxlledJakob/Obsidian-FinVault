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
aktualisiert: 2026-12-14
---

# Average True Range


## Kurzdefinition

- Bei den Turtle Tradern ist N der 20-Tage-exponentielle gleitende Durchschnitt der True Range und steht für die durchschnittliche Preisbewegung des Assets über 20 Tage, also seine Volatilität.
- Die Average True Range mittelt die True Ranges über eine gewählte Periode, zum Beispiel 13 Tage, und macht die Volatilität sichtbar.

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
- Die Mitte einer hohen Wide-Range-Bar dient tendenziell als kurzfristige Unterstützung.
- Weil Volatilität ein Schlüsselfaktor ist, werden ATR-Linien über und unter einem gleitenden Durchschnitt gezeichnet, um die aktuelle Volatilität für Entscheidungen sichtbar zu machen.
- Kerry Lovvorn legt nicht einen, sondern drei Kanäle um einen gleitenden Durchschnitt. Ihre Breite kommt von der Average True Range, gesetzt auf eine, zwei und drei ATRs Abstand.
- Normale Bewegungen bleiben tendenziell im 1-ATR-Kanal. Nur extreme Bewegungen gehen über drei ATRs hinaus, und das zeigt eine nahe Umkehr an.

## Voraussetzungen


## Anwendung im Trading

- Ein Stop bei 1N hat an einem Tag etwa 16 Prozent Wahrscheinlichkeit auszulösen, nur die linke Seite der Verteilung als Verluste gezählt, ungefähr einmal alle 6,25 Tage.
- Ein Stop bei 2N, zwei Standardabweichungen, hat nur rund 2 Prozent Chance, 2,3 von 100 Tagen oder einmal alle 43,5 Tage.
- Kerry Lovvorn zeichnet drei Linienpaare um einen gleitenden Durchschnitt: bei einer, zwei und drei ATRs über und unter einem EMA. Sie dienen Einstiegen, Stops und Gewinnzielen.
- Normale Rückläufe laufen nahe der Marke minus eine ATR unter dem EMA aus; gekauft wird unter dem Wert, also unter dem EMA, und die Frage ist, wie weit darunter.
- Der Stop soll mindestens eine ATR vom Einstieg entfernt liegen. Alles Nähere steht im normalen Marktrauschen und wird leicht von einer zufälligen Kurzbewegung getroffen. Weiter weg wird er eher nur von einer echten Umkehr getroffen.
- Nach dem Kauf werden, je nach bullischer Einschätzung, Gewinnorders bei +1, +2 oder sogar +3 ATR gelegt. Kerry steigt in Schritten aus: ein Drittel bei 1 ATR, ein weiteres Drittel bei 2 ATR, der Rest bei 3 ATR.
- Es ist sehr ungewöhnlich, dass ein Markt längere Zeit außerhalb von drei ATRs handelt; das sind Extrembewegungen. Außerhalb der drei ATRs, aufwärts oder abwärts, ist ein Rücksetzer zu erwarten.
- ATR-Kanäle umschließen nicht nur Preise, sondern auch technische Indikatoren, um Extremniveaus zu finden, an denen Trends wahrscheinlich umkehren. Elder nutzt ATR-Kanäle auf den Wochencharts des Force Index.

## Regeln und Kriterien

- Ein Stich über plus 3 ATRs ist eine Warnung: Der Aufwärtstrend hat ein Extrem erreicht. Danach ist zu beobachten, ob plus 2 ATRs halten.
- Können die Preise nicht über plus 2 ATRs halten, werden Long-Positionen mit Gewinn geschlossen.
- Ein Rückgang, der bei minus 2 ATRs stoppt, ist ein Zeichen der Bodenbildung. Halten die Preise danach über minus 2 ATRs, wird der Boden aufgebaut.
- Ein falscher Abwärtsausbruch, der minus 3 ATRs erreicht und dieses Tief verwirft, ist ein Kauf.
- Kerry Lovvorn setzt ATR-Stops: Wird während eines Preisbars eingestiegen, liegt der Stop mindestens eine Average True Range vom Extrem dieses Bars entfernt. Ein Stop bei zwei ATR ist noch sicherer.
- Derselbe ATR-Abstand kann als Trailing Stop bei jedem neuen Bar nachgezogen werden. Das Prinzip ist, den Stop außerhalb des Marktrauschens zu legen.
- Der gezeigte 2-ATR-Stop am S&P 500 ist ein Close-only-Stop. Intraday-Kreuzungen zählen nicht. Der Markt muss unter dem Stop schließen, damit er greift.
- Ein Spike Bounce liegt vor, wenn der 20-Tage-New-High-New-Low-Index unter minus 500 fällt und danach wieder über dieses Niveau steigt. Die rote Linie läuft zwei ATR unter den Hochs der S&P-Bars, solange das Signal gilt.
- Die Spike-Bounce-Signale A, B und C waren sehr ergiebig, E war zur Zeit der Niederschrift noch aktiv, D endete mit Verlust. Es gibt keine universell profitablen Signale.

## Risiken und Grenzen


## Beispiele

- Abbildung 41.2 zeigt RSOL im Tageschart mit 21-Tage-EMA, Kanälen bei 1, 2 und 3 ATR, MACD-Histogramm 12-26-9 und dem Impulse-System. Die Flächen A bis I setzen Warnung, Verkauf, Bodenalarm und den Kauf am falschen Abwärtsausbruch genau auf diese ATR-Abstände.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 125–144 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-010-p125-p144|S. 125–144]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 144–152 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-011-p144-p152|S. 144–152]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 93–112 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-009-p093-p112|S. 93–112]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]

## Verwandte Themen
