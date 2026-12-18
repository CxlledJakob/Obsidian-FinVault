---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Optionsvolatilität"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-01
---

# Volatility Smile


## Kurzdefinition

- Das Volatility Smile ist die konvexe Funktion zwischen der impliziten Volatilität und dem Ausübungspreis einer Option.
- Im Glossar ist der Volatility Smile dasselbe wie der Volatility Skew: die Tendenz, dass Optionen an verschiedenen Ausübungspreisen zu verschiedenen impliziten Volatilitäten handeln.

## Kernaussagen

- Aus dem Geld und im Geld liegende Optionen haben tendenziell höhere implizite Volatilitäten als am Geld liegende Optionen, besonders an den Devisenmärkten; bei Aktienoptionen ist das Smile weniger ausgeprägt.
- Empirische Studien finden, dass das Diffusionsmodell auf Basis der Brownschen Bewegung das Volatility Smile der impliziten Volatilitäten nicht erklärt (Bakshi, Cao und Chen 1997).
- Jump-Diffusion-Modelle und Modelle mit stochastischer Volatilität wurden vorgeschlagen, um diese Lücke zu schließen (Merton 1976, Duffie 1995).
- Das einfache Sprungdiffusionsmodell von Kou (2002), geometrische Brownsche Bewegung plus Sprünge mit Poisson-Intensität und doppelt exponentialverteilter Sprunggröße, kann das Volatility Smile nachbilden und liefert analytische Preise für viele Optionen.
- Die Verteilung der impliziten Volatilitäten über die Strikes heißt je nach Form Volatility Skew, Volatility Smile oder Volatility Smirk.
- Ein Balanced Skew hat keine Dominanz hoher oder niedriger Strikes. Die impliziten Volatilitäten liegen eher symmetrisch um den aktuellen Basispreis, und niedrigere wie höhere Strikes können beide aufgebläht sein. Die Verteilung muss nicht flach sein. Im Devisenbeispiel sichern beide Seiten, die einen einen steigenden, die anderen einen fallenden Euro, und erzeugen diese Form.
- Der Investment Skew des Aktienmarkts ist keine symmetrische Smile-Form. Niedrige Strikes tragen höhere implizite Volatilität, hohe niedrigere. Der FTSE 100 am 16. März 2012 zeigt diesen ausgeprägten Investment Skew.
- Positive Kurtosis des Skews bläht beide Flügel gegenüber der am Geld liegenden impliziten Volatilität auf und krümmt die Kurve. Kurtosis null ist eine Gerade.
- In den meisten Aktien- und Rohstoffoptionsmärkten tragen Ausübungspreise, die weiter vom aktuellen Basispreis entfernt sind, zunehmend höhere implizite Volatilitäten. Daher der Begriff Volatility Smile.
- Die Skews der VIX-Optionen am 19. März 2012 weichen davon erheblich ab. Die implizite Volatilität der niedrigeren Ausübungspreise fällt sehr schnell ab. Höhere Ausübungspreise tragen höhere implizite Volatilitäten, doch ab einem Punkt steigen sie nicht weiter und flachen ab. Die Form lässt sich als halbes Stirnrunzeln beschreiben, nicht als Smile.
- Die abgebildeten Skews gelten für April bis August, also ein bis fünf Monate Restlaufzeit, bei einem VIX von 15,04.
- Der zweite Einwand gegen den ursprünglichen VIX war, dass nur am Geld liegende Optionen eingingen, während Skew oder Smile für das Volatilitätsumfeld und die Strategien immer wichtiger wurden.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Die aus den Juni-VIX-Optionen am 19. März 2012 mit der Butterfly-Methode abgeleitete Verteilung, bei noch etwa drei Monaten und einem Juni-Future von 23,95, hat gegenüber einer Lognormalverteilung einen deutlich beschränkteren linken Schwanz: fast keine Chance, dass der VIX am Juni-Verfall unter 10,00 liegt. Der rechte Schwanz ist ebenfalls beschränkter, große Aufwärtsbewegungen sind weniger wahrscheinlich als lognormal, am äußersten rechten Ende scheint der Markt eine etwas höhere Chance einer sehr großen Aufwärtsbewegung zu implizieren.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-018-p324-p343|S. 324–343]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 20–31 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-002-p020-p031|S. 20–31]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 102–107 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-008-p102-p107|S. 102–107]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 285 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-049-p285-p285|S. 285]]

## Verwandte Themen
