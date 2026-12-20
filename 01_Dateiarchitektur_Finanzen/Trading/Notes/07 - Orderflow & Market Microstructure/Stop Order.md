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

# Stop Order


## Kurzdefinition

- Eine Stop-Order, auch Stop-Loss-Order, ist eine Kontingenzorder, die zu einer Market Order wird, wenn der Kontrakt zu einem bestimmten Preis handelt.
- Eine Stop-Limit-Order ist eine Kontingenzorder, die zu einer Limit Order wird, wenn der Kontrakt zu einem bestimmten Preis handelt.
- Eine Kontingenzorder wird erst wirksam, wenn eine vorher bestimmte Bedingung im Markt erfüllt ist. Bei einer One-Cancels-the-Other-Order werden zwei Orders gleichzeitig eingegeben, und die Ausführung der einen streicht die andere automatisch.
- Eine Stop Order ist eine passive Order zu einem bestimmten Preis; wird dieser Preis erreicht, wird sie zur Market Order und zum besten verfügbaren Preis, Best BID/ASK, ausgeführt.

## Kernaussagen

- Broker nehmen keine ungefähren Orders an, sondern konkrete Preisorders. Deshalb haben Einstieg und erster Schutzstop einen exakten Preis.
- Der Einstieg erfolgt über einen Buy-Stop einen Tick über dem Hoch oder einen Sell-Stop einen Tick unter dem Tief, entweder des letzten abgeschlossenen Bars oder des Swing-Extrems.
- Der erste Schutz ist ein Sell-Stop einen Tick unter dem Swing-Tief oder ein Buy-Stop einen Tick über dem Swing-Hoch.
- Das Auslösen von Stops ist eine vor allem kurzfristige Ursache von Momentum und führt oft zu Breakout-Strategien.
- Über Nacht oder am Wochenende können Stop-Orders auf verschiedenen Preisen bei der Eröffnung zugleich ausgelöst werden, und eine Kaskade trifft auch weiter vom Open entfernte Stops.
- Ein Bruch der Unterstützung löst die dort liegenden Sell-Stops aus und treibt den Preis weiter nach unten; beim Widerstand ist es symmetrisch.
- Diese Niveaus können die täglich von Banken oder Brokern gemeldeten sein oder runde Zahlen nahe dem aktuellen Preis.
- High-Frequency-Händler legen nahe der Unterstützung große Verkaufsorders, um den nächsten Tick zu drücken, die Stops auszulösen und die Shorts danach zu decken.
- Eine Stop Order setzt einen Preis über oder unter dem aktuellen Kurs. Erreicht der Markt diesen Preis, soll eine Kauf-Market-Order beziehungsweise eine Verkaufs-Market-Order ausgelöst werden.
- Eine Stop-Loss-Order kann wenige Punkte unter dem aktuellen Markt liegen, um das Abwärtsrisiko zu begrenzen. Ist der Preis erreicht, wird die Order in die Reihe zur Ausführung gestellt.
- Nichts an Einstiegsauslösern liegt fest; es gibt keine universelle Regel, und niemand kann sagen, ein Weg sei besser als ein anderer.
- Viele warten auf eine Absichtskerze, die vom Autor bevorzugte Option; andere warten auf den Bruch einer kleinen Trendlinie oder steigen mit Limit Orders in der Hoffnung auf die künftige Umkehr.
- Die persönliche Präferenz nach dem Auslöser ist eine Stop-Order am Ausbruchsende der Kerze.
- Damit wird neben dem Absichtssignal oder dem Umkehrmuster verlangt, dass die Teilnehmer den Markt weiter in diese Richtung drücken und aggressiv bleiben.
- Der Preis kann den Auslöser erzeugen und das Orderniveau dennoch verfehlen, dann drehen und zeigen, dass er für eine neue Bewegung noch nicht bereit ist.
- Diese Stop-Order stellt sicher, dass nur bei einer gewissen Kontinuität der Bewegung eingestiegen wird.
- Ein Einstieg per Market Order oder Limit Order brächte Verluste, wenn der Preis ein Fehlsignal gibt und dreht.
- Eine Buy-Stop-Order liegt über dem aktuellen Preis und dient dem Kauf-Einstieg oder dem Schließen einer Verkaufsposition per Stop-Loss.
- Stop-Losses auf Short-Positionen werden zu Buy-to-Market-Orders und gehören zu den Orders, die den Preis nach oben bewegen können.
- Stop-Losses auf Long-Positionen werden zu Market-Sells und gehören zu den Orders, die den Preis nach unten bewegen können.
- Eine Stop-Limit-Order erzeugt nach Erreichen des Stop-Niveaus eine Order auf einem bestimmten Limit-Niveau und funktioniert operativ genau wie eine Limit-Order.
- Stop-Orders werden nicht im Orderbuch angezeigt, weil sie bei Erreichen ihres Preises zur Market-Order werden.
- Stop-Limit-Orders werden zu Limit-Orders, wenn der vom Stop gesetzte Preis erreicht ist.
- Eine Sell-Stop-Order liegt unter dem aktuellen Preis und dient dem Verkaufs-Einstieg oder dem Schließen einer Kaufposition per Stop-Loss.
- Der Stop-Loss eines Shorts ist ein Buy-Stop und erscheint bei der Ausführung in der ASK; der Stop-Loss eines Longs ist ein Sell-Stop und erscheint im BID.
- Eine Buy-Stop-Limit-Order liegt unter dem Preis, nachdem ein Niveau erreicht wurde, und dient dem Kauf-Einstieg oder dem Take-Profit eines Verkaufs.
- Order-Sends-Order führt sekundäre Orders aus, wenn die erste ausgeführt wurde.
- At-The-Opening führt eine Order zur Eröffnung der Sitzung aus und streicht sie, wenn das nicht möglich ist; At-The-Close führt sie zum Ende der Sitzung aus.

## Funktionsweise

- Die meisten Plattformen haben eine Kontingenz: Wird der Buy-Stop ausgeführt, wird sofort der Sell-Stop eingestellt.
- Wird der Buy-Stop am Folgetag nicht ausgeführt, kann am Abend der passende Buy-Stop für den nächsten Tag neu gesetzt werden, wenn die Bedingungen noch gelten.
- Ein Alert auf die Momentumumkehr ersetzt das dauernde Beobachten. Danach werden die Stop-Orders gelegt, und der Markt führt den Buy-Stop aus oder nicht.
- Eine Stop-Order, gewöhnlich Stop-Loss-Order genannt, ist der Auftrag an den Broker, ausgeführt zu werden, sobald ein Lot von 100 Aktien oder mehr dieser Aktie zu einem festgesetzten Preis umgeht. Sie kauft oder verkauft dann zum Markt.
- Das Wort Stop unterscheidet sie von einem gewöhnlichen Kauf oder Verkauf. Long bei 50: Verkauf von 100 XYZ zu 47 7/8 Stop, Verkauf zum Markt, sobald 47 7/8 berührt wird. Short bei 50: Kauf von 100 XYZ zu 52 1/8 Stop, Eindeckung zum besten danach erhältlichen Preis.
- Stop-Orders gelten gewöhnlich als Good till cancelled, also bis zum Widerruf oder bis zur Ausführung. Macht der Broker das nicht von selbst, wird GTC verlangt, solange die Position offen ist.
- Statt GTC können sie Good this week oder Good this month sein. Die Befristung verhindert, dass eine vergessene GTC-Order noch steht, nachdem die Position geändert wurde. Nicht ausgeführte Befristungen müssen zu Beginn der nächsten Woche oder des nächsten Monats erneuert werden, solange man long oder short bleibt.
- Ein Brief an den Broker, alle Stop-Orders bis auf Widerruf zu behandeln, und seine schriftliche Bestätigung verhindern den Einwand, der Stop habe nur für den Tag gegolten. Wer wöchentlich oder monatlich erneuert, stellt diesen Brief nicht aus.
- Mit Eingang der Order haftet der Broker persönlich für die Ausführung. Unterlässt er sie, ersetzt er den dadurch entstandenen Verlust.
- Vier Verwendungen: Risiko begrenzen, Risiko verringern, Gewinne sichern und neue Trades über oder unter dem laufenden Markt beginnen.
- Ein Buy-Stop, der einen neuen Long über dem Markt eröffnet, kann auf dem Parkett liegen. Ein Sell-Stop, der einen neuen Short unter dem Markt eröffnen soll, ist nach einer Börsenregel dort nicht zulässig und wird als Auftrag geführt, zum Markt leerzuverkaufen, sobald das Tape den Kurs berührt.
- Beispiel für den Einstieg von oben: Kauf von 10 ZYX zu 32 1/8 Stop. Wird 32 1/8 nicht berührt, gibt es keine Ausführung. Bedingungen dafür sind das Ende der Akkumulation auf dem Sprungbrett, der Hinge im toten Punkt oder eine Handelsspanne, deren bisheriger Widerstand bei einem Bruch einen Markup einleiten würde.
- Ist man Long 100 zu 61 und liegt der Gefahrpunkt bei 59 3/4, kann die Order 200 XYZ zu 59 3/4 Stop verkaufen, um bei einem Bruch aus dem Long heraus und short zu sein.
- Die Ausführung kann schlechter sein als der Stop. Stop 58 bei einem Long, bestes Gebot 57 3/4: das Round Lot geht zu 57 3/4, wenn 57 7/8 nicht zu bekommen ist. Das Odd Lot wird zum Round-Lot-Preis abzüglich des Händleraufschlags ausgeführt, bei einem Umsatz von 58 also zu 57 7/8.
- Die Stop-Order ist der größte Schutz gegen Gefahr und eine Versicherung gegen große Verluste, Urteilsfehler und unvorhergesehene Fälle.
- Neue Trades per Stop sollte nur beginnen, wer viel Erfahrung hat und genau weiß, was er tut. Sonst droht das Gesägtwerden.
- Die Nutzung wird nie aufgegeben. Sehr wenige taten es 1929. Mehrere Verluste von 100.000.000 Dollar entstanden ohne Stop-Orders.
- Die Zusatzlots einer Pyramide werden auf Stop gekauft oder verkauft, damit die Order von selbst ausgeführt wird, sobald der Kurs den genannten Preis berührt.
- Jedes Lot trägt eine eigene Stop-Order. Der erste Stop liegt etwa drei Punkte oder weniger vom ersten Kurs, jeder weitere etwa drei Punkte von seinem Kurs. Im beschriebenen Short wird der Stop des Anfangspostens um einen Punkt je Punkt Rückgang gesenkt, und kein Zusatzstop darf über diesem Stop stehen.
- Auf jedem Trade der Kurzschwung-Kampagnen lag ein Stop. Deshalb blieben die fünf oder sechs Verlustkampagnen klein.
- Rat, der etwas taugen soll, liefert die richtigen Stop-Kurse mit, und der Markt wird fortlaufend beobachtet, damit diese Stops nach Anweisung wandern. Ein bloßes Kaufen Sie diese Aktie ist ein unvollständiges Stück und schlimmer als nutzlos.
- Ein heute bullisches Zeichen kann morgen falsch sein, und die technische Lage einer Aktie kann sich in jedem Moment ändern. Der Stop ist deshalb Teil einer fortlaufenden Reihe von Anweisungen zu demselben Trade.
- In fast allen Fällen gehen die gewöhnlichen Orders zum Markt. Die Ausnahme von dieser Regel sind die Stop-Orders.
- Ein Buy Stop ist eine schwebende Order über dem aktuellen Preis und dient dem Kauf-Einstieg sowie dem Schließen einer Short-Position als Stop Loss.
- Ein Sell Stop ist eine schwebende Order unter dem aktuellen Preis und dient dem Verkaufs-Einstieg sowie dem Schließen einer Long-Position als Stop Loss.
- Eine Stop-Limit-Order erzeugt nach Erreichen eines Stop-Niveaus eine Order auf einem bestimmten Limit-Niveau und arbeitet operativ wie eine Limit Order.
- Ein Buy Stop Limit ist eine schwebende Order unter dem Preis nach Erreichen eines bestimmten Limits und dient dem Kauf-Einstieg sowie dem Take-Profit-Schließen einer Short-Position.
- Eine Stop-Limit-Order hat einen Stop-Preis und einen Limit-Preis und wird erst zur Limit-Order, wenn der Kurs den Stop erreicht.
- Eine Stop-Market-Order gibt es nur im Futures-Markt: am Stop wird eine Market Order gelegt, und der Verkauf läuft ab diesem Preis zum Markt, bis die Position ganz verkauft ist.
- An manchen zentralen Börsen lassen sich Stop-Limit und Stop-Market mit einer Zeitgrenze versehen oder als Good-Till-Canceled markieren; Good-Till-Canceled bleibt aktiv, bis die Order von Hand gestrichen wird.
- Eine OCO-Order gibt es nur in Spot und Margin. Sie verbindet ein Stop-Limit mit einer Limit-Order; wird eine ausgelöst, auch wenn sie nicht gefüllt wird, wird die andere gestrichen, damit keine vergessene Order später Geld kostet.

## Voraussetzungen


## Anwendung im Trading

- Ein früher Einstieg legt die Order an den Bruch der letzten Unentschlossenheitskerze, unter der Annahme, die Unentschlossenheit komme aus mangelndem Interesse, in diese Richtung zu gehen.
- Der Markt kann diese Order mit einem Docht ausführen und danach das Schutzniveau erreichen, und das immer wieder.
- Im Aufwärtstrend wird nach Klimax, Pullback, Doppelboden oder Bärenfalle in der Handelszone auf die Absichtskerze gewartet und dann die Stop-Order an ihr Ausbruchsende gelegt.
- Die konservativste Option nach dem Bruch der Korrektur-Trendlinie ist der Einstieg mit Stop-Orders am Ausbruch der Kerze, die die gesuchten Merkmale erfüllt und die Trendlinie bricht.

## Regeln und Kriterien

- Die Swing-Einstiegsstrategie kauft oder verkauft nie zu einem Zielpreis. Ausgeführt wird erst, wenn der Markt sich in die erwartete Trendrichtung bewegt.
- Ob die Stop-Order ausgeführt wird, ist offen. Einstiegspreis und Schutzstop stehen fest, falls sie ausgeführt wird.
- Elder setzt Market Orders fast nur beim Platzieren von Stops und verwendet sonst fast ausschließlich Limit Orders.
- Wird ein Stop-Niveau getroffen, wird daraus eine Market Order; läuft der Trade aus dem Ruder, ist Sparen fehl am Platz, langsam hinein und schnell heraus.
- Die alternative Kauforder ist ein Buy-Stop einen Tick über dem Hoch des Vortags. Nimmt die Rally dieses Hoch aus, erfolgt der Long-Einstieg automatisch.
- Fällt der Markt weiter, wird der Buy-Stop am nächsten Tag auf einen Tick über den letzten Kursbalken gesenkt und jeden Tag weiter gesenkt, bis er ausgelöst wird oder der Wochenindikator das Kaufsignal aufhebt.
- Die alternative Short-Order ist ein Sell-Stop einen Tick unter dem Tief des letzten Balkens. Die Drehung nach unten stoppt auf der Short-Seite ein.
- Läuft die Rally weiter, wird die Verkaufsorder täglich angehoben. Diese nachgezogene Sell-Stop-Technik soll den Intraday-Abwärtsausbruch in Richtung des Wochentrends fangen.
- In diesem Ansatz werden Stop-Orders verwendet: über dem aktuellen Preis zum Kauf und unter dem aktuellen Preis zum Verkauf.
- Die signifikante Kerze zeigt Interesse, die Stop-Order dient als Filter, der eine gewisse Fortsetzung der mit der Trigger-Kerze begonnenen Bewegung nahelegt.
- Dreht eine zunächst intentional wirkende Kerze direkt nach dem Schluss scharf um, hat auf diesen Preisniveaus ein Übernahmeprozess stattgefunden. Die Stop-Order bewahrt in vielen solchen Fällen vor dem Einstieg und schützt nicht vor jeder dieser Lagen.
- Liegt wirklich ein Ungleichgewicht vor, drückt starkes Momentum weiter in diese Richtung, und der Einstieg läuft zugunsten dieses Momentums.
- Eine Market-Order nach dem Schluss der Trigger-Kerze, ein Einstieg nach einer Aggression im Tape ohne den Schluss oder eine Limit-Order auf einen Pullback können ebenfalls gültig sein. Der Trader soll diesen Abschnitt vertiefen.

## Risiken und Grenzen

- Märkte können über Buy-Stops und unter Sell-Stops gapen, die Ausführung liegt dann nicht am Orderpreis. In volumenstarken, aktiven Märkten geschieht das nicht oft, und Kontrolle darüber gibt es nicht.
- Der Auslöser ist relativ wichtig; ebenso wichtig oder wichtiger ist eine klar bestimmte Zone, in der auf ihn gewartet wird, weil dieselben Aktionen je nach Ort widersprüchliche Information geben.

## Beispiele

- Im ES stand der Buy-Stop des Swing Entry bei 1449,50 und der kontingente Schutz-Sell-Stop bei 1411,25. Die Order konnte nach den regulären Handelszeiten gelegt werden.
- Im 60-Minuten-Trailing-Long lag der Buy-Stop bei 1431,25, ein Tick über dem Ein-Bar-Hoch, und der Sell-Stop bei 1406,50, ein Tick unter dem Swing-Tief.
- Im 5-Minuten-Beispiel wurde der Short am nächsten Bar unter 1356,25 ausgeführt, mit Buy-Stop einen Tick über 1362,75.
- Nach der bullischen 15-Minuten-Umkehr im ES liegt der Buy-Stop für den Long bei 1441,75, einen Tick über dem Hoch des letzten abgeschlossenen Bars, und der Schutz-Sell-Stop bei 1435,25, einen Tick unter dem Tief.
- Ein Buy-Stop für mehr als zwei Kontrakte ist bei diesem 20.000-Dollar-Konto nicht zulässig.
- Beim Google-Swing-Einstieg liegt der anfängliche Schutz-Sell-Stop einen Tick unter dem kleineren Swing-Tief bei 505,79.
- Kauf an der Unterstützung: der Stop liegt über der Linie, das Limit auf der Linie. Ein Fall durch die Unterstützung löst nichts aus; ein Prall bis zum Stop legt die Limit-Order nahe der Unterstützung.
- Momentum bei ETH von 1.100 Dollar: Stop 1.150 Dollar, Limit 1.200 Dollar. Die Limit-Order wird erst bei 1.150 Dollar gelegt und kauft bis 1.200 Dollar.
- Schutzverkauf nach einem Kauf bei 42.000 Dollar: Stop 40.500 Dollar, Limit 40.400 Dollar. Die Verkaufsorder bei 40.400 Dollar wird erst aktiv, wenn der Preis 40.500 Dollar erreicht, und verkauft bis 40.400 Dollar, weil ein schnelles Limit allein oft nicht voll gefüllt wird.
- Range-Kauf bei ETH zwischen 1.100 und 1.200 Dollar per OCO: Limit-Kauf bei 1.100 Dollar, Stop-Limit mit Stop 1.210 Dollar und Limit 1.220 Dollar. Gekauft wird entweder unten in der Range oder beim Ausbruch, nicht beides.
- Schutz-OCO nach Kauf bei 1.100 Dollar und Ziel 1.200 Dollar: Verkaufslimit bei 1.200 Dollar, Stop und Limit beide bei 1.050 Dollar. Das Limit verkauft zu jedem Preis von mindestens 1.050 Dollar, sobald der Stop dort auslöst.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 172–176 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-013-p172-p176|S. 172–176]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-001-p001-p020|S. 1–20]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-019-p343-p362|S. 343–362]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-021-p381-p400|S. 381–400]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 248–267 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-014-p248-p267|S. 248–267]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 267–286 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-015-p267-p286|S. 267–286]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 134–153 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-008-p134-p153|S. 134–153]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 286–305 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-016-p286-p305|S. 286–305]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
