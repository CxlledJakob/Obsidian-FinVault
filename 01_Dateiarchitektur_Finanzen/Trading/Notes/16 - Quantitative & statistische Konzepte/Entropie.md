---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Modelle"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Entropie


## Kurzdefinition

- Shannon definiert Entropie als die durchschnittliche Informationsmenge einer stationären Quelle und als die kleinste Bitzahl je Zeichen, mit der sich die Nachricht eindeutig dekodierbar beschreiben lässt.
- Für eine diskrete Zufallsvariable ist die Entropie die negative Summe aus Wahrscheinlichkeit mal Logarithmus der Wahrscheinlichkeit zur Basis 2.

## Kernaussagen

- Die Entropie liegt zwischen 0 und dem Zweierlogarithmus der Alphabetgröße.
- Die Entropie ist 0 genau dann, wenn ein Ausgang Wahrscheinlichkeit 1 hat, und sie ist maximal genau dann, wenn alle Ausgänge gleich wahrscheinlich sind.
- Information wird als Zweierlogarithmus von eins durch die Wahrscheinlichkeit gemessen, weil seltene Ausgänge mehr Information tragen als häufige.
- Die Redundanz ist eins minus den Bruch aus der Entropie und dem Zweierlogarithmus der Alphabetgröße und liegt zwischen 0 und 1.
- Kolmogorov verbindet die Redundanz einer Markov-Quelle mit ihrer Komplexität.
- Die Mutual Information ist die Kullback-Leibler-Divergenz der gemeinsamen Dichte zum Produkt der Randdichten und gleich der Summe der beiden Entropien minus der gemeinsamen Entropie.
- Mutual Information ist nichtnegativ, symmetrisch und genau dann 0, wenn die beiden Variablen unabhängig sind.
- Für gemeinsam normale Variablen ist die Mutual Information minus ein Halb mal dem Logarithmus von eins minus der quadrierten Korrelation.
- Mutual Information misst den Zusammenhang auch dann, wenn er nicht linear ist.
- Die normalisierte Variationsinformation ist eine aus der Mutual Information abgeleitete Metrik.
- Die Entropie eines unabhängig und identisch normalverteilten Prozesses ist der halbe Logarithmus des Produkts aus 2, Pi, e und der Varianz und beträgt für die Standardnormalverteilung etwa 1,42.
- Shannon-Entropie ist der Logarithmus der effektiven Anzahl der Ausgänge, wenn der Potenzparameter des verallgemeinerten Mittels gegen 1 geht.
- Entropie misst Information als Vielfalt einer Zufallsvariablen und ist damit ein Spezialfall eines Diversitätsmaßes, was die Verbindung zur Volatilität erklärt.
- Stellen die Eingabesymbole eines Kanals die Ausgänge eines Zufallsereignisses dar und sind Wetten zu mit den Wahrscheinlichkeiten vereinbaren Quoten möglich, kann der Spieler aus den empfangenen Symbolen sein Kapital exponentiell wachsen lassen. Die maximale exponentielle Wachstumsrate ist gleich der Übertragungsrate der Information. Das Ergebnis gilt auch für beliebige Quoten.
- Diese Gleichsetzung gibt der Übertragungsrate eine Bedeutung, auch wenn keine Kodierung beabsichtigt ist. Zuvor hatte nur Shannons Satz ihr eine Bedeutung gegeben: mit passender Kodierung lassen sich Binärzeichen mit dieser Rate und mit beliebig kleiner Fehlerwahrscheinlichkeit übertragen.
- Beim verrauschten Binärkanal mit Fehlerwahrscheinlichkeit p und korrekter Übertragung q ist die maximale Wachstumsrate 1 + p log p + q log q, der Logarithmus zur Basis 2, und das ist die Übertragungsrate R.
- Bei fairen Quoten ist Gmax = H(X) − H(X|Y). H(X) ist die Quellenrate nach Shannon. Das Maximum entsteht, wenn der gesetzte Anteil a(s|r) gleich der bedingten Wahrscheinlichkeit q(s|r) ist.
- Kelly zeigt 1956, dass die wechselseitige Information I(X; Y) zwischen einem Pferderennmarkt X und der Nebeninformation Y bei wiederholter Anlage die Wachstumsrate des Vermögens um δW gleich I(X; Y) erhöht.
- Barron und Cover verallgemeinern das 1988 auf allgemeine Aktienmarktverteilungen: die wechselseitige Information ist stets eine obere Schranke, δW kleiner oder gleich I, mit Gleichheit genau dann, wenn der Markt ein Pferderennmarkt ist. Ein Pferderennmarkt bedeutet, dass von N Teilnehmern genau einer gewinnt.
- Algoet und Cover zeigen mit einem Sandwich-Argument, dass der zeitliche Mittelwert des Logvermögens in jedem ergodischen Markt mit Wahrscheinlichkeit 1 gegen eine Konstante konvergiert. Der Satz von Shannon, McMillan und Breiman ist der Spezialfall, in dem der Markt ein Pferderennmarkt ist.
- Ein asymptotisches Gleichverteilungsresultat sagt, dass der Durchschnitt des Logarithmus des Kelly-Vermögens gegen W-Stern konvergiert, das maximale erwartete Logvermögen bedingt auf die unendliche Vergangenheit.
- Das universelle Portfolio entspricht der universellen Datenkompression: ein Verfahren, das für jede Quelle bis an die Grenze kommt, die man bei Vorauskenntnis der Quelle erreichen könnte, mit Lernkosten, die über die Zeit verschwinden.
- Die relative Entropie ist D(F∥G) = ∫ log(f/g) dF, mit dem Logarithmus zur Basis 2. Sie ist unendlich, wenn g auf einer Menge positiver Wahrscheinlichkeit unter F verschwindet.
- D(F∥G) ist der Fehler-Exponent des Hypothesentests F gegen G, nach Steins Lemma. Für ein diskretes X ~ P ist D(P∥Q) zudem der erwartete Zuwachs der Beschreibungslänge des Shannon-Fano-Codes zur falschen Verteilung Q.
- Die Mutual Information erfüllt I(X; Y) = H(X) − H(X|Y). Sie ist der Betrag, um den die Entropie von X durch Kenntnis von Y sinkt, zugleich die eingesparten Bits der erwarteten Beschreibungslänge, die erreichbare Kommunikationsrate und der Fehler-Exponent des Tests unabhängig gegen abhängig.
- Kelly setzt den Zuwachs der Verdopplungsrate durch Seiteninformation im Pferderennen mit der Mutual Information gleich. Barron und Cover beweisen allgemein 0 ≤ Δ ≤ I(X; Y), mit Δ = W(X|Y) − W(X).
- Im Pferderennen, in dem genau eine Aktie eine Rendite ungleich null liefert, ist die maximale erwartete Logrendite des skalierten Ergebnisses die Kullback-Leibler-Divergenz D(q∥β) = Σ q_i log(q_i/β_i). Der eindeutige log-optimale Einsatz ist b = q; die Quoten 1/β_i werden ignoriert.
- Ist das Referenzportfolio gleichgewichtet, β_i = 1/m, dann gilt D(q∥β) = log m − H(q), wobei H(q) = −Σ q_j log q_j die Shannon-Entropie ist.
- h*(Q) = log m − w*(Q) ist der minimale Verlust an erwarteter Logrendite gegenüber dem idealen Niveau r(P) + log m. Für die Punktmasse ist dieser Verlust min_j(−log q_j), für das Maximalmaß auf den Ecken ist er die Shannon-Entropie H(q).
- Beim Glücksspiel gegen uniforme Quoten mit Auszahlung m ist die bedingte maximale erwartete Logrendite log m minus der bedingten Entropie. Die Entropierate ist der Limes dieser bedingten Entropien, und die Wachstumsidentitäten verallgemeinern die der Entropierate.
- Die asymptotische Gleichverteilung der log-optimalen Anlage verallgemeinert den Satz von Shannon, McMillan und Breiman.
- Für einen stationär ergodischen Prozess, dessen Dichten bezüglich eines Markov-Referenzmaßes genommen werden, wächst log p(X_0, …, X_{n−1}) mit der relativen Entropierate der wahren Verteilung gegenüber diesem Referenzmaß. Der lim sup von (1/n) log der Likelihood-Quote einer Alternativdichte ist fast sicher höchstens 0.
- Die Shannon-Entropie ist H(p1, …, pm) = minus die Summe p_j log p_j.
- Das maximale, über alle nichtantizipierenden Strategien erreichbare Mindestverhältnis V_n des Endvermögens zum besten konstant rebalancierten Portfolio im Nachhinein ist der Kehrwert der Summe über alle n1 + … + nm = n von (n Fakultät durch n1 Fakultät mal … mal nm Fakultät) mal 2 hoch minus n mal H(n1/n, …, nm/n).
- V_n fällt nur polynomiell in n. Für zwei Assets verhält es sich im Wesentlichen wie 1 durch die Wurzel aus n, für m > 2 wie eine Konstante mal n hoch minus (m minus 1)/2.
- Der Preis der Universalität lässt die exponentielle Wachstumsrate unverändert: der Limes inferior von (1/n) log(S_n/S*_n) ist mindestens 0, und die Rendite der optimalen Strategie konvergiert gleichmäßig für jede Folge von Assetpreisänderungen gegen die des besten konstant rebalancierten Portfolios im Nachhinein.
- Die Schranke ist die bestmögliche. Es gibt Folgen von Preisänderungen, die S_n/S*_n für jede nichtantizipierende Strategie auf dieses V_n drücken.
- Der negative Logarithmus des Max-Min-Vermögensverhältnisses löst das punktweise Minimax-Redundanzproblem der universellen Datenkompression nach Shtarkov (1987). Die Leistung auf der schlechtesten Marktfolge ist durch die schlechteste Datenkompression beschränkt.
- Nach Kullbacks Lemma ist die Decay Rate der minimierten relativen Entropie einer Esscher-transformierten Dichte unter der Nebenbedingung, dass die transformierte erwartete Logrendite gleich der Zielwachstumsrate log r ist.
- Die Esscher-Dichte erfüllt dQ/dP = Rp hoch θmax(p) geteilt durch E[Rp hoch θmax(p)], und mit ihr gilt E hoch Q von log Rp = log r.
- Ein effizientes Portfolio hat die höchste Decay Rate unter allen Portfolios, deren transformierte erwartete Wachstumsrate gleich dem vorgegebenen log r ist.
- Geht log r gegen das maximale E[log Rp], geht θmax gegen 0, die transformierte Dichte konzentriert sich bei 1, die minimale relative Entropie geht gegen 0, und die Nebenbedingung zieht die zulässige Menge auf das log-optimale Portfolio zusammen.
- Die tatsächliche erwartete Wachstumsrate eines Decay-Rate-Portfolios liegt über dem Ziel; gleich dem Ziel ist nur die erwartete Wachstumsrate unter der Esscher-Transformation.
- Das optimale Wettproblem lässt sich als beschränkte Entropieminimierung schreiben: maximiere über p und minimiere über Q die Kullback-Leibler-Divergenz D(Q gegen π) unter der Nebenbedingung, dass der Erwartungswert von log Rp unter Q höchstens log r ist.
- Im Beispiel mit Gewinnwahrscheinlichkeit 0,60 und Ziel 1 Prozent je Wette lösen p = 14,1 Prozent und Q = 57 Prozent dieses Problem, und die relative Entropie im Sattelpunkt beträgt 0,18 Prozent je Wette.
- Dieser Wert ist zugleich die Decay Rate der Unterperformance-Wahrscheinlichkeit; die Bezeichnung D für beide Größen ist deshalb beabsichtigt.
- Die Nebenbedingung bindet in der Lösung; im skalaren Beispiel lässt sich Q deshalb geschlossen als Funktion von p aus der Nebenbedingung gewinnen und die Divergenz anschließend über p numerisch maximieren.
- Die konkrete Nebenbedingung lautet Q mal log(1 plus p) plus (1 minus Q) mal log(1 minus p) höchstens 0,01, und die Zielfunktion ist Q log(Q/0,60) plus (1 minus Q) log((1 minus Q)/0,40).
- Vermutlich der erste Einsatz beschränkter Entropie in der Finanzwirtschaft ist Cozzolino und Zahner (1973).
- Kitamura und Stutzer (2002) stellen den Zusammenhang zwischen Entropie und der Rate Function großer Abweichungen her.
- Geht θmax gegen 0, konzentriert sich die Esscher-Dichte bei 1, die minimale relative Entropie geht gegen 0, und die transformierten Wahrscheinlichkeiten nähern sich den tatsächlichen.

## Funktionsweise

- Der Plug-in-Schätzer bildet für Wortlänge w die empirischen Worthäufigkeiten und setzt die Entropierate als negative Summe aus Häufigkeit mal Zweierlogarithmus der Häufigkeit, geteilt durch w.
- Weil die empirische Verteilung die Maximum-Likelihood-Schätzung ist, heißt dieser Plug-in-Schätzer auch Maximum-Likelihood-Entropieschätzer.
- Bei einem stationären ergodischen Prozess liegt die empirische Verteilung für festes w und großes n nahe an der wahren, w muss groß genug und n deutlich größer als w sein.
- Lempel-Ziv zerlegt eine Nachricht in nicht redundante Teilstrings, und komplexe Nachrichten brauchen relativ zur Länge ein großes Wörterbuch.
- Ornstein und Weiss zeigen, dass die längste Übereinstimmung geteilt durch den Zweierlogarithmus der Historie gegen eins durch die Entropierate geht.
- Kontoyiannis schätzt den Mittelwert aus längster Übereinstimmung geteilt durch den Zweierlogarithmus der Historie und nimmt davon den Kehrwert als Entropierate.
- Nachrichten mit hoher Entropie erzeugen bei wachsender Historie relativ kürzere nicht redundante Teilstrings, Nachrichten mit niedriger Entropie längere.
- Die modifizierte Lempel-Ziv-Schätzung mittelt den Zweierlogarithmus der Fensterlänge geteilt durch die Matchlänge und vermeidet damit die Doeblin-Bedingung.
- Beim expandierenden Fenster muss die Nachrichtenlänge gerade sein, damit jedes Bit gelesen wird, weil der Index in der Mitte des Fensters liegt.
- Bias und Varianz der Matchlänge sind ausbalanciert, wenn die Zahl der Matches in der Größenordnung des quadrierten Zweierlogarithmus der Fensterlänge liegt.
- Für eine Länge von 2 hoch 8 ergibt das etwa ein Fenster von 198 und etwa 58 Matches.
- Binärcodierung setzt positive Renditen auf 1 und negative auf 0 und lässt Nullrenditen weg.
- Quantilcodierung vergibt die Codes nach Quantilen, deren Grenzen in der Trainingsstichprobe festgelegt werden.
- Sigmacodierung gibt ein festes Renditeintervall vor und vergibt so viele Codes, wie die Spannweite geteilt durch dieses Intervall, aufgerundet, braucht.
- Ohne Track Take, aber ohne die Annahme fairer Quoten, ist Gmax = −H(X|Y) + die Summe p(s) log αs, und das wird als H(α) − H(X|Y) geschrieben. Auch hier maximiert a(s|r) = q(s|r).
- Das Minimum von H(α) unter der Nebenbedingung, dass die Summe der Kehrwerte der Quoten eins ist, wird bei den fairen Quoten αs = 1/p(s) erreicht. Dann ist H(X) = H(α). Jede Abweichung von den fairen Quoten hilft dem Spieler.
- R = H(X) − H(X|Y) ist der Zuwachs der maximalen Wachstumsrate durch den Kanal. Ohne Kanal ist H(X|Y) = H(X), und Gmax wird bei null minimiert, wenn αs = 1/p(s) gesetzt wird. Das gibt den fairen Quoten eine weitere Bedeutung.
- Nach Mori ist die Verdopplungsrate W(b*(F), F) gleich dem Minimum von D(F∥G) über alle Verteilungen G mit E_G X_i ≤ 1 für jedes i.
- Die Ungleichung Δ ≤ I bedeutet: der Zuwachs der Verdopplungsrate des Marktes ist höchstens so groß wie die Abnahme der Beschreibungsrate von X durch die Seiteninformation Y.

## Voraussetzungen

- Der unveränderte Lempel-Ziv-Schätzer setzt Stationarität, Ergodizität, endlich viele Werte und die Doeblin-Bedingung voraus.
- Doeblin verlangt, dass nach endlich vielen Schritten jeder Ausgang positive Wahrscheinlichkeit hat, unabhängig von der Vergangenheit.
- Die entropieimplizierte Volatilität gilt nur, wenn die Renditen tatsächlich normalverteilt sind.
- Es ist ratsam, fraktional differenzierte Reihen zu codieren, weil sie noch Gedächtnis enthalten.

## Anwendung im Trading

- Die Entropie einer Preiszeichenkette misst den Grad der Markteffizienz zu einem Zeitpunkt: hohe Entropie bedeutet wenig Redundanz und viel Information.
- Ein dekomprimierter Markt ist effizient, weil die Preisinformation nicht redundant ist, ein komprimierter Markt ist ineffizient.
- Blasen entstehen in komprimierten Märkten mit niedriger Entropie.
- Als Beispiel kann ein Lernverfahren Momentum-Wetten profitabler finden, wenn Preise wenig Information tragen, und Mean-Reversion-Wetten, wenn sie viel Information tragen.
- Fiedor schätzt die Entropie nach Kontoyiannis (1997) und argumentiert, der entropiemaximierende künftige Ausgang könne am profitabelsten sein, weil frequentistische Modelle ihn am wenigsten vorhersagen.
- Meucci definiert eine entropieinspirierte Portfoliokonzentration aus den Risikoanteilen der Hauptkomponenten.
- Die Entropie einer quantisierten Folge von Kaufvolumenanteilen liefert über ihre Verteilungsfunktion ein Merkmal für Adverse Selection.
- Aus der Gauß-Formel folgt eine entropieimplizierte Volatilität gleich e hoch (Entropie minus ein Halb), geteilt durch die Quadratwurzel aus 2 Pi.

## Regeln und Kriterien

- Bei Preisbars zwischen zwei symmetrischen Barrieren um den Startpreis ist der Renditebetrag ungefähr konstant, deshalb liegt Binärcodierung dort nahe.
- Quantilcodes sind in der Stichprobe gleich häufig und außer Stichprobe nahezu gleich häufig und erhöhen die Entropiewerte im Mittel.
- Sigmacodes decken jeweils denselben Renditebereich ab, sind nicht gleich häufig und liefern im Mittel kleinere Entropiewerte, ein seltener Code erzeugt aber Ausreißer nach oben.
- Kontoyiannis beweist Konvergenz zur Shannon-Rate mit Wahrscheinlichkeit 1, wenn die Fensterlänge gegen unendlich geht, eine Monotonie wird nicht behauptet.

## Risiken und Grenzen

- Die Entropierate ist ein Grenzwert, bei kurzen Nachrichten kann man dieselbe Nachricht mehrfach wiederholen.
- Wegen des symmetrischen Matchfensters wird das letzte Bit nur bei gerader Länge berücksichtigt, bei ungerader Länge kann man das erste Bit entfernen.
- Stehen vor dem Ende unregelmäßige Folgen, fallen letzte Bits heraus: Die Raten von 10000111 und 10000110 stimmen überein, weil die 11 an sechster und siebter Stelle nicht matcht.
- Ist das Ende der Nachricht besonders wichtig, hilft die Entropie der umgekehrten Nachricht: 11100001 hat die Rate 0,96 und 01100001 die Rate 0,84.
- Binärcodierung verwirft Information, wenn der Renditebetrag stark streut, besonders bei Intraday-Zeitbars mit Heteroskedastizität aus ungleichmäßigen Ticks.
- Ein zu kleines Alphabet unterschätzt die Entropie, weil Information weggeworfen wird.

## Beispiele

- Mit Kontoyiannis' Methode auf Nachrichten der Länge 100 liefert ein Alphabet von mindestens 10 Buchstaben den theoretischen Wert, kleinere Alphabete unterschätzen ihn.
- Im Bootstrap liegt der Mittelwert bei zehn Buchstaben bei 1,43 und bei zwei Buchstaben bei 0,46, gegenüber dem theoretischen Wert 1,42.
- Im Pferderennen mit P{X = o_i e_i} = p_i ist das log-optimale Portfolio b*_i = p_i, also proportional zur Gewinnwahrscheinlichkeit und unabhängig von den Gewinnquoten o_i. Mit Seiteninformation Y gilt b*_i(y) = P(X = o_i e_i | Y), und Δ = H(X) − H(X|Y) = I(X; Y). Die Schranke ist dort scharf.
- Gegenbeispiel zur Schärfe: X ist (1, 1/2) oder (1, 3/4) je mit Wahrscheinlichkeit 1/2, und Y = X. Die erste Aktie dominiert, daher ist b* = (1, 0) für jedes y und Δ = 0, obwohl I(X; Y) = H(X) = 1 Bit beträgt.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 286–305 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-016-p286-p305|S. 286–305]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-003-p039-p058|S. 39–58]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-009-p153-p172|S. 153–172]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-010-p172-p191|S. 172–191]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-011-p191-p210|S. 191–210]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]

## Verwandte Themen
