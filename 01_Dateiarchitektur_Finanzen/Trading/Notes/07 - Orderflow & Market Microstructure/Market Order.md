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
aktualisiert: 2026-10-30
---

# Market Order


## Kurzdefinition

- Kauf aus dem Orderbuch heißt Kauf zum Ask-Preis und ist gleichbedeutend mit einer Market Order zum Kauf.
- Orderflow ist bei Lyons (2001) vorzeichenbehaftetes Transaktionsvolumen: plus 100 beim Kauf von 100 Einheiten, minus 100 beim Verkauf von 100 Einheiten.

## Kernaussagen

- Empirische Forschung zeigt, dass Orderflow Preisbewegungen gut vorhersagt.
- Orderflow sagt die kurzfristige Preisbewegung in derselben Richtung voraus.
- Lernt ein großer Hedgefonds eine wichtige Nachricht, senden seine Algorithmen in Sekundenbruchteilen große Market Orders desselben Vorzeichens.
- Die Dringlichkeit dieser Market Orders zeigt, dass die Information neu und nicht weit bekannt ist.
- Market Maker schließen daraus auf informierte Händler und passen Bid und Ask sofort an.

## Funktionsweise

- Für Aktien und Futures lässt sich aus jedem Tick bestimmen, ob die Transaktion am Bid, also mit negativem Orderflow, oder am Ask, also mit positivem Orderflow, stattfand.
- Im Devisenmarkt melden die meisten Dealer keine Transaktionspreise; für diese Strategie kann auf Währungsfutures ausgewichen werden.
- Aus dem Orderflow je Transaktion werden der kumulative oder der durchschnittliche Orderflow über ein Look-back berechnet, um die Preisrichtung vorherzusagen.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Ein fehlerhafter Bid von 110 Dollar kann eine Short-Market-Sell-Order auslösen, die bei 100 Dollar gefüllt wird, weil kein Bid bei 110 Dollar vorhanden war.
- Ein wahrer Spread von 5 Dollar zwischen Ask 105 Dollar und Bid 100 Dollar kann zu klein sein, um eine Market Order zum Kauf von X und Verkauf von Y auszulösen; ein auf 6 Dollar verfälschter Spread, 20 Prozent darüber, kann sie auslösen.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]

## Verwandte Themen
