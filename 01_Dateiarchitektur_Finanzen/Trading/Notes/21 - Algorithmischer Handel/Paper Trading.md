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
aktualisiert: 2026-12-13
---

# Paper Trading


## Kurzdefinition

- Paper Trading ist die Lebenszyklus-Stufe, in der die Strategie auf einem Live-Feed in Echtzeit läuft.

## Kernaussagen

- Die Performance erfasst Latenzen beim Einlesen der Daten, bei der Berechnung und bei der Ausführung sowie weitere Zeitabstände zwischen Beobachtung und Positionierung.
- Paper Trading dauert so lange, bis genug Evidenz vorliegt, dass die Strategie wie erwartet arbeitet.
- Die Stufe folgt auf das Embargo.
- Erst die anschließende Graduation lässt die Strategie eine echte Position führen, allein oder als Teil eines Ensembles.
- Paper Trading ist der ultimative Out-of-Sample-Test. Das Modell auf tatsächlich ungesehenen Daten laufen zu lassen, ist der verlässlichste Test außer dem echten Handel.
- Es erlaubt einen ehrlichen Out-of-Sample-Test, deckt oft Look-ahead-Fehler im Programm auf und macht auf operative Fragen aufmerksam. Die Ausführung steht in Kapitel 5.
- Nach dem Bau des automatischen Handelssystems ist es auf einem Paper-Trading-Konto zu testen, sofern der Broker eines bereitstellt.
- Der Hauptnutzen ist, Softwarefehler des ATS zu finden, ohne viel echtes Geld zu verlieren. Praktisch ist das der einzige Weg dazu.
- Oft tritt beim Paper Trading ein grober Look-ahead Bias zutage: ein entscheidendes Datum ließ sich vor der Order nicht beschaffen. Dann beginnt der Entwurf von vorn.
- Paper Trades und P&L werden mit den theoretischen Trades und dem P&L des Backtests auf den jüngsten Daten verglichen. Liegt die Differenz nicht an Transaktionskosten einschließlich erwarteter Ausführungsverzögerung, hat die Software wahrscheinlich Fehler.
- Paper Trading liefert Intuition über die P&L-Volatilität, das typisch gebundene Kapital, die Trades pro Tag und operative Schwierigkeiten einschließlich Datenproblemen. Ein Backtest zeigt die operativen Schwierigkeiten nicht.
- Paper Trading über einen Monat oder länger kann Data-Snooping-Bias aufdecken, weil es ein echter Out-of-Sample-Test ist.
- Die Beachtung des Paper-Systems lässt mit der Zeit nach. Vernachlässigung und Bedienfehler drücken die Performance, sodass Data-Snooping-Bias gewöhnlich erst mit wenig echtem Kapital erkannt wird.
- Paper Trading schätzt die Transaktionskosten realistischer.

## Funktionsweise


## Voraussetzungen

- Die Beförderung aus dem Embargo setzt voraus, dass die Performance auf Daten nach dem Backtest-Ende mit den Backtest-Ergebnissen konsistent ist.
- Ohne Paper-Trading-Konto des Brokers lässt sich eine API kaum testen, ohne echte Verluste zu riskieren.
- Ohne API ist hochfrequenter quantitativer Handel unmöglich. Die API soll Live-Daten empfangen, Orders erzeugen und sie automatisch zur Ausführung ins Konto schicken.

## Anwendung im Trading

- Ein Walk-Forward-Test kann in Form von Paper Trading durchgeführt werden.
- Besser wird das Modell mit echtem Geld bei minimalem Hebel gehandelt, damit auch die Aspekte geprüft werden, die selbst dem Paper Trading entgehen.
- Die meisten Trader wären zufrieden, wenn der Live-Handel eine Sharpe Ratio besser als die Hälfte des Backtest-Wertes erzeugt.

## Regeln und Kriterien

- Wird eine veröffentlichte Strategie nur nachgerechnet und werden ihre Parameter auf der Spanne zwischen Veröffentlichung und eigenem Test nicht optimiert, ist diese Spanne ein echtes Out-of-Sample und so gut wie Paper Trading.
- Die Vorbereitung der Orders vor der Eröffnung ist eng bemessen. Im Beispiel dauerten Laden und Parsen aller historischen Daten etwa 20 Minuten und die Übermittlung aller Orders etwa 15 Minuten. Hängt die Strategie von Daten oder Nachrichten vor der Eröffnung ab, die höchstens 35 Minuten alt sein dürfen, braucht es eine andere Ausführungsumgebung oder eine geänderte Strategie. Diese Zeitgrenzen werden erst im Paper Trading sichtbar.

## Risiken und Grenzen

- Selbst der sorgfältigste Backtest kann Probleme nicht zeigen, die nach einigen Monaten Paper Trading oder echtem Handel offensichtlich werden. Die Backtest-Fragen lassen sich nach dem Livegang erneut prüfen.

## Beispiele

- Paper-Trading-Konten bieten nach Kenntnis des Autors Interactive Brokers, Genesis Securities, PFG Futures für Futures und Oanda für den Devisenhandel.
- Ein Simulator-Konto, Beispiel das Demo-Konto von Interactive Brokers, spielt vergangene Quotierungen so ab, als wären sie Echtzeit. Ein automatisches Programm kann zu jeder Tageszeit gegen diese Quotierungen handeln, um das Programm zu prüfen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 20–39 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 87–106 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-007-p087-p106|S. 87–106]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 138–150 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-010-p138-p150|S. 138–150]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]

## Verwandte Themen
