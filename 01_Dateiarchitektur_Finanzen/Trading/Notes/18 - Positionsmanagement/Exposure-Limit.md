---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Portfolioführung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-10-30
---

# Exposure-Limit


## Kurzdefinition


## Kernaussagen

- Der Broker oder der Risikomanager kann einen Höchsthebel Fmax setzen, der kleiner ist als die Summe der Beträge der Kelly-Hebel.
- Bruttohebel ist die Summe der Beträge von Long- und Short-Marktwerten geteilt durch das Eigenkapital.
- Nettohebel ist der Saldo aus Long- und Short-Marktwerten geteilt durch das Eigenkapital.
- Ein erlaubter maximaler Drawdown kleiner als 1 ist eine zusätzliche Nebenbedingung der Hebeloptimierung.
- Bei CPPI ist nur der Anteil D des Kapitals dem Handel ausgesetzt, 1 minus D bleibt Cash.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Die Short-Seite wird bei 25 Prozent und bei 35 Prozent auf etwa 70 Prozent long und 30 Prozent short zurückgeführt.
- Ein großer Deal wird nur mit einem Teil des Kapitals oder der Mittel verfolgt.
- Mit jedem neuen Trade wird das zugehörige Risiko neu bewertet, getrennt nach Übernacht, zwischenfristig und langfristig.
- Zu viel Inventar bindet Kapital, sodass neue Gelegenheiten ausfallen. Kein Inventar senkt die Einnahmechance.
- Bei niedrigerem Kapital oder um die Angst bei Maximum-Trades zu senken, kann ein Maximum-Trade über Option-Spreads laufen.
- Die übliche Empfehlung, alle Kelly-Hebel mit Fmax geteilt durch die Summe ihrer Beträge zu multiplizieren, ist unter der Nebenbedingung nicht mehr wachstumsoptimal.
- Ist Fmax viel kleiner als die Kelly-Summe, ist es oft optimal, die gesamte Kaufkraft in die Strategie mit dem höchsten mittleren Excess Return zu legen.
- Risikomanager, beim unabhängigen Händler vielleicht der Ehepartner, können einen viel kleineren Drawdown als 1 vorschreiben.

## Risiken und Grenzen


## Beispiele

- Als Beispiel, nicht als feste Empfehlung: Wer bis zu drei Futures gleichzeitig handelt, beschränkt sich auf einen Maximum-Trade zur selben Zeit, also auf eine große langfristige Position.
- Zwei gaußische, unkorrelierte Strategien haben Kelly-Hebel 4,4 und 4,9, zusammen 9,3; bei Fmax gleich 2 ist das Wachstumsoptimum, die gesamte Kaufkraft auf die zweite Strategie zu legen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 214–225 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-016-p214-p225|S. 214–225]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 297–314 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-019-p297-p314|S. 297–314]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]

## Verwandte Themen

- Rebalancing
- Diversifikation
