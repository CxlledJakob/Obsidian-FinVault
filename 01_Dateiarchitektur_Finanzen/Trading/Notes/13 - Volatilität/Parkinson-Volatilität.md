---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsmessung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Parkinson-Volatilität


## Kurzdefinition

- Die Parkinson-Volatilität ist der Hoch-Tief-Schätzer von Parkinson (1980) für fortlaufend beobachtete Preise, die einer geometrischen Brownschen Bewegung folgen.

## Kernaussagen

- Beckers (1983) zeigt, dass Volatilitätsschätzer auf Hoch- und Tiefkursen genauer sind als die üblichen Schätzer auf Schlusskursen.
- Der Erwartungswert des mittleren quadrierten Logarithmus von Hoch zu Tief ist k1 σ²HL mit k1 = 4 log(2).
- Der Erwartungswert des mittleren Logarithmus von Hoch zu Tief ist k2 σHL mit k2 = √(8/π).
- Das Volatilitätsfeature σHL lässt sich robust aus den beobachteten Hoch- und Tiefkursen schätzen.
- Als Nebenprodukt des Corwin-Schultz-Modells lässt sich die Becker-Parkinson-Volatilität aus denselben Hoch-Tief-Größen ableiten.
- In den finalen Corwin-Schultz-Gleichungen für den Spread erscheint die Volatilität nicht mehr, weil sie durch ihren Hoch-Tief-Schätzer ersetzt wurde.
- Der Parkinson-Schätzer mit f = 0 lautet σ̂²_{2,t} = (H_t − L_t)² / (4 ln 2) ≈ 0,3607 (H_t − L_t)².
- Garman und Klass (1980) finden für diesen Schätzer unter einem einfachen Diffusionsmodell ohne Drift einen Effizienzfaktor von etwa 5,2 gegenüber dem Schluss-zu-Schluss-Schätzer (C_t − C_{t−1})².
- Weil Aktienkurse nur zu diskreten Zeitpunkten beobachtet werden, liegt das beobachtete Tageshoch tendenziell unter dem wahren Hoch und das Tagestief über dem wahren Tief. Die beobachtete Spanne unterschätzt die wahre Spanne und kann die Volatilität unterschätzen.
- Diese Verzerrung hängt von der Handelsfrequenz und der Tickgröße ab und sollte bei intensiv gehandelten Aktien vernachlässigbar sein.
- Die tägliche Spanne der Logpreise wird in der Literatur als robuste Alternative zur Volatilitätsmodellierung verwendet (Chou 2005).
- Für Apple vom 4. Januar 1999 bis 20. November 2007, 2235 Beobachtungen, betragen Mittelwert, Standardabweichung, Minimum und Maximum der Logpreis-Range 0,0407, 0,0218, 0,0068 und 0,1468.
- Die zwei 2:1-Splits von Apple am 21. Juni 2000 und am 28. Februar 2005 erfordern keine Anpassung, weil die tägliche Spanne der Logpreise verwendet wird.
- Die Extremwertmethode von Michael Parkinson schätzt die historische Volatilität aus Hoch und Tief einer 24-Stunden-Periode.
- Sie zeichnet ein vollständigeres Bild als nur Schlusskurse und hilft, wenn kein eindeutiges Settlement vorliegt.
- Die Quelle ist Michael Parkinson, „The Extreme Value Method of Estimating the Variance of the Rate of Return“, Journal of Business 53(1):61–64, 1980.
- In der Formel ist n die Zahl der Preisrenditen, h_i das Hoch und l_i das Tief im Intervall, ln der natürliche Logarithmus und t die Länge jedes Intervalls in Jahren.
- Der Schätzer wird annualisiert, indem durch die Quadratwurzel von t geteilt wird.
- Für den EuroStoxx 50, Dreimonatsvolatilität 2001 bis 2010, liegt der Hoch-Tief-Schätzer durchgehend unter Schluss-zu-Schluss.
- Parkinson wird nur bei offenem Markt und stetigem Handel verwendet.
- Der EuroStoxx 50 wird nur knapp zehn Stunden berechnet, etwa von 9:00 bis 18:50 Uhr. Danach ist die Volatilität nicht beobachtbar.
- Für Teilzeithandel kann die beobachtbare Volatilität mit dem offenen Tagesanteil gewichtet und der Rest dem Schluss-zu-Schluss gegeben werden. Meist wiegt dann Schluss-zu-Schluss mehr.
- Bei stetigem Handel gilt der Schätzer als genauer, deshalb kann sein Gewicht erhöht werden. Eine praktische Lösung ist gleiches Gewicht mit Schluss-zu-Schluss.
- Der Parkinson-Schätzer von 1980 ist die Wurzel aus 1 durch (4 N ln 2) mal der Summe von (ln von hi durch li) zum Quadrat. Annualisiert wird er mit der Wurzel aus der Zahl der Handelsperioden im Jahr. Die Spanne liefert eine Volatilitätsschätzung, weil Händler Volatilität in der Regel als Spanne wahrnehmen, und sie nutzt zwei Kurse je Periode statt nur des Schlusses.
- Bei stetigen Preisen ist die Parkinson-Schätzung der Varianz unverzerrt. Die Umrechnung jeder Varianzschätzung in eine Volatilität trägt die Verzerrung aus der Jensen-Ungleichung. Weil nur diskret und nur während eines Teils des Tages beobachtet wird, muss der wahre Preis sein Hoch oder Tief nicht in der messbaren Zeit erreichen. Der Schätzer unterschätzt die Volatilität dann systematisch.
- Garman und Klass (1980) simulieren diese Unterschätzung als Funktion der Stichprobengröße. Das Verhältnis der Parkinson-Varianz zur wahren Varianz beträgt 0,55 bei Größe 5, 0,65 bei 10, 0,74 bei 20, 0,82 bei 50, 0,86 bei 100 und 0,92 bei 200.
- Ein verbreitetes Missverständnis hält den Parkinson-Schätzer für nach oben verzerrt, weil an den Extremen der Spanne nicht gehandelt werden kann. Das ist wahr und unerheblich. Der Schätzer behauptet nicht, an den Extremen handelbar zu sein, sondern dass die Spanne mit der Volatilität zusammenhängt. Er schätzt Volatilität, nicht Handelbarkeit.
- Die Varianzschätzung lässt sich entzerren, indem durch diese Korrekturfaktoren geteilt wird, analog zum Schluss-zu-Schluss-Schätzer. Das beseitigt die Eröffnungssprünge in der Preisreihe nicht.
- Der Schätzer passt eigentlich nur zur Volatilität eines Prozesses der geometrischen Brownschen Bewegung. Trends und Sprünge kann er nicht verarbeiten, und er unterschätzt die Volatilität systematisch.
- Die Tagesspanne liefert Information, die von zeitbasierten Stichproben wie Schlusskursen vollständig getrennt ist.
- Liegt Parkinson bei 40 Prozent und Schluss-zu-Schluss bei 20 Prozent, wird ein großer Teil der wahren Volatilität von großen Intraday-Spannen getrieben, und die Schlüsse bilden den Prozess zu niedrig ab. ADRs können einigermaßen vorhersagbare Verhältnisse von Parkinson zu Schluss haben, weil viel neue Information fällt, während die Aktien nicht handeln.
- Auf realistischeren simulierten Daten mit diskreter Abtastung, Drift und Sprüngen werden die Unterschiede zwischen den Schätzern undeutlicher, und die nichtklassischen Verfahren haben ähnliche Effizienzen (Brandt und Kinlay, 2005).

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Die gezeigte Implementierung der Becker-Parkinson-Volatilität setzt negative Sigmawerte auf 0.

## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-011-p191-p210|S. 191–210]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 32–51 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-003-p032-p051|S. 32–51]]

## Verwandte Themen
