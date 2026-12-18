---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/15 - Intermarket-Analyse/15 - Intermarket-Analyse|15 - Intermarket-Analyse]]"
weitere_hauptthemen: []
unterthema: "Relative Märkte"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Lead-Lag-Beziehung


## Kurzdefinition

- Kandidaten für die Divergenzanalyse sind Paare, die gewöhnlich kohärent sind, bei denen aber ein bestimmtes Glied im Fall einer Divergenz führende Information über das andere hat; dann besteht eine ziemlich stabile Lead-Lag-Beziehung.
- Die Impulsantwort ψi ist die Wirkung der Innovation at auf die spätere Beobachtung rt plus i. Nach Orthogonalisierung ist das Element (i, j) von ψ* mit Index ℓ die Wirkung von bj,t auf ri,t plus ℓ.
- Synergistische Marktanalyse, wie Mendelsohn sie 1991 zuerst beschrieb, quantifiziert komplexe Intermarket-Beziehungen, bewertet die gleichzeitige Wirkung mehrerer verwandter Märkte auf einen gegebenen Markt und misst die Leads und Lags innerhalb dieser Beziehungen.

## Kernaussagen

- Die bullische und die bärische Grundregel unterstellen, dass die Begleitreihe führende Information über den S&P 500 trägt: relative Stärke rechtfertigt eine Long-Position, relative Schwäche eine Short-Position.
- Die Annahme kann falsch sein: möglicherweise trägt der S&P 500 die führende Information, sodass negative Divergenzen höhere und positive Divergenzen tiefere S&P-Preise vorhersagen.
- Diese Möglichkeit war der Grund, inverse Fassungen jeder Divergenzregel mitzutesten.
- Hussman meint, Divergenzsignale seien am aufschlussreichsten, wenn zahlreiche Zeitreihen untersucht werden und eine erhebliche Zahl von ihnen zu divergieren beginnt.
- Nichtsynchroner Handel kann eine scheinbare Lead-Lag-Beziehung erzeugen: wird Aktie A häufiger gehandelt als die unabhängige Aktie B, erscheint die Rendite von A bei Nachrichten nahe dem Handelsschluss als führend für B.
- Der Effekt der Nachricht auf B tritt erst auf, möglicherweise verzögert bis zum nächsten Handelstag, sodass die Renditen eine signifikante Lag-1-Kreuzkorrelation von A nach B zeigen können, obwohl beide Aktien unabhängig sind.
- In einem Portfolio aus A und B wird aus dieser Kreuzkorrelation eine signifikante Lag-1-Autokorrelation.
- Ein Markt kann einen anderen unter manchen Umständen führen, und dieselbe Beziehung kann sich unter anderen Umständen umkehren.
- Ist ρij(ℓ) ungleich 0 und ℓ größer als 0, führt die Reihe rjt die Reihe rit mit Lag ℓ. Ist ρji(ℓ) ungleich 0 und ℓ größer als 0, führt rit die Reihe rjt mit Lag ℓ.
- Es gibt keine Lead-Lag-Beziehung und die Reihen heißen entkoppelt, wenn ρij(ℓ) und ρji(ℓ) für alle ℓ größer als 0 null sind.
- Unidirektional von rit nach rjt heißt: ρij(ℓ) ist für alle ℓ größer als 0 null, aber ρji(v) ist für mindestens ein v größer als 0 ungleich 0. Dann hängt rit von keiner Vergangenheit von rjt ab, rjt aber von vergangenen Werten von rit.
- Feedback zwischen rit und rjt liegt vor, wenn ρij(ℓ) für ein ℓ größer als 0 und ρji(v) für ein v größer als 0 ungleich 0 sind.
- Diese Bedingungen sind hinreichend. Ein passend spezifiziertes multivariates Modell ist aussagekräftiger, weil es serielle und Kreuzkorrelationen gemeinsam berücksichtigt.
- Sind für ℓ größer als 0 alle ρij(ℓ) null, hängt rit linear von keinem vergangenen Wert der Reihe rjt ab.
- Verwirft Qk(m) die Null, wird ein multivariates Modell gebaut, um die Lead-Lag-Beziehungen der Komponenten zu untersuchen.
- Im bivariaten VAR(1) ist φ12 der bedingte lineare Effekt von r2,t minus 1 auf r1t gegeben r1,t minus 1. Ist φ12 gleich 0, hängt r1t nicht von r2,t minus 1 ab. Ist φ21 gleich 0, hängt r2t gegeben r2,t minus 1 nicht von r1,t minus 1 ab.
- Sind φ12 gleich 0 und φ21 ungleich 0, ist die Beziehung unidirektional von r1t nach r2t. Sind beide Koeffizienten 0, sind die Reihen entkoppelt. Sind beide ungleich 0, besteht Feedback.
- Ist im VAR(p) das Element (i, j) von Φℓ für alle Lags ℓ gleich 0, hängt rit nicht von der Vergangenheit von rjt ab. Die Struktur der Koeffizientenmatrizen liefert damit die Lead-Lag-Information.
- Hinreichend für Entkopplung über die Kreuzkorrelationen ist, dass ρij(ℓ) und ρji(ℓ) für alle ℓ größer als 0 null sind. Unidirektional von rit nach rjt ist der Fall, in dem ρij(ℓ) für alle positiven Lags null ist, ρji(v) aber für ein v größer als 0 nicht. Feedback verlangt Nichtnullstellen in beiden Richtungen.
- Im bivariaten VMA(1) sind die Reihen entkoppelt, wenn beide Nebendiagonalelemente von Θ null sind. Unidirektional von r1t nach r2t heißt: θ12 gleich 0 und θ21 ungleich 0. Feedback heißt: beide Nebendiagonalelemente ungleich 0. Diese Einteilung überträgt sich auf ein VMA(q).
- Im VARMA messen die Elemente (i, j) von Φv und Θv für v größer als 0 die lineare Abhängigkeit von rit von rj,t minus v und von aj,t minus v. Sind alle diese Elemente null, hängt rit nicht von gelagten rjt ab. Die Umkehrung gilt nicht: Nichtnull-Koeffizienten können stehen, obwohl rit von keinem gelagten rjt abhängt.
- Notwendig und hinreichend für eine unidirektionale dynamische Beziehung von r1t nach r2t ist, dass φ22(B) θ12(B) minus φ12(B) θ22(B) gleich 0 ist, aber φ11(B) θ21(B) minus φ21(B) θ11(B) ungleich 0. Die Bedingung θ12(B) gleich φ12(B) gleich 0 ist dafür hinreichend, aber nicht notwendig.
- Die Orthogonalisierung der Impulsantwort hängt von der Komponentenreihenfolge ab, weil der erste Schock nicht transformiert wird. Die Deutung der Impulsantwort ist deshalb an die Innovationsreihe bt gebunden.
- Die USA führen die Weltaktienmärkte, nach Rapach, Strauss und Zhou (2013).
- Deshalb wird der S&P 500 benutzt, um den Trend aller Aktienindizes zu bestimmen, auch wenn absolutes Momentum auf den ACWI angewendet wird.
- Industriemetalle sind generell ein guter Frühindikator für Wirtschaftswachstum, weil sie in vielen industriellen Anwendungen eingesetzt werden.
- Kupfer gilt oft als Frühindikator und wird Dr. Copper genannt, so als habe es einen Doktortitel in Ökonomie. Es ist eines der besten Werkzeuge im Global-Macro-Handel.
- Kupferpreise laufen im Gleichlauf mit den Wachstumserwartungen Chinas. Kupfer gilt als einer der ersten Inputs einer Wirtschaft, die urbanisiert und gesellschaftliche Entwicklung durchläuft.
- Gold und Silber reagieren stärker auf Konjunktur und Zentralbankpolitik, Platin auf andere Treiber wie Autokatalysatoren. Das Verständnis jedes Edelmetalls hilft Händlern an den Devisenmärkten.
- Ein Lead-Lag-Effekt liegt vor, wenn vergangene Werte einer Komponentenreihe mit künftigen Werten einer anderen stärker korreliert sind als umgekehrt. Er zeigt sich darin, dass Kovarianz- und Korrelationsmatrixfunktion im Allgemeinen nicht symmetrisch sind: P(h) = P(−h)', aber P(h) ungleich P(−h).
- Im Kreuzkorrelogramm trägt für i < j die Darstellung der Punkte (h, ρ̂ij(h)) mit h ≥ 0 und für i > j die Darstellung der Punkte (−h, ρ̂ij(h)) mit h ≥ 0; so wird die Richtung der Führung lesbar.
- Bei den Tages-Logrenditen von Dow Jones, Nikkei und Schweizer Marktindex, 26. Juli 1996 bis 25. Juli 2001, liegt die gleichzeitige Korrelation Dow Jones–Nikkei etwa bei 0,14 und die Schätzung zum Lag −1 etwa bei 0,28. Letztere wird als Führung des amerikanischen Marktes gegenüber dem japanischen gelesen. Der amerikanische Markt führt ebenso den Schweizer: Renditen von Tag t−1 in den USA sind recht stark mit Renditen von Tag t in der Schweiz korreliert.
- Die Beobachtungen beziehen sich auf denselben Handelstag, sind wegen der Zeitzonen aber nicht sauber synchronisiert; die Lead-Lag-Effekte bleiben trotzdem interpretierbar.
- Die gaußschen Bänder ±1,96/√n an den Nebendiagonalen des Kreuzkorrelogramms sind nur grobe Orientierung und tragen die Aussage über eine Führung nicht allein.
- Über den Konjunkturzyklus folgen die Hochs und Tiefs der Finanzmärkte chronologisch aufeinander: zuerst Anleihen, dann Aktien, dann Rohstoffe.
- Ein besonders langer Vorlauf der Anleihen vor den Aktien an einem Markttief kündigt einen überdurchschnittlich starken Aktien-Bullenmarkt an.
- Der lange Vorlauf zeigt eine schwache Wirtschaft mit starken Kostensenkungen und niedrigeren Gewinnschwellen; expandiert die Wirtschaft, geht der Umsatzzuwachs direkt ins Ergebnis, und steigende Gewinne heben normalerweise die Aktienkurse.
- Growth Recessions, auch Double Cycles genannt, zeigen die Finanzmarkt-Rotation auch dann, wenn keine Rezession eintritt.
- Dauert eine Erholung über die normalen vier Jahre ohne Rezession und verlangsamt sich das Wachstum in der Mitte spürbar, liegt ein Double Cycle vor, und die Märkte durchlaufen trotzdem die übliche chronologische Folge.
- Rohstoffe erreichen ihren Tiefpunkt in einer Rezession am ehesten nach einer besonders spekulativen vorangegangenen Rally, weil Margin Calls die spekulativen Positionen schnell auflösen; eine tragfähige neue Rally wartet auf einen fundamentalen Nachfrageanstieg bei angespannter Wirtschaft.
- Der DJ Utility Average ist zinssensitiv und führt oft die Industrials.
- Die Beziehung zwischen DJIA und DJ Utilities wird oft übersehen, weil anderswo gewöhnlich viel Aufregung herrscht, wenn sie divergieren.
- Electric Utilities neigen dazu, den S&P an Markthochs zu führen.
- Der NASDAQ hat normalerweise nicht die Führungseigenschaften der Utilities, weil er von Technologieunternehmen dominiert wird, von denen manche, etwa Halbleiter, zum Nachlaufen neigen.
- Der NASDAQ enthält führende Sektoren wie Financials, hat aber ein höheres Gewicht in Technologie, und manche dieser Sektoren haben eine nachlaufende Tendenz.
- An den Marktböden führen die deflations- oder liquiditätssensitiven Gruppen, nicht die inflations- oder gewinngetriebenen.
- Stähle bilden oft gleichzeitig mit dem S&P Composite einen Boden, ihre beste relative Performance liegt aber am Ende des Zyklus.
- Eine schwächer werdende relative Stärke geht oft einem Hoch im absoluten Preis voraus.
- Lag die RS-Linie bereits unter ihrem vorherigen Gipfel und führte den Preis, legte das nahe, dass das Tief des absoluten Preises nach unten genommen wird.
- Führt eines von mehreren eng verwandten Papieren die Gruppe und signalisiert dieser Führer kein neues Hoch, oder im Abwärtstrend kein neues Tief, ist das gewöhnlich Erschöpfung und nach Bestätigung gewöhnlich eine Trendumkehr.
- Der Markt diskontiert im Allgemeinen die Wirtschaft, und die Broker diskontieren im Allgemeinen den Markt.
- Broker führen den Markt, weil in Bullenmärkten Volumen und Provisionen steigen, verdienende Händler schneller entscheiden, mehr Börsengänge die Emissionsgebühren erhöhen und die Finanzierungskosten am Beginn eines Aktien-Bullenmarkts fallen, da die Zinsen den Aktienmarkt führen.
- Es gibt keine Evidenz, dass die Research-Abteilungen der Broker besser prognostizieren als andere Analysten.
- Die Advance-Decline-Linie führt den Markt an den Hochs, weil viele Titel zinssensitiv sind und die Zinsen die Aktien führen, und weil das Vertrauen in kleinere Unternehmen vor dem Vertrauen in größere schwindet.
- Zinssätze führen den Aktienmarkt tendenziell.
- Die Änderungsrate der Kurzfristzinsen beeinflusst Wirtschaft und Aktienkurse gewöhnlich stärker als das Zinsniveau und stärker als Niveau oder Änderungsrate der Langfristzinsen.
- Kurzfristige Zinsen führen Aktienmarkttiefs fast immer, aber nicht jedes Tief von 1921 bis 2009. 1987 ist eine seltene Ausnahme ohne Rezession. Der Crash erfüllte die Bärenmarktgröße und nicht die Dauer.
- Richtungswechsel des Diskontsatzes signalisieren verlässlich Primärtrendwenden der Kurzfristzinsen, weil die Zentralbank dieses Zinsniveau im Wesentlichen steuert.
- Politiker sind ein nachlaufender Indikator. Sie reagieren auf die öffentliche Meinung und nehmen Schwankungen der Menge selten vorweg.
- Drei Anhebungen des Diskontsatzes lassen die Uhr für den Aktien-Bullenmarkt ticken. Die Vorläufe seit Gründung der Federal Reserve unterscheiden sich von Zyklus zu Zyklus erheblich.
- Die Verbindung der Intermarket-Analyse mit der klassischen Einmarkt-Technik ist für profitables Handeln in den 1990ern und danach nötig. Der enge Einmarkt-Fokus muss einem Rahmen weichen, der die nichtlineare Abhängigkeit der Finanzmärkte erfasst.
- Neuronale Netze können disparate Daten zusammenführen und versteckte Muster und komplexe Beziehungen zwischen Märkten finden. Sie quantifizieren subtile Beziehungen und erkennen versteckte Muster zwischen zahlreichen verwandten Märkten.
- Intermarket-Analyse kann bestehende Einmarkt-Ansätze ergänzen, ohne den Handelsstil zu ändern und ohne Einmarkt-Indikatoren aufzugeben, die einigermaßen funktionieren.
- Einmarkt-Analyse gleicht einer zugehaltenen Hand vor einem Auge: das periphere Sehen ist scharf eingeschränkt. Intermarket-Analyse stellt dieses weitere Blickfeld wieder her.
- Prognose ist nie zu 100 Prozent genau und wird es nie sein. Unter Unsicherheit ist sie für Entscheidungen trotzdem ein großer Schritt, weil sie einen vorausschauenden statt nur einen rückblickenden Standpunkt gibt.
- Wyckoff führte einen Wellenchart der Marktführer aus deren Intraday-Schwingungen, ursprünglich genauer, später aus 1-Minuten- oder 5-Minuten-Schlüssen, und zeichnete ihn neben den Tape-Reading-Chart, damit die Wellen beider verglichen werden.
- Der Wellenchart der S&P-Futures ist Weis Indikator für den Gesamtmarkt; manche Trader beobachten die Wellen im SPY als Hinweis auf die Marktrichtung.
- Am 25. September 2012 mussten Hunderte Aktien auf Wellen- oder Renko-Charts dieselbe bärische Botschaft zeigen wie der S&P.
- Der Abverkauf von Union Pacific zum Tief um 11:54 Uhr EDT begann etwa acht Minuten nach dem Fall des S&P unter 1455; UNP hielt weitere 21 Minuten, bevor es dem S&P folgte, und diese Verzögerung hätte dem UNP-Handel genutzt.
- Das Volumen eines einzelnen 10-Cent-Abwärts-Bricks von UNP, 128k um 11:54 Uhr, übertraf die 60-Cent-Aufwärtswelle mit 104k; das Wellenvolumen des Rückgangs übertraf die beiden vorherigen Aufwärtswellen zusammen.
- Was der breite Markt künftig vorbereitet, wird oft von dem telegrafiert, was führende Aktien jetzt tun.
- 2007 führten Finanzaktien die Marktschwäche an, die sich 2008 voll zeigte.
- Die Wirkung aktivistischer Zentralbanken, die Anleihen kaufen und Liquidität zuführen, zeigte sich zuerst im Devisenhandel und erst mit der Zeit in den Aktien.
- Globale wirtschaftliche Schwäche kann zuerst in den Emerging Markets oder in einer bestimmten Region Europas erscheinen und sich erst später auf andere Volkswirtschaften ausbreiten.
- Schwäche im Ausland ist oft ein Vorbote heimischer Schwäche.
- Ein Makrothema ist häufig in einem oder zwei Märkten am deutlichsten und noch nicht in dem Markt, auf den man selbst schaut.
- Steigen Aktien in Europa und Asien, prüft Steenbarger, wie diese Hausse auf die US-Eröffnung übergreift.
- Sehr oft führt ein Sektor oder eine Assetklasse die breite Änderung an und liefert Hinweise auf die spätere Marktänderung.
- 2000 führte die relative Schwäche der Technologieaktien den späteren breiten Rückgang an, 2007 die relative Schwäche der Finanzaktien.
- 2003 und 2009 half die Lockerung der monetären Bedingungen durch die Fed, die Aktien höher zu treiben.
- An diesen Markttiefs machten weniger Aktien frische 52-Wochen-Tiefs als Monate zuvor. Die Aufwärtsverschiebung der Breite nahm die späteren Rallyes vorweg.
- Der kumulative TICK gipfelt nicht selten vor dem Preis, und einzelne TICK-Werte bilden vor dem Preis einen Boden.
- Das Momentum des kumulativen TICK, gemessen als Änderung über x Tage, neigt dazu, in mittleren Zyklen vor dem Preis zu gipfeln und zu boden.
- Ist der US-Dollar gegenüber dem Euro oben, prüft Steenbarger andere Dollar-Kreuzungen, um allgemeine Dollarstärke von Euroschwäche zu unterscheiden.
- US-Wirtschaftsstärke ließ Trader eine höhere Wahrscheinlichkeit von Fed-Zinserhöhungen einpreisen: Der Dollar blieb wegen erwarteter Zinsdifferenzen stark, Festzins wurde im Hinblick auf höhere Zinsen verkauft, und Aktien im Hinblick auf den Entzug der monetären Stimuli.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Zum Niveau 5 Prozent zeigt das vereinfachte VAR(5) eine unidirektionale dynamische Beziehung von der monatlichen S&P-500-Rendite zur IBM-Rendite. Vergangene IBM-Renditen beeinflussen den US-Markt nicht signifikant, trotz der starken gleichzeitigen Korrelation. SP5 ist der treibende Faktor der bivariaten Reihe.
- Die vereinfachten Gleichungen lauten: IBM_t gleich 1,0 plus 0,13 mal SP5 von t minus 1 minus 0,09 mal SP5 von t minus 2 plus 0,09 mal SP5 von t minus 5 plus a1t, und SP5_t gleich 0,4 plus 0,08 mal SP5 von t minus 1 minus 0,06 mal SP5 von t minus 3 plus 0,09 mal SP5 von t minus 5 plus a2t.
- IBM hängt schwach von den vorherigen S&P-Renditen ab; das stützt sich auf signifikante Kreuzkorrelationen im Element (1, 2) der Lags 1, 2 und 5.
- Im VAR(1) mit IBM als erster Komponente lauten die Gleichungen IBM_t gleich 1,06 minus 0,03 mal IBM von t minus 1 plus 0,15 mal SP5 von t minus 1 plus a1t und SP5_t gleich 0,41 minus 0,02 mal IBM von t minus 1 plus 0,10 mal SP5 von t minus 1 plus a2t. Nach den t-Statistiken ist nur SP5 von t minus 1 in beiden Gleichungen informativ.
- Bei Lag 0 der orthogonalen Impulsantwort, IBM zuerst, ist die IBM-Antwort auf den eigenen Schock 6,9973 und auf den S&P-Schock 0. Die S&P-Antwort ist 3,5432 auf den IBM-Schock und 4,2280 auf den eigenen Schock.
- Bei Lag 1 ist die IBM-Antwort 0,3088 auf den IBM-Schock, Standardfehler 0,2217, und 0,6353 auf den S&P-Schock, Standardfehler 0,2221. Die S&P-Antwort ist 0,2050 auf den IBM-Schock, Standardfehler 0,1746, und 0,4312 auf den eigenen Schock, Standardfehler 0,1750. Die Funktionen klingen schnell ab.
- Der VMA(5) liefert im Wesentlichen dieselbe dynamische Beziehung wie das VAR(5): die IBM-Monatsrendite hängt von früheren S&P-Renditen ab, die Marktrendite nicht von gelagten IBM-Renditen. Getrieben wird die Struktur von der Marktrendite; die gleichzeitige Korrelation bleibt stark.
- Beim VARMA(2,1) der logarithmierten Treasury-Sätze besteht eine unidirektionale lineare Beziehung vom 3-Jahres-Satz zum 1-Jahres-Satz: die Elemente (2, 1) aller AR- und MA-Matrizen sind null, mindestens ein Element (1, 2) ist ungleich 0.
- Die geschätzten Gleichungen lauten r3t gleich 0,025 plus 0,99 mal r3,t minus 1 plus a3t plus 0,47 mal a3,t minus 1, und r1t gleich 0,028 plus 1,82 mal r1,t minus 1 minus 0,84 mal r1,t minus 2 minus 0,97 mal r3,t minus 1 plus 0,98 mal r3,t minus 2 plus a1t minus 0,90 mal a1,t minus 1 plus 1,66 mal a3,t minus 1. Der 3-Jahres-Satz hängt nicht von der Vergangenheit des 1-Jahres-Satzes ab.
- Anders lassen sich kaum die letzten 10 Jahre Kursdaten von 5, 10 oder 15 verwandten Märkten gleichzeitig daraufhin prüfen, welche Wirkung sie auf einen bestimmten Markt haben.
- Die Eingaben der VantagePoint-T-Bond-Prognose umfassen Eröffnung, Hoch, Tief, Schluss, Volumen und Open Interest der letzten 10 Jahre aus den tatsächlichen T-Bond-Kontrakten in ihren aktivsten Handelsphasen, plus neun verwandte Märkte: T-Bond-Kassa, NY Light Crude Oil, CRB-Index, D-Mark, US-Dollar-Index, Eurodollar, Comex-Gold, japanischer Yen und S&P 500. Diese neun wurden als signifikant für Treasury Bonds bestimmt.
- Zur Auswahl der Eingaben gehört die Hauptkomponentenanalyse, um Korrelationen zwischen verwandten Märkten zu finden. Garbage-in, garbage-out gilt auch für neuronale Netze.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 419–438 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-023-p419-p438|S. 419–438]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-022-p400-p419|S. 400–419]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-023-p419-p438|S. 419–438]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 438–457 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-024-p438-p457|S. 438–457]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 229–248 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-013-p229-p248|S. 229–248]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 172–191 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-010-p172-p191|S. 172–191]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 1–20 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-001-p001-p020|S. 1–20]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 134–153 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-008-p134-p153|S. 134–153]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 172–191 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-010-p172-p191|S. 172–191]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 191–210 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-011-p191-p210|S. 191–210]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 187–206 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-015-p187-p206|S. 187–206]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 316–335 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-019-p316-p335|S. 316–335]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 335–354 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-020-p335-p354|S. 335–354]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 1–18 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-001-p001-p018|S. 1–18]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 19–38 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-002-p019-p038|S. 19–38]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 38–57 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-003-p038-p057|S. 38–57]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 57–76 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-004-p057-p076|S. 57–76]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-005-p076-p095|S. 76–95]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 95–106 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-006-p095-p106|S. 95–106]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 107–120 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-007-p107-p120|S. 107–120]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 121–140 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-008-p121-p140|S. 121–140]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 140–159 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-009-p140-p159|S. 140–159]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-010-p159-p178|S. 159–178]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 178–197 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-011-p178-p197|S. 178–197]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 197–216 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-012-p197-p216|S. 197–216]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 216–235 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-013-p216-p235|S. 216–235]]

## Verwandte Themen
