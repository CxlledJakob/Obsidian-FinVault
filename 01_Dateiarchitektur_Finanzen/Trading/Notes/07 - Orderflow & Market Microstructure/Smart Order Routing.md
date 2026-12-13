---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Mikrostruktur"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Smart Order Routing


## Kurzdefinition


## Kernaussagen


## Funktionsweise

- Die Execution-Engine Sigma X der Plattform REDIPlus von Goldman Sachs leitet Orders sowohl in das interne Crossing-Netz als auch an externe Liquiditätsanbieter.
- Ein Broker kann einen oder mehrere Dark-Pool-Anbieter nutzen, nur sein internes Crossing-Netz, oder kein alternatives Handelssystem.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Ob der bessere Kurs höhere Kommissionen trägt, lässt sich kaum sagen, ohne gleichzeitig bei mehreren Brokern zu handeln und die tatsächlichen Ausführungskosten zu vergleichen.

## Risiken und Grenzen


## Beispiele

- Genannte Dark-Pool-Anbieter sind Liquidnet und Posit von ITG. Deren Orders werden nicht als Bid und Ask angezeigt. Sie stammen aus institutionellen Orders abseits der Börsen oder aus dem Kreuzen interner Kundenorders.
- Über dieses Routing lag der Ausführungskurs oft um mehr als ein paar Cent je Aktie besser als bei Interactive Brokers, genug, um die höheren Kommissionen auszugleichen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]

## Verwandte Themen
