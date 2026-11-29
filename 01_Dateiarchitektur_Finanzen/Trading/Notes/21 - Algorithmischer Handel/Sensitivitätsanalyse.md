---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Sensitivitätsanalyse


## Kurzdefinition


## Kernaussagen

- Fünf Faktoren bestimmen, wie zufällig ein Data-Mining-Vorhaben ist und damit die Größe des Data-Mining-Bias.
- Der erste Faktor ist die Zahl der auf dem Weg zur besten Regel gebacktesteten Regeln: Je mehr Regeln geprüft werden, desto größer ist der Bias.
- Der zweite ist die Zahl der Beobachtungen, aus denen die Leistungskennzahl berechnet wird: Je mehr Beobachtungen, desto kleiner der Bias.
- Der dritte ist die Korrelation der Renditehistorien der geprüften Regeln: Je weniger sie korrelieren, desto größer der Bias.
- Der vierte ist das Vorliegen sehr großer positiver Renditen in der Leistungshistorie einer Regel, zum Beispiel einer sehr großen positiven Tagesrendite: Sind sie vorhanden, tendiert der Bias dazu, größer zu sein.
- Dieser Ausreißer-Effekt wird kleiner, wenn die positiven Ausreißer im Verhältnis zur Zahl der Beobachtungen der Kennzahl wenige sind; mehr Beobachtungen verdünnen ihn.
- Der fünfte ist die Variation der wahren erwarteten Rendite unter den gebacktesteten Regeln: Je geringer diese Variation, desto größer der Bias.
- Haben die geprüften Regeln ähnliche Grade an Vorhersagekraft, ist der Data-Mining-Bias größer.
- Werden die fünf Faktoren berücksichtigt, lassen sich statistische Signifikanz oder ein Konfidenzintervall für eine durch Data Mining entdeckte Regel berechnen.
- Die Differenz zwischen niedrigem und hohem Kurs-Gewinn-Dezil am MSCI World 1980 bis 2005 steigt monoton mit dem Mittelungsfenster der Gewinne: 11, 15, 18, 22 und 25 Prozentpunkte p.a. bei einem, drei, fünf, sieben und zehn Jahren.
- Die relative Outperformance der billigen Seite steigt von 5,5 % beim einjährigen Trailing auf 10 % bei drei Jahren und 13 % bei zehn Jahren, während die teure Seite von −5,5 % auf −12 % fällt.
- Die Rendite der teuren Seite fällt über diese Fenster von 9 % auf −4 % p.a., die der billigen Seite liegt bei 20, 23, 23, 22 und 21 % p.a. Der Zusatz kommt also von beiden Seiten der Sortierung.
- Der beste Lookback über die meisten Märkte liegt allgemein bei 6 bis 12 Monaten.
- Der größte Teil der akademischen Literatur zu relativem und absolutem Momentum stimmt überein, dass ein Lookback von 12 Monaten die beste Performance liefert.
- Auch andere Lookbacks im wirksamen Bereich von 6 bis 12 Monaten liefern brauchbare Ergebnisse.
- Ein Lookback am langen Ende dieses Bereichs minimiert Portfolioumschlag und Transaktionskosten.
- Tabelle 8.5 variiert den GEM-Lookback von 3 bis 12 Monaten, und jede Variante ist dem ACWI bei Sharpe Ratio und maximalem Drawdown überlegen.
- Auch kommerzielle Momentum-Anwendungen nutzen häufig einen Lookback von 12 Monaten.

## Funktionsweise

- Eine längere Lookback-Periode ist weniger empfindlich für Preisänderungen als eine kürzere und braucht eine längere Phase jüngster Momentumänderung, bis sie beeinflusst wird.
- Der Vorteil der längeren Periode sind weniger falsche Umkehren aus kurzfristigen Momentumänderungen; der Nachteil ist ein möglicher Nachlauf von mehreren Bars zwischen Preisumkehr und Indikatorumkehr.
- Eine relativ kürzere Lookback-Periode erzeugt immer Momentumumkehren sehr nahe an den Preis-Schwunghochs und -tiefs.
- Die zeitnäheren Signale der kürzeren Periode haben den Preis vieler falscher Momentumumkehren, die der fortgesetzte Trend innerhalb kurzer Zeit wieder zurücknimmt.
- Eine zu kurze Lookback-Periode erzeugt zu viele Momentum-Whipsaws.
- Die primäre Einstellung jedes Indikators ist die Lookback-Periode, also die Zahl der Bars, die in die Momentumberechnung eingehen.
- Die Optimierung sollte eine Sensitivitätsanalyse enthalten: Jeder Parameter wird für sich variiert und die Performance über seinen gesamten Bereich betrachtet. Ohne sanften Gipfel, also ohne Wirksamkeit über einen Bereich von Einstellungen, ist die Strategie garantiert nicht robust.
- In der Monte-Carlo-Tabelle lässt sich durch Ändern von Trefferquote und Profit Factor die Empfindlichkeit des Erfolgs gegenüber diesen Grundparametern beurteilen.

## Voraussetzungen


## Anwendung im Trading

- Die Einstellung wird gewählt, indem einige Lookback-Perioden an jüngsten Daten geprüft werden und diejenige genommen wird, die die Kriterien eines nützlichen Indikators am besten erfüllt.
- Dieselbe Prüfung weniger Lookback-Perioden wird über zwei oder drei verschiedene Zeitabschnitte gemacht, und danach werden die nützlichsten Einstellungen angenommen.
- In einem Live-Workshop lässt der Autor ein beliebiges Aktien-, ETF-, Futures-, Index- oder Forex-Symbol auf beliebiger Zeitebene aufschreiben und wählt die besten Einstellungen jedes Indikators innerhalb einer Minute.
- Der Autor erstellt die gesamte Analyse und Handelsstrategie für jeden Markt und jede Zeitebene innerhalb von drei Minuten.
- Das gezeigte Beispiel ist nur eines aus einem begrenzten Datensatz; Konzept und Ablauf sind auf jeden Markt, jede Zeitebene und jeden Indikator zu übertragen.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Beim täglichen SPX mit DTosc und 21 Tagen roher Lookback-Periode erreichten gewöhnlich nicht beide Linien vor einer Umkehr die Overbought- und Oversold-Zonen, und der Nachlauf betrug gewöhnlich mehrere Bars, nachdem der Preis sich deutlich vom Schwunghoch oder -tief entfernt hatte; diese Periode ist für diese Daten wahrscheinlich zu lang.
- Beim 8-Tage-Lookback derselben Daten lagen die Umkehren an Hochs und Tiefs in den Overbought- und Oversold-Zonen und auf oder innerhalb von ein oder zwei Bars zum Extrem.
- Am selben 8-Tage-Chart sind drei Bereiche markiert, in denen der Indikator unruhig wurde und Momentumumkehrsignale gab, die innerhalb von ein oder zwei Bars wieder umgekehrt wurden.
- Beim 13-Tage-Lookback erreichte der Indikator bei den meisten Momentumumkehren die Overbought- oder Oversold-Zone, die Umkehren lagen innerhalb weniger Bars zu den Preishochs und -tiefs, und zwischen den Zonen gab es keine falschen Momentumumkehren.
- Von den drei Lookback-Perioden 8, 13 und 21 Tage war für diese Daten die mit 13 Tagen die beste.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 267–286 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-015-p267-p286|S. 267–286]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 400–419 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-022-p400-p419|S. 400–419]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 533–552 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-029-p533-p552|S. 533–552]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 552–571 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-030-p552-p571|S. 552–571]]

## Verwandte Themen
