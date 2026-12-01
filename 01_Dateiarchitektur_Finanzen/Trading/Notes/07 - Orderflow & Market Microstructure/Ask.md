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
aktualisiert: 2026-11-05
---

# Ask


## Kurzdefinition

- Das Ask, im Text auch Offer, ist ein Quote, zu dem ein Wertpapier auf einem Preisniveau zum Verkauf gestellt wird.

## Kernaussagen

- Offer-Preise liegen stets über den Bid-Preisen, weil es sonst sofort zu einem Match käme.
- Ein Trade entsteht, wenn ein Käufer ein Offer matcht.
- Hohe Preise werden fast immer gegen das Offer gematcht.
- Das gegen das Ask gehandelte Volumen, also die kaufinitiierten Trades, wird VB genannt.
- Das Break-even-Ask der Market Maker liegt über dem erwarteten Preis, mit dem Aufschlag (μ αt (1 − δt)) / (ε + μ αt (1 − δt)) mal (SG − E[St]).
- Ein Kauf zum Ask-Preis ist gleichbedeutend mit einer Market Order zum Kauf und erzeugt positiven Orderflow.
- Verkauft ein Händler 100 Einheiten an Dealer, Market Maker oder Orderbuch, ist der Orderflow minus 100; der Kauf von 100 Einheiten ergibt plus 100.
- Ob eine Transaktion am Bid oder am Ask stattfand, lässt sich für Aktien und Futures aus jedem Tick bestimmen, also aus Änderungen von Best Bid, Ask sowie Transaktionspreis und -größe.
- Eine Transaktion am Ask zählt als positiver Orderflow, eine am Bid als negativer.
- Ist die Bid-Size viel größer als die Ask-Size, wird ein Tick nach oben erwartet, und umgekehrt.
- Market Maker verkaufen zum höheren Ask-Preis P_a; für das Publikum ist P_a der Kaufpreis und der Bid-Preis P_b der Verkaufspreis.
- Die Differenz P_a − P_b heißt Bid-Ask-Spread und ist die primäre Vergütung der Market Maker; typischerweise beträgt sie ein oder zwei Cent.
- Im Roll-Modell nimmt der beobachtete Preis den Wert P_a oder P_b an, wenn der fundamentale Wert gleich (P_a + P_b)/2 gesetzt wird.
- War der zuvor beobachtete Preis das Ask, ist die aktuelle Preisänderung entweder 0 oder −S.
- Im Ordered-Probit-Modell von Hausman, Lo und MacKinlay sind P^a_j und P^b_j der Ask- und der Bid-Preis zum Zeitpunkt t_j.
- Der geltende Bid-Ask-Spread zum Zeitpunkt t_{i−1}, gemessen in Ticks, heißt AB_{i−1} und geht in die bedingte Varianz des latenten Preisänderung ein.
- Für die 206.794 IBM-Trades von 1988 betragen Mittelwert und Standardabweichung des Bid-Ask-Spreads 1,9470 und 1,4625 Ticks.
- Die Verkleinerung der Tick-Größe von einem Achtel auf ein Sechzehntel Dollar soll den Bid-Ask-Spread verringern.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Beim Ticking wird die Kauforder auf den Best Bid plus einen Tick gelegt und nach der Füllung eine Verkaufsorder auf den Best Ask minus einen Tick.
- Ticking verlangt einen ursprünglichen Spread von mehr als zwei Ticks und ist nur profitabel, wenn die Round-Trip-Kommission pro Aktie kleiner ist als der Bid-Ask-Spread minus zwei Ticks.
- Scheitert die Verkaufsorder, wird zum ursprünglichen Best Bid verkauft, mit dem Verlust der Kommission plus einem Tick.
- Nach einem Uptick kann am Best Ask verkauft werden, wenn der Bid-Ask-Spread größer ist als die Round-Trip-Kommission pro Aktie.
- Beim Flipping wird zusammen mit einer großen Buy-Limit-Order am Best Bid eine kleine Sell-Limit-Order am Best Ask gelegt.

## Risiken und Grenzen

- Zeigt ein Datenfehler den Ask von Y als 106 Dollar, wird der fehlerhafte Spread 6 Dollar, ein Anstieg von 20 Prozent über den realen Spread von 5 Dollar, und das kann eine fehlerhafte Order zum Kauf von X und Verkauf von Y auslösen.
- Market Maker passen Bid und Ask sofort an, wenn großer gleichgerichteter Orderflow auf informierte Händler hindeutet.
- Ein Datenfehler kann den wahren Ask von Y, 105 Dollar, als 106 Dollar anzeigen. Der Spread Y minus X steigt dann von 5 auf 6 Dollar, also um 20 Prozent, und kann eine Order auslösen, die X kauft und Y verkauft, obwohl der wahre Spread von 5 Dollar dafür zu klein war.
- Die Differenz zweier Quotes ist gewöhnlich viel kleiner als die Quotes selbst, deshalb wird aus einem kleinen Fehler im Ask ein viel größerer prozentualer Fehler im Spread.

## Beispiele

- Im Paarbeispiel hat Y einen wahren Ask von 105 Dollar und X einen wahren Bid von 100 Dollar, sodass der Spread Y minus X 5 Dollar beträgt und zu klein sein kann, um eine Market Order zum Kauf von X und Verkauf von Y auszulösen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-015-p267-p286|S. 267–286]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-005-p077-p096|S. 77–96]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 305–324 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-017-p305-p324|S. 305–324]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]

## Verwandte Themen
