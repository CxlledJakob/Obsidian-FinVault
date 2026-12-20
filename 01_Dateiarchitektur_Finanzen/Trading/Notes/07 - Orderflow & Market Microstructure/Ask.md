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

# Ask


## Kurzdefinition

- Das Ask, im Text auch Offer, ist ein Quote, zu dem ein Wertpapier auf einem Preisniveau zum Verkauf gestellt wird.
- Die ASK-Spalte des Orderbuchs ist der Ort, an dem Verkäufer ihre schwebenden Verkaufsorders, die Offers, platzieren und an dem Käufer die Gegenpartei für ihre Käufe finden.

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
- Wer Calls verkauft oder Puts kauft, ist short im Markt und hedgt durch Kauf des Underlyings. In das Preismodell gehört dann ein Preis nahe am Ask, weil das der Preis ist, zu dem das Underlying voraussichtlich gekauft werden kann.
- Im Beispiel steht der letzte Handel bei 75,25 und der Bid-Ask-Spread bei 75,20 bis 75,40. Der Ask ist 75,40. Eine weitere mögliche Modelleingabe ist die Mitte 75,30.
- In einem sehr liquiden Markt mit engem Spread und vielen Kontrakten auf jedem Preis kann ein Händler, der schnell entscheiden muss, einen Preis nahe der Mitte verwenden.
- In einem illiquiden Markt mit sehr weitem Spread und nur wenigen Kontrakten je Preis ist selbst eine kleine Kauforder zum quotierten Ask schwer ausführbar, besonders wenn sich die Preise schnell ändern.
- Damit ein 105-Call im Modell 3,60 statt 2,94 wert ist, müsste die Aktie von 98,50 auf 100,16 steigen. Das liegt bei einem aktiv gehandelten Underlying fast sicher außerhalb des Ask.
- Ein Quote für einen Spread besteht typischerweise aus einem Bid und einem Offer, unabhängig davon, wie komplex der Spread ist.
- Im Beispiel der Kontrakte A 128/131, B 47/49 und C 68/70 ist der Ask des Spreads aus Kauf von A und Verkauf von B und C gleich 131 minus 47 minus 68, also 16.
- Ein Market Maker im Spread stellt oft einen für den Händler günstigeren Ask als die Summe der Einzelmärkte, im Beispiel 14 statt 16, weil die gleichzeitige Ausführung aller Kontrakte für ihn weniger Risiko bedeutet.
- Ein Market Maker quotet einen Straddle im Beispiel mit 6,25 zu 6,75. Wer den Straddle kaufen will, zahlt den Ask von 6,75.
- Ob für den Call 3,75 und für den Put 3,00 gezahlt wird oder 2,00 und 4,75, ist Käufer und Market Maker gleich, solange Call und Put zusammen den Ask von 6,75 ergeben.
- Spreads werden mit einem einzigen Offer für den ganzen Spread quotiert, unabhängig von der Komplexität. Der Market Maker bemüht sich um diesen einen Ask zusammen mit einem Bid.
- Gekauft wird zum Offer und verkauft zum Bid. Im Beispiel mit drei Monaten, 4,00 Prozent Zins und 0,25 Dividende liegen die Offers bei Aktie 51,50, 50-Call 4,20 und 50-Put 2,40. Der outright gekaufte 50-Straddle kostet 4,20 + 2,40 = 6,60.
- Der synthetische Call aus Put zum Offer 2,40 und Aktie zum Offer 51,50 kostet 4,15 und unterbietet das Call-Offer 4,20. Der so gekaufte Straddle kostet 4,15 + 2,40 = 6,55, also 0,05 weniger als der outright-Straddle.
- Der 45/50/55-Call-Butterfly kauft den 45-Call zum Offer 7,55 und den 55-Call zum Offer 2,00 und verkauft zwei 50-Calls zum Bid. Der Debit ist 1,35. Der Put-Butterfly kostet 1,30 und ist damit etwas günstiger.
- Der Iron Butterfly kauft den 45-Put zum Offer 0,75 und den 55-Call zum Offer 2,00. Zusammen mit dem Verkauf von 50-Put und 50-Call zum Bid ergibt das eine Gutschrift von 3,70. Call-Butterfly, Put-Butterfly und Iron Butterfly müssen sich zum Barwert des Strike-Abstands addieren, 5,00 / (1 + 0,04 × 3/12) = 4,95. Die zum Put-Butterfly von 1,30 äquivalente Iron-Gutschrift ist 4,95 − 1,30 = 3,65, der Verkauf zu 3,70 ist also 0,05 besser.
- Die Reverse Conversion kauft den Call zum Offer 4,20, verkauft den Put zum Bid 2,35 und die Aktie zum Bid 51,45. Die Näherung ergibt 4,20 − 2,35 = 1,85 auf der Optionsseite und 51,45 − 50 + 50 × 0,04 × 3/12 − 0,25 = 1,70 auf der Aktienseite. Synthetisch wird die Aktie bei 1,85 gekauft und bei 1,70 verkauft.
- Ein Ask-Preis ist der Betrag, den ein Verkäufer für das Wertpapier verlangt.
- Im Freiverkehr kann die letzte Transaktion unbekannt sein; der Broker beschafft dann nur Bid- und Ask-Preise.
- Bei der alten Notierung „10 1/2 bid, 10 5/8 asked“ verlangten die Verkäufer 10,625 Dollar je Aktie.
- Heute wird in Pennies gehandelt, zum Beispiel 10,50 Dollar Bid und 10,51 Dollar Asked.
- Eine Market Order kauft zum Ask, also auf der hohen Seite des Bid-Ask-Spreads, und viele professionelle Trader leben gut davon, solche Orders zu füllen.
- Der Ask ist das, was ein Verkäufer für seine Ware verlangt; Käufer wollen so wenig wie möglich zahlen und können warten, bis die Preise fallen, oder das Verlangte zahlen.
- Ein Trade entsteht, wenn ein eifriger Bulle die Bedingungen des Verkäufers akzeptiert und aufzahlt.
- Die Menge der noch unentschiedenen Trader setzt den Käufer unter Druck: denkt er zu lange, kann ein anderer ihm zuvorkommen, deshalb ist er eher bereit, den Ask zu akzeptieren.
- Im Renko des Dezember-2011-Australischen Dollars verkauften die Verkäufer zum Ask und nicht zum Bid; sie verkauften an Käufer, die höher zahlten, um weitere Kontrakte zu besitzen.
- Dieses Verkaufen zum Ask ist derselbe Grad von Distribution, den Wyckoff auf seinen Tape-Reading-Charts beobachtete.
- Der Kaufaufwand von 1270 Kontrakten in 21 Minuten hob den Preis nicht; auf dem nächsten Abwärts-Brick wurden 1979 Kontrakte in einem 22-Minuten-Kampf gehandelt.
- Das Ask ist die Forderung des Verkäufers: Er bietet eine bestimmte Menge zu einem bestimmten Preis an.
- Market Maker quotieren fortlaufend Verkaufspreise neben den Kaufpreisen und verdienen gewöhnlich an der Differenz zwischen Bid und Ask.
- Der niedrigste Preis in der ASK-Spalte heißt Best ASK und ist der beste Preis, zu dem das Asset gekauft werden kann.
- Am Markt werden zwei Preise gezeigt, Kaufpreis und Verkaufspreis, nicht ein einzelner Preis.
- Die ASK-Spalte ist der Teil des Orderbuchs, in dem Verkäufer ihre schwebenden Verkaufsorders platzieren und Käufer die Gegenpartei für ihre Käufe finden.
- Aggressive Käufer mit Eile greifen den Best ASK an, wo die Limit-Orders liegen.
- Verkäufer erzeugen Angebot, indem sie ihre Orders in der ASK liegen lassen.
- Zieht sich das Angebot zurück, liegen weniger Kontrakte in der ASK, und der Preis kann mit sehr wenig Kaufkraft steigen.
- Die bullische Wende endet mit Kaufinitiative und Aggression im ASK.
- Es gibt nicht einen einzigen Preis, sondern Kauf- und Verkaufspreis; die Differenz von BID und ASK ist der Spread.
- In den Spalten BID und ASK wird nur die Aggressivität abgebildet, nicht die Absicht.
- Buy-Market kreuzt Sell-Limit und erscheint in der ASK, weil der aggressive Kauf initiiert hat.
- Eine Kreuzung in der ASK ist immer Buy-Market mit Sell-Limit, aber Herkunft und Absicht bleiben unbekannt.
- Der Glaube, alles in der ASK habe den Ursprung einer Kaufinitiative, ist die Hauptfehlerquelle der Orderflow-Analyse.
- Das manuelle Schließen eines Shorts per Buy-Market und der Buy-Stop als Stop-Loss dieses Shorts erscheinen in der ASK.
- Der Take-Profit eines Longs ist eine Sell-Limit-Order und erscheint ebenfalls in der ASK.
- Die ASK-Spalte enthält die wartenden Verkaufsorders; Market-Orders sind dort nirgends sichtbar, weil sie sofort ausgeführt werden.
- Eine Kreuzung im Ask ist immer ein Buy Market gegen ein Sell Limit.
- Die Hauptfehlerquelle der Orderflow-Analyse ist die Annahme, alles im Ask habe eine Kaufinitiative und alles im Bid eine Verkaufsinitiative.
- Programme auf Basis der Orderkreuzung zeigen stets Aggressivität und können die Absicht hinter der Ausführung nicht unterscheiden.
- Ein Stop Loss eines Buy Market, gekreuzt mit einem Take Profit eines Sell Limit, erscheint im Ask, obwohl beide Händler aus dem Markt sind und kein neuer Kaufdruck entsteht.
- Objektiv ist nur die Kreuzung aus Buy Market und Sell Limit. Eine bestimmte Herkunft kategorisch zu behaupten, ist kein solides Vorgehen.
- An der Spitze einer bullischen Footprint-Entwicklung liegt eine Imbalance zugunsten des Ask, im Text als grüner Boden bezeichnet, mit sofort anschließender Abwärtsdrehung.
- Die Lesarten dieser Ask-Imbalance sind gefangene Käufer, Stop-Loss-Ausführungen von Longs, Gewinnmitnahmen von Longs und passiver Verkäufereinstieg über Sell Limits; am wahrscheinlichsten ist etwas von allem.
- Wer eine bärische Bewegung sucht oder bereits short ist, liest große Ask-Orders leicht als gefangene Käufer, weil das die bärische These stützt.
- Auch Orders aus Hedging, Spekulation und Arbitrage erscheinen im Ask, und nicht alle haben eine direktionale Absicht.
- Order Flow bleibt ein hochgradig subjektives Werkzeug, besonders ohne genaues Verständnis der Orderkreuzung, und ist dem Wyckoff-Kontext unterzuordnen, weil solche Imbalances überall im Chart auftreten und allein keinen Vorteil bieten.
- Das niedrigste Ask ist die erste rote Verkaufsorder im Orderbuch, also die Verkaufsseite, die dem letzten Preis am nächsten liegt.

## Funktionsweise

- Ob eine Aktientransaktion näher am damaligen Best Bid oder am Best Offer stattfand, ergibt summiert über die Zeit ein Maß dafür, wie dringlich Käufer oder Verkäufer akkumulieren oder verteilen.
- Teilnehmer haben zwei Preise, das BID und das ASK. Einen einzelnen Preis, an dem alle gleichzeitig handeln, gibt es nicht.
- Käufer greifen das ASK aktiv an. Verkäufer können ihre Gebote auf dem ASK platzieren.
- Aggressive Käufe kreuzen mit Limit-Verkäufen, und diese Interaktion erscheint in der ASK-Spalte.
- Stärke oder Schwäche auf einem Preisniveau wird diagonal nach oben verglichen: ein BID-Niveau gegen ein höheres Niveau in der ASK-Spalte.

## Voraussetzungen


## Anwendung im Trading

- Wer nur den Spread verdienen will, kauft zum Bid und verkauft zum Offer, ohne theoretischen Wert. Solch ein Händler heißt mitunter Scalper. Das ist im Open Outcry üblich.
- Liegt der theoretische Wert bei 64,00, kann die normale Quote 63,00 bis 65,00 sein. Will er bei negativem Gamma lieber kaufen, hebt er beide Seiten auf 63,50 bis 65,50. Wird 65,50 trotzdem genommen, verkauft er wenigstens teurer.

## Regeln und Kriterien

- Beim Ticking wird die Kauforder auf den Best Bid plus einen Tick gelegt und nach der Füllung eine Verkaufsorder auf den Best Ask minus einen Tick.
- Ticking verlangt einen ursprünglichen Spread von mehr als zwei Ticks und ist nur profitabel, wenn die Round-Trip-Kommission pro Aktie kleiner ist als der Bid-Ask-Spread minus zwei Ticks.
- Scheitert die Verkaufsorder, wird zum ursprünglichen Best Bid verkauft, mit dem Verlust der Kommission plus einem Tick.
- Nach einem Uptick kann am Best Ask verkauft werden, wenn der Bid-Ask-Spread größer ist als die Round-Trip-Kommission pro Aktie.
- Beim Flipping wird zusammen mit einer großen Buy-Limit-Order am Best Bid eine kleine Sell-Limit-Order am Best Ask gelegt.
- Ein Market Maker quotiert ständig einen Preis, zu dem er kauft, und einen Preis, zu dem er verkauft.
- Darf der Bid-Ask-Spread höchstens 2,00 weit sein, folgt aus einem Bid von 63,00 ein Offer von höchstens 65,00, und aus einem Offer von 47,00 ein Bid von mindestens 45,00.
- Enger ist erlaubt, etwa 63,50 bis 64,50 oder 45,75 bis 46,25. Weiter als die Börsenregel ist nicht erlaubt.
- Die Weitenregel gilt meist nur für die Mindestgröße. Bei einer Order von 1.000 Kontrakten darf er wegen des höheren Risikos weiter stellen, zum Beispiel 62,00 bis 66,00.
- Der Kunde zeigt bei einer großen Order gewöhnlich an, dass er eine Quote für Größe will.
- Große Trades in der ASK-Spalte auf oder nahe der Handelszone, ideal oben in den Kerzen, zeigen eine mögliche Kauf-Übernahme, weil begrenzte Verkäufe großer Händler auf hohem Preisniveau liegen.
- Kaufinitiative und bullische Kontrolle werden an Imbalances in der ASK-Spalte gelesen. Bei der Kaufinitiative sollen die Imbalances im unteren Teil der Kerze und der Schluss zugunsten der Imbalance liegen.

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
