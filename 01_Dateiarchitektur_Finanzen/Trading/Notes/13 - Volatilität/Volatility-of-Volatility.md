---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsdynamik"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Volatility-of-Volatility


## Kurzdefinition


## Kernaussagen

- σ²v ist die Varianz der Innovation vt der Logvolatilität ln ht = α0 + α1 ln ht−1 + vt.
- Im univariaten SV-Modell der monatlichen S&P-500-Logrenditen, 575 Monate von 1962 bis 2009, ist das Posteriormittel von σ²v gleich 0,086 bei Standardfehler 0,007.
- Die Prior ist (10 × 0,1)/σ²v ∼ χ² mit 10 Freiheitsgraden; die Posterior von σ²v ist besonders konzentriert.
- Im bivariaten Modell sind die Posteriormittel von σ²1v und σ²2v je 0,07 bei Standardfehler 0,01; die Prior ist (10 × 0,1)/σ²iv ∼ χ²10.
- Die Varianz σ²u der Innovation von q21,t hat das Posteriormittel 0,07 bei Standardfehler 0,01, bei der Prior (5 × 0,2)/σ²u ∼ χ²5.
- In der Leverage-Parametrisierung ist σ²η die Varianz von ηt, und ω = σ²η(1 − ρ²) ist die Varianz der von εt unabhängigen Komponente η*t.
- Die bedingte Posterior von σ²v ist bei der Prior (mλ)/σ²v ∼ χ²m eine invertierte Chi-Quadrat-Verteilung mit m + n − 1 Freiheitsgraden.
- VIX-Optionen sind die implizite Volatilität des gehandelten Abschnitts der VIX-Kurve. Sie lassen sich als Volatilität der Volatilität verstehen, als Derivat eines Derivats.
- Genauer sind sie eine stärkere Sicht auf Kurtosis und Skew und können in beide Richtungen sehr aggressiv laufen, Abbildung 8.5.
- Sie sind sehr liquide geworden und dienen als Sicht oder als Hedge. Wer sie nutzt, braucht einen Optionshintergrund, weil ohne Produktkenntnis große Verluste drohen.
- Die Änderungsrate der impliziten Drei-Monats-Volatilität von AUD/USD springt in Stress plötzlich und aggressiv und ist hoch mit dem VIX korreliert, Abbildung 8.18.
- Die implizite Volatilität des VIX liegt durchgehend über der später realisierten Volatilität.
- Barnea und Hogan (2012) finden mit synthetischen Varianzswaps von Oktober 2006 bis November 2010 eine mittlere Prämie von 3,26 Prozent.
- Short-Straddles oder Short-Strangles auf den VIX haben ein ähnliches Chance-Risiko-Profil wie der Short der Aktienindex-Varianz.
- One-by-Two-Put-Spreads sind short Vega und damit short Varianz sowie direktional short, außer bei einem Abwärts-Spike des VIX-Niveaus, der besonders unwahrscheinlich ist, wenn die Futures niedrig und in Contango sind.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-036-p666-p685|S. 666–685]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 235–242 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-027-p235-p242|S. 235–242]]

## Verwandte Themen
