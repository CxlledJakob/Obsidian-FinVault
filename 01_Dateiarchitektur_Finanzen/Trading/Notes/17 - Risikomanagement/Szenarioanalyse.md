---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Szenarioanalyse


## Kurzdefinition


## Kernaussagen

- Statt der Geschichte sollen Szenarien simuliert werden, denn ein gewöhnlicher Backtest ist eine historische Simulation und lässt sich leicht überfitten.
- Die Geschichte ist nur der realisierte Zufallspfad und hätte völlig anders sein können.
- Eine Strategie soll unter einer breiten Spanne von Szenarien profitabel sein, nicht nur auf dem anekdotischen historischen Pfad.
- Das Ergebnis von Tausenden Was-wäre-wenn-Szenarien zu überfitten ist schwerer.
- Vergangene Beobachtungen lassen sich auch dazu nutzen, Szenarien zu simulieren, die in der Vergangenheit nicht eingetreten sind; dieser weitere Gebrauch ist viel weniger bekannt als die historische Simulation.
- Das Ziel der Backtest-Cross-Validation ist nicht historisch genaue Performance, sondern künftige Leistung aus einer Reihe von Out-of-Sample-Szenarien.
- Die Cross-Validation prüft k alternative Szenarien, von denen nur eines der historischen Folge entspricht.
- Das CV-Ergebnis zeigt nicht, wie die Strategie in der Vergangenheit gelaufen wäre, sondern wie sie künftig unter verschiedenen Stressszenarien abschneiden kann.
- Tabelle B.6 vergleicht 60/40- und Parity-Portfolios mit und ohne zwölfmonatiges absolutes Momentum insgesamt und nach Dekaden, 1974 bis 2012. Das Parity-Portfolio mit absolutem Momentum hält durchgehend die höchste Sharpe Ratio und den niedrigsten Drawdown.
- Bei niedrigem Wachstum und niedriger Inflation können Anleihen das Portfolio tragen. Bei hoher Inflation und hohem Wachstum können Aktien und REITs es tragen.
- Die Differenz der Monatsrenditen des Parity-Portfolios mit und ohne zwölfmonatiges absolutes Momentum zeigt 2008 bis 2009 etwas höhere Volatilität. Die Trendlinie der durchschnittlichen Renditedifferenz blieb über die Zeit konstant.
- Von 1900 bis 2012 lag die Wahrscheinlichkeit einer negativen Realrendite des 60/40 bei 35 Prozent für ein Jahr, 20 Prozent für fünf Jahre und 10 Prozent für zehn Jahre, bei einem realen Maximum Drawdown von 66 Prozent.
- Abbildung B.13 zerlegt den Maximum Drawdown in Fenster von 1, 3, 6 und 12 Monaten. Abbildung B.14 zeigt ihn im rollierenden Fünfjahresfenster von 1979 bis 2012. Abbildung B.18 zeigt die Quartilsspannen der rollierenden Zwölfmonatsrenditen, 1975 bis 2012.
- Staatliche Eingriffe lassen sich in der Szenarioanalyse berücksichtigen. Mit der Expectations-Infrastruktur lässt sich die mögliche Wirkung auf den Shareholder Value beziffern.
- Basisraten dienen dazu, große Kursbewegungen zu beurteilen und die Wahrscheinlichkeit der Ausgänge zu beziffern. Sie geben eine Orientierung für Kauf, Verkauf oder Halten.
- Untersucht wurden 5.400 Fälle über 25 Jahre, in denen eine Aktie an einem Tag um 10 Prozentpunkte gegenüber dem S&P 500 fiel, getrennt nach Gewinnereignissen und Ereignissen ohne Gewinnmeldung.
- Vor dem Rückgang wurden Momentum, Bewertung und Qualität gemessen. Zusätzliche Faktoren verkleinern die Referenzklassen, machen die Beobachtungen aber ähnlicher.
- Berechnet wurden die durchschnittlichen Überschussrenditen der folgenden 30, 60 und 90 Handelstage.
- Parallel dazu 6.800 eintägige relative Kursgewinne von mindestens 10 Prozentpunkten über ein Vierteljahrhundert. Anstiege infolge von Übernahmen wurden entfernt, weil Gewinne sonst schwerer zu deuten sind als Verluste.
- Kaufsignale waren häufiger bei schwachem Momentum und attraktiver Bewertung, Verkaufssignale häufiger bei positivem Momentum und einer Bewertung mit hohen Erwartungen.
- Der Kategoriedurchschnitt ist nur eine naive Vorgabe. Jede Kategorie hat eine Renditeverteilung, und die Überschussrendite im Einzelfall kann vom Mittel abweichen.

## Funktionsweise

- Eine Antwort auf die Frage nach einem Stressszenario ist, die Beobachtungen in ein Testset mit dem gewünschten Zeitraum und ein Trainingsset mit dem Rest zu teilen.
- Für jeden Zeitraum des Backtests wird die Leistung eines Klassifikators simuliert, der alles außer diesem Zeitraum kannte.
- Eine Analyse des erwarteten Werts braucht Wahrscheinlichkeiten für Szenarien des Wertauslösers, typischerweise des Umsatzwachstums, und Ergebnisse aus der Expectations Infrastructure; eine Revisionschance entsteht, wenn der Markt ein Ergebnis übersieht oder seine Wahrscheinlichkeit zu hoch oder zu niedrig ansetzt.
- Makroschocks, scharfe Änderungen von Rohstoffpreisen wie Öl, Naturkatastrophen wie Hurrikans und Erdbeben, Inflation, geopolitische Unruhe und Notenbankpolitik, lassen sich über die Branchenkarte auf Wirtschaft, Branche und Firma und dann auf Umsatz, operative Kosten und Investitionen sowie auf die sechs Wertfaktoren bis zu Umsatzwachstum, operativer Marge und inkrementeller Investitionsquote durchrechnen.
- Zahlenmäßige Wahrscheinlichkeiten sind Wörtern vorzuziehen: dem Ausdruck reale Möglichkeit ordneten Tausende Menschen Werte zwischen 25 und 85 Prozent zu, etwa statt einer vagen Formulierung eine Wahrscheinlichkeit von 70 Prozent, dass das Umsatzwachstum im nächsten Jahr 10 Prozent übersteigt.
- Wegweiser prüfen die These unterwegs: die genannte Wachstumsrate sollte mit der genannten Häufigkeit eintreten, abweichende Ergebnisse sind der Anlass, die These zu revidieren, und ein Grund zum Ausstieg ist, dass die Analyse danebenliegt.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Overprecision, das übertriebene Vertrauen, den künftigen Verlauf zu kennen, ist ein häufiger Fehler beim Festlegen von Szenarien und Wahrscheinlichkeiten; ein Premortem nach Gary Klein, etwa ein Zeitungsartikel ein Jahr nach einer Übernahme mit den Gründen des Scheiterns, öffnet das Feld der Ergebnisse.
- Tetlock fand, dass Expertenprognosen politischer, sozialer und ökonomischer Ausgänge kaum besser waren als der Zufall und nur geringfügig besser als die von beiläufig informierten Laien, bei höherem Vertrauen als Können; Expectations-Investoren rechnen deshalb nicht damit, besser zu prognostizieren als die Experten, und halten eine Spanne makrogetriebener Ergebnisse offen.

## Beispiele

- Anleger fragen oft, wie eine Strategie in einem Stressszenario abgeschnitten hätte, das so unvorhersehbar war wie die Krise 2008, die Dotcom-Blase, der Taper Tantrum oder der China-Schrecken 2015 bis 2016.
- Ein Klassifikator, trainiert vom 1. Januar 2009 bis 1. Januar 2017 und getestet vom 1. Januar 2008 bis 31. Dezember 2008, liefert für 2008 keine historisch genaue Leistung, weil das Training Daten nutzt, die erst nach 2008 verfügbar waren.
- Das Ziel dieses Tests war, eine Strategie, die 2008 nicht kannte, einem Stressszenario wie 2008 auszusetzen.
- Die Forscher teilten die frühe Marktreaktion auf die Coronavirus-Pandemie 2020 in drei Phasen: Inkubation vom Jahresbeginn bis 17. Januar, Ausbruch vom 20. Januar bis 21. Februar und Fieber vom 24. Februar bis 20. März, endend am Jahrestief der Aktienmärkte; alle Renditen sind risikobereinigt.
- Nahrung und Lebensmitteleinzelhandel hatten in Inkubation und Ausbruch schwache Renditen und outperformten im Fieber scharf, als der Markt das Ausmaß der Krise nachzog; Hotels, Restaurants und Freizeit lagen anfangs relativ neutral und fielen dann steil.
- Aktien von Firmen mit hoher Verschuldung hatten im Fieber schlechtere Renditen als die mit niedriger Verschuldung; Geschäfte mit hohen Fixkosten wie Hotels und Fluggesellschaften haben tendenziell auch überdurchschnittlichen finanziellen Leverage und standen vor existenziellen Drohungen, Firmen mit hohen Cashbeständen schnitten gut ab, weil sie den Sturm überstehen konnten.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 210–229 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-012-p210-p229|S. 210–229]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 229–248 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-013-p229-p248|S. 229–248]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 552–571 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-030-p552-p571|S. 552–571]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 685–704 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-037-p685-p704|S. 685–704]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 704–723 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-038-p704-p723|S. 704–723]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-039-p723-p742|S. 723–742]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]

## Verwandte Themen
