---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/15 - Intermarket-Analyse/15 - Intermarket-Analyse|15 - Intermarket-Analyse]]"
weitere_hauptthemen: []
unterthema: "Risikoindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Volatilitätsindex


## Kurzdefinition


## Kernaussagen

- Der VIX-Index ist mean-reverting und im ADF-Test mit 99 Prozent Sicherheit stationär.
- VX ist der Future auf den VIX an der Futures-Börse der CBOE, der CFE.
- Die back-adjustierten Front-Month-Preise von VX mean-reverten laut ADF definitiv nicht und fallen außerhalb weniger Spitzen unaufhaltsam.
- Mean Reversion der VX-Preise zeigt sich erst nach den Spitzen um den 20. November 2008 in der Kreditkrise, den 20. Mai 2010 nach dem Flash Crash und den 3. Oktober 2011.
- Der Unterschied zwischen VIX und dem Front-Month-VX ist vollständig die Roll-Rendite.
- VX war etwa drei Viertel der Zeit in Contango, und die durchschnittliche Roll-Rendite ist annualisiert minus 50 Prozent (Simon und Campasano, 2012).
- Dieses Contango ist der Grund, warum eine Momentum-Strategie auf VX ziemlich gut funktioniert.
- VIX ist kein gehandelter Basiswert, deshalb gilt Gleichung 5.7 für den VX-Future nicht, und die Log-Preise der VX-Futures gegen die Restlaufzeit liegen nicht auf einer Geraden.
- VX-Kalenderspreads sind mean-reverting, obwohl der VX-Future selbst nicht mean-reverting ist; die Formeln von Dupoyet, Daigler und Chen 2011 erklären das nicht.
- Ein ADF-Test auf dem Verhältnis Back zu Front von VX zeigt Stationarität mit 99 Prozent Wahrscheinlichkeit.
- Volatilität ist mit dem Aktienindex antikorreliert: fällt der Markt, steigt die Volatilität stark, und in geringerem Maß gilt das auch umgekehrt.
- Ein Punkt Bewegung im VX-Future entspricht 1.000 Dollar.
- Die Rollrendite von VX kann bis minus 50 Prozent annualisiert betragen.
- VX ist mit ES hoch antikorreliert, der Korrelationskoeffizient der Tagesrenditen erreicht minus 75 Prozent.
- Die Rollrendite von ES beträgt nur etwa 1 Prozent annualisiert, deshalb hat ES fast dieselben Renditen wie der Basiswert.
- Einen Optionskorb zu halten, der den VIX nachbildet, ist sehr teuer, und kein ETF-Sponsor tut das.
- Gleichung 5.7 gilt für VX nicht, die Forward-Preise liegen nicht auf einer Geraden, und die Rollrendite wird als Preisdifferenz zwischen VIX und VX geteilt durch die Zeit bis zur Fälligkeit gemessen.
- Ist der Frontkontrakt teurer als der Spot, ist die Rollrendite negativ.
- In Kapitel 5 lieferte die Kointegration von VX und ES eine Mean-Reversion-Strategie; hier werden der große Rollrendite-Betrag von VX, der kleine von ES und die Antikorrelation für eine Momentum-Strategie genutzt.
- Der VIX, der Index der impliziten Volatilität, wurde als führender Risikoindikator für die Rendite des nächsten Tages getestet.
- Führende Risikoindikatoren sagen voraus, ob die nächste Periode riskant wird; allgemeine Risikoindikatoren fallen nur mit der riskanten Phase zusammen.
- Es gibt keinen Risikoindikator für alle Strategien: Was für eine Strategie riskant ist, kann für eine andere hoch profitabel sein.
- Nach Multiplikation der Preise lautet die Regression ES mal 50 gleich minus 0,3906 mal VX mal 1.000 plus 77.150 Dollar, bei einer Residual-Standardabweichung von 2.047 Dollar.
- Das Portfolio long 0,3906 VX und long ein ES soll stationär sein.
- Die Bollinger-ähnliche Strategie auf diesem Portfolio erzielt vom 29. Juli 2010 bis zum 8. Mai 2012 12,3 Prozent annualisiert und eine Sharpe Ratio von 1,4 und war um die Herabstufung der US-Bonität besonders profitabel.
- Eine andere Strategie auf VX gegen ES nutzt nicht die Mean Reversion des Spreads und wird als Momentum-Strategie behandelt.
- Im Regime ab August 2008 ist die Volatilität bei gegebenem Indexstand niedriger als 2004 bis Mai 2008, die Spannweite der Volatilitäten aber größer.
- Es gibt keinen Risikoindikator für alle Strategien: eine für die eine Strategie riskante Phase kann für eine andere hochprofitabel sein.
- Die Buy-on-Gap-Aktienstrategie hatte vom 11. Mai 2006 bis 24. April 2012 etwa 8,7 Prozent annualisierte Durchschnittsrendite und eine Sharpe Ratio von 1,5. Lag der VIX des Vortags über 35, einer üblichen Schwelle für hochriskante Phasen, stieg die annualisierte Tagesrendite auf 17,2 Prozent bei einer Sharpe Ratio von 1,4; die Strategie profitiert von diesem Risiko.
- Die FSTX-Opening-Gap-Strategie hatte vom 16. Juli 2004 bis 17. Mai 2012 etwa 13 Prozent annualisierte Durchschnittsrendite und eine Sharpe Ratio von 1,4. Bei VIX über 35 am Vortag fielen sie auf 2,6 Prozent und 0,16; der VIX sagt, am Folgetag nicht zu handeln.
- Führende Risikoindikatoren sagen das Risiko der nächsten Periode voraus, gewöhnliche Risikoindikatoren sind nur gleichzeitig mit der riskanten Periode.
- Neben dem VIX werden der TED Spread, der Hochzins-ETF HYG, der mexikanische Peso MXN sowie die ETFs ONN und OFF als mögliche führende Indikatoren genannt.
- ONN steigt in Risk-on-Stimmung und hält einen Korb riskanter Assets, OFF ist das Spiegelbild; ein hoher OFF kann ein guter führender Indikator sein. Zum Zeitpunkt des Schreibens hatten diese ETFs nur etwa sieben Monate Historie, zu wenig, um Vorhersagekraft zu bestätigen.
- In der europäischen Schuldenkrise 2011 reagierte der MXN besonders empfindlich auf schlechte Nachrichten, obwohl die mexikanische Wirtschaft gesund blieb; Kommentatoren sahen ihn als Stellvertreter für riskante Assets insgesamt.
- Auf kurzen Skalen ist eine plötzliche große Orderflow-Änderung ein führender Indikator: negativ bei Aktien, Rohstoffen und riskanten Währungen, positiv bei US-Treasuries, USD, JPY oder CHF, bevor die Information sich weiter verbreitet.
- Weil Paniken selten sind, ist der Test dieser Indikatoren anfällig für Data-Snooping-Bias, und kein Finanzindikator sagt natürliche Katastrophen voraus; der höherfrequente Orderflow könnte der nützlichste sein.
- Der Volatilitätsindex eines Marktes ist selbst zu einem Finanzinstrument geworden.
- Der von der Chicago Board Options Exchange erstellte VIX wird seit dem 26. März 2004 als Future gehandelt.
- Der VIX der CBOE ist eine implizite Volatilität.
- Der VIX nutzt den S&P 500 als Referenz und wird aus verschiedenen Strikes der impliziten Volatilität mit einem Monat Laufzeit hochgerechnet. Er beobachtet die Änderung der impliziten Volatilität des S&P 500. Der Spot, Ticker VIX Index, wird täglich als relativer Vergleich zur Aktienperformance beobachtet.
- Bei großen Verkäufen kann der VIX in wenigen Tagen von den mittleren Zehnern auf 30 steigen. VIX-Optionen sind dann starke Hedges, und viele Händler nutzen den VIX als asymmetrischen Hedge, besonders in Optionen.
- VIX-Futures und VIX-Optionen bergen große Verluste, wenn man das Produkt nicht kennt, und sind mit äußerster Vorsicht zu nutzen. Ein Optionshintergrund ist besonders bei VIX-Optionen nötig.
- VIX-Futures handeln typischerweise in Contango. Basisgeschäfte kaufen einen Future und verkaufen einen anderen Monat, mit der Idee, dass die Basis enger oder weiter wird, und vereinnahmen zusätzlich Carry.
- Bei scharfem Ausverkauf und Spike des VIX-Spot handeln die Futures typischerweise in Backwardation, in Erwartung, dass der Spot schließlich zurückkommt.
- VIX-Optionen sind sehr liquide. Sie sind die implizite Volatilität des gehandelten Kurvenabschnitts, also die Volatilität der Volatilität, und eine stärkere Sicht auf Kurtosis und Skew, die in beide Richtungen sehr aggressiv laufen kann, Abbildung 8.5.
- Weitere Indizes: V2X für den Euro Stoxx, im Fragment als Euro Stoxx 500 Volatility Index bezeichnet, VXN für den Nasdaq, VXD für den DJIA, RVX für den Russell 2000, GVZ für Gold und OVX für Rohöl.
- Abbildung 8.4, CBOE und Bloomberg, zeigt Korrelation der Tagesrenditen von VIX und S&P 500 sowie den durchschnittlichen täglichen VIX-Schluss für 2004 bis 2011. In der gedruckten Reihenfolge sind die Korrelationen −0,76, −0,83, −0,82, −0,85, −0,84, −0,75, −0,84 und −0,86, die Schlüsse 15,5, 12,8, 12,8, 17,5, 32,7, 31,5, 22,5 und 24,2.
- Die implizite Drei-Monats-Volatilität von AUD/USD gibt fast dieselbe Anzeige wie der VIX, ist hoch mit ihm korreliert und invers zum S&P 500, Abbildung 8.18. Der VIX ist der wirksamere Faktor, beide zusammen auf absoluter Basis glätten Fehler.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Die lineare Ratio-Strategie mit 15 Tagen Lookback erzielt auf VX vom 27. Oktober 2008 bis zum 23. April 2012 eine annualisierte Rendite von 17,7 Prozent bei einer Sharpe Ratio von 1,5 und lief vor Oktober 2008 deutlich schlechter.
- Die Regression ES mal 50 gleich minus 0,3906 mal VX mal 1.000 plus 77.150 Dollar hat eine Residuen-Standardabweichung von 2.047 Dollar.
- Long 0,3906 VX und long ein ES soll ein stationäres Portfolio sein.
- Die Bollinger-Band-ähnliche Strategie auf diesem Portfolio erzielt vom 29. Juli 2010 bis zum 8. Mai 2012 eine annualisierte Rendite von 12,3 Prozent bei einer Sharpe Ratio von 1,4.
- Vom 29. Juli 2010 bis zum 7. Mai 2012, einem Zeitraum, der nicht für die Hedge Ratio verwendet wurde, beträgt die annualisierte Rendite 6,9 Prozent bei einer Sharpe Ratio von 1.
- SPY korreliert mit dem VIX-Spot passend, gehandelt wird aber ES, weil Futures leichter zu handeln sind als ein ETF.
- Das Kapitel zur Mean Reversion von Währungen und Futures gipfelt im VX-Future, der die Grundlage einiger recht lukrativer Strategien bilden kann.

## Regeln und Kriterien

- Liegt der VX-Frontkontrakt um 0,1 Punkte mal der Zahl der Handelstage bis zum Settlement über dem VIX, werden 0,3906 Frontkontrakte VX und ein Frontkontrakt ES geshortet und einen Tag gehalten.
- Liegt der VX-Frontkontrakt um dieselbe Schwelle unter dem VIX, werden 0,3906 Frontkontrakte VX und ein Frontkontrakt ES gekauft und einen Tag gehalten.
- Die Hedge Ratio folgt der Preisregression in Gleichung 5.11 und nicht der Renditeregression von Simon und Campasano 2012, das Settlement ist der Tag nach dem Kontraktverfall.

## Risiken und Grenzen

- Das Future-Preismodell mit konstanter Roll-Rendite gilt nur, wenn der Basiswert ein gehandeltes Asset ist; der VIX ist keines, und die Log-VX-Preise gegen die Restlaufzeit liegen nicht auf einer Geraden.
- Alternative Formeln für VX, etwa von Dupoyet, Daigler und Chen 2011, erklären nach dem Befund des Autors die mean-reverting Eigenschaft der VX-Kalender-Spreads nicht.
- Um die Finanzkrise 2008 wechselt das Regime von VIX und seinen Futures.
- Von August 2008 bis 2012 ist die Volatilität bei gegebenem Indexstand niedriger als von 2004 bis Mai 2008, die Spannweite der Volatilitäten aber größer.
- Backtests solcher Indikatoren sind wegen seltener Paniken anfällig für Data-Snooping.
- Kein Finanzindikator sagt natürliche oder andere nichtfinanzielle Katastrophen voraus.

## Beispiele

- Die Buy-on-Gap-Aktienstrategie aus Kapitel 4 hatte vom 11. Mai 2006 bis 24. April 2012 etwa 8,7 Prozent annualisierte Durchschnittsrendite und eine Sharpe Ratio von 1,5.
- Lag der VIX des Vortags über 35, einer üblichen Schwelle für hoch riskante Phasen, betrug die annualisierte Durchschnittsrendite dieses Tages 17,2 Prozent bei einer Sharpe Ratio von 1,4; die Strategie profitiert also von diesem sogenannten Risiko.
- Die FSTX-Opening-Gap-Strategie hatte vom 16. Juli 2004 bis 17. Mai 2012 etwa 13 Prozent annualisierte Durchschnittsrendite und eine Sharpe Ratio von 1,4.
- Bei einem VIX des Vortags über 35 fallen diese Werte auf 2,6 Prozent und eine Sharpe Ratio von 0,16; der VIX sagt hier, am Folgetag nicht zu handeln.
- Die im Kapitel genannte weltweite Finanzkrise ging mit einem starken Anstieg der Marktvolatilität einher, unter anderem des Volatilitätsindex VIX der Chicago Board Options Exchange, und mit starken Rückgängen der Marktindizes.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-008-p134-p153|S. 134–153]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]

## Verwandte Themen
