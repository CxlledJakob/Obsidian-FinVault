---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Orderbuch"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Level-II-Daten


## Kurzdefinition


## Kernaussagen

- Orderbuch-Software dieser Art hat nur Level II der Tiefe, und die meisten Märkte können nur zehn Liquiditätsebenen über und unter dem aktuellen Preis zeigen.
- Jenseits dieser zehn Ebenen liegt weiterhin Liquidität, sichtbar aber nur für wen Level III hat, vor allem die Liquiditätsprovider.

## Funktionsweise


## Voraussetzungen

- Für das Backtesting einer Hochfrequenzstrategie müssen manchmal Level-2-Quotes eingegeben werden, zusätzlich zu vielen Monaten Tick-Daten aus Trades und Quotes, möglicherweise auf vielen Symbolen.
- Die Datenmenge überfordert den Speicher der meisten Rechner, wenn sie nicht besonders behandelt wird, etwa durch parallele Rechenverfahren.

## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Die meisten Spezial-Backtesting-Plattformen sind überhaupt nicht dafür ausgerüstet, Level-2-Quotes oder sämtliche Bid-, Ask- und Last-Tick-Preise samt Größen zu backtesten.
- Deshalb verlangt das Backtesting einer Hochfrequenzstrategie gewöhnlich ein eigenes Programm mit besonderer Anpassung.
- Selbst mit historischen Daten des gesamten Orderbuchs hängt der Gewinn einer Hochfrequenzstrategie noch von den Reaktionen der anderen Marktteilnehmer ab.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]

## Verwandte Themen
