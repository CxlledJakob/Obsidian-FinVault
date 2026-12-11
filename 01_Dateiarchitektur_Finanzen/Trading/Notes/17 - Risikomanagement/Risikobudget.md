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

# Risikobudget


## Kurzdefinition


## Kernaussagen

- Ein Kunde musste nach Auskunft seiner Risikomanager mehr Risiko einsetzen, weil er unter seinem Risikobudget lag.
- Dieselben Risikomanager mit nachlaufender Korrelation und Volatilität sagen bei fallenden Märkten als Erste, die Positionen zu verkaufen.
- Montier vergleicht Risikomanager mit Leuten, die an trockenen Tagen Schirme ausgeben und sie zurücknehmen, sobald es zu regnen beginnt.
- Der durchschnittliche Fondsmanager sorgt sich mehr um Tracking Error und Benchmark-Risiko als darum, die beste Anlage für seine Kunden zu finden.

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


## Regeln und Kriterien

- Im Beispiel liegt das maximale VaR-Limit bei 5 Prozent auf einem Konfidenzintervall von 95 Prozent. Läuft das Portfolio mit 2,5 Prozent VaR, sind 50 Prozent des Limits genutzt. Bei 5,0 Prozent VaR sind es 100 Prozent.
- Am schlechtesten von 20 Tagen kann der Trader dann theoretisch bis zu 5 Prozent verlieren. Es ist nicht sinnvoll, immer am vollen 5-Prozent-VaR zu laufen.
- Pocket Aces, die beste Starthand im Texas No-Limit, rechtfertigen 100 Prozent Auslastung, also 5 Prozent VaR. Jack-Queen unsuited nicht. Weniger Sicherheit heißt weniger Risiko.
- Inkrementelles VaR hebt das Limit, wenn das Jahr gut läuft. Auf 100 Millionen Dollar steigt das Limit bei plus 5 Prozent auf 6 Prozent und bei plus 10 Prozent auf 7 Prozent, jeweils bei 95 Prozent Konfidenz.
- Fällt die starke Phase und das Portfolio liegt auf das Jahr unter plus 5 Prozent, gilt wieder das vorgegebene Limit von 5 Prozent.
- Auf der Verlustseite sinkt das Limit im Beispiel von 5 Prozent auf 4 Prozent, wenn das Portfolio 2,5 Prozent im Minus ist, und auf 3,0 Prozent, wenn es auf das Jahr 5 Prozent im Minus ist.
- Keine dieser Zahlen ist eine feste Regel, sondern ein Vorschlag. Wichtiger als das inkrementelle VaR nach oben sind die vorgegebenen Limits nach unten.
- Jedes neue Jahr startet bei 0 Prozent Rendite, auch wenn das Vorjahr sehr stark war, damit die Positionen kleiner bleiben und Blow-up-Risiko vermieden wird.

## Risiken und Grenzen

- Ein Economist-Artikel hob hervor, dass die VaR der Investmentbanken stiegen, während sie den schwindenden Renditen der Assetmärkte nachjagten, verstärkt durch eine LEX-Kolumne der FT. Das ist umso beunruhigender, weil die VaR bei fallender Volatilität hätten sinken sollen.

## Beispiele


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

## Verwandte Themen
