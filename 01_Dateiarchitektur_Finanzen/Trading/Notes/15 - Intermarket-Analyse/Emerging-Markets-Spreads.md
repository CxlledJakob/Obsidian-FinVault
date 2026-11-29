---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/15 - Intermarket-Analyse/15 - Intermarket-Analyse|15 - Intermarket-Analyse]]"
weitere_hauptthemen: []
unterthema: "Risikoindikatoren"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Emerging-Markets-Spreads


## Kurzdefinition


## Kernaussagen

- Für Schwellenländer ist es nützlich, den Fünfjahres-CDS relativ zur Währung zu beobachten. Der Fünfjahres-CDS Mexikos und der mexikanische Peso sind zu etwa 75 Prozent korreliert, Abbildung 7.9, Bloomberg.
- Verschlechtert sich die Kreditqualität einer Schwellenökonomie, wird ihre Währung in der Regel weniger begehrt.
- Ein Korb aus Schwellenländerwährungen gegen einen Korb aus Fünfjahres-CDS der Schwellenländer eignet sich, wenn man Währungskörbe handeln will.
- Fünfjahres-CDS wirken in Carry- oder Korbstrategien, in denen Währungen relativ verglichen werden. Abbildung 7.10 zeigt das einfache Paar australischer Dollar gegen mexikanischen Peso und den Fünfjahres-CDS-Spread Australien gegen Mexiko, Bloomberg.
- Die Aktienrisikoprämie eines jeden Marktes lässt sich schreiben als Basisprämie eines reifen Aktienmarktes plus Länderprämie. Als Basis verwendet Damodaran 4,31 Prozent, geometrischer Durchschnitt US-Aktien über Treasury Bonds 1928 bis 2010.
- Historische Prämien außerhalb der USA sind doppelt heikel. Auch die Märkte Deutschlands, Italiens und Frankreichs waren bis vor zwei Jahrzehnten von wenigen großen Firmen dominiert, viele Geschäfte blieben privat, und der Handel beschränkte sich auf wenige Titel. Schwellenländer haben oft nur zehn Jahre oder weniger verlässliche Historie und sehr große Standardabweichungen; ihre historischen Prämien sollen nicht in Risiko-Rendite-Modellen verwendet werden.
- Drei Wege zur Länderprämie: Default Spreads der Staatsanleihen, relative Standardabweichung der Aktienmärkte, und eine Mischung aus Default Spread und relativer Aktienvolatilität.
- Relative Standardabweichung: Aktienrisikoprämie des Landes gleich US-Prämie mal (Standardabweichung des Landes geteilt durch Standardabweichung der USA). Mit US-Prämie 4,31 Prozent, USA 20 Prozent und Indonesien 35 Prozent: 4,31 mal (35/20) gleich 7,54 Prozent gesamte Prämie, Länderprämie 7,54 minus 4,31 gleich 3,23 Prozent.
- Gemischter Weg: Länderaktienrisikoprämie gleich Länder-Default-Spread mal (Standardabweichung des Aktienmarktes geteilt durch Standardabweichung der Länderanleihe). Brasilien Januar 2011, Moody's Baa3, Spread 2,00 Prozent, annualisierte Aktienvolatilität der vorangegangenen zwei Jahre 17,65 Prozent, dollardenominierte Staatsanleihe 7,32 Prozent: 2,00 mal (17,65/7,32) gleich 4,82 Prozent. Zuzüglich der reifen Prämie von 4,31 Prozent ergibt das 9,13 Prozent gesamte Aktienrisikoprämie.
- Anleihe-Spread und relative Aktienstandardabweichung liefern niedrigere Länderprämien als der gemischte Weg. Damodaran hält die höheren Prämien des letzten Weges für die nahe Zukunft für am realistischsten; Länder können aber reifen und weniger riskant werden, so wie Firmen.
- Über längere Horizonte werden die Abstände der Standardabweichungen von Aktien und Anleihen kleiner, Siegel zufolge sinkt die Aktienvolatilität mit dem Zeithorizont, und die Aktienländerprämie konvergiert gegen den Anleihe-Spread. Brasilien: 4,82 Prozent für das nächste Jahr, danach Rückgang Richtung 2,00 Prozent oder noch niedriger.
- Betas derselben Branche können über Märkte reisen, etwa Stahl in den USA und Stahl in Indonesien. Gleiche Betas bedeuten nicht gleiche Eigenkapitalkosten: die indonesische Schätzung enthält eine Länderprämie, die US-Schätzung nicht, und die indonesischen Kosten liegen deshalb deutlich höher.
- Ausnahme beim Reisen der Betas: ein Produkt kann in einem Markt diskretionär sein und im anderen nicht. Telefondienst gilt in den meisten entwickelten Märkten als nicht diskretionär und in Schwellenmärkten als diskretionär. Telekom-Betas aus entwickelten Märkten unterschätzen das Beta einer Schwellenländer-Telekom; die Vergleichsgruppe sollte auf Telekomfirmen in Schwellenmärkten beschränkt werden.
- Im März 2008 betrug der Default Spread Brasiliens 2,00 Prozent, und der Bovespa war etwa 1,83-mal so volatil wie die brasilianische Staatsanleihe. Die Länderaktienrisikoprämie ist 3,66 Prozent. Zusammen mit einer reifen Marktprämie von 4 Prozent geht sie in die Eigenkapitalkosten ein.
- Diese Kosten können über die Zeit sinken, wenn Brasilien als Markt reift und das Länderrisiko fällt.
- Eine Firma wie Embraer, die den Großteil der Erlöse außerhalb Brasiliens erzielt, kann argumentieren, sie sei dem Länderrisiko weniger ausgesetzt, als es das Beta unterstellt. Lambda trennt diese Exposure vom Beta. Die zwei Schätzungen für Embraer sind 0,15 aus den Erlösen und 0,27 aus der Regression der Aktie auf die brasilianische Dollar-Anleihe.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Die relative Standardabweichung scheitert an unterschiedlichen Marktstrukturen und an Liquidität: sehr riskante Schwellenmärkte können niedrige Standardabweichungen haben, weil sie illiquide sind, und die Prämie wird dann unterschätzt. Außerdem werden die Standardabweichungen meist in Landeswährung gemessen; die USA in Dollar, Indonesien in Rupien. Beheben lässt sich das, indem beide in derselben Währung geschätzt werden.
- Der gemischte Weg unterstellt die Wahl zwischen Anleihe und Aktie desselben Landes, die relative Standardabweichung die Wahl zwischen Aktienmärkten. Wer auf eine dollardenominierte brasilianische Staatsanleihe 11 Prozent verdienen kann, gibt sich nicht mit 10,5 Prozent erwarteter Aktienrendite in Dollar zufrieden. Einwand: der Anleihezins ist eine versprochene, keine erwartete Rendite.
- Wenn die Regierung keine Lokalwährungsanleihen hat, keine Forwards oder Futures auf die Währung existieren und die erwartete lokale Inflation schwer zu schätzen ist, soll die Bewertung in eine andere Währung wechseln, etwa Euro oder Dollar, statt eine nigerianische oder vietnamesische Firma in Landeswährung zu bewerten. Künftige Wechselkurse werden trotzdem gebraucht.

## Beispiele

- Embraer 2008: etwa 9 Prozent der Erlöse aus Brasilien, die durchschnittliche brasilianische Firma 60 Prozent, Lambda 0,15. Tata Consulting Services und Embraer erzielen weniger als 10 Prozent ihrer Erlöse im Heimatmarkt und sollen deshalb niedrige Lambdas gegen den lokalen Markt haben.
- Mit Lambda 0,27, Beta 0,88, Treasury 3,8 Prozent, reifer Prämie 4 Prozent und Länderprämie 3,66 Prozent betragen die Dollar-Eigenkapitalkosten 8,31 Prozent. Ohne eigenes Lambda, das Beta also auch als Ländermaß, sind es 10,54 Prozent.

## Unterschiedliche Quellenpositionen

- Es gibt die Position, Länderrisiko sei diversifizierbar und eine Länderprämie entfalle. Die Gegenposition schätzt die Prämie aus dem Anleihe-Spread oder aus der Aktienvolatilität. Stulz (1999) trennt segmentierte Märkte, in denen die Prämien je Markt verschieden sein können, von offenen Märkten, in denen Anleger über Märkte hinweg investieren können.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-007-p115-p134|S. 115–134]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-010-p172-p191|S. 172–191]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-012-p210-p229|S. 210–229]]

## Verwandte Themen
