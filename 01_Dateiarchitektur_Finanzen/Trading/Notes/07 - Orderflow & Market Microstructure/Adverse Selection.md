---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Mikrostruktur"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Adverse Selection


## Kurzdefinition

- Adverse Selection trifft Market Maker, die Liquidität an informierte Händler geben, wenn das Order-Flow-Ungleichgewicht zugleich anhaltend und für sie kaum vorhersagbar ist.
- Adverse Selection bezeichnet hier, dass Market Maker von informierten Händlern zu ihrem Nachteil ausgewählt werden.

## Kernaussagen

- Ein anhaltendes Order-Flow-Ungleichgewicht ist eine notwendige, aber nicht hinreichende Bedingung für Adverse Selection.
- Liegt die Prognose des Ungleichgewichts richtig, werden Market Maker nicht advers selektiert, auch wenn der Betrag des Ungleichgewichts deutlich über 0 liegt.
- Die Wahrscheinlichkeit der Adverse Selection hängt davon ab, wie unvorhersagbar das Order-Flow-Ungleichgewicht ist.
- Die Redundanz einer Folge bestimmt ihre verlustfreie Komprimierbarkeit, ihre Kolmogorov-Komplexität und damit ihre Vorhersagbarkeit.
- Entropie charakterisiert diese Redundanz und damit die Unvorhersagbarkeit für Market Maker.
- Die PIN-Theorie beschreibt Market Maker als Verkäufer der Option, von informierten Händlern advers selektiert zu werden.
- Der Bid-Ask-Spread ist die Prämie, die Market Maker für diese Option verlangen.
- Predatory Algorithms nutzen Quotestornierungen und verschiedene Ordertypen, um Market Maker advers zu selektieren.
- Bei asymmetrisch informierten Händlern liefern Market Maker uninformierte Prognosen, gemessen an hohem Cross-Entropy-Verlust, und werden advers selektiert.
- Mikrostrukturelle Information lässt sich nur relativ zur Prognosekraft der Market Maker definieren und messen.
- Im Übernahmespiel von Bazerman hängt der Wert von Gesellschaft T gleichverteilt zwischen 0 und 100 Dollar je Aktie vom Bohrergebnis ab. Unter der Führung von A ist sie 50 Prozent mehr wert, bei Fehlschlag unter beiden Führungen null. T kennt das Ergebnis, bevor es das Angebot annimmt, und nimmt nur an, wenn das Gebot über dem Wert unter der alten Führung liegt.
- Die richtige Antwort ist ein Gebot von null. Jedes positive Gebot hat einen negativen Erwartungswert, weil T nur annimmt, wenn der wahre Wert darunter liegt.
- Bei einem Gebot von 60 Dollar ist T im Schnitt 30 Dollar wert, für den Käufer also 1,5 mal 30 gleich 45 Dollar. Das Gebot von 60 Dollar hat damit einen negativen Erwartungswert.
- Die große Mehrheit der Antworten liegt zwischen 50 und 75 Dollar, mit der Begründung, die Gesellschaft sei im Schnitt 50 Dollar und für den Käufer 75 Dollar wert. Das ignoriert, dass das Zielunternehmen das Bohrergebnis abwarten kann und nur gewinnbringende Gebote annimmt.
- Ball, Bazerman und Carroll (1991): Über 20 Runden zeigt sich kein klarer Lertrend. Nur fünf von 72 MBA-Studenten einer Spitzenuniversität lernten die richtige Antwort.
- Grosskopf und Bereby-Meyer (2002): Auch über 1000 Runden, ausgewertet in Blöcken von zehn Spielen, lernten die Spieler die richtige Antwort nicht.
- Bei jeder Neuemission stehen ein gewiefter Emittent und ein gieriger Underwriter auf der Gegenseite. Sie haben überlegene Information und die Kontrolle über Zeitpunkt, Preis und Zuteilung der Aktien oder Anleihen. Das Blatt ist fast immer gegen die Käufer gemischt.
- Große Gebühren können eine Firma motivieren, überteuerte oder sehr riskante Papiere zu zeichnen und die wenigen Emissionskunden gegenüber den vielen kleinen Käufern zu bevorzugen.
- Broker werden dafür bezahlt, was sie tun, nicht wie wirksam sie es tun. Kunden wären oft mit provisionsarmen US-Schatzwechseln oder provisionsfreien No-Load-Fonds besser bedient, Broker sind aber finanziell motiviert, hochprovisionshaltige Papiere zu verkaufen und auf diskretionären Konten übermäßig kurzfristig zu handeln, das sogenannte Churning.
- Im Handel der Wall Street stehen Firma und Kunde oft auf entgegengesetzten Seiten eines Nullsummenspiels.
- Junk-Bond-Fonds der 1980er lenkten die Augen fast nur auf die attraktive laufende Rendite, während das hohe Kapitalrisiko aus Ausfällen verborgen blieb.
- In spekulativen Lagen ist durch vergleichende Analyse oft leicht zu sehen, dass eine Gesellschaft im Verhältnis zu den Gewinnen viel niedriger notiert als eine andere im selben Feld, obwohl beide scheinbar ähnliche Aussichten haben. Der niedrige Preis kann auf wichtigen ungünstigen Faktoren beruhen, die nicht offengelegt, den mit der Gesellschaft Verbundenen aber bekannt sind, und umgekehrt bei dem Papier, das über seinem relativen Wert zu notieren scheint.
- Dieser Vorteil der Insider hebt die Prämisse auf, günstige und ungünstige unbekannte Änderungen glichen sich aus, und er belastet den Würfel gegen den Analysten, der mit einem Teil der ihm verborgenen Fakten arbeitet.
- Jedes Geschäft hat zwei Seiten. Es hilft, den Gedankengang der Person auf der Gegenseite zu verstehen. Warren Buffett schrieb: Wer seit 30 Minuten am Pokertisch sitzt und nicht weiß, wer der Patsy ist, ist selbst der Patsy.
- Wer die Mathematik der Instrumente nicht versteht und nicht sieht, wie das Geschäft für die Gegenseite aussieht, kann selbst die uninformierte Seite sein. Abrams hielt es für wahrscheinlich, dass die Gegenseite klüger war als er.
- Nur weil ein Vermögenswert über- oder unterbewertet ist, ist es nicht notwendig klug, die Fehlbewertung auszunutzen. Versteht der Derivatemarkt die Fehlbewertung des Basiswerts vollständig, hat das Derivat keinen besonderen Vorteil.
- Die Hodges-Neuberger-Regel, das Delta nur bis an den Rand des Bands zurückzuführen, gilt nur unter der Annahme, dass die Gegenpartei eines Optionsgeschäfts die Richtung des Basiswerts nicht vorhersagen kann.
- Es gibt Hinweise, dass Optionskunden teilweise informiert sind. Dann wird das Delta jedes neuen Optionsgeschäfts sofort auf das BSM-Delta gehedgt. Spätere Nachhedges folgen dem Hodges-Neuberger-Schema und erfolgen nur, wenn das Delta das Band verlässt.
- Das Eröffnungsgeschäft nicht so überhedgen, dass dasselbe Richtungsrisiko entsteht wie bei der Gegenpartei, außer Größe und Dauer der direktionalen Handelsfähigkeit des Kunden sind klar. Das verlangt eine umfangreiche Analyse.

## Funktionsweise

- In Volumenbars wird der Kaufanteil bestimmt, über q-Quantile in disjunkte Teilmengen quantisiert und die so entstandene Nachricht mit Kontoyiannis' Lempel-Ziv-Algorithmus auf ihre Entropie geschätzt.
- Die Zeitreihe der kumulativen Verteilungsfunktion dieser Entropie ist das Merkmal zur Prognose von Adverse Selection.
- Market-Making-Algorithmen, die das Orderbuch laufend überwachen und modellieren, erkennen Ungleichgewichte von Angebot und Nachfrage schnell und nutzen sie auf sehr kurzen Zeitebenen aus.
- Eine große ruhende Order, bei Joe viele hundert ES-Kontrakte oder mehr, war für ausgefeilte Market Maker eine leichte Beute.
- Erreichten seine Orders oder Positionen einen bestimmten Anteil des durchschnittlichen Ein-Minuten-Volumens zu dieser Zeit, stiegen die Chancen dramatisch, dass die Trades gegen ihn liefen.
- In Phasen hohen Volumens und hoher Liquidität im Buch waren seine Trades, auch die größeren, eher profitabel.

## Voraussetzungen


## Anwendung im Trading

- Die Abhilfe hatte mit Überzeugung und Psychologie nichts zu tun. Joe musste sich dem neuen Market-Making-Regime anpassen und besser ausführen, indem er die Orders über die Zeit verteilte und so wenig sichtbar wie möglich machte.

## Regeln und Kriterien


## Risiken und Grenzen

- Am Flash Crash vom 6. Mai 2010 hätten Market Maker am steigenden Cross-Entropy-Verlust informierte Händler und eine gefährlich steigende Wahrscheinlichkeit adverser Selektion erkennen können.
- Der Crash entstand durch die Anhäufung tausender Prognosefehler.
- Market Maker hatten erwartet, passive Quotes auf dem Bid ausführen und auf höherem Niveau zurückverkaufen zu können.
- Sie stellten Verkäufern weiter Liquidität zu übermäßig großzügigen Kursen, bis ein Stop-out eine Liquiditätskrise auslöste.

## Beispiele

- In den späten 1980er Jahren boten Verkäufer Puts auf den Nikkei zu einem bemerkenswert billigen Preis an, während der japanische Markt absurd überbewertet war. Japanische Finanzinstitute schrieben diese mehrjährigen Kontrakte und nahmen die gesamte Prämie sofort als Ertrag, weil sie überzeugt waren, ihr Markt falle nie. Nach dem Zusammenbruch verdienten US-Anleger, als die Puts im Wert stiegen. Die Broker nannten als Gegenseite europäische Institute, die übliche Antwort, wenn sie den wahren Vorgang nicht nennen wollen.
- Eine Optionsbox aus Kauf der 35er Calls, Verkauf der 40er Calls, Kauf der 40er Puts und Verkauf der 35er Puts ist bei Verfall immer 5 Dollar wert. Wer das nicht durchrechnet, versteht nicht, dass jemand sie für 4,50 Dollar kaufen und die Gegenseite der Patsy sein kann.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 286–305 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-016-p286-p305|S. 286–305]]
- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 77–96 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-005-p077-p096|S. 77–96]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 1–20 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-001-p001-p020|S. 1–20]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 20–39 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-002-p020-p039|S. 20–39]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-007-p115-p134|S. 115–134]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-036-p666-p685|S. 666–685]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]

## Verwandte Themen
