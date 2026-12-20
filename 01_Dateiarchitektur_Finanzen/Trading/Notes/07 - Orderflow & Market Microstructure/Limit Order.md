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

# Limit Order


## Kurzdefinition

- Eine Limit Order ist eine Order, die zu einem bestimmten Preis oder besser auszuführen ist.
- Eine Stop-Limit-Order ist eine Kontingenzorder, die zu einer Limit Order wird, wenn der Kontrakt zu einem bestimmten Preis handelt.
- Limit bezeichnet außerdem die größte zulässige Preisbewegung eines börsengehandelten Kontrakts über einen Zeitraum. Ein Locked Market ist ein Börsenmarkt, in dem der Handel angehalten wurde, weil die Preise das von der Börse erlaubte Limit erreicht haben.
- Eine Limit Order ist eine passive Order, die zu einem bestimmten Preis ausgeführt wird: Ein- oder Ausstieg zu diesem Preis ist garantiert, die Ausführung nicht.

## Kernaussagen

- Der Ratio Trade tritt dem Bid sofort bei, damit bei jeder Füllung auf der Bid-Seite ein Teil zugeteilt wird, und nur wenn die ursprüngliche Bid-Size viel größer ist als die Ask-Size.
- Der erwartete Füllungsanteil gleicht dem Verhältnis der eigenen Größe zur gesamten Größe auf dem Bid; steigt der Bid um einen oder mehrere Ticks, wird mit Gewinn verkauft oder eine Verkaufsorder auf den Best Ask gelegt, wenn der Spread die Round-Trip-Kommission übersteigt.
- Bewegt sich der Bid nicht, lässt sich vermutlich noch zum ursprünglichen Best Bid verkaufen, mit Verlust nur der Kommissionen.
- Ticking ist nur profitabel, wenn die Round-Trip-Kommission je Stück kleiner ist als der Spread minus zwei Ticks; scheitert der Verkauf einen Tick unter dem Best Ask, folgt der Verkauf zum ursprünglichen Best Bid mit Verlust der Kommissionen plus einem Tick.
- Flipping startet bei ungefähr gleichen Größen, lockt mit der großen Kauforder Käufe zum Ask an und kauft nach der Stornierung zum ursprünglichen Best Bid zurück, wenn die zuvor Kaufenden mit Verlust verkaufen.
- Wer die große Kauforder für Flipping hält, kann an die Flipper verkaufen und die Short-Position unter dem ursprünglichen Bid decken, sobald Bid und Ask nachgeben.
- Nach Füllung der kleinen NBBO-Orders quoten Market Maker wieder zu denselben Preisen; große Quotes werden auch vermieden, weil ihre Füllung große Inventare erzeugt.
- Große institutionelle Orders werden in winzige Child Orders zerlegt, über Handelsplätze gestreut und über den Tag ausgeführt.
- Ein Optionsspread wird am häufigsten entweder als Market Order eingereicht, Ausführung zum aktuellen Marktpreis, oder als Limit Order, Ausführung nur zu einem bestimmten Preis.
- Daneben werden Kontingenzorders verwendet: All or none, Fill or kill, Immediate or cancel, Market if touched, Market on close, Not held, One cancels the other, Stop-Limit-Order und Stop-Loss-Order. Sie sind im Anhang des Textes definiert.
- Der ausführende Broker hat besondere Anweisungen einzuhalten. Konkrete Ausführungsanweisungen sind angebracht, wenn die Marktbedingungen nicht genau bekannt sind oder das Vertrauen in den Broker begrenzt ist. Stückzahl, Verfallsmonate, Ausübungspreise, Optionstyp und Kauf oder Verkauf sollen vor dem Absenden geprüft werden, weil falsche Angaben leicht mitgehen.
- Limit Orders vermeiden die Liquiditätskosten des Bid-Ask-Spreads, die beim Kauf und Verkauf zu Marktpreisen anfallen.
- Dafür entstehen Opportunitätskosten, weil die Limit Order unausgeführt bleiben und der mögliche Gewinn des Trades entgehen kann.
- Im Spread Trader sind die Limitpreise Grenzen auf den Spread, nicht auf die einzelnen Aktien. Lägen die Limits auf den Einzelaktien, genügten gewöhnliche Limit Orders, und der Spread Trader wäre überflüssig.
- Der Spread Trader von Interactive Brokers gilt nur für Futures-Kalenderspreads. Aktienspreads werden paarweise über Generic Combo vorgegeben. Die fortlaufende Überwachung der Einstiegsbedingung funktioniert für Futures und Aktien.
- Dave Mabe: Schon der Schritt, mit Limit Orders statt zum Markt zu handeln, kann die Performance über die Zeit spürbar verändern, weil Ein- und Ausstieg auf günstigen Niveaus erfolgen, statt den Markt zu jagen und zu den schlechtesten Zeitpunkten ein- und auszusteigen.
- Eine Limit Order garantiert den Preis, aber nicht die Ausführung: sie wird zum genannten Preis oder besser gefüllt oder gar nicht.
- Elder verwendet fast immer Limit Orders und greift auf Market Orders nur beim Setzen von Stops zurück.
- Die vier Grundtypen Market, Limit, Stop und Stop-Limit dienen sowohl dem Einstieg als auch dem Ausstieg.
- Pivots erzeugen Zonen, in denen Limit Orders auf Ausführung warten, und dienen deshalb der Positionsführung und dem Finden von Handelsgelegenheiten.
- Limit Orders dienen dem Ein- und dem Ausstieg und unterscheiden sich nach der Lage: außerhalb des Marktes für den Einstieg long oder short, im Markt für den Ausstieg mit Gewinn oder Verlust.
- An der großen Mehrheit der Pivots liegt eine große Zahl solcher Orders aus vier Interessen, je nach Bewertung der Akteure.
- Manche wollen den Pivot vorwegnehmen, andere auf Momentum einsteigen, andere legen den Stop-Loss dorthin und nehmen an, dass ein Überschreiten der Zone Unterstützung oder Widerstand wirksam bricht und die eigene Analyse widerlegt.
- Die Gründe sind vielfältig; objektiv entstehen dort Liquiditätszonen, weil Limit Orders als Liquidität gelten.
- Je mehr Kerzen den Pivot bilden, desto mehr Liquidität, also desto mehr solcher Orders, liegt am Pivotpunkt.
- Liegen mehrere Pivots beisammen, platzieren Trader ihre Orders gewöhnlich im zeitlich am weitesten zurückliegenden Pivot; der ist vorrangig für die Handelszone und die Positionsführung.
- Fehlausbrüche funktionieren in Liquiditätszonen so gut, weil dort immer eine große Zahl von Limit Orders auf Ausführung wartet.
- Die übliche Trailing-Stop-Platzierung am nächsten Pivot speist genau die Liquidität, die an diesen Pivotpunkten erwartet wird.
- Eine Limit-Order ist passiv und wird zu einem bestimmten Preis ausgeführt: Der Einstieg zu diesem Preis ist garantiert, die Ausführung nicht, weil der Preis das Niveau nie besuchen muss.
- Solange sie nicht ausgeführt ist, kann sie jederzeit entfernt werden.
- Angebot und Nachfrage sind genau diese noch nicht ausgeführten Limit-Orders in BID und ASK, also die Liquidität.
- Verkäufer erzeugen Angebot, indem sie Verkaufsorders in der ASK liegen lassen; Käufer erzeugen Nachfrage im BID.
- Passive Limit-Orders sind zunächst Absicht; ausgeführt können sie eine Bewegung stoppen, den Preis aber nicht selbst bewegen.
- Eine Buy-Limit-Order liegt unter dem aktuellen Preis und dient dem Kauf-Einstieg oder dem Schließen einer Verkaufsposition per Take-Profit.
- Eine Stop-Limit-Order verbindet Stop und Limit: Wird das Stop-Niveau erreicht, entsteht eine Order auf einem bestimmten Limit-Niveau, und operativ funktioniert sie genau wie eine Limit-Order.
- Limit-Orders bleiben in einer der beiden Spalten liegen, bis ein aggressiver Händler kommt und sie matcht; bis dahin können sie jederzeit entfernt werden.
- Von sich aus und ihrer Natur nach können Limit-Orders den Markt nicht bewegen, aber beim Spoofing beeinflussen sie den Preis indirekt, nicht durch Ausführung, sondern durch ihre Wirkung.
- Spoofing platziert riesige Kontraktmengen als Limit-Orders in BID und ASK ohne Ausführungsabsicht, um eine unüberwindliche Barriere vorzutäuschen, und löscht sie, kurz bevor der Preis das Niveau erreicht.
- Sieht man statt der üblichen etwa 50 Kontrakte je Preisniveau plötzlich 500, halten die meisten das für einen zu hohen Preis, um dieses Niveau zu kreuzen, das Interesse gegen diese Orders lässt nach, und der Preis läuft in die Gegenrichtung der großen Order.
- Eine Iceberg-Order teilt eine große Limit-Order in kleinere Teile, verbirgt die wirkliche Größe und wird von institutionellen Algorithmen passiv eingesetzt, ohne den Preis gegen den einen großen Händler zu drehen.
- Buy-Market kreuzt Sell-Limit und steht in der ASK; Sell-Market kreuzt Buy-Limit und steht im BID.
- Eine Buy-Stop-Limit-Order ist eine schwebende Order unter dem Preis, nachdem ein Niveau erreicht wurde, und dient dem Kauf-Einstieg oder dem Schließen eines Verkaufs per Take-Profit.
- Eine Sell-Limit-Order liegt über dem aktuellen Preis und dient dem Verkaufs-Einstieg oder dem Schließen eines Kaufs per Take-Profit.
- Limit-If-Touched ist eine bedingte Order, die mit einer schwebenden Limit-Order handelt, sobald ein bestimmtes Niveau erreicht ist, und dient dem Kauf über dem aktuellen Preis und dem Verkauf unter dem aktuellen Preis.
- Good-Til-Cancelled enthält eine zeitliche Ausführungsfrist, die gewöhnlich die Dauer der Sitzung ist; ist die Order dann nicht ausgeführt, wird sie gestrichen.
- Good-Til-Date bleibt bis zu einem bestimmten Datum aktiv.
- All-Or-None ähnelt Fill-Or-Kill, bleibt aber aktiv, wenn der Preis sie erreicht und das ganze Volumen keine Gegenpartei findet, bis entweder die volle Gegenseite da ist oder der Händler sie streicht.

## Funktionsweise

- Auf Pro-rata-Märkten wie den Eurodollar-Futures an der CME wird dem Bid mit einer Order beigetreten, deren erwarteter Füllungsanteil dem Verhältnis der eigenen Größe zur gesamten Größe auf dem Bid entspricht.
- Beim Ticking liegt die Kauf-Limit-Order auf dem Best Bid plus einem Tick und die anschließende Verkaufsorder auf dem Best Ask minus einem Tick.
- Beim Flipping, auf Märkten mit Zeitpriorität statt Pro-rata-Zuteilung, wird eine große Buy-Limit-Order auf den Best Bid und gleichzeitig eine kleine Sell-Limit-Order auf den Best Ask gelegt.
- Sobald die kleine Verkaufsorder gefüllt ist, wird die große Kauforder sofort storniert.
- Der Preis kann das gewünschte Niveau nie erreichen; dann wird die Order nicht oder nur teilweise ausgeführt.
- Solange sie nicht ausgeführt ist, lässt sie sich jederzeit stornieren.
- Eine Stop-Limit-Order verbindet Limit und Stop: wird ein bestimmtes Preisniveau erreicht, entsteht eine Order auf einem bestimmten Niveau, und operativ arbeitet sie wie eine Limit Order.
- Ein Buy Limit ist eine schwebende Order unter dem aktuellen Preis, zum Kauf-Einstieg und zum Schließen einer Short-Position als Take Profit.
- Ein Sell Limit ist eine schwebende Order über dem aktuellen Preis, zum Verkaufs-Einstieg und zum Schließen einer Long-Position als Take Profit.
- Ein Buy Stop Limit ist eine schwebende Order unter dem Preis nach Erreichen eines bestimmten Limits, zum Kauf-Einstieg und zum Take-Profit-Schließen einer Short-Position.
- Absorption ist eine Blockade durch Limit-Orders. Große Händler, die den Preis nicht weiter in diese Richtung laufen lassen wollen, treten zunächst mit passiven Orders ein, damit die Bewegung stoppt.
- Passive Orders allein können den Preis nicht bewegen. Dafür ist Aggressivität nötig.
- Aggressive Käufe kreuzen mit Limit-Verkäufen, und diese Interaktion erscheint in der ASK-Spalte. Begrenzte Verkäufe großer Händler liegen auf hohem Preisniveau, nach dem Grundsatz, tief zu kaufen und hoch zu verkaufen.
- Alle Verkaufsorders, die das BID angreifen, werden bei der Verkaufs-Übernahme mit Kauf-Limit-Orders gematcht und machen eine Abwärtsbewegung unmöglich.
- Eine Limit-Order liegt im Orderbuch und wird nur ausgeführt, wenn der Marktpreis das gesetzte Limit erreicht oder überschreitet; damit lässt sich tiefer kaufen oder höher verkaufen, sobald der Preis dort ankommt.
- Beim Kauf legt die Limit-Order den Höchstbetrag fest, den man zu zahlen bereit ist, beim Verkauf den Mindestbetrag, den man zu akzeptieren bereit ist.
- Limit-Orders haben keinen Slippage, können aber aus denselben Gründen nur teilweise gefüllt werden: zu wenig Liquidität am Preis, der Spread, eine schnelle Wegbewegung des Preises oder die Verzögerung bis zur Ausführung.
- Fällt der Preis sehr schnell, werden große Verkaufs-Limits oft nicht vollständig gefüllt, weil der Kurs das Limit überrennt und eine Limit-Order nur zum Limit oder besser verkauft.
- Post-only-Orders werden ins Buch gestellt, ohne sie zuerst mit einer bestehenden Order zu matchen, und senken die Gebühr, weil der Absender Market Maker ist und nicht Market Taker.
- Im Convert-Fenster von Binance kann eine Umwandlung als Limit-Order auf einen bestimmten Preis beschränkt werden.

## Voraussetzungen

- Private Feeds wie ITCH von Nasdaq, der EDGX Book Feed von Direct Edge und PITCH von BATS liefern die Lebensgeschichte einer Order einschließlich Änderungen und Teilausführungen.
- Wie oft ein großes Bid storniert statt gefüllt wird, hilft dabei, Flipping zu erkennen.

## Anwendung im Trading

- Eine einfache Teilzeitstrategie setzt oder passt einmal am Tag vor der Eröffnung Limit Orders auf wenigen ETFs an.

## Regeln und Kriterien

- Käufe zum Markt sind zu meiden, auch wenn der Trade verlockend ist; verpasst man einen Trade wegen einer Limit Order, bleiben Tausende Aktien und Dutzende Futures-Kontrakte als weitere Gelegenheiten.
- Um Slippage zu senken, in ruhigen Marktphasen mit Limit Orders zu festgelegten Preisen long oder short gehen.
- Limit Orders fast ausschließlich verwenden, außer beim Setzen von Stops, damit man nicht die Profis füttert, die von der Füllung von Market Orders leben.
- In fast allen Fällen werden Orders zum Markt gelegt, die Stop-Orders ausgenommen. Limitierte Orders sind in der Regel unratsam, aber nicht in jedem Fall.
- Wird eine vorbereitete Aktie bei 85 1/2 plötzlich sehr lebhaft, ist eine Order zu 85 1/2 oder zu irgendeinem anderen begrenzten Preis ein Fehler. Unter 85 3/4 oder 86 ist sie möglicherweise nicht zu haben. Wer einen Bruchteil sparen will, kann die ganze Bewegung verpassen.
- Wer auf einer Rally verkaufen oder auf einem Rückgang kaufen will und wessen Chart sagt, dass der Trade nur ungefähr bei der eigenen Zahl gemacht werden soll, darf limitieren. Steigt eine Aktie nach der Vorbereitung von 86 auf 90 und sollte sie vor dem Weiterlauf um ein oder zwei Punkte reagieren, kann eine limitierte Kauforder bei 88 1/4 liegen, knapp über der vollen Zahl.
- Orders für die Ausführung am nächsten Tag oder für Zeiten, in denen Tape und Charts tagsüber nicht beobachtet werden können, dürfen in bestimmten Fällen limitiert werden.
- Steht eine Aktie am Abend bärisch oder am Rand eines scharfen Rückgangs, wird sie bei der Eröffnung zum Markt leerverkauft. In solchen Fällen wird nicht limitiert.
- Besser heißt beim Kauf einen niedrigeren Preis als den genannten und beim Verkauf einen höheren Preis, wenn er möglich ist.
- Die Zusatzlots einer Pyramide werden auf Stop gelegt, damit sie ausgeführt werden, sobald der Kurs den vorgesehenen Preis berührt.
- Die nötige Änderung war bessere Ausführung im neuen Market-Making-Regime: die Orders über die Zeit verteilen und so wenig sichtbar wie möglich lassen.
- Größere Size in den Ideen mit hoher Überzeugung erhöhte Sichtbarkeit und Verwundbarkeit im Buch. Trefferquote und Gesamtprofitabilität lagen bei den als hochüberzeugt markierten Ideen niedriger als bei den randständigeren Trades.
- Mit einer Limit-Order auf die erwartete Bewegung einzusteigen setzt in einer völlig unsicheren Umgebung darauf, dass diese Bewegung eintritt.
- Eine Buy-Limit-Order in einer potenziellen Spring-Lage, die den Spring-Test abwartet, führt zu einem Verlust, wenn der Test ausbleibt und der Preis weiter fällt.
- Der Verlust selbst gehört zum Geschäft. Der schwächere Punkt ist, dass der Grundansatz nicht der solideste war.
- Wer beim Erkennen des Spring-Potenzials eine Buy-Limit legt, wettet auf zwei Bewegungen: die bärische zum Test und die bullische bis zur Oberseite der Range. Vorgeschlagen werden darf nur die Entwicklung einer Bewegung.
- Eine Limit-Order auf einen möglichen Pullback kann ebenso gültig sein wie eine Market-Order nach dem Schluss der Trigger-Kerze oder ein Einstieg nach einer Aggression im Tape, ohne den Kerzenschluss abzuwarten.
- Das Kauf-Limit für BTC lag bei 25.643, während BTC bei 25.656 handelte. Gewartet wurde, bis der Preis das Limit erreicht.
- Limit Orders werden gesetzt, und es wird akzeptiert, wenn sie nicht auslösen. Es gibt immer einen weiteren Trade.
- Der Vergleich von Market Order und Limit Order soll ausrechnen, wie viel durch Market Orders statt Limit Orders verloren oder gewonnen wurde.

## Risiken und Grenzen

- Wird die große Kauforder tatsächlich gefüllt, kann mit Verlust verkauft werden müssen.
- Der ursprüngliche Best Bid kann storniert werden, wenn erkannt wird, dass er frontgerannt wurde.
- Wer den ursprünglichen Best Bid gelegt hat, kann die Aktien teurer als zum eigenen Bid verkaufen wollen und den Bid stornieren, sobald zum Bid plus einem Tick gekauft wurde.
- Eine Kauf-Limitorder, die unter dem in den Tagesdaten verbuchten Hoch lag, muss historisch nicht gefüllt worden sein. Für eine Verkaufs-Limitorder über dem verbuchten Tief gilt dasselbe.
- Gründe für eine ausgebliebene Füllung sind eine sehr kleine Ausführung genau am Hoch oder Tief, eine Ausführung an einem Markt, an den die eigene Order nicht geleitet wurde, oder ein falsch gemeldeter Tick, der nicht herausgefiltert wurde.
- Ein Backtest auf Hoch und Tief ist deshalb weniger verlässlich als einer auf Eröffnung und Schluss. Fehler in Hoch und Tief blähen die Backtest-Renditen fast immer auf.
- Joe ließ relativ große ruhende Orders im Buch. Sie wurden ausnahmslos getroffen, und der Markt handelte danach schnell gegen ihn. Seine Klage: Wird man nicht gefüllt, verpasst man die Bewegung. Wird man gefüllt, will man die Stücke nicht.
- Eine ruhende Order von vielen hundert ES-Kontrakten oder mehr war für Market-Making-Algorithmen, die das Buch laufend modellieren, eine leichte Beute.
- Erreichte die Order oder Position einen bestimmten Anteil des durchschnittlichen Ein-Minuten-Volumens, stiegen die Chancen dramatisch, dass der Trade gegen ihn lief. Bei hohem Volumen und hoher Liquidität im Buch waren auch größere Trades eher profitabel.
- Eine Market Order, um einen noch nicht erreichten Preis zu fangen, ist gewöhnlich Fear of Missing Out. Dem Trade wird nicht hinterhergerannt.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 53–72 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-005-p053-p072|S. 53–72]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The New Trading For a Living.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-001-p001-p020|S. 1–20]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-020-p362-p381|S. 362–381]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-021-p381-p400|S. 381–400]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 229–248 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-013-p229-p248|S. 229–248]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 362–381 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-020-p362-p381|S. 362–381]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 134–153 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-008-p134-p153|S. 134–153]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 248–267 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-014-p248-p267|S. 248–267]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 286–305 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-016-p286-p305|S. 286–305]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 229–248 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-013-p229-p248|S. 229–248]]

## Verwandte Themen
