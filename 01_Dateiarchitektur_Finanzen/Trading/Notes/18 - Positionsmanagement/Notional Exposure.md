---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Positionsgröße"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-01
---

# Notional Exposure


## Kurzdefinition

- Ein Forward tauscht Geld gegen Ware erst zu einem späteren Termin. Bei Geschäftsabschluss fließt kein Geld, ein Barwert ist damit nicht verbunden. Der Kontrakt hat aber einen Notional Value oder Nominalwert.
- Der Notional Value eines Aktienindex-Futures ist der Indexstand mal dem Index-Multiplikator, den die Börse dem Kontrakt zuweist. Die Aktienmenge zur Nachbildung richtet sich nach diesem Betrag.

## Kernaussagen

- Bei physischen Waren ist der Nominalwert die Zahl der bei Fälligkeit zu liefernden Einheiten mal dem Stückpreis. 1.000 Einheiten zu 75 Dollar ergeben einen Nominalwert von 75.000 Dollar.
- Ist die physische Lieferung unpraktisch, etwa bei einem Aktienindex, weil alle Aktien im richtigen Verhältnis und teils als Bruchstücke geliefert werden müssten, ist der Nominalwert der Kassepreis des Index oder Instruments mal dem Point Value. Ein Index bei 825,00 mit einem Point Value von 200 Dollar hat einen Nominalwert von 165.000 Dollar.
- Die Börse setzt den Point Value so, dass der Nominalwert als handelbar gilt. Ist er zu hoch, kann der Kontrakt für die meisten Teilnehmer zu riskant sein. Ist er zu niedrig, können die Transaktionskosten untragbar werden, weil für das gewünschte Ergebnis sehr viele Kontrakte gehandelt werden müssen.
- Eine Preisänderung wirkt auf den vollen Nominalwert. Steigt der Preis im Beispiel von 75 auf 80 Dollar, beträgt die Variation 5 mal 1.000, also 5.000 Dollar, die die Börse vom Verkäufer auf den Käufer überträgt.
- Beispiel: kapitalisierungsgewichteter Index mit Divisor 68.000 notiert bei 100,00, der Multiplikator ist 1.000 Dollar je Punkt. Der Notional Value ist 100,00 × 1.000 Dollar = 100.000 Dollar.
- Ein preisgewichteter Index wird durch dieselbe Stückzahl jeder Komponente nachgebildet, weil das Gewicht proportional zum Kurs ist. Bei 100.000 Dollar sind das je etwa 667 Aktien von A zu 80, B zu 20 und C zu 50. Beim kapitalisierungsgewichteten Index sind es etwa 147 A, 2.941 B und 588 C. Beide Bestände ergeben etwa 100.000 Dollar.
- Nachzubilden ist der Future, nicht der Kassaindex. Ohne Dividenden steigt der Future je Indexpunkt um 1 + r × t, sodass der Aktienbestand den Notional der reinen Indexnachbildung um diesen Faktor übersteigt.
- Bei vier Monaten und 6 Prozent Zins ist der Faktor 1,02: aus 147, 2.941 und 588 Aktien werden etwa 150, 3.000 und 600. Nach einem Monat, noch drei Monate Laufzeit, ist der Faktor 1,015 und der Bestand etwa 149, 2.985 und 597.
- Bei langfristigen Futures in einem hohen Zinsumfeld liegt der nötige Aktien-Notional deutlich über der Futures-Position. Nahe dem Verfall oder bei niedrigen Zinsen sind beide fast gleich.
- Gewinn oder Verlust eines Kontrakts auf realisierte Volatilität am Verfall hängt vom Preis des Eröffnungsgeschäfts, vom Nominalbetrag des Geschäfts und vom Verfallswert ab.
- Quotierungen enthalten typischerweise einen Preis in Volatilitätspunkten und eine Volatilitätsexposition als Vega-Nominal. Ein Market Maker, der realisierte Volatilität mit 19,50 bis 20,50 für 10.000 Dollar Vega-Nominal stellt, kauft bei 19,50 Prozent und verkauft bei 20,50 Prozent, und jeder Volatilitätspunkt ist 10.000 Dollar wert.
- Eine Kundenorder, 25.000 Dollar Vega-Nominal bei 30 zu kaufen, ist bereit, 30 Prozent Volatilität zu zahlen, wobei jeder Volatilitätspunkt 25.000 Dollar wert ist.
- Wird in Volatilitätspunkten mit Vega-Nominal quotiert, aber in Varianzpunkten abgerechnet, ist jeder Varianzpunkt laut Konvention das Vega-Nominal geteilt durch das Doppelte des Volatilitätspreises.
- Zahlt der Käufer 20 für 10.000 Dollar Vega-Nominal und wird in Varianzpunkten abgerechnet, ist jeder Varianzpunkt 10.000 geteilt durch (2 mal 20) gleich 250 Dollar wert.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Die Margin richtet sich nach dem Risiko für die Börse und hängt vom Nominalwert sowie von möglichen Preisschwankungen über die Laufzeit ab. Bei 75.000 Dollar Nominalwert kann die Börse 3.000 Dollar verlangen, die Käufer und Verkäufer sofort hinterlegen.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Kauft jemand realisierte Volatilität bei 20 Prozent mit 1.000 Dollar je Volatilitätspunkt und beträgt die realisierte Volatilität 23,75 Prozent, ist der Gewinn 1.000 mal (23,75 minus 20,00) gleich 3.750 Dollar. Beträgt sie 18,60 Prozent, ist der Verlust 1.000 mal (18,60 minus 20,00) gleich 1.400 Dollar.
- Bei 250 Dollar je Varianzpunkt und Kaufpreis 20 ist der Verlust bei 19 Prozent realisierter Volatilität 250 mal (361 minus 400) gleich 9.750 Dollar. Bei 23 Prozent ist der Gewinn 250 mal (529 minus 400) gleich 32.250 Dollar. Bei 50 Prozent ist der Gewinn 250 mal (2.500 minus 400) gleich 525.000 Dollar, der Verkäufer verliert denselben Betrag.
- Ein Volatilitäts-Cap von 40, Varianz 1.600, begrenzt Gewinn und Risiko in diesem Beispiel auf 250 mal (1.600 minus 400) gleich 300.000 Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-002-p020-p039|S. 20–39]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 457–476 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-025-p457-p476|S. 457–476]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-003-p039-p058|S. 39–58]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 229–248 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-013-p229-p248|S. 229–248]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 248–267 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-014-p248-p267|S. 248–267]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 267–286 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-015-p267-p286|S. 267–286]]

## Verwandte Themen
