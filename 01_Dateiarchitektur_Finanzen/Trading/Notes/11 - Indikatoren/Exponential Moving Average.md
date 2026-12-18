---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Trendindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Exponential Moving Average


## Kurzdefinition

- Ein EMA ist ein rekursiver Filter: Sein Output hängt nicht nur von den Inputdaten ab, sondern auch von früheren Werten des Outputs.

## Kernaussagen

- Die Mittellinie der Bollinger Bands ist ein Exponential Moving Average.
- Dieser Durchschnitt gilt als wahrer Wert oder Mean.
- Ein exponentieller gleitender Durchschnitt gewichtet neue Daten stärker und braucht keinen harten Cutoff. Es ist aber nicht klar, warum gerade der exponentielle Abfall der Gewichte optimal sein soll.
- Dieselbe Unschärfe gilt, wenn Mittel, Standardabweichung oder Hedge Ratio mit einem exponentiell gewichteten Schema statt mit einem harten Lookback geschätzt werden. Der Kalman-Filter vermeidet die willkürliche Wahl dieses Schemas.
- Andere Bezeichnungen für rekursive Filter sind Exponential-Moving-Average-Filter, Infinite-Impulse-Response-Filter (IIR), Ladder-Filter und autoregressive Filter.
- Rekursive Filter sind in manchen für das Trading genutzten Programmiersprachen schwer umzusetzen.
- In der Tabelle der Filterkoeffizienten nach Ehlers hat der EMA b0 = α, b1 = 0, b2 = 0, a0 = 1, a1 = −(1 − α) und a2 = 0.
- Viele Techniker nutzen exponentiell gewichtete Moving Averages, weil sie aktuelle Tage stärker gewichten als vergangene und den Trend so schneller erfassen.
- Trendtrader wollen definitionsgemäß long sein, wenn kurzer und langer Durchschnitt positiv sind, und setzen dafür häufig diese Gewichtung ein.
- Der MACD von Gerald Appel vergleicht exponentiell gewichtete Durchschnitte: die schnellere Linie ist die Differenz aus 12- und 26-Tage-EWMA, die langsamere ist die 9-Tage-EWMA, manchmal Signallinie genannt.
- Exponentielles Glätten dient der Prognose und der Trendschätzung und ist mit dem exponentiell gewichteten gleitenden Durchschnitt zur Volatilitätsprognose verwandt, siehe Abschnitt 4.4.1. Es setzt keine deterministische Saison voraus und nicht notwendig ein stationäres Modell.
- Die Prognose gewichtet die Beobachtungen vom jüngsten zum ältesten Wert mit α(1 − α) hoch i, wobei 0 < α < 1 ist; diese Gewichte summieren sich nahezu zu eins.
- Die Wahl von α ist subjektiv: je größer α, desto stärker wiegt die jüngste Beobachtung. Ein passendes α kann durch Validierung an verschiedenen Datensätzen bestimmt werden.
- Das Verfahren eignet sich schlecht für Renditereihen mit häufig wechselndem Vorzeichen und besser für nicht differenzierte Preis- oder Wertreihen.
- Obwohl es als modellfreie Prognose gilt, ist es die Prognose über den bedingten Erwartungswert für ein nichtstationäres ARIMA(0, 1, 1).
- Die EWMA-Prognose der quadrierten Volatilität folgt der Rekursion σ̂²_{t+1} = α X²_t + (1−α) σ̂²_t. Gleichwertig ist das Glättungsschema für die quadrierten Beobachtungen, P_t X²_{t+1} = α X²_t + (1−α) P_{t−1} X²_t.
- Der Vergleich mit der Einschritt-Rekursion des GARCH(1,1) legt nahe, EWMA als Schätzung über den bedingten Erwartungswert in einem IGARCH mit α0 = 0 zu lesen; diese Analogie ist mit Vorsicht zu gebrauchen.
- GARCH- und IGARCH-Modelle mit α0 = 0 sind nicht wohldefiniert, die Lösung der stochastischen Rekurrenz verschwindet, und IGARCH ist nicht kovarianzstationär.
- EWMA ist deshalb als sinnvoller modellfreier Zugang zur Volatilitätsprognose aufzufassen, der auf dem klassischen exponentiellen Glätten beruht.
- In der einfachsten bedingten Risikoschätzung schätzt EWMA die Volatilität σt+1, und der bedingte Mittelwert µt+1 wird auf null gesetzt, weil er weniger wichtig ist. Mit gaußschen Innovationen ist das im Wesentlichen RiskMetrics.
- Statt der Gauß-Annahme lassen sich die Verluste Lt−n+1, …, Lt durch die EWMA-Volatilitätsschätzungen teilen; aus den so gewonnenen Residuen schätzt man die Innovationsverteilung wie im zweistufigen GARCH-Verfahren.
- Die multivariate EWMA-Fortschreibung der bedingten Kovarianzmatrix ist Σ̂_{t+1} = α Xt Xt' + (1−α) Σ̂_t, mit kleinem positiven α, typischerweise von der Größenordnung 0,04.
- Diese Fortschreibung ist die Einschrittprognose der bedingten Kovarianz und eine einfache Alternative zur DVEC-Rekursion. Sie entspricht der Schätzung von Σt+1 durch eine gewichtete Summe vergangener Matrizen Xt−i Xt−i', deren Gewichte exponentiell abklingen: Σ̂_{t+1} = α mal der Summe von i = 0 bis n−1 von (1−α)^i Xt−i Xt−i'.
- Die multivariate Form ist das Analogon der univariaten EWMA-Gleichung für die quadrierte Volatilität.
- Der EWMA legt exponentiell abnehmende Gewichte auf die gesamte Datenhistorie: jüngere Daten beeinflussen die aktuelle Schätzung am stärksten, große Ereignisse in ferner Vergangenheit behalten aber Einfluss, anders als ein Fenster mit gleichen Gewichten.
- Die Prognosefunktion für k = 1, 2, 3 und weitere Schritte ist wie beim Moving Average eine Gerade, der Wert weicht aber ab.
- Berechnet wird der EWMA rekursiv als xt = λ mal xt−1 plus (1 minus λ) mal yt−1, wobei yt die Beobachtung zur Zeit t, xt die EWMA-Schätzung und λ der Diskontfaktor ist, mit 0 kleiner oder gleich λ kleiner oder gleich 1; λ bestimmt, wie schnell ältere Beobachtungen irrelevant werden.
- Für die Fortschreibung muss nur die aktuelle Prognose xt behalten werden, um sie mit der nächsten Beobachtung zu verbinden.
- Für gutartige Reihen entsprechen sich laut Tabelle MA(10) und EWMA(0,20), MA(30) und EWMA(0,09) sowie MA(60) und EWMA(0,04); EWMA(0,04) wurde per Auge an den 60-Tage-Durchschnitt des CAL–AMR-Spreads gelegt, ein formaler Minimal-mittlerer-Quadrat-Abstand wäre möglich gewesen.
- Die beiden Prognosen weichen nur dann spürbar voneinander ab, wenn sich die Rohreihe dramatisch ändert.
- Der EWMA ist als optimale Prognose eines integrierten Modells herleitbar und im Dynamic Linear Model als Sonderfall enthalten.
- Zur Bestimmung des zugrunde liegenden Trends vor einer möglichen Katastrophe liegt als erster Gedanke nahe, einen lokalen Durchschnitt mit einem exponentiell gewichteten gleitenden Durchschnitt zu verwenden, wie in Kapitel 3 empfohlen.
- Dabei wird ein Henne-Ei-Problem sichtbar: der lokale Durchschnitt, sei es dieser geglättete Durchschnitt oder eine andere Formulierung, wird verunreinigt.
- Ein lokales Mittel als EWMA wird kontaminiert, sobald die Katastrophenbewegung beginnt, und liefert dann nicht mehr die alte Steigung getrennt von der neuen.
- Eine brauchbare Steigung für die modifizierte Cuscore-Statistik ist die aus dem EWMA, der für die untersuchte Reihe gewöhnlich als sinnvoll gilt.
- Der EWMA unterschätzt eine real anhaltend trendende Reihe beharrlich, weil gleitende Durchschnitte, gewichtet oder nicht, keinen persistenten Trend projizieren.
- Nach der Steigungsänderung schrumpft die Cuscore-Abweichung von der Projektion des alten Trends, p minus q, auf die viel kleinere Abweichung zum EWMA, p minus r.
- Das Aktualisieren des lokalen Mittels nach der Steigungsänderung senkt die Empfindlichkeit des Cuscore, diese Änderung zu erkennen.
- Ein verzögertes lokales Mittel hebt den Beitrag nach der Änderung von p minus r auf p minus s, näher an p minus q, vergrößert aber auch die Beiträge vor der Änderung, sodass vorzeitige Signale häufig sein können.
- Die lokale Steigung im Anhang ist der Mittelwert der EWMA-Änderung über die jüngsten vier Perioden: β̂t gleich 0,25 mal (EWMA zum Zeitpunkt t minus EWMA zum Zeitpunkt t minus 4).
- Gleitende Durchschnitte helfen, Trends zu erkennen und zu folgen, führen in Trading Ranges aber zu Whipsaws.
- Mechanische Filter gegen Whipsaws sind selbstzerstörerisch: sie mindern Gewinne ebenso wie Verluste. Ein Beispiel verlangt zwei Schlüsse auf der anderen Seite des Durchschnitts oder ein Durchstoßen um einen festen Abstand. Filter verkleinern Verluste, nehmen dem Durchschnitt aber seine beste Eigenschaft, einen Trend früh zu erfassen.
- Ein steigender MA dient tendenziell als Boden unter den Preisen, ein fallender als Decke darüber; gekauft wird nahe einem steigenden MA, geshortet nahe einem fallenden.
- Elder nutzt zwei EMAs. Der längere zeigt den längerfristigen Wertkonsens, der kürzere den kürzerfristigen. Das Verhältnis hält er bei ungefähr zwei zu eins, zum Beispiel 26- und 13-Wochen-EMA auf dem Wochenchart oder 22- und 11-Tage-EMA auf dem Tageschart. Es gibt kein magisches Zahlenpaar; der Unterschied bleibt nahe 2:1.
- Dieselben Werte, etwa 26/13 oder 22/11, lassen sich in allen Zeitebenen verwenden: Woche, Tag und Intraday.
- Der Wert lebt in der Zone zwischen den zwei EMAs; diese Zone heißt Value Zone. Der schnelle EMA schmiegt sich enger an die Preise, der langsame bewegt sich langsamer und hilft, den Trend zu erkennen, während der schnelle die Grenze der Value Zone setzt.
- Gekauft wird in der Value Zone und nicht über dem Wert; geshortet wird erst nach einer Rally in die Value Zone und nicht im Preiseinbruch.
- Mit einem einzelnen Indikator oder auch nur einem Paar gleitender Durchschnitte lässt sich nicht erfolgreich handeln; Märkte sind dafür zu komplex. Nötig sind mehrere Indikatoren und mehr als eine Zeitebene.
- Wer den Wert definieren kann, zielt darauf, auf oder unter dem Wert zu kaufen und über dem Wert zu verkaufen.
- Neben dem einfachen gibt es gewichtete, exponentielle, verschobene und adaptive gleitende Durchschnitte. Jede Art soll bestimmte Probleme der anderen lösen und erzeugt eigene Probleme.
- Die Kreuzung exponentieller gleitender Durchschnitte funktioniert in der Theorie und auch, wenn Ein- und Ausstiege auf dem Chart eingezeichnet werden, aber nicht, wenn die Zahlen durchgerechnet werden.
- Der Indikator repaintet den Chart, zeichnet die Linien also nachträglich neu, und lässt die niedrigeren Timeframes außer Acht.
- Dieselbe Kreuzung berücksichtigt Gebühren und Slippage nicht, und beides kann sich beim Handel schnell summieren.
- Der Text sagt, dass dasselbe für jede andere Strategie gelten kann, nicht nur für die Kreuzung des exponentiellen gleitenden Durchschnitts.
- Der exponentielle gleitende Durchschnitt gehört zusammen mit dem Relative Strength Index zu den meistgenutzten Indikatoren im Handel.

## Funktionsweise

- Mit den Koeffizienten b0 = α, a0 = 1 und a1 = −(1 − α) wird die allgemeine Transferfunktion zu Output = α * Input + (1 − α) * Output[1]; das ist genau die Gleichung des EMA.
- Die Koeffizienten auf der rechten Seite der EMA-Gleichung summieren sich zu 1, sodass der Filter keinen Noise Gain hat.
- Der EMA ist ein Tiefpassfilter: Er lässt die niederfrequenten Anteile der Inputdaten durch und dämpft die höherfrequenten Anteile.
- Wird Alpha kleiner gewählt, kommen weniger der niederfrequenten Anteile durch und die hochfrequenten Anteile werden stärker gedämpft.
- Wird Alpha größer gewählt, glättet der EMA weniger, und mehr höherfrequente Anteile des Inputs gelangen in den Output.
- Die Transferfunktion des EMA hat keine Nullstellen und keine Polstellen.
- Ein EMA wird berechnet als ein Bruchteil des aktuellen Preises plus der komplementäre Bruchteil des EMA von vor einem Bar: EMA = α * Price + (1 − α) * EMA[1].
- Alpha kann einen Wert zwischen null und eins haben; die zweite Fraktion muss eins minus Alpha betragen, weil beide zusammen eins ergeben müssen.
- Auf einen Impuls antwortet der EMA mit der Folge 1, (1 − α), (1 − α)², (1 − α)³ bis (1 − α)^N; die Amplitude fällt exponentiell ab, daher der Name.
- Ein Teil jedes Inputs bleibt grundsätzlich in allen folgenden Berechnungen enthalten, auch wenn sein Beitrag verschwindend klein wird; deshalb gehört der EMA zu den Infinite-Impulse-Response-Filtern (IIR).
- Springt der Preis nach langer Zeit bei null auf 1 und bleibt dort, hat der EMA am ersten Bar den Wert α, am zweiten α + α * (1 − α), am dritten α + α * (1 − α) + α * (1 − α)² und nähert sich allmählich 1.
- Bei einem Stufensprung bringt der EWMA ohne Eingriff gegenüber dem Moving Average kaum einen Unterschied; der Vorteil entsteht erst durch Prognoseüberwachung und einen einmaligen Eingriff.
- Wird der Diskontfaktor für genau eine Periode erhöht, erhalten die jüngsten Spreadwerte mehr Gewicht, und die Prognosen zentrieren sich deutlich früher um das neue Niveau.
- Der Eingriffs-Diskontfaktor wird kalibriert, indem in einer Sammlung von Spreadhistorien die Stufensprünge isoliert und Diskontfaktoren so lange variiert werden, bis das Prognosemuster über alle Fälle hinreicht.
- Eine schaltende Regel erhöht den Diskontfaktor, sobald der Spread mehrere Tage in Folge mehr als eine mit EWMA geglättete lokale Standardabweichung vom Basis-EWMA entfernt liegt.
- Weil Katastrophenbewegungen fünf Zeitschritte nach Beginn identifiziert werden, schließt die Trendschätzung mindestens die fünf jüngsten Beobachtungen aus.
- Den EWMA um mehr als fünf Beobachtungen zu verzögern erhöht die Wahrscheinlichkeit, eine Katastrophe im Rauschen zu erkennen, wenn der Aufbau sanft ist.
- Ein Katalog identifizierter Katastrophenbewegungen in Preishistorien legt nahe, dass die meisten Bewegungen mit anschließend ökonomisch ausnutzbarer Rücknahme fünf Perioden nach Beginn identifizierbar sind.
- Ohne Rauschen zeigt die Vier-Perioden-Steigung aus dem EWMA nicht die Trägheit des EWMA-basierten Cuscore; schon bescheidenes Rauschen verschlechtert sie als Diagnostik erheblich.
- Die Empfindlichkeit dieser Steigungsschätzung ist größer bei längerem Fenster, wenn der zugrunde liegende Trend außer am betrachteten Punkt konstant ist.
- Beim Popcorn-Prozess wird der Prognosewert vernünftig als EWMA berechnet; anspruchsvollere Modellierer setzen zusätzlich lokale Trendkomponenten, abhängig von der Zeitskala.
- Qmm ist der Cuscore mit lokalem Mittel aus dem EWMA, Qmmlag der Cuscore mit verzögertem lokalem Mittel, Qb1 der Cuscore mit lokal geschätzter Steigung und Qb1lag der Cuscore mit der Steigung aus dem verzögerten lokalen Mittel.
- EMA ist heutiger Preis mal K plus gestriger EMA mal (1 minus K), mit K gleich 2 geteilt durch (N plus 1). N ist die vom Trader gewählte Zahl der Tage.
- Der EMA gewichtet die letzten Daten stärker und reagiert schneller als ein einfacher Durchschnitt. Alte Daten fallen nicht abrupt weg, sondern verklingen.
- Bei einem 10-Tage-EMA trägt der letzte Schluss 18 Prozent des Werts. Beim einfachen Durchschnitt sind alle Tage gleich.
- Ein enges Fenster reagiert früher auf neue Trends und erzeugt mehr Whipsaws. Ein Whipsaw ist die schnelle Umkehr eines Handelssignals. Ein weites Fenster hat weniger Whipsaws und verpasst Wendepunkte um einen größeren Abstand.
- Ein 10-Tage-EMA wird um zwei oder drei Tage nach hinten versetzt gezeichnet, weil er die letzten Daten stärker gewichtet. Die meisten Programme erlauben dieses Versetzen.
- Ein gleitender Durchschnitt ist der durchschnittliche Wertkonsens einer gewählten Periode, ein Kompositfoto des Mengenkonsenses; ein längerer verfolgt den längerfristigen Konsens, ein kürzerer den kürzerfristigen.
- Ein einfacher gleitender Durchschnitt wird richtig um die halbe Länge hinter den Preisen gezeichnet: ein 10-Tage-Durchschnitt gehört in die Mitte der 10-Tage-Periode, unter den 5. oder 6. Tag.
- Ein EMA gewichtet die jüngsten Daten stärker; ein 10-Tage-EMA wird um zwei oder drei Tage verzögert gezeichnet. Die meisten Programme erlauben das Verzögern.
- Gleitende Durchschnitte können außer auf Schlüssen auch auf dem Mittel aus Hoch und Tief beruhen, was für Daytrader nützlich sein kann.
- Ein gewichteter Durchschnitt (WMA) erlaubt beliebige Gewichte für beliebige Tage; WMAs sind so kompliziert, dass Trader besser EMAs nutzen.
- Gleitende Durchschnitte lassen sich auf Indikatoren ebenso anwenden wie auf Preise. Manche Trader nutzen einen 5-Tage-Durchschnitt des Volumens.
- Die Abwärtsumkehr des langsamen EMA markiert das Ende des Aufwärtstrends.
- Die ursprüngliche erste Leinwand des Triple Screen nutzte die Neigung des wöchentlichen MACD-Histogramms. Sie war sehr empfindlich und gab viele Signale. Später wechselte Elder auf die Neigung eines wöchentlichen exponentiellen gleitenden Durchschnitts als Hauptwerkzeug der Trendfolge auf langfristigen Charts.
- Das später erfundene Impulse-System verbindet die besten Züge beider Vorgänger. Es ist nicht ganz so sprunghaft wie das MACD-Histogramm, reagiert aber schneller als die Neigung eines EMA.
- Fast jede Rally wird von gelegentlichen Rücksetzern durchdrungen. Man misst, wie tief diese Rücksetzer unter den schnellen EMA fallen, am Tageschart der letzten vier bis sechs Wochen in einem Aufwärtstrend.
- Die durchschnittliche Durchdringung berechnen. Den EMA von gestern vom heutigen abziehen und diese Zahl zum heutigen EMA addieren: das schätzt, wo der EMA morgen wahrscheinlich steht. Die durchschnittliche Durchdringung von diesem geschätzten EMA abziehen und den Kaufauftrag dorthin legen.
- Die zweite Leinwand kann den 2-Tage-EMA des Force Index nutzen.
- Ein gutes Maß der Trägheit eines Handelsvehikels ist die Steigung seines schnellen EMA: steigend bullisch, fallend bärisch.
- Die Impulsfarbe entsteht aus der Kombination der EMA-Steigung mit der Steigung des MACD-Histogramms.
- Steigender EMA und steigendes MACD-Histogramm, besonders unter null, ergeben Grün. Fallender EMA und fallendes Histogramm, besonders über null, ergeben Rot. Laufen beide gegeneinander, ist der Balken blau und neutral, und nichts ist verboten.
- Wert liegt in der Zone zwischen einem kurzen und einem langen gleitenden Durchschnitt.
- Bei einem Paar aus zwei Durchschnitten ist der langsamere das Rückgrat des symmetrischen Kanals. Bei 13- und 26-Tage-EMAs laufen die Kanallinien parallel zum 26-Tage-EMA.
- Obere Kanallinie gleich EMA plus Kanalkoeffizient mal EMA. Untere Kanallinie gleich EMA minus Kanalkoeffizient mal EMA. Der Koeffizient ist gewöhnlich ein Prozentsatz des EMA-Niveaus.
- Begonnen wird mit 3 oder 5 Prozent des EMA, und die Werte werden angepasst, bis der Kanal ungefähr 95 Prozent aller Kursdaten der letzten 100 Bars enthält, auf einem Tageschart etwa fünf Monate.
- Volatile Märkte brauchen breitere Kanäle, ruhige engere. Billigere Aktien haben tendenziell höhere Koeffizienten als teure. Langfristige Charts brauchen breitere Kanäle. Als Faustregel sind die Wochenkoeffizienten doppelt so groß wie die Tageskoeffizienten.
- Ein EMA bildet den durchschnittlichen Wertekonsens in seinem Zeitfenster ab. Nahe am Durchschnitt ist der Markt fair bewertet, nahe der unteren Linie unterbewertet, an der oberen überbewertet.
- Der exponentielle gleitende Durchschnitt gewichtet die jüngsten Daten am stärksten und lässt nichts herausfallen.
- Ein exponentieller gleitender Durchschnitt von 0,1, etwa einem 20-Tage-Durchschnitt entsprechend, multipliziert den Kurs des aktuellen Tages mit 0,1 und addiert ihn zum Durchschnitt von gestern. Abgezogen wird nichts.
- Das Verfahren ist für die Rechnung praktisch und gibt den jüngsten Daten mehr Gewicht.
- Das EWMA für die Varianz lautet σ²_t = λ σ²_{t−1} + (1 − λ) r², Gleichung 4.1, mit λ zwischen null und eins.
- Ein niedrigeres λ legt weniger Gewicht auf die fernere Vergangenheit und mehr Gewicht auf die jüngste Beobachtung; üblich sind Werte zwischen 0,9 und 0,99.
- Die Prognosevarianz von morgen ist im EWMA dieselbe wie die für übermorgen und für alle späteren Tage.
- GARCH enthält das EWMA als Spezialfall: bei γ = 0, α = 1 − λ und β = λ ergibt sich das EWMA aus dem GARCH(1,1).

## Voraussetzungen


## Anwendung im Trading

- Ein Einstiegssignal für Zeitreihenmomentum ist, zu kaufen, wenn der Preis den N-Tage-Durchschnitt oder den exponentiellen gleitenden Durchschnitt überschreitet.
- Der S&P Diversified Trends Indicator geht einen Future long, wenn er über seinem exponentiellen gleitenden Durchschnitt liegt, und short, wenn er darunter liegt, mit monatlichem Rebalancing.
- Der Index umfasst 24 Futures; der Fonds RYMFX und der ETF WDTI bilden ihn ab.
- Nach Dever 2011 beträgt die Sharpe Ratio dieses Index von Januar 1988 bis Dezember 2010 1,3 bei einem maximalen Drawdown von minus 16,6 Prozent, gegenüber einer Sharpe Ratio von 0,61 und einem maximalen Drawdown von minus 50,96 Prozent des S&P 500 im selben Zeitraum.
- Seit der Finanzkrise 2008 ist die Leistung schlecht, und zum Zeitpunkt des Textes beträgt der Drawdown seit dem 5. Dezember 2008 minus 25,9 Prozent.
- Filter lassen sich hintereinanderschalten: Der Output eines Bandpassfilters kann zum Beispiel Input eines EMA mit einer anderen kritischen Periode sein, um die Daten weiter zu glätten.
- Lokale Lage und lokale Standardabweichung der AA-Reihe werden als exponentiell gewichteter gleitender Durchschnitt der jüngeren Vergangenheit geschätzt und ahmen so ein fortlaufendes Online-Verfahren nach.
- Im dargestellten AA-Beispiel beträgt das effektive Fenster 10 Börsentage, und die Lage ist der Median.
- Für das Paar FRE und SAI wird ein exponentiell gewichteter Durchschnitt für einen angenommenen Popcorn-Prozess mit beschränkter Trendkomponente verwendet. Einstiege Ende Februar hielten bis Ende April, Einstiege Anfang Juni bis Anfang Juli, beide mit erheblichen Verlusten. Ende Juli gab es einen schnellen profitablen Turnaround.
- Zur Trenderkennung werden exponentielle gleitende Durchschnitte den Trendlinien vorgezogen, weil Trendlinien stark subjektiv und selbsttäuschend sind.
- Ein EMA von 20 bis 30 Bars zeigt den Trend über die Richtung seiner Steigung. Hat er in einem Monat kein neues Hoch oder Tief erreicht, ist der Markt wahrscheinlich in einer Trading Range.
- Die Aufwärtsdrehung eines langsamen 22-Tage-EMA signalisiert die Umkehr nach oben, wenn neue Preisgipfel sie bestätigen. Die Abwärtsdrehung nach Fehlausbrüchen nach oben gibt ein Verkaufssignal.
- Ein Fehlausbruch nach unten zusammen mit der Aufwärtsdrehung des gleitenden Durchschnitts ist ein starkes Kaufsignal.
- Kurze Rücksetzer an einen steigenden 22-Tage-EMA sind Kaufgelegenheiten. Rücksetzer an einen fallenden Durchschnitt sind Gelegenheiten zum Shorten.
- Bei HES wurde der Short gedeckt, als die Preise knapp unter der Value Zone zwischen den zwei EMAs zu stocken schienen und die Indikatoren überverkauft wurden.
- Bei Wochenaufwärtstrend und fallendem Tagesoszillator liegt die Kauforder unter dem schnellen EMA des Tagescharts auf dem Niveau einer durchschnittlichen Abwärtsdurchdringung.
- Bei Wochenabwärtstrend und Rally des Tagesoszillators liegt die Short-Order über dem schnellen EMA des Tagescharts auf dem Niveau einer durchschnittlichen Aufwärtsdurchdringung.
- Der 30-Minuten-Chart von AMZN in Abbildung 39.4 nutzt einen 13-Bar-EMA zusammen mit dem MACD-Histogramm 12-26-9; der 5-Minuten-Chart nutzt einen 13-Bar-EMA, einen Kanal von 0,6 Prozent und einen 2-Bar-Force-Index.
- Abbildung 40.2 zeigt SSYS im Wochenchart mit 13- und 26-Wochen-EMAs, MACD-Histogramm 12-26-9 und dem Impulse-System.
- Eine Verbesserung verkauft Optionen nur, wenn der VIX unter seinem gleitenden Durchschnitt liegt, hier ein exponentiell gewichtetes Moving-Average-Modell mit Decay-Faktor 0,95.
- Mit diesem Filter fällt das Ergebnis deutlich besser aus; die Resultate zeigt Abbildung 11.7.
- Der Moving-Average-Filter übertrifft den Filter über das VIX-Niveau vor allem wegen der Ergebnisse vor 2004.
- Nach 2004 verdoppeln beide Strategien, der Moving-Average-Filter und der Niveaufilter, ihr Equity-Niveau.

## Regeln und Kriterien

- Aus einem akzeptablen Lag L lässt sich Alpha berechnen: α = 1 / (L + 1); bei drei Bars Lag ist α = 0,25.
- Über gleiche statische Lags entspricht ein EMA einem N-Bar-SMA mit α = 2 / (N + 1); diese Beziehung wird in den meisten Technische-Analyse-Büchern genannt.
- Ein EMA soll immer als EMA = α * Input + (1 − α) * EMA[1] geschrieben werden, um Rechenfehler bei der Auswertung des Bruchkoeffizienten zu vermeiden.
- Ehlers legt α als globale Variable an und schreibt die EMA-Gleichung vollständig in α aus, damit sich beide Terme sicher zu eins summieren.
- Die wichtigste Botschaft ist die Steigung. Steigt der EMA, wird long gehandelt und bei Rücksetzern nahe dem Durchschnitt gekauft. Fällt er, wird short gehandelt, wenn der Preis zum EMA rallyt. Liegt er flach und zappelt nur, wird nicht mit einer Trendfolgemethode gehandelt.
- Die Länge soll die Hälfte des dominanten Zyklus sein: ein 22-Tage-Zyklus legt einen 11-Tage-Durchschnitt nahe, ein 34-Tage-Zyklus einen 17-Tage-Durchschnitt. Zyklen ändern sich und verschwinden.
- Es gibt keine einzelne beste Fensterlänge. Gute Indikatoren sind robust und nicht zu empfindlich gegen kleine Parameteränderungen.
- Die meisten Trader nutzen einen EMA zwischen 10 und 30 Tagen. Kürzer als 8 Tage verfehlt er seinen Zweck als Trendfolgewerkzeug. 22 passt ungefähr zu den Handelstagen eines Monats, 26 ist die Hälfte der Handelswochen eines Jahres. Ein 200-Tage-Durchschnitt dient langfristigen Anlegern, die Haupttrends reiten.
- Ab einer zweistelligen Zahl von Märkten werden keine eigenen Parameter je Titel mehr gesetzt. Dieselben Parameter gelten für alle Durchschnitte desselben Zeitrahmens.
- Parameter werden nicht verändert, während nach Trades gesucht wird. Am Signal herumzudrehen nimmt dem Indikator die Objektivität.
- Der Durchschnitt kann auch auf den Mittelwert aus Hoch und Tief statt auf den Schluss gelegt werden. Das kann Daytradern nützen.
- Der 2-Tage-EMA des Force Index gibt Kaufsignale, wenn er unter seine Nulllinie fällt, solange er nicht auf ein neues Mehrwochentief fällt, und nur bei aufwärts gerichtetem Wochentrend.
- Bei abwärts gerichtetem Wochentrend gibt er Short-Signale, wenn er über seine Mittellinie rallyt, solange er nicht auf ein neues Mehrwochenhoch steigt.
- Die Durchdringungsregeln gelten für Käufe im Aufwärtstrend. Für Shorts im Abwärtstrend sind sie umzukehren. Abwärtstrends bewegen sich tendenziell doppelt so schnell wie Aufwärtstrends.
- Händler und Risikomanager wählen den Glättungsparameter λ beim EWMA gewöhnlich willkürlich.
- Diese willkürliche Wahl entspricht der willkürlichen Fensterlänge bei der Schluss-zu-Schluss-Volatilität und ist der übliche Umgang, wenn zu wenig Daten für eine Schätzung vorliegen.

## Risiken und Grenzen

- Der Durchschnitt beruht nur auf dem Preis und zeigt die Wanderung des Means unvollständig.
- Ein häufiger Programmierfehler ist, für α zum Beispiel 0,2 und für (1 − α) eine andere Zahl wie 0,9 einzusetzen; summieren sich die Terme nicht zu eins, liefert der rekursive Algorithmus sprunghafte Ergebnisse oder kann den Computer sogar abstürzen lassen.
- Die Lags eines SMA und seines EMA-Äquivalents sind nur bei der Frequenz null gleich.
- Obwohl die statischen Lags übereinstimmen, liegt die kritische Periode des EMA nicht an derselben Stelle wie die des SMA; ein besserer Wert für α ergibt sich aus der Transferfunktion des EMA.
- Ein Weighted Moving Average hat im Durchlassbereich mehr Lag als der entsprechende EMA.
- Wie groß ein Spread sein muss, um einen Niveauwechsel anzuzeigen, darf nicht aus Normalverteilungs-Wahrscheinlichkeiten gelesen werden: drei Standardabweichungen träten normal bei 0,2 Prozent der Zeit auf, Spreads sind aber typischerweise nicht normalverteilt.
- Stattdessen wird das Histogramm der Tagesspreads mit der Normaldichte verglichen, die an Stichprobenmittel und Stichprobenvarianz angepasst ist, und die Güte in den Rändern und in der Mitte geprüft.
- Der nachlaufende Blick dieses Modells ist bei fallender Volatilität und sich änderndem lokalem Mittel von Vorteil. Passt sich die Volatilitätsprognose langsam an, entstehen Opportunitätskosten in Form entgangener Gewinne, auch wenn ein unverändertes lokales Mittel Volatilitätsänderungen sonst nicht zum Problem macht.
- Wandert das lokale Mittel des Spreads anhaltend schneller, als das Modell folgen kann, ist der Ausstieg bei erwarteter Rendite null relativ zum Einstieg schlecht.
- Bei verrauschten Kursdaten wird das Unterscheiden einer Änderung nach dem Übergang von rauschfreien Archetypen nahezu hoffnungslos.
- Das Produkt der zwei trägen Schätzer, Q̂b, kommt bei rauschfreien Daten den theoretischen Benchmarks nahe, weil größere Abweichungen vom nachhängenden EWMA mit einer nach der Änderung größeren geschätzten Steigung multipliziert werden.
- Mechanische Filter, etwa zwei Schlüsse jenseits des Durchschnitts oder ein Mindestdurchstoß, senken Verluste und Gewinne zugleich und nehmen dem Durchschnitt die frühe Ankopplung an den Trend.
- Der EMA hilft, Trends zu erkennen und zu folgen, führt in Trading Ranges aber zu Whipsaws.
- Das EWMA glättet einen einmaligen Sprung nur, damit die Prognose stetig aussieht; war das Ereignis ein Ausreißer, ist es besser, ihn aus der Prognose auszuschließen oder seinen Beitrag bewusst zu gewichten.
- Ein Gewinnsprung ist ein einzelnes abnormales Ereignis; es folgt am nächsten Tag keine kleinere Gewinnmeldung und am Tag danach eine noch kleinere, deshalb ist ein exponentieller Abklang dafür keine sachliche Abbildung.
- Das EWMA ignoriert, dass Volatilität mean-reverting ist, und berücksichtigt den Kontext der jüngsten Messung nicht.
- Das Ergebnis des VIX-Filters mit gleitendem Durchschnitt ist erheblich weniger robust als der bloße Filter über das Niveau des VIX.
- Die Turbulenz von 2008 lässt sich mit fast jeder Wahl des gleitenden Durchschnitts vergleichsweise einfach vermeiden.
- Phasen, in denen der VIX in einer Spanne oszilliert, etwa von 2000 bis 2003, sind mit diesem Durchschnitt nicht einfach zu handhaben.
- Das Potenzial für Curve Fitting bei diesem Moving-Average-Filter ist erheblich.

## Beispiele

- Beim CAL–AMR-Sprung vom 7. September blieb eine Long-Wette unter einem Popcorn-Prozess bis zum 11. Oktober mit 11 Dollar Mark-to-Market-Verlust offen; nach Erhöhung des Diskontfaktors wurde sie am 21. September geschlossen, und neue Wetten vom 27. September bis 2. Oktober sowie vom 8. bis 10. Oktober brachten zusammen 3,64 Dollar.
- Am BP–RD-Spread entspricht ein EWMA mit Diskontfaktor 0,09 einem Moving Average von etwa 25 Tagen, außer bei starken Änderungen, wo der Moving Average der Anpassung hinterherhinkt; der einfache EWMA folgt der Niveauänderung von 4 Dollar im ersten Quartal 2003 langsam, der schaltende EWMA schneller bei den Verschiebungen im Februar, April, Juni und Ende Juli 2003.
- Im Facebook-Chart bestätigte der fallende 22-Tage-EMA den Abwärtstrend aus drei tieferen Tiefs und zwei tieferen Hochs. Seine Drehung nach oben fiel mit neuen Preisgipfeln zusammen.
- Im Monatschart von Ford werden ein 26- und ein 13-Monats-EMA zusammen mit dem Impulse-System, Autoenvelope, den MACD-Linien, dem MACD-Histogramm 12-26-9 und dem Force Index als 13-Monats-EMA mit ATR-Kanälen gezeigt.
- Im Tageschart von HES liegen ein 26- und ein 13-Tage-EMA in einem 4-Prozent-Envelope.
- Unter dem Tageschart des S&P 500 liegen ein 26- und ein 13-Tage-EMA zusammen mit Autoenvelope und dem täglichen NH-NL.
- Abbildung 39.1 zeigt Gold weekly mit 26- und 13-EMAs und dem MACD-Histogramm 12-26-9. Abbildung 39.2 zeigt Gold daily mit 26- und 13-EMAs und dem 2-Tage-Force-Index.
- Im Beispiel fielen die Preise an vier Gelegenheiten unter ihren schnellen, rot gezeichneten EMA. Die durchschnittliche Abwärtsdurchdringung betrug 9,60 Dollar. Am rechten Rand stand der 13-Tage-EMA bei 1.266 Dollar, und der Kaufauftrag bei einem Panikverkauf sollte ungefähr 9 Dollar unter dem letzten EMA-Stand liegen.
- Diese Rechnung kann täglich wiederholt werden, bis sich die Gelegenheit ergibt, tief zu kaufen. Das ist ein ruhigerer Weg, als davonlaufenden Preisen hinterherzujagen.
- Autoenvelope zeichnet für jedes Vehikel und jede Zeitebene automatisch passende Kanäle und liegt auf den elder-disks. Abbildung 41.1 zeigt Euro-Futures mit 26- und 13-Tage-EMAs, Impulse-System und Autoenvelope.
- Die Bollinger-Schritte in diesem Text beginnen mit einem 21-Tage-EMA. Abbildung 41.2 nutzt für RSOL einen 21-Tage-EMA, Abbildung 41.3 für SIX einen 6-Prozent-Kanal um 26- und 13-Tage-EMAs.
- Die einfachste Prognose, das Moving Window, setzt die nächsten N Tage gleich den letzten N; eine über 30 Tage mit 20 Prozent gemessene Volatilität wird damit zur Prognose für die nächsten 30 Tage.
- Ein großer Kurssprung bleibt N Tage in dieser Schätzung und fällt dann abrupt heraus; Abbildung 4.1 zeigt das 30-Tage-Fenster der Schluss-zu-Schluss-Volatilität von True Religion Apparel (TRLG) vom 20. Juni 2006 bis zum 7. Mai 2007.

## Unterschiedliche Quellenpositionen

- In den Key Points des Kapitels steht für den EMA-Koeffizienten, der einem N-Bar-SMA entspricht, α = 2 / (N − 1), während die Herleitung im Text α = 2 / (N + 1) ergibt.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 120–139 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-010-p120-p139|S. 120–139]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 12–25 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-002-p012-p025|S. 12–25]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 26–34 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-003-p026-p034|S. 26–34]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-005-p077-p096|S. 77–96]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 153–172 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-009-p153-p172|S. 153–172]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 172–191 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-010-p172-p191|S. 172–191]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-009-p153-p172|S. 153–172]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-005-p077-p096|S. 77–96]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-007-p115-p134|S. 115–134]]
- The New Trading For a Living.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-010-p172-p191|S. 172–191]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 229 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-022-p229-p229|S. 229]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 96–115 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-006-p096-p115|S. 96–115]]

## Verwandte Themen
