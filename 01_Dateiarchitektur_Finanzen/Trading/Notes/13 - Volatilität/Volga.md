---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Optionsvolatilität"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-01
---

# Volga


## Kurzdefinition

- Volga oder Vomma, beides eine Zusammenziehung aus Volatilität und Gamma, ist die Sensitivität des Vegas gegenüber einer Änderung der Volatilität.
- Volga, auch Vomma, ist die Sensitivität des Vega gegenüber einer Änderung der Volatilität.
- Volga ist die Sensitivität des Vega gegenüber einer Änderung der Volatilität. Die Formen der Gewinn- und Verlustkurven gegen die Volatilität in Abbildung 13-5 folgen daraus; die Darstellung steht in Kapitel 9, Abbildung 9-15.
- Volga ist die Sensitivität des Vegas einer Option gegenüber einer Änderung der Volatilität. Volga heißt auch Vomma.

## Kernaussagen

- Eine am Geld liegende Option mit einem Delta von ungefähr 50 hat ein nahezu konstantes Vega und deshalb eine Volga nahe null. Der Wert einer solchen Option gegen die Volatilität ist im Wesentlichen eine Gerade; die Steigung, das Vega, bleibt bei 20 Prozent, 30 Prozent oder einem höheren Wert nahezu gleich.
- Bewegt sich die Option ins Geld oder aus dem Geld, steigt die Volga. Das Maximum liegt bei Calls mit Deltas von ungefähr 10 und 90 und bei Puts mit Deltas von ungefähr minus 10 und minus 90.
- Mit längerer Restlaufzeit werden die Volga-Werte im Geld und aus dem Geld liegender Optionen sensitiver gegenüber dem Zeitablauf. Langfristige Optionen haben größere Volga-Werte als kurzfristige.
- Das Vega im Geld und aus dem Geld steigt tendenziell mit höherer Volatilität, weil die Deltas gegen 50 laufen und die Optionen sich stärker wie am Geld liegende Optionen verhalten, die das größte Vega haben. Das Vega einer am Geld liegenden Option sinkt bei steigender Volatilität nur sehr leicht; das wird in Kapitel 18 genauer behandelt.
- Das Vega einer am Geld liegenden Option ist proportional zum Ausübungspreis. Bei sonst gleichen Bedingungen hat ein Ausübungspreis von 100 ein doppelt so großes Vega wie ein Ausübungspreis von 50. Mit mehr Restlaufzeit steigt das Vega, mit weniger fällt es, und langfristige Optionen sind immer volatilitätssensitiver als kurzfristige.
- Die Ableitung ist die zweite Ableitung des Call-Werts nach der Volatilität und dieselbe Ableitung für den Put.
- Volga ist bei Deltas von 10 und von 90, bei langer Laufzeit und bei niedriger Volatilität am größten.
- Spread 1, der Short Straddle, hat eine Volga nahe 0. Sein Vega bleibt bei Änderungen der Volatilität konstant, weil das Vega einer At-the-money-Option bezüglich der Volatilität konstant ist.
- Spread 2, der Ratio Spread, hat negative Volga. Steigt die Volatilität, wird das Vega negativer; fällt sie, wird es weniger negativ. Änderungen der Volatilität arbeiten gegen die Position: der Verlust beschleunigt sich, wenn die Volatilität steigt, und der Gewinn verlangsamt sich, wenn sie fällt.
- Spread 3, der Long Butterfly, hat positive Volga. Änderungen der Volatilität arbeiten für die Position: die Verlustrate sinkt, wenn die Volatilität steigt, und die Gewinnrate steigt, wenn sie fällt.
- Positive Volga ist der Grund, warum der Butterfly bei dramatisch steigender impliziter Volatilität die anderen Spreads überholt und bei fallender Volatilität schneller an Wert gewinnt.
- Spread 5, der diagonale Call-Spread, hat negative Volga. Mit fallender Volatilität wird sein Vega weniger negativ und fällt bei etwa 10 Prozent Volatilität auf 0. Deshalb lässt der positive Effekt fallender Volatilität sehr schnell nach.
- Spread 6, der diagonale Put-Ratio-Spread, hat eine noch größere negative Volga. Sein Vega wird positiv, wenn die Volatilität unter 11 Prozent fällt.
- Der Short Calendar Spread hat eine Volga von 0. Sein Vega bleibt konstant, ob die Volatilität steigt oder fällt, und bietet einen gleichmäßigen Tausch zwischen Verlusten bei steigender und Gewinnen bei fallender Volatilität.
- Volga gehört zu den nichttraditionellen Maßen höherer Ordnung aus der Positionsanalyse, neben Vanna, Charm, Speed, Color, Vega Decay und Zomma.
- Positives Volga heißt, die Wertkurve gegen die Volatilität krümmt sich nach oben. Steigt die Volatilität, wird das Vega positiver oder weniger negativ. Fällt sie, wird das Vega negativer oder weniger positiv.
- Deshalb liegt die Break-even-Volatilität über der Schätzung, die den theoretischen Edge nur durch das aktuelle Vega teilt.
- Mit vergehender Zeit kann das Volga einer Position von positiv zu leicht negativ werden.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Im Sechswochenbuch ist das Volga positiv. Die Kurve kreuzt minus 6,00, den Ausgleich eines Edges von plus 6,00, bei etwa 36 Prozent statt bei den aus Vega minus 0,759 geschätzten 34,90 Prozent.
- Die Vierwochenkurve ist ungefähr eine Gerade, die Zweiwochekurve krümmt sich leicht nach unten.
- In Abbildung 21-20 ist das gesamte Volga bei den Aktienkursen 45 bis 95 in Fünferschritten minus 0,0004, minus 0,0008, minus 0,0023, minus 0,0005, 0, minus 0,0015, minus 0,0015, 0, plus 0,0002, minus 0,0009 und minus 0,0017.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]

## Verwandte Themen

- Die Sensitivität des Vegas gegenüber der Restlaufzeit heißt Vega Decay oder DvegaDtime. Bei Deltas zwischen 10 und 90 ist sie am größten und nimmt zu, wenn die Restlaufzeit sinkt. Die Bezeichnung Vanna kann neben der Sensitivität des Deltas gegenüber der Volatilität auch die Sensitivität des Vegas gegenüber dem Basispreis meinen; beide Deutungen sind mathematisch identisch.
