---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Positionsgröße"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Optimal f


## Kurzdefinition

- Optimal f ist der feste Bruchteil des aktuellen Kapitals, der die exponentielle Wachstumsrate G(f) gleich dem Erwartungswert von log(1 plus f mal Auszahlung) maximiert.
- Die optimalen Anteile v-Stern maximieren den erwarteten Nutzen des Wachstumsfaktors Summe über i ab 2 von (P tief i minus r) mal v tief i plus r, unter der Solvenzbedingung, dass dieser Faktor mit Wahrscheinlichkeit 1 mindestens null ist, und unter Nichtnegativität der nicht leerverkaufbaren Titel.
- Der optimale Bruch f* ist der Anteil des laufenden Vermögens, der die asymptotische Wachstumsrate maximiert.

## Kernaussagen

- Bei Bernoulli-Versuchen mit p größer als 1/2 liegt das eindeutige Maximum bei f* gleich p minus q, zwischen 0 und 1, und G(f*) gleich p log p plus q log q plus log 2 ist positiv.
- Es gibt einen eindeutigen kritischen Bruchteil fc mit f* kleiner als fc kleiner als 1 und G(fc) gleich 0. G steigt auf dem Intervall von 0 bis f* streng von 0 auf G(f*) und fällt auf dem Intervall von f* bis 1 streng von G(f*) nach minus unendlich.
- Unterhalb fc geht das Vermögen fast sicher gegen unendlich, bei fc schwankt es fast sicher zwischen 0 und unendlich, oberhalb fc geht es fast sicher gegen 0.
- Satz 8: Liegt der linke Rand der Auszahlungsverteilung bei a und ist der Mittelwert positiv, ist G′ auf dem Intervall von 0 bis minus 1/a streng fallend, und G′ gleich 0 hat dort genau eine Lösung f*, genau dann, wenn G′ bei Annäherung an minus 1/a negativ wird.
- Für unabhängige Versuche mit Auszahlung Qi gibt es ein fast sicher eindeutiges fi*, das E log(1 plus fi Qi) maximiert. Bei Bernoulli-Versuchen ist dieses fi* gleich pi minus qi, sofern pi größer als 1/2 ist.
- Bellman und Kalaba zeigen, dass dieses f* auch außerhalb der Klasse fester Bruchteile E log Xn maximiert.
- Das Maximum existiert, und die maximierenden Anteile sind endlich und eindeutig, weil die Zielfunktion auf einer nichtleeren, abgeschlossenen, beschränkten und konvexen Menge streng konkav ist.
- Ist der Nutzen nach unten unbeschränkt, ist der optimale Wachstumsfaktor mit Wahrscheinlichkeit 1 strikt positiv.
- Das Maximum ist mindestens u(r), der Nutzen der reinen Zinsanlage, bei der alle riskanten Anteile null sind.
- Bei logarithmischem Konsum-Nutzen wird das nach dem Konsum verfügbare Kapital so aufgeteilt, dass die erwartete Wachstumsrate von Kapital plus Barwert des Nichtkapitaleinkommens maximiert wird. Der investierte Anteil von x plus Y ist der Geduldfaktor α, die Aufteilung auf die Titel ist v-Stern.
- Der Mix v-Stern hängt nicht von Vermögen, Einkommen und Ungeduld ab, nur von den Renditeverteilungen, dem Zins und der Einperioden-Nutzenfunktion. In den Modellen I bis III skaliert der Betrag mit x plus Y; in Modell IV ist der riskante Betrag auf allen Vermögensstufen konstant.
- Die notwendige und hinreichende Wachstumsbedingung E log W größer als null zerlegt sich in log(1 minus B) plus den erwarteten Logarithmus des mit v-Stern gebildeten Portfoliowachstumsfaktors. Bei logarithmischem Nutzen ist 1 minus B gleich α, und v-Stern maximiert diesen erwarteten Logarithmus unter den Zulässigkeitsbedingungen.
- Im Markov-Modell ist v tief i j m der Anteil des Kapitals, der im Zustand m der Periode j in Chance i liegt. Der verliehene Anteil ist 1 minus der Summe der riskanten Anteile. Die maximierenden Anteilsvektoren existieren, sind endlich und eindeutig.
- Bei serieller Abhängigkeit maximiert nur der logarithmische Endnutzen in jeder Periode denselben Anteil, ohne die Renditeverteilungen späterer Perioden zu kennen. Für die Potenzfunktion x hoch 1/2 hängen die optimalen Anteile eine Periode vor dem Horizont bereits von den zustandsabhängigen Maxima der nächsten Periode ab, sobald es mehr als einen Zustand gibt.
- Das Growth-Optimum-Portfolio ist das Portfolio mit der höchsten erwarteten Wachstumsrate des Realvermögens. Hakansson und Liu zeigen ein Separationstheorem: die optimale Investitionsfolge ist auch bei zeitlich abhängigen Renditen unabhängig von der Folge der Vermögensniveaus.
- Zu einer Folge von Preisrelativen ist das beste konstant rebalancierte Portfolio b* dasjenige b im Simplex, das den Vermögensfaktor S_n(x^n, b) maximiert.
- Dieses b* setzt die Kenntnis der Marktperformance für die Zeiten 1 bis n voraus und ist keine nichtantizipierende Anlagestrategie.
- Das beste konstant rebalancierte Portfolio übertrifft mindestens das beste einzelne Asset.
- In der Praxis wird erwartet, dass das Vermögen des im Nachhinein besten konstant rebalancierten Portfolios exponentiell wächst, mit einer Rate aus Drift und Volatilität der Assetpreise.
- Der optimale Bruchvektor γ* maximiert φ(γ) = E(log(1 + Summe γ_k X_k)) über alle nichtnegativen Brüche mit Summe höchstens 1.
- φ ist konkav. Erreichen zwei Punkte das Maximum und ist φ auf ihrer Verbindungsstrecke gleich der Verbindungsstrecke der Funktionswerte, dann stimmen die Auszahlungen der beiden Punkte fast sicher überein.
- Für die auf x ≥ −1 verschobene Exponentialdichte gibt es genau einen optimalen Bruch in der halboffenen Strecke von 0 bis 1, und er ist 0 genau dann, wenn λ ≥ 1.
- Das Münzbeispiel opfert Erwartung, 49,5 gegen etwa 24,7, und glättet damit die Wachstumsrate bei den Brüchen etwa 0,54 und 0,46 auf der Kante Summe gleich 1.
- Lemma 3: φ ist dort stetig, wo es endlich ist, und nimmt sein Maximum an einem Punkt γ* in der Menge der zulässigen Brüche an.
- Für jedes k mit γ*_k ungleich 0 ist E(X_k / (1 + γ* · X)) endlich und nichtnegativ. Dieser Wert ist für alle solchen k gleich und mindestens so groß wie für jede andere Koordinate.
- Ist die Summe der optimalen Brüche kleiner als 1, sind diese Erwartungen 0. Ist die Summe gleich 1, dürfen sie positiv sein.
- Bei diskreten Variablen mit endlich vielen Werten ist φ am Optimum differenzierbar. Wäre γ* · X = −1 mit positiver Wahrscheinlichkeit, wäre φ minus unendlich und könnte nicht maximal sein, weil φ(0) = 0 ist.
- Für die uniforme Familie auf dem Intervall von −1 bis b bleibt der optimale Bruch einer einzelnen Variable für jedes b strikt unter 1. Zwei unabhängige Kopien werden bei genügend großem b mit dem gesamten Vermögen belegt.
- Für X = 2 ist der optimale Bruch y* = 1, und jeder kleinere Bruch auf dieselbe Variable ist schlechter.
- Für den bedingten CRRA-Nutzen ist der optimale Anteil das Kelly-Benchmark mal 1/(1−β), mit dem Benchmark gleich inverser Varianzmatrix mal Überschussrenditen.
- Geht β gegen null, wird der Nutzen logarithmisch und der optimale Anteil das unverminderte Wachstumsportfolio.
- Der Bruch 1/(1−β) ist das Maß der relativen Risikoaversion nach Pratt (1964); für 0 < β < 1 liegt er über eins und wird durch Kredit finanziert.
- Im Growth-Security-Problem ist der Anteil an den riskanten Assets das Minimum aus eins und einem Bruch aus aktuellem Vermögen, Vermögenszielen und Sicherheitsniveau.
- Werden die Vermögensziele an β gekoppelt, stimmt dieser Bruch mit 1/(1−β) überein und bleibt über die Rebalancing-Zeitpunkte konstant.
- Die CRRA-Lösung ist unabhängig von aktuellem Vermögen und Horizont; die Growth-Security-Lösung hängt von beiden über die Ziele ab.
- Bei Gewinn und Verlust von je 1 ist f* = p − q.
- Bei einer Quote von O zu 1 ist f* gleich Edge geteilt durch Odds.
- In stetiger Zeit ist f* = (μ − r)/σ².
- Für die simulierten Quoten 1 zu 1 bis 5 zu 1 liegen die optimalen Brüche zwischen 0,14 und 0,028.
- Die Zuordnung von Edge zu f* im Even-Money-Fall lautet 0 zu 0, 2 zu 0,02, 20 zu 0,2, 60 zu 0,6, 80 zu 0,8 und 98 zu 0,98.
- Beim Even-Money-Münzwurf maximiert f* = p − q den Wachstumskoeffizienten, und g(f*) = p log p + q log q + log 2.
- Der kritische Bruch fc ist die eindeutige Nullstelle von g oberhalb von f*; jenseits von fc ist das Wachstum negativ.
- Bei Gewinn von b Einheiten je Einsatz und Vorteil pb − q > 0 ist f* = (bp − q)/b.
- Bei Gewinn b und Verlust a mit m = bp − aq > 0 ist f* = m/(a b).
- Wechseln die Wahrscheinlichkeiten, ist auf Versuch i der Bruch p_i − q_i optimal.
- Die erwartete Zeit bis zum Ziel ist (ln C)/g(f) und nur bei f* minimal.
- Zwei gleiche unabhängige Münzen gleichzeitig: je Münze f* = m/(1 + m²), nacheinander je Münze f* = m.
- Zwei gleiche korrelierte Münzen: f* = m/(2(2c + m)), von m/2 bei Korrelation 1 bis 1/2 bei Korrelation −(1 − m)/(1 + m).
- Im Blackjack ist die Varianz in der Regel größer als 1, deshalb liegt der Kelly-Bruch unter dem des Münzwurfs mit derselben Erwartung.
- Bei proportionalen Wartwetten mit Kopplung a fällt f* der günstigen Lage von 0,02 bei a = 0 auf 0 bei a = 1; bei Spread 3 zu 1 ist f* etwa 0,012.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Aktie heute 20, in einem Jahr gleichverteilt auf 15 bis 35, schlechteste proportionale Auszahlung minus 1/4, daher f kleiner als 4. Es gilt 3 kleiner als f* kleiner als 4, und die Rechnung ergibt etwa 3,60. G(1) gleich 0,28 und G(3,60) gleich 0,59. Ohne Marge, wenn höchstens das ganze Kapital gesetzt werden darf, wird alles gesetzt.
- Calls zu 2 Punkten je Aktie, Masse 5/20 bei minus 1 und Dichte 2/20 auf dem offenen Intervall von minus 1 bis 6,5, Mittel 1,8125: f* gleich 0,57 und G(0,57) gleich 0,55. Die Erwartung der Calls liegt über der der unbegrenzten Marge, G der Marge liegt höher, und das Kriterium wählt die Marge.
- G bei einem Bruchteil, der sich 3 von unten nähert, ist 0,55. Deshalb wird Marge gewählt, wenn die Margin-Anforderung unter einem Drittel liegt, und es werden Calls gewählt, wenn die Anforderung über einem Drittel liegt.
- Zwei Zwei-Punkt-Verteilungen mit demselben Mittel und derselben Varianz haben verschiedene Wachstumsraten. Bei Massen 1/5 und 4/5 auf minus 1 und 3/2 ist G gleich minus 1/5 log 3 plus 4/5 log 2. Bei Massen 1/10 und 9/10 auf minus 2 und 4/3 ist G gleich minus 1/10 log 4 plus 9/10 log(3/2) und kleiner. Das Vermögen, das den optimalen Bruchteil der ersten Verteilung setzt, schlägt asymptotisch fast sicher jedes Vorgehen in der zweiten.
- Der optimale Mix von Warrants long gegen Common short maximiert G(f) gleich E log(1 plus f tief S mal S plus f tief W mal W).
- Ohne Kredit ist der optimale Anteil an der einen riskanten Chance nur oberhalb einer horizonabhängigen Schwelle konstant im Verhältnis zu Kapital plus d. Bei zehn Perioden Restlaufzeit und d gleich 1.000 liegt diese Schwelle bei 1,023 Millionen Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-007-p115-p134|S. 115–134]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-008-p134-p153|S. 134–153]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-014-p248-p267|S. 248–267]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-015-p267-p286|S. 267–286]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-016-p286-p305|S. 286–305]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]

## Verwandte Themen
