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
aktualisiert: 2026-12-18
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
- Die falsche Annahme normalverteilter Renditen oder lognormaler Preise erzeugt das Volatility Smile, in dem die implizite Volatilität eine Funktion des Ausübungspreises ist.
- Implizite Volatilität ist die falsche Zahl in der falschen Formel, die dennoch den richtigen Optionspreis liefert. Beheben lässt sich das, indem die implizite Schiefe und die implizite Kurtosis quantifiziert werden.
- Eine Parallelverschiebung des Smiles erklärt 65 bis 80 Prozent der Variation der Volatilität, eine Kippung 5 bis 15 Prozent und die Krümmung etwa 5 Prozent. Das Niveau ist vielfach wichtiger als die Form. Die Dynamik des Smiles kann verführen, bleibt aber wirtschaftlich nachrangig.
- Zwei verbreitete Faustregeln beschreiben die Bewegung des Smiles mit dem Basiswert: Sticky Strike und Sticky Delta. Sticky Strike, auch Fixed Skew, hält die Volatilität eines gegebenen Strikes fest, die partielle Ableitung von σ(X) nach S ist null. Sticky Delta, auch Floating oder Swimming Skew, lässt das Smile mitwandern, sodass ein gegebenes Delta dieselbe Volatilität behält. Der Strike eines 10-Delta-Calls ändert sich, seine Volatilität nicht.
- Keine der beiden Regeln beschreibt die reale Dynamik besonders gut. Derman (1999) fand an S&P-500-Optionen Sticky Strike in der Handelsspanne und Sticky Delta im Trend. Jede Regel funktioniert manchmal. Sie fassen die Meinung des Optionsmarkts zu einem Zeitpunkt zusammen.
- Unter Sticky Strike ist ein delta-neutraler, nach dem Gammaverhältnis gewichteter Call-Spread bei fallender impliziter Kurve eine Arbitrage: Der Gewinn ein halb S² Gamma_1 (σ_2² − σ_1²) ist immer positiv, positives Gamma bei gleichzeitig eingenommenem Theta.
- Unter Sticky Delta verdient ein dynamisch gehedgter, delta-neutraler Risk Reversal, kurz aus dem Geld liegender Put und lang aus dem Geld liegender Call, sowohl bei einem Anstieg als auch bei einem Fall des Basiswerts, weil die näher am Geld liegende Option mehr Vega hat.
- Sticky Delta hält die implizite Volatilität des wandernden am Geld liegenden Strikes konstant und bildet damit nicht ab, dass die realisierte Volatilität typischerweise steigt, wenn der Basiswert fällt. Ein Backbone oder Pfad, fallend im Strike, Abbildung 5.12, soll das heilen. Die Steigung schätzt man aus der Regression historischer Änderungen der impliziten Volatilität auf historische Basisrenditen, praktisch wählt der Händler sie nach dem aktuellen Markt.
- Akademische Studien zeigen, dass Smile-Effekte profitabel handelbar sind, wenn die Transaktionskosten klein genug sind (Goncalves und Guidolin 2005; Jha und Kalimipalli 2006). Händler müssen das Smile beobachten, um die besten Strikes zu finden. Am relevantesten ist das bei Produkten mit vielen Strikes, sodass Geschäfte auf Schiefe, Ratio-Spreads und Risk Reversals, und auf Kurtosis, Butterflies und Condors, gebaut werden können.
- Gründe für Smiles, die Liste ist nicht vollständig: In vielen Produkten ist der typische Endnutzer lang und kauft von sich aus Absicherung nach unten. In Aktienprodukten neigen Longs dazu, Calls gegen ihre Aktien zu verkaufen. Strikes nach oben handeln in Aktien oft mit einem Aufschlag gegenüber am Geld, wegen der impliziten Chance einer Übernahme. Welche der letzten beiden Wirkungen stärker ist, hängt stark vom Produkt und vom Zeitraum ab.
- Ein weiterer Grund: Kunden lang Puts und kurz Calls, Market Maker umgekehrt, Kunden hedgen nicht, Market Maker dynamisch. Der Market Impact dieses Hedgings erhöht die Volatilität, wenn der Markt fällt, und senkt sie relativ, wenn er steigt. Das Smile erfüllt sich selbst.
- Bei Aktienindizes ist der Skew ausgeprägter als bei den einzelnen Aktien. Selbst bei flacher Fläche jedes Bestandteils kann der Index ein Smile zeigen, wenn die Korrelation bei der Bewegung des Basiswerts steigen soll. Verbreitet wird angenommen, dass die Korrelation in Crashes oder scharfen Abwärtsbewegungen steigt.
- Die tatsächlichen Renditen sind nicht normalverteilt, sie haben Schiefe und Kurtosis. Alle anderen genannten Gründe hängen am Kauf- oder Verkaufsdruck. Der ist schwer vorherzusagen, die Netto-Wirkung erreicht in den meisten Märkten aber ein Gleichgewicht: Die implizite Kurve nimmt in einem Produkt eine bestimmte Form an und behält sie im Wesentlichen (Hafner und Wallmeier 2000; Cont und da Fonseca 2002).
- Die Form der impliziten Volatilitätskurve ist in einem gegebenen Produkt relativ stabil. Der tatsächliche Grund des Smiles kann sich zwischen Produkten dramatisch unterscheiden.
- Händler setzen Schiefe mit der linearen Steigung und Kurtosis mit der Konvexität des Smiles gleich. Corrado und Su bildet das nicht direkt ab. Bei σ = 0,50, µ_3 = −0,70 und µ_4 = 0 entspricht die Kurve nicht der gewünschten linearen Schiefe, Abbildung 5.14. Bei σ = 0,50, µ_3 = 0 und µ_4 = 10 ist die Kurve nicht symmetrisch um die am Geld liegende Volatilität, das Minimum liegt unter dem am Geld liegenden Strike, Abbildung 5.15.
- Die höheren Momente sind verflochten. Eine Änderung der Smile-Form lässt sich nicht sauber entweder der Schiefe oder der Kurtosis zuschreiben.
- Die Mitte-Markt-Implizite der Oktober-Optionen von GameStop am 5. September 2007, am Geld 49,67, Abbildung 5.13, wird von σ = 0,508, µ_3 = −0,701 und µ_4 = 4,42 an die Corrado-Su-Preise angepasst.
- Die Volatilität in dieser Formel ist nicht die am Geld liegende implizite Volatilität.

## Funktionsweise

- Eine einfache Parametrisierung teilt das Smile nach dem Delta der Option und dividiert alle Volatilitäten eines Monats durch die am Geld liegende Volatilität dieses Monats. Die Kurve ist über die Zeit bemerkenswert konstant. Ein Grund dafür ist nicht bekannt, es kann ein Artefakt der Fortschreibung durch Market Maker sein. Einen Vergleich der impliziten Volatilitäten mit Eigenschaften der realisierten Verteilung liefert das nicht.
- Tabelle 5.3, QQQQ am Morgen des 13. September 2007: Die skalierten Volatilitäten der aus dem Geld liegenden Deltas liegen über Oktober, November, Dezember und März eng beieinander, beim 10-Delta 1,47, 1,47, 1,46 und 1,44, beim 50-Delta überall 1,00, am anderen 10-Delta 0,77, 0,77, 0,79 und 0,79. Die rohen Oktoberwerte betragen 35,8, 24,4 und 18,7. Bei nötiger Interpolation und der Breite der Geld-Brief-Spanne in Volatilitätspunkten ließe sich argumentieren, dass alle Monate dasselbe Smile hatten.
- Der ursprüngliche Ansatz, Optionen nur vom Quadrat der Bewegungen abhängig zu machen, ist fehlspezifiziert. Die BSM-Methode muss um Schiefe und Kurtosis erweitert werden. Corrado und Su leisten das über eine Gram-Charlier-Entwicklung der Renditen, deren Parameter zeitlich invariant sind, außer die Verteilung ändert wirklich ihre Form.
- Auf dem Blatt Corrado-Su Skew Curve lässt sich die implizite Volatilitätskurve als Funktion des Strikes entweder durch Eintragen der impliziten Volatilitäten in die Zellen F3 bis F9 oder mit Solver erzeugen.
- Implizite Volatilität, Schiefe und Kurtosis werden dazu mit kleinsten Quadraten und Solver aus den quotierten Call-Preisen so bestimmt, dass sie zum Corrado-Su-Modell passen.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Außerhalb eines begrenzten Schiefe-Kurtosis-Bereichs ist die Gram-Charlier-Entwicklung keine Wahrscheinlichkeitsdichte, Abbildung 5.16, und Optionspreise können negativ werden. Beispiel: 65-Call bei −0,21, wenn Basis 50, 50 Tage, Zins 5 Prozent, Volatilität 50 Prozent, Schiefe −0,7 und Kurtosis 0.

## Beispiele

- Die aus den Juni-VIX-Optionen am 19. März 2012 mit der Butterfly-Methode abgeleitete Verteilung, bei noch etwa drei Monaten und einem Juni-Future von 23,95, hat gegenüber einer Lognormalverteilung einen deutlich beschränkteren linken Schwanz: fast keine Chance, dass der VIX am Juni-Verfall unter 10,00 liegt. Der rechte Schwanz ist ebenfalls beschränkter, große Aufwärtsbewegungen sind weniger wahrscheinlich als lognormal, am äußersten rechten Ende scheint der Markt eine etwas höhere Chance einer sehr großen Aufwärtsbewegung zu implizieren.
- Die implizite Volatilität des Strikes 35 entsteht, indem Solver die Differenz zwischen den Zellen G3 und H3 durch Ändern der Zelle F3 minimiert.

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
