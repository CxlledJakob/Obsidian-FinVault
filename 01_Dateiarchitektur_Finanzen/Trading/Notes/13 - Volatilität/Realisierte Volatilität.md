---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsmessung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Realisierte Volatilität


## Kurzdefinition

- Die horizontalen Barrieren sind eine dynamische Funktion der geschätzten Volatilität, gleich ob realisiert oder implizit.
- Die realisierte Volatilität der Tages-Logrendite r_t ist RV_t = Σ_{i=1}^{n} r²_{t,i}, wobei n gleichabständige Intraday-Logrenditen sich zu r_t summieren (Andersen, Bollerslev, Diebold und Labys, 2001a, 2001b).
- Am Verfall ist der Wert eines Kontrakts auf realisierte Volatilität gleich der annualisierten Standardabweichung der logarithmischen Preisrenditen über die Laufzeit des Kontrakts.

## Kernaussagen

- Dieselbe feste Schwelle trifft auf sehr unterschiedliche realisierte Bar-Volatilitäten.
- Liegt die Schwelle weit über der herrschenden Volatilität, ist das Ziel zu hoch, liegt sie weit darunter, ist es zu niedrig.
- Die Volatilitäten von Volumen- und Dollar-Bars liegen deutlich näher an einer Konstanten als die von Zeit-Bars.
- Die tägliche Volatilität ist aus Tagesrenditen nicht direkt beobachtbar, weil je Handelstag nur eine Beobachtung vorliegt.
- Mit Intraday-Daten wie Zehn-Minuten-Renditen lässt sich die tägliche Volatilität schätzen; Abschnitt 3.15 behandelt diese Schätzung, ihre Genauigkeit bleibt sorgfältig zu prüfen.
- Die Schätzung aus Hochfrequenzrenditen enthält nur sehr begrenzte Information über die Overnight-Volatilität, also die Schwankung zwischen den Handelstagen.
- Realisierte Volatilität ist die quadratische Variation von r_t und setzt voraus, dass {r_{t,i}} eine iid-Folge mit Mittelwert null und endlicher Varianz ist.
- Begrenzte Erfahrung zeigt, dass ln(RV_t) oft näherungsweise einem gaußschen ARIMA(0,1,q) folgt, das Prognosen liefern kann.
- Vorteile sind Einfachheit und die Nutzung von Intraday-Renditen. Ein großes n verwendet mehr Information, doch bei kleinem Intervall verzerren Mikrostruktureffekte wie der Bid-Ask-Bounce die Schätzung.
- Für stark gehandelte US-Assets wird oft ein Intervall von 4 bis 15 Minuten verwendet.
- Die Overnight-Rendite vom Schluss des Vortags zur Eröffnung ist bei Aktien oft beträchtlich. Sie zu ignorieren kann die Volatilität ernsthaft unterschätzen. Bei Index- und Devisenrenditen erscheinen Overnight-Renditen klein.
- French, Schwert und Stambaugh (1987) berechnen die Volatilität niederfrequenter Renditen aus hochfrequenten Daten. Wird der Tagesmittelwert null gesetzt, schätzt die Summe der quadrierten Tages-Logrenditen die Monatsvolatilität. Dieses Konzept wird auf die Tagesvolatilität aus Intraday-Logrenditen verallgemeinert.
- Unter weißem Rauschen der Tagesrenditen ist σ̂²_m = [n/(n−1)] Σ (r_{t,i} − r̄_t)². Unter einem MA(1) kommt die Summe der Produkte benachbarter zentrierter Tagesrenditen hinzu.
- Für den S&P 500 von Januar 1980 bis Dezember 1999 liegen die aus Tagesrenditen geschätzten Monatsvolatilitäten deutlich über einem GARCH(1,1) auf Monatsrenditen von Januar 1962 bis Dezember 1999. Für Oktober 1987 beträgt die Tagesschätzung etwa 680.
- Haben die Tages-Logrenditen hohe Exzess-Kurtosis und serielle Korrelationen, können diese Stichprobenschätzer inkonsistent sein (Bai, Russell und Tiao, 2004). Ein Monat hat grob 21 Handelstage, die Stichprobe ist klein.
- Manche Forscher verwenden die Summe der Quadrate der Intraday-Fünf-Minuten-Renditen als Maß der Tagesvolatilität; ein normaler Handelstag hat 77 solche Renditen.
- Für die 3M-Geschäfte im Dezember 1999 wird der Preis eines Fünf-Minuten-Intervalls als einfacher Durchschnitt aller Transaktionspreise in dem Intervall gebildet.
- Für die Boeing-Geschäfte vom 1. bis 5. Dezember 2008 ist der Preis eines Fünf-Minuten-Intervalls der letzte Transaktionspreis in dem Intervall; Übernachtrenditen werden ausgelassen.
- Im lokalen Trendmodell ist μt die latente Logvolatilität und yt der Logarithmus der realisierten Volatilität. Die wahre Logvolatilität ist nicht direkt beobachtet und folgt einem Random Walk. yt wird aus Hochfrequenzumsätzen gebaut und trägt Mikrostrukturrauschen.
- Die tägliche realisierte Volatilität von Alcoa, 2. Januar 2003 bis 7. Mai 2004, 340 Beobachtungen, ist die Summe der quadrierten Intraday-Logrenditen über 10 Minuten, in Prozent. Übernachtrenditen und die ersten 10 Minuten werden nicht verwendet. Die Daten stammen aus TAQ der NYSE. Modelliert wird der Logarithmus.
- Ein ARIMA(0,1,1) für diese Logreihe ist (1 minus B) yt gleich (1 minus 0,858 B) at mit geschätzter Residualstreuung 0,5184 und Standardfehler von θ-Dach gleich 0,028.
- Die Residuen haben Q(12) gleich 12,4 bei einem p-Wert von 0,33, die quadrierten Residuen Q(12) gleich 8,2 bei einem p-Wert von 0,77.
- Die Maximum-Likelihood-Schätzungen des lokalen Trendmodells sind ση-Dach gleich 0,0735 und σe-Dach gleich 0,4803. Aus den ARIMA-Relationen folgen σe gleich 0,480 und ση gleich 0,0736. Die Messfehler haben die größere Varianz.
- Der Kalman-Filter der Alcoa-Log-RV startet mit Σ1|0 unendlich und μ1|0 gleich 0. Die gefilterten Zustände sind glatter als die logarithmierte realisierte Volatilität. Die Ein-Schritt-Prognosefehler sind außer Stichprobe, stabil und um null zentriert.
- Die geglätteten Zustände sind noch glatter, und ihre punktweisen 95-Prozent-Intervalle sind schmaler als die der gefilterten Zustände.
- Die Maximum-Likelihood-Schätzungen sind ση gleich 0,07350827 und σe gleich 0,48026284, die Varianzen 0,0054035 und 0,2306524. In S-Plus steht für die diffuse Initialisierung P1 gleich minus 1 und a1 gleich 0.
- Die standardisierten Prognosefehler haben Q(25) gleich 23,37 bei einem p-Wert von 0,56 und eine ARCH-LM-Statistik von 18,48 bei einem p-Wert von 0,82 über 25 Lags. Das lokale Trendmodell der realisierten Volatilität ist danach angemessen.
- Die gezeichneten 95-Prozent-Bänder sind die Zustandsschätzung plus und minus 2 mal der Wurzel der Zustandsvarianz, über die 340 Tage der Alcoa-Reihe.
- Variance Swaps berücksichtigen die realisierte Volatilität. Beim Kauf einer Option zahlt man die implizite Volatilität, die meist höher ist als die realisierte. Variance Swaps werden mit der realisierten Volatilität bepreist und geben dem Käufer unter den meisten Bedingungen etwas mehr Edge.
- In relativen Termen ist die Wurzel aus 252 gleich 15,87. Grob 16 Volatilitätspunkte entsprechen einer Bewegung von 1 Prozent am Tag. Bei 24 ist die erwartete tägliche Bewegung 1,5 Prozent, weil 24 geteilt durch 16 gleich 1,5 ist.
- Ein Variance Swap, der bei 24 quotiert wird, impliziert eine realisierte Tagesvolatilität von etwa 1,5 Prozent. Quotiert wird nach Strike, der Referenz der realisierten Volatilität, Vega-Nominal, Variance Units und Fälligkeit.
- Variance Units gleich Vega-Nominal geteilt durch (2 mal Strike). Im Beispiel Strike 24, Vega-Nominal 1.000.000 und realisierte Volatilität 29 hat der Kontrakt 20.833 Variance Units, weil 1.000.000 geteilt durch (2 mal 24), und der Payoff ist 5.520.833 Dollar, weil (29 im Quadrat minus 24 im Quadrat) mal 20.833.
- Der Payoff ist (realisierte Volatilität im Quadrat minus Strike im Quadrat) mal Variance Units. Er ist konvex und nichtlinear. Wer long Varianz ist, profitiert von Gewinnen und Verlusten relativ zur realisierten Volatilität, Abbildung 8.6.
- Variance Swaps sind OTC, geben reines Varianz-Exposure und sichern Long-Aktienportfolios ab. Sie verlangen Margin, und beim Auflösen eines Gewinns nehmen Händler einen sehr großzügigen Spread, besonders wenn der Trade gewinnt.
- Bei Natenberg ist die realisierte Volatilität die annualisierte Standardabweichung der prozentualen Preisänderungen eines Underlyings über eine Zeitspanne. Anzugeben sind das Intervall der Preisänderungen und die Zahl der Intervalle.
- Die 50-Tage-Volatilität rechnet aus den täglichen Änderungen über 50 Tage. Die 52-Wochen-Volatilität rechnet aus den wöchentlichen Änderungen über 52 Wochen. Jeder Punkt einer 50-Tage-Grafik ist die annualisierte Standardabweichung der täglichen Änderungen der vorigen 50 Tage, bei der 52-Wochen-Grafik entsprechend der vorigen 52 Wochen.
- Die künftige realisierte Volatilität beschreibt die künftige Verteilung der Preisänderungen. Theoretisch ist sie die Eingabe ins Modell über die Laufzeit der Option. Wer sie kennt, hat die richtigen Quoten und erzeugt passende theoretische Werte. Kurzfristig kann Pech Verlust bringen, langfristig ist bei günstigen Wahrscheinlichkeiten ein Gewinn hinreichend sicher. Niemand kennt sie, also muss sie geschätzt werden. Die historische realisierte Volatilität ist die der Vergangenheit.
- Prognosemodelle versuchen, die künftige realisierte Volatilität genauer zu treffen. Hält ein Händler eine Prognose für verlässlich, nutzt er sie für diese Schätzung.
- Um Preisänderungen in stetig verzinste Renditen zu verwandeln, wird die Volatilität meist aus logarithmischen Preisänderungen gerechnet, dem natürlichen Logarithmus des aktuellen Preises geteilt durch den vorherigen. Der praktische Unterschied zu prozentualen Änderungen ist meist gering.
- Bei börsengehandelten Kontrakten gehen in tägliche Intervalle typischerweise nur Geschäftstage ein. Fünf Handelstage je Woche bedeuten, dass 50 Tage etwa zehn Wochen decken.
- Die gebräuchlichste Methode nimmt Settlement-zu-Settlement-Änderungen. Die Tages- oder Wochenpanne vom Hoch zum Tief oder von der Eröffnung zum Schluss kann davon abweichen.
- Es gibt keine aktuelle Volatilität, die man ablesen könnte. Wer eine Volatilität weiterverwendet, die zu den tatsächlichen Preisänderungen nicht passt, hat die falsche Volatilität, damit die falschen Wahrscheinlichkeiten und falsche theoretische Werte.
- Bei Eurodollar- und Euribor-Futures wird die Volatilität aus dem zugehörigen Satz gerechnet, der Satzvolatilität, und nicht aus dem Kontraktpreis. Der notierte Preis ist 100 minus dem Satz. LIBOR von 7,00 Prozent entspricht einem Eurodollar-Future von 93,00 an der CME. Euribor von 4,50 Prozent entspricht einem Future von 95,50 an der LIFFE. Bei 93,00 und 26 Prozent ist eine tägliche Standardabweichung ungefähr (100 minus 93) mal 26 Prozent geteilt durch 16, also 0,11, und eine wöchentliche ungefähr (100 minus 93) mal 26 Prozent geteilt durch 7,2, also 0,25.
- Damit die Rechnung konsistent bleibt, werden auch die Strikes von 100 aus gezählt und Calls mit Puts vertauscht. Ein notierter 93,00-Call ist ein Put auf 7,00 Prozent, weil der Future über 93 steigt, wenn der Satz unter 7 Prozent fällt. Ein richtig aufgesetztes Modell macht das von selbst.
- Für die meisten Anleihen und Notes entfällt diese Umkehrung, weil ihre Preise je nach Kupon frei über 100 steigen können. Optionen auf Bond- und Note-Futures werden meist mit einem herkömmlichen Modell bewertet. Zinsprodukte können trotzdem eigene Modelle verlangen.
- Dieselbe Reihe lässt sich als Renditevolatilität aus den Änderungen der laufenden Rendite oder als Preisvolatilität aus den Änderungen des Marktpreises rechnen. Zinshändler unterscheiden beide.
- Das Gamma misst, ob eine höhere oder niedrigere realisierte Volatilität gewünscht ist, also ob der Basiswert stärker oder schwächer schwanken soll. Das Vega misst die gewünschte implizite Volatilität.
- Die Volatilität des Basiswerts und Änderungen der impliziten Volatilität sind oft korreliert, aber nicht immer. Der Basiswert kann volatiler werden, während die implizite Volatilität fällt, und er kann ruhiger werden, während die implizite Volatilität steigt.
- Eine negative Gamma-Position will einen ruhigen oder nur sehr langsam schwankenden Basiswert. In Position 1 mit Gamma minus 28 kommt der Gewinn bei einem nahe 99,50 verharrenden Kurs aus dem Theta von plus 0,34 je Tag ohne Bewegung.
- Der nicht direkt beobachtbare Input ist die künftige realisierte Volatilität der Aktie über die nächsten zehn Wochen. Im Beispiel beträgt sie 37,62 Prozent. Die zehn Preisänderungen der Hedge-Abbildung sind genau diese annualisierte Volatilität; die Rechnung steht in Anhang B.
- Nach Beginn des Hedges zählt für den Händler nur noch die realisierte Volatilität, also die Preisschwankungen des Basismarkts. Sie bestimmen Größe und Häufigkeit der Anpassungen, und die Anpassungen bestimmen den Gewinn des Hedges.
- Liegt die realisierte Volatilität über 37,62 Prozent, sind die Preisschwankungen größer und die Anpassungen zahlreicher und größer. Beim gekauften, unter dem theoretischen Wert liegenden Call steigt damit der Gewinn, im Einklang damit, dass höhere Volatilität den Optionswert erhöht. Liegt sie darunter, werden die Anpassungen seltener und kleiner und der Gewinn sinkt.
- Ist die realisierte Volatilität niedrig genug, deckt der Anpassungsgewinn die übrigen Bestandteile gerade und der Gesamtgewinn des Hedges ist genau null. Diese Gewinnschwellen-Volatilität ist die implizite Volatilität zum ursprünglichen Handelspreis, beim Juni-100-Call zu 5,00 also 32,40 Prozent.
- Über 32,40 Prozent realisierter Volatilität wird für den Hedge einschließlich Anpassungen und Zinsen ein Gewinn erwartet, darunter ein Verlust. Bei genau 32,40 Prozent gehen Anpassungsgewinn und Zeitwertverlust unentschieden aus.
- Jede neue Wette des delta-neutralen Hedges hängt nur von der Volatilität des Basiswerts ab, nicht von seiner Richtung. Volatilität und Zins werden im Beispiel über die Laufzeit als konstant behandelt.
- Long-Straddle, Long-Strangle und Short-Butterfly wollen sowohl eine höhere Volatilität des Basiswerts als auch eine höhere implizite Volatilität. Short-Straddle, Short-Strangle und Long-Butterfly wollen beide niedriger.
- Beim Kalenderspread wirken die Volatilität des Basiswerts und die implizite Volatilität entgegengesetzt. Ein ruhiger Basiswert oder steigende implizite Volatilität hilft dem Long-Kalender. Eine große Bewegung des Basiswerts oder fallende implizite Volatilität hilft dem Short-Kalender.
- Eine ausreichend große Bewegung lässt auch die langfristige Option fast den gesamten Zeitwert verlieren, sobald sie tief ins Geld oder weit aus dem Geld läuft, und der Kalender bricht zusammen. Am Geld ist der Zeitwert am größten, und eine langfristige Option hat mehr Zeitwert als eine kurzfristige.
- Wer die Vega-Leitlinie bricht, schätzt, wie sich die implizite Volatilität mit der realisierten Volatilität ändert. Ein Long-Kalender bleibt bei hoher impliziter Volatilität sinnvoll, wenn der Markt stagniert, der Basiswert sich nicht bewegt und die implizite Volatilität hoch bleibt. Ein Short-Kalender bleibt bei niedriger impliziter Volatilität sinnvoll, wenn der Basiswert eine große Bewegung macht, ohne dass die implizite Volatilität entsprechend steigt.
- Positives Gamma zusammen mit positivem Vega will einen volatileren Basiswert und steigende implizite Volatilität. Negatives Gamma zusammen mit negativem Vega will einen weniger volatilen Basiswert und fallende implizite Volatilität. Die gemischten Fälle trennen beides: volatilerer Basiswert bei fallender impliziter Volatilität, oder weniger volatiler Basiswert bei steigender impliziter Volatilität.
- In der Theorie bezieht sich Vega auf die Volatilität des Basiswerts über die Laufzeit. In der Praxis wird Vega an die implizite Volatilität geknüpft.
- Das Modell behandelt Volatilität als stetiges Maß der Marktgeschwindigkeit. Gemessen wird sie über regelmäßige Intervalle. Wer die Schätzung aus täglichen Preisänderungen gewinnt, passt täglich an. Wer sie aus wöchentlichen gewinnt, passt wöchentlich.
- Verfallen alle Optionen eines Spreads gleichzeitig, entscheidet theoretisch die eine für die Laufzeit angenommene Volatilität, ob der Spread gewinnt oder verliert.
- Volatilitätsrisiko hat für den Optionshändler zwei Formen: die realisierte Volatilität des Basiswerts über die Laufzeit der Strategie falsch zu schätzen, und eine Änderung der impliziten Volatilität im Optionsmarkt.
- Jeder Spread mit Gamma oder Vega ungleich null hat Volatilitätsrisiko.
- Wird die Volatilität überschätzt und bewegt sich der Markt langsamer als erwartet, kann ein anfangs delta-positiver Volatilitätsspread delta-negativ werden. Vergeht Zeit ohne Kursbewegung, laufen die Deltas von 50 weg: steigt das Delta des Juni-100-Calls auf 70 und fällt das des Juni-110-Calls auf 15, dreht das Positionsdelta von plus 28 auf minus 25.
- Die drei Spreads mit negativem Vega gewinnen über die Laufzeit mehr als erwartet, wenn die Volatilität unter 18 Prozent liegt, und geraten in ein Problem, wenn sie darüber liegt.
- Abbildung 13-5 lässt sich als Risiko lesen, über die Laufzeit der Optionen die falsche Volatilität zu verwenden. Die Break-even-Volatilitäten liegen etwa bei 21 Prozent für den Short Straddle, etwa bei 23 Prozent für den Ratio Spread und etwa bei 21,5 Prozent für den Long Butterfly, bei einer Schätzung von 18 Prozent.
- Fällt die Volatilität weit unter 18 Prozent, geht der Gewinn des Ratio Spreads schließlich fast auf 0 zurück, während der Gewinn des Long Butterfly beschleunigt. Steigt sie auf 30 oder 40 Prozent, verliert der Ratio Spread fast so schnell wie der Short Straddle, und der Butterfly flacht ab.
- Je länger eine Optionsposition gehalten wird, desto wichtiger wird die realisierte Volatilität des Basiswerts und desto unwichtiger die implizite. Wird die Position bis zum Verfall gehalten, ist die realisierte Volatilität die einzige Überlegung.
- Der deltaneutrale Anpassungsprozess bestimmt am Ende Gewinn oder Verlust der Position, unabhängig von Änderungen der impliziten Volatilität. Der Wert der Optionsposition wird durch die Volatilität des Basiswerts bestimmt.
- Eine Prognose der künftigen realisierten Volatilität beginnt oft bei historischen Volatilitätsdaten, weil die realisierte Volatilität über die Laufzeit Änderungen der impliziten schließlich dominiert.
- Um den Zeitwertverfall über ein Zeitintervall gerade auszugleichen, muss der Basiswert sich ungefähr um eine Standardabweichung bewegen. Auf- und Abbewegung im Binomialbaum sind diese Eine-Standardabweichungs-Schritte. Die Näherung ist bei kurzen Intervallen oder viel Restlaufzeit brauchbar und wird schlechter, wenn wenig Zeit bleibt, weil Theta sich ändert und die Schrittgrößen konstant bleiben.
- Historische Volatilität ist ein Anhalt für die künftige realisierte Volatilität.
- Wird eine Optionsposition bis zum Verfall gehalten, bestimmt theoretisch allein die realisierte Volatilität des Basiswerts ihren Wert.
- Unter der Effizienzmarkthypothese sollte die implizite Volatilität diese künftige realisierte am besten vorhersagen. In den S&P-Beispielen tut sie das nicht genau.
- Die implizite Volatilität ist höchstens ein unvollkommener Prediktor der künftigen realisierten Volatilität.
- Gamma gleich null wird als fehlendes Risiko aus der realisierten Volatilität gelesen. Das gilt nur unter den aktuellen Bedingungen.
- Gamma ist bei am Geld liegenden Optionen am größten.
- Fällt der Basiswert von 99,60 Richtung 95, steigt das Gamma des langen 95-Puts und fällt das des kurzen 105-Calls. Das Positionsgamma wird positiv, und das anfangs neutrale Delta wird negativ.
- Steigt der Kurs Richtung 105, wird das Positionsgamma negativ, und das Delta wird ebenfalls negativ.
- Positives Gamma zeichnet sich als Lächeln: Kursbewegung in beide Richtungen erhöht den Wert. Negatives Gamma zeichnet sich als Stirnrunzeln: Bewegung senkt den Wert.
- Unter 99,60 ist das Gamma der Beispielposition positiv, darüber negativ. Der Kurs 99,60 ist der Wendepunkt, an dem die Kurve im Wesentlichen eine Gerade ist.
- Bei niedrigerer Volatilität ist die Krümmung größer, bei höherer gedämpft.
- Negatives Gamma ist das Risiko steigender realisierter Volatilität.
- Eine negative Gamma-Position will deltaneutral werden. Ihr Gewinn wird tendenziell maximal, wenn das Delta null ist.
- Die schnelle Schätzung, aktuelles Delta geteilt durch aktuelles Gamma, setzt konstantes Gamma voraus. Das Gamma ist nicht konstant, deshalb verschiebt sich der deltaneutrale Kurs.
- Ist die angesetzte Volatilität über die Laufzeit richtig und wird deltaneutral dynamisch gehedgt, entspricht der erwartete Gewinn dem theoretischen Edge.
- Positives Speed heißt, das Gamma steigt mit dem Kurs. Negatives Speed heißt, es fällt. Niedrigere Volatilität erhöht das Speed, höhere senkt es.
- Zwei spiegelbildliche Verläufe über 80 Handelstage haben dieselbe Close-to-Close-Realized-Volatilität von 28 Prozent, Anfangs- und Endpreis jeweils 100. Für den dynamisch gehedgten Optionswert zählt die Reihenfolge der realisierten Schwankungen.
- Bei fallender realisierter Volatilität sind 100-Call und 100-Put in der Hedge-Simulation je 2,97 wert, der Straddle 5,94. Bei steigender realisierter Volatilität je 6,41 und der Straddle 12,82. Black-Scholes bei Zins 0 und 80 Tagen setzt je 5,23 und den Straddle auf 10,46.
- Der 80-Put und der 120-Call sind bei 28 Prozent nach Black-Scholes 0,21 und 0,54 wert. Dieselbe realisierte Volatilität, fallend entfaltet, macht sie 0,44 und 0,89 wert, steigend entfaltet 0,05 und 0,14.
- Eine Strategie, der höhere realisierte Volatilität hilft, profitiert am meisten, wenn die hohen Schwankungen in die Phase des größten Gammas fallen. Bei am Geld liegenden Optionen ist das nahe dem Verfall, bei aus dem Geld liegenden früh in der Laufzeit.
- Stellt der VIX eine 30-Tage-Implizite dar und liegt der Markt richtig, müssten die nächsten 30 Tage volatiler sein als die vorherigen 30, wenn der VIX steigt, und weniger volatil, wenn er fällt. Je stärker der VIX steigt oder fällt, desto größer sollte die Änderung der realisierten Volatilität sein.
- In der zehnjährigen Stichprobe ist dieser Zusammenhang nicht erkennbar. Die Korrelation zwischen der täglichen VIX-Änderung und der Änderung der realisierten Volatilität, nächste 30 Tage gegen vorherige 30 Tage, beträgt plus 0,1561, sehr klein und wahrscheinlich bedeutungslos. Der VIX hat damit keinen Vorhersagewert dafür, ob die realisierte Volatilität steigt oder fällt.
- Was den VIX treibt, ist möglicherweise nicht die Erwartung künftiger realisierter Volatilität, sondern der Wunsch, sich in einem fallenden Aktienmarkt abzusichern. In einem fallenden Markt kommen mehr Hedger, und sie zahlen oft höhere Preise für schützende Optionen, ohne auf die realisierte Volatilität zu achten. Getrieben werden sie von der Furcht vor weiteren Rückgängen. Deshalb heißt der VIX manchmal Fear Index.
- Fallende Aktienmärkte waren in der Stichprobe 2003 bis 2012 volatiler als steigende. Die Korrelation von 30-Tage-Preisänderung des S&P 500 und realisierter 30-Tage-Volatilität beträgt minus 0,3895. Mehr Hochvolatilitätsfälle liegen bei fallendem Index, mehr Niedrigvolatilitätsfälle bei steigendem.
- Eine Varianzposition wird nachgebildet, indem über alle Ausübungspreise Optionen im Verhältnis 1/X² gekauft und die gesamte Position über die Laufzeit des Variance Swaps dynamisch delta-neutral gehalten wird. Der Gesamtwert entspricht dann genau der realisierten Varianz des Varianzkontrakts.
- Dieselbe Strip im Verhältnis 1/X² erzeugt eine konstante Exposition gegenüber der Varianz, aber keine konstante Exposition gegenüber der Volatilität. Bei einer realisierten Varianz von 400 stimmen Varianz- und Volatilitätsergebnis überein. Je weiter die realisierte Varianz davon entfernt ist, desto größer wird der Unterschied.
- Ein Händler mit einer Meinung dazu, ob die realisierte Volatilität steigt oder fällt, kann spekulieren, indem er einen Variance Swap kauft oder verkauft.
- Eine realisierte Volatilitätsposition, positives oder negatives Gamma, lässt sich mit Variance-Kontrakten absichern. Eine implizite Volatilitätsposition, positives oder negatives Vega, lässt sich mit VIX-Kontrakten absichern.
- Dieselbe Strip erzeugt keine konstante Volatilitätsexposition. Steigt oder fällt die realisierte Volatilität, ist unsicher, ob sie eine Volatilitätsposition genau ausgleicht. Diese Unsicherheit ist der Grund, solche Kontrakte gewöhnlich in Varianzpunkten abzurechnen.
- Bei einer realisierten Varianz von 400, entsprechend 20 Prozent Volatilität, sind Varianz- und Volatilitätsergebnis gleich. Je größer der Abstand zwischen dem Kontraktpreis 400 und der realisierten Varianz, desto größer der Unterschied der beiden Ergebnisse.
- Steenbarger verfolgt die realisierte Volatilität jedes Sektors seines Korbs in einer Excel-Arbeitsmappe.
- Realisierte Volatilität und Korrelation werden typischerweise über gleitende 20-Tage-Perioden verfolgt.
- Fallende realisierte Volatilität zusammen mit fallender Korrelation ist ein Vorwarnsignal für Topping-Märkte.
- Gestreckte realisierte Volatilität zusammen mit gestreckter Korrelation ist ein Vorwarnsignal für Bodenbildungen.
- Backtests zeigten signifikant positivere Renditen bei hohen Niveaus von Korrelation und Volatilität als bei niedrigen Niveaus.
- Er arbeitete an einem Volatilitätsmaß, das realisierte und implizite Volatilität verbindet.
- Volatilität ist hoch mit dem Volumen korreliert und zeigt, wann große Marktteilnehmer aktiv sind.
- Aktien bilden ein Tief typischerweise bei erhöhter Volatilität, erhöhtem Volumen und erhöhter Korrelation.
- Der Absprung der breiten Durchschnitte aus einem Tief setzt typischerweise die erhöhte Volatilität und das erhöhte Volumen fort.
- In der Topping-Phase sind Volumen und Volatilität eher zurückhaltend. Nach dem Scheitern einer kritischen Masse von Aktien steigen Volumen, Volatilität und Korrelation.
- Höhere Volatilität unterscheidet Bewegungen, die sich eher ausdehnen, von niedrigerer Volatilität, bei der sie eher auslaufen und umkehren. Das gilt besonders an frischen Hochs oder Tiefs und beim Verlassen früherer Spannen.
- Unsicherheit lässt sich an der realisierten Volatilität ablesen, also daran, wie stark sich die Märkte bewegen, neben der impliziten Volatilität, die über Optionen eingepreist ist.
- Historische Analysen aller früheren Gelegenheiten, die der heutigen Marktlage ähneln, zeigen die Spannweite der künftigen Ergebnisse: manchmal mit Richtungsvorteil, manchmal zufällig, manchmal hoch variabel, manchmal enger begrenzt.
- Gehedgt wird, damit das eingegangene Risiko die realisierte Volatilität ist. Die Edge liegt dort, wo die implizite Volatilität von der Prognose der realisierten Volatilität abweicht.
- Gehebelte ETFs sind ein verbreiteter und oft missverstandener Weg zu einem Exposure auf realisierte Volatilität. Sie haben optionsähnliche Eigenschaften, und auf sie sind Optionen gelistet.
- Optionen auf UVXY, den doppelt gehebelten VIX-ETN von ProShares, hängen unter anderem von der realisierten Volatilität von VXX, der realisierten Volatilität des VIX und der realisierten Volatilität des S&P 500 ab.
- Vor der Prognose wird die historische Volatilität gemessen, mit Schluss-zu-Schluss, Parkinson, Rogers-Satchell, Garman-Klass und Yang-Zhang. Für jeden Schätzer zählen Effizienz und Bias und die Störung durch Fat Tails, Trends und Mikrostrukturrauschen.
- Der erwartete Gewinn einer gehedgten Option hängt von der Differenz zwischen impliziter und realisierter Volatilität ab. Sofort ist er proportional zu ein halb S² Gamma mal (σ² minus σ² implizit).
- Wird die Option bis zum Verfall gehalten und beträgt die realisierte Volatilität im Mittel σ, wird der Vega-Betrag nur im Durchschnitt verdient. Er entsteht als Summe der Hedges beim Delta-Rebalancing und ist pfadabhängig, weil das Gamma vom Moneyness abhängt.
- BSM übersetzt Optionspreise in die implizite Volatilität, damit sie mit der geschätzten realisierten Volatilität verglichen werden kann.
- Im Mittel gilt (S_{t+1} minus S_t) zum Quadrat ungefähr σ² S², wobei σ die Standardabweichung der Renditen des Basiswerts ist.
- Eine Edge braucht eine Schätzung der künftigen realisierten Volatilität, die gegen die von den Optionen implizierte gehandelt wird. Prognostizieren lässt sie sich erst, wenn gemessen wurde, was die Volatilität in der Vergangenheit war.
- Die momentane Volatilität ist unbeobachtbar und braucht Zeit, sich zu zeigen. Sie lässt sich nur schätzen. Die Messungen sind verzerrte Abbilder der wahren Volatilität.
- Realisierte Volatilität zu kaufen, weil sie billig wirkt, oder zu verkaufen, weil sie teuer wirkt, ist selten gut. Billig hat oft einen Grund. Die Prognose braucht zusätzlich eine Fundamentalanalyse, etwa den Katalysator eines Anstiegs oder das Ausbleiben eines Ereignisses bei einer Short-Position.
- Anders als der Preis lässt sich Volatilität nicht augenblicklich messen; sie ist ein Durchschnitt und muss über die Zeit geschätzt werden.
- Höherfrequente Daten sollen zur wahren, unbeobachtbaren Volatilität konvergieren und das Verwenden inzwischen irrelevanter Vergangenheitsdaten vermeiden.
- Niederfrequente Volatilität ist laut Corsi (2009) sowie Lynch und Zumbach (2003) der bessere Prädiktor hochfrequenter Volatilität; als langfristiges Prognosewerkzeug sind Hochfrequenzdaten möglicherweise der falsche Ansatz.
- Der Bid-Ask-Bounce beeinflusst die Preise, soll aber nicht zur langfristigen Volatilität beitragen.
- Ist die aus Tagesrenditen gemessene Volatilität größer als die aus längeren Renditen gemessene, liegt Mean Reversion vor; die realisierte Volatilität zeigt dasselbe Muster wie der VIX, dessen annualisierte Volatilität von 1990 bis 2011 täglich 0,96, wöchentlich 0,84 und monatlich 0,59 beträgt.
- Die Verteilung der Volatilität liegt nahe an der Lognormalverteilung, ist stark rechtsschief und enthält viel mehr Hochvolatilitätsphasen, als eine Normalverteilung erwarten ließe; gleichwertig verbringt die Volatilität viel mehr Zeit in niedrigen als in hohen Zuständen.
- Von 1990 bis 2011 lag der Median der 30-Tage-Volatilität des S&P 500 bei 21,6 Prozent, wenn der Index unter dem 200-Tage-Durchschnitt stand, und bei 12,1 Prozent, wenn er darüber stand.
- Dieser Bullen-Bären-Unterschied ist robust gegenüber dem Volatilitätsmaß und gegenüber der Länge des gleitenden Durchschnitts, der die Marktphase definiert.
- Im Moving Window werden die nächsten N Tage wie die letzten N angesetzt; ein über 30 Tage gemessener Wert von 20 Prozent ist dann die Prognose für die nächsten 30 Tage.
- Ein bereits eingetretener extremer Sprung verzerrt die Moving-Window-Prognose; über die vorangegangenen 30 Tage lag die Volatilität im Beispiel tatsächlich bei 100 Prozent, und die Prognose nach dem Sprung soll nicht 100 Prozent lauten.
- Für Aktien und viele Futures dominieren Nachrichten jeden anderen Faktor bei der Projektion der realisierten Volatilität; der Vergleich der Impliziten mit der historischen Verteilung des Volatility Cone ist dann meist der bessere Maßstab.
- Der VIX liegt fast immer über der rollierenden 30-Tage-Schluss-zu-Schluss-Volatilität des S&P 500; der Durchschnitt dieser Prämie in Abbildung 4.5 beträgt 3,09.
- Sridharan (2012) findet, dass der Markt die künftige realisierte Volatilität bei hohen Forschungs- und Entwicklungskosten, hoher Cashflow-Volatilität und Earnings Management unterschätzt und bei großer Firma, hohem Return on Assets und hohem Leverage überschätzt.
- Gehandelt wird nicht die realisierte oder die implizite Volatilität direkt, sondern die Spanne zwischen beiden. Vorteil kann auf beiden Seiten liegen. Die Prognose der realisierten Volatilität entspricht im Bild der Sportwette der Einschätzung, welches Team das Spiel eher gewinnt. Die implizite Volatilität entspricht der Bewegung der Linie des Buchmachers.
- Technisch sollte die Prognose der realisierten Volatilität mit dem Implied-Volatility-Swap verglichen werden, nicht mit der am Geld liegenden impliziten Volatilität. Praktisch dominieren begrenzte Strikes, die Kosten des Kreuzens der Geld-Brief-Spanne und die Tatsache, dass die Bewegung der am Geld liegenden Volatilität die Fläche dominiert.
- Der sofortige Gewinn einer gehedgten langen Option ist ein halb S² mal Gamma mal (realisierte Varianz minus implizite Varianz). Gleichung 1.7.
- Volatilität ist nur ein grober Stellvertreter für die absolute Bewegung des Basiswerts. Jede endliche Stichprobe hat eine Volatilität. Ein kurzer Straddle, Abbildung 5.4, ist profitabel, wenn der Basiswert sich nicht zu stark bewegt oder nicht volatil ist.
- Die realisierte Volatilität steigt typischerweise, wenn der Basiswert fällt, und das führt zu einem entsprechenden Anstieg der am Geld liegenden impliziten Volatilität.
- Gleichung 5.9, die Indexvarianz aus gewichteten Bestandteilvolatilitäten und Korrelationen, gilt gleichermaßen für realisierte Volatilität und Korrelation.
- Die tatsächlichen Renditen des Basiswerts sind nicht normalverteilt. Sie weisen Schiefe und Kurtosis auf.
- Optionshandel braucht zwei Arten von Volatilität. Die realisierte misst die Schwankung des Basiswerts, die implizite ist der Marktpreis der Optionen. Interessant ist die Spanne zwischen beiden.
- Implizite Volatilitäten bewegen sich langsamer als realisierte. Die impliziten haben zusätzlich eine Laufzeit- und eine Strike-Struktur, die berücksichtigt werden muss.
- Die aus Corrado und Su implizierte Schiefe und Kurtosis lassen sich direkt mit den gemessenen realisierten Momenten vergleichen, analog zum Vergleich bei der Volatilität. Daraus lassen sich Schiefe- und Kurtosis-Kegel bauen.
- Im Durchschnitt verdient der Volatilitätshandel nur, wenn implizite Volatilität über der realisierten verkauft oder unter der realisierten gekauft wird. Bei kostenlosem stetigem Hedge wäre der Gewinn eine Funktion genau dieser Differenz.
- Beispiel einer zu teuer verkauften Volatilität: tatsächliche Volatilität 40 Prozent, verkauft zu 50 Prozent, short 1.000 Vega, ein Jahr, Aktie 100 Dollar, erwarteter Gewinn vor Hedge-Kosten 10.000 Dollar.
- Leland verschiebt die Volatilität, mit der die kurze oder lange Option effektiv lebt, um die proportionalen Hedge-Kosten. Die angepasste Volatilität ist σ mal der Wurzel aus 1 plus oder minus (λ/σ) mal der Wurzel aus 8/(π Δt).
- Short-Gamma- und Long-Gamma-Hedger sehen wegen des wiederholten Kreuzens der Geld-Brief-Spanne unterschiedliche realisierte Volatilitäten. Käufer am neuen Hoch zahlen den Offer und schieben das Hoch höher, Verkäufer treffen den Bid.
- Nach dem Wechsel in die Handelszeit und zurück gilt σ²_t = α² µ_t. Die Varianz der Renditen je Einheit tatsächlicher Zeit hängt an den je Zeiteinheit gehandelten Aktien. Der Zusammenhang ist vielfach bestätigt, die Richtung der Verursachung bleibt offen.
- Volatilität und Transaktionskosten sehen beim unruhigen Basiswert zunächst gleich aus, sind es aber nicht. Auch ein reibungsfreier Markt hat Volatilität. Geschätzt wird die Volatilität über einen Zeitraum mit vielen Trades einer für den Händler relevanten Größe, die Kosten getrennt als Abstand des Ausführungskurses zum vorigen Trade.
- Werden Änderungen der impliziten und der realisierten Volatilität als perfekt korreliert angenommen, ist das Volatilitäts-Beta gleich dem Preis-Beta.
- Aus der Varianzdefinition in Gleichung 2.1b folgt für die Varianzen der Aktie ungefähr Beta quadrat mal die Varianz des Index, Gleichung 6.27. Die Beziehung ist exakt, wenn Beta die Steigung der Regression der logarithmischen Renditen ist.
- Eine richtige Prognose der realisierten Volatilität garantiert keinen Gewinn. Das ist das Risiko des nicht kontinuierlichen Hedgens.
- Der Hedge zur realisierten Volatilität macht den Endgewinn sicherer und den zwischenzeitlichen Gewinn sehr verrauscht. Im Beispiel wird zu 40 Prozent verkauft und zu realisierten 30 Prozent bis zum Verfall gehedgt.
- Beim einmaligen Hedge eines Straddles zählt nur die tatsächliche realisierte Volatilität und der Kurs zum Verfall, nicht die implizite Volatilität nach dem Geschäft, Gleichung 7.10.
- Dass die realisierte Volatilität über die Laufzeit exakt 30 Prozent sei, stimmt so nicht. Der erzeugende Prozess hat 30 Prozent, die Beobachtung in diskreten Abständen erzeugt den Stichprobenfehler σ plus oder minus σ durch die Wurzel aus 2N, Gleichung 7.5.
- Neben der Volatilitätswette bleiben ein Stichprobenrisiko der Volatilität, eng verwandt mit der Volatilität der Volatilität, und Pfadabhängigkeit.
- In Gleichung 7.14 ist der systematische Teil des Ein-Schritt-Gewinns an die Differenz der quadrierten impliziten und realisierten Volatilität gebunden.
- Gehandelt wird ein Parameter, die Volatilität, mit einem Instrument, der Option.
- Es ist gut möglich, die realisierte Volatilität richtig zu prognostizieren und auf der gehedgten Optionsposition wegen der Pfadabhängigkeit trotzdem Geld zu verlieren.
- Bei Aktien oder Futures gilt das nicht. Wird die Richtung richtig prognostiziert, wird fast sicher ein Gewinn realisiert.
- Abbildung 11.1 stellt den VIX der 30-Tage-realisierten Volatilität des S&P 500 gegenüber.
- Die Abbildung soll betonen, dass die implizite Volatilität im Allgemeinen höher ist als die realisierte.
- Die implizite Volatilität breiter Indizes liegt im Allgemeinen über der realisierten Volatilität.
- Diese Prämie ist bei Einzelaktien nicht vorhanden.
- Der Verkauf von Straddles oder Strangles, mit dem die Prämie vereinnahmt wird, funktioniert am besten, wenn die Gesamtvolatilität niedrig ist.
- Die implizite Volatilität des VIX liegt durchgehend über der anschließenden realisierten Volatilität.
- Barnea und Hogan (2012) zeigen an synthetisch gebauten Varianzswaps, dass diese Prämie von Oktober 2006 bis November 2010 im Mittel 3,26 Prozent betrug.
- Short-Straddles oder Short-Strangles auf den VIX haben ein ähnliches Chance-Risiko-Profil wie der Short der Aktienindex-Varianz aus Kapitel 11.
- Gehebelte ETFs sind fortwährende Produkte auf realisierte Volatilität.
- Volatility Drag heißt der Effekt (1 plus x) mal (1 minus x) gleich 1 minus x² kleiner als 1, wobei x die Tagesrendite ist, und er tritt bei allen Instrumenten auf.
- Ihr Verständnis führt zu mehreren Trades, die von der Volatilität abhängen.
- Die Wertentwicklung des gehebelten ETF hat zwei getrennte Teile: die naive gehebelte Rendite und den Drag durch die realisierte Varianz.
- Der Varianzterm in der Fondsgleichung lautet exp(−1/2 λ(λ−1) σ² t), mit L = L_0 (S/S_0)^λ exp(−1/2 λ(λ−1) σ² t) (Gleichung 13.6).
- In der angenommenen geometrischen Brownschen Bewegung des Referenz-ETF, dS = µ S dt + σ S dz, ist σ die Volatilität.
- Die naive gehebelte Rendite kann den Drag der realisierten Varianz dominieren, sodass der gehebelte ETF eine Überperformance erzielt.
- Im Zeitraum 2008 aus Tabelle 13.1 hatte FXI eine realisierte annualisierte Volatilität von 146 Prozent.
- Im Zeitraum 2008 aus Tabelle 13.1 hatte FXI eine Rendite von 9 Prozent.
- Die Kombination aus gehebeltem ETF und einer Position im Referenzfonds ergibt eine dauerhafte Position, die nur von der realisierten Volatilität abhängt.
- Das Portfolio ist short realisierte Varianz.
- Um Geld zu verdienen, braucht man stetige, anhaltende Bewegungen.
- Die Breakeven-Niveaus sind S/S_0 = exp(σ² t) (1 ± √(1 − exp(−σ² t))) (Gleichung 13.10).
- Für λ = 2 gilt E = (S/S_0)^2 exp(−σ² t) − 2 S/S_0 + 1 (Gleichung 13.9).
- Leveraged ETFs haben Exposure gegenüber realisierter Volatilität.
- Compounding erzeugt einen Volatility Drag für alle Instrumente.
- Leverage verschärft diesen Volatility Drag.
- Leveraged ETFs sind Produkte, die nicht verfallen.
- Nach Diskussion und Sichtung der Daten lag die Konsensprognose der realisierten Volatilität über die nächsten drei Wochen, die Laufzeit der Juli-Optionskontrakte, bei 29.
- Die eigene Volatilitätsprognose für den Gesamtmarkt betrug 12,6 Prozent.
- Entscheidend ist die durchschnittliche Volatilität über die Laufzeit der Option; einige schlechte Tage sind verkraftbar.
- Der direkteste Weg zu einem Edge im Volatilitätshandel ist das Messen und Prognostizieren der realisierten Volatilität.
- Gehandelt wird, wenn die prognostizierte Volatilität deutlich von der im Optionsmarkt implizierten abweicht.
- Die Volatilität richtig zu prognostizieren und trotzdem Geld zu verlieren, ist durchaus möglich.

## Funktionsweise

- getDailyVol schätzt an Intraday-Zeitpunkten die Tagesvolatilität als exponentiell gewichtete gleitende Standardabweichung der Tagesrenditen.
- Die Tagesrendite ist der Schlusskurs geteilt durch den Schlusskurs einen Tag zuvor, minus 1.
- Der voreingestellte Span dieser Schätzung beträgt 100 Tage.
- Die Ausgabe setzt die Vorgabe für die Grenzen von Gewinnmitnahme und Stop-Loss.
- Die Renditen werden typischerweise aus den täglichen Settlement-Preisen der Primärbörse des Kontrakts gerechnet. Der Annualisierungsfaktor hängt von der Zahl der Handelstage eines Jahres an dieser Börse ab.
- Bei 252 Handelstagen ist die Settlement-Volatilität die Wurzel aus (252 geteilt durch n) mal der Summe der quadrierten ln(xi). Jeder Datenpunkt xi ist die Tagesrendite pi geteilt durch pi minus 1, also heutiger Settlement-Preis durch gestrigen, und n ist die Zahl der Handelstage in der Berechnungsperiode.
- Der Verfallswert ist die wahre Volatilität der Berechnungsperiode und keine Schätzung. Verwendet wird die Populations-Standardabweichung, geteilt durch n und nicht durch n minus 1.
- Die Rechnung ist von einem Preistrend unabhängig. Der Mittelwert wird null gesetzt: verwendet wird ln(xi) und nicht ln(xi) minus µ. Diese Konventionen gelten für die meisten Kontrakte auf realisierte Volatilität.
- Kontrakte auf realisierte Volatilität werden in die realisierte Volatilität eines Basiswerts über einen festgelegten Zeitraum abgerechnet. Kontrakte auf implizite Volatilität werden in die implizite Volatilität der Optionen auf einen Basiswert an einem festgelegten Datum abgerechnet.
- Die meisten Kontrakte auf realisierte Volatilität werden in Varianzpunkten abgerechnet, wobei die Varianz das Quadrat der Volatilität ist. Sie heißen deshalb oft Varianzkontrakte oder Variance Swaps. Eine Varianzposition lässt sich zur Absicherung leichter nachbilden als eine Volatilitätsposition.
- Die Varianz ist proportional zur Zeit. Deshalb lassen sich Varianzkontrakte über aufeinanderfolgende Zeiträume kombinieren, auch wenn die Zeiträume ungleich lang sind.

## Voraussetzungen


## Anwendung im Trading

- Beim Labeln kann eine variable Schwelle aus der rollierenden exponentiell gewichteten Standardabweichung der Renditen an die Stelle eines festen Tau treten.
- Das Testen führte dazu, die Beziehung zwischen realisierter und impliziter Volatilität bei Aktien zu untersuchen.
- Momentum-Gelegenheiten wurden identifiziert, wenn die implizite Volatilität, also die in der Optionspreisbildung antizipierte Volatilität, hoch ist relativ zu der Volatilität, die tatsächlich realisiert wurde.
- Ohne sorgfältige Aufzeichnungen der Trades lässt sich nicht entscheiden, ob man Glück hatte oder wirklich eine Vorteilquelle gefunden hat. Man muss genau wissen, wie gut man war, um es besser zu machen.
- Besonders wichtig ist die Ergebnisverfolgung, wenn mit Optionen Volatilität gehandelt wird, eben weil die richtige Volatilitätsprognose wegen der Pfadabhängigkeit nicht den Gewinn sichert.
- Das Verständnis, dass Leveraged ETFs Exposure gegenüber realisierter Volatilität haben und nicht verfallen, erlaubt erfolgreicheres Handeln und die Konstruktion verschiedener volatilitätsabhängiger Spreads.

## Regeln und Kriterien

- Die Abtastfrequenz richtet sich danach, warum die Volatilität geschätzt wird; hochfrequente Renditen können zur Marktimpact-Schätzung sinnvoll sein, Modell von Gatheral in Kapitel 6.
- Die Stichprobenlänge soll irrelevante alte Perioden gegen einen dominierenden Stichprobenfehler bei zu wenig Daten abwägen.
- Es gibt viele Messarten; nach der Wahl des statistischen Schätzers bleiben weitere Parameter, und in realen Märkten muss die Definition nicht zur besten Schätzung führen.
- Ein einzelner Gewinnsprung soll aus der Prognose der künftigen realisierten Volatilität entfernt werden, außer die Prognose schließt künftige Gewinntermine ausdrücklich ein.

## Risiken und Grenzen

- Weil die Varianz das Quadrat der Volatilität ist, kann der Abrechnungswert bei höherer Volatilität schnell eskalieren. Eine realisierte Volatilität von 50 bringt dem Käufer im Beispiel mit 250 Dollar je Varianzpunkt und Preis 20 einen Gewinn von 525.000 Dollar.
- Viele Variance Swaps haben einen Cap. Caps sind am häufigsten bei Einzelaktien und seltener bei breiten Indizes. Die Kontrakte werden am häufigsten außerbörslich gehandelt, und die Parteien können die Spezifikationen einschließlich eines Caps aushandeln.
- Die realisierte Volatilität ist für die Optionsbewertung wichtig, lässt sich aber zumindest im jeweiligen Moment nicht direkt beobachten.
- Der Stichprobenfehler trifft kurze Messfenster dramatischer als lange, Tabelle 2.3.
- Überlappende Renditefenster induzieren künstliche Korrelation; Hodges und Tompkins (2002) korrigieren die Varianz mit m = 1 / (1 − h/n + (h² − 1)/(3n²)), und für 60-Tage-Fenster aus 1.006 Punkten ist der Faktor 1,06 auf die Varianz und etwa 1,03 auf die Volatilität.
- Im April 2007 wurde die Spanne zwischen VIX und 30-Tage-Schluss-zu-Schluss-Volatilität negativ, weil die historische Volatilität rückwärts schaut und einen bereits vergangenen Spike noch enthielt.

## Beispiele

- Die realisierte Bar-Volatilität beträgt im Beispiel 0,0001 in der Nachtsitzung und 0,01 um die Eröffnung.
- Die Datei aa-rv-20m.txt enthält die realisierte Tagesvolatilität der Alcoa-Aktienrenditen vom 2. Januar 2003 bis 7. Mai 2004, konstruiert aus 20-Minuten-Intraday-Logrenditen.
- Aufgabe 11.2 verlangt ein ARIMA(0,1,1) für die Log-Volatilität sowie die Schätzung des lokalen Trendmodells mit Zeitplots der gefilterten und geglätteten Zustände und punktweisen 95-Prozent-Intervallen.
- Eine Aktie bei 45 Dollar und 37 Prozent Jahresvolatilität hat eine tägliche Standardabweichung von etwa 1,04 Dollar. Die Settlement-Änderungen plus 0,98, minus 0,65, minus 0,70, plus 0,25 und minus 0,85 bleiben alle darunter, obwohl etwa an einem von drei Tagen eine größere Änderung erwartet wird. Diese fünf Änderungen gehören zu 27,8 Prozent, nicht zu 37 Prozent. Fünf Tage tragen einen drastischen Schluss kaum. Üblich sind eher 20, 50 oder 100 Tage.
- Im April/Juni-100-Call-Kalender bei konstantem Basispreis 100 und konstanter Volatilität von 20 Prozent ist der Spread anfangs 1,34, der Juni-Call 4,60 und der April-Call 3,26. Nach einem Monat ohne Bewegung verliert der April-Call 0,96 auf 2,30 und der Juni-Call 0,61 auf 3,99, der Spread steigt auf 1,69. Nach zwei Monaten gibt der April-Call seinen Rest von 2,30 ganz ab, der Juni-Call verliert 0,73 auf 3,26, und der Spread steht bei 3,26. Grund ist, dass das Theta einer am Geld liegenden Option mit kürzerer Restlaufzeit zunimmt.
- Bei Basispreisen 80, 90, 100, 110 und 120 betragen die Juni-100-Calls 0,10, 1,07, 4,60, 11,39 und 20,31, die April-100-Calls 0,01, 0,36, 3,26, 10,51 und 20,04 und der Spread 0,09, 0,71, 1,34, 0,88 und 0,27.
- Basis 100, acht Wochen, Zins null, Kauf des 100er-Straddles zu 6,25, dem Preis bei 20 Prozent impliziter Volatilität. Steigt der Basiswert sofort auf 105, während die implizite Volatilität auf 18 Prozent fällt, ist der Straddle 7,09 wert. Der Gewinn aus der Bewegung ist 0,84.
- Fällt der Basiswert in demselben Beispiel sofort auf 95 und die implizite Volatilität auf 18 Prozent, ist der Straddle 6,87 wert. Der Gewinn ist 0,62. Der Nachteil der gesunkenen impliziten Volatilität wird durch die realisierte Bewegung mehr als ausgeglichen.
- Bewegt sich der Basiswert nicht und steigt die implizite Volatilität über drei Wochen nur langsam von 20 auf 22 Prozent, fällt der Straddle von 6,25 auf 5,43. Der Verlust von 0,82 zeigt, dass der Zeitwertverfall den Vorteil der höheren impliziten Volatilität überwiegen kann, solange keine realisierte Bewegung dazukommt.
- In Abbildung 20-9 ist die Dreimonatsrealisierte des S&P 500, etwa 63 Handelstage, so verschoben, dass jeder Punkt die realisierte Volatilität der folgenden drei Monate ist.
- Die Zwölfmonatsrealisierte in Abbildung 20-10 umfasst etwa 252 Handelstage.
- Am 8. September 2008 betrug die künftige Dreimonatsvolatilität 72 Prozent, am 20. November 2008 betrug sie 45 Prozent.
- Über weite Teile 2002 bis 2010 lag die implizite um bis zu 10 Prozentpunkte über der später realisierten Volatilität. 2008 wich sie einmal um fast 50 Prozentpunkte nach unten und einmal um 20 Prozentpunkte nach oben ab.
- Die Abbildungen 20-6 bis 20-8 zeigen Minimum, Maximum und Durchschnitt der realisierten Volatilität von S&P 500, Gold-Futures und Bund-Futures 2001 bis 2010 über Fenster von 2 bis 300 Wochen.
- Abbildung 21-1 zeigt den Positionswert bei 14, 18 und 22 Prozent. Nahe 99,60 ist die Kurve bei 18 Prozent waagerecht. Bei höherer Volatilität ist die Position durchweg delta-negativ, bei niedrigerer um den aktuellen Kurs delta-positiv.
- Im Buch von Abbildung 21-9 sind Delta minus 297,4, Gamma minus 24,13, Kurs 101,25, Volatilität 27 Prozent und sechs Wochen Restlaufzeit. Der günstigste Fall scheint ein langsamer Abwärtsmove, der ungünstigste ein schneller Aufwärtsmove.
- Die Näherung 101,25 minus (297,4 geteilt durch 24,13) ergibt 101,25 minus 12,32 gleich 88,93 als deltaneutralen Kurs.
- In Abbildung 21-10 liegt der maximale Abwärtsgewinn bei 27 Prozent eher bei etwa 95, wo das Delta null ist, weil das Gamma im Fall deutlich negativer wird als minus 24,13 und das Delta schneller ausgleicht.
- Auf der Abwärtsseite erreicht das Gamma bei einem Kurs von 93 ein Extrem von etwa minus 80.
- Bei Kurs 104 wird das Gamma positiv, bei 112 das Delta. Ab etwa 124 beginnt die Position Gewinn zu zeigen. Abbildung 21-10 geht nur bis 120.
- Zwischen 93 und 114 ist das Speed positiv, darunter und darüber negativ.
- Ist 27 Prozent über sechs Wochen richtig, bringt ein Edge von 6,00 beim deltaneutralen dynamischen Hedgen einen erwarteten Gewinn von 6,00. Das Anfangsdelta von minus 297 wird dazu zuerst ausgeglichen.
- Annualisierte Volatilität 25 über zwei Monate und 22 über den folgenden Monat ergeben über die gesamten drei Monate die annualisierte Varianz [(2/12) mal 625 plus (1/12) mal 484] geteilt durch (3/12) gleich 578.
- Im Vergleich bei 10.000 Dollar Vega und Kaufpreis 20, Varianzpunkt 250 Dollar, Volatilitätspunkt 10.000 Dollar: Varianz 250 und Volatilität 15,81 ergeben minus 37.500 gegen minus 41.900 Dollar, Varianz 550 und Volatilität 23,45 ergeben plus 37.500 gegen plus 34.500 Dollar, und nur bei 400 und 20 sind beide Ergebnisse null.
- Abbildung 3.1 zeigt die 30-Tage-Schluss-zu-Schluss-Volatilität von SPY vom Januar 2000 bis Dezember 2011.
- Abbildung 3.10 zeigt die Verteilung der 30-Tage-Volatilität des S&P 500 von 1990 bis 2011; die Abbildungen 3.11 und 3.12 trennen Bären- und Bullenphasen.
- Abbildung 4.1 zeigt das 30-Tage-Moving-Window der Schluss-zu-Schluss-Volatilität von TRLG vom 20. Juni 2006 bis zum 7. Mai 2007.
- Der MSFT-Cone bis 30. April 2007 misst Schluss-zu-Schluss-Volatilität über nicht überlappende 20-, 40-, 60-, 120- und 240-Tage-Fenster; Tabelle 4.1 gibt für 20 Tage Maximum 0,465, Median 0,159 und Minimum 0,062, für 120 Tage Maximum 0,258, Median 0,181 und Minimum 0,136.
- Ein Verkauf von 15 Prozent Einmonats-Impliziter bei einer Prognose von 12 Prozent ist im Licht einer historischen Spanne der realisierten Einmonatsvolatilität von 11 bis 35 Prozent ein anderer Trade.
- Citigroup hatte in dem Beispiel 26 Prozent realisierte gegen 39 Prozent implizite Volatilität, der S&P 500 18 Prozent gegen 24 Prozent.
- Tabelle 7.2, beide Pfade mit realisierter Jahresvolatilität 23,44 Prozent, perfekt prognostiziert: Hedge zur realisierten Volatilität bringt auf dem driftenden Pfad 10.516 Dollar und auf dem Pfad ohne Drift 3.078 Dollar.
- Nach plus 5 Prozent und danach minus 5 Prozent wird aus 100 Dollar zuerst 105 Dollar und dann 99,75 Dollar.
- TLT soll die Tagesrendite und UBT das Zweifache der Tagesrendite des Barclays Capital U.S. 20+ Year Treasury Index liefern.
- Vom 1. Juni 2011 bis zum 1. Juni 2012 gewann TLT 37,9 Prozent und UBT 82,1 Prozent, eine Überperformance von 6,3 Prozent.
- Abbildung 14.1 zeigt die 30-Tage-Close-to-Close-Volatilität; die Abbildungen 14.1 bis 14.5 zeigen die verschiedenen Volatilitätsmessungen.
- In Tabelle 14.1 betrug die Yang-Zhang-Schätzung 31,1.
- In Tabelle 14.1 betrug die Close-to-Close-Schätzung 28,3.
- In Tabelle 14.1 betrug die Parkinson-Schätzung 27,2.
- In Tabelle 14.1 betrug die Garman-Klass-Schätzung 29,9.
- In Tabelle 14.1 betrug die Rogers-Satchell-Schätzung 27,4.
- In Tabelle 14.1 betrug die GARCH-Schätzung 36,1.
- In Tabelle 14.1 betrug die High-Frequency-Schätzung 21,0.
- Die tatsächliche realisierte Close-to-Close-Volatilität betrug 30,1 Prozent.
- Die Tagesspanne der Rally, die bis zum Schluss bei 127 führte, würde eine Volatilität von etwa 110 Prozent implizieren.
- Die Volatilitätsprognose war fast genau richtig; der Verlust kam daher, dass eine große Bewegung vom Short-Strike wegführte.
- Die große Bewegung, die vom Short-Strike wegführte, fiel dorthin, wo die Position short Gamma war, und danach war es ruhig, als kaum noch Volatilitätsexposure bestand.

## Unterschiedliche Quellenpositionen

- Mehrere Studien beschreiben die Volatilitätsverteilung als lognormal, darunter Andersen, Bollerslev, Diebold und Ebbens (2001) sowie Cizeau et al. (1997); Liu et al. (1999) halten den Rand eher für ein Potenzgesetz.
- Die genaue Verteilungsform ist nach Sinclair wahrscheinlich unwichtig; entscheidend ist die starke Rechtsschiefe mit übermäßig vielen Hochvolatilitätsperioden.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-008-p134-p153|S. 134–153]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-017-p305-p324|S. 305–324]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-031-p571-p590|S. 571–590]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-032-p590-p609|S. 590–609]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-034-p628-p647|S. 628–647]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-006-p096-p115|S. 96–115]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-007-p115-p134|S. 115–134]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-008-p134-p153|S. 134–153]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-011-p191-p210|S. 191–210]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 229–248 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-013-p229-p248|S. 229–248]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 381–400 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-021-p381-p400|S. 381–400]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 97–114 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-006-p097-p114|S. 97–114]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 316–335 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-019-p316-p335|S. 316–335]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 373–392 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-022-p373-p392|S. 373–392]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 1–19 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-001-p001-p019|S. 1–19]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 20–31 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-002-p020-p031|S. 20–31]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 32–51 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-003-p032-p051|S. 32–51]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 51–52 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-004-p051-p052|S. 51–52]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 53–65 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-005-p053-p065|S. 53–65]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 102–107 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-008-p102-p107|S. 102–107]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 127–130 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-010-p127-p130|S. 127–130]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 131–143 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-011-p131-p143|S. 131–143]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 176–195 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-014-p176-p195|S. 176–195]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 226 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-019-p226-p226|S. 226]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 234 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-026-p234-p234|S. 234]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 235–242 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-027-p235-p242|S. 235–242]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 243 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-028-p243-p243|S. 243]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 245 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-030-p245-p245|S. 245]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 246 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-031-p246-p246|S. 246]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 249 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-034-p249-p249|S. 249]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 251 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-036-p251-p251|S. 251]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 253 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-038-p253-p253|S. 253]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 256–257 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-041-p256-p257|S. 256–257]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 258 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-042-p258-p258|S. 258]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 259–262 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-043-p259-p262|S. 259–262]]

## Verwandte Themen
