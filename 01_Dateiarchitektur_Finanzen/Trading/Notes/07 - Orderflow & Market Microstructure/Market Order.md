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

# Market Order


## Kurzdefinition

- Kauf aus dem Orderbuch heißt Kauf zum Ask-Preis und ist gleichbedeutend mit einer Market Order zum Kauf.
- Orderflow ist bei Lyons (2001) vorzeichenbehaftetes Transaktionsvolumen: plus 100 beim Kauf von 100 Einheiten, minus 100 beim Verkauf von 100 Einheiten.
- Eine Market Order ist eine Order, die sofort zum aktuellen Marktpreis auszuführen ist.
- Eine Market-on-Close-Order ist zum Marktpreis am Ende des Handelstags auszuführen.
- Eine Market-if-Touched-Order ist eine Kontingenzorder, die zur Market Order wird, wenn der Kontrakt zu oder jenseits eines bestimmten Preises handelt.
- Eine Stop-Order, auch Stop-Loss-Order, ist eine Kontingenzorder, die zur Market Order wird, wenn der Kontrakt zu einem bestimmten Preis handelt.
- Eine Immediate-or-Cancel-Order wird automatisch gestrichen, wenn sie nicht sofort ausgeführt werden kann, und muss nicht vollständig gefüllt werden. Eine Fill-or-Kill-Order wird gestrichen, wenn sie nicht sofort und vollständig ausgeführt werden kann. Eine All-or-None-Order muss ganz oder gar nicht gefüllt werden.
- Eine Market Order ist eine aggressive, sofortige Order, die ausgeführt wird, sobald der beste Kauf- und Verkaufspreis verfügbar ist.

## Kernaussagen

- Empirische Forschung zeigt, dass Orderflow Preisbewegungen gut vorhersagt.
- Orderflow sagt die kurzfristige Preisbewegung in derselben Richtung voraus.
- Lernt ein großer Hedgefonds eine wichtige Nachricht, senden seine Algorithmen in Sekundenbruchteilen große Market Orders desselben Vorzeichens.
- Die Dringlichkeit dieser Market Orders zeigt, dass die Information neu und nicht weit bekannt ist.
- Market Maker schließen daraus auf informierte Händler und passen Bid und Ask sofort an.
- Ein Optionsspread wird am häufigsten als Market Order eingereicht, also zur Ausführung zum aktuellen Marktpreis des Spreads, oder als Limit Order nur zu einem bestimmten Preis.
- Eine Market Order auf einen Spread zielt auf den als ein Bid und ein Offer quotierten Spreadmarkt. Im Straddle-Beispiel ist das 6,25 zu 6,75.
- Weitere oft verwendete Kontingenzorders sind All or none, Fill or kill, Immediate or cancel, Market if touched, Market on close, Not held, One cancels the other, Stop-Limit-Order und Stop-Loss-Order.
- Die einfachste Order an den Broker, ein Wertpapier zum besten verfügbaren Preis zu kaufen oder zu verkaufen, ist eine Market Order.
- Im Freiverkehr prüft der Broker die Händlerquoten und führt zum besten verfügbaren Preis aus. An der Börse ermittelt er typischerweise den besten verfügbaren Preis und führt die Order aus.
- Eine Stop Order nennt einen Preis über oder unter dem aktuellen Markt; erreicht der Markt diesen Preis, soll eine Kauf-Market-Order beziehungsweise eine Verkaufs-Market-Order ausgelöst werden.
- Eine Market Order garantiert die Ausführung, aber nicht den Preis; sie wird oft schlechter gefüllt als zu dem Kurs, der beim Absenden auf dem Bildschirm stand.
- Die Slippage von Market Orders steigt mit der Volatilität und schießt in die Höhe, wenn der Markt zu laufen beginnt.
- Eine Market Order kauft zum Ask und verkauft zum Bid, also auf der schlechten Seite des Spreads.
- Viele professionelle Trader leben gut davon, Market Orders zu füllen.
- Eine Market-Order ist aggressiv und wird zum besten verfügbaren Kauf- und Verkaufspreis, Best BID/ASK, ausgeführt; die sofortige Ausführung garantiert den Einstieg, aber nicht den konkreten Preis, weil die Notierung ständig wechselt und der Spread angewendet wird.
- Nur Market-Orders und Orders, deren Kreuzung zur Market-Order wird, können den Preis bewegen; sie initiieren die Transaktionen und sind der Motor des Marktes.
- Nach oben wirken Buy-to-Market-Orders und Stop-Losses auf Shorts, die zu Buy-to-Market werden; nach unten wirken Market-Sells und Stop-Losses von Longs.
- Eine Buy-Market-Order liegt zum aktuellen Preis und dient dem Kauf-Einstieg oder dem Schließen einer Verkaufsposition, mit Gewinn oder mit Verlust.
- Eine Sell-Market-Order ist aggressiv zum aktuellen Preis und dient dem Verkaufs-Einstieg oder dem Schließen einer Kaufposition, mit Gewinn oder mit Verlust.
- Eine Buy-Market-Order sucht im Buch die erste Sell-Limit in der ASK; eine Sell-Market-Order sucht im BID die wartenden Buy-Limits.
- Unabhängig vom Ordertyp, mit dem jemand einsteigt, kreuzt am Ende immer eine aggressive Order eine passive, und die Spalte richtet sich nach der initiierenden Order.
- Buy-Market mit Sell-Limit erscheint in der ASK, Sell-Market mit Buy-Limit im BID, aber die Absicht bleibt unbekannt.
- Das manuelle Schließen eines Shorts per Buy-Market erscheint in der ASK, das manuelle Schließen eines Longs per Sell-Market im BID.
- Market-To-Limit führt eine Market-Order aus und legt für den nicht vollständig ausgeführten Rest eine Limit-Order zum selben Preis.
- Diese Quelle beschreibt Market-If-Touched mit derselben Anweisung: eine Market-Order, die bei unvollständiger Ausführung den Rest als Limit-Order zum selben Preis legt.
- Bei Immediate-Or-Cancel bleibt ein Teilfüll bestehen, und nur der ungefüllt gebliebene Rest wird gestrichen.
- Fill-Or-Kill erlaubt keine Teilausführung: Wird der Preis erreicht, geht die Order mit vollem Volumen in den Markt oder sie wird gestrichen.
- Market-Orders sind im Orderbuch nirgends sichtbar, weil sie aus einer Initiative entstehen und sofort ausgeführt werden.
- Stop-Orders werden zu Market-Orders, wenn sie gefüllt werden.
- Eine Market Order, um einen Preis noch zu fangen, ist gewöhnlich Fear of Missing Out. Dem Trade wird nicht hinterhergerannt.

## Funktionsweise

- Für Aktien und Futures lässt sich aus jedem Tick bestimmen, ob die Transaktion am Bid, also mit negativem Orderflow, oder am Ask, also mit positivem Orderflow, stattfand.
- Im Devisenmarkt melden die meisten Dealer keine Transaktionspreise; für diese Strategie kann auf Währungsfutures ausgewichen werden.
- Aus dem Orderflow je Transaktion werden der kumulative oder der durchschnittliche Orderflow über ein Look-back berechnet, um die Preisrichtung vorherzusagen.
- Eine Stop-Order ist die Anweisung, zum Markt zu kaufen oder zu verkaufen, sobald der Stop-Preis erreicht ist.
- Verkauf von 100 XYZ zu 47 7/8 Stop bedeutet: Berührt der Kurs 47 7/8, verkauft der Broker diese 100 Stück zum Markt. Kauf von 100 XYZ zu 52 1/8 Stop bedeutet: Steigt der Kurs auf 52 1/8, deckt er zum besten danach erreichbaren Preis ein.
- Ein neuer Short unter dem Markt wird nicht als Stop auf dem Parkett gelegt. Der Broker verkauft zum Markt leer, sobald das Tape den genannten Kurs berührt. So wird die Vorschrift der Stock Exchange erfüllt, die einen Floor-Stop zum Eröffnen eines Shorts unter dem Markt nicht zulässt.
- Steht der Stop eines Long bei 58 und ist beim ersten Umsatz zu 58 das beste Gebot 57 3/4, muss das Round Lot zu 57 3/4 verkauft werden, wenn der Bieter nicht 57 7/8 zahlt.
- Mit Eingang der Order haftet der Broker persönlich für die Ausführung. Führt er sie nicht aus, ersetzt er den dadurch entstandenen Verlust.
- Sie garantiert die Ausführung, nicht den konkreten Preis, wegen der ständigen Preisänderung und des Spreads.
- Einmal gesendet, lässt sie sich nicht mehr stornieren, weil sie automatisch ausgeführt wird.
- Sie heißt Sweep, weil sie die verfügbare Liquidität verbraucht und nötigenfalls in Blöcken auf verschiedenen Preisniveaus gefüllt wird, bis sie vollständig ist; das kann höhere Transaktionskosten erzeugen.
- Buy Market dient dem Einstieg zum Kauf und dem Schließen einer Verkaufsposition, mit Gewinn oder Verlust.
- Sell Market dient dem Einstieg zum Verkauf und dem Schließen einer Kaufposition, mit Gewinn oder Verlust.
- Verkäufer können das BID mit Market-Orders angreifen, statt nur Gebote auf dem ASK zu platzieren.
- Initiative besteht aus großen Trades, die mit Market-Orders in der Spalte der gewünschten Einstiegsrichtung ausgeführt werden.
- Die BID-Spur großer Trades ist objektiv die Ausführung aggressiver Sell-Market-Orders. Im Kontext wird gelesen, dass Herkunft und Absicht der direktionale Markteinstieg mit Verkaufsdruck sind.
- Kaufinitiative ist die Aggression mit Market-Orders in der ASK-Spalte.
- Eine Market Order kauft zum gerade geltenden Tokenpreis, egal welcher es ist, und garantiert die Ausführung, weil sie den Preis in diesem Moment akzeptiert.
- Im Spot-Handel wird zum aktuellen Marktkurs, dem Spotpreis, gekauft und verkauft; die Order wird gewöhnlich sofort erfüllt.
- Eine Long-Market-Order lässt die zentrale Börse den Token für das Konto kaufen; nach Ausführung einer Order über ein BTC besitzt das Konto ein BTC.
- Beim Short zum Marktpreis kauft die Börse den Token und verkauft ihn sofort zum Kaufpreis; beim Schließen kauft sie zum neuen Preis zurück, und der Händler erhält die Differenz.
- Eine Stop-Market-Order gibt es nur im Futures-Markt: erreicht der Kurs den Stop, wird statt einer Limit-Order eine Market Order gelegt, und der Verkauf läuft ab dem Stop zum Marktpreis, bis die ganze Position verkauft ist.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Elder setzt Market Orders fast nur beim Platzieren von Stops; wird das Stop-Niveau getroffen, wird daraus eine Market Order.
- Läuft ein Trade aus dem Ruder, ist Sparen fehl am Platz: langsam hinein, schnell heraus.
- In fast allen Fällen ist die Order zum Markt richtig, die Stop-Order ausgenommen.
- Wer den Markt nicht ununterbrochen sieht, beauftragt den Order-Clerk, die Position zum Markt zu schließen, sobald ein bestimmter Preis auf dem Ticker erscheint. Man kann mehr oder weniger als diesen Preis bekommen und erleidet so keinen großen Verlust, wenn man falsch liegt.
- Bei einer Aktie, die nach der Vorbereitung bei 85 1/2 plötzlich sehr lebhaft wird, würde ein Limit bei 85 1/2 oder einem anderen begrenzten Preis den Trade verpassen können, weil die Stücke erst bei 85 3/4 oder 86 zu haben sind.
- Wird am Abend eine bärische Lage oder der Rand eines scharfen Rückgangs gesehen, geht der Leerverkauf bei der Eröffnung zum Markt hinaus. Eine limitierte Order wird in diesem Fall nicht verwendet.
- Wenn Hoffnung oder Furcht das Urteil verziehen, werden alle Positionen zum Marktpreis geschlossen, unabhängig davon, ob Gewinn oder Verlust darin steht.
- In fast allen Fällen, die Stop-Orders ausgenommen, ist die Order zum Markt der limitierten Order vorzuziehen, weil der Versuch, einen Bruchteil zu sparen, die ganze Bewegung verpassen kann.
- Market Orders des Autors gelten einem laufenden Trend, den er fangen will. Handeln aus dem Augenblick wird nicht empfohlen.
- Auszurechnen ist, wie viel Market Orders statt Limit Orders verloren oder gewonnen haben. Alternativ werden nur Limit Orders genutzt.

## Risiken und Grenzen

- Ein fehlerhafter Bid von 110 Dollar kann eine Short-Market-Sell-Order auslösen, die bei 100 Dollar gefüllt wird, weil kein Bid bei 110 Dollar vorhanden war.
- Ein wahrer Spread von 5 Dollar zwischen Ask 105 Dollar und Bid 100 Dollar kann zu klein sein, um eine Market Order zum Kauf von X und Verkauf von Y auszulösen; ein auf 6 Dollar verfälschter Spread, 20 Prozent darüber, kann sie auslösen.
- Eine Market-on-Open- oder Market-on-Close-Order muss nicht zum historischen Eröffnungs- oder Schlusskurs der Datenreihe gefüllt worden sein.
- Der historische Preis kann der Kurs der Primärbörse sein, zum Beispiel der New York Stock Exchange, oder ein Composite einschließlich aller Regionalbörsen. Je nach Routing weicht die Füllung von dem gezeigten Eröffnungs- oder Schlusskurs ab.
- Diese Abweichungen bei Eröffnung und Schluss wirken gewöhnlich schwächer auf die Backtest-Performance als Fehler in Hoch und Tief, weil Letztere die Backtest-Renditen fast immer aufblähen.
- Slippage entsteht vor allem bei großer Volatilität und bei großen Market Orders, wenn der Preis mehrere Niveaus durchlaufen muss, um Liquidität zu finden.
- Shorten ist riskanter, weil ein gegenläufiger Trade das Collateral kosten kann.
- Eine Market Order kann zu einem anderen Preis gefüllt werden als dem angefragten, wenn am Preis zu wenig Limit-Orders liegen, der Spread dazwischensteht, der Preis schnell wegläuft oder zwischen Absenden und Ausführung Zeit vergeht.

## Beispiele

- Short von 1 BTC bei 42.000 Dollar und Schluss bei 40.000 Dollar: ein BTC wird bei 42.000 gekauft und sofort verkauft, bei 40.000 wird ein BTC zurückgekauft und die Schuld von einem BTC getilgt.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 53–72 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-005-p053-p072|S. 53–72]]
- The New Trading For a Living.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-001-p001-p020|S. 1–20]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-019-p343-p362|S. 343–362]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-020-p362-p381|S. 362–381]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-021-p381-p400|S. 381–400]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 134–153 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-008-p134-p153|S. 134–153]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 248–267 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-014-p248-p267|S. 248–267]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 229–248 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-013-p229-p248|S. 229–248]]

## Verwandte Themen
