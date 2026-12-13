---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsmessung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Volatilitätsregime


## Kurzdefinition


## Kernaussagen

- Die Finanzkrise 2008 führte zu sinkender durchschnittlicher Marktvolatilität und zu häufigeren plötzlichen Ausbrüchen, darunter der Flash Crash im Mai 2010 und die Herabstufung der US-Bonität im August 2011.
- Mean-Reversion-Strategien gedeihen bei einem hohen, aber konstanten Volatilitätsniveau. Der Gesamteffekt war ein allgemeiner Rückgang ihrer Gewinne.
- Zuvor waren die durchschnittlichen Tagesumsätze um 50 Prozent eingebrochen, und Retail-Handel sowie der Besitz von Stammaktien gingen besonders zurück, nach Durden 2012.
- Das Streudiagramm von ES gegen VX zeigt zwei Hauptregime, 2004 bis Mai 2008 und August 2008 bis 2012.
- Im zweiten Regime ist die Volatilität bei gegebenem Aktienindexstand deutlich niedriger; der Markt ist seither weniger volatil.
- Die Spannweite der Volatilitäten ist im zweiten Regime größer, es gibt also Tage mit extremerer Volatilität als zuvor.
- Kürzere Abschnitte können Übergangsregime sein und werden ignoriert.
- Das zweite Regime reicht bis zum Zeitpunkt des Schreibens.
- Um die Finanzkrise 2008 ändern VIX und seine Futures das Regime, was den Leistungssprung der VX-Kalenderspread-Strategie um Oktober 2008 erklären kann.
- Momentumtrends wechseln von niedriger Volatilität mit relativ seltenen Momentumumkehren zu hoher Volatilität mit relativ häufigen Momentumumkehren.
- Ein System, das die Art der künftigen Momentumzyklen vorwarnt, gibt es nicht, ebenso wenig eines, das im Voraus eine Handelsspanne oder einen beständigen Trend anzeigt.
- Gelegentlich werden die Indikatoreinstellungen an die jüngste Momentumvolatilität angepasst.
- Ändern Trendgeschwindigkeit und Volatilität und sind die früher besten Einstellungen nach einigen Momentumzyklen nicht mehr optimal, kann die Lookback-Periode verkürzt oder vergrößert werden.
- Für volatile und für ruhige Märkte werden keine getrennten Momentumregeln verwendet, weil unbekannt ist, welche Marktart bevorsteht.
- Es wird Perioden geben, in denen sich Marktvolatilität und Momentumzyklen ändern und die bisher genutzten Indikatoreinstellungen deutlich weniger nützlich sind.
- Ob sich Volatilität und Momentumzyklen künftig ändern, lässt sich nie wissen; anzunehmen ist, dass sie fortbestehen.
- Dieselben Einstellungen blieben über die Monate nach dem Beispiel nützlich, bis ein stärkerer Aufwärtstrend mit kleineren Korrekturen die bisherige Zonenreaktion veränderte.
- Eine lineare Regression oder ein Johansen-Test auf der Mischung der Regime 2004 bis Mai 2008 und August 2008 bis 2012 wäre ein Fehler; geschätzt wird nur das zweite Regime.
- Die Regressionskoeffizienten werden nur auf den ersten 500 Tagen nach August 2008 geschätzt.
- Die ES-VX-Mean-Reversion-Strategie war um die Herabstufung der US-Bonität durch Standard & Poor's besonders profitabel.
- Die Apple-Logpreis-Range scheint von 2000 bis 2001 volatiler zu werden, nach 2002 auf ein stabiles Niveau zu fallen und am Reihenende wieder etwas zu steigen.
- Ein Zwei-Regime-TWACD trennt die tägliche Range am 70. Perzentil 0,04753: unterhalb folgt die Innovation einer Weibull-Verteilung mit Form 2,2756, oberhalb mit Form 2,7119.
- Der Hauptunterschied der beiden Regime liegt im Formparameter der Weibull-Verteilung; die Durationgleichung ψi = 0,0013 + 0,1539 xi−1 + 0,8131 ψi−1 ist beiden Regimes gemeinsam.
- Die Umstellung auf das Dezimalsystem senkt die Volatilität von Apple, weil die erwartete tägliche Range vor der Intervention höher ist und γ̂ = 0,0011 positiv und auf dem 1-Prozent-Niveau signifikant ist.
- Für Asset-Renditen betrachtet der Text Markov-Switching-Modelle mit Volatilitätswechsel, hier zwei Zustände mit unterschiedlichen Risikoprämien und unterschiedlicher GARCH-Dynamik.
- McCulloch und Tsay (1994b) behandeln den Fall, in dem die Volatilität innerhalb jedes Zustands über die Zeit konstant ist.
- Im GE-Beispiel von 1926 bis 1999 erscheinen die Differenzen der Posterior-Mittel der Volatilitätsparameter zwischen den Zuständen unsignifikant, die Posterior-Verteilungen zeigen aber unterschiedliche Merkmale.
- Der Persistenzparameter αi1 + αi2 von Zustand 1 erreicht häufig die Grenze 1,0, der von Zustand 2 nicht; die erwarteten Dauern der beiden Volatilitätszustände liegen bei etwa 11 und 9 Monaten.
- Das einfache GARCH-M erzeugt eine glattere Volatilitätsreihe mit niedrigeren geschätzten Volatilitäten als das zweistufige Markov-Switching-GARCH-M; beide Reihen folgen dem Muster der quadrierten Logrenditen.
- Die Zweipunkt-Normalmischung kann zwei Volatilitätsregime definieren: ein gewöhnliches Regime, das die meiste Zeit gilt, und ein Stressregime mit kleiner Wahrscheinlichkeit 1 − p, indem k2 groß gegen k1 und p groß gewählt wird.
- Bedingt auf die Mischvariable W = w ist die Kovarianzmatrix wΣ. Ein großer Wert von W hebt also die Varianzen aller Komponenten gemeinsam.
- W lässt sich als Schock aus neuer Information lesen, der die Volatilitäten aller Aktien trifft. Die Idee trägt von zwei auf k Punkte.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Lineare Regression und Johansen-Test dürfen nicht auf der Mischung beider Regime geschätzt werden.
- Die Regression wird nur auf den ersten 500 Tagen nach August 2008 geschätzt.

## Risiken und Grenzen

- In langen Phasen niedriger Volatilität soll der Trader noch vorsichtiger sein. Wirken die letzten 500 Handelstage zahm, rund zwei Jahre bei etwa 252 Handelstagen im Jahr, unterschätzt der Blick auf die schlechtesten Tage den möglichen Verlust.
- Dann werden extreme historische Tage herangezogen, etwa der Oktober 1987, das Japan-Erdbeben 2011 und die Herabstufung der USA, weil diese Verluste im gewöhnlichen VaR und im Stresstest der ruhigen Phase fehlen können.

## Beispiele

- Die Posterior-Mittel lauten in Zustand 1 α10 = 2,070, α11 = 0,844 und α12 = 0,033, in Zustand 2 α20 = 2,740, α21 = 0,869 und α22 = 0,068.
- Die Differenzen der Posterior-Mittel sind α20 − α10 = 0,670 bei Standardfehler 1,608, α21 − α11 = 0,026 bei 0,050 und α22 − α12 = −0,064 bei 0,043.
- Für die monatlichen S&P-500-Logrenditen von 1962 bis 2004 liegen die geschätzten Volatilitätsreihen des stochastischen Volatilitätsmodells mit und ohne Leverage-Effekt sehr nah beieinander.
- Im August 2011 fiel der Aktienmarkt stark, Risk-on-Assets liefen schlecht und der Dollar begann zu steigen. Die Volatilität war sehr hakelig und schwer zu lesen, am Aktienmarkt, im Devisenmarkt und am Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-037-p685-p704|S. 685–704]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 77–96 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-002-p020-p039|S. 20–39]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]

## Verwandte Themen
