---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Optionsvolatilität"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Forward Volatility


## Kurzdefinition

- Die Forward-Volatilität ist die Volatilität, die der Markt zwischen dem Verfall der kurzen Option bei t1 und dem Verfall der langen Option bei t2 impliziert.

## Kernaussagen

- Aus der Diskussion der Forward Volatility folgt, dass die Varianz proportional zur Zeit ist: Ist die Varianz über den Zeitraum t1 gleich σ1² und die Varianz über einen anschließenden Zeitraum t2 gleich σ2², ist die Varianz über beide Zeiträume zusammen (σ1² mal t1 plus σ2² mal t2) geteilt durch (t1 plus t2).
- Weil die Varianz proportional zur Zeit ist, lassen sich Varianzkontrakte über aufeinanderfolgende Zeiträume kombinieren, auch wenn die Zeiträume ungleich lang sind.
- Der VIX ist eine theoretische 30-Tage-Implizite. Sein Wert wird aus Optionsstrips in den zwei Monatsverfällen gebildet, die 30 Tage einklammern. Die Strips werden danach gewichtet, wie nah ihr Verfall an 30 Tagen liegt.
- Gehandelte Kontrakte auf den VIX verfallen typischerweise 30 Tage vor dem Verfall der Optionen, aus denen die VIX-Werte gerechnet werden, gewöhnlich am dritten Mittwoch des Vormonats. Der Januar-VIX verfällt 30 Tage vor den Februar-SPX-Optionen, der Februar-VIX 30 Tage vor den März-SPX-Optionen, und so weiter.
- Liegen genau 30 Tage bis zum Verfall der SPX-Optionen, bestimmt allein der Verfallsmonat dieser SPX-Optionen den Wert des VIX am Verfall.
- Im ursprünglichen VIX wurden die zwei nahen Verfälle nach ihrer Nähe zu 30 Tagen gewichtet. Bei Restlaufzeiten von 14 und 42 Tagen ist das Gewicht (30 minus 14) durch 28 für den ferneren und (42 minus 30) durch 28 für den näheren Monat.
- Der VIX nach der Umstellung von 2003 ist eine diskrete Fassung von Gleichung 12.2: der vom S&P-500-Optionsmarkt erwartete Volatilitätswert über die nächsten 30 Tage.
- Die Formeln 12.3 bis 12.5 werden auf die ersten beiden Verfälle T1 und T2 angewandt und danach auf eine konstante 30-Tage-Volatilität interpoliert.
- Die Interpolation nach Gleichung 12.6 lautet VIX = 100 mal der Wurzel aus { [T1 σ²_VIX1 mal (NT2 minus N30) durch (NT2 minus NT1) plus T2 σ²_VIX2 mal (N30 minus NT1) durch (NT2 minus NT1)] mal N365 durch N30 }; NT ist die Zahl der restlichen Minuten des jeweiligen Kontrakts.
- Die CBOE rechnet die Verfallszeit T minutengenau.
- Der Cash-VIX lässt sich augenblicklich replizieren, müsste aber fortlaufend rebalanciert werden, um bei 30 Tagen Restlaufzeit zu bleiben und wegen der Konkavität durch die Quadratwurzel.

## Funktionsweise

- Sie entspricht einem Forward-Zins: welcher Satz zwischen zwei Fälligkeiten gelten muss, damit keine Arbitrage bleibt.
- Zinsen sind proportional zur Zeit, Volatilität zur Quadratwurzel der Zeit.
- Die Rechnung folgt daraus, dass die Varianz direkt proportional zur Zeit ist: die Forward-Varianz mal (t2 minus t1) ist gleich der langen Varianz mal t2 abzüglich der kurzen Varianz mal t1.
- Die Beziehung lässt sich auf beliebig viele aufeinanderfolgende Zeitstücke erweitern. Die Volatilität von t0 bis tn setzt sich aus den zeitgewichteten Forward-Varianzen zusammen.
- Der Graph der Forward-Volatilitäten hat dieselbe Grundform wie der Graph der Kalenderspread-Impliziten. Beide heben die Fehlbepreisung einzelner Verfallmonate hervor.
- Den vom Optionspreis implizierten Sprung erhält man aus dem Vergleich der am Geld liegenden impliziten Volatilitäten von Frontmonat und zweitem Monat. Kurz vor dem Ereignis soll der größte Teil der Differenz aus der Unsicherheit der Ankündigung stammen. Andere Gründe sind möglich, das Ereignis soll aber dominieren.
- Liegt die implizite Volatilität des Frontmonats unter der des zweiten Monats, wird dem Ereignis keine Bewegung zugerechnet.
- Liegt der Frontmonat darüber, wird zuerst die Forward-Volatilität σ_12 berechnet, die vom ersten Verfall T_1 bis zum zweiten Verfall T_2 impliziert wird: σ_12 = Wurzel aus (σ_2² T_2 − σ_1² T_1) geteilt durch (T_2 − T_1). σ_1 ist die implizite Volatilität des Frontmonats, σ_2 die des zweiten Monats. Gleichung 5.2.
- Die dem Ereignis zugerechnete Volatilität σ_E ist die Differenz aus Frontmonatsvolatilität und Forward-Volatilität: σ_E = Wurzel aus T_1 mal (σ_1² − σ_12²), gleich der Wurzel aus (σ_1² − σ_2²) mal T_1 mal T_2 geteilt durch (T_2 − T_1). Gleichung 5.3.
- Mit Gleichung 2.12 ist die erwartete absolute Rendite, der Sprung, E(|R|) = Wurzel aus (2/π) mal σ_E. Gleichung 5.4. Aus den beiden vorderen impliziten Volatilitäten folgt so der erwartete Sprung, der mit der eigenen Schätzung der tatsächlichen Bewegung verglichen wird.
- Im risikoneutralen Maß ist die Varianz der Rendite zwischen den Zeitpunkten T1 und T2 modellfrei durch Gleichung 12.1 gegeben: (2/T) mal dem Integral von 0 bis unendlich von [C(T2, X exp(r T2)) minus C(T1, X exp(r T1))] geteilt durch X² dX.
- Carr und Madan (1998) bauen aus dem gesamten Strike-Querschnitt einer Fälligkeit, nicht nur aus den am Geld liegenden Optionen, ein Portfolio, dessen Exposure zur Varianz vom Preis des Underlyings unabhängig ist.
- Britten-Jones und Neuberger (2000) formalisieren diese Idee; Jiang und Tian (2005) erweitern sie auf den Fall mit Dividenden und einem risikofreien Zins ungleich null.
- Gleichung 12.2 schreibt dieselbe Varianz ab der Gegenwart, im Einklang mit der diskreten Form, in der exp(rT) den Optionspreis multipliziert: (2/T) mal exp(rT) mal dem Integral der Puts von 0 bis zum Forward plus dem Integral der Calls vom Forward bis unendlich, jeweils durch X² geteilt.
- Gleichungen 12.1 und 12.2 liefern eine modellfreie implizite Varianz; die Quadratwurzel zur Volatilität erzeugt nach der Jensenschen Ungleichung einen Aufwärts-Bias.

## Voraussetzungen


## Anwendung im Trading

- Die Implizite eines Kalenderspreads ist die eine Volatilität, die auf beide Monate angewandt den Spreadwert gleich dem Marktpreis macht.
- Sie dient dem Vergleich der Monate untereinander, nicht der Frage, ob die implizite des ganzen Komplexes zu hoch oder zu tief ist.
- Bei abwärts geneigter Termstruktur liegen alle Kalenderspread-Impliziten unter der Kurve, bei aufwärts geneigter darüber.
- Liegen alle Impliziten auf der Best-Fit-Linie, ist die Kurve glatt und kein Kalenderspread offensichtlich fehlbewertet.
- Für einen am Geld liegenden Spread schätzt man die Implizite näherungsweise als Spreadpreis geteilt durch Spread-Vega, also (O2 minus O1) geteilt durch (V2 minus V1), weil das Vega am Geld gegenüber der Volatilität relativ konstant ist.
- Die Näherung ist wegen Rundung und der leichten Vega-Änderung ungenau, taugt aber zur schnellen Einordnung.
- Settlementpreise müssen den handelbaren Markt nicht treffen. Wer sie als Signal nimmt, kann die Option dort nicht handeln können.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Am 5. Februar 2010, EuroStoxx 50 am Geld, Basis 100, ohne Zins: Februar 14 Tage, 29,61 Prozent, Call 2,31, Vega 0,078; März 42 Tage, 28,06 Prozent, Call 3,80, Vega 0,135. Der Spread kostet 1,49 und hat die Implizite 25,94 Prozent bei einem Spread-Vega von 0,057.
- Dieselbe gemeinsame Volatilität muss unter 28,06 Prozent liegen, weil der März dort fair wäre, der Februar aber zu teuer, und der Spread sonst mehr als 1,49 wert wäre.
- Die weiteren Spread-Impliziten desselben Tages sind März/April 24,02 Prozent bei Preis 0,94, April/Juni 21,50 bei 1,41, Juni/September 23,28 bei 1,67, September/Dezember 22,70 bei 1,32, Dezember/Juni 2011 21,13 bei 1,99 und Juni/Dezember 2011 22,67 Prozent bei 1,76.
- Juni 2010 mit 25,61 Prozent lag unter der Best-Fit-Linie und war gegenüber nahen Verfällen unterbewertet. September mit 25,08 und Dezember mit 24,71 Prozent lagen darüber, September war deutlich überbewertet.
- Kauf des April/Juni-Kalenderspreads und Verkauf des Juni/September-Kalenderspreads ergeben zusammen einen Time Butterfly.
- Ist die annualisierte Volatilität über zwei Monate 25 und über den folgenden Monat 22, beträgt die annualisierte Varianz über die gesamten drei Monate [(2/12) mal 625 plus (1/12) mal 484] geteilt durch (3/12) gleich 578.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 235–242 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-027-p235-p242|S. 235–242]]

## Verwandte Themen
