---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Systementwicklung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Survivorship Bias


## Kurzdefinition

- Survivorship Bias heißt, das heutige Anlageuniversum zu verwenden und damit zu ignorieren, dass Unternehmen auf dem Weg pleitegingen und Titel delisted wurden.
- Survival Bias entsteht, wenn Forscher vom heutigen Universum börsennotierter Firmen ausgehen und die Strategien rückwärts testen und damit Firmen ausschließen, die in der Periode gescheitert sind.

## Kernaussagen

- Survivorship Bias wirkte in der Behauptung, ein Stop-Loss senke immer die Performance von Mean-Reversion-Strategien.
- Reihen, die von Mean Reversion zu Momentum wechseln, erscheinen nicht im Katalog, weil gescheiterte Backtests nicht aufgenommen wurden.
- Jede erfolgreich gebacktestete Mean-Reversion-Strategie trägt diesen Bias und zeigt bei aufgezwungenem Stop-Loss niedrigere Performance.
- Genauer gilt: ein Stop-Loss senkt die Performance von Mean-Reversion-Strategien, solange die Preise mean-reverting bleiben, und verbessert sie, wenn die Preise das Regime wechseln und zu trenden beginnen.
- Die Behauptung, ein Stop-Loss senke immer die Performance, entstand, weil der Katalog nur Strategien enthält, die im Backtest mean-reverting geblieben sind; Wendereihen zum Momentum fehlen, da gescheiterte Backtests nicht aufgenommen wurden.
- Ein Stop über dem maximalen Intraday-Drawdown des Backtests hätte im Testzeitraum nie ausgelöst, die durch den Bias geprägte Backtest-Performance also nicht verändert, und kann ein späteres Black-Swan-Ereignis trotzdem am Ruin hindern.
- Survivorship Bias war in den frühen Studien zur Publikumsfonds-Performance ein erhebliches Problem.
- Bis 2012 hatten nur 51 Prozent der aktiv verwalteten Fonds die vorangegangenen zehn Jahre überlebt.
- Malkiel (1995) gehörte zu den ersten umfassenden Studien, die Survivorship Bias berücksichtigten, und fand, dass Aktienfonds von 1971 bis 1991 ihre Benchmarks in der Summe sowohl nach als auch vor Verwaltungskosten untertrafen.
- Morningstar berichtete Ende 2012 nach Bereinigung um Survivorship Bias, dass über 80 Prozent der Large-Blend-Fonds ihre Benchmarks über 3, 5, 10 und 15 Jahre untertrafen.
- Bhardwaj, Gorton und Rouwenhorst (2013) finden nach Bereinigung um Survivorship- und Backfill-Bias bei 930 CTAs von 1994 bis 2012 nur 1,8 Prozent jährliche Überschussrendite über Treasury Bills, nicht signifikant von null verschieden.
- Lack schätzt nach Abzug der Funds-of-Funds-Gebühren und nach Survivorship- und Backfill-Bias, dass Anleger von 1998 bis 2010 zusammen 308 Milliarden Dollar verloren, während die Branche 324 Milliarden Dollar Gebühren verdiente.
- Die durchschnittliche Lebensdauer eines Hedgefonds lag bei etwa fünf Jahren.
- Von schätzungsweise 7.200 Hedgefonds im Jahr 2010 schlossen 775 im Jahr 2011, 873 im Jahr 2012 und 914 im Jahr 2013, sodass innerhalb dieser drei Jahre rund ein Drittel verschwand.
- Nur 60 bis 75 Prozent der Venture-Capital-Fonds haben mehr als zehn Jahre überlebt.
- Shumway und Warther (1997) führen die Small-Cap-Anomalie wahrscheinlich auf einen Fehler bei der Behandlung fehlender Daten delisteter Aktien zurück, die überwiegend Small Caps waren.
- Kothari, Shanken und Sloan (1995) halten die Fama-French-Befunde für anfällig gegenüber einem möglichen Sample-Selection-Bias und finden mit einer anderen Datenquelle keinen signifikanten positiven Zusammenhang zwischen Buch zu Markt und Durchschnittsrendite.
- Der Ausschluss gescheiterter Firmen hat offenkundig negative Folgen für die gemessenen Renditen und kann die Rendite des Schemas überzeichnen.
- Besonders anfällig sind Schemata, die Firmen mit hohem Pleiterisiko wählen.
- Märkte mit langer Historie und ohne systematisch geänderte Risikoaversion, Damodaran nimmt den US-Markt als Beispiel, sind Survivor-Märkte. Hätte man 1928 in die zehn größten Aktienmärkte der Welt investiert, die USA darunter, hätten bis 2010 nur wenige andere Märkte eine so hohe Prämie erzielt wie der US-Markt.
- Manche dieser Märkte, etwa Österreich, hätten über 1928 bis 2010 wenig oder sogar negative Renditen gebracht.
- Der Survivor Bias lässt historische Prämien für Märkte wie die USA größer ausfallen als die erwarteten Prämien, selbst wenn Anleger rational sind und Risiko in die Preise einrechnen.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Überlebensbereinigte historische Daten zu vernünftigen Preisen gibt es bei csidata.com, das eine Liste delisteter Aktien liefert. Weitere Anbieter sind kibot.com, tickdata.com und crsp.com.
- Eigene bereinigte Daten entstehen, indem jeden Tag die historischen Preise aller Aktien eines Index gespeichert werden.
- Fehlen solche Daten, lässt sich der Schaden begrenzen, indem nur etwa die jüngsten drei Jahre Historie gebacktestet werden.

## Regeln und Kriterien

- Die erste Frage an eine solche Strategie ist, ob die Aktiendatenbank frei von Survivorship Bias ist, also Aktien enthält, die seither delisted wurden.
- Erwähnt der Autor nicht ausdrücklich, dass die Daten delistete Aktien enthalten, ist von Survivorship Bias auszugehen, und die Rendite ist wahrscheinlich aufgebläht.
- Bei einem reinen Long-Modell ist zu prüfen, ob die Daten frei von Survivorship Bias sind.
- Deshalb wird der Stop-Loss größer gewählt als der maximale Intraday-Drawdown des Backtests.

## Risiken und Grenzen

- Survivorship Bias ist die erste der sieben Sünden des quantitativen Investierens bei Luo et al. 2014, und die meisten in Zeitschriften veröffentlichten Arbeiten begehen solche Grundfehler routinemäßig.
- Der Bias ist für mean-revertierende Long-only-Aktienstrategien gefährlicher als für mean-revertierende Long-Short- oder Short-only-Strategien.
- Er bläht den Backtest einer Long-only-Strategie auf, die erst tief kauft und dann hoch verkauft, und er drückt den Backtest einer Short-only-Strategie, die erst hoch verkauft und dann tief kauft. Aktien, die auf null fielen, hätten short sehr gut abgeschnitten, fehlen in den verzerrten Daten aber.
- Bei mean-revertierenden Long-Short-Strategien haben die beiden Effekte entgegengesetzte Vorzeichen. Die Aufblähung der Long-Seite überwiegt meist die Abwertung der Short-Seite, sodass die Gefahr kleiner, aber nicht beseitigt ist.
- Für Momentum-Modelle ist der Bias weniger gefährlich. Der profitable Short-Momentum-Trade fehlt in den verzerrten Daten tendenziell, und die Backtest-Rendite wird dadurch gedrückt.
- Die Aktienmodelle in diesem Buch nutzen Daten mit Survivorship Bias, weil Daten ohne diesen Bias umständlicher und teurer zusammenzustellen sind.
- Die Hoffnung ist, dass die Ergebnisse zumindest für das letzte Jahr oder die letzten zwei nicht zu unrealistisch sind.
- Ein Neu-Backtest auf biasfreien Daten muss beachten, dass der gewählte Index, typischerweise der S&P 500, seine Zusammensetzung über die Historie ändert; nötig ist eine Datenbank der historischen täglichen Indexzusammensetzungen.
- Das im Buy-on-Gap-Backtest verwendete Universum ist der S&P 500, aber eines mit Survivorship Bias.
- Survivorship Bias gehört zu den Backtest-Fallstricken, die Live-Handelsergebnisse deutlich von den Backtests abweichen lassen.
- Survivorship Bias ist für mean-revertierende Long-only-Aktienstrategien gefährlicher als für Long-Short oder Short-only: er bläht den Long-only-Backtest, der tief kauft und hoch verkauft, und drückt den Short-only-Backtest, weil die auf null gelaufenen Titel fehlen.
- Bei mean-revertierenden Long-Short-Strategien wirken die Effekte entgegengesetzt, die Aufblähung der Long-Seite überwiegt aber meist die Drückung der Short-Seite, die Gefahr ist kleiner, aber nicht beseitigt.
- Die Aktien-Backtests dieses Kapitels verwenden Daten mit Survivorship Bias, weil biasfreie Daten umständlicher und teurer zu beschaffen sind.
- Ein Nachbau auf biasfreien Daten muss die wechselnde Zusammensetzung des Index abbilden, typisch des S&P 500, und braucht die historischen täglichen Indexzusammensetzungen.
- Die historische Prämienmethode unterstellt zusätzlich, dass die Risikoprämien der Anleger sich über die Zeit nicht geändert haben und das durchschnittliche Risiko der Marktanlage stabil blieb. Diese Annahme hält Damodaran für schwer haltbar. Der Ausweg über einen kürzeren Zeitraum scheitert an den dann unannehmbar hohen Standardfehlern.

## Beispiele

- Im Extremfall kauft das Modell die eine Aktie, die am Vortag am stärksten gefallen ist, und hält sie für immer. Live läuft das meist schlecht, weil das Unternehmen oft in die Insolvenz geht und die Position zu 100 Prozent verloren ist.
- Enthält die Historie nur Aktien, die bis heute überlebt haben, kann der Backtest ausgezeichnet aussehen: Gekauft wurde eine stark geschlagene Aktie, die danach überlebte, obwohl dieses Überleben im Live-Handel nicht vorhersehbar war.
- Eine einfache Buy-low-sell-high-Strategie kauft zu Jahresbeginn die zehn am niedrigsten bepreisten Aktien und hält sie ein Jahr. Der Backtest für 2001 zeigt 388 Prozent Rendite.
- Enthält die Datenbank nur Aktien, die bis heute überlebt haben, wählt die Strategie wahrscheinlich genau die glücklichen Überlebenden, die Anfang 2001 sehr billig waren. Mit diesem Rückblick sind 388 Prozent erreichbar.
- Enthält die Datenbank delistete Aktien, wählt die Strategie wahrscheinlich diese Titel, mit einem Verlust von fast 100 Prozent. Dieser Verlust wäre die realisierte Rendite gewesen, hätte man die Strategie 2001 gehandelt. Die 388 Prozent sind eine aufgeblähte Backtest-Rendite, die sich nie realisieren lässt.
- Kauft ein Modell die Aktie mit dem größten Vortagesverlust und hält sie für immer, führt das live oft in den Bankrott und zu 100 Prozent Verlust; ohne delistete Titel kauft der Backtest nur spätere Überlebende und kann exzellent aussehen, obwohl das Überleben live nicht vorhersehbar war.
- Eine Strategie, die zu Jahresbeginn die 10 billigsten Aktien kauft und ein Jahr hält, zeigt für 2001 einen Backtest von 388 Prozent; ohne delistete Titel sind das die glücklichen Überlebenden, mit ihnen entstünde fast 100 Prozent Verlust, und die 388 Prozent sind nie realisierbar.
- Empfiehlt das Schema Aktien mit sehr negativen Gewinnen, weil sie am ehesten von einer Wende profitieren, gehen manche dieser Firmen pleite, und wer sie weglässt, überzeichnet die Rendite der Strategie.
- Im Kurs-Gewinn-Portfoliotest 1988 bis 1992 wurde Aktien, die pleitegingen oder delisted wurden, eine Rendite von minus 100 Prozent zugewiesen.

## Unterschiedliche Quellenpositionen

- Genauer senkt der Stop-Loss die Performance nur, solange die Preise mean-reverting bleiben, und verbessert sie, wenn ein Regimewechsel zum Trend einsetzt.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 58–77 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-004-p058-p077|S. 58–77]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-010-p172-p191|S. 172–191]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 58–77 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-004-p058-p077|S. 58–77]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 248–267 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-014-p248-p267|S. 248–267]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 305–324 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-017-p305-p324|S. 305–324]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 324–343 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-018-p324-p343|S. 324–343]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 343–362 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-019-p343-p362|S. 343–362]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 362–381 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-020-p362-p381|S. 362–381]]

## Verwandte Themen
