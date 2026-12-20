---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Risikomessung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Gap Risk


## Kurzdefinition

- Gap Risk ist eine der größten Gefahren beim Bemessen von Positionen. Der Preis eines Assets ändert sich, ohne dass dazwischen gehandelt wird.

## Kernaussagen

- CPPI und der Stop-Loss können einen großen Drawdown über das Overnight-Gap oder bei ausgesetztem Handel nicht verhindern.
- Käufe von Out-of-the-Money-Optionen vor einem erwarteten Marktschluss können einen Teil dieses Risikos beseitigen.
- Ein Stop-Loss hält den unrealisierten Gewinn und Verlust nur dann im selbst gesetzten Limit, wenn der Markt offen ist, solange die Position gehalten wird.
- Das Aneinanderhängen der Front-Month-Preise erzeugt vom letzten Tag vor dem Rollover zum Rollover-Tag oft eine erhebliche Preislücke und damit im Backtest eine falsche Rendite oder einen falschen P&L.
- Black-Scholes nimmt einen stetigen Diffusionsprozess ohne Preislücken an und damit ein Delta-Rehedging in jedem Moment. Ein Gap ist eine sofortige Bewegung; es gibt keine Gelegenheit, die Position anzupassen.
- Derselbe Gap schadet einer Position mit negativem Gamma und nützt einer Position mit positivem Gamma, weil in beiden Fällen während der Bewegung nicht angepasst werden kann.
- Verkauft ein Händler einen am Geld liegenden Straddle bei Basis 100 und springt der Basiswert auf 105, arbeitet das negative Gamma gegen ihn, auch wenn die implizite Volatilität nicht steigt. Ein gleichzeitiger Anstieg der impliziten Volatilität trifft die Short-Position zusätzlich.
- Bei einem Jahr Restlaufzeit kann der Markt nach einem Gap von 100 auf 105 zurücklaufen. Bei einem Tag gehen die verkauften 100-Calls sofort tief ins Geld und wirken wie short Basiswert, jeder mit Delta 100. Der anfangs etwa delta-neutrale Straddle lässt den Händler nackt short zurück, und der Wert des Ein-Tages-Straddles steigt viel stärker als der des Ein-Jahres-Straddles.
- Das Gamma einer am Geld liegenden Option steigt gegen den Verfall und steigt auch, wenn die Volatilität sinkt. Am Geld liegende Optionen nahe dem Verfall in einem Markt mit niedriger Volatilität gehören deshalb zu den riskantesten Optionen.
- Abbildung 23-7, Straddle 100, Gap von 100 auf 105, implizite Volatilität 15 Prozent: Anstieg des Straddlewerts 4,37 bei einem Tag (von 0,63 auf 5,00, Gamma 101), 3,35 bei einer Woche (von 1,66 auf 5,01, Gamma 38), 2,13 bei einem Monat (von 3,45 auf 5,58, Gamma 18), 1,41 bei drei Monaten (von 5,98 auf 7,39, Gamma 11), 1,11 bei sechs Monaten (von 8,46 auf 9,57, Gamma 8) und 0,94 bei einem Jahr (von 11,96 auf 12,90, Gamma 5).
- Bei 25 Prozent impliziter Volatilität sind die Wertanstiege desselben Gaps kleiner: 3,96 bei einem Tag (von 1,04 auf 5,00, Gamma 61), 2,49 bei einer Woche (von 2,76 auf 5,25, Gamma 23), 1,44 bei einem Monat (von 5,76 auf 7,20, Gamma 11), 1,01 bei drei Monaten (von 9,97 auf 10,98, Gamma 6), 0,89 bei sechs Monaten (von 14,09 auf 14,98, Gamma 4) und 0,88 bei einem Jahr (von 19,90 auf 20,78, Gamma 3).
- Portfolio Insurance erlitt die größten Rückschläge am 19. und 20. Oktober 1987, als der Markt mehrfach große Gaps machte. Die stetigen Delta-Anpassungen waren unmöglich, und der Schutz kostete viel mehr als erwartet.
- Ein Jump-Diffusion-Modell nimmt Gaps in den Modellwert auf und braucht zwei zusätzliche Inputs, die durchschnittliche Sprunggröße und die Häufigkeit der Sprünge. Ohne verlässliche Schätzung können die Werte schlechter sein als die eines traditionellen Modells. Viele Händler gleichen die Schwäche lieber durch Handelserfahrung aus.
- Große Short-Positionen in am Geld liegenden Optionen nahe dem Verfall sind gefährlich, weil ein Gap im Basiswert verheerend wirken kann. Neuen Händlern wird abgeraten; auch erfahrene Händler soll ein Risikomanager in dieser Lage nicht in großer Zahl short sehen.
- Weil das Modell Gaps nicht kennt, ist beim Verkauf am Geld liegender Optionen nahe dem Verfall das Verlustrisiko aus einem Gap oft größer als der Gewinn aus dem hohen positiven Theta. Der umgekehrte Kauf kann sinnvoll sein, wenn die Optionen billig sind.
- Beispiel: drei Tage Restlaufzeit, Black-Scholes-Wert eines am Geld liegenden Calls 0,75, Marktpreis 0,65. Sind die Calls unterbewertet, sind die Puts desselben Strikes wegen der synthetischen Beziehung ebenfalls unterbewertet. Der Kauf des am Geld liegenden Straddles gewinnt, wenn der Markt nach oben oder nach unten gapt.
- Nahe dem Verfall ist das Modell auch bei den Deltas unzuverlässig, sodass keine richtige Anpassung feststeht. Käufer von Expiration Straddles geben die Delta-Neutralität oft auf und halten die Position bis zum Verfall.
- In der großen Mehrheit der Fälle tritt kein Gap ein, sodass ein einzelner Expiration Straddle eher verliert als gewinnt. Langfristig sollen die wenigen großen Gewinne die vielen kleinen Verluste überwiegen, analog zu einer Roulette-Zahl, die im Mittel nur 1 von 38 Mal trifft, aber unter ihrem theoretischen Wert von 95 Cent gekauft wird.
- Bei einem Katastrophenereignis fallen die Kurse unstetig. Stop-Loss-Orders zum Schließen der Positionen werden zu Preisen gefüllt, die viel schlechter sind als die Kurse vor dem Ereignis.
- Der Ausstieg realisiert damit den katastrophalen Verlust. Ein Stop-Loss bewahrt das Portfolio vor diesem Verlust nicht.
- Der Stop-Loss hält den Verlust nur dann in der vorgesehenen Grenze, wenn innerhalb der erwarteten Haltedauer ein Momentumregime vorliegt und die Preise weiter in die Verlustseite laufen. In einem Mean-Reversion-Regime innerhalb dieser Haltedauer holt das Halten der Position den Verlust wieder auf.
- Das stetige Modell setzt voraus, dass sich Preise stetig und ohne Sprünge ändern und dass das Portfolio stetig angepasst werden kann.
- Wertpapierkurse können sich plötzlich und unstetig ändern; deshalb ist ein Hebel von 6,22 auf Berkshire in der realen Welt unratsam.
- Im Crash vom Oktober 1987 fiel der S&P 500 an einem Tag um 23 Prozent. Bei einem Hebel von 2,0 springt der Hebel vor dem Verkauf auf 77/27 = 2,85.
- Weil in der realen Welt nicht stetig angepasst werden kann, wachsen die Gefahren mit dem Hebel schnell; das gilt besonders für den steuerlich hochgerechneten Bruch.
- Das Overnight-Risiko, die Position zu halten während der Markt geschlossen ist, ist zu berücksichtigen.
- Eröffnung und Schluss der Märkte erzeugen viel Volatilität, die die Position verkleinern kann, und in diesem Zusammenhang gehört das Halten über die Schließung dazu.
- Tausende Aktien zu kaufen und sie dann auf eine Gewinnwarnung tiefer gappen zu sehen berücksichtigt das Tail- und Gap-Risiko in der Positionsgröße nicht und kann einen lähmenden Verlust erzeugen.
- Für eine über Nacht gehaltene S&P-Futures-Position sind Worst-Case-Szenarien von Overnight-Bewegungen im aktuellen Volatilitätsregime zu prüfen.
- Diese Szenarien können eine adverse Excursion von 1 Prozent sein. Hoch gehebelt kann das lähmend sein.
- Die Größe muss das Überleben in einem solchen Worst Case sichern und nicht nur den augenblicklichen Gewinnwunsch erfüllen.
- Die Herleitung setzt stetige und glatte Änderungen des Basiswerts voraus, damit der Hedge fortlaufend angepasst werden kann. Das gilt nicht. Große Sprünge kommen vor. Aktien eines Biotech-Unternehmens springen nicht selten an einem Tag um 70 bis 80 Prozent.
- Solche Sprünge lassen sich nicht hedgen, und die Replikationsstrategie scheitert vollständig. Das Risiko wird mit anderen Optionen gehedgt. Das ist das semi-statische Hedging, das in der Praxis nötig ist. Anpassungen des BSM-Formalismus für diese Lagen (Merton 1976) ändern daran nichts.
- Wo die Stetigkeitsannahme in der realen Welt scheitert, kehrt die Richtungsabhängigkeit zurück, die sich unter den Idealannahmen weghedgen ließ.
- Die Breite eines Delta-Bands wird gewöhnlich nach dem Dollar-Risiko einer nicht hedgebaren Lücke im Basiswert gewählt, etwa eines Eröffnungssprungs. Das kann vom Vorzeichen des Gammas abhängen. Bei langem Gamma darf lockerer gehedgt werden, weil eine ungünstige Bewegung teilweise vom Gamma versichert ist.
- Das Problem dieser Ad-hoc-Wahl ist, dass die Bandbreite von der Optionsposition abhängen sollte und nicht fest sein darf. Die Methode erreicht das nur über nachträgliche Anpassungen.
- Ein Volatilitätsgeschäft wird gegen Sprünge geimpft, indem Flügeloptionen gekauft werden, wenn man kurz am Geld liegende Optionen ist. Ist man lang Optionen, will man das Exposure in Sprüngen.
- Den schlimmsten Fall nicht nach dem schlimmsten bisherigen Ereignis beurteilen. Wer Volatilität verkauft, erhält einen Teil der Prämie als Versicherungsprämie für Ereignisse, die noch nie eingetreten sind.
- Kommt die ganze Bewegung in einem Sprung, hängt der Gewinn davon ab, wann er fällt. Beim am Geld liegenden Call ist das Delta größer als 0,5, wenn der Sprung am ersten Tag kommt, und gleich 0,5, wenn er unmittelbar vor dem Verfall kommt. Die Gewinndifferenz ist die Deltadifferenz mal S(T) minus S(0), Gleichungen 7.2 und 7.3.
- Der Short-Call schneidet beim Sprung am ersten Tag besser ab, weil der Hedge dann mehr Aktien long ist.
- Die Senkung der Gewinnstreuung durch häufigeres Hedgen gilt, wenn der Basiswert einem Diffusionsprozess folgt. Bei Sprüngen lässt sich das Problem durch häufigeres Hedgen nicht mildern. Manche Risiken lassen sich nicht weghedgen.

## Funktionsweise

- Die Preis-Rückanpassung addiert q(T+1) minus p(T+1) zu jedem Preis am oder vor T, sodass die Änderung von T nach T+1 gleich p(T+1) minus p(T) ist; die Rendite auf der angepassten Reihe ist dann (p(T+1) minus p(T)) geteilt durch (p(T) plus q(T+1) minus p(T+1)) und nicht durch p(T).
- Die Rendite-Rückanpassung multipliziert jeden Preis am oder vor T mit q(T+1)/p(T+1) und macht damit die Rendite richtig und den P&L falsch.

## Voraussetzungen

- Wirksam ist er ohne Overnight-Positionen oder in Währungen und manchen Futures, deren elektronischer Markt außer an Wochenenden und Feiertagen immer offen ist.

## Anwendung im Trading

- Devisen werden zumindest fünf Tage die Woche von Sonntag 17:00 Uhr ET bis Freitag 17:00 Uhr ET gehandelt, ET als EDT oder EST, also GMT minus 4 oder GMT minus 5; deshalb lassen sich Stops dort sinnvoll einsetzen.

## Regeln und Kriterien


## Risiken und Grenzen

- Ist ein Markt lange geschlossen, sind Stop-Losses nutzlos, weil der Markt bei der Wiedereröffnung nach oben oder unten gappen kann.
- Gapt der Preis bei der Wiedereröffnung, kann der Stop zu einem viel schlechteren Preis ausgeführt werden, als der maximal erlaubte Verlust vorschreibt.
- Optionskäufe, die dieses Risiko beseitigen, können teuer sein und lohnen nur für erwartete Marktschließungen.
- Preis-Rückanpassung kann in der fernen Vergangenheit negative Preise erzeugen; ein additives Konstanten-Offset auf alle Preise verhindert das, erschwert aber die Renditerechnung.
- In extremen Umständen ist ein Stop-Loss auch bei geöffnetem Markt nutzlos, wenn alle Liquiditätsanbieter ihre Liquidität gleichzeitig zurückziehen.
- Beim Flash Crash am 6. Mai 2010 mussten Market Maker in Zeiten von Marktstress nur ein Gebot von 0,01 US-Dollar halten, die sogenannte Stub Quote (Arnuk und Saluzzi, 2012).
- Eine Verkaufs-Stop-Order auf Accenture, ein Unternehmen mit einem Umsatz von mehreren Milliarden US-Dollar, wurde an diesem Tag zu 0,01 US-Dollar je Aktie ausgeführt.
- Stops sind dem Gap Risk ausgesetzt und können das Abwärtsrisiko trotzdem begrenzen.
- Der Markt steigt und fällt nicht immer geordnet. Es gibt Tage, an denen die Eröffnungskurse vieler Aktien mehrere Punkte über oder unter dem Vortagsschluss liegen.
- Bei einer solchen Gap-Eröffnung können Portfolio-Versicherer die Futures möglicherweise nicht so verkaufen oder zurückkaufen, wie es die Formel vorschreibt.
- Wer nackte Calls auf eine Aktie verkauft, die zum Übernahmeziel wird und am nächsten Morgen 50 Dollar höher eröffnet, muss trotzdem liefern.
- Ein geschriebener Put kann am nächsten Tag in einen Marktcrash laufen, ein geschriebener Call in eine plötzliche Übernahme.
- Die meisten Futures haben Tageslimits, über die der Preis nicht hinaus darf. Sie sollen hysterische Bewegungen unterbrechen und Zeit zum Überdenken geben.
- Eine Folge von Limit-Tagen ist sehr belastend, wenn ein verlierender Trader feststeckt, nicht herauskommt und sein Konto zerrieben wird.
- Die Globalisierung der Futures-Märkte hat viele Notausgänge geschaffen, über die ein Trade anderswo glattgestellt werden kann. Ein vorsichtiger Trader sucht diese Ausgänge, bevor er sie braucht.
- Schlechte Nachrichten nach Börsenschluss können die Aktie am nächsten Morgen tief unter dem Stop eröffnen. Die Vorbörsenkurse zeigen dann massiven Slippage. Das ist selten, kommt aber vor.
- Neue und fortgeschrittene Trader nehmen den Verlust. Nur kalt disziplinierte Profis haben eine zusätzliche Option: den Stop ziehen und die Aktie als Daytrade behandeln, der zum ersten Tick des Morgens gekauft wurde.
- Eröffnungslücken werden oft von Rückprallern gefolgt und geben beweglichen Tradern die Chance auf einen kleineren Verlust. Das geschieht nicht immer. Die Technik kann den Verlust vergrößern statt verkleinern. Die meisten Trader sollen sie nie benutzen.
- Vor dem Schluss muss die Position draußen sein. Die beschädigte Aktie kann heute zurückprallen, morgen kommen wahrscheinlich weitere Verkäufer und drücken sie tiefer. Der Rückprall darf keine falsche Hoffnung auf eine Umkehr wecken.
- In Aktien mit kleinem Float oder dünnem Markt werden zwischen den Umsätzen große Bruchteile oder ganze Punkte übersprungen, bei sehr kleiner Stückzahl und weiten Schwüngen. Stop-Orders lassen sich dort nicht immer befriedigend ausführen.
- Ein Stop bei 70 kann in solchen Aktien bei 69 oder 68 ausgeführt werden, in sehr schlechten Märkten bei 65.
- Man ist dort den Sponsoren und dem Specialist weitgehend ausgeliefert. Der Specialist steht für den Broker im Crowd, weil der Broker nicht an einem Posten nur auf den Stop achten kann.
- Führende Aktien überspringen viel seltener große Bruchteile oder Punkte. Dort liegt die Ausführung am Stop-Preis oder sehr nahe daran, und Ein- und Ausstieg liegen nahe am letzten Umsatz.
- Aktien mit sehr dünnem Markt werden nicht leerverkauft. Sie können an einem Morgen mehrere Punkte über dem Schluss des Vorabends eröffnen, und die Stop-Orders werden dann zu viel höheren Kursen ausgeführt als vorgesehen.
- Dynamisches Hedging ist nicht verlässlich. Es muss mit statischem Hedging durch andere Optionen verbunden werden. Nur diese Verbindung gleicht die Risiken aus Sprüngen aus.

## Beispiele

- Wer Positionen über das Wochenende hält und den Euro Stoxx 50 short ist, kann einen Short nicht decken, wenn die EZB am Wochenende zusagt, die Schulden Italiens und Spaniens zu monetarisieren. Der Index würde am Montag stark eröffnen, möglicherweise außerhalb des Stops.
- Am Samstag, dem 16. März 2013, vereinbarten Eurogruppe, EZB und IWF Hilfe für Zypern zur Rekapitalisierung der Banken. Zypern stimmte einer einmaligen Abgabe von 10 Prozent auf Einlagen zu. Die Vereinbarung wurde später geändert.
- Wer über dieses Wochenende den Euro Stoxx long war, sah am Montag eine sofortige Eröffnungslücke von 2,3 Prozent nach unten. Abbildung 2.2 zeigt den 15. bis 18. März 2013.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 58–77 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-004-p058-p077|S. 58–77]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]
- The New Trading For a Living.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-015-p267-p286|S. 267–286]]
- The New Trading For a Living.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-018-p324-p343|S. 324–343]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-019-p343-p362|S. 343–362]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-020-p362-p381|S. 362–381]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 381–400 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-021-p381-p400|S. 381–400]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 335–354 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-020-p335-p354|S. 335–354]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 20–31 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-002-p020-p031|S. 20–31]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 127–130 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-010-p127-p130|S. 127–130]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 131–143 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-011-p131-p143|S. 131–143]]

## Verwandte Themen
