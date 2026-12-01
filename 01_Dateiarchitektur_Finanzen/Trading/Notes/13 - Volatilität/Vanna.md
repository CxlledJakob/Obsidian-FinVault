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

# Vanna


## Kurzdefinition

- Die Vanna ist die Sensitivität des Deltas gegenüber einer Änderung der Volatilität. Sie ist eine Sensitivität zweiter Ordnung. Gamma, Vanna und Charm sind die Sensitivitäten des Deltas gegenüber Basispreis, Volatilität und Restlaufzeit.
- Dieselbe Bezeichnung Vanna meint auch die Sensitivität des Vegas gegenüber einer Änderung des Basispreises. Beide Deutungen sind mathematisch identisch.
- Vanna ist die Sensitivität von Delta und von Vega gegenüber einer Änderung der Volatilität und des Basispreises.
- Vanna ist die Sensitivität des Deltas einer Option gegenüber einer Änderung der Volatilität.

## Kernaussagen

- Die Vanna liegt bei einem Delta nahe 50 oder minus 50 ungefähr bei null. Genau null ist sie bei Delta-Werten etwas über 50 und etwas unter minus 50, wegen der unsymmetrischen Lognormalverteilung.
- Am größten ist die Vanna bei Call-Deltas nahe 20 und 80 und bei Put-Deltas nahe minus 20 und minus 80. Diese Optionen bewegen sich bei höherer Volatilität am schnellsten in Richtung 50 und bei niedrigerer Volatilität oder kürzerer Restlaufzeit am schnellsten von 50 weg.
- Deltas, die schon nahe 0, 50 oder 100 liegen, ändern sich bei einer Änderung von Volatilität oder Zeit am wenigsten. Deltas ungefähr in der Mitte zwischen diesen Werten ändern sich am stärksten.
- Die Vanna-Graphen von Calls und Puts haben dieselbe Form. Die Vanna bewegt sich gegen die Volatilität: sie fällt, wenn die Volatilität steigt, und sie steigt, wenn die Volatilität fällt.
- Die Vanna hängt von Änderungen der Volatilität ab und ist von der Restlaufzeit nicht wesentlich betroffen.
- Die Ableitung ist die zweite gemischte Ableitung des Call-Werts nach Basispreis und Volatilität und dieselbe Ableitung für den Put.
- Vanna ist bei Deltas von 15 bis 20 und von 80 bis 85 sowie bei niedriger Volatilität am größten.
- Zomma ist die Sensitivität von Gamma und von Vanna gegenüber Volatilität und Basispreis, die dritte Ableitung nach Basispreis zweimal und Volatilität einmal, gleich der Ableitung des Gammas nach der Volatilität, am größten am Geld, nahe am Verfall und bei niedriger Volatilität.
- Sieht man von Extremen sehr tief im Geld oder sehr weit aus dem Geld ab, liegt das maximale Vega dort, wo das Vanna der Option null ist. Das maximale Gamma liegt dort, wo Speed null ist, und das maximale Theta dort, wo Charm null ist.
- Vanna ist für Calls und Puts gleich. In der Fortsetzung von Abbildung 18-6 steht es neben Charm, Speed, Color, Volga, auch Vomma genannt, Vega Decay und Zomma.
- Ist der Anpassungsfaktor b gleich null, liegen maximales Gamma und maximales Theta beim selben Basispreis über dem Ausübungspreis, das maximale Vega bei einem Basispreis unter dem Ausübungspreis. Steigt b über null, fallen die Basispreise für maximales Gamma und maximales Vega, und der Basispreis für maximales Theta steigt.
- Die vollständige Liste der Sensitivitäten und ihrer Formeln verweist das Buch auf Espen Gaarder Haug, The Complete Guide to Option Pricing Formulas, 2. Auflage, 2007, McGraw-Hill.
- Vanna gehört zu den nichttraditionellen Maßen höherer Ordnung. Sie zeigen, wie sich die Risiken ändern, wenn sich die Marktbedingungen ändern.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- In Abbildung 21-20 ist das gesamte Vanna bei den Aktienkursen 45, 50, 55, 60, 65, 70, 75, 80, 85, 90 und 95 der Reihe nach minus 5, plus 28, minus 98, minus 115, plus 34, plus 16, minus 131, minus 149, minus 30, plus 74 und plus 100.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 362–381 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-020-p362-p381|S. 362–381]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]

## Verwandte Themen

- Der Charm, auch Delta Decay, ist die Sensitivität des Deltas gegenüber dem Zeitablauf, ebenfalls eine Sensitivität zweiter Ordnung. Seine Graphen haben dieselbe Form wie die der Vanna, mit einem Wert nahe null um Delta 50 oder minus 50 und den größten Werten bei Call-Deltas nahe 20 und 80 sowie Put-Deltas nahe minus 20 und minus 80. Er fällt mit mehr Restlaufzeit und steigt mit weniger und ist von Volatilitätsänderungen nicht wesentlich betroffen.
