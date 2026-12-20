---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Statistik"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Kurtosis


## Kurzdefinition

- Die Kurtosis der Renditen ist ein Eingang der Probabilistic Sharpe Ratio.
- Die Kurtosis ist das normierte vierte zentrale Moment K(x) = E[(X − µx) hoch 4 geteilt durch σx hoch 4]; das vierte zentrale Moment misst das Randverhalten von X.
- K(x) − 3 heißt Exzess-Kurtosis, weil K(x) für eine Normalverteilung gleich 3 ist; die Exzess-Kurtosis einer normalverteilten Zufallsvariablen ist damit null.
- Pearsons Kurtosis (Pearson, 1905) misst formal das Gewicht der Renditen in den Rändern der Verteilung relativ zur Standardabweichung und wird häufiger als Maß für Flachheit oder Spitzheit der Renditeverteilung gelesen.

## Kernaussagen

- Für gaußsche Renditen beträgt die Kurtosis 3.
- Die Probabilistic Sharpe Ratio sinkt, wenn die Kurtosis steigt und die Ränder dicker werden.
- In der abgebildeten Fläche ist die Kurtosis auf 3 gesetzt, die beobachtete Sharpe Ratio auf 1,5 und die Benchmark auf 1,0, während Schiefe und Stichprobenlänge variieren.
- Die Gauß-Verteilung erfasst Extremereignisse im Finanzmarkt nicht. Die Student-t-Verteilung erlaubt, Schiefe und Kurtosis der Renditen zu erfassen. Die Pareto-Verteilung verzichtet vollständig auf ein endliches zweites Moment.
- Jede Wahl jenseits der Gauß-Form hat ein Element von Willkür und beruht auf endlich vielen Beobachtungen. Occams Rasiermesser gebietet eine Gauß-Form, sofern nicht starke theoretische und empirische Gründe für eine andere Verteilung sprechen.
- Im zweiten Hypothesentest haben die simulierten Tagesrenditen dieselbe Kurtosis wie die beobachteten Futures-Renditen, zusammen mit Mittelwert, Standardabweichung und Schiefe, aber nicht dieselben Korrelationen.
- Beispiel 1.1 zeigt, dass jede zufällige Renditeverteilung mit hoher Kurtosis für Momentum-Strategien günstig sein kann.
- Das Scheitern, die Nullhypothese zu verwerfen, kann diese Einsicht anregen, auch wenn die Verwerfung selbst kein sehr befriedigender Schätzer statistischer Signifikanz ist.
- Je dicker die Ränder der Renditeverteilung oder je höher ihre Kurtosis, desto besser ist dieser Markt für Momentum-Strategien.
- Je häufiger Black-Swan-Ereignisse auftreten, desto wahrscheinlicher profitiert eine Momentum-Strategie; Momentum-Modelle gedeihen an Black Swans und an der positiven Kurtosis der Renditeverteilung.
- In Beispiel 1.1 erzeugt eine Renditereihe mit derselben Kurtosis wie die TU-Futures-Reihe, aber ohne serielle Autokorrelationen, in 12 Prozent der Zufallsziehungen dieselben Renditen wie die TU-Momentum-Strategie.
- Positive Exzess-Kurtosis heißt schwere Ränder: die Verteilung legt mehr Masse auf die Ränder ihres Trägers als eine Normalverteilung, und eine Stichprobe enthält tendenziell mehr Extremwerte. Eine solche Verteilung heißt leptokurtisch.
- Negative Exzess-Kurtosis heißt kurze Ränder, zum Beispiel bei einer Gleichverteilung auf einem endlichen Intervall. Eine solche Verteilung heißt platykurtisch.
- In R bezeichnet kurtosis die Exzess-Kurtosis. Für die täglichen einfachen IBM-Renditen ist sie hoch und zeigt schwere Ränder; der ausgewiesene Wert ist 9,916359.
- Tagesrenditen von Marktindizes und Einzelaktien haben tendenziell hohe Exzess-Kurtosis. Bei Monatsreihen haben die Renditen der Marktindizes höhere Exzess-Kurtosis als die Einzelaktien.
- Die empirische Dichte der monatlichen IBM-Renditen von 1926 bis 2008 hat um den Mittelwert einen höheren Gipfel und dickere Ränder als die Normaldichte mit Stichprobenmittel und Stichprobenstandardabweichung aus Tabelle 1.2; sie ist höher und schmaler, aber mit breiterem Träger.
- Die Normalannahme für einfache Renditen wird von vielen empirischen Asset-Renditen nicht gestützt, weil diese positive Exzess-Kurtosis haben. Auch die Lognormalannahme ist mit positiver Exzess-Kurtosis historischer Aktienrenditen nicht vereinbar.
- Nichtnormale stabile Verteilungen können die Exzess-Kurtosis historischer Aktienrenditen erfassen. Mischungen von Normalverteilungen haben endliche höhere Momente und können die Exzess-Kurtosis ebenfalls erfassen.
- Die meisten Reihen in Tabelle 1.3 haben positive Exzess-Kurtosis.
- In R ist kurtosis die Exzess-Kurtosis, für die täglichen prozentualen einfachen IBM-Renditen 9,91636. In S-Plus ist kurtosis die gewöhnliche Kurtosis ohne Abzug von 3, für dieselbe Reihe 12,92.
- Unter normalverteilten Innovationen ist die unbedingte Kurtosis eines ARCH(1)-Schocks gleich 3 mal (1 minus alpha 1 quadrat) durch (1 minus 3 alpha 1 quadrat) und damit größer als 3.
- Die Excess-Kurtosis ist positiv, die Ränder sind schwerer als bei der Normalverteilung; ein bedingt gaußscher ARCH(1)-Schock erzeugt Ausreißer leichter als gaußsches weißes Rauschen.
- Damit das vierte Moment endlich ist, muss alpha 1 quadrat im Intervall von 0 bis unter 1/3 liegen; das vierte Moment selbst ist 3 alpha 0 quadrat mal (1 plus alpha 1) durch [(1 minus alpha 1) mal (1 minus 3 alpha 1 quadrat)].
- Dieselbe Restriktion begrenzt in der Praxis die Fähigkeit gaußscher ARCH-Modelle, Excess-Kurtosis zu erfassen.
- Beim Intel-ARCH(1) liegt das Quadrat des geschätzten Koeffizienten 0,356 unter 1/3, deshalb existiert das unbedingte vierte Moment der monatlichen Logrendite.
- Schiefe, Kurtosis und QQ-Plot der standardisierten Residuen prüfen die angenommene Verteilung der Innovationen.
- Eine standardisierte Student-t oder eine verallgemeinerte Fehlerverteilung mit Parameter v kleiner als 2 wird verwendet, wenn die Ränder dicker sein sollen als bei der Normalverteilung; bei der verallgemeinerten Fehlerverteilung ist v gleich 2 genau der gaußsche Fall.
- Für ein GARCH(1,1) ist die Kurtosis, sofern 1 minus 2 alpha 1 quadrat minus (alpha 1 plus beta 1) quadrat größer als 0 ist, gleich 3 mal [1 minus (alpha 1 plus beta 1) quadrat] geteilt durch [1 minus (alpha 1 plus beta 1) quadrat minus 2 alpha 1 quadrat] und größer als 3.
- Die Randverteilung eines GARCH(1,1) ist damit schwerer als die Normalverteilung.
- Empirische Studien hochfrequenter Finanzreihen zeigen, dass die Ränder von GARCH-Modellen selbst mit standardisierten Student-t-Innovationen zu kurz bleiben; weitere Angaben zur Kurtosis stehen in Abschnitt 3.16.
- Die standardisierten Residuen des gaußschen Intel-ARCH(1) und des GARCH(1,1) verwerfen die Normalität: Jarque-Bera 137,919 beziehungsweise 165,574, beide mit p-Wert 0.
- Haben die täglichen Logrenditen hohe Exzess-Kurtosis und serielle Korrelationen, können die Stichprobenschätzer der Monatsvolatilität aus Tagesrenditen, Gleichungen (3.49) und (3.50), inkonsistent sein (Bai, Russell und Tiao, 2004).
- Die Unsicherheit einer Volatilitätsschätzung verlangt die Kurtosis des Volatilitätsmodells. Abgeleitet wird die Exzess-Kurtosis eines GARCH(1,1); dieselbe Idee gilt für andere GARCH-Modelle.
- Die Innovation erfüllt E(ε_t) = 0, Var(ε_t) = 1 und E(ε⁴_t) = K_ε + 3. K_ε ist die Exzess-Kurtosis von ε_t.
- Es gilt Var(a_t) = α₀ / [1 − (α₁ + β₁)] und E(a⁴_t) = (K_ε + 3) E(σ⁴_t), sofern das vierte Moment der bedingten Varianz existiert.
- Die Exzess-Kurtosis von a_t ist K_a = (K_ε + 3)[1 − (α₁ + β₁)²] / [1 − 2α₁² − (α₁ + β₁)² − K_ε α₁²] − 3, sofern sie existiert.
- Bei normalem ε_t ist K_ε = 0 und K^{(g)}_a = 6α₁² / [1 − 2α₁² − (α₁ + β₁)²]. Die Kurtosis existiert nur bei positivem Nenner. α₁ = 0 ergibt K^{(g)}_a = 0, also keine schweren Ränder.
- Für nichtnormales ε_t gilt K_a = [K_ε + K^{(g)}_a + (5/6) K_ε K^{(g)}_a] / [1 − (1/6) K_ε K^{(g)}_a]. Das Resultat stammt von George C. Tiao und gilt für alle GARCH-Modelle, sofern die Kurtosis existiert (Bai, Russell und Tiao, 2003).
- Ist α₁ = 0, gilt K_a = K_ε, und das Randverhalten von a_t gleicht dem des standardisierten Rauschens. Ist α₁ > 0, ist K^{(g)}_a > 0, und a_t hat schwere Ränder. α₁ ist damit entscheidend für die Ränder.
- Für ARCH(1) gilt K^{(g)}_a = 6α₁² / (1 − 3α₁²), sofern 1 > 3α₁², und K_a = (K_ε + 3)(1 − α₁²) / [1 − (K_ε + 3)α₁²] − 3.
- Für eine standardisierte Student-t mit v > 4 ist die Exzess-Kurtosis K_ε = 6/(v − 4), weil E(ε⁴_t) = 6/(v − 4) + 3. Deshalb wird eine t-Verteilung mit 5 Freiheitsgraden verwendet, wenn die Freiheitsgrade vorgegeben sind.
- Die Exzess-Kurtosis von a_t ist dann K_a = [6 + (v + 1) K^{(g)}_a] / [v − 4 − K^{(g)}_a], sofern 1 − 2α₁²(v − 1)/(v − 4) − (α₁ + β₁)² > 0.
- E(σ⁴_t) = α₀²(1 + α₁ + β₁) / {[1 − (α₁ + β₁)][1 − α₁²(K_ε + 2) − (α₁ + β₁)²]}, sofern 1 > α₁ + β₁ ≥ 0 und 1 − α₁²(K_ε + 2) − (α₁ + β₁)² > 0.
- Die Exzess-Kurtosis der täglichen Logpreis-Range von Apple vom 4. Januar 1999 bis 20. November 2007 beträgt 2,13, bei einer Schiefe von 1,3.
- Die Exzess-Kurtosis der täglichen IBM-Logrenditen 1998 beträgt 2,396 bei einem asymptotischen Standardfehler von 0,306 und gibt zusammen mit der Schiefe Anlass, die Normalannahme zu bezweifeln.
- Die vom Kou-Sprungdiffusionsmodell implizierten Renditen sind leptokurtisch und bezüglich null asymmetrisch.
- Die aus Gleichung (6.31) abgeleitete Verteilung hat bei Mittel 0 und Varianz 2,0572×10^−4 einen höheren Gipfel und dickere Ränder als die Normalverteilung mit denselben beiden Momenten.
- In endlichen Stichproben ist eine doppelte Exponentialverteilung schwer von einer Student-t-Verteilung zu unterscheiden; analytisch ist sie handlicher und kann um den Mittelwert eine höhere Wahrscheinlichkeitskonzentration erzeugen.
- Histogramme beobachteter Asset-Renditen haben tendenziell einen höheren Gipfel als die Normaldichte.
- Die doppelte Exponentialverteilung und die Normalverteilung mit Mittel 0 und Varianz 0,0008 unterscheiden sich sichtbar im höheren Gipfel der doppelten Exponentialdichte.
- Wertpapierrenditen haben häufig schwere Ränder, sodass die Normalannahme von RiskMetrics den VaR oft unterschätzt.
- Die Fréchet-Familie der Extremwertverteilung, ξ > 0, umfasst stabile Verteilungen und die Student-t und entspricht einem potenzartigen rechten Schwanz; die Gumbel-Familie, ξ = 0, umfasst dünnschwänzige Verteilungen wie Normal und Lognormal.
- Der Text liest aus den Hill-Plots, dass der Formparameter für die negativen IBM-Extreme größer wirkt und der linke Schwanz der Tageslogrendite schwerer sein kann.
- Die endliche Stichprobenverteilung der Kreuzkorrelationen von Assetrenditen ist unter anderem wegen hoher Kurtosis kompliziert, neben der bedingten Heteroskedastizität.
- Empirisch können die multivariaten gaußschen Innovationen der vorigen Volatilitätsmodelle die Kurtosis der Asset-Renditen verfehlen. Eine multivariate Student-t-Verteilung kann dann für die Volatilitätsmodellierung nützlich sein.
- In der einfachen multivariaten Student-t mit v Freiheitsgraden, Mittel null und Einheitsmatrix ist die Varianz jeder Komponente v geteilt durch (v minus 2). Die standardisierte Version ist εt gleich der Wurzel aus (v minus 2) geteilt durch v, mal x.
- Die empirische Verteilung der Jahresrenditen von Aktien ist gegenüber der Normalverteilung fat-tailed: die Wahrscheinlichkeit sehr hoher und sehr niedriger Renditen ist größer als unter der Glockenkurve.
- Bei einem Mittel von 12,5 Prozent und einer typischen Standardabweichung der Jahresrendite von etwa 30 Prozent lägen unter einer Normalverteilung 95 Prozent der Renditen zwischen minus 47,5 und plus 72,5 Prozent. Die besten 2,5 Prozent der 1.000 größten US-Firmen 2007 lagen erheblich darüber, die meisten der schlechtesten 2,5 Prozent unter minus 47,5 Prozent.
- 2002 rentierten alle Titel im schlechtesten 2,5 Prozent schlechter als minus 69 Prozent, 2001 schlechter als minus 66 Prozent, im Jahr des Platzens der Blase 2000 schlechter als minus 74 Prozent.
- 1998, bei einer Durchschnittsrendite von 24,2 Prozent, rentierten die untersten 2,5 Prozent alle schlechter als minus 55 Prozent.
- Auch das S&P-500-Portfolio 1926 bis 1998 zeigt häufigere extreme Renditen als die Normalverteilung mit Mittel 12,5 und Standardabweichung 20 Prozent.
- Das CAPM, das auf der Normalverteilung aufsetzt, untergewichtet diese Extremwahrscheinlichkeit. Die Standardabweichung erfasst das Risiko damit nicht vollständig.
- Die Kurtosis misst die Form der Ränder der Renditeverteilung. Dickere Ränder bedeuten höhere Kurtosis und in der Anlage die Neigung des Preises, vom aktuellen Niveau nach oben oder unten zu springen.
- Eine Normalverteilung hat in dieser Darstellung keine Schiefe und eine Kurtosis von null. Dann genügen erwartete Rendite und Varianz oder Standardabweichung.
- Anleger bevorzugen Verteilungen mit geringerer Sprungwahrscheinlichkeit, also niedrigerer Kurtosis, und wägen höhere erwartete Rendite und positivere Schiefe gegen höhere Varianz und höhere Kurtosis ab.
- Aktienrenditen haben dicke Ränder und neigen zu sehr großen positiven Werten, weil die Rendite nicht unter minus 100 Prozent fallen kann. Die Verteilung hat deshalb höhere Kurtosis und positive Schiefe.
- Kritiker des Mean-Variance-Ansatzes wollen nicht die gesamte Kurtosis der Anlage, sondern nur den marktbezogenen, nicht diversifizierbaren Teil, die Co-Kurtosis.
- Die Kurtosis beschreibt, wie stark die Mitte einer Verteilung ungewöhnlich hoch oder flach ist. Ein hoher Gipfel heißt leptokurtisch, ein flacher platykurtisch, die Normalform mesokurtisch. In der üblichen Darstellung wird von der mathematischen Kurtosis 3 abgezogen, sodass eine Normalverteilung den Wert 0 hat.
- Positive Kurtosis sieht zunächst wie eine kleine Standardabweichung aus, weil beide einen hohen Gipfel haben. Eine kleine Standardabweichung hat kurze Ränder, positive Kurtosis verlängerte. Man kann sie als Normalverteilung lesen, deren Mittelteil beidseits des Gipfels nach innen gedrückt wird, sodass Gipfel und Ränder nach außen wandern.
- Fast alle börsengehandelten Basiswerte zeigen diese positive Kurtosis, von Händlern Fat Tails genannt: mehr Tage mit kleinen Moves, mehr Tage mit großen Moves und weniger Tage mit mittleren Moves, als eine Normalverteilung vorhersagt.
- Der S&P 500 von Januar 2003 bis Dezember 2012, 2.535 Tage, hat die Kurtosis +10,4150. Das ist ungewöhnlich groß. Die Standardabweichung ist 1,31 Prozent, der größte Anstieg 11,58 Prozent am 13. Oktober 2008, der größte Rückgang 9,03 Prozent am 15. Oktober 2008.
- Der Anstieg von 11,58 Prozent ist ein 8,84-Standardabweichungs-Ereignis mit einer Wahrscheinlichkeit von etwa 1 zu 2.000.000.000.000.000.000. Der Rückgang von 9,03 Prozent ist im Fließtext ein 6,75-Standardabweichungs-Ereignis mit etwa 1 zu 350.000.000.000; die Tabelle nennt 6,89 Standardabweichungen und 1 zu 358.000.000.000. Unter einer Normalverteilung träten beide praktisch nie ein. Taleb nennt solche Fälle Black Swans.
- Rohöl, 2.514 Tage: Kurtosis +2,6550, Standardabweichung 2,25 Prozent. Größter Anstieg 14,27 Prozent am 31. Juli 2008, 6,34 Standardabweichungen, 1 zu 8.700.000.000. Größter Rückgang 10,80 Prozent am 7. Januar 2009, 4,80 Standardabweichungen, 1 zu 1.260.000.
- Euro gegen Dollar, 2.609 Tage: Kurtosis +1,4113, Standardabweichung 0,651 Prozent. Anstieg 3,52 Prozent am 18. März 2009, 5,41 Standardabweichungen, 1 zu 31.700.000. Rückgang 2,40 Prozent am 24. Oktober 2008, 3,69 Standardabweichungen, 1 zu 8.900.
- Bund, 2.551 Tage: Kurtosis +1,4388, Standardabweichung 0,364 Prozent. Anstieg 1,98 Prozent am 1. November 2011, 5,40 Standardabweichungen, 1 zu 30.000.000. Rückgang 1,50 Prozent am 2. September 2003, 4,10 Standardabweichungen, 1 zu 48.000.
- Am Volatility Skew ist die Kurtosis die Krümmung: wie stark die implizite Volatilität beider Flügel gegenüber der am Geld liegenden impliziten Volatilität aufgebläht ist. Fette Ränder erhöhen die Nachfrage nach aus dem Geld liegenden Optionen. Mit steigender positiver Kurtosis wird der Skew gekrümmter; Kurtosis null ist eine Gerade. Negative Kurtosis-Skews lässt der Text weg, weil fast alle börsengehandelten Märkte positive Kurtosis zeigen.
- Im Skew-Polynom y gleich a plus b mal x plus c mal x² steht c für die Kurtosis des Volatilitätsskews. Heben oder Senken von c erhöht oder senkt die Kurtosis.
- An börsengehandelten Märkten ist c fast immer positiv, weil die Wahrscheinlichkeitsverteilungen dieser Märkte stets etwas Fat-Tail-Charakter haben.
- Nimmt die Kurtosis zu, wird der Volatilitätsskew stärker gekrümmt, und die implizite Volatilität sowohl der niedrigeren als auch der höheren Ausübungspreise steigt. Kurtosis null bedeutet, dass der Skew eine Gerade ist.
- In den meisten Skew-Modellen ist der am Geld liegende Ausübungspreis der Drehpunkt. Eine genau am Geld liegende Option hat Kurtosis-Sensitivität null. Steigt der Kurtosis-Input, hat jede nicht genau am Geld liegende Option eine positive Kurtosis-Sensitivität.
- Ein Standardmaß wie die Differenz der 25-Delta-Impliziten gibt es für die Kurtosis nicht. In vielen Modellen haben Puts mit Delta ungefähr minus 5 und Calls mit Delta plus 5 die größte Sensitivität gegenüber einer Kurtosis-Änderung.
- Steigt der Optionswert um 0,08, wenn c um eine Einheit steigt, ist die Kurtosis-Sensitivität 0,08. Die Einheit hängt davon ab, wie das Skew-Modell gebaut ist; c lässt sich wie b über einen Multiplikator in einfachen Einheiten ausdrücken.
- Händler meinen mit Kurtosis typischerweise die Sensitivität der Option oder der Gesamtposition auf eine Einheitsänderung des Kurtosis-Inputs.
- Wird eine steigende Kurtosis erwartet, steigen die Preise an beiden Enden der Ausübungspreise, und der Händler kauft Strangles aus aus dem Geld liegenden Calls und Puts. Wird eine fallende Kurtosis erwartet, verkauft er solche Strangles.
- Gekaufte oder verkaufte Kurtosis über Strangles hat ein ausgeprägtes positives oder negatives Vega. Selbst bei richtiger Kurtosis-Einschätzung kann eine Änderung der gesamten impliziten Volatilität die Position belasten.
- Wer nur die Kurtosis handeln will, neutralisiert das Vega, ohne die Kurtosis der Position zu ändern, durch eine gegenläufige Vega-Position in am Geld liegenden Straddles. Am Geld liegende Optionen sind bezüglich der Kurtosis neutral. Sind die gewählten Strangles und Straddles delta-neutral, ist die Gesamtposition ebenfalls delta-neutral.
- Hat der Strangle genau das halbe Vega des Straddles, besteht die vega-neutrale Position aus zwei Strangles je Straddle. Im Verhältnis 2 zu 1 heißt sie manchmal Dragonfly.
- Scheint die Kurtosis zweier Verfallmonate relativ fehlbewertet, kann der Händler Juni-Strangles kaufen und März-Strangles verkaufen und Strangles mit ungefähr gleichem Vega wählen, damit die Strategie nur auf Kurtosis-Änderungen reagiert. Wirkt die implizite Volatilität im Juni zugleich niedrig gegen März, sind die Juni-Optionen relativ zu März sowohl in der Volatilität als auch in der Kurtosis billig.
- Die Kurtosis wird aus den Momenten als m4/m2² gebildet. Wird sie so normiert, dass eine Normalverteilung die Kurtosis 0 hat, wird 3 abgezogen.
- Ein flacher Gipfel heißt platykurtic, ein hoher Gipfel leptokurtic.
- Bacon nennt die Kurtosis 3 einer Normalverteilung mesokurtisch, eine Kurtosis über 3 eine spitze Verteilung mit dicken Rändern und platykurtisch, eine Kurtosis unter 3 eine weniger spitze Verteilung mit dünnen Rändern und leptokurtisch.
- Die Exzess-Kurtosis, auch Fishers Kurtosis, ist Pearsons Kurtosis minus 3. Die Begriffe Kurtosis und Exzess-Kurtosis werden oft verwechselt.
- Die Varianz ist das zweite Moment um den Mittelwert, die Schiefe das dritte und die Kurtosis das vierte.
- Aktienmärkte haben tendenziell dicke Ränder. Fallende Märkte veranlassen Manager zum Verkauf, steigende zum Kauf; extreme Ereignisse sind wahrscheinlicher, als die Normalverteilung nahelegt. Tracking Error und VaR unter Normalannahmen können das Risiko deshalb unterschätzen.
- Anleger suchen tendenziell positive Schiefe und niedrigere Kurtosis, also dünnere Ränder. Ob höhere oder niedrigere Kurtosis vorzuziehen ist, hängt von der gewünschten Art der Renditereihe ab.
- Die Adjusted Sharpe Ratio von Pézier und White (2006) bestraft Exzess-Kurtosis über den Term ((K minus 3) geteilt durch 24) mal SR zum Quadrat.
- Der modifizierte VaR nach Favre und Galeano (2002) passt den VaR per Cornish-Fisher-Entwicklung an Kurtosis und Schiefe an und arbeitet schlechter bei extremerer Schiefe und Exzess-Kurtosis.
- Die Kurtosis gehört zum vierten Moment um den Mittelwert. Sie misst die Spitzheit einer Verteilung und das Verhalten der Ränder.
- Eine normale, glockenförmige Verteilung heißt mesokurtisch, eine flachere platykurtisch und eine steilere leptokurtisch.
- Größere KU bedeuten eine spitzere Verteilung. Für eine mesokurtische Verteilung ist KU = +3, niedrigere Werte sind platykurtisch, höhere leptokurtisch.
- Über die Wünschbarkeit der Kurtosis gibt es keine allgemeine Einigkeit, außer dass stark platykurtische Verteilungen unendliche Momente haben können und die Finanzanalyse erschweren.
- Die Normalverteilung ist vollkommen symmetrisch und mesokurtisch.
- Ein stilisiertes Faktum ist, dass die Verteilung finanzieller Risikofaktorrenditen leptokurtisch und schwerer schwänzig ist als die Gauß-Verteilung. Belege dafür liefert die spätere Untersuchung täglicher, wöchentlicher, monatlicher und vierteljährlicher Aktienrenditen.
- Unter dieser Leptokurtosis unterschätzt eine Gauß-Annahme für die Risikofaktoren den Rand der Verlustverteilung und die darauf gestützten Maße VaR und Expected Shortfall, auch in der bedingten Varianz-Kovarianz-Methode.
- Tägliche Finanzrenditen haben eine deutlich höhere Kurtosis, als mit der Normalverteilung vereinbar ist; leptokurtisch heißt hier schmaler in der Mitte und mit längeren, schwereren Rändern als die Normalverteilung.
- Der Jarque-Bera-Test auf Basis der empirischen Schiefe und Kurtosis verwirft die Normalhypothese für diese Renditen klar.
- Beim Übergang von Tages- zu Wochen-, Monats-, Quartals- und Jahresrenditen werden die Reihen weniger leptokurtisch; wegen der Summenstruktur der h-Perioden-Logrendite wirkt ein zentraler Grenzwertsatz, der auch für viele stationäre Reihen einschließlich GARCH gilt.
- Tägliche Logrenditen deuten oft auf Modelle mit unendlichem viertem Moment; deshalb werden Tests auf striktes weißes Rauschen hier auf die Beträge statt auf die Quadrate gestützt, denn die quadrierte Reihe ist nur bei endlichem viertem Moment striktes weißes Rauschen.
- Ob die üblichen gaußschen Konfidenzbänder der Stichprobenautokorrelation bei einem GARCH gelten, hängt von der Schwere des Randes der stationären Verteilung ab.
- Selbst bei gaußschen Innovationen ist die stationäre Verteilung eines ARCH(1) nicht gaußsch, sondern leptokurtisch mit langsamer abfallenden Rändern.
- Die Kurtosis des stationären ARCH(1) ist κX = κZ mal (1 − α1²) geteilt durch (1 − α1² κZ), wobei κZ die Kurtosis der Innovationen ist. Für κZ > 1 liegt sie über der Kurtosis der Innovationen; für gaußsche oder t-Innovationen ist κX > 3.
- Ein endliches viertes Moment des ARCH(1) verlangt endliches E(Z hoch 4) und α1 < 1/√3 bei gaußschen Innovationen sowie α1 < 1/√6 bei t-Innovationen mit sechs Freiheitsgraden; bei t-Innovationen mit vier Freiheitsgraden ist das vierte Moment nicht definiert.
- Das vierte Moment des ARCH(1) ist, sofern es existiert, α0² E(Z hoch 4) (1 − α1²) geteilt durch (1 − α1)² (1 − α1² E(Z hoch 4)).
- Ein endliches viertes Moment des kovarianzstationären GARCH(1, 1) gilt genau dann, wenn E((α1 Z²t + β)²) < 1, gleichwertig (α1 + β)² < 1 − (κZ − 1) α1².
- Die Kurtosis des GARCH(1, 1) ist κX = κZ mal (1 − (α1 + β)²) geteilt durch (1 − (α1 + β)² − (κZ − 1) α1²). Sie ist größer als κZ, sobald κZ > 1, also auch bei gaußschen und skalierten t-Innovationen.
- Die asymptotische Normalität der Quasi-Maximum-Likelihood-Schätzer eines GARCH verlangt ein endliches viertes Moment der wahren Innovationenverteilung.
- Das simulierte ARCH(1) mit α0 = α1 = 0,5 und gaußschen Innovationen hat Kurtosis 9; das simulierte GARCH(1, 1) mit α0 = 0,5, α1 = 0,1 und β = 0,85 hat Kurtosis 3,77.
- Für die Microsoft-Logrenditen 1997 bis 2000 ist die geschätzte Freiheitsgradzahl der skalierten t-Innovationen im Hebel-GARCH 6,30 bei Standardfehler 1,07.
- Finanzdaten sind typischerweise nicht normal: sie zeigen Asymmetrie und deutlich mehr Beobachtungen mehrere Standardabweichungen vom Mittel, die sogenannten schweren Ränder.
- Diese Ränder sind schwer nur im Vergleich zur Normalverteilung, nicht im Vergleich zu dem, was in Finanzdaten typisch ist.
- Schwanzwahrscheinlichkeiten aus der Normalverteilung sind eine häufige Ursache von Fehlrechnung und gewöhnlich einer Unterschätzung des Risikos.
- Die meisten Fehler dieser Art lassen sich vermeiden, indem die empirische Verteilung, also die Daten selbst, benutzt wird statt angenommener mathematischer Formen.
- Es ist einfach, die Passung einer Normalkurve an einen Datensatz zu prüfen und die Genauigkeit der Wahrscheinlichkeitsrechnung für Intervalle im Schwanz oder in der Mitte zu beurteilen. Kapitel 5 zeigt das an der Reversion von Preisreihen.
- Viele setzen bei Standardabweichungen eine Normalverteilung voraus, oft ohne es zu merken, und lesen Mittel plus oder minus eine Standardabweichung als Zwei-Drittel-Wahrscheinlichkeit und plus oder minus zwei Standardabweichungen als 95 Prozent.
- Für die üblicherweise angenommene Normalverteilung sind Mittel und Standardabweichung die definierenden Kennzahlen und deshalb wesentlich.
- Perzentile der Spread-Verteilung, etwa das zwanzigste und das achtzigste, sind ähnlich robust wie ein Verfahren, das Extreme heruntergewichtet, werden aber selten benutzt. Größere Bedeutung haben sie, wo Modelle anspruchsvoller sind und die Asymmetrie der Verteilung merkantile Folgen hat.
- Finanzzeitreihen zeigen häufig nichtnormale Verteilungen, und Renditen sind oft durch Leptokurtosis gekennzeichnet, neben nichtkonstanter Varianz und serieller Abhängigkeit.
- Die Bedingungen des 75-Prozent-Satzes lassen sich so lockern, dass nichtnormale Verteilungen, nichtkonstante Varianz und serielle Abhängigkeit zugleich zugelassen sind.
- Sind die varianzbedingten Verteilungen normal mit konstantem Mittel und die Varianzen invers-gamma verteilt, ist die Randverteilung der Spreads eine Student-t, also leptokurtisch, und die 75-Prozent-Regel bleibt gültig.
- Gegenüber der Normalverteilung ist die Dichte der Student-t mit 5 Freiheitsgraden in der Mitte eingeschnürt und in den Schwänzen gestreckt. Die schwereren Ränder legen mehr Masse weit vom Zentrum.
- Diese schwereren Ränder heben auf der Einheitsskala die erwartete offenbarte Reversion auf 0,95, über die 0,8 der Standardnormalen. Bei gleicher Varianz 1, Skala 3/5, liegt sie bei 0,74 und damit darunter.
- Die Cauchy-Verteilung, die t-Verteilung mit einem Freiheitsgrad, hat keine definierten Momente. Damit ist auch ein Erwartungswert der Reversion nicht definiert.
- Marktrenditen sind nicht normalverteilt, und extreme Ereignisse sind häufiger, als ein Münzwurf erwarten ließe.
- Das gilt über alle Zeitebenen.
- Die Verteilung ist leptokurtisch: um den Median deutlich stärker gegipfelt als eine Normalverteilung.
- Diese Gipfelung bedeutet, dass Bewegungen häufiger zum Mittel zurückkehren, als der Zufall einer Normalverteilung erwarten ließe.
- Gerade wenn ein Markt zu trenden scheint, kehrt er um und schließt kaum verändert.
- Dieselbe Verteilung erzeugt also zugleich mehr Extreme und häufigere Rückkehr zum Mittel als eine Normalverteilung.
- Die Simulationen berechnen Schiefe und Exzess-Kurtosis des Endvermögens. Schiefe und Kurtosis zeigen, dass das Endvermögen nicht normalverteilt ist. Das geometrische Wachstum legt eine Lognormalverteilung nahe.
- Im Ziemba-Hausch-Lauf mit 700 Punkten und 2000 Szenarien beträgt die berichtete Kurtosis 1299 bei vollem Kelly, 155 bei 3/4-Kelly, 278 bei halbem Kelly, 9 bei 1/4-Kelly und 2 bei 1/8-Kelly.
- Bei T = 40 und 3000 Szenarien steigt die Kurtosis mit dem Anteil: 0,47 bei 0,25-Kelly, 2,17 bei halbem Kelly, 6,66 bei vollem Kelly, 27,94 bei 1,25-Kelly, 38,22 bei 1,5-Kelly und 85,30 bei 1,75-Kelly.
- In Bicksler-Thorp Fall I steigt die Kurtosis von 6,00 bei 0,14-Kelly über 31,54, 83,19, 150,51 und 223,70 auf 301,38 bei 0,84-Kelly.
- In Fall II steigt die Kurtosis von 4,90 bei 0,26-Kelly über 51,85, 305,66, 950,96 und 1755,18 auf 2303,38 bei 1,57-Kelly. Jenseits des vollen Kelly werden die Ränder extrem schwer.
- Aktienrenditen sind häufig schief und leptokurtotisch; die schiefen Renditen von Derivaten wie Aktienoptionen sind von vornherein nicht normalverteilt.
- In der Kumulantenentwicklung der Decay Rate senken Kumulanten gerader Ordnung, also auch die vierte, die Rate, weil θmax(p) negativ ist.
- Bei normalverteilten Logrenditen sind alle Kumulanten ab der dritten Ordnung null, sodass Kurtosis die Decay Rate dann nicht beeinflusst.
- Das Kriterium ist gegen sämtliche Momente gerader Ordnung eingestellt und bevorzugt sämtliche Momente ungerader Ordnung.
- Die Annahmen des Satzes von Gartner-Ellis schließen stabile Lévy-Prozesse mit charakteristischem Exponenten kleiner als 2 und unendlicher Varianz aus.
- Höhere Momente werden in der Herleitung ignoriert. Das entspricht normalen Renditen. Die implizite Kurtosis zu quantifizieren ist ein Weg, die daraus falsche Bepreisung zu korrigieren.
- Die täglichen logarithmischen Renditen des S&P 500 von 1950 bis 2011 haben eine Exzess-Kurtosis von 21,3.
- In dieser Stichprobe gab es 24 Tage mit Renditen unter minus 5 Prozent und 17 Tage mit Renditen über 5 Prozent.
- Der schlechteste Tag, der 19. Oktober 1987, hatte eine Rendite von minus 20,47 Prozent; bei Normalverteilung mit 20 Prozent Volatilität liegt die Wahrscheinlichkeit eines solchen Rückgangs bei etwa 10 hoch minus 88.
- Fette Ränder sind kein neuer Befund; Mills stellte sie mindestens schon 1927 fest, und die relative Häufigkeit großer Bewegungen ist ein allgemeines Merkmal der Märkte in allen Perioden.
- Der größte Teil der Kurtosis von Aktien steckt in den Overnight-Renditen.
- Viele der preiswirksamsten Ereignisse werden bei geschlossenem Markt veröffentlicht, vor allem Gewinnmeldungen nach dem Schluss oder vor der Eröffnung; wird der Handel ausgesetzt, öffnet die Aktie oft erst am nächsten Tag wieder.
- Fette Ränder und Asymmetrie spiegeln sich in der Struktur der impliziten Volatilitätsfläche; das wird in Kapitel 5 behandelt.
- In der Näherung von Bakshi und Madan (2006) geht die Exzess-Kurtosis als (Kurtosis − 3) in die prozentuale Varianzspanne ein: (σ²_rn − σ²) / σ² ≈ −γ σ × Schiefe + (γ² / 2) σ² × (Kurtosis − 3).
- Positive Volatilitätsspannen werden erwartet, wenn die Händler risikoavers sind und die physische Verteilung negativ schief und fettsschwänzig ist.
- Am 3. August 2012 betrug die geschätzte Kurtosis von SPY 3,6 und die von EEM 3,5.
- Schätzungen der Kurtosis sind vernünftig verrauscht und reichen zusammen mit der Schiefe nicht für subtile Entscheidungen, welcher Index reicher ist.
- Die fetten Ränder der Renditen müssen nicht von GARCH-Effekten stammen; normale Innovationen im GARCH-Modell beheben das Problem dann nicht vollständig.
- Das Volatilitätsniveau kann mit den höheren Momenten der Verteilung korreliert sein und im Spread-Modell die Risikoaversion überwiegen.
- Verteilungen mit Kurtosis über 3 heißen leptokurtisch. Dazu gehören praktisch alle Verteilungen, die in der Finanzwelt vorkommen. Verteilungen mit Kurtosis unter 3 heißen platykurtisch.
- Manche Autoren definieren Kurtosis bereits als die Exzess-Kurtosis, also Kurtosis minus 3. Die Excel-Funktion KURT berechnet tatsächlich die Exzess-Kurtosis.
- Die Varianz der aus einer Stichprobe der Größe N geschätzten Kurtosis ist ungefähr 24/N. Gleichung 5.13.
- Jarrow und Rudd (1982) stören die logarithmische Normalverteilung der Preise und entwickeln die neue Preisverteilung in Lognormalverteilungen. Die höheren Momente der Preisverteilung sind über die Laufzeiten nicht konstant, selbst wenn sich die wahre Verteilung gar nicht ändert. Das ist ein mathematisches Artefakt.
- Corrado und Su (1996) entwickeln die Renditeverteilung, technisch eine Gram-Charlier-Entwicklung. Die Parameter sind zeitlich invariant, außer die Verteilung ändert ihre Form wirklich. Der europäische Call ist C = C_BSM + µ_3 Q_3 + (µ_4 − 3) Q_4. Gleichung 5.14. µ_4 ist die Kurtosis, C_BSM der gewöhnliche BSM-Callwert.
- d_1 = [ln(S/X) + (r + σ²/2) T] / (σ mal Wurzel aus T), d_2 = d_1 − σ mal Wurzel aus T. N ist die Verteilungsfunktion und n die Dichte der Standardnormalverteilung. Der Put folgt aus der Put-Call-Parität P = C − S + X exp(−r T).
- Die Parameter werden zunächst als rein implizit behandelt. Sie haben nur im Optionsmarkt Bedeutung und keinen direkten Bezug zur Renditeverteilung des Basiswerts. Aus allen Optionen eines Verfalls folgen eine implizite Volatilität, eine implizite Schiefe und eine implizite Kurtosis, statt einer impliziten Volatilität je Strike nur noch drei Parameter.
- Beim Test des langen Straddles vor Gewinnmeldungen, 73 Aktien, erstes Quartal 2005 bis drittes Quartal 2010, hat die Ergebnisverteilung eine Exzess-Kurtosis von 76,6. Beim kurzen Straddle über die Meldung beträgt die Exzess-Kurtosis 12,2.
- Im europäischen Call von Corrado und Su steht die Kurtosis als (µ_4 − 3) Q_4 neben dem BSM-Wert und dem Schiefeterm µ_3 Q_3. Aus allen Optionen eines Verfalls folgt eine gemeinsame implizite Kurtosis.
- Für GameStop, Oktober 2007, am 5. September 2007, am Geld 49,67, minimiert die quadrierte Preisdifferenz bei σ = 0,508, µ_3 = −0,701 und µ_4 = 4,42.
- Implizite Kurtosis lässt sich analog zur impliziten Volatilität führen: normale Spannen, Termstruktur der Kurtosis, Vergleich mit dem realisierten vierten Moment und ein Kurtosis-Kegel.
- Händler denken Kurtosis als Ursache der Konvexität der impliziten Kurve. Hält man die Volatilität fest und setzt die Schiefe auf null, mit σ = 0,50 und µ_4 = 10, ist die Kurve der äquivalenten BSM-Impliziten nicht symmetrisch um die am Geld liegende Volatilität, und das Minimum liegt unter dem am Geld liegenden Strike. Abbildung 5.15.
- Schiefe und Kurtosis sind in ihren Wirkungen verflochten. Eine Formänderung der Kurve lässt sich nicht direkt nur einem der beiden Momente zuschreiben. Abbildung 5.16 zeigt den Bereich, in dem die Gram-Charlier-Entwicklung eine Dichte ist.
- Bei Kurtosis 0, Schiefe −0,7, Basis 50, 50 Tagen, Zins 5 Prozent und Volatilität 50 Prozent wird der Preis des 65-Calls −0,21. Negative Preise entstehen also auch außerhalb offensichtlich unplausibler Lagen. Nur relativ milde Abweichungen von der Normalverteilung sind in der Gram-Charlier-Entwicklung zulässig.
- Die Volatilität in der Corrado-Su-Formel ist nicht die am Geld liegende implizite Volatilität.
- Das Modell stellt die implizite Kurtosis auf denselben Fuß wie die implizite Volatilität. Es gilt direkt nur für europäische Optionen.
- Im Handelsbeispiel mit logistischer statt normaler Verteilung beträgt die Exzess-Kurtosis 9. Gegenüber dem normalen Ornstein-Uhlenbeck-Fall fallen die Ergebnisse deutlich schlechter aus.
- Fat-tailed Verteilungen haben dünne Mitten. Neben dem größeren Anteil großer Bewegungen sind also auch mehr kleine Bewegungen zu erwarten.
- Das legt nahe, beim Einstieg aggressiver auf kleine Bewegungen zu handeln und schneller auszusteigen, wenn der Trade gegen einen läuft. Numerische Versuche stützen das.
- Für die optimale Positionierung bei diesen fat-tailed mean-reverting Prozessen gibt es nach Sinclair keine veröffentlichten Arbeiten; Intuition kommt aus Simulationen.
- Der Optionsverkauf erzeugt Renditen mit deutlich negativer Schiefe und Exzess-Kurtosis.
- Das Blatt Corrado-Su Skew Curve extrahiert mit kleinsten Quadraten und Solver aus den quotierten Call-Preisen die Kurtosis, die zusammen mit der impliziten Volatilität und der Schiefe zum Corrado-Su-Modell passt.
- In den Fat-tailed-Tabs ist das Rauschen t-verteilt, und das führt Exzess-Kurtosis ein.
- Die Gewinn- und Verlustkurve im Tab „fat-tailed noise exact“ zeigt, dass das Skalierungsgesetz aus Gleichung 6.28 für diese Situation zu aggressiv ist.
- Durch Anpassen der Zelle Z3 im Tab „fat-tailed noise simple“ lassen sich einfache Regeln finden, die profitabel sind.

## Funktionsweise

- Die Stichprobenkurtosis ist 1/((T − 1) σ̂x hoch 4) mal der Summe der vierten Potenzen der Abweichungen vom Stichprobenmittel.
- Unter Normalität ist die Stichproben-Exzess-Kurtosis asymptotisch normal mit Mittelwert null und Varianz 24/T.
- Bei einer Skalenmischung ist die Logrendite bedingt normal mit Mittel µ und Varianz σ², wobei σ² selbst zufällig ist und einer positiven Verteilung folgt, zum Beispiel σ hoch −2 einer Gammaverteilung.
- Ein Beispiel einer endlichen Mischung ist rt = (1 − X) N(µ, σ1²) + X N(µ, σ2²), wobei X Bernoulli mit P(X = 1) = α und 0 < α < 1 ist, σ1² klein und σ2² vergleichsweise groß.
- Mit α = 0,05 folgen 95 Prozent der Renditen N(µ, σ1²) und 5 Prozent N(µ, σ2²). Das große σ2² legt mehr Masse auf die Ränder, der kleine Anteil aus der zweiten Komponente lässt die Mehrheit der Renditen einer einfachen Normalverteilung folgen.
- Stichprobenmomente, aus denen die Kurtosis berechnet wird, lassen sich durch Teilen durch n − 1 statt durch n bilden.
- Die Formel ist K gleich (1 geteilt durch n) mal der Summe von ((ri minus r quer) geteilt durch σ) hoch 4.
- Die Stichproben-Kurtosis multipliziert die mittlere vierte Potenz der standardisierten Abweichungen mit n mal (n plus 1) geteilt durch ((n minus 1) mal (n minus 2) mal (n minus 3)).
- Die Excel-Funktion mit der Bezeichnung Kurtosis ist tatsächlich die Stichproben-Exzess-Kurtosis.
- Die Anpassung verändert die Zellen C5 bis C7 so, dass die Summe der Quadrate der Differenzen zwischen den Marktpreisen der Calls und den Corrado-Su-Preisen in Zelle J2 minimal wird.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Der Test H0: K(r) − 3 = 0 gegen Ha: K(r) − 3 ≠ 0 verwendet t = (Stichprobenkurtosis − 3) / Wurzel(24/T) und verwirft H0 genau dann, wenn der p-Wert kleiner als das Signifikanzniveau α ist.
- Jarque und Bera (1987) kombinieren Schiefe und Exzess-Kurtosis zu JB = Schiefequadrat / (6/T) + (Kurtosis − 3) zum Quadrat / (24/T), asymptotisch chi-quadrat mit 2 Freiheitsgraden.
- Die Stichprobenkurtosis k ist das mittlere vierte Potenzabweichungsmoment, geteilt durch das Quadrat des mittleren zweiten. Sie schätzt κ = E(Z − μ)⁴/σ⁴. Werte weit weg von 3 können im Jarque-Bera-Test zur Ablehnung der Normalität führen.
- Mardias multivariate Kurtosis kd ist das Mittel der vierten Potenzen der Mahalanobis-Abstände Di. Unter multivariater Normalität ist (kd − d(d + 2)) geteilt durch die Wurzel aus 8d(d + 2)/n asymptotisch standardnormal. Der Test ist einseitig, große Werte sprechen gegen das Modell.

## Risiken und Grenzen

- Die Parameter der Mischung, etwa α im endlichen Fall, sind schwer zu schätzen.
- Nichtnormale stabile Verteilungen haben keine endliche Varianz, im Konflikt mit den meisten Finanztheorien, und ihre statistische Modellierung ist schwierig.
- Risiko in gehebelten Portfolios hat viele Facetten, darunter Kurtosis als fette Ränder, Illiquidität, Gegenpartei- und Ansteckungsrisiko.
- Negative Schiefe, also negative Renditen von größerem Betrag als positive, kann in Verbindung mit Hebel besonders schädlich sein.
- Die Lognormalverteilung der Preise im Black-Scholes-Modell kann die Wahrscheinlichkeit riskanter Ereignisse um den Faktor 10 unterschätzen.
- Mandelbrot zeigte eine Verteilung mit instabiler Varianz und dickeren Rändern, in der katastrophale Einbrüche häufiger sind als unter der Normalverteilung; Risk-Parity-Anleger tauschen aktienbasiertes Risiko womöglich nur gegen solche anderen Risiken.
- Die Chancen einer Bewegung von mehreren Standardabweichungen sind hoch genug, dass häufiges und langes Im-Markt-Sein sicher auf Phasen führt, in denen Märkte länger irrational bleiben, als man solvent bleiben kann.
- Die dicken Ränder der Renditen drohen ebenso dicke Ränder der psychischen Reaktion und stören Wahrnehmung und Entscheidung.

## Beispiele

- Tabelle 1.2, Exzess-Kurtosis der täglichen einfachen Renditen in Prozent, Stichprobe endet am 31. Dezember 2008: S&P 22,81, value-weighted 18,02, equal-weighted 17,08, IBM 9,92, Intel 6,13, 3M 13,34, Microsoft 9,92, Citigroup 55,25.
- Dieselbe Tabelle, tägliche Logrenditen: S&P 30,20, value-weighted 21,56, equal-weighted 17,76, IBM 12,17, Intel 7,81, 3M 20,57, Microsoft 14,23, Citigroup 33,19.
- Monatliche einfache Renditen: S&P 9,47, value-weighted 7,69, equal-weighted 14,94, IBM 3,43, Intel 2,70, 3M 0,98, Microsoft 1,96, Citigroup 1,77. Monatliche Logrenditen: S&P 7,93, value-weighted 6,85, equal-weighted 8,55, IBM 2,62, Intel 3,06, 3M 1,25, Microsoft 1,59, Citigroup 3,76.
- Abbildung 1.1 vergleicht die Dichten einer endlichen Mischung (1 − X) N(0, 1) + X N(0, 16) mit P(X = 1) = 0,05, der Cauchy-Verteilung mit Dichte 1/(π(1 + x²)) und der Standardnormalverteilung. Die Cauchy-Verteilung hat dickere Ränder als die Mischung, und diese hat dickere Ränder als die Standardnormalverteilung.
- Der Jarque-Bera-Test verwirft die Normalität der prozentualen IBM-Logrenditen: in R X-squared = 60921,9343, asymptotischer p-Wert kleiner als 2,2e-16; in S-Plus Teststatistik 60921,93 und p-Wert 0,00.
- Eine standardisierte Student-t mit 5 Freiheitsgraden im AR(2)–GARCH(1,1) hebt gegenüber der Normalannahme den 1-Prozent-VaR einer IBM-Long-Position von 10 Millionen Dollar von 409.738 auf 475.943 Dollar, während der 5-Prozent-VaR mit 283.520 gegen 287.700 Dollar nahezu gleich bleibt.
- In Tabelle 8.1 beträgt die Überschusskurtosis der monatlichen prozentualen Logrenditen von Januar 1926 bis Dezember 2008 für IBM 2,622 und für den S&P 500 7,927.
- Die vier Tagesrenditen von Euro-Kurs, Yen-Kurs, IBM und Dell, Januar 1999 bis Dezember 2004, 1496 Beobachtungen, haben schwere Ränder mit positiver Exzess-Kurtosis. Die Werte sind 2,7090 für den Euro-Kurs, 2,0332 für den Yen-Kurs, 6,2164 für IBM und 3,3054 für Dell.
- Die standardisierten Innovationen des zugehörigen DCC-Modells werden als multivariate Student-t-Verteilung modelliert. Die geschätzten Freiheitsgrade liegen je nach Spezifikation bei 7,8729, 7,8772, 7,9180 und im Hebelmodell bei 8,4527.
- Bei einem Basispreis nahe 100 lautet eine Long-Kurtosis-Position: plus 35 Juni-90-Puts mit Vega 0,11 und plus 35 Juni-110-Calls mit Vega 0,12, gegen minus 20 Juni-100-Calls und minus 20 Juni-100-Puts mit Vega jeweils 0,20.
- Die gegenläufige Position lautet: minus 26 Dezember-80-Puts mit Vega 0,08 und minus 26 Dezember-120-Calls mit Vega 0,09, gegen plus 10 Dezember-100-Calls und plus 10 Dezember-100-Puts mit Vega jeweils 0,22.
- Im Pinball-Beispiel sind m2 = 9,0291, m3 = 1,1095 und m4 = 222,7640. Die normierte Kurtosis ist (222,7640 / 9,0291²) − 3 = −0,2675.
- Bei der Kurtosis −0,2675 liegt der Gipfel der Verteilung etwas niedriger und die Ränder sind etwas kürzer als bei einer echten Normalverteilung.
- Im Beispiel beträgt die Kurtosis 2,43, die Exzess-Kurtosis minus 0,57 und die Stichproben-Exzess-Kurtosis minus 0,41, bei Summe der vierten Potenzen 13 116,28 und n gleich 24.
- Im Dynamo-Quebec-Beispiel ist KU = 0,08598 / 0,03066 = 2,80. Die Verteilung ist leicht platykurtisch.
- Bei zehn Dow-Jones-Titeln, 1993 bis 2000, scheitern alle Tagesreihen (n = 2020) und Wochenreihen (n = 416) am Jarque-Bera-Test. Die Tageskurtosis von EK ist 31,20, von BA 10,89, von DIS 9,39 und von AXP 5,09. Wöchentlich erreicht EK 14,40.
- Mardias k10 beträgt 242,45 täglich, 177,04 wöchentlich, 142,65 monatlich und 120,83 vierteljährlich, mit p-Werten 0, 0, 0 und 0,44. Der multivariate Kurtosistest verwirft die Normalität der Quartalsrenditen nicht.
- Gegenüber der multivariaten Normalen steigen die Konturen gleicher Dichte einer multivariaten t im Zentrum schneller an und fallen an den unteren Hängen langsamer ab. Die Ränder der Randverteilungen sind schwerer.
- Abbildung 7.5 stellt die Normalverteilung und die Student-t mit 5 Freiheitsgraden einmal bei Einheitsvarianz und einmal bei Einheitsskala der t gegenüber.
- Tabelle 3.1, Exzess-Kurtosis: Gold 2005–2011 gleich 5,1; WTI-Öl 2006–2011 gleich 2,1; Nasdaq 1971–2011 gleich 9,9; DAX 30 2000–2011 gleich 4,5; FTSE 100 1984–2011 gleich 7,9; Silber 2006–2011 gleich 5,1; Hang Seng 1986–2011 gleich 32,7; IBM 1962–2011 gleich 9,9; MSFT 1994–2011 gleich 6,4; GOOG 2005–2011 gleich 8,8.
- Tabelle 3.2 beginnt im Januar 2002, damit die Dow-Werte die ganze Periode in Penny-Schritten gehandelt wurden; der Dow Jones 30 hat eine Overnight-Exzess-Kurtosis von 17,3 und eine Intraday-Exzess-Kurtosis von 9,9.
- Die höchsten Overnight-Exzess-Kurtosiswerte der Tabelle 3.2 sind Travelers 609,0 gegen Intraday 10,8, Merck 132,0 gegen 6,8 und Johnson & Johnson 119,4 gegen 7,1.
- Am wenigsten betroffen sind Exxon Mobil mit Overnight 11,1 gegen Intraday 10,2 und Chevron mit Overnight 9,5 gegen Intraday 12,7; beide sind Ölgesellschaften und bewegen sich oft, wenn die Ölbestandszahlen während der Handelszeit erscheinen.
- Weitere Overnight- gegen Intraday-Exzess-Kurtosis 2002–2011: Alcoa 16,3 gegen 5,6; American Express 13,0 gegen 7,4; Boeing 13,6 gegen 2,4; Bank of America 34,7 gegen 16,4; Caterpillar 15,6 gegen 2,9; Cisco 27,1 gegen 3,3; Du Pont 7,0 gegen 5,1; Disney 27,0 gegen 4,7; General Electric 24,5 gegen 9,4; Home Depot 13,7 gegen 5,4; Hewlett-Packard 31,4 gegen 3,4; IBM 25,7 gegen 3,5; Intel 29,8 gegen 2,9; JPMorgan Chase 16,4 gegen 12,6; Kraft Foods 49,0 gegen 4,1; Coca-Cola 13,5 gegen 7,5; McDonald’s 13,7 gegen 4,7; 3M 15,2 gegen 4,4; Microsoft 26,0 gegen 5,2; Pfizer 48,6 gegen 3,0; Procter & Gamble 13,6 gegen 6,2; AT&T 10,5 gegen 6,0; United Technologies 9,1 gegen 5,3; Verizon 9,6 gegen 6,1; Wal-Mart 12,4 gegen 4,9.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 267–286 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-015-p267-p286|S. 267–286]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-002-p020-p039|S. 20–39]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-003-p039-p058|S. 39–58]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-008-p134-p153|S. 134–153]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-009-p153-p172|S. 153–172]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-011-p191-p210|S. 191–210]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-017-p305-p324|S. 305–324]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-018-p324-p343|S. 324–343]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-020-p362-p381|S. 362–381]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-023-p419-p438|S. 419–438]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-030-p552-p571|S. 552–571]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-031-p571-p590|S. 571–590]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 39–58 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-003-p039-p058|S. 39–58]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 77–96 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-005-p077-p096|S. 77–96]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 571–588 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-031-p571-p588|S. 571–588]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 77–96 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-005-p077-p096|S. 77–96]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 533–552 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-029-p533-p552|S. 533–552]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 77–96 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-005-p077-p096|S. 77–96]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 134–153 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-008-p134-p153|S. 134–153]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 153–172 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-009-p153-p172|S. 153–172]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-006-p096-p115|S. 96–115]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-007-p115-p134|S. 115–134]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-008-p134-p153|S. 134–153]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 215–234 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-015-p215-p234|S. 215–234]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-031-p571-p590|S. 571–590]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 20–31 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-002-p020-p031|S. 20–31]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 53–65 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-005-p053-p065|S. 53–65]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 102–107 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-008-p102-p107|S. 102–107]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 163–175 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-013-p163-p175|S. 163–175]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 232 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-024-p232-p232|S. 232]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 285 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-049-p285-p285|S. 285]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 286 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-050-p286-p286|S. 286]]

## Verwandte Themen

- Die Bera-Jarque-Statistik nutzt die quadrierte Exzess-Kurtosis. Bei 5 Prozent Konfidenz wird Normalität verworfen, wenn BJ 5,99 überschreitet, bei 1 Prozent wenn BJ 9,21 überschreitet.
