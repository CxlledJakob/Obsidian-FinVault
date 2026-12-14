---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Orderbuch"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Stop Order


## Kurzdefinition

- Eine Stop-Order, auch Stop-Loss-Order, ist eine Kontingenzorder, die zu einer Market Order wird, wenn der Kontrakt zu einem bestimmten Preis handelt.
- Eine Stop-Limit-Order ist eine Kontingenzorder, die zu einer Limit Order wird, wenn der Kontrakt zu einem bestimmten Preis handelt.
- Eine Kontingenzorder wird erst wirksam, wenn eine vorher bestimmte Bedingung im Markt erfüllt ist. Bei einer One-Cancels-the-Other-Order werden zwei Orders gleichzeitig eingegeben, und die Ausführung der einen streicht die andere automatisch.

## Kernaussagen

- Broker nehmen keine ungefähren Orders an, sondern konkrete Preisorders. Deshalb haben Einstieg und erster Schutzstop einen exakten Preis.
- Der Einstieg erfolgt über einen Buy-Stop einen Tick über dem Hoch oder einen Sell-Stop einen Tick unter dem Tief, entweder des letzten abgeschlossenen Bars oder des Swing-Extrems.
- Der erste Schutz ist ein Sell-Stop einen Tick unter dem Swing-Tief oder ein Buy-Stop einen Tick über dem Swing-Hoch.
- Das Auslösen von Stops ist eine vor allem kurzfristige Ursache von Momentum und führt oft zu Breakout-Strategien.
- Über Nacht oder am Wochenende können Stop-Orders auf verschiedenen Preisen bei der Eröffnung zugleich ausgelöst werden, und eine Kaskade trifft auch weiter vom Open entfernte Stops.
- Ein Bruch der Unterstützung löst die dort liegenden Sell-Stops aus und treibt den Preis weiter nach unten; beim Widerstand ist es symmetrisch.
- Diese Niveaus können die täglich von Banken oder Brokern gemeldeten sein oder runde Zahlen nahe dem aktuellen Preis.
- High-Frequency-Händler legen nahe der Unterstützung große Verkaufsorders, um den nächsten Tick zu drücken, die Stops auszulösen und die Shorts danach zu decken.
- Eine Stop Order setzt einen Preis über oder unter dem aktuellen Kurs. Erreicht der Markt diesen Preis, soll eine Kauf-Market-Order beziehungsweise eine Verkaufs-Market-Order ausgelöst werden.
- Eine Stop-Loss-Order kann wenige Punkte unter dem aktuellen Markt liegen, um das Abwärtsrisiko zu begrenzen. Ist der Preis erreicht, wird die Order in die Reihe zur Ausführung gestellt.

## Funktionsweise

- Die meisten Plattformen haben eine Kontingenz: Wird der Buy-Stop ausgeführt, wird sofort der Sell-Stop eingestellt.
- Wird der Buy-Stop am Folgetag nicht ausgeführt, kann am Abend der passende Buy-Stop für den nächsten Tag neu gesetzt werden, wenn die Bedingungen noch gelten.
- Ein Alert auf die Momentumumkehr ersetzt das dauernde Beobachten. Danach werden die Stop-Orders gelegt, und der Markt führt den Buy-Stop aus oder nicht.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Die Swing-Einstiegsstrategie kauft oder verkauft nie zu einem Zielpreis. Ausgeführt wird erst, wenn der Markt sich in die erwartete Trendrichtung bewegt.
- Ob die Stop-Order ausgeführt wird, ist offen. Einstiegspreis und Schutzstop stehen fest, falls sie ausgeführt wird.
- Elder setzt Market Orders fast nur beim Platzieren von Stops und verwendet sonst fast ausschließlich Limit Orders.
- Wird ein Stop-Niveau getroffen, wird daraus eine Market Order; läuft der Trade aus dem Ruder, ist Sparen fehl am Platz, langsam hinein und schnell heraus.
- Die alternative Kauforder ist ein Buy-Stop einen Tick über dem Hoch des Vortags. Nimmt die Rally dieses Hoch aus, erfolgt der Long-Einstieg automatisch.
- Fällt der Markt weiter, wird der Buy-Stop am nächsten Tag auf einen Tick über den letzten Kursbalken gesenkt und jeden Tag weiter gesenkt, bis er ausgelöst wird oder der Wochenindikator das Kaufsignal aufhebt.
- Die alternative Short-Order ist ein Sell-Stop einen Tick unter dem Tief des letzten Balkens. Die Drehung nach unten stoppt auf der Short-Seite ein.
- Läuft die Rally weiter, wird die Verkaufsorder täglich angehoben. Diese nachgezogene Sell-Stop-Technik soll den Intraday-Abwärtsausbruch in Richtung des Wochentrends fangen.

## Risiken und Grenzen

- Märkte können über Buy-Stops und unter Sell-Stops gapen, die Ausführung liegt dann nicht am Orderpreis. In volumenstarken, aktiven Märkten geschieht das nicht oft, und Kontrolle darüber gibt es nicht.

## Beispiele

- Im ES stand der Buy-Stop des Swing Entry bei 1449,50 und der kontingente Schutz-Sell-Stop bei 1411,25. Die Order konnte nach den regulären Handelszeiten gelegt werden.
- Im 60-Minuten-Trailing-Long lag der Buy-Stop bei 1431,25, ein Tick über dem Ein-Bar-Hoch, und der Sell-Stop bei 1406,50, ein Tick unter dem Swing-Tief.
- Im 5-Minuten-Beispiel wurde der Short am nächsten Bar unter 1356,25 ausgeführt, mit Buy-Stop einen Tick über 1362,75.
- Nach der bullischen 15-Minuten-Umkehr im ES liegt der Buy-Stop für den Long bei 1441,75, einen Tick über dem Hoch des letzten abgeschlossenen Bars, und der Schutz-Sell-Stop bei 1435,25, einen Tick unter dem Tief.
- Ein Buy-Stop für mehr als zwei Kontrakte ist bei diesem 20.000-Dollar-Konto nicht zulässig.
- Beim Google-Swing-Einstieg liegt der anfängliche Schutz-Sell-Stop einen Tick unter dem kleineren Swing-Tief bei 505,79.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 172–176 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-013-p172-p176|S. 172–176]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-001-p001-p020|S. 1–20]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-019-p343-p362|S. 343–362]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-021-p381-p400|S. 381–400]]

## Verwandte Themen
