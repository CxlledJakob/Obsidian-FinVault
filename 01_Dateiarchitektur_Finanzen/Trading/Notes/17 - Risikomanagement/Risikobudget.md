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
aktualisiert: 2026-12-14
---

# Risikobudget


## Kurzdefinition


## Kernaussagen

- Ein Kunde musste nach Auskunft seiner Risikomanager mehr Risiko einsetzen, weil er unter seinem Risikobudget lag.
- Dieselben Risikomanager mit nachlaufender Korrelation und Volatilität sagen bei fallenden Märkten als Erste, die Positionen zu verkaufen.
- Montier vergleicht Risikomanager mit Leuten, die an trockenen Tagen Schirme ausgeben und sie zurücknehmen, sobald es zu regnen beginnt.
- Der durchschnittliche Fondsmanager sorgt sich mehr um Tracking Error und Benchmark-Risiko als darum, die beste Anlage für seine Kunden zu finden.
- Das Risikomaß ϱ(L) ist das Kapital, das einer Position mit Verlust L zugeführt werden muss, damit sie für einen externen oder internen Risikocontroller akzeptabel wird. Ist das Maß ≤ 0, ist die Position ohne Kapitalzufuhr akzeptabel; ist es negativ, darf Kapital entnommen werden. Zur Vereinfachung sind die Zinsen null, es wird nicht abgezinst.
- Translationsinvarianz, ϱ(L + l) = ϱ(L) + l, ist für diese Kapitaldeutung nötig. Fügt man einer Position mit positivem ϱ(L) genau diesen Betrag zu, sinkt der Verlust um denselben Betrag und das Maß der angepassten Position ist 0. Die Deutung von L als Verlust kehrt gegenüber Artzner und Koautoren (1999), wo L der künftige Wert ist, Vorzeichen um.
- Ein nicht-subadditives Aufsichtsmaß gibt dem Institut einen Anreiz, sich rechtlich aufzuspalten, um das regulatorische Kapital zu senken. Ein nicht-subadditives Margin-Maß einer Börse gibt dem Anleger einen Anreiz, je Position ein eigenes Konto zu führen.
- Ist das Maß subadditiv, lässt sich ein Kapitalbudget M auf Handelstische verteilen: Schranken mit Summe ≤ M sichern, dass der Gesamtverlust die Vorgabe einhält, sobald jeder Tisch seine Schranke einhält.
- Die Leistung eines Handelstisches wird oft als Verhältnis von Gewinn zu Risikokapital gemessen. Wird dieses Kapital als VaR bestimmt, haben die Händler ähnliche Anreize wie unter der direkten Maximierung von erwartetem Gewinn minus β mal VaR. Solche Optimierungen sind in der Praxis häufig.
- Risikobereinigte Performancemaße werden in der Industrie für Kapitalbudgetierung und Performancemessung genutzt. Einen Überblick der Praxis gibt Kapitel 14 von Crouhy, Galai und Mark (2001); die ökonomische Analyse von Risikomanagement und Kapitalbudgetierung von Instituten geben Froot und Stein (1998).
- Diese Verteilung senkte die Volatilität der Tagesrenditen, weil große Verlierer wegfielen.
- In der Versuchswoche stieg der Ertrag gegenüber jeder Woche der vorangegangenen Monate, weil die Mehrheit der Trades Gewinner war.
- Die Kalibrierung der durchschnittlichen Tagesschwankung des Portfolios setzt zugleich das Gesamtrisiko und den Ertrag.
- Ein Drawdown-Ziel unter 10 Prozent verträgt keine durchschnittlichen Tagesschwankungen von 2 Prozent und auch nicht die Erwartung, 50 Prozent oder mehr pro Jahr zu machen.
- Sehr gutes Handeln bei niedriger Variation der Portfoliogröße von Tag zu Tag erlaubt, das Risiko allmählich anzuheben; Verluste jenseits der eigenen Norm sind ein Grund, die tägliche Variation zu senken.
- Steenbarger war in einem eigenen Schnitt am profitabelsten bei mittlerer Volatilität, gemessen am VIX zum Zeitpunkt des Einstiegs; bei relativ niedriger oder sehr hoher Volatilität waren die Renditen deutlich geringer, und das sagte ihm, wann und wo Risiko zu nehmen ist.
- Im Benchmark-Fall misst die Risikosensitivität θ, wie viel zusätzliches Risiko der Investor eingehen will, um den Benchmark zu schlagen. Das Benchmarkrisiko selbst gilt als gegeben. θ ist damit das Maß des aktiven Risikos.
- Beim Alpha-Omega-Ziel bildet hohes θ das durch w vorgegebene aktive Risiko nach. Niedriges θ hält die durch w gesetzte Schranke des aktiven Risikos nicht ein und legt mehr in das Kelly-Portfolio.
- Bestimmt der Investor die Allokation selbst, ist der Benchmark ein Maß des akzeptablen Risikos und kein Mindestrenditeziel. Zur gegebenen Risikosensitivität wählt die Optimierung die Allokation mit maximaler relativer Rendite gegenüber dem Benchmark. Ein Alpha-Ziel ist dabei irrelevant.
- Beauftragt der Investor einen Manager, kann das Alpha-Gebot eine Kontrolle sein, die den Manager zu einer optimalen oder nahezu optimalen Allokation zwingt. Eine Strafe für das Verfehlen der Benchmarkrendite träfe die Gebühr des Managers und nicht das Endvermögen des Investors. Das ist ein anderes Steuerungsproblem.
- Die Funding Ratio ist ein objektives Maß für die Fähigkeit und die Bereitschaft, Risiko zu tragen; Risikoaversionskoeffizienten sind dagegen schwer zu bestimmen.
- Je höher die Funding Ratio, desto höher die Anlage im Marktportfolio und desto niedriger die Anlagen in Liability-Hedge, Zustandshidges und risikolosem Titel.
- Je niedriger die Funding Ratio, desto höher muss der Liability-Hedge sein, damit der erwartete Lebenszeitnutzen des Surplus maximiert wird.
- Aufsichtsbehörden können die Hedge-Politik leicht prüfen, weil im Optimum nur die Funding Ratio über den Liability-Hedge entscheidet und nicht die Nutzenfunktion, die sich gesetzlich kaum festlegen lässt.

## Funktionsweise

- Fallen die Risikomaße, also nachlaufende Volatilität und nachlaufende Korrelationen, bleibt den Anlegern freies Risikobudget. Der Druck geht dann dahin, die Positionen zu vergrößern, bis das Budget aufgebraucht ist.
- Bei gefallener Volatilität des S&P 500 auf allen gezeigten Maßen und damit niedrigen VaR-Werten befinden sich viele Anleger voraussichtlich in genau dieser Lage.
- Steigen Volatilität und Korrelation und stoßen Fonds an ihre Risikolimits, sind sie gezwungen, Assets zu verkaufen, um das Risiko zu senken. Das treibt Volatilität und Korrelationen weiter und zwingt andere Fonds ebenfalls zum Verkauf.
- Die Risikauslastung in Prozent ist das Portfolio-VaR geteilt durch das VaR-Limit.
- Risikonehmen ist nichtlinear. 50 Prozent Überzeugung bedeuten nicht 50 Prozent Risikauslastung, Abbildung 2.4.

## Voraussetzungen

- Die Anhebung des Risikos bei guter Performance stammt aus Edward Thorps Beat the Dealer von 1962 und aus William Poundstones Fortune’s Formula.
- Das zusätzliche Risiko frisst Gewinne und nicht das Ausgangskapital.
- Wer im Minus das Risiko kürzt, wird nicht nur bestraft, sondern verliert den Anreiz, wie ein Spieler willkürlich zu zocken. Der Text nennt das Punting.

## Anwendung im Trading

- Eine Hauptfunktion des Risikomanagements im Finanzsektor ist, das Kapital zu bestimmen, das ein Institut als Puffer gegen unerwartete künftige Verluste seines Portfolios halten muss, um eine an der Solvenz interessierte Aufsicht zu erfüllen.
- Ein verwandtes Problem ist die Festsetzung angemessener Margin-Anforderungen für Anleger an einer organisierten Börse, typischerweise durch das Clearinghaus.
- Als Steuerungsinstrument begrenzen Risikomaße, wie viel Risiko eine Einheit eingehen darf; Händler einer Bank unterliegen oft der Regel, dass der tägliche 95-Prozent-Value-at-Risk ihrer Position eine vorgegebene Schranke nicht überschreiten darf.
- In der Kreditbepreisung dient der Mean-VaR dazu, das ökonomische Kapital als Puffer gegen unerwartete Verluste eines Kreditportfolios zu bestimmen.
- Versicherungsprämien entschädigen den Versicherer dafür, das Risiko der versicherten Schäden zu tragen, und die Höhe dieser Entschädigung lässt sich als Maß für das Risiko dieser Schäden auffassen.
- Carstens' erstes Prognosetool zeigt den Renditepfad als Funktion von Volatilitätsänderungen, die von Marktänderungen oder davon kommen können, dass in jedem Trade mehr Risiko genommen wird.
- Werden die Ergebnisse wegen Verschiebungen der Märkte korrelierter, wird die Größe jedes Trades gesenkt, damit weniger konzentriertes Risiko getragen wird.
- Als eigenes Business-Coaching wird gefragt, ob zur richtigen Zeit das richtige Maß an Risiko genommen wird und ob der Großteil der Anstrengung auf die Tätigkeiten geht, die die besten Renditen bringen.

## Regeln und Kriterien

- Im Beispiel liegt das maximale VaR-Limit bei 5 Prozent auf einem Konfidenzintervall von 95 Prozent. Läuft das Portfolio mit 2,5 Prozent VaR, sind 50 Prozent des Limits genutzt. Bei 5,0 Prozent VaR sind es 100 Prozent.
- Am schlechtesten von 20 Tagen kann der Trader dann theoretisch bis zu 5 Prozent verlieren. Es ist nicht sinnvoll, immer am vollen 5-Prozent-VaR zu laufen.
- Pocket Aces, die beste Starthand im Texas No-Limit, rechtfertigen 100 Prozent Auslastung, also 5 Prozent VaR. Jack-Queen unsuited nicht. Weniger Sicherheit heißt weniger Risiko.
- Inkrementelles VaR hebt das Limit, wenn das Jahr gut läuft. Auf 100 Millionen Dollar steigt das Limit bei plus 5 Prozent auf 6 Prozent und bei plus 10 Prozent auf 7 Prozent, jeweils bei 95 Prozent Konfidenz.
- Fällt die starke Phase und das Portfolio liegt auf das Jahr unter plus 5 Prozent, gilt wieder das vorgegebene Limit von 5 Prozent.
- Auf der Verlustseite sinkt das Limit im Beispiel von 5 Prozent auf 4 Prozent, wenn das Portfolio 2,5 Prozent im Minus ist, und auf 3,0 Prozent, wenn es auf das Jahr 5 Prozent im Minus ist.
- Keine dieser Zahlen ist eine feste Regel, sondern ein Vorschlag. Wichtiger als das inkrementelle VaR nach oben sind die vorgegebenen Limits nach unten.
- Jedes neue Jahr startet bei 0 Prozent Rendite, auch wenn das Vorjahr sehr stark war, damit die Positionen kleiner bleiben und Blow-up-Risiko vermieden wird.
- Für Zwecke der Kapitaladäquanz ist ein hohes Konfidenzniveau des VaR geboten; ist die Verlustverteilung einmal geschätzt, lassen sich Quantile auf verschiedenen Konfidenzniveaus gleichzeitig leicht berechnen.
- Faktor-Sensitivitätsmaße sind für Entscheidungen über die Kapitaladäquanz wenig nützlich und können zusammen mit anderen Maßen für Positionslimits dienen.
- Der Gesamtspread eines Kredits, also die Differenz zwischen dem zu fordernden Kreditzins und dem Zins einer ähnlichen ausfallfreien Anleihe, setzt sich schematisch zusammen aus Verwaltungskosten, erwartetem Verlust und Risikoprämie.
- In modernen Kreditpreissystemen entsteht die Risikoprämie, indem ein vom Management gesetzter Ziel- oder Hurdle-Zins auf das ökonomische Kapital angewendet wird, das als Puffer gegen Verluste aus dem Geschäft nötig ist; der Hurdle-Zins spiegelt die angestrebte Eigenkapitalrendite.
- Das ökonomische Kapital des gesamten Kreditportfolios wird bestimmt, indem Value at Risk oder Expected Shortfall auf den Unexpected Loss angewendet wird; der erwartete Verlust wird dem Schuldner direkt belastet. Danach wird das gesamte Kapital auf die einzelnen Kredite verteilt.
- In der Praxis wird diese Spread-Formel nicht durchgängig strikt angewendet; Wettbewerbsdruck anderer Kreditgeber und eine lange Geschäftsbeziehung zwischen Schuldner und Gläubiger bestimmen den Yield Spread mit.
- Das Kapital wird in vier gleiche Segmente geteilt, und jede Idee darf nur ein Segment beanspruchen.
- Ohne vier unabhängige Ideen bleibt Budget ungenutzt.
- Namen derselben Idee teilen sich das Segment dieser Idee.

## Risiken und Grenzen

- Ein Economist-Artikel hob hervor, dass die VaR der Investmentbanken stiegen, während sie den schwindenden Renditen der Assetmärkte nachjagten, verstärkt durch eine LEX-Kolumne der FT. Das ist umso beunruhigender, weil die VaR bei fallender Volatilität hätten sinken sollen.
- Heutige Pensionsfondsgesetze enthalten keine Regeln für stochastisches Lohnwachstum.
- Eine deterministische Mindestrendite, im Beispiel 4 Prozent im Jahr, deckt die Liabilities nicht, wenn die Löhne stärker wachsen.
- Für den Fall konvexer Strafen bei Unterdeckung verweisen die Autoren auf Carino und Ziemba (1998).

## Beispiele

- Bei Log-Nutzen steigt der Marktanteil von −11,5 Prozent bei Funding Ratio 0,9 auf 0 bei Funding Ratio 1 und auf 24,6 Prozent bei Funding Ratio 1,5, während der risikolose Anteil von 94,9 auf 65,6 Prozent fällt.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 286–305 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-016-p286-p305|S. 286–305]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-003-p039-p058|S. 39–58]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 248–267 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-014-p248-p267|S. 248–267]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 419–438 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-023-p419-p438|S. 419–438]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 202–214 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-014-p202-p214|S. 202–214]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-023-p419-p438|S. 419–438]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 780–799 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-042-p780-p799|S. 780–799]]

## Verwandte Themen
