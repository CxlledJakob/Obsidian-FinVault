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
aktualisiert: 2026-12-18
---

# Bid


## Kurzdefinition

- Das Bid ist ein Quote, zu dem ein Wertpapier auf einem Preisniveau zum Kauf gestellt wird.
- Die BID-Spalte des Orderbuchs ist der Ort, an dem Käufer ihre Orders, Buy-Limit-Orders, platzieren und an dem Verkäufer ihre Verkaufsorders matchen.

## Kernaussagen

- Ein Trade entsteht, wenn ein Verkäufer ein Bid matcht.
- Niedrige Preise werden fast immer gegen das Bid gematcht.
- Das gegen das Bid gehandelte Volumen, also die verkaufsinitiierten Trades, wird VS genannt.
- Das Break-even-Bid der Market Maker ist der erwartete Preis abzüglich (μ αt δt) / (ε + μ αt δt) mal (E[St] − SB).
- Market Maker kaufen zum Bid-Preis P_b; für das Publikum ist P_b der Verkaufspreis.
- Im Roll-Modell ist eine Transaktion mit I_t = −1 zum Preis P*_t − S/2 die Bid-Seite des Spreads S = P_a − P_b.
- War der zuvor beobachtete Preis das Bid, ist die nächste beobachtete Preisänderung entweder 0 oder +S, sofern sich der fundamentale Wert nicht ändert.
- Der Bid-Preis P^b_j bildet zusammen mit dem Ask P^a_j das Mittel, an dem der Indikator IBS eine Transaktion als über, auf oder unter der Quote klassifiziert.
- Der in Ticks gemessene Spread zwischen Ask und Bid zum vorherigen Trade beeinflusst im Ordered Probit die bedingte Varianz der latenten Preisänderung.
- Für IBM 1988 liegt der mittlere Spread bei 1,9470 Ticks.
- Wer Calls kauft oder Puts verkauft, ist long im Markt und hedgt durch Verkauf des Underlyings. In das Preismodell gehört dann ein Preis nahe am Bid, weil das der Preis ist, zu dem das Underlying voraussichtlich verkauft werden kann.
- Im Beispiel steht der letzte Handel bei 75,25 und der Spread bei 75,20 bis 75,40. Das Bid ist 75,20.
- In einem illiquiden Markt mit sehr weitem Spread und wenigen Kontrakten je Preis ist selbst eine kleine Verkaufsorder zum quotierten Bid schwer ausführbar, besonders bei schnellen Preisänderungen.
- In einem sehr liquiden Markt mit engem Spread und vielen Kontrakten je Preis kann bei einem schnellen Entschluss ein Preis nahe der Mitte an die Stelle des Bid treten.
- Im Beispiel der Kontrakte A 128/131, B 47/49 und C 68/70 ist der Bid des Spreads aus Kauf von A und Verkauf von B und C gleich 128 minus 49 minus 70, also 9.
- Ein Market Maker quotet denselben Spread im Beispiel mit 11 Bid statt 9, enger als der aus den Einzelquotes abgeleitete Bid, weil die Ausführung aller Beine auf einmal für ihn weniger Risiko bedeutet.
- Beim Straddle-Quote 6,25 zu 6,75 ist 6,25 der Bid. Wer den Straddle verkaufen will, handelt zum Bid von 6,25.
- Der Market Maker nennt für den ganzen Spread einen Bid und einen Ask. Bei Straddle, Strangle, Butterfly oder Kalender geschieht das gewöhnlich schnell. Bei mehreren Optionen in ungewöhnlichen Verhältnissen kann die Berechnung mehrere Minuten dauern.
- Verkauft wird zum Bid und gekauft zum Offer. Im Beispiel mit drei Monaten, 4,00 Prozent und 0,25 Dividende liegen die Bids bei Aktie 51,45, 50-Call 4,10 und 50-Put 2,35.
- Der synthetische Put aus Call zum Offer 4,20 und Aktie zum Bid 51,45 folgt aus 4,20 − Put = 51,45 − 50 + 50 × 0,04 × 3/12 − 0,25 = 1,70. Der synthetische Put kostet damit 2,50 und ist teurer als der Put zum Offer 2,40.
- Die Conversion verkauft den Call zum Bid 4,10, kauft den Put zum Offer 2,40 und die Aktie zum Offer 51,50. Die Näherung ergibt 4,10 − 2,40 = 1,70 gegen 51,50 − 50 + 50 × 0,04 × 3/12 − 0,25 = 1,75. Synthetisch wird die Aktie bei 1,70 verkauft und bei 1,75 gekauft.
- Im Call-Butterfly bringt der Verkauf zweier 50-Calls zum Bid 4,10 eine Gutschrift von 8,20. Im Put-Butterfly bringt der Verkauf zweier 50-Puts zum Bid 2,35 eine Gutschrift von 4,70. Im Iron Butterfly werden der 50-Put zum Bid 2,35 und der 50-Call zum Bid 4,10 verkauft.
- Ein Bid-Preis ist der Betrag, der für den Kauf eines Wertpapiers geboten wird.
- Im Freiverkehr, wo oft keine Information über die letzte Transaktion vorliegt, kann der Broker nur Bid- und Ask-Preise einholen.
- Bei „10 1/2 bid, 10 5/8 asked“ waren die Bieter bereit, 10,50 Dollar je Aktie zu zahlen. Heute lautet eine enge Notiz etwa 10,50 Dollar Bid und 10,51 Dollar Asked.
- Der Bid ist das, was ein Käufer für die Ware bietet; ein Verkäufer kann warten, bis die Preise steigen, oder das niedrigere Gebot annehmen.
- Ein Trade entsteht auch, wenn ein eifriger Bär die Bedingungen des Käufers akzeptiert und etwas billiger verkauft.
- Hält ein Verkäufer auf einen höheren Preis aus, kann ein anderer zu einem niedrigeren Preis dazwischentreten; die Unentschiedenen machen Verkäufer deshalb eher bereit, zum Bid zu handeln.
- Die Verkäufer im Gipfelbereich des Australischen-Dollar-Renko verkauften nicht zum Bid, sondern zum Ask, an Käufer, die aufzahlten, um mehr Kontrakte zu besitzen.
- Dieses Muster ist derselbe Grad von Distribution, den Wyckoff auf den Tape-Reading-Charts beobachtete.
- Das Bid ist das Gebot des Käufers: Die Nachfrage bietet eine bestimmte Menge zu einem bestimmten Preis.
- Der höchste Preis in der BID-Spalte heißt Best BID und ist der beste Preis, zu dem das Wertpapier verkauft werden kann.
- Die BID-Spalte ist der Teil des Orderbuchs, in dem Käufer ihre Limit-Kauforders platzieren und Verkäufer ihre Verkaufsorders matchen.
- Aggressive Verkäufer mit Eile greifen den Best BID an, wo die Limit-Orders liegen.
- Käufer erzeugen Nachfrage, indem sie ihre Orders im BID liegen lassen.
- Zieht sich die Nachfrage zurück, sinkt die Zahl der Kontrakte im BID, und der Preis kann mit sehr wenig Verkaufsinitiative fallen.
- Es gibt nicht einen einzigen Preis, sondern Kauf- und Verkaufspreis; der Ausführungsmechanismus bestimmt den Preis.
- Sell-Market kreuzt Buy-Limit und erscheint im BID, weil der aggressive Verkauf initiiert hat.
- Eine Kreuzung im BID ist immer Sell-Market mit Buy-Limit, aber die Absicht dahinter ist nicht erkennbar.
- Nicht alles im BID ist Verkauf mit der Absicht, Verkaufsdruck zu erzeugen.
- Das manuelle Schließen eines Longs per Sell-Market und der Sell-Stop als dessen Stop-Loss erscheinen im BID.
- Der Take-Profit eines Shorts ist eine Buy-Limit-Order und erscheint im BID.
- Im BID stehen die wartenden Kauforders; jenseits der angezeigten Ebenen liegt weitere Liquidität, die nur Level III sieht.
- Eine Kreuzung im Bid ist immer ein Sell Market gegen ein Buy Limit.
- Nicht alles, was in der Bid-Spalte erscheint, ist Verkauf mit der Absicht, Verkaufsdruck aufzubauen.
- Die Annahme, alles im Bid habe eine Verkaufsinitiative, ist die Hauptfehlerquelle der Orderflow-Analyse; die Software kann die Absicht hinter der Kreuzung nicht kennen.
- Der Stop Loss einer Kaufposition, Sell Market, gekreuzt mit dem Take Profit einer Verkaufsposition, Buy Limit, erscheint im Bid, obwohl beide draußen sind und kein neuer Verkaufsdruck entsteht.
- Wenig Nachfrage im Bid, also wenige Buy Limits, lässt wenige aggressive Verkäufe den Preis nach unten bewegen, nachdem passive Verkäufe aggressive Käufe im Ask blockiert haben.
- Orders aus Hedging, Spekulation und Arbitrage erscheinen ebenfalls im Bid, und nicht alle haben eine direktionale Absicht.
- Das höchste Bid ist die letzte grüne Kauforder im Orderbuch, also die Kaufseite, die dem letzten Preis am nächsten liegt.

## Funktionsweise

- Auf Pro-rata-Märkten wie den Eurodollar-Futures an der CME wird dem Bid sofort beigetreten, damit bei einer Ausführung auf der Bid-Seite ein Teil zugeteilt wird.
- Beigetreten wird nur, wenn die ursprüngliche Bid-Size viel größer ist als die Ask-Size; das heißt Ratio Trade.
- Der erwartete Füllungsanteil entspricht dem Verhältnis der eigenen Ordergröße zur gesamten Ordergröße auf dem Bid-Preis.
- Steigt der Bid danach um einen oder mehrere Ticks, wird mit Gewinn verkauft.
- Bewegt sich der Bid nicht oder bleibt die Verkaufs-Limit-Order ungefüllt, lässt sich wegen der großen Bid-Size voraussichtlich noch zum ursprünglichen Best Bid verkaufen, mit Verlust nur in Höhe der Kommission.
- Beim Ticking liegt die Kauforder auf dem Best Bid plus einem Tick.
- Beim Flipping auf Märkten mit Zeitpriorität wird eine große Buy-Limit-Order auf den Best Bid gelegt, um Kaufdruck vorzutäuschen, und nach Füllung der kleinen Gegenseite sofort storniert.
- Die Lage jeder Transaktion näher am Best Bid oder am Best Offer, über die Zeit summiert, zeigt den Grad dringlicher Akkumulation oder Distribution.
- Käufer lassen Nachfrage passiv auf dem BID liegen. Verkäufer greifen das BID mit Market-Orders an.
- Die Verkaufs-Übernahme erscheint als starke Aktivität in der BID-Spalte: angreifende Verkaufsorders werden mit Kauf-Limit-Orders gematcht, und der Preis kann nicht fallen.
- Große Trades in der BID-Spalte sind objektiv die Ausführung aggressiver Sell-Market-Orders.
- Bärische Kontrolle wird an Imbalances in der BID-Spalte auf einer bärischen Kerze mit hohem Volumen und Schluss im unteren Drittel gelesen.

## Voraussetzungen


## Anwendung im Trading

- Um bei negativem Gamma eher zu kaufen, kann er Bid und Offer gemeinsam anheben, von 63,00 bis 65,00 auf 63,50 bis 65,50, wenn der theoretische Wert 64,00 ist.
- Nach der tauben Fed-Mitteilung trifft der Beispiel-Trader Bids und schließt damit die langen Dollar-Positionen.

## Regeln und Kriterien

- Bei einer Höchstweite von 2,00 folgt aus einem Offer von 47,00 ein Bid von mindestens 45,00, und aus einem Bid von 63,00 ein Offer von höchstens 65,00.
- Der Market Maker darf enger quotieren, zum Beispiel 45,75 bis 46,25.
- Er muss zum quotierten Bid die Mindestzahl Kontrakte kaufen. Ist das Minimum 100, muss er mindestens 100 kaufen und darf mehr anbieten.
- Die quotierte Größe darf unbalanciert sein, etwa 500 Kontrakte zum Bid und 200 zum Offer bei 63,50 bis 64,50.
- Ist der Kunde bereit, zum Bid des Market Makers zu verkaufen, und quotieren zwei weitere dieselbe Seite, kann dem Market Maker 50 Prozent der Order zustehen und den beiden anderen je 25 Prozent.

## Risiken und Grenzen

- Ein fehlerhaft angezeigter Bid von 110 Dollar um 11:02 kann eine Short-Market-Sell-Order auslösen, die bei 100 Dollar gefüllt wird, weil tatsächlich kein Bid bei 110 Dollar stand.
- Der ursprüngliche Best Bid kann storniert werden, sobald der liegende Händler erkennt, dass er frontgerannt wurde; dann bleibt zum Glattstellen nur ein niedrigerer Bid.
- Eine Falle besteht darin, dass der ursprüngliche Bid eigentlich verkaufen wollte und den Bid storniert, sobald zum Bid plus einem Tick gekauft wurde.
- Wird die große Buy-Limit-Order beim Flipping wirklich gefüllt, kann der Verkauf mit Verlust nötig werden.
- Eine Transaktion am Bid ist negativer Orderflow.
- Ein fehlerhafter Bid von 110 Dollar um 11:02 Uhr kann eine Short-Market-Sell-Order auslösen, die bei 100 Dollar gefüllt wird, weil tatsächlich kein Bid bei 110 Dollar vorhanden war.
- Im Paarbeispiel hat X einen wahren Bid von 100 Dollar. Zusammen mit einem wahren Ask von Y bei 105 Dollar ist der Spread von 5 Dollar zu klein, um eine Market Order zum Kauf von X und Verkauf von Y auszulösen.

## Beispiele

- Im Paarbeispiel hat X einen wahren Bid von 100 Dollar, während Y einen wahren Ask von 105 Dollar hat.
- Im Beispiel mit 400 Prozent wurden im BID viermal so viele Kontrakte gehandelt wie im diagonal gegenüberliegenden ASK-Niveau.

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
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-001-p001-p020|S. 1–20]]
- The New Trading For a Living.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-003-p039-p058|S. 39–58]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 187–206 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-015-p187-p206|S. 187–206]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 96–115 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-006-p096-p115|S. 96–115]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 21–40 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-002-p021-p040|S. 21–40]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 134–153 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-008-p134-p153|S. 134–153]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 172–191 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-010-p172-p191|S. 172–191]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 248–267 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-014-p248-p267|S. 248–267]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
