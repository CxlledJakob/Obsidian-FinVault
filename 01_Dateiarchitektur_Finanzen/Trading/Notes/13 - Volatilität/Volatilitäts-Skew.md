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

# Volatilitäts-Skew


## Kurzdefinition

- Der Volatility Skew ist die Tendenz, dass Optionen an verschiedenen Ausübungspreisen zu verschiedenen impliziten Volatilitäten handeln. Er wird auch Volatility Smile genannt.

## Kernaussagen

- Einer der nützlichsten Sentiment-Indikatoren ist der Call-Put-Skew der Drei-Monats-Risk-Reversals.
- Wer long britisches Pfund bleiben muss und bärisch wird, kann aus dem Geld liegende Puts kaufen und den Hedge durch den Verkauf aus dem Geld liegender Calls finanzieren.
- Geschieht das häufig, steigt die implizite Volatilität der Puts relativ zu den Calls, und die Beziehung wird zunehmend negativ. Für das Pfund ist diese Beziehung negativ und hoch mit der Währung korreliert, Abbildung 7.11, Bloomberg.
- Das Drei-Monats-Risk-Reversal ist währungsweise zu backtesten. Manche Währungen korrelieren in ruhigen Phasen schlecht und in Stressphasen stärker.
- Ein Overlay der gesamten Aktienmarktperformance kann die Wirksamkeit des Faktors verbessern.
- Die Verteilung der impliziten Volatilitäten über die Strikes heißt Volatility Skew, je nach Form auch Volatility Smile oder Volatility Smirk. In einer Black-Scholes-Welt hätte der Basiswert nur eine Volatilität, und Kauf und Verkauf würden jede Option auf dieselbe implizite Volatilität bringen. Das geschieht in fast keinem Markt.
- Die Juni-2012-FTSE-100-Optionen an der LIFFE zeigten am 16. März 2012, gerechnet aus dem Mittel der Geld-Brief-Spanne mit Black-Scholes, unterschiedliche implizite Volatilitäten über die Strikes, obwohl der Index über die 13 Wochen bis Juni nur eine Volatilität haben kann.
- Der Investment Skew hat höhere implizite Volatilität an niedrigen Strikes und niedrigere an hohen. Er entsteht, weil Protective Puts unten gekauft und Covered Calls oben verkauft werden, und ist typisch für Märkte, in denen frei investiert wird, vor allem den Aktienmarkt. Wegen Put-Call-Parität ist mit dem Put auch der Call desselben Strikes aufgebläht; treffender als „Skew to the puts“ ist „Skew to the downside“.
- Der Demand- oder Commodity-Skew hat niedrigere implizite Volatilität an niedrigen Strikes und höhere an hohen. Endverbraucher kaufen Calls oben oder verkaufen Puts unten. Produzenten-Hedges gleichen das in vielen Märkten nicht aus, auch wegen Preisstützen im Agrarbereich und weil steigende Rohstoffpreise als Belastung der ganzen Wirtschaft gelten.
- Ein Balanced Skew hat keine Dominanz eines Flügels. Die impliziten Volatilitäten liegen eher symmetrisch um den aktuellen Basispreis und müssen nicht flach sein. Gegenläufige Euro-Sicherungen, steigender Euro gegen fallenden Euro, erzeugen diese Form.
- Zur Hedge-Nachfrage kommt die Richtung der Volatilität. Werden Aktien bei fallenden Kursen volatiler, steigt beim Fall von 100 das Vega des 95-Put, weil er stärker am Geld wird, und zugleich sein Volatilitätswert. Der 105-Call gewinnt bei einem Anstieg weniger, weil der Markt dann weniger volatil wird. Der 95-Put trägt eine höhere, der 105-Call eine niedrigere implizite Volatilität. Das passt zum Investment Skew.
- Der Skew wird als f(x) = y angepasst, y die implizite Volatilität am Strike x. Viele Händler nutzen ein Polynom a + bx + cx² + dx³ + … und behandeln den Skew als weiteren Modellinput für Werte und Risiko.
- Sticky Strike hält die implizite Volatilität jedes Strikes fest und widerspricht der beobachteten Dynamik. Ein Floating Skew verschiebt die ganze Kurve um die Änderung des Basispreises horizontal und um die Änderung der impliziten Volatilität vertikal, jeweils um denselben Betrag.
- Die x-Achse wird in Moneyness kalibriert, Strike durch Basispreis. Strike 90 bei Basis 100 hat Moneyness 0,90, ebenso Strike 180 bei Basis 200. Eine Verfeinerung ist ln(X/S). Eine Bewegung von 10 Punkten ist bei Basis 100 ein 10-Prozent-Move und bei Basis 200 ein 5-Prozent-Move, und derselbe 10-Prozent-Move ist über eine Woche größer als über einen Monat.
- Mit der Zeit wandert ein 90-Put bei Basis 100 relativ weiter aus dem Geld. Im Investment Skew steigt seine implizite Volatilität, er klettert den Skew hinauf, und der Skew wirkt schärfer. Je nach Form und Lage kann die implizite Volatilität eines Strikes mit der Zeit steigen, fallen oder gleich bleiben.
- Die Lage eines Strikes in Standardabweichungen ist ln(X/S) geteilt durch σ mal der Wurzel aus t, am Geld 0. Mit dem Forward statt dem Spot ist die At-the-Forward-Option bei 0. In diesem Format heißt der Skew manchmal Sticky-Delta-Skew, weil das Delta nähert, wie weit eine Option im oder aus dem Geld ist.
- Die y-Achse wird gegen die am Geld liegende implizite Volatilität gesetzt. Als Differenz gilt bei ATM 20 und Strike-Volatilität 25 der Wert 20 – 25 = –5, bei 18 der Wert +2. Als Prozent des ATM-Werts sind 25 bei ATM 20 gleich 125 Prozent, 18 gleich 90 Prozent und ATM gleich 100 Prozent. Verdoppelt sich die ATM-Volatilität von 20 auf 40 Prozent, wird aus 25 erwartet 50 und aus 18 erwartet 36.
- Die FTSE-100-Skews am 16. März 2012, Index 5.965,58, zeigen einen ausgeprägten Investment Skew über April mit einem Monat, Juni mit drei Monaten und Dezember mit neun Monaten. In Standardabweichungen sind April, Mai, Juni, September und Dezember ähnlich, aber nicht identisch.
- Weizenoptionen am 27. Januar 2012 zeigen mehr Krümmung, höhere Strikes etwas stärker aufgebläht, typisch für einen Demand-Skew, und weniger Gleichlauf über März, Mai, Juli, September und Dezember als der FTSE. Finanzprodukt-Skews ähneln sich über die Verfälle; Rohstoff-Skews unterscheiden sich oft, möglicherweise wegen saisonaler Volatilität oder kurzfristiger Angebots- und Nachfrageungleichgewichte.
- Die Neigung des Skews, der Unterschied der impliziten Volatilität niedriger gegen hoher Strikes, heißt hier Skewness. Negative Schiefe erhöht die Nachfrage nach niedrigen Strikes, positive nach hohen, Schiefe null macht den Skew symmetrisch.
- Die Krümmung heißt Kurtosis und misst, wie stark beide Flügel gegenüber am Geld aufgebläht sind. Positive Kurtosis, fette Ränder, erhöht die Nachfrage nach aus dem Geld liegenden Optionen und krümmt den Skew. Kurtosis null ist eine Gerade. Negative Kurtosis-Skews betrachtet der Text nicht.
- Sinkt die Volatilität, liegt eine aus dem Geld liegende Option mehr Standardabweichungen vom Basispreis entfernt. Ist der Investment Skew steil genug, klettert ein Put so den Skew hinauf, dass sein theoretischer Wert steigt. Das ist unlogisch, weil alle Optionswerte bei sinkender Volatilität fallen sollten. Das Modell braucht Anpassungen gegen solche Volatilitäten und Werte.
- Der Skew geht als Formel in das Bewertungsmodell ein, nicht als einzelne Zahl. Im Polynom zweiten Grades ist die Volatilität y am Ausübungspreis x gleich a plus b mal x plus c mal x². a ist die Basisvolatilität, meist die implizite Volatilität am Geld, b die Schiefe und c die Kurtosis.
- b kann positiv oder negativ sein, je nachdem ob höhere oder niedrigere Ausübungspreise aufgebläht sind. An börsengehandelten Märkten ist c fast immer positiv, weil die Verteilungen Fat Tails zeigen.
- In den meisten Skew-Modellen ist der am Geld liegende Ausübungspreis der Drehpunkt, und eine genau am Geld liegende Option hat Schiefe- und Kurtosis-Sensitivität null. Steigt die Schiefe, steigt die Volatilität höherer Strikes und fällt die niedrigerer. Steigt die Kurtosis, steigt die Volatilität an beiden Enden.
- In vielen Modellen haben Puts mit Delta minus 25 und Calls mit Delta plus 25 die größte Schiefe-Sensitivität. Ein übliches Maß ist die Differenz der impliziten Volatilität dieses Puts und dieses Calls. Für die Kurtosis sind Puts mit Delta etwa minus 5 und Calls mit Delta plus 5 oft am empfindlichsten.
- Ein gleitender Skew verschiebt sich mit steigendem oder fallendem Basispreis nach rechts oder links. Die Volatilität mancher Strikes steigt, die anderer fällt, und Wert sowie Risikosensitivitäten ändern sich stärker oder schwächer als ohne Skew.
- Demand-Skew, typisch Agrar und Energie: die implizite Volatilität bewegt sich tendenziell mit dem Basispreis. Investment-Skew, typisch Aktien und Aktienindizes: sie bewegt sich tendenziell gegen den Basispreis.
- Wird ein Investment-Skew flacher erwartet, werden niedrigere Ausübungspreise verkauft und höhere gekauft. Bei einem Demand-Skew werden dann höhere verkauft und niedrigere gekauft. Wird der Skew steiler erwartet, kehren sich beide Paare um. Umgesetzt wird das meist mit aus dem Geld liegenden Optionen, oft 25-Delta-Calls und minus 25-Delta-Puts.
- Ungesichert hat der Handel positives Delta bei langen Calls und kurzen Puts oder negatives Delta bei langen Puts und kurzen Calls. Wer nur Skew kaufen oder verkaufen will, sichert das Delta meist mit dem Basiswert ab. Die Strategie heißt dann Risk Reversal.
- Call und Put werden häufiger mit gleichem Vega als mit gleichem Delta gewählt, damit die Position zu Beginn vega-neutral und vor allem auf die Steigung empfindlich ist. Ein vega-neutrales Risk Reversal ist tendenziell gamma-neutral, aber nicht immer. Delta, Gamma und Vega ändern sich danach fast sicher.
- Der Skew verändert Delta, Gamma, Theta und Vega. Viele Händler rechnen theoretische Werte mit Skew-Modell und die Griechen mit einem traditionellen Modell. Bei großen Positionen werden die verzerrten Sensitivitäten wichtig. Auch das beste Modell trifft die Preise nicht unter allen Bedingungen.
- Mit wachsendem Wissen wurde der Volatilitätsskew oder Smile wichtig, um das Volatilitätsumfeld zu beschreiben und Strategien zu wählen. Der ursprüngliche VIX nutzte nur am Geld liegende Optionen. Händler wollten einen Index, der die implizite Volatilität über ein breites Band von Ausübungspreisen einschließt.
- Die Erwartungen an VIX-Preise unterscheiden sich von denen an Aktien oder Rohstoffe, weil die Volatilität mean-reverting ist und praktische Grenzen hat. Ein Händler wäre überrascht, eine Index-Implizite unter 5 Prozent oder über 100 Prozent zu sehen. Diese Erwartungen zeigen sich im Skew der VIX-Optionen über die Ausübungspreise.
- Am 19. März 2012 fällt die implizite Volatilität der VIX-Optionen an den niedrigen Strikes sehr schnell ab. Höhere Strikes tragen höhere implizite Volatilitäten, die ab einem Punkt nicht weiter steigen und abflachen. Die Form ist eher ein halbes Stirnrunzeln als das Smile eines typischen Aktien- oder Rohstoffmarkts, in dem entferntere Strikes zunehmend höhere implizite Volatilitäten tragen.
- Abgebildet sind die Skews für April, Mai, Juni, Juli und August, also ein bis fünf Monate, bei einem VIX von 15,04.
- Die aus den Optionspreisen mit der Butterfly-Methode abgeleitete Verteilung der Juni-Optionen, Future bei 23,95, beschränkt den linken Schwanz stark: fast keine Chance, dass der VIX am Juni-Verfall unter 10,00 liegt. Der rechte Schwanz ist ebenfalls beschränkter als lognormal, am äußersten Ende aber mit einer etwas höheren Chance einer sehr großen Aufwärtsbewegung.
- Sticky Strike, auch Fixed Skew, hält die Volatilität eines gegebenen Strikes fest, wenn der Basiswert sich bewegt. Die partielle Ableitung von σ(X) nach S ist null. Sticky Delta, auch Floating oder Swimming Skew, lässt das Smile mit dem Basiswert wandern, sodass ein gegebenes Delta dieselbe Volatilität behält.
- Derman (1999) fand an S&P-500-Optionen Fixed Skew, wenn der Basiswert in einer Spanne lag, und Floating Skew, wenn der Markt trendete. Keine Regel beschreibt die reale Dynamik besonders gut. Jede funktioniert manchmal.
- Bei fallendem Skew, σ des höheren Strikes kleiner als σ des niedrigeren, ist ein nach dem Gammaverhältnis gewichteter delta-neutraler Call-Spread unter Sticky Strike immer positiv im Gewinn. Unter Sticky Delta verdient ein delta-neutraler Risk Reversal aus kurzem aus dem Geld liegendem Put und langem aus dem Geld liegendem Call in beide Richtungen.
- In Aktienindizes ist der Skew ausgeprägter als in den einzelnen Aktien des Index. Die Indexvarianz enthält die gewichteten Bestandteilvarianzen und die Korrelationen, Gleichung 5.9. Selbst flache Bestandteilflächen erzeugen ein Index-Smile, wenn die Korrelation bei der Bewegung steigen soll. Verbreitet steigt die Korrelation in Crashes oder scharfen Abwärtsbewegungen.
- Gründe der Form, nicht vollständig: Endnutzer kaufen Absicherung nach unten. Aktien-Longs verkaufen Calls gegen ihre Bestände. Nach oben liegende Strikes handeln in Aktien oft mit Aufschlag gegen am Geld, wegen der Übernahmechance. Welche Wirkung stärker ist, hängt stark von Produkt und Zeitraum ab. Der Hedging-Impact der Market Maker, kurz Puts und lang Calls, erhöht die Volatilität bei fallendem Markt. Das ist eine sich selbst erfüllende Vorhersage.
- Der Skew eines Produkts nimmt eine bestimmte Form an und behält sie im Wesentlichen, Hafner und Wallmeier (2000) sowie Cont und da Fonseca (2002). Überwacht wird die Abweichung von diesem Gleichgewicht, nicht ein Soll-Skew.
- Parametrisierung über das Delta und Division durch die am Geld liegende Volatilität desselben Monats macht die Kurve über Laufzeiten vergleichbar und über die Zeit bemerkenswert konstant. QQQQ, Morgen des 13. September 2007, Tabelle 5.3: skalierte 10-Delta-Volatilitäten Oktober bis März 1,47, 1,47, 1,46 und 1,44, 50-Delta überall 1,00. Bei Interpolation und Spannenbreite ließe sich sagen, alle Monate hätten dasselbe Smile gehabt.
- Smile-Effekte sind profitabel handelbar, wenn die Transaktionskosten klein genug sind (Goncalves und Guidolin 2005; Jha und Kalimipalli 2006). Geschäfte, die die Schiefe isolieren, sind Ratio-Spreads und Risk Reversals, Geschäfte auf die Kurtosis sind Butterflies und Condors. Am ehesten für Market Maker, die die ganze Spanne nicht kreuzen müssen.
- Händler möchten Schiefe als lineare Steigung der impliziten Volatilitätskurve lesen. Hält man in Corrado und Su die Volatilität fest und die Kurtosis bei null, σ = 0,50 und µ_3 = −0,70, entsteht nicht diese intuitive Steigung. Abbildung 5.14.
- Kurtosis wird als Konvexität gelesen. Bei σ = 0,50, Schiefe null und µ_4 = 10 ist die Kurve nicht symmetrisch um die am Geld liegende Volatilität, und das Minimum liegt unter dem am Geld liegenden Strike. Abbildung 5.15.
- Steigung und Krümmung lassen sich deshalb nicht sauber trennen. Die höheren Momente sind verflochten, eine Formänderung ist nicht direkt nur der Schiefe oder nur der Kurtosis zuzurechnen.
- Die angepasste Schiefe der Oktober-GameStop-Optionen am 5. September 2007 beträgt −0,701, bei σ = 0,508 und Kurtosis 4,42. Am Geld lag der Strike bei 49,67.
- Nur relativ milde Schiefe-Kurtosis-Abweichungen von der Normalverteilung halten die Gram-Charlier-Entwicklung positiv. Abbildung 5.16.
- Pfadabhängigkeit ist ein Grund, warum verschiedene Strikes zu verschiedenen impliziten Volatilitäten handeln sollen. Der Pfad des Basiswerts trifft Optionen verschiedener Strikes verschieden, weil ihre Gammaprofile sehr verschieden sind.
- Die faire implizite Volatilität, die den Gewinn auf null setzt, hängt vom Gamma ab. Das folgt aus Gleichung 7.14.
- Dupire (2006) untersucht diesen Zusammenhang als Break-even-Volatilitätsskews.
- Das gilt für Long-Gamma- und für Short-Gamma-Positionen.
- Strangles oder Strips statt Straddles halten die Volatilitätsposition über eine breitere Spanne des Basiswerts.
- Simulationen der Hedge-Gewinne lassen sich um einen impliziten Volatilitäts-Smile erweitern.
- Indizes haben typischerweise einen deutlich steileren impliziten Volatilitätsskew als Einzelaktien, teilweise ebenfalls infolge eines Korrelationseffekts.
- Ein Großteil der Varianzprämie stammt aus dem Verkauf aus dem Geld liegender Puts, die zu Volatilitäten handeln, die deutlich über dem Niveau am Geld liegen.
- Der Skew Swap ist ein modellfreier Schiefe-Kontrakt, dessen Auszahlung der Differenz zwischen realisierter Schiefe und impliziter Schiefe entspricht.
- Kozhan, Neuberger und Schneider (2011) untersuchten die Profitabilität des Verkaufs von Skew Swaps.
- Bei S&P-500-Optionen von 1996 bis 2009 geht etwa die Hälfte der Überschussrendite aus dem Verkauf aus dem Geld liegender Puts auf die Korrelation zwischen Renditen und Volatilität zurück, also auf die realisierte Schiefe.
- Ein Kontrakt, der sich ähnlich wie Variance Swaps aus einem Portfolio von Vanilla-Optionen replizieren lässt, ermöglicht es, die in der impliziten Schiefe enthaltene Risikoprämie zu untersuchen, ohne die Fehlspezifikation eines bestimmten Optionspreismodells berücksichtigen zu müssen.
- Für die genaueren Gründe der Varianzprämie sind drei Fälle zu trennen: die Varianzprämie am Geld, die Varianzprämie aus dem Geld liegender Puts und die Varianzprämie aus dem Geld liegender Calls.
- Bei der Varianzprämie aus dem Geld liegender Puts begünstigt die für den Abwärtsschutz verlangte Versicherungsprämie die Volatilitätsverkäufer.
- Aktionäre verkaufen Calls, um Ertrag zu erzeugen, und sind dabei preisunempfindlich; das drückt den Preis dieser Optionen.
- Anleger können wegen Agency-Effekten eine Präferenz für negative Schiefe entwickelt haben (Taleb 2004).
- Das Verlangen nach regelmäßigen Gewinnen und damit regelmäßigen Boni kann Fondsmanager und Hedgefonds-Händler dazu bringen, die normale Präferenz für Long Skewness umzukehren.
- Ni (2009) sowie Hodges, Tompkins und Ziemba (2003) zeigen, dass die Renditen long Calls umso schlechter werden, je weiter aus dem Geld der Strike liegt.
- Die Käufer scheinen, entgegen Taleb, Schiefe zu suchen, und das hebt die Preise dieser aus dem Geld liegenden Calls.
- Das Blatt Corrado-Su Skew Curve bestimmt mit kleinsten Quadraten und Solver die implizite Volatilität, die Schiefe und die Kurtosis, die mit den quotierten Call-Preisen und dem Corrado-Su-Modell vereinbar sind.

## Funktionsweise

- Minimiert wird Zelle J2, die Summe der Quadrate der Differenzen zwischen Marktpreisen und Corrado-Su-Preisen, durch Verändern der Zellen C5 bis C7.
- Vorgegeben werden die Parameter in den Zellen C2 bis C4, der niedrigste Strike in Zelle E3 und die Midmarket-Preise der Calls in den Zellen H3 bis H9.

## Voraussetzungen


## Anwendung im Trading

- Sind die Skews zweier Verfälle nur relativ zueinander fehlbewertet, kauft der Händler aus dem Geld liegende Juni-Puts und verkauft die entsprechenden März-Puts und verkauft zugleich aus dem Geld liegende Juni-Calls und kauft die März-Calls. Das sind gekaufte Put-Kalender und verkaufte Call-Kalender. Geht es nur um den Skew, werden Kalender mit ungefähr gleichem Vega gewählt, Restdeltas sichert der Basiswert.
- Ist die implizite Volatilität im Juni niedrig gegen März und sind die Skews zugleich wie in der Abbildung relativ fehlbewertet, werden Put-Kalender gekauft, also aus dem Geld liegende Juni-Puts gekauft und März-Puts verkauft. Call-Kalender werden gemieden, weil Volatilität und Skew sich ausgleichen: die Juni-Calls sind im Skew zu teuer, die März-Calls in der impliziten Volatilität zu teuer.
- Ist die implizite Volatilität im Juni hoch gegen März, werden Call-Kalender verkauft, weil die Juni-Calls sowohl in der impliziten Volatilität als auch im Skew zu teuer sind.
- Der Beitrag der aus dem Geld liegenden Puts wird über den Verkauf des 30-Delta-Risk-Reversal auf QQQ gezeigt, also Put verkaufen, Call kaufen und delta-hedgen; die Ergebnisse stehen in Abbildung 11.8.
- Der Verkauf des 30-Delta-Risk-Reversal im zweiten Verfall der QQQ-Optionen erbrachte eine annualisierte durchschnittliche Wochenrendite von 13,5 Prozent, eine annualisierte Gesamtrendite von 22,2 Prozent, eine Sharpe Ratio von 0,69 und einen größten prozentualen Drawdown von 26,9 Prozent.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Bei einem aus dem Geld liegenden Put mit Delta minus 20, Vega 0,10 und einem Basisanstieg von 1,00 erwartet man ohne Skew einen Wertverlust von 0,20. Hebt die Skew-Verschiebung im Investment-Skew die implizite Volatilität um 0,5 Prozent, steigt der Wert um 0,05. Der Put fällt nur um 0,15, das angepasste Delta ist minus 15.
- Bei einem Basispreis nahe 100: plus 10 Juni-95-Puts (Delta minus 25), minus 10 Juni-105-Calls (plus 25) und plus 5 Basiskontrakte; oder minus 30 Dezember-90-Puts (minus 15), plus 30 Dezember-110-Calls (plus 15) und minus 9 Basiskontrakte.
- Liegt b üblicherweise zwischen 0,20 und 0,40, ist die Einheit oft 0,01. Mit Multiplikator 0,001 wird aus einer Erhöhung des ausgewiesenen b um 1 eine echte Erhöhung um 0,001. Fällt der Wert um 0,15 je Einheit b, ist die Schiefe-Sensitivität minus 0,15. Steigt er um 0,08 je Einheit c, ist die Kurtosis-Sensitivität 0,08.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-007-p115-p134|S. 115–134]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 102–107 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-008-p102-p107|S. 102–107]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 131–143 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-011-p131-p143|S. 131–143]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 230–231 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-023-p230-p231|S. 230–231]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 232 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-024-p232-p232|S. 232]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 233 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-025-p233-p233|S. 233]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 234 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-026-p234-p234|S. 234]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 285 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-049-p285-p285|S. 285]]

## Verwandte Themen
