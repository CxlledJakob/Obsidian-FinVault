---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Verlustrisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Risk of Ruin


## Kurzdefinition


## Kernaussagen

- Ein optimaler Hebel impliziert, dass das Konto historisch nie ruiniert wird, das Eigenkapital also nie null erreicht.
- Ist der maximale Drawdown minus 100 Prozent, ist auch die zusammengesetzte Wachstumsrate minus 100 Prozent; dieser Hebel ist nicht optimal.
- Ein überschätzter Kelly-Hebel, durch überschätzten Mittelwert oder unterschätzte Varianz, führt bei ausreichender Höhe schließlich zum Ruin.
- Nichtgaußische Renditen können den Kelly-Hebel schon im Backtest auf einen maximalen Drawdown von minus 1 bringen.
- Half-Kelly wird gewählt, weil die Folge eines zu hohen Hebels der Ruin sein kann und die Folge eines zu niedrigen nur eine geringere Wachstumsrate ist.
- Das Verkaufen in die Verluste wegen konstanten Hebels kann eine Ansteckung auslösen, wie beim Zusammenbruch der Quant-Fonds im August 2007: ein Fonds liquidiert ähnliche Positionen, die anderen erleiden Verluste und müssen ebenfalls liquidieren.
- Am 6. Mai 2010 wurde eine Sell-Stop-Order auf Accenture zu 0,01 Dollar je Aktie ausgeführt, weil Market Maker im Stress nur ein Stub Quote von 0,01 Dollar halten mussten und die Liquidität zugleich verschwand.
- Es gibt ein für das langfristige Überleben optimales Maß an Risikoübernahme; ein risikoneutraler Investor kann sehr hohe erwartete Renditen erzielen und doch mit Beinahe-Sicherheit bankrottgehen (Merton und Samuelson 1974).
- Viele Arbitrageure leihen Geld und Wertpapiere und können von den Kreditgebern liquidiert werden, wenn die Preise gegen sie laufen und der Wert der Sicherheiten fällt.
- Eine höhere erwartete Rendite der Noise Trader ist mit einer hohen langfristigen Wahrscheinlichkeit niedrigen Vermögens vereinbar, weil ihre Renditevarianz größer ist. Unter rationalen Investoren haben logarithmische Präferenzen die höchste Wahrscheinlichkeit, das Vermögen über einer Schwelle zu halten (Merton und Samuelson 1974).
- De Long et al. (1991) zeigen, dass überkonfidente Noise Trader bessere langfristige Überlebenschancen haben können als rationalere, stärker risikoaverse Arbitrageure, wenn beide risikoaverser sind als bei logarithmischer Präferenz.
- Selbst wenn Noise Trader Vermögen verlieren, kehren sie zurück, weil sie Arbeitseinkommen verdienen und in jeder Periode neue Noise Trader hinzukommen; der Satz, Irrationalität werde aus dem Markt gedrängt, ist deshalb nicht haltbar.
- Wird eine Wertpapierleihe gekündigt, muss der Leerverkäufer sofort zurückkaufen, und ein Short Squeeze durch große Halter kann die Prämie sehr groß machen.
- Ein Preis über dem Erwartungswert garantiert dem Anbieter Gewinn nur, wenn er die lange Frist im Geschäft bleibt. Über lange Zeit gleichen sich Glück und Pech aus.
- Vor der langen Frist muss die kurze Frist überlebt werden. Dass die Zahl eines Spielers zwanzigmal nacheinander trifft, ist sehr unwahrscheinlich, nach den Wahrscheinlichkeitsgesetzen aber möglich. Geht der Anbieter dadurch aus dem Geschäft, erreicht er die lange Frist nie.
- Auch ein richtig berechneter theoretischer Optionswert lässt offen, wie das kurzfristige Pech beherrscht wird, das zu jeder Wahrscheinlichkeitsrechnung gehört. Risikosteuerung ist mindestens so wichtig wie die Berechnung des theoretischen Werts.
- Ist das Kasino nur mit 50.000 Dollar hinterlegt, ruiniert ein Verlust von 70.000 Dollar auf eine Wette von 2.000 Dollar den Betrieb. Die Auszahlung ist 72.000 Dollar abzüglich des Einsatzes. Mit dem Ende des Betriebs entfällt der 5-Prozent-Vorteil, weil diese Erwartung nur langfristig gilt.
- Zwei sich ausschließende Wetten von je 1.000 Dollar begrenzen den schlimmsten Verlust auf 34.000 Dollar, bei derselben möglichen Einnahme von 2.000 Dollar wie bei der einzelnen Wette von 2.000 Dollar.
- Wer kurzfristig aus dem Spiel ausscheidet, kann die langfristige Wahrscheinlichkeit nicht mehr nutzen. Spreading ist das Mittel, dieses Ausscheiden durch kurzfristiges Pech zu vermeiden.
- Bei der Größe 400 mal 100 wird aus einem erhofften Gewinn von 200,00 ein Verlust von 200,00, wenn die zu 4,00 verkauften Calls bei einer Volatilität von 45 statt 35 Prozent 4,50 wert sind.
- Eine Strategie, die in der Hälfte der Fälle 7000 Dollar Gewinn und in der anderen Hälfte 5000 Dollar Verlust macht, hat langfristig im Schnitt 1000 Dollar Gewinn. Verliert sie beim ersten Mal 5000 Dollar und sind nur 3000 Dollar Kapital da, kann der Händler die späteren Gewinnfälle nicht mehr erleben.
- Kein Händler geht eine Strategie ein, bei der kurzfristiges Pech die Handelskarriere beenden kann. Glück und Pech gleichen sich nur über lange Zeiträume aus. Jeder Händler muss seine Finanzen so führen, dass die unvermeidlichen Pechphasen ihn nicht ruinieren, auch wenn er geschickt handelt.
- Wer eine vernünftige Fehlermarge lässt, soll selbst mit seinen Verlusten nicht im finanziellen Ruin enden.
- Wer eine Position nur dadurch anpasst, dass er immer weiter überteuerte Optionen verkauft, vergrößert sie, im Beispiel von 20 auf 48 mal 31. Eine sehr schnelle Bewegung kann er dann nicht überleben. Einem neuen Händler wird geraten, Anpassungen zu vermeiden, die die Größe erhöhen.
- Manchmal ist die richtige Antwort, den Spread zu verkleinern und dabei Theoretical Edge aufzugeben. Wer das nicht über sich bringt, etwa verkaufte Optionen billiger zurückzukaufen, riskiert eine kurze Handelskarriere.
- Die Maximierung der langfristigen zusammengesetzten Wachstumsrate schließt den Ruin ein, also Eigenkapital null oder darunter durch einen Verlust. Ist der Ruin irgendwann mit positiver Wahrscheinlichkeit erreichbar, sind langfristiger Reichtum und langfristige Wachstumsrate sicher null.
- Der eingesetzte Hebel ist der kleinere aus Half-Kelly und dem Hebel, den der schlimmste historische Einperiodenverlust bei dem noch hingenommenen Einperioden-Drawdown erlaubt.
- Ein historisch noch nie beobachtetes Szenario bleibt in den theoretischen Modellen stumm.
- Überhebeln kann das Eigenkapital auslöschen. Bei Amaranth Advisors 2006 löschte ein Verlust von 6 Milliarden Dollar auf einem einzigen Natural-Gas-Kalenderspread das Eigenkapital des Fonds.
- Eine Anlage verlangt das Versprechen der Kapitalsicherheit; ein hoher Grad an Gewissheit ist vorausgesetzt, auch wenn manche Anlagen Geld verlieren.
- Selbst bei stark günstigen Chancen ist es unklug, alles auf einen einzigen Dreh zu setzen; die kleinen Vorteile zählen wenig, wenn das ganze Geld auf einer Zahl liegt.
- Zu viel Risiko, um Aufmerksamkeit und Interesse zu erzwingen, setzt übergroßen Verlusten und potenziellem Ruin aus.
- Nach der Gewöhnung an ein Risikoniveau braucht es ein höheres, um Aufmerksamkeit zu greifen, wie Süchtige größere Dosen brauchen, um ein Hoch zu erreichen. Der Trader, der die Aufregung des Risikos braucht, um das Interesse am Handel zu halten, muss irgendwann hochgehen. Das ist Sucht, nicht Leidenschaft für die Märkte.
- Aggressiver zu handeln, um verlorenes Geld am selben Tag zurückzuholen, kann aus demselben Verlust ein Bündel an zusätzlichem Tagesverlust machen.
- Bei häufigem und langem Im-Markt-Sein trifft man sicher auf Phasen, in denen Märkte länger irrational bleiben, als man solvent bleiben kann, weil Bewegungen von mehreren Standardabweichungen hinreichend wahrscheinlich sind.
- In einer Serie von Verlusten arbeitet ein hoher Hebel gegen den Trader, bis er sich aufbläst.
- Unterkapitalisierte Trader, die vom Handel leben wollen, nehmen Risiko, bei dem Gewinne und Verluste einen großen Teil des Kontowerts ausmachen.
- Viele Trader verloren Stelle und Karriere durch fehlerhaftes Risikomanagement und fehlende Anpassung an Marktverschiebungen.
- Ein einzelner Trade, den ein junger Trader nach einer zu schnellen Größenerhöhung davonlaufen ließ, blies ihn auf; er erholte sich nie und musste woanders neu anfangen.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Ein Stop-Loss über dem maximalen Intraday-Drawdown des Backtests kann ein künftiges Black-Swan-Ereignis am Weg in den Ruin hindern.
- Ohne diesen Schutz kann ein Wechsel von Mean Reversion zu einem anhaltenden Trend einen Verlust von 100 Prozent erzeugen.
- Bei CPPI wird die Strategie aufgegeben, wenn das Handels-Subkonto vollständig verloren ist; der Drawdown des Gesamtkontos ist dann auf minus D begrenzt.
- Stetige Gewinne sind psychisch besser als wilde Schwankungen, auch bei gleichem Endertrag.
- Die Rendite je Risikoeinheit hält eher in der Leistungszone als extreme Renditemuster.
- Mit umsichtiger Positionsgröße können die eigenen Renditen stabil bleiben, auch wenn die Märkte dicke Ränder haben.

## Risiken und Grenzen


## Beispiele

- Im Monte-Carlo-Beispiel ist bei Hebel 31 die Wachstumsrate minus 1, weil die schlechteste Periodenrendite minus 0,0331 beträgt und jeder Hebel über 1 geteilt durch 0,0331 gleich 30,2 in dieser Periode zum Totalverlust führt.
- Die dreifach gehebelten ETFs BGU und TNA liegen über dem Kelly-Hebel von etwa 1,8 der Russell-Indizes; ihr Nettoinventarwert kann auf null gehen.
- Wer die scheinbare Überbewertung des S&P 500 durch einen Leerverkauf ausnutzen wollte, ist voraussichtlich nicht mehr im Geschäft: ein Short Anfang 1998 bei einem Kurs-Gewinn-Verhältnis von 24 verlor bis Jahresende 28,6 Prozent, ein Short Anfang 1997 verlor 33,4 Prozent und danach weitere 28,6 Prozent, und der Hedge long Russell 2000 verlor 30,8 Prozent.
- Ein Arbitrageur, der Mitte 1983 Royal Dutch bei 10 Prozent Abschlag kaufte und Shell leerverkaufte, sah den Abschlag in sechs Monaten auf nahezu 25 Prozent steigen; war er gehebelt oder musste er die Verluste erklären, hat er sie vielleicht nicht überlebt und die Position zwangsweise geschlossen.
- Hebel auf die etwa 7 Prozent pro Jahr aus der 30-prozentigen Fehlbewertung hätte die Durchschnittsrendite erhöht und zugleich das Risiko einer Liquidation bei weiterer Ausweitung mitgebracht.
- Am 19. Oktober 1987 verlor der S&P 500 etwa 20,47 Prozent an einem Tag. Wer nur 20 Prozent Tages-Drawdown auf das Eigenkapital hinnimmt, hat einen Höchsthebel von etwa 1. Half-Kelly von 1,26 hätte Black Monday nicht überstanden.
- Im August 2007 fiel Goldman Sachs Global Alpha um 22,5 Prozent. Renaissance Technologies verlor in der ersten Augusthälfte 8,7 Prozent und holte das meiste später auf. Mehrere Milliarden Dollar verschwanden in einer Woche. Kaum ein betroffener Fonds hielt Mortgage-backed Securities. Der Verkauf liquider Aktien eines angeschlagenen Fonds drückte die Kurse, andere Statistical-Arbitrage-Fonds ohne solche Papiere verloren mit und verkauften ebenfalls, sodass der Ausverkauf vom Hypothekenmarkt auf den Aktienmarkt übersprang.
- LTCM wurde ausgelöscht, weil es hoch gehebelt weit mehr riskierte, als es verlieren konnte, und weil alle Wetten fielen, als eine fiel.
- WaMu setzte auf einen steigenden Immobilienmarkt, gab das Subprime-Geschäft Ende 2007 auf, entließ Tausende, wies im vierten Quartal fast 2 Milliarden Dollar Verlust aus, und die Aktie verlor über das Jahr rund 70 Prozent.
- Internet Capital Group fiel von einer Bewertung von 46 Milliarden Dollar auf 25 Cent je Aktie.
- Federated meldete Insolvenz an, und die Anleihen stürzten.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 229–248 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 58–77 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-004-p058-p077|S. 58–77]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-006-p096-p115|S. 96–115]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-007-p115-p134|S. 115–134]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 87–106 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-007-p087-p106|S. 87–106]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 215–234 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-015-p215-p234|S. 215–234]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-002-p020-p039|S. 20–39]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-003-p039-p058|S. 39–58]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-004-p058-p077|S. 58–77]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-005-p077-p096|S. 77–96]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-007-p115-p134|S. 115–134]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-008-p134-p153|S. 134–153]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-014-p248-p267|S. 248–267]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-022-p400-p419|S. 400–419]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-027-p495-p514|S. 495–514]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-029-p533-p552|S. 533–552]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-031-p571-p590|S. 571–590]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 856–875 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-046-p856-p875|S. 856–875]]

## Verwandte Themen
