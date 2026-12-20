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

# Orderbuch


## Kurzdefinition

- Das Orderbuch ist hier das Double-Auction-Buch, in dem Kaufquotes auf Bid-Niveaus und Verkaufsquotes auf Offer-Niveaus stehen.
- Das Orderbuch ist die nach Zielpreis sortierte Liste der Kauf- und Verkaufsorders eines Assets.

## Kernaussagen

- Offer-Preise übersteigen die Bid-Preise, weil es sonst sofort zu einem Match käme.
- Ein Trade entsteht, wenn ein Käufer ein Offer oder ein Verkäufer ein Bid matcht, und nur eine Seite initiiert ihn.
- Mikrostrukturdaten umfassen Stornierungen, das Double-Auction-Buch, Warteschlangen, Teilausführungen, die Aggressorseite sowie Korrekturen und Ersetzungen.
- Die Hauptquelle sind FIX-Nachrichten, die von den Börsen gekauft werden können.
- Der Detaillierungsgrad der FIX-Nachrichten zeigt, wie Marktteilnehmer ihre Absichten verbergen und offenlegen.
- Datensätze enthalten Bid-Ask-Preise auf mehreren Buchebenen.
- Im Markt für Corporate Bonds gibt es kein zentrales Orderbuch, und die Trades laufen über Bids Wanted in Competition.
- Die meisten High-Frequency-Momentum-Strategien ziehen Information aus dem Orderbuch: Ist die Bid-Size viel größer als die Ask-Size, wird ein Tick nach oben erwartet, und umgekehrt.
- Ein Ungleichgewicht des gesamten Buchs, nicht nur des NBBO, erzeugt Preisänderungen, gezeigt von Hellström und Simonsen (2006) für eine Aktie in Stockholm.
- Käufe aus dem Buch zum Ask erzeugen positiven Orderflow, Verkäufe negativen.
- Private Feeds wie ITCH von Nasdaq, der EDGX Book Feed von Direct Edge und PITCH von BATS liefern die Lebensgeschichte einer Order einschließlich Änderungen und Teilausführungen und helfen, Flipper zu erkennen.
- Viele traditionelle Market Maker zeigen keine großen Größen mehr: bei AAPL oft nur wenige hundert Aktien im NBBO, bei SPY an ARCA oft weniger als 10.000.
- Nach Füllung der kleinen Orders wird zu denselben Preisen neu quotiert.
- Große institutionelle Orders werden in winzige Child Orders zerlegt, über verschiedene Plätze gestreut und über den Tag ausgeführt.
- Viele Stop-Orders liegen auf oder nahe Unterstützung und Widerstand, auch auf runden Zahlen nahe dem aktuellen Preis, und ihr Auslösen treibt den Preis weiter in Bruchrichtung.
- High-Frequency-Händler können nahe der Unterstützung große Verkaufsorders ins Buch legen, um den nächsten Tick zu drücken und diese Sell-Stops auszulösen.
- Was zu einem Zeitpunkt im Orderbuch steht, ist unwahrscheinlich die gesamte handelbare Stückzahl. Sichtbar sind nur ruhende Limitorders.
- Merrill Lynch, 9:13 CST am 24. August 2007: 1.000 Stück kaufen erschiene als Schnitt 75,475 aus 200 zu 75,44, 500 zu 75,45 und 300 zu 75,54. Oft ist die Ausführung besser.
- Wird die Order in kleinere Blöcke geteilt und getrennt ausgeführt, kann das eigene Kaufen neue Verkaufsorders in den Markt ziehen. Theoretisch soll ein Specialist das tun.
- Iceberg-Orders und andere Algorithmen zeigen nicht die ganze Größe. Eine Iceberg-Order auf 1.000 Merrill Lynch kann die 700 bis 75,44 nehmen und danach wiederholt 100 zu 75,44 bieten. Zu jedem Zeitpunkt ist nur die Spitze im Buch.
- Dark Liquidity, ursprünglich das interne Kreuzen großer Institute und inzwischen jeder nicht direkt sichtbare Handel, fehlt im Buch ebenfalls. Die eigene Interaktion verändert das Buch, analog zur Heisenbergschen Unschärfe.
- Die kumulierte Größe im Buch gegen den Abstand vom Preis ist etwa V-förmig, Abbildung 6.9 zur Tiefe von Merrill Lynch.
- OTC ist ein elektronischer Markt, in dem Finanzwerte zwischen zwei Parteien ohne Kontrolle und Aufsicht einer Regulierungsstelle gehandelt werden, anders als an Börsen und Terminmärkten.
- Im zentralisierten Markt gibt es ein einziges Orderbuch, das alle Teilnehmer verknüpft; im nicht zentralisierten Markt gibt es mehrere Orderbücher, eines je Market Maker.
- In den nicht zentralisierten Büchern ist von der Tiefe nur der BID- und der ASK-Preis sichtbar.
- Die amerikanische Aktienliquidität verteilt sich auf etwa 88 Quellen, und fast 40 Prozent des Handels finden in nicht zentralisierten Märkten statt.
- Wegen der Natur nicht zentralisierter Märkte kann es für dasselbe Asset verschiedene Preise geben: Jeder Market Maker bietet für EUR/USD einen anderen Preis und ein anderes Volumen.
- In der BID-Spalte legen Käufer Limit-Kauforders, und Verkäufer matchen dort; das höchste Niveau ist der Best BID, der beste Preis zum Verkaufen.
- In der ASK-Spalte legen Verkäufer schwebende Verkaufsorders, und Käufer finden dort die Gegenpartei; das niedrigste Niveau ist der Best ASK, der beste Preis zum Kaufen.
- Der Ausführungsmechanismus bestimmt den Preis; die Differenz von BID und ASK ist der Spread, und ein niedrigerer Spread bedeutet ein liquideres Asset.
- Angebot und Nachfrage sind die noch nicht ausgeführten Limit-Orders in diesen beiden Spalten.
- Es gibt nicht einen einzigen Preis, sondern den Kaufpreis und den Verkaufspreis.
- Das Orderbuch, auch Depth of Market, zeigt alle wartenden Orders in BID und ASK; das BID sind wartende Käufe, das ASK wartende Verkäufe.
- Die Software hat nur Level II, und die meisten Märkte zeigen nur zehn Liquiditätsebenen über und unter dem aktuellen Preis; dahinter sieht vor allem Level III.
- Sichtbare Liquidität ist nie die tatsächliche, sie kommt nur aus Limit-Orders; Market-Orders und Stop-Orders stehen nicht im Buch.
- Erweiterte Anweisungen fehlen ebenfalls, sodass nur ein nicht sehr hoher Prozentsatz aller wartenden Orders analysiert wird.
- Wartende Orders können vor der Ausführung jederzeit gelöscht werden, und daraus entstanden algorithmische Manipulationen.
- Spoofing legt riesige Limit-Orders ohne Ausführungsabsicht als scheinbar unüberwindliche Barriere und löscht sie, kurz bevor der Preis sie erreicht, damit der Preis auf die Gegenseite läuft.
- Limit-Orders bewegen den Markt nicht direkt, können ihn beim Spoofing aber indirekt beeinflussen; das Beispiel springt von etwa 50 Kontrakten je Niveau auf 500.
- Iceberg-Orders zerlegen eine große Limit-Order, verbergen die Größe eines einzelnen großen Händlers und legen den sichtbaren Teil nach der Füllung schnell nach.
- Gegenüber dem Tape hat das Buch den Nachteil, dass es noch nicht ausgeführte Orders zeigt und deshalb manipulierbar ist, während das Tape die Vergangenheit darstellt.

## Funktionsweise

- Ein tickbasiertes Backtest kann theoretisch eine Hochfrequenzstrategie prüfen, die von jeder Änderung im Orderbuch abhängt, sofern die Hardware stark genug ist.
- Auf Pro-rata-Märkten wie den Eurodollar-Futures an der CME entspricht der Füllungsanteil dem Verhältnis der eigenen Größe zur aggregierten Größe auf dem Bid.
- Auf Märkten mit Zeitpriorität funktioniert Flipping über eine große Buy-Limit-Order am Best Bid, eine kleine Sell-Limit-Order am Best Ask und die anschließende Stornierung der großen Kauforder.
- Private Feeds ITCH von Nasdaq, EDGX Book Feed von Direct Edge und PITCH von BATS zeigen die Lebensgeschichte einer Order inklusive Änderungen und Teilausführungen.
- Wie oft ein großes Bid storniert statt gefüllt wird, ist daraus ablesbar und hilft, Flipping zu erkennen.
- Eine Limit-Kauforder für BTC bei 42.000 Dollar wird ins Orderbuch gestellt.
- Angezeigt wird von unten nach oben, vom niedrigen zum hohen Preis; zu sehen sind die Orders, die dem aktuellen Preis am nächsten liegen, das Buch selbst umfasst die gesamte Orderliste.
- Jede Zeile hat den Preis der dort liegenden Limit-Orders, die Amount als Tokenmenge, den Total als Gesamtwert dieser Preisspanne, also den Betrag, der nötig ist, um alle diese Tokens zu kaufen, und die Menge als grünen oder roten Hintergrund; bei Binance ist der obere Teil rot und der untere grün.
- Fährt man über die Tabelle, wird die Summe der Totals bis zu diesem Punkt gezeigt, also der Betrag, der den Preis bis dorthin anheben würde; die Hintergrundfarbe stellt denselben Total dar.
- In der Mitte steht der letzte gehandelte Preis, manchmal mit einem Pfeil der Richtung seit dem vorigen Trade, danach der Mark Price.
- Der Mark Price ist der globale Spotpreisindex plus einer abklingenden Funding-Basis-Rate.
- Im Krypto-Handel legen die Kunden ihre Orders meist direkt ins Buch; Hidden Orders sind Limit-Orders, die dort nicht erscheinen.

## Voraussetzungen

- Für das Hochfrequenz-Backtesting müssen manchmal Level-2-Quotes zusätzlich zu vielen Monaten von Trade- und Quote-Ticks, möglicherweise auf vielen Symbolen, eingegeben werden; die meisten Spezialplattformen können Bid, Ask, Last und Größen samt Level 2 nicht backtesten.

## Anwendung im Trading

- Klassische Scalper lesen das Orderbuch über schnelle Verschiebungen der Markttiefe, die zeigen, wie Nachfrage und Angebot an wichtigen Preisniveaus stehen, und handeln darauf entschlossen.
- Was für den Scalper das Signal aus dem Orderbuch ist, ist für den Investor Rauschen. Schon der kurzfristige Positionstrader, der Stunden bis wenige Tage hält, muss die kurzfristigen Muster übersehen, die das tägliche Brot des Scalpers sind.
- Zuverlässig liegen diese Daten vor, wenn das Asset in einem zentralisierten Markt analysiert wird; für EUR/USD ist das der Future mit dem Ticker 6E.
- Reicht das Kapital für diesen Future nicht, kann die Analyse am Future bleiben und die Ausführung über einen CFD bei einem Broker laufen, der kein Market Maker ist; der Micro-Future hat den Ticker M6E.
- Die Preisbewegungen von Future 6E und CFD EURUSD sind praktisch dieselben, obwohl es verschiedene Märkte sind, wegen eines Arbitrageprozesses von Hochfrequenzalgorithmen, der systematisch zwischen beiden Märkten läuft.
- Viel Limit-Verkauf mit großem rotem Hintergrund markiert lokalen Widerstand; die eigene Verkaufsorder knapp darunter hat eine höhere Füllchance.
- Eine Limit-Order bestimmter Größe, die gefüllt wird und sofort am selben Preis in exakt derselben Größe wieder erscheint, kann eine Iceberg-Order und eine versteckte Unterstützungs- oder Widerstandslinie anzeigen.

## Regeln und Kriterien

- Bei hohem Volumen und hoher Liquidität im Buch waren auch größere Trades eher profitabel.
- Die Ausführung wurde besser, indem er die Orders über die Zeit verteilte und so wenig sichtbar wie möglich ließ.

## Risiken und Grenzen

- Selbst mit historischen Daten des gesamten Orderbuchs hängt der Gewinn einer Hochfrequenzstrategie noch stark von den Reaktionen der anderen Marktteilnehmer ab.
- Zu fragen ist, ob eine Heisenbergsche Unschärfe wirkt: Das Platzieren oder Ausführen einer Order kann das Verhalten der anderen Teilnehmer verändern.
- Die meisten Spezialplattformen können Level-2-Daten des Orderbuchs nicht backtesten, sodass dafür meist ein eigenes Programm nötig ist.
- Die NBBO-Sizes sind allgemein gesunken; bei AAPL oft nur ein paar hundert Aktien, bei SPY auf ARCA oft unter 10.000.
- Große institutionelle Orders werden in winzige Child Orders zerlegt und über den Tag sowie verschiedene Plätze gestreut.
- Selbst historische Daten des gesamten Orderbuchs bestimmen den Gewinn einer Hochfrequenzstrategie nicht, weil er von den Reaktionen der anderen Marktteilnehmer abhängt und die eigene Order dieses Verhalten ändern kann.
- Joes relativ große ruhende Orders im Buch wurden ausnahmslos getroffen, und der Markt handelte danach schnell gegen ihn.
- Algorithmen, die das Buch laufend überwachen und modellieren, erkennen Ungleichgewichte und nutzen sie auf sehr kurzen Zeitebenen aus. Viele hundert ES-Kontrakte oder mehr als ruhende Order waren eine leichte Beute.
- Ab einem bestimmten Anteil der Order oder Position am durchschnittlichen Ein-Minuten-Volumen stiegen die Chancen dramatisch, dass der Trade gegen ihn lief.
- Größere Size in hochüberzeugten Ideen erhöhte die Sichtbarkeit und die Verwundbarkeit im Buch. Trefferquote und Profitabilität dieser Ideen lagen unter denen der randständigeren Trades.
- Nach einer Serie kleiner Gewinner vergrößerte er die Positionen und wurde aus dem Buch herausgepickt, sodass die früheren Gewinne ausgelöscht wurden.
- Market Maker mit Dealing Desk stellen den endgültigen Preis des Assets, wodurch der Prozess weniger transparent wird.
- Können sie die Gegenseite der Kundengeschäfte übernehmen, entsteht ein Interessenkonflikt, weil der Broker verliert, wenn der Kunde gewinnt, und er alles tun wird, um sein Geschäft profitabel zu halten.
- Ist der Markteigentümer zugleich Preissteller und Gegenpartei, ist der Retail-Trader dem Risiko ausgesetzt, dass Preisbewegungen manipuliert werden.
- Eine Analyse in diesem Markttyp stützt sich auf Daten, die eine sinnvolle Darstellung des Gesamtmarktes sein können, aber nicht wirklich alle Preis- und Volumendaten repräsentieren.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-007-p115-p134|S. 115–134]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 115–134 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-007-p115-p134|S. 115–134]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 134–153 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-008-p134-p153|S. 134–153]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
