---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/22 - Marktanomalien & Behavioral Finance/22 - Marktanomalien & Behavioral Finance|22 - Marktanomalien & Behavioral Finance]]"
weitere_hauptthemen: []
unterthema: "Kalendereffekte"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Januar-Effekt


## Kurzdefinition

- Der Januar-Effekt, auch Jahresendeffekt, ist der Befund, dass die Renditen im Januar deutlich höher sind als in jedem anderen Monat.

## Kernaussagen

- Das saisonale Muster der monatlichen einfachen Renditen des CRSP-Decile-1-Index geht hauptsächlich auf den Januar-Effekt zurück.
- Die Januar-Dummy ist 1, wenn der Monat ein Januar ist, und sonst 0; die einfache Regression der Monatsrendite auf diese Dummy entfernt die Saison, die in den Lags 12, 24 und 36 der Autokorrelation sichtbar war.
- Das saisonale Verhalten der monatlichen einfachen Rendite von Decile 1 geht hauptsächlich auf den Januar-Effekt zurück.
- Das angepasste Modell lautet Rt gleich 0,0029 plus 0,1253 mal Jant plus et; die Standardfehler der beiden Schätzungen sind 0,0033 und 0,0115.
- In der R-Ausgabe ist der Januar-Koeffizient 0,125251 mit Standardfehler 0,011546, t-Wert 10,848 und p-Wert unter 2e-16; der Achsenabschnitt 0,002864 hat den t-Wert 0,859 und den p-Wert 0,391.
- Das Bestimmtheitsmaß dieser Januar-Regression ist 0,2016, das adjustierte 0,1999, der residuale Standardfehler 0,06904 bei 466 Freiheitsgraden.
- Die Januar-Dummy besteht aus 39 Wiederholungen einer Eins gefolgt von elf Nullen.
- Nach der Dummy verschwinden in der Stichproben-Autokorrelation der Residuen die seriellen Korrelationen auf den Lags 12, 24 und 36 weitgehend, das saisonale Muster von Decile 1 ist damit entfernt.
- Die Decile-Reihen nach Marktkapitalisierung von NYSE, AMEX und NASDAQ in Übung 2.4 laufen von Januar 1970 bis Dezember 2008 und stammen von CRSP.
- Von 1926 bis 1996 betrug die annualisierte Gesamtrendite des größten NYSE-Dezils 9,84 Prozent und die des kleinsten Dezils 13,83 Prozent (Siegel 1998, S. 93); die Mehrrendite der kleinen Aktien konzentrierte sich auf den Januar, in dem das kleinste Dezil das größte im Schnitt um 4,8 Prozent schlug.
- Es gibt keinen Beleg, dass kleine Aktien im Januar nach üblichen Risikomaßen entsprechend viel riskanter wären.
- Unternehmensgröße und das Bevorstehen des Januars sind dem Markt bekannt, die Überschussrenditen beruhen also auf veralteter Information und widersprechen der halbstrengen Effizienz.
- Sowohl der Small-Firm-Effekt als auch der Januar-Effekt scheinen in den letzten 15 Jahren vor dem Buch verschwunden zu sein, und die frühere Januar-Konzentration ist ein Problem für eine reine Risikodeutung.
- Brauer und Chang (1990) finden einen Januar-Effekt in den Preisen von Closed-End-Fonds, obwohl die Preise der Fondsportfolios keinen Januar-Effekt zeigen. In den Daten dieses Kapitels ist die mittlere Änderung des wertgewichteten Abschlags im Januar signifikant negativ, die Abschläge schrumpfen also im Januar.
- Ritter (1988) erklärt 40 Prozent der Variation des Turn-of-the-Year-Effekts von Jahr zu Jahr mit den Käufen und Verkäufen individueller Anleger. Das passt dazu, dass die Fondskurse von diesem Handel und nicht nur von den Fundamentaldaten geprägt sind.
- Dieselbe Regression der Dezilrenditen auf Markt und Abschlagsänderung ohne die Januar- und Dezemberbeobachtungen lässt die Koeffizienten der Abschlagsänderung für alle zehn Dezile auf dem 1-Prozent-Niveau signifikant, und die Monotonie in der Größe bleibt erhalten. Der Zusammenhang von Tabelle 3.3 ist damit nicht auf den Jahreswechsel beschränkt.
- Brauer und Chang (1990) finden zudem keinen Januar-Effekt in den Portfoliobeständen der Closed-End-Fonds. Das spricht gegen die Erklärung, die Fonds hielten kleine, dünn gehandelte Aktien, deren veraltete Preise den Nettoinventarwert verzerren.
- Die überlegenen Januarrenditen kleiner Firmen hatten in den Vereinigten Staaten sieben Jahrzehnte angehalten und sind in den letzten 15 Jahren verschwunden.
- Ein Portfolio kleiner Firmen, das in jedem Januar zusätzlich 5 Prozent verdient, ist das Beispiel einer völlig offensichtlichen Regularität, die sieben Jahrzehnte bestehen kann.
- Wenn letztlich effizient heißen soll, dass eine solche Januar-Prämie sieben Jahrzehnte überlebt, dann könnten die Märkte letztlich effizient sein; letztlich effizient heißt damit aber nicht effizient.
- Studien der USA und anderer großer Finanzmärkte, darunter Roll (1983) sowie Haugen und Lakonishok (1988), finden durchgängig starke Renditeunterschiede zwischen den Monaten.
- Der Effekt lässt sich auf die ersten zwei Januarwochen zurückführen.
- Er ist bei kleinen Firmen viel stärker ausgeprägt als bei großen, und rund die Hälfte der Small-Firm-Prämie wird in den ersten zwei Januarwochen verdient, Keim (1983) und Reinganum (1983).
- Abbildung 6.15 zeigt einen starken Januar-Effekt in jedem untersuchten großen Finanzmarkt, Haugen und Lakonishok (1988) sowie Gultekin und Gultekin (1983).
- Der Januar-Effekt ist im Durchschnitt in Jahren nach schlechten Börsenjahren nicht größer als in anderen Jahren.
- Länder wie Australien haben ein anderes Steuerjahr und trotzdem einen Januar-Effekt.
- Es gibt viele Versionen des Januar-Effekts. Eine nach Singal 2006 besagt, dass Small-Caps mit den schlechtesten Renditen des vorigen Kalenderjahres im Januar höhere Renditen haben als Small-Caps mit den besten Vorjahresrenditen.
- Die Begründung ist steuerlich: Anleger verkaufen ihre Verlierer im Dezember, um Verlustverrechnung zu nutzen, und dieser zusätzliche Abwärtsdruck fällt im Januar weg, sodass die Preise sich etwas erholen.
- Diese Strategie funktionierte 2006 bis 2007 nicht, im Januar 2008 aber sehr gut. Dieser Januar war ein spektakulärer Monat für Mean-Reversal-Strategien.
- Im Januar 2008 gab es einen großen Handelsskandal bei der Société Générale, der indirekt dazu beigetragen haben kann, dass die Fed vor der Eröffnung eine Notzinssenkung um 75 Basispunkte vornahm. Der Aufruhr traf viele Momentum-Strategien, Mean Reversion profitierte vom ersten scharfen Einbruch und der anschließenden Rettung durch die Fed.
- Nach der Erfahrung des Autors hat sich ein Großteil der Saisonalität an Aktienmärkten in den letzten Jahren abgeschwächt oder ist verschwunden, möglicherweise weil die Gelegenheit weit bekannt ist.
- Der Turn-of-the-Year-Effekt wird mit einem Long im Small-Stock-Index und einem Short in Large-Stock-Indizes umgesetzt, weil die Transaktionskosten weniger als ein Zehntel des Handels des entsprechenden Wertpapierkorbs betragen. Herangezogen werden Roll (1983) und Ritter (1988).
- Der März-Value-Line-Index ist ein geometrisches Mittel von etwa 1.700 Papieren und betont kleine Aktien. Der S&P 500 ist ein wertgewichteter Index von 500 großen Aktien. Der VL/S&P-Spread ist zum Jahresende long kleine und short große Aktien. Jeder Punkt des Spreads ist 500 Dollar wert.
- Bis zum 15. Januar sind die größten Gewinne vorbei, und die Risiken steigen. Im Mittel fällt der Spread in diesem Abschnitt um 0,92 Punkte, bei hoher Varianz.
- Der erwartete Gewinn eines erfolgreichen Trades liegt zwischen 0 und 5 Punkten und im Mittel bei 2,85 Punkten, das sind 1.342,50 Dollar je Spread nach Kommission von 1,5 mal 55 Dollar.
- Vom 15. Dezember bis zum Tag minus 1 gewinnt der Spread im Mittel 0,57 Punkte. 1985 waren es 1,05 und 1986 waren es 3,15 Punkte. Der dünne Handel im Value-Line-Index erlaubt es wenigen Teilnehmern, die Basis im Vorgriff auf die Januarbewegung hochzubieten.
- Die mittlere Standardabweichung des VL/S&P-Spreads liegt bei etwa 3,0. Zusammen mit dem Mittel 2,85 folgt aus der angenäherten Gewinnverteilung ein optimaler Kelly-Einsatz von 74 Prozent des Vermögens.
- Bei Fractional Kelly von 25 Prozent oder weniger übersteigt die Wahrscheinlichkeit, das Vermögen zu verzehnfachen bevor es halbiert wird, 90 Prozent, bei mehr als der Hälfte der maximalen Wachstumsrate. Quarter Kelly hat eine Chance von über 99 Prozent, 10 Millionen Dollar vor dem Ruin zu erreichen.
- Nach Ibbotson, 1926 bis 1985, haben Small Stocks die gewöhnlichen Aktien im kumulierten Vermögen um mehr als 4 zu 1 geschlagen. Der Vorsprung liegt vollständig in den letzten zwei Jahrzehnten, und die meisten Gewinne liegen im Bullenmarkt ab 1974. Die Zahlen sind vor Steuern.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Der Turn-of-the-Year-Effekt kleiner US-Aktien im Januar lässt sich über eine Long-Position in einem Small-Stock-Index und Short-Positionen in Indizes großer Aktien ausnutzen, weil Kommissionen plus Markteinfluss weniger als ein Zehntel der Kosten eines Korbs der entsprechenden Titel betragen.
- Mit Daten von 1976 bis Januar 1987 berechnen Clark und Ziemba (1987), dass die wachstumsoptimale Strategie 74 Prozent des Kapitals in diese Gelegenheit investiert. Deshalb werden anteilige Kelly-Strategien empfohlen. Siehe auch Ziemba (1994).
- Wiederholte Warengeschäfte, einschließlich dieses Januar-Geschäfts mit Aktienindex-Futures, lassen sich als Kapitalwachstumsproblem modellieren, wenn Margin-Anforderungen, das tägliche Mark-to-Market und andere praktische Einzelheiten angepasst werden.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Der Index umfasst Januar 1970 bis Dezember 2008, 468 Beobachtungen; der Zeitplot zeigt kein klares Saisonmuster, die Stichprobenautokorrelation aber signifikante Lags bei 1, 12, 24 und 36.
- Ein saisonales Modell der Form (1 minus phi1 B) mal (1 minus phi12 B hoch 12) mal Rt gleich (1 minus θ12 B hoch 12) mal at wird identifiziert.
- Die bedingte Likelihood liefert (1 minus 0,18 B) mal (1 minus 0,87 B hoch 12) mal Rt gleich (1 minus 0,74 B hoch 12) mal at, mit Residualstandardabweichung 0,069; die saisonalen AR- und MA-Koeffizienten liegen in ähnlicher Größenordnung.
- Die exakte Likelihood liefert (1 minus 0,188 B) mal (1 minus 0,951 B hoch 12) mal Rt gleich (1 minus 0,997 B hoch 12) mal at, mit Residualstandardabweichung 0,063; die saisonalen Faktoren heben sich nahezu auf und deuten auf deterministische Saisonalität.
- Die Kleinste-Quadrate-Regression lautet Rt gleich 0,0029 plus 0,1253 mal der Januar-Dummy plus Fehler, mit Standardfehlern 0,0033 und 0,0115.
- In R sind die Schätzer 0,002864 und 0,125251 mit Standardfehlern 0,003333 und 0,011546; der t-Wert des Januarterms ist 10,848, der Residualstandardfehler 0,06904 bei 466 Freiheitsgraden, R² gleich 0,2016 und das adjustierte R² gleich 0,1999.
- Nach dieser Dummy-Regression verschwinden die seriellen Korrelationen bei den Lags 12, 24 und 36 weitgehend.
- Die R-Schätzung mit Mittelwert gibt ar1 gleich 0,1769, den saisonalen AR-Koeffizienten 0,9882, den saisonalen MA-Koeffizienten minus 0,9144 und den Intercept 0,0118, mit Standardfehlern 0,0456, 0,0093, 0,0335 und 0,0129; die Residualvarianz wird auf 0,004717 geschätzt.
- Abbildung 6.12 zeigt die durchschnittlichen Renditen nach Monat für US-Aktien, der Text nennt 1926 bis 1983 und die Bildunterschrift 1927 bis 2010.
- Abbildung 6.13 zeigt die Januarrenditen nach Größe und Risikoklasse für 1935 bis 1986, Quelle Ritter und Chopra (1989).
- Der Backtest auf den S&P 600 kauft das unterste Dezil der Vorjahresrenditen und verkauft das oberste leer. Die Portfoliorendite ist die halbe Differenz der mittleren Januar-Renditen minus zweimal 0,0005 Einwegkosten, also zweimal 5 Basispunkte.
- Das Programm gibt als letzten Haltetag und Portfoliorendite aus: 20051230 minus 0,0244, 20061229 minus 0,0068 und 20071231 plus 0,0881.
- lastdayofDec beginnt 2004, deshalb wird 2004 aus lastdayofJan entfernt, damit jedes Januar-Ende nach dem zugehörigen Dezember-Ende liegt.
- Fünf VL/S&P-Spreads auf einem spekulativen Konto von 100.000 Dollar entsprachen etwas weniger als 25 Prozent Fractional Kelly. Gekauft wurde am 17. Dezember 1986 bei einem Spread von −22,18, nahe dem Tief um den 15. Dezember, und bei −16,47 geschlossen, mit einem Gewinn von 5,55 Punkten je Kontrakt oder 14.278,50 Dollar nach Transaktionskosten.

## Unterschiedliche Quellenpositionen

- Reinganum erklärt den Effekt mit steuerlichen Verlustverkäufen zum Jahresende bei Aktien, die Geld verloren haben: die Kurse werden im Dezember unter den wahren Wert gedrückt und dieselben Aktien im Januar zurückgekauft.
- Als Beleg gilt, dass der Effekt bei Aktien stärker ist, die im Vorjahr schlechter gelaufen sind.
- Wash-Sale-Regeln verbieten, dieselbe Aktie innerhalb von 30 Tagen zu verkaufen und zurückzukaufen, deshalb wird substituiert: ein Anleger verkauft Aktie A und kauft später B, ein anderer umgekehrt.
- Eine zweite Erklärung bindet den Effekt an institutionellen Handel: das Verhältnis von Käufen zu Verkäufen der Institutionen fällt in den Tagen vor dem Jahreswechsel deutlich unter den Durchschnitt und steigt in den Folgemonaten darüber.
- Das Ausbleiben institutioneller Käufe drückt die Kurse vor dem Jahreswechsel und treibt sie danach; Abbildung 6.14 illustriert das.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-006-p096-p115|S. 96–115]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-007-p115-p134|S. 115–134]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 77–96 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-005-p077-p096|S. 77–96]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 172–191 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-010-p172-p191|S. 172–191]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 153–172 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-009-p153-p172|S. 153–172]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]

## Verwandte Themen
