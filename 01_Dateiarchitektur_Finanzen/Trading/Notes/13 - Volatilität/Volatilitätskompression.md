---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsdynamik"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Volatilitätskompression


## Kurzdefinition


## Kernaussagen

- In einer sehr engen Balance vor einem langfristigen Ausbruch kann die Volatilität extrem niedrig sein, bei begrenzten Handelsgelegenheiten.
- Über mehrere Jahre vor dem nichtlinearen Bruch lag die durchschnittliche Volatilität deutlich unter ihrem historischen Durchschnitt.
- Fällt die Volatilität, leidet ein am Geld liegender Straddle überproportional, weil nahe dem Verfall hohes Gamma und hohes Theta zusammenfallen und der Verfall ohne Bewegung beschleunigt ist. Der 100-Straddle fällt in der Hedge-Simulation auf 5,94 gegen 10,46 nach Black-Scholes, Call und Put je 2,97 statt 5,23.
- Aus dem Geld liegende Optionen sind im fallenden Szenario mehr wert als nach Black-Scholes, weil ihr Gamma früh am größten ist. Der 80-Put steigt von 0,21 auf 0,44, der 120-Call von 0,54 auf 0,89.
- Strikes unter 90 oder über 110 sind bei einem Basiswert, der meist zwischen 95 und 105 liegt, im fallenden Szenario mehr wert als nach Black-Scholes, die Strikes 95, 100 und 105 weniger.
- Abbildung 10.2 zeigt einen entleerten Markt mit niedriger Volatilität: Algorithmen kreuzen intern einen substanziellen Teil der Orders und bedienen den Rest zurückhaltend, sodass die Volatilität beschränkt ist.
- Abbildung 10.1 zeigt den früheren Markt mit hoher Volatilität durch viele einzelne Erreger und viele Einigungspunkte.
- Die Volatilität wird von den Algorithmen verbraucht; an die Stelle des Austauschs von Mensch zu Mensch tritt der Austausch von Algorithmus zu Algorithmus, und mit einem großen Teil der Emotion geht die Volatilität.
- Die allgemeinen Niveaus der Spread-Volatilität sind gesunken, während der Katastrophenprozess die Spread-Bewegungen genauer beschreibt als der Popcorn-Prozess.
- Vor 2003 war die Volatilität fast doppelt so hoch wie Ende 2004.
- Der Prozesswechsel und der Volatilitätsrückgang sind nicht zufällig; beide treibt die zunehmende Marktdurchdringung der Handelsalgorithmen.
- Penny-Bewegungen beseitigen die Preisfriktion und den Widerstand gegen wiederholte kleine Bewegungen; die Geduld der Algorithmen hat die Wechselwirkung so geändert, dass die beschriebenen Katastrophenbewegungen entstehen.
- Ein Maß dafür, dass der Markt in einer sehr engen Spanne liegt, kann eine Bewegung von einiger Kraft ankündigen. Zusammen mit einem guten Einstieg ist die Chance auf einen Trade mit hohem Verhältnis von Gewinn zu Risiko groß.
- Ein solches Engpass-Setup kann den Erwartungswert eines langfristigen Trendfolgesystems leicht um 10 bis 15 Cent je riskiertem Dollar erhöhen.
- In dem beschriebenen Indexregime gingen Anstiege der sektorübergreifenden Volatilität und der Korrelationen zusammen mit hohen Put/Call-Ratios tendenziell mit Erholungen der S&P-500-Futures einher. Niedrige Put/Call-Ratios und bescheidene Volatilität und Korrelationen gingen mit unterlegenen Indexrenditen einher.
- Auf Breakouts zu spielen, während Volatilität niedrig und der Markt seitlich ist, ist ein Beispiel für Fehlanpassung.
- Fallende Volatilität und fallende Korrelation sind ein Vorwarnsignal für Topping-Märkte.
- In der Topping-Phase sind Volumen und Volatilität eher zurückhaltend.
- In Märkten mit schrumpfender Volatilität bleibt man leicht zu lange in der Position.
- Renditen bei niedrigen Niveaus von Korrelation und Volatilität waren in den Backtests signifikant weniger positiv als bei hohen Niveaus.
- Range-Märkte treten häufig bei zurückhaltenderen Korrelationen auf, während die Topping-Phase zugleich zurückhaltendere Volatilität zeigt.

## Funktionsweise

- Liegen Market Maker long Gamma und der Kurs nahe am Strike, kaufen sie den Basiswert unter dem Strike und verkaufen ihn darüber. Das komprimiert die realisierte Volatilität.
- Für die Optionsinhaber ist die niedrige Volatilität das Problem, nicht das Liegen am Strike als solches. Das Liegen am Strike kann die niedrige Volatilität verursachen.

## Voraussetzungen

- Volatilität meint, wie viel Preisbewegung in einem bestimmten Zeitrahmen stattgefunden hat. Daytrader brauchen hochvolatile Märkte, weil sie am Tagesende aus der Position sind und trotzdem große Gewinne möglich sein müssen. Typischerweise kommen dafür nur bestimmte Währungsmärkte, die Aktienindizes und die Anleihemärkte infrage.
- Wer Wendepunkte in konsolidierenden Märkten handelt, braucht ebenfalls genug Volatilität, damit sich dieser Handel lohnt. In beiden Fällen muss ein Gewinn vom Zwei- bis Dreifachen des anfänglichen Risikos erreichbar sein; das ist das wichtigste Kriterium der Marktauswahl.

## Anwendung im Trading


## Regeln und Kriterien

- Ist die Volatilität über die letzten 20 Tage bescheiden, liegen die Stops näher am Einstieg, die Gewinnziele bleiben eng, und Gewinne werden aggressiver und opportunistischer mitgenommen.
- Erstes Engpass-Setup: Der Markt ist im Trend, zum Beispiel über oder unter einem gleitenden Durchschnitt oder mit hohem ADX, und läuft dann in eine enge Spanne. Die Spanne der letzten 5 Tage wird mit der Spanne der letzten 50 Tage verglichen und muss unter einen vorgegebenen Wert fallen, etwa höchstens 60 Prozent. Danach kommt eines der Einstiegssignale des folgenden Kapitels.
- Zweites Engpass-Setup: ein Inside Day, dessen Preisspanne zwischen Hoch und Tief des Vortags liegt, und der die engste Spanne der vorangegangenen X Tage hat. Ein Ausbruch in beide Richtungen ist dann typischerweise ein gutes kurzfristiges Handelsmuster.

## Risiken und Grenzen

- Wer in der hohen Volatilität verankert bleibt, setzt die Gewinnziele zu weit. In der komprimierten Volatilität erreicht der Markt sie im gehandelten Zeitrahmen nicht. Trades drehen und bleiben weit hinter den Erwartungen. Tag für Tag und Woche für Woche baut das Frustration auf.
- Aus dieser Frustration werden Positionen verdoppelt, während die Gelegenheit austrocknet. Erhebliche Verluste entstehen allein durch diese Dynamik.
- Der Wechsel von hoher zu niedriger Volatilität frustriert den aggressiven Trader.

## Beispiele

- Im Beispiel hielt diese Phase etwa vier Monate in einer Spanne von ungefähr fünf Dollar.
- Im Mai 2008, bei deutlich niedrigerem VIX als im Januar, schrumpfte die mediane 30-Minuten-Hoch-Tief-Spanne im S&P-E-Mini von 0,60 Prozent auf 0,28 Prozent. Die Märkte liefen für den aktiven Daytrader nur halb so weit.
- Liegt die durchschnittliche Tagesvolatilität bei etwa 3 Punkten, ist eine Bewegung von 4 Punkten wenig bedeutsam und kann ins Rauschen zurücklaufen. Eine Bewegung von 30 Punkten über etwa einen Monat ist vor diesem Hintergrund handelbar, und ein Tageslauf von 20 Punkten macht das Rauschen von 3 Punkten wenig bedeutsam.
- Während der Bullenmarkt weiterlief, fiel der VIX stetig und die durchschnittlichen Tagesspannen schrumpften. Maxwell fand weniger Gelegenheiten.
- Verschärft wurde das, weil Einzeltrader weniger dominant wurden: Daytrading verlor nach 2000 an Reiz für das Publikum, und der Eigenhandel sank im Gefolge des automatisierten Market Making. Mit weniger fehlgeleiteten Gegenspielern begann seine Profitabilität einen langsamen, stetigen Rückgang.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 80–97 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-007-p080-p097|S. 80–97]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 139–158 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-011-p139-p158|S. 139–158]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 72–86 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-006-p072-p086|S. 72–86]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 93–112 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-009-p093-p112|S. 93–112]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 21–40 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-002-p021-p040|S. 21–40]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 316–335 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-019-p316-p335|S. 316–335]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 131–143 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-011-p131-p143|S. 131–143]]

## Verwandte Themen
