---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Portfolioführung"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Correlation-Adjusted Sizing


## Kurzdefinition

- Werden mehrere günstige Wetten gleichzeitig gesetzt, sind die optimalen Brüche gemeinsam aus der gemeinsamen Verteilung zu bestimmen und nicht jeder für sich.

## Kernaussagen

- Die Kelly-Allokation h hoch K(t) gleich (ΣΣ') hoch minus 1 mal (a plus A X(t)) setzt die riskanten Gewichte mit der Inversen der Kovarianz, sodass die Größe jeder Position von den Varianzen und Kovarianzen aller Assets abhängt.
- Im Merton-Modell ist die optimale Allokation h* gleich 1 geteilt durch (1 minus γ) mal (ΣΣ') hoch minus 1 mal P, mit P gleich μ minus r mal Einsvektor. Der Skalar 1 geteilt durch (1 minus γ) skaliert diese kovarianzeinadjustierte Richtung einheitlich.
- Der Long-Short-Hedgefonds H hat Nettogewicht null: die Summe der Long-Positionen wird genau durch die Summe der Short-Positionen ausgeglichen. Er handelt die Kombewegung von Assets und Faktoren und ist ein makroorientiertes Overlay in der Assetallokation.
- Die Variabilität von Alpha wird als unkorreliert mit Faktoren und Assets angesetzt: das letzte Element von ξ ist 0 und die ersten n plus m Elemente von w sind 0, wie es die Theorie des aktiven Managements nahelegt (Grinold und Kahn 1999). Der Term (ΣΣ') hoch minus 1 mal Σw schätzt die lineare Beziehung zwischen den Assetrisiken und diesem Alpharisiko.
- Für zwei unabhängige Even-Money-Münzen mit Gewinnwahrscheinlichkeiten p1 und p2 gilt f1* = (c + d)/2 und f2* = (c − d)/2, mit c = (p1 p2 − q1 q2)/(p1 p2 + q1 q2) und d = (p1 q2 − q1 p2)/(p1 q2 + q1 p2).
- Mit Vorteilen m1 = p1 − q1 und m2 = p2 − q2 ist c = (m1 + m2)/(1 + m1 m2); bei Vorteilen von wenigen Prozent liegen die Kürzungsfaktoren gegenüber dem Einzelbruch nahe bei 1.
- Sind beide Münzen gleich mit Vorteil m, ist der optimale Bruch je gleichzeitig gesetzter Münze m/(1 + m²), gegenüber m, wenn dieselbe Münze nacheinander gesetzt wird.
- Bei zwei identisch verteilten, aber korrelierten Münzen ist f* = m/(2(2c + m)); mit fallender Korrelation steigt f* je Wette.
- Bei Korrelation 1 ist f* = m/2 je Wette, bei Korrelation 0 ist f* = m/(1 + m²), bei Korrelation −(1 − m)/(1 + m) ist f* = 1/2.
- Gleichzeitige Wetten auf verschiedene Sportspiele waren näherungsweise unabhängig, und die passenden Brüche lagen nur mäßig unter den Einzelwetten.
- Blackjack-Hände am selben Tisch haben eine paarweise Korrelation, die Griffin mit etwa 0,5 schätzt; das senkt den Kelly-Bruch je Hand deutlich. Hände an verschiedenen Tischen sind unabhängig.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Ist der Bruch auf ungünstigen Situationen fest und auf günstigen frei, bleibt f* auf den günstigen Situationen bei p − q.
- Sind die Einsätze gekoppelt, ungünstig mit Bruch a f und günstig mit f, dann fällt f* der günstigen Situation, sobald a > 0 ist.
- Im Beispiel mit je Wahrscheinlichkeit 0,5 auf eine Situation mit Vorteil 0,02 und eine mit Nachteil 0,02 sinkt f* von 0,0200 bei a = 0 über 0,0120 bei a = 1/3 auf 0 bei a = 1.
- Die Gesamterwartung geteilt durch den erwarteten Einsatz ist 0,02(1 − a)/(1 + a); bei a = 1/3, einem Spread von 3 zu 1, beträgt sie 0,01 und f* etwa 0,012 statt 0,02.
- Mit der Nebenbedingung, dass der günstige Einsatz höchstens das k-Fache des Mindesteinsatzes ist, lautet die Lösung das Minimum aus Kelly-Bruch und diesem Vielfachen.

## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-023-p419-p438|S. 419–438]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]

## Verwandte Themen
