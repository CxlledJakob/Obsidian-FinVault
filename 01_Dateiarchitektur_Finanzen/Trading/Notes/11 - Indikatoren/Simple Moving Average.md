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

# Simple Moving Average


## Kurzdefinition

- Ein Simple Moving Average ist der Durchschnittspreis eines handelbaren Instruments über einen festgelegten Zeitraum.
- In den Simple Moving Average geht gewöhnlich der Schlusskurs der vergangenen x Bars ein.
- Die Lookback-Periode ist die Zahl der Bars, aus denen dieser gleitende Durchschnitt berechnet wird.
- Ein einfacher gleitender Durchschnitt behandelt alle Daten gleich. Ein gewichteter und ein exponentieller gewichten die Daten nach vorn.
- Ein gleitender Durchschnitt glättet Preisschwankungen, um den zugrunde liegenden Richtungstrend zu zeigen.

## Kernaussagen

- Neuronale Netze konnten Kauf- und Verkaufssignale einfacher Moving-Average-Regeln zu nichtlinearen Modellen verbinden, die auf dem Dow Jones Average von 1897 bis 1988 gute Prognoseleistung zeigten.
- Beobachtet wird, dass ein Aktienindex wie der Dow-Jones-Durchschnitt oder der S&P 500 nach einem Anstieg über seinen 200-Tage-Durchschnitt über die nächsten mehreren Monate in der Regel weiter zulegt; das wird als probabilistische Verallgemeinerung eingeordnet.
- Die Hypothese 200-H lautet, dass Aufwärtsdurchbrüche des 200-Tage-Durchschnitts durch den DJIA im Durchschnitt über die nächsten drei Monate profitable Long-Positionen erzeugen.
- Die Nullhypothese Null-200 lautet, dass Aufwärtsdurchbrüche eines 200-Tage-Durchschnitts über die folgenden drei Monate keine Gewinne erzeugen.
- Jeder gleitende Durchschnitt, jeder Kanal und jeder Indikator beruht auf historischen Preisdaten, kann nur darstellen, was geschehen ist oder wie die aktuelle Position zur Lookback-Periode steht, hat für sich wenig Vorhersagewert und ist immer ein nachlaufender Indikator der Trendposition, nie ein führender für die wahrscheinliche Zukunft.
- Kreuzungen gleitender Durchschnitte sind berüchtigt für falsche Trendumkehrsignale.
- Gleitende Durchschnitte können den Trend auf historischen Daten zeigen, alarmieren aber nicht zuverlässig auf die Anfangsstadien eines neuen Trends oder darauf, ob ein Trend in der Endphase ist; sie erkennen einen etablierten Trend gewöhnlich lange nach dem optimalen Einstieg.
- Eine Kreuzung gleitender Durchschnitte allein taugt wenig, die wahrscheinliche Trendrichtung einer künftigen Periode zu erkennen; Preisumkehren fallen immer wieder nicht mit diesen Signalen zusammen.
- Die langsame Linie der meisten Zwei-Linien-Momentum-Indikatoren ist gewöhnlich ein gleitender Durchschnitt der schnellen Linie, die gewöhnlich die Rohdaten ist.
- Eine Momentum-Kreuzung ähnelt einer Kreuzung gleitender Durchschnitte, betrifft aber die Indikatorwerte und nicht die Preisdaten selbst.
- In der linearen Mean-Reversion haben gleitender Durchschnitt und gleitende Standardabweichung einen Lookback gleich der Halbwertszeit. Bei 20 Tagen Halbwertszeit wäre ein Lookback von 5 Tagen unpassend; ein kleines Vielfaches der Halbwertszeit ist oft nahe optimal.
- Der gleitende Durchschnitt wird trotz der Annahme eines festen Mittels benutzt, weil sich der Mittelwert durch Wirtschaft oder Unternehmensführung langsam ändern kann.
- Bollinger-Mittel und Bollinger-Standardabweichung werden über einen Lookback berechnet, der frei optimiert oder gleich der Halbwertszeit der Mean Reversion gesetzt wird.
- Ein kurzes gleitendes Fenster lässt den Durchschnitt sprunghaft springen, wenn der älteste Bar durch den neuesten ersetzt wird. Dieselbe Sprungstelle trifft die gleitende Standardabweichung und eine im Fenster geschätzte Hedge Ratio.
- Der GLD-USO-Lookback für die dynamische Hedge Ratio und den Z-Score ist 20 Handelstage und mit Wissen im Nachhinein nahe optimal gewählt. Dieselbe Fensterlänge gilt für die Ratio USO/GLD; die ersten 20 Beobachtungen werden entfernt, damit das Testset mit den Spread-Strategien übereinstimmt.
- Die VX-Kalenderspread-Strategie berechnet den gleitenden Durchschnitt des Verhältnisses Back zu Front mit einem Lookback von 15 Tagen, zusammen mit den Standardabweichungen über dasselbe Fenster.
- SMA-Filter sind ein Spezialfall der Moving-Average-Filter, bei dem alle Filterkoeffizienten denselben Wert haben.
- Moving-Average-Filter sind nichtrekursive Filter, auch Finite-Impulse-Response-Filter (FIR), Tapped-Delay-Line-Filter oder Transversalfilter genannt.
- Der SMA ist ein Tiefpassfilter: Niedrige Frequenzen nahe null passieren fast ungedämpft, höhere Frequenzen werden geblockt.
- Die Transferfunktion eines Vier-Bar-SMA ist ein Polynom dritten Grades mit einer reellen und zwei komplementären imaginären Nullstellen.
- Der Vier-Bar-SMA hat eine Nullstelle genau bei der Nyquist-Frequenz von 0,5 Zyklen pro Bar (Periode von zwei Bars) und löscht diese höchstmögliche Frequenz vollständig aus.
- Der Vier-Bar-SMA hat eine zweite Nullstelle bei der Frequenz 0,25, was einer Periode von vier Bars entspricht.
- Ein SMA ist eine Kleinste-Quadrate-Bestanpassung an die Daten: Minimiert man die Summe der quadrierten Abweichungen von einer Geraden, ist der Achsenabschnitt b genau der Durchschnitt der Datenpunkte, zumindest wenn der Lag des Filters außer Acht bleibt.
- Ein N-Bar-SMA hat bei allen Frequenzen einen Lag von (N − 1) / 2 Bars.
- Die kritische Periode eines SMA ist näherungsweise doppelt so lang wie seine Länge.
- Der Vorteil gleitender Durchschnitte ist, dass sie sehr einfach zu berechnen sind; ihr Nachteil ist, dass sie für den Preis des Lags nur wenig glätten.
- Die Impulsantwort eines SMA ist endlich, weil der Filter nur Output liefert, solange der Impuls im Fenster liegt; der SMA ist daher ein Spezialfall eines Finite-Impulse-Response-Filters (FIR).
- Werden beim SMA mit geradem Grad das erste und letzte Element halbiert, ist eine doppelte Nullstelle der Transferfunktion bei der Nyquist-Frequenz garantiert; ein fünfelementiger SMA hat dann die Koeffizienten [0.5 1 1 1 0.5] / 4.
- Der fünfelementige modifizierte SMA behält die Nullstelle bei der Vier-Bar-Periode und erhöht die minimale Dämpfung zwischen den beiden Nullstellen auf −20 dB, also 10 Prozent der Input-Amplitude.
- Diese bessere Filterung kostet nur einen halben Bar zusätzliche Verzögerung, weil der Filter von vier auf fünf Elemente wächst.
- Ein fünf-Bar-SMA hat eine Cutoff-Periode von etwa 10 Bars und zwei Bars Lag; ein SuperSmoother mit 10 Bars Cutoff hat höchstens etwa 1,5 Bars Lag, und der Unterschied wächst bei längeren Cutoff-Perioden.
- Gartley schrieb 1935 über gleitende Durchschnitte. William Gordon (1968) half, den 200-Tage-Durchschnitt zu popularisieren.
- Auf Daten von 1897 bis 1967 erzeugte nach Gordon der Kauf von Aktien, wenn der DJIA über seinem 200-Tage-Durchschnitt lag, die siebenfache Rendite der Zeiten, in denen der DJIA darunter lag.
- Seit 2002 stellt Jeremy Siegel den 200-Tage-Durchschnitt in Stocks for the Long Run als Filter zur Senkung der Volatilität vor.
- Faber (2007) setzt den 200-Tage-Durchschnitt in einen äquivalenten Zehnmonatsdurchschnitt um: Long, solange der Preis darüber liegt, Ausstieg, wenn er darunter fällt. Das verringert die Zahl der Trades und die Whipsaw-Verluste eines täglichen Durchschnitts.
- Brock et al. (1992), Siegel (2014) und Faber (2007) räumen ein, dass 10 Monate beziehungsweise 200 Tage historisch die populärste Länge unter Praktikern war. Vor den Studien wurden vermutlich viele Längen getestet, was Data-Mining-Bedenken weckt.
- Fabers Aufsatz A Quantitative Approach to Tactical Asset Allocation hat in seiner Kategorie auf SSRN die meisten Downloads, regte weitere Arbeiten und das Buch von Faber und Richardson (2009) an, und eine Reihe von Praktikern übernahm den Zehnmonatsdurchschnitt.
- Am S&P 500 von 1974 bis 2013, außerhalb der Aktien in US-Aggregate-Bonds, waren Zehnmonatsdurchschnitt, Zwölfmonatsdurchschnitt und zwölfmonatiges absolutes Momentum in den Ergebnissen sehr ähnlich.
- Der Zehnmonatsdurchschnitt war 74 Prozent der Zeit in Aktien und hatte 49 Trades, also 1,2 pro Jahr. Absolutes Momentum war 70 Prozent der Zeit in Aktien, mit 31 Trades oder 0,83 pro Jahr, und hatte niedrigere Transaktionskosten. Tabelle 9.1 enthält diese Kosten nicht.
- Gleitende Durchschnitte und absolutes Momentum versuchen beide, Trends durch Rauschreduktion zu erkennen. Durchschnitte glätten das Rauschen durch Mittelung, absolutes Momentum vergleicht zwei Zeitpunkte im Abstand von zwölf Monaten.
- Ein Moving Average ist ein Durchschnitt vergangener Handelstage.
- Ein 50-Tage-Simple-Moving-Average ist das arithmetische Mittel der vergangenen 50 Tage.
- Gleitende Durchschnitte geben ein quantitativeres Bild des Trends und zeigen Einstiege an.
- Ein Moving Average ist ein Durchschnitt vergangener Handelstage; ein 50-Tage-Simple-Moving-Average ist das arithmetische Mittel der vergangenen 50 Tage.
- Gleitende Durchschnitte geben ein quantitativeres Bild des Trends und zeigen Ein- und Ausstiegspunkte; für einen Trendtrader sind sie ein wesentlicher Strategieteil.
- Sie werden typischerweise in mindestens zwei Zeiträumen genutzt, einem kürzeren und einem längeren; die meisten verwenden zwei oder drei gleichzeitig.
- Der kürzere Durchschnitt ändert sich schneller, weil er weniger Datenpunkte hat, sodass eine Trendänderung früher sichtbar wird.
- Der längere Durchschnitt zeigt den allgemeinen Trend statt der kürzeren Änderungen.
- Eine der häufigsten Kombinationen ist der 50- und der 200-Tage-Durchschnitt.
- Kreuzt in einem Aufwärtstrend der kürzere Durchschnitt über den längeren, gilt der Markt typischerweise als bullisch; kreuzt der kürzere unter den längeren, gilt das Umgekehrte.
- Eine weitere Methode liest die Richtung beider Durchschnitte: sind beide positiv, ist man long im Trend.
- Viele Techniker nutzen exponentiell gewichtete Durchschnitte, die aktuelle Tage stärker gewichten, um den Trend schneller zu erfassen.
- Weit verbreitete Prognosetechniken glätten die Datenreihe. Glätten nimmt die scheinbar zufälligen Schwankungen heraus, macht zugrunde liegende Trends besser quantifizierbar und erlaubt Prognosen über n Perioden.
- Eindimensionale Glätter sind typischerweise einfache oder exponentielle gleitende Durchschnitte.
- Eindimensionale Glätter sind typischerweise einfache oder exponentielle gleitende Durchschnitte. Glätten nimmt die scheinbar zufälligen Schwankungen heraus, macht Trends quantifizierbar und erlaubt Prognosen über n Perioden.
- Der Moving Average mittelt ein festes Fenster mit gleichen Gewichten; seine Prognosefunktion für künftige Schritte ist eine Gerade, deren Wert der aktuell geschätzte lokale Mittelwert ist.
- Dieser Mittelwert ist der Punktforecast für jede künftige Periode, nicht die Behauptung, der Spread treffe den Mittelwert; die Werte sollen um ihn zentriert liegen, und wie nah diese Zukunft ist, bleibt offen.
- Auch der Moving Average lässt sich rekursiv schreiben und braucht dafür nur zwei gespeicherte Größen, nicht das ganze Fenster.
- Für gutartige Reihen liegen MA(10), MA(30) und MA(60) nahe bei EWMA mit Diskontfaktor 0,20, 0,09 und 0,04; die beiden Prognosen trennen sich spürbar nur, wenn die Rohreihe dramatisch springt.
- Bei starken Änderungen hinkt der Moving Average der EWMA-Anpassung hinterher: ein EWMA mit Diskontfaktor 0,09 entspricht sonst einem Durchschnitt von etwa 25 Tagen.
- Prognoseüberwachung und Anpassung sind auch mit dem Moving Average möglich, praktisch aber umständlicher als der einmalige Eingriffs-Diskontfaktor des EWMA.
- Liegen absolute Preisreihe und Relative-Stärke-Reihe unter ihren langfristigen gleitenden Durchschnitten, spricht das im Beispiel gegen den Kauf des Länder-ETF, zusammen mit einem bärischen langfristigen KST des absoluten Preises und fallender relativer Aktion.
- Ein Schluss, der den Preis über seinen gleitenden Durchschnitt und über die Abwärtstrendlinie hebt, gibt eine vernünftige Chance auf steigende Preise. Im Beispiel lag die Marke bei 19,50 Dollar.
- Gleitende-Durchschnitts-Strategien, wie sie die Handelspresse oft anpreist, sind nicht besonders robust.
- Seit 1980 lag der durchschnittliche Gewinn der nächsten 200 Tage im S&P 500 bei 8,68 Prozent, wenn über dem 200-Tage-Durchschnitt gehandelt wurde, und bei 7,32 Prozent darunter.
- Das ist kein großer Unterschied und kaum ein Grund, allein wegen eines Bruchs unter den 200-Tage-Durchschnitt die Strategie auf bärisch zu drehen.
- Rennie Yang blendet den NYSE TICK aus und plottet nur seinen 20-Perioden-Durchschnitt; hält dieser Durchschnitt über null, überwiegt allgemein die Kaufkraft, unter null der Verkaufsdruck, und das sollte jeder Daytrader kennen.
- Ein einfacher Mittelwert über die ersten zehn Perioden lässt sich zur gleitenden Form machen, indem die Formel zeilenweise nach unten kopiert wird und sich mit jedem neuen Wert aktualisiert.
- Die Kontextvariable ist 1, wenn der aktuelle Schluss über dem einfachen 20-Tage-Durchschnitt liegt, und 0 sonst; die angegebene Formel prüft, ob E22 größer ist als der Mittelwert von E3 bis E21.
- Ein gleitender Durchschnitt als interessierende Variable verkürzt die Stichprobe, weil die ersten Werte keinen Durchschnitt haben; das ist bei der gewünschten Stichprobengröße einzurechnen, im Beispiel entfallen die Zeilen, für die der 20-Tage-Durchschnitt noch nicht existiert.
- Nach einem Aufwärtstag über diesem 20-Tage-Durchschnitt betrug die durchschnittliche Änderung des nächsten Tages im Cash-S&P 500 minus 0,04 Prozent, darunter minus 0,18 Prozent.
- Der Unterschied ist suggestiv und kein alleiniger Grund für eine Handelshypothese, etwa Stärke in einem breiteren Abwärtstrend zu shorten.
- Ob der Markt deutlich über oder unter einem gleitenden Durchschnitt liegt, gehört zu den Merkmalen, die den aktuellen Markt besonders machen und an denen nach einer Edge gesucht wird.
- Eine weitere Codierung markiert mit 1, ob der aktuelle Tag der höchste Preis der letzten 20 Perioden ist, und mit 0 sonst, um die Folgerenditen in diesem Kontext zu prüfen.
- Jeder Preis ist ein momentaner Wertekonsens der Teilnehmer. Ein gleitender Durchschnitt ist der durchschnittliche Wertekonsens während seines Zeitfensters.
- Handelt eine Aktie über ihrem gleitenden Durchschnitt, liegt der aktuelle Konsens über dem Durchschnitt und ist bullisch. Handelt sie darunter, liegt er unter dem Durchschnitt und ist bärisch.
- Trendet der Markt höher, wächst der Anteil der Aktien über ihren gleitenden Durchschnitten. In einem breiten Abwärtstrend schrumpft diese Zahl.
- Einfache gleitende Durchschnitte gelten wegen ihrer mathematischen Konstruktion als nachlaufender Indikator, obwohl Händler sie ausgiebig nutzen, um Trends zu erkennen. Diese Grenze beschäftigt technische Analysten seit Jahrzehnten. Die Forschung zur Lag-Verringerung hat einen stetigen Strom von Abwandlungen hervorgebracht, ausführlich in Kapitel 8.
- An Wendepunkten reagieren sie langsam. Klassische Systeme steigen oft mehrere Tage nach der Richtungsänderung ein und aus, geben Gewinne zurück und können Gewinntrades in Verlierer drehen.
- Von allen Abwandlungen kommt der verschobene Durchschnitt dem Gewünschten am nächsten, weil er versucht, den Durchschnitt in einen vorauseilenden Indikator zu verwandeln. Seine Schwäche ist die Annahme, der künftige Wert sei identisch mit dem heute berechneten Wert.
- Durchschnitte tatsächlich vorherzusagen behält die Glättung und beseitigt den Lag vollständig.
- VantagePoint prognostiziert Trends, indem es Durchschnitte bis zu 4 Tage im Voraus vorhersagt. Ein Netz sagt den 5-Tage-Durchschnitt der Schlüsse 2 Tage im Voraus, ein anderes den 10-Tage-Durchschnitt der Schlüsse 4 Tage im Voraus. Diese Prognosen bestimmen die Trendrichtung.
- Der 200-Tage-Durchschnitt trennt große Aufwärtstrends von großen Abwärtstrends. Ein deutlicher Fall darunter warnt, dass ein großer Rückgang begonnen hat.
- Dreht der 200-Tage-Durchschnitt selbst nach unten, warnt das gewöhnlich vor einem ernsthafteren Rückgang. Beim S&P 500 geschah das im vierten Quartal 2000, nachdem der Index in der zweiten Jahreshälfte tief darunter gefallen war.
- Der CRB-Index stieg im April 2002 über seinen 200-Tage-Durchschnitt und zeigte damit, dass der Rohstofftrend nach oben drehte. Der gleichzeitige Dollarabbruch gab dem Signal mehr Gewicht.
- Der 200-Tage-Durchschnitt ist der Durchschnitt der Schlusskurse der letzten 200 Tage und die Grenzlinie zwischen großen Aufwärts- und Abwärtstrends.
- Eine Aktie unter dieser Linie gilt als in einem großen Abwärtstrend. Alle US-Aktienindizes fielen im vierten Quartal 2007 darunter, die meisten NYSE-Aktien schon früher.
- Der Anteil der NYSE-Aktien über dem 200-Tage-Durchschnitt warnt über 80 Prozent vor einem gefährlich überdehnten Markt. Unter 40 Prozent ist ein Bärenmarktsignal. Die erste Hälfte 2007 lag über 80 Prozent, der August 2007 unter 40 Prozent.
- Im Oktober 2007 machte der NYSE-Index ein neues Hoch, während nur zwei Drittel der Aktien noch über dem 200-Tage-Durchschnitt und damit in Aufwärtstrends waren.

## Funktionsweise

- Ein Fünf-Tage-Durchschnitt addiert die Schlusskurse der letzten fünf Tage und teilt durch fünf.
- Auch bei einem Hurst-Exponenten zwischen 0 und 0,5 steigt die Varianz mit der Zeit, nur langsamer als bei einem geometrischen Random Walk; der gleitende Durchschnitt passt sich an und nimmt Gewinne schneller mit.
- Der gleitende Durchschnitt ist ein Operator für variable Schwellen und wird bei Zeitreihen mit Trends eingesetzt, großen und lang anhaltenden Niveauänderungen, bei denen feste Schwellen unpraktisch sind.
- Die Moving-Average-Cross-Regel signalisiert, wenn die Zeitreihe von einer Seite ihres gleitenden Durchschnitts auf die andere wechselt; oberhalb ist die Ausgabe +1, sonst −1.
- Bei einer einzigen Schwelle, dem gleitenden Durchschnitt, sind die beiden Zustände darüber und darunter gegenseitig ausschließend und erschöpfend, sodass die Signale nicht im Konflikt stehen können.
- Das Verhältnis einer Zeitreihe zu ihrem gleitenden Durchschnitt erzeugt eine stationäre Version der ursprünglichen Reihe.
- Liegt die Zeitreihe über ihrem gleitenden Durchschnitt, setzt die traditionelle Cross-Regel die Ausgabe auf +1, sonst auf −1.
- Die inverse Cross-Regel setzt −1, wenn die Reihe über dem Durchschnitt liegt, und +1, wenn sie darunter liegt.
- Die Bandregel legt ein oberes und ein unteres Band um den Durchschnitt; +1 gilt vom Aufwärtsdurchstoß des oberen Bandes bis zum Abwärtsdurchstoß des unteren Bandes, der −1 setzt.
- Aus Sicht der technischen Analyse lassen sich durch positives Feedback entstandene Trends als Kaskade immer unempfindlicherer Trendfolge-Signale lesen. Eine Anfangsbewegung löst das empfindlichste Signal aus, etwa ein sehr kurzfristiges Crossover gleitender Durchschnitte.
- Die dadurch ausgelösten Transaktionen schieben die Preise weit genug, um ein etwas weniger empfindliches Trendsignal auszulösen, etwa einen mittelfristigen gleitenden Durchschnitt, das wiederum noch unempfindlichere Signale auslöst.
- In der Fallstudie wird der gleitende Durchschnitt zum Glätten verwendet. Der Kanalausbruch identifiziert Trends; der Durchschnitt kann Trends ebenfalls identifizieren, dient hier aber der Glättung.
- Der gleitende Durchschnitt klärt Trends, indem er hochfrequente, kurzperiodische Schwankungen herausfiltert und niederfrequente, langperiodische Anteile durchlässt. Er funktioniert als Tiefpassfilter.
- Die Ausgabe ist im Wesentlichen der Trend der ursprünglichen Zeitreihe, wobei die hochfrequenten Schwingungen um den Trend entfernt sind. In der Abbildung ist der Durchschnitt zentriert, verzögert um das 0,5-Fache der Periode minus 1.
- Die Glättung entsteht durch Mittelung der Werte in einem gleitenden Datenfenster, der Rückschau. Das beseitigt Schwankungen oder senkt ihre Amplitude, wenn ihre Dauer gleich oder kürzer als die Dauer der Rückschau ist.
- Ein 10-Tage-Durchschnitt senkt die Amplitude von Schwankungen, deren Abstand von Hoch zu Hoch oder von Tief zu Tief unter 10 Tagen liegt, und beseitigt eine Schwankung vollständig, deren Dauer genau 10 Tage beträgt.
- Der Nutzen der Glättung hat einen Preis, die Verzögerung. Schwankungen des Rohpreises, die in der geglätteten Fassung erscheinen, erfahren eine Verzögerung. Ein Tief im Rohpreis erzeugt ein Tief im Durchschnitt erst an einem späteren Datum.
- Das Ausmaß der Verzögerung hängt von der Länge der Rückschau ab. Eine längere Rückschau erzeugt mehr Glättung und mehr Verzögerung.
- Der Moving-Average-Operator der Indicator Scripting Language verlangt zwei Argumente, die Datenreihe und die Zahl der Perioden im Look-back: Moving Average Indicator gleich MA(input series, N).
- Figur 8.8 nennt neben dem einfachen Durchschnitt den linear gewichteten Durchschnitt: Indicator gleich MA oder LMA(Time Series, n), jeweils mit zwei Argumenten.
- Verschachteln macht den Ausgang eines Operators zum Argument des nächsten; die 60-Tage-Kanalnormierung eines 10-Tage-Durchschnitts des Dow Jones Transportation Index ist Indicator gleich CN[MA(DJTA, 10), 60].
- Die Extremwert-Regeln glätten jede Eingabe zuerst mit einem viertägigen linear gewichteten Durchschnitt, auch Reihen, die wie der 30-Tage-Durchschnitt des Negative Volume schon geglättet sind.
- Von den Preis-Volumen-Funktionen wurden gleitende Durchschnitte über 10 und 30 Tage gebaut, darunter On-Balance Volume, Accumulation Distribution, Money Flow, Negative Volume und Positive Volume.
- Ein gleitender Durchschnitt einer Preis-Volumen-Funktion ist stationär und ohne Trend und bleibt nahe null, weil nur das Look-back zählt und die Tageswerte beide Vorzeichen haben.
- Gleitende Durchschnitte gehören mit Moving-Average-Bändern, Channel Breakout und Alexander-Filtern, auch Zickzack-Filter genannt, zu den am weitesten verbreiteten objektiven Indikatoren der Trendrichtung.
- Es gibt intelligentere und sparsamere Suchverfahren, als jede mögliche Kombination zu testen, darunter die Suche mit genetischen Algorithmen, Simulated Annealing und gradientenbasierte geführte Suche.
- Die langsame Linie eines Indikators ist gewöhnlich nur ein gleitender Durchschnitt der schnellen Linie und reagiert langsamer auf Momentumänderungen.
- Der MACD misst die Differenz zwischen zwei gleitenden Durchschnitten.
- Ein Balken auf der anderen Seite der MACD-Mittellinie bedeutet, dass der schnellere gleitende Durchschnitt den langsameren nach oben oder unten gekreuzt hat.
- Graham und Dodd bilden das zyklisch bereinigte Kurs-Gewinn-Verhältnis mit einem gleitenden Durchschnitt der Gewinne von mindestens fünf, vorzugsweise sieben oder zehn Jahren, nicht mit einer einzigen Trailing-Gewinnzahl.
- Das Graham-und-Dodd-Verhältnis teilt den aktuellen Kurs durch den zehnjährigen Durchschnitt der ausgewiesenen Gewinne.
- Ein einfacher gleitender Durchschnitt der Vergangenheit wird einer aufwendigen Trendschätzung vorgezogen. Graham hatte keine verlässlichen Aktienwertberechnungen gesehen, die über einfache Arithmetik oder die elementarste Algebra hinausgingen.
- Fehlt eine volle Gewinnhistorie, wird der Durchschnitt auf dem längsten verfügbaren Zeitraum gerechnet.
- Der Output eines Vier-Bar-SMA ist ein Viertel des jüngsten Preises plus je ein Viertel der um einen, zwei und drei Bars verzögerten Werte; die Transferfunktion lautet Output/Input = 1/4 + Z^−1/4 + Z^−2/4 + Z^−3/4.
- Die Werte 1/4 heißen Filterkoeffizienten; sie summieren sich zu 1, sodass das Verhältnis von Output zu Input bei konstantem Input 1 ist.
- Für einen N-Bar-SMA lautet die Transferfunktion im Frequenzbereich H(f) = Sin(πNf) / (N * Sin(πf)), wobei f die Frequenz relativ zur Abtastfrequenz ist.
- Als nichtrekursiver Filter mit symmetrischen Koeffizienten hat ein SMA bei allen Frequenzen dieselbe Verzögerung, und zwar genau den halben Grad des Transfer-Polynoms.
- Beim SMA sind alle Koeffizienten gleich eins geteilt durch die Zahl der Elemente; rückt die Zeit um einen Bar vor, fällt der Anteil des ältesten Werts weg und der Anteil des neuesten kommt hinzu.
- Der SMA lässt sich auch als Fenster sehen, das über einen festen Datenstrom geschoben wird; nur die Werte im Fenster werden gemittelt.
- Die kritische Periode ist die Frequenz, bei der die Output-Leistung halb so groß ist wie die Input-Leistung, also die Output-Amplitude 0,707 beträgt.
- Die erste Nullstelle der Transferfunktion liegt bei f = 1 / N; weitere Nullstellen liegen dort, wo das Argument im Zähler ein ganzzahliges Vielfaches von π ist.
- Das erste Maximum im Sperrbereich hat eine Dämpfung von etwa 2 / (3π) oder −13,3 dB, das nächste von 2 / (5π) oder −17,8 dB.
- Der vierelementige SMA [1 1 1 1] / 4 hat eine kritische Frequenz von etwa 0,1 Zyklen pro Bar, was einer Zyklusperiode von 10 Bars entspricht.
- Zwischen der Zwei-Bar- und der Vier-Bar-Periode steigt die Dämpfung des vierelementigen SMA auf etwa −12 dB, die Output-Amplitude beträgt dann etwa 25 Prozent der Input-Amplitude.
- Der sechselementige SMA [1 1 1 1 1 1] / 6 eliminiert Zwei-, Drei- und Fünf-Bar-Perioden vollständig; seine kritische Periode liegt bei 13,7 Bars.
- Beim sechselementigen SMA ändert sich die Dämpfung zwischen den Nullstellen gegenüber dem vierelementigen nicht nach der Nummer der Nebenkeule und steigt von Keule zu Keule nur leicht.
- Ein symmetrisch gewichteter Filter [1 2 2 1] / 6 eliminiert statt Zwei- und Vier-Bar- die Zwei- und Drei-Bar-Perioden und dämpft zwischen den Nullstellen mit mindestens −25 dB, hat aber eine kürzere kritische Periode von 7,4 Bars.
- Je kürzer die Zeitspanne, desto empfindlicher der Durchschnitt. Je länger die Zeitspanne, desto bedeutsamer das Signal.
- Ein zentrierter Durchschnitt bildet Trendwechsel genauer ab und löst Signale weniger rechtzeitig aus. Ein nicht zentrierter löst Kauf und Verkauf aus, wenn der Preis ihn kreuzt.
- Richtungswechsel des Durchschnitts sind bedeutsamer als Kreuzungen und weniger rechtzeitig.
- Der einfache Durchschnitt ist die Summe der Preise P1 bis PN geteilt durch N. P ist der gemittelte Preis, N die vom Trader gewählte Zahl der Tage.
- Schlüsse von 19, 21 und 20 ergeben einen 3-Tage-Durchschnitt von 20. Schließt der vierte Tag bei 22, steigt der 3-Tage-Durchschnitt auf 21, den Durchschnitt der letzten drei Tage.
- Er ändert sich zweimal je Preis: einmal, wenn der neue Preis hereinkommt, und noch einmal, wenn der alte Preis am Ende des Fensters herausfällt. Der zweite Sprung hat mit dem aktuellen Markt nichts zu tun.
- Fällt ein hoher Altpreis aus einem 10-Tage-Fenster, taucht der Durchschnitt ab, auch wenn der Titel nur zwischen 80 und 90 pendelt und der alte Ausreißer bei 105 lag. Bei 10 Tagen ist jeder Tag 10 Prozent des Werts, bei 200 Tagen nur 0,5 Prozent, deshalb trifft der Ausfall kurze Durchschnitte härter.
- Richtig gezeichnet liegt ein einfacher Durchschnitt um die halbe Länge zurück. Ein 10-Tage-Durchschnitt gehört in die Mitte der zehn Tage, unter den fünften oder sechsten Tag.
- Der Indikator Aktien über dem 50-Tage-MA erfasst alle an der New York Stock Exchange, der American Exchange und der NASDAQ gehandelten Aktien und zeichnet den Prozentanteil als Linie zwischen 0 und 100 Prozent.
- Theoretisch wäre der höchste Wert 100 Prozent und der niedrigste 0 Prozent. In der Praxis schwingen nur außergewöhnliche Bewegungen nahe 90 oder 10 Prozent. Normalerweise toppt er nahe 75 Prozent und bildet Böden nahe 25 Prozent.
- Elder zeichnet Referenzlinien bei 75 und 25 Prozent und sucht die Marktwende, wenn der Indikator sich diesen Niveaus nähert.
- Die Signale entstehen nicht durch das Erreichen bestimmter Niveaus, sondern durch die Umkehr in ihrer Nähe. Ein Top ist vollendet, wenn er auf oder über die obere Linie steigt und dann darunter sinkt. Ein Boden ist gebildet, wenn er unter oder nahe die untere Linie fällt und dann nach oben dreht.
- Ein typisches System kreuzt zwei Durchschnitte oder Preis und Durchschnitt. Donchian nutzt 5 Tage gegen 20 Tage für Ein- und Ausstieg.
- Die Länge lässt sich je Markt testen, um Wendungen zu erfassen und den Lag zu senken. Preisfilter, Sensitivitätsbänder und ein dritter Durchschnitt gehörten zu ProfitTaker. Weitere verbreitete Mittel sind Bollinger-Bänder und die Kombination aus 4, 9 und 18 Tagen.
- Vorverarbeitete Eingaben können Differenzen, Verhältnisse und gleitende Durchschnitte von Eröffnung, Hoch, Tief, Schluss, Volumen und Open Interest sein.
- Der gleitende Durchschnitt ersetzt die Kurse der letzten X Tage durch eine Zahl, die Summe dieser Kurse geteilt durch die Zahl der Tage. Am nächsten Tag fällt der Kurs von vor X Tagen heraus, der neue Kurs kommt dazu, und es wird wieder geteilt.
- Viele Tage ergeben einen langsamen Durchschnitt, wenige Tage einen schnellen. Ein Markt muss nicht viele Tage steigen, damit der Kurs über seinem 5-Tage-Durchschnitt liegt.
- Der einfache Durchschnitt gibt dem Tag, der herausfällt, dasselbe Gewicht wie dem jüngsten Tag. Gewichtete Durchschnitte geben jüngeren Daten mehr Gewicht, entweder dem letzten Tag extra oder jedem Tag ein eigenes Gewicht.
- Ein Beispiel eines 10-Tage-gewichteten Durchschnitts multipliziert den entferntesten Tag mit 1, den nächsten mit 2, den dritten mit 3 und so weiter. Der Text hält das wahrscheinlich für Unsinn: Komplexe Rechnungen machen den Handel nicht leichter.
- Weil ein gleitender Durchschnitt oft sehr nah an den Kursen liegt, kommen Signale zu schnell. Verschobene Durchschnitte werden um eine Zahl von Tagen in die Zukunft gerückt, damit ein Signal seltener zum Sägezahn wird.
- Beim Kreuz zweier Durchschnitte ist der Ausstieg ein Umkehrsignal: Kreuzt der kurze den langen, während man in der Position ist, ist das zugleich der Stop aus der laufenden Position und der Einstieg in die Gegenrichtung. Das Problem solcher Systeme ist, dass man immer im Markt ist und oft sägezahnartig getroffen wird.
- Bei R. C. Allens drei Durchschnitten kommt der Einstieg, wenn beide kürzeren den langen gekreuzt haben, der kürzeste also oben oder unten liegt. Der Stop kommt, wenn der kürzeste den mittleren kreuzt. Ein Umkehrsignal in den Short kommt erst, wenn kurzer und mittlerer Durchschnitt beide den langen kreuzen.
- LeBeau und Lucas testeten jede Kombination von Kreuzungen gleitender Durchschnitte, die sie sich vorstellen konnten. Alle funktionierten in Trendmärkten recht gut, scheiterten in Seitwärtsmärkten, und keine war viel besser als ein Zufallseinstieg.
- Bei drei Kerzen mit den Schlüssen 2, 4 und 6 ist der MA3 (2+4+6)/3 = 4.
- Für die ersten zwei Kerzen lässt sich ein MA3 nicht berechnen, weil dafür drei Schlüsse fehlen.
- Ist auf dem Vierstundenchart nach 30 Minuten der laufende Schluss 8, wird der MA3 (4+6+8)/3 = 6, und die Linie läuft vom Wert 4 an der dritten Kerze zum Wert 6 und mit jeder neuen Kerze weiter.
- Fällt dieser Schluss zum Kerzenende auf 2, wird der MA3 auf (4+6+2)/3 = 4 umgezeichnet und liefert während der vier Stunden bei jedem Blick andere Werte.
- Er heißt nachlaufend, weil er nur auf vergangenen Preisen beruht und auf den Schluss der aktuellen Kerze warten muss, um den richtigen Wert zu zeigen.
- Ein längerer Durchschnitt, zum Beispiel MA250, hinkt stärker, weil er mehr Vergangenheit nutzt.
- Dieser stärkere Nachlauf kann große Bewegungen hervorheben und kleinere übergehen, und er ist nicht unbedingt schlecht.
- TradingView glättet die Linie zusätzlich, nimmt Rauschen heraus und vermeidet abrupte Sprünge von einem Wert zum nächsten.
- Im Beispiel ist der kurze einfache gleitende Durchschnitt der Close über 9 Kerzen und der lange der Close über 21 Kerzen.
- Der Indikator Private MA Cross liegt nicht als Overlay und setzt Kreuze auf den Schnitt von MA 9 und MA 21. Die Alert-Bedingung heißt Enter trade.

## Voraussetzungen


## Anwendung im Trading

- Im Buy-on-Gap muss der Eröffnungskurs über dem 20-Tage-Durchschnitt der Schlusskurse liegen; im Code ist der Look-back 20 und der Durchschnitt um einen Tag verschoben.
- Ein Kurs über einem langfristigen gleitenden Durchschnitt zieht Verkaufsdruck größerer Akteure wie Long-only-Fonds an.
- In der SPY-Komponenten-Arbitrage ist der Look-back für den gleitenden Durchschnitt und die Standardabweichung des Portfoliomarktwerts auf 5 fixiert, mit dem Vorteil des Hindsight.
- Im Währungspaar und im AUD.CAD-Beispiel werden gleitender Durchschnitt und Standardabweichung mit einem Look-back von 20 Tagen berechnet.
- Beim CL-Kalender-Spread wird der Look-back des gleitenden Durchschnitts von γ auf die gerundete Halbwertszeit gesetzt, etwa 36 Tage.
- Die lineare Mean-Reversion-Strategie auf dem VX-Kalenderspread verwendet einen Lookback von 15 Tagen für den gleitenden Durchschnitt und die Standardabweichungen.
- Die Beispielregel MA50 verwendet einen 50-Tage-Durchschnitt des S&P 500. Liegt der Schlusskurs darüber, wird eine Long-Position gehalten, sonst eine Short-Position.
- Geprüft wird, ob diese Durchschnittsregel auf trendbereinigten Daten eine erwartete Rendite größer als null hat. Null ist die Rendite, die ohne Vorhersagekraft erwartet wird.
- Eine sinnvolle höhere Benchmark für die Behauptung, eine überlegene Fassung der Double-Moving-Average-Crossover-Regel sei entwickelt worden, wäre die Leistung einer herkömmlichen Fassung dieser Regel.
- Hsu und Kuan nennen als Thema komplexer linearer Regeln unter anderem alle Regeln, die auf einem gleitenden Durchschnitt des On-Balance Volume beruhen, neben allen Regeln auf Channel Breakouts.
- Das Kreuz zweier gleitender Durchschnitte ist eines der fünf getesteten Trendfolge-Systeme, neben Channel-Breakout, zwei Momentum-Fassungen und MACD gegen die Signallinie.
- Der gleitende Durchschnitt gehört zu den Zeitreihenoperatoren, zusammen mit gleitender Kanalnormalisierung, Ausbruchskanälen und gleitenden Steigungen.
- Buy-on-Gap verlangt, dass der Eröffnungskurs über dem 20-Tage-Durchschnitt der Schlusskurse liegt. Im Code ist der Lookback 20 und der Durchschnitt um einen Tag verschoben.
- Dieser Durchschnitt wirkt als Momentum-Filter: Titel über einem langfristigen Mittel ziehen Verkaufsdruck länger orientierter Long-only-Fonds an, und nur wenig gefallene Aktien kehren eher um.
- Die Short-Variante verlangt einen Gap nach oben um eine Standardabweichung bei einem Open, der noch unter dem 20-Tage-Durchschnitt liegt.
- Im SPY-Backtest sind gleitender Durchschnitt und gleitende Standardabweichung des Log-Marktwerts auf einen Lookback von 5 fixiert, mit dem Vorteil des Rückblicks.
- Die beiden Währungsbeispiele nutzen einen Lookback von 20 Tagen für den gleitenden Durchschnitt. Auf AUD.CAD ist das Signal der Schluss minus diesem Durchschnitt.
- Die Hedge Ratio im ungleichen Paar kommt nicht aus diesen 20 Tagen, sondern aus einem Johansen-Fenster von 250 Tagen. Die 20 Tage bleiben für Mittel und Standardabweichung.
- Beim CL-Kalenderspread werden gleitender Durchschnitt und gleitende Standardabweichung der Rollrendite mit einem Lookback gleich der gerundeten Halbwertszeit berechnet, etwa 36 Tage.
- Ehlers empfiehlt die Fensterberechnung, weil die schrittweise Berechnung fehlschlägt, wenn die Länge des Durchschnitts über den Datensatz variiert, etwa bei Anpassung an Volatilität oder an eine gemessene Zyklusperiode.
- Eine Aufgabe verlangt, mit einem 20-Tage-Simple-Moving-Average den Aktienkurs drei Perioden im Voraus für drei frei gewählte börsennotierte Aktien zu prognostizieren.
- Nach drei Tagen ist der tatsächliche Kurs festzuhalten und daraus MAE, RMSE und MAPE der Prognosen zu berechnen.
- Erreicht der Indikator ein Extrem über 75 oder unter 25 Prozent und läuft dann von diesem Niveau weg, hat der Zwischenfristtrend einen wahrscheinlichen Wendepunkt erreicht. Dreht er nach oben, ist das ein Kauf für den ganzen Markt. Dreht er nach unten, ein Verkauf.
- Auf dem Wochenchart hilft er, Zwischenwenden zu fangen, die mehrere Wochen bis mehrere Monate dauern. Täglich muss man ihn nicht ansehen. Er kann zur Wochenend-Hausaufgabe gehören.
- Die Tops sind tendenziell breit, die Böden schärfer.
- Ein langsamer gleitender Durchschnitt läuft hinter einem gerichteten Kurs her und kann als Trailing Stop dienen. Die Periodenzahl muss bestimmt werden. Ein 200-Tage-Durchschnitt hätte einen in den drei Jahren 1995 bis 1997 im Aktienmarkt gehalten und signifikante Gewinne erlaubt.
- Als Trailing Stops kommen einfache, exponentielle, verschobene und adaptive Durchschnitte in Frage.
- Ein Channel-Breakout-Stop kann der Ausstieg sein, wenn nach einem Einstieg auf einem neuen 40-Tage-Hoch ein neues Tief der letzten 10 Tage entsteht. Er gibt dem Kurs viel Raum und liegt gut jenseits des Rauschens, gibt aber viel Gewinn zurück, weil er zugleich Worst-Case-Schutzstop und Gewinnausstieg ist.
- Pandas-Tests der besten Kreuzung auf BTCUSD über mehrere Zeitebenen fanden Zahlen, die auf keinem YouTube-Kanal stehen, weil die Tests die Börsengebühren einbezogen und nicht die visuelle Rundung des Charts.
- Diese Zahlen waren korrekt und zeigten sich auf dem Chart nicht; beim Handel ist alles doppelt zu testen.
- Eine Prognose bestätigt der Autor gewöhnlich aus mindestens drei Indikatorenkategorien, die einander wenig beeinflussen.
- Für die Trendbestimmung werden unter anderem Kreuze und Lücken gleitender Durchschnitte genannt, neben ADX, Hidden Markov Models und dem Hurst-Exponenten.
- Auf großen Tokens werden Strategien mit gleitenden Durchschnitten und Preisumkehr getestet, auf mittleren Tokens Unterstützung und Widerstand, auf kleinen Tokens Momentum und die Bull Flag.

## Regeln und Kriterien

- Der Lookback von gleitendem Durchschnitt und gleitender Standardabweichung kann gleich der Halbwertszeit der Mean Reversion gesetzt werden.
- Bei einer Halbwertszeit von 20 Tagen soll kein Lookback von 5 Tagen verwendet werden; ein kleines Vielfaches der Halbwertszeit ist oft nahe am Optimum und erspart die Optimierung des freien Parameters.
- Der Mittelwert kann sich langsam ändern, etwa durch die Wirtschaft oder das Unternehmensmanagement, deshalb wird ein gleitender statt ein fester Durchschnitt verwendet.
- Der Lookback des gleitenden Durchschnitts des Portfoliopreises wird auf die gerundete Halbwertszeit gesetzt.
- Dieser Lookback ist eine Eigenschaft der Preisreihe und kein an der Strategie optimierter Parameter.
- Ist 200-H wahr, dann ist ein Backtest profitabel; diese Profitabilität beweist 200-H nicht, weil das die Bejahung des Nachsatzes wäre.
- Ist der Backtest nicht profitabel, ist der Schluss gültig, dass 200-H falsch ist.
- Ist Null-200 wahr, dann ist der Backtest nicht profitabel; ist er es doch, ist Null-200 falsch und nach dem Satz vom ausgeschlossenen Dritten 200-H wahr, weil es kein Drittes gibt.
- Der MLM-Index wendet eine Crossover-Strategie mit einem 12-Monats-Durchschnitt auf 25 Rohstoffmärkte an. Die Monatsrenditen sind bis in die 1960er Jahre zurückgerechnet.
- Am Ende jedes Monats wird der Preis des Nearby-Futures jedes Marktes mit seinem 12-Monats-Durchschnitt verglichen. Liegt der Preis über dem Durchschnitt, wird im nächsten Monat eine Long-Position gehalten. Liegt er darunter, wird eine Short-Position gehalten.
- Der Index nimmt kein spezialisiertes Wissen über ein komplexes Prognosemodell an. Täte er das, könnte er nicht legitim ein Benchmark-Index heißen, dessen Funktion ist, die Rendite einer Anlageklasse ohne besonderes Können zu schätzen.
- Die Verzögerung eines einfachen gleitenden Durchschnitts, der jedem Element im Fenster gleiches Gewicht gibt, beträgt (n minus 1) durch 2. Die Ausgabe eines 11-Tage-Durchschnitts hat eine Verzögerung von 5 Tagen.
- Trendumkehren in der Eingabereihe, die lang genug sind, um im Durchschnitt zu erscheinen, zeigen sich dann erst 5 Tage später.
- Es gibt viele Arten gleitender Durchschnitte, vom einfachen mit gleichem Gewicht bis zu aufwendigen Glättungen mit komplexen Gewichtsfunktionen. Der Nutzen komplexer Gewichte ist bessere Filterleistung, weniger Verzögerung bei gegebenem Glättungsgrad.
- Nach Ehlers beträgt die Verzögerung eines linear gewichteten Durchschnitts mit Rückschau von n Tagen (n minus 1) durch 3, verglichen mit (n minus 1) durch 2 beim einfachen Durchschnitt.
- Ein linear gewichteter Durchschnitt über 10 Tage hat damit eine Verzögerung von 3 Tagen, ein einfacher Durchschnitt derselben Spanne eine von 4,5 Tagen.
- Die lineare Gewichtung gibt dem jüngsten Datenpunkt das Gewicht n und senkt das Gewicht um eins für jeden älteren Tag. Die Summe der Gewichte wird zum Divisor.
- Die Fallstudie verwendet einen linear gewichteten Vier-Tage-Durchschnitt, um Indikatoren zu glätten, die signalisieren, wenn der Indikator eine kritische Schwelle kreuzt. Die Rechnung ist 4 mal der aktuelle Preis plus 3 mal der Preis einen Tag zuvor plus 2 mal der Preis zwei Tage zuvor plus 1 mal der Preis drei Tage zuvor, geteilt durch 10.
- In der Skriptsprache wird ein Durchschnittsindikator als Operator MA mit der Eingabereihe und der Periodenzahl N angegeben. Ehlers behandelt in zwei Büchern digitale Filter, die für die technische Analyse relevant sind.
- Die Möglichkeit, dass die Zeitreihe gleich dem gleitenden Durchschnitt ist, wird beseitigt, indem der gleitende Durchschnitt mit höherer Genauigkeit berechnet wird als das Preisniveau.
- Ein Diffusionsindikator wendet dieselbe Regel, etwa ein Kreuz des gleitenden Durchschnitts, auf alle Reihen eines Universums an, zum Beispiel alle NYSE-Aktien, und stuft jede Reihe nach ihrer Lage zum eigenen gleitenden Durchschnitt als Aufwärts- oder Abwärtstrend ein.
- Der Wert des Diffusionsindikators ist der Prozentsatz der Zeitreihen im Aufwärtstrend und ist auf die Spanne 0 bis 100 beschränkt.
- Eine Regel aus zwei gleitenden Durchschnitten hat eine Bedingung und zwei Parameter. Die Bedingung lautet: Liegt der kurzfristige gleitende Durchschnitt über dem langfristigen, wird eine Long-Position gehalten, sonst eine Short-Position.
- Die zwei Parameter sind die Look-back-Spannen des kurzfristigen und des langfristigen gleitenden Durchschnitts.
- Ein einfacher gleitender Durchschnitt wird zentriert, indem der Durchschnittswert in die Mitte des Datenfensters eingetragen wird.
- Ist N die Zahl der Perioden des Durchschnitts, wird der Durchschnitt so eingetragen, dass er einem um (n − 1)/2 Datenpunkte verzögerten Wert entspricht.
- Die verlässlichste Kreuzung entsteht unter sonst gleichen Bedingungen, wenn der Durchschnitt relativ flach liegt.
- Die 3-Prozent-Crossover-Regel passt eher zu einer Zeitspanne von 40 Wochen als zu 10 Tagen, 10 Wochen oder 120 Stunden.
- Ein 10-Tage-SMA zusammen mit einem 25-Tage-SMA ist eine brauchbare Paarung. 10 und 11 Tage, 3 und 65 Wochen sowie 30 und 31 Stunden sind zu eng oder zu weit auseinander und praktisch nicht brauchbar.
- Drei Durchschnitte deutlich verschiedener Zeitspannen, die zusammenlaufen, zeigen ein Gleichgewicht von Käufern und Verkäufern und einen Preis, der vor einer relativ großen Bewegung in eine der beiden Richtungen steht.
- Einen Durchschnitt vorzuziehen, senkt die Zahl der Whipsaws, und ein Teil der Signale kommt weniger rechtzeitig. Sorgfältig gewählte Zeitspanne und Vorziehperiode machen das zu einem guten Ansatz.
- Werden eine Trendlinie und der gleitende Durchschnitt ungefähr gleichzeitig durchstoßen, verstärken sich beide Ereignisse.
- Ned Davis ergänzte den 200-Tage-Durchschnitt der großen Aktienindizes, um den Primärtrend kalt und nüchtern zu bestimmen.
- Abbildung 1.6 setzt einen Bullenmarkt, wenn drei große Marktindizes über ihrem jeweiligen steigenden 200-Tage-Durchschnitt liegen, und einen Bärenmarkt, wenn drei große Indizes unter ihrem jeweiligen fallenden 200-Tage-Durchschnitt liegen.
- Ned Davis trat für den 200-Tage-Durchschnitt als kaltes, nüchternes Urteil des Marktes ein.
- Die von Harvey Krow geänderte Moving-Average-Regel des Primary Trend Projector: Bullenmarkt, wenn mindestens zwei der drei Dow-Durchschnitte, Industrie, Transport und Versorger, über ihren steigenden 200-Tage-Linien liegen, und umgekehrt für Bärenmärkte. Alles dazwischen ist ein Trading-Range-Signal. Dieselben Regeln gelten für NASDAQ, S&P 500 und Dow Industrials.
- Weitere Bestätigung eines Bullenmarkts: NASDAQ und S&P 500 liegen beide über ihrem jeweiligen steigenden 200-Tage-Durchschnitt, zusätzlich zum gemeinsamen Aufwärtstanz.
- Die Bullenbestätigung verlangt zusätzlich zum gemeinsamen Aufwärtszickzack von S&P 500 und NASDAQ, dass mindestens zwei von drei Standarddurchschnitten über ihren steigenden 200-Tage-Linien liegen. Die Bärenbestätigung verlangt mindestens zwei von drei unter ihren fallenden 200-Tage-Linien.
- Das Entscheidungsformular erfasst für S&P 500, NASDAQ und DJIA, ob der Index über oder unter dem 200-Tage-Durchschnitt liegt und ob dieser steigt, flach ist oder fällt.
- Viele Aktienmarktbeobachter nutzen Ein-Jahres-Durchschnitte für den Gesamttrend. Nach anhaltendem Anstieg soll der Kurs klar über dem Ein-Jahres-Durchschnitt liegen. Fällt er darunter, nehmen manche an, die Kursrichtung habe sich geändert.
- Colby und Meyers fanden in ihrer Encyclopedia of Technical Market Indicators, dass Kaufen beim Kreuzen über den Ein-Jahres-Durchschnitt und Verkaufen beim Kreuzen darunter eine Buy-and-Hold-Strategie mit großem Abstand schlug.
- Donchian ging long, wenn der 5-Tage-Durchschnitt über den 20-Tage-Durchschnitt kreuzte, und drehte auf short, wenn der 5-Tage-Durchschnitt unter den 20-Tage-Durchschnitt kreuzte. Das funktioniert in reinen Trendmärkten und wird in der Konsolidierung fortlaufend sägezahnartig getroffen, weil Märkte nur etwa 15 Prozent der Zeit trendeten und 85 Prozent konsolidieren.
- R. C. Allen popularisierte Anfang der 1970er Jahre den 4-, 9- und 18-Tage-Durchschnitt. Eingestiegen wird, wenn 4- und 9-Tage-Durchschnitt beide den 18-Tage-Durchschnitt gekreuzt haben, long bei Aufwärtsbewegung und short bei Abwärtsbewegung. Der Ausstieg kommt, wenn der 4-Tage-Durchschnitt zurück über den 9-Tage-Durchschnitt kreuzt. Ein neuer Einstieg kommt erst, wenn 4 und 9 auf derselben Seite des 18-Tage-Durchschnitts liegen. Das ergibt eine neutrale Zone.
- Long, wenn der kurze Durchschnitt den langen nach oben kreuzt, Short, wenn er nach unten kreuzt, jeweils nur innerhalb des gesetzten Datumsbereichs.
- In Freqtrade ist das Standard-Timeframe der Tag, die Perioden sind 9 und 21, geplottet rot und gelb. Der Long prüft das Kreuzen der um eine Kerze verschobenen kurzen Reihe über die verschobene lange Reihe.
- Mindestens 21 Kerzen müssen geladen sein, bevor eine Aktion erfolgt, und die Strategie kann nicht shorten.
- Standard ist der Tages-Timeframe mit den einfachen gleitenden Durchschnitten 9 und 21. Mindestens 21 Kerzen müssen geladen sein, und die Strategie kann nicht shorten.
- Der Long kommt, wenn der um eine Kerze verschobene SMA 9 den verschobenen SMA 21 nach oben kreuzt.
- Verkauft wird, wenn SMA 21 den SMA 9 nach oben kreuzt, also wenn SMA 9 unter SMA 21 kreuzt. Dieser Ausstiegsvergleich ist nicht verschoben.

## Risiken und Grenzen

- Alle Preise zählen gleich, ohne Unterschied zwischen Preisen auf niedrigem oder hohem Volumen.
- Auch die Auktionsrichtung des Tages bleibt unberücksichtigt, wodurch die Information stark in die Irre führen kann.
- Auf jedes Beispiel, wie ein solcher Trendindikator den Trend definiert, zeigt der Autor zwei, in denen er schnell versagte, und auf jedes nachträgliche Beispiel mindestens zwei, in denen die Trendumkehr nicht rechtzeitig erkannt wurde.
- Für sich kann ein gleitender Durchschnitt Teil eines umfassenden Tradingplans sein, identifiziert aber allein nicht die wahrscheinliche künftige Trendrichtung.
- Der Preis für die Glättung durch den SMA ist die Verzögerung (Lag) in der Transferfunktion.
- Die Dämpfung im Sperrbereich des SMA ist nicht erheblich.
- Ein Weighted Moving Average dämpft schlechter als der entsprechende SMA.
- Diese Signale markieren nicht jede Umkehr. Kein Indikator tut das. Wenn er sein Signal gibt, ist besser darauf zu achten.
- Manche Signale treffen Umkehren pünktlich, andere markieren nur vorübergehende Pausen in großen Trends. Nie sich auf einen einzelnen Indikator verlassen.
- Im späteren 2013, als der Markt fast ohne Rücksetzer stieg, kamen Kaufsignale aus Aufwärtsumkehren auf Niveaus, die höher lagen als 25 Prozent.
- In seitwärts oder nicht trendenden Märkten erzeugen Kreuzungen Fehlsignale und Sägezähne.
- Die Behauptung, das Berühren bestimmter gleitender Durchschnitte erzeuge einen handelbaren Bounce, hält der Autor für falsch.
- Solange die letzte Kerze einbezogen wird, ist der angezeigte Wert nicht der Endwert.
- Der gezeichnete Durchschnitt enthält die Börsengebühren nicht; selbst wenn der Kurs ihn trifft und das Repainting bedacht wird, kann der Gewinn kleiner sein als der Chart nahelegt.

## Beispiele

- Ein Beispiel verwendet den gleitenden Durchschnitt des Dow Jones Transportation Average mit Bändern bei +3 Prozent und −3 Prozent und ist im S&P 500 nur short, solange der Transportation Average unter dem unteren Band liegt.
- Ein bekanntes Beispiel eines Diffusionsindikators ist der Anteil der Aktien der New York Stock Exchange, die über ihrem 200-Tage-Durchschnitt liegen; der Prozentsatz ist im Wesen eine ungewichtete lineare Kombination.
- Das Beispiel der Komplexitätssuche beginnt mit einer grundlegenden Umkehrregel aus zwei gleitenden Durchschnitten, definiert durch die Look-back-Spanne des kurzen und die des langen Durchschnitts.
- Erhält jeder der beiden Durchschnitte 10 mögliche Parameterwerte, umfasst eine Brute-Force-Suche 100 Tests.
- Die Parameterkombination mit der höchsten Leistung im Trainingssatz wird danach auf dem Testdatensatz geprüft.
- Im Beispiel verdient diese beste Zwei-Durchschnitt-Regel 30 Prozent annualisierte Rendite im Training und 15 Prozent im Test.
- Solange der Testdatensatz nur dieses eine Mal benutzt wird, sind die 15 Prozent eine unverzerrte Schätzung der künftigen Leistung der Regel und nichts weiter als gewöhnliche Parameteroptimierung.
- Die einfache Regel aus zwei gleitenden Durchschnitten verdiente 30 Prozent in den Trainingsdaten und 15 Prozent im Testset.
- Die Vier-Parameter-Regel mit kurzer und langer Durchschnittsspanne sowie rsi_max und rsi_min verdiente 50 Prozent im Training und 20 Prozent im Test.
- Die Umsätze von Solid Cyrogenics von Dezember 1988 bis Dezember 2010 werden mit einem dreijährigen Simple Moving Average der Umsätze überlagert. Der Durchschnitt glättet die Umsatzzahlen.
- Wegen der Trendumkehren von 2000 bis 2005 und zurück ist eine Niveauprognose von 2,133 Milliarden Dollar auf Basis des geglätteten Durchschnitts als Zweijahresprognose am sinnvollsten.
- Die SMA(3)-Prognose bleibt 2011 und 2012 bei 2,133 Milliarden Dollar. Gegen die Ist-Umsätze von 2,316 und 2,410 Milliarden Dollar ergeben sich MAE 230, RMSE 235 und MAPE 0,097.
- Über 2011 bis 2014 bleibt die SMA(3)-Prognose bei 2,133 Milliarden Dollar. MAE ist 435, RMSE 507 und MAPE 0,161.
- Über diesen Vierjahreszeitraum lagen die naiven und die SMA-Prognosen bei etwa 16 Prozent Prognosefehler, die stochastischen Fehler bei etwa 6 bis 7 Prozent.
- Die Bänder des CAL–AMR-Tagesspreads sind Mittel plus oder minus eine Standardabweichung über 60 Tage; die frühere Regel nutzte über dasselbe Fenster die Grenzen Maximum minus 20 Prozent und Minimum plus 20 Prozent der Spanne.
- Beim Stufensprung ist der Unterschied von MA und EWMA ohne Eingriff vernachlässigbar: die Long-Wette vom 7. September schloss am 11. Oktober mit 11 Dollar Verlust.
- Abbildung 35.1 zeigt den S&P 500 weekly mit einem 26-Wochen-MA und den Indikator Aktien über dem 50-Tage-MA mit Referenzlinien bei 75 und 25 Prozent.
- Mit dem Fenster vom 1. Januar 2022 bis 31. Dezember 2022 brachte die Long-und-Short-Fassung auf BTCBUSD minus 1 Prozent Nettogewinn im 4-Stunden-Chart und 0,02 bis 0,03 Prozent im Stundenchart.
- Noch mit Long und Short lag der Nettogewinn vom 27. März 2020 bis 27. März 2021 auf dem Tageschart bei 2,61 Prozent. Nach dem Entfernen der Shorts und dem Ausstieg beim Kreuzen nach unten lag er auf dem 4-Stunden-Chart bei 3,74 Prozent in einem Jahr. Die Prozente können leicht abweichen.
- Im Fenster vom 27. März 2020 00:00 bis 27. März 2021 23:59 auf BTCBUSD im Tageschart ist das der Kauf beim Kreuz nach oben und der Verkauf, wenn SMA 21 über SMA 9 kreuzt.
- Der Bullenmarkt-Backtest vom 27. März 2020 bis 28. März 2021 lieferte 8 Einstiege, 62,5 Prozent Trefferquote, 25,36 Prozent Gewinn, 253,35 Prozent kumuliert und 0,39 Prozent Drawdown.
- Der Bärenmarkt-Backtest vom 11. August 2021 bis 12. August 2022 lieferte 8 Einstiege, 25 Prozent Trefferquote, minus 1,49 Prozent und minus 14,93 Prozent kumuliert.
- Mit --timeframe-detail 30m variieren diese Backtest-Ergebnisse.

## Unterschiedliche Quellenpositionen

- Donchian und Hurst nutzten einfache Durchschnitte, weil sie vor dem Computer leicht zu rechnen waren. Donchians Signale kamen, wenn die Durchschnitte von 4, 9 und 18 Tagen alle in dieselbe Richtung drehten. Die Methode funktionierte wie andere mechanische Regeln nur in stark trendenden Märkten.
- Ein moderner computergestützter Trader ist mit dem exponentiellen Durchschnitt besser bedient, weil der einfache zweimal anschlägt, einmal beim Kommen und einmal beim Gehen der Daten.
- Die persönliche Neigung des Autors ist, dass Channel-Breakout- und Durchschnittsstops längst nicht so gut sind wie Stops auf Basis der Average True Range oder der Maximum Adverse Excursion. Sie sind zugleich Stops und Gewinnausstiege.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 120–139 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-010-p120-p139|S. 120–139]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 1–20 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-001-p001-p020|S. 1–20]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 134–153 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-008-p134-p153|S. 134–153]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 210–229 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-012-p210-p229|S. 210–229]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 362–381 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-020-p362-p381|S. 362–381]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 400–419 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-022-p400-p419|S. 400–419]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 457–476 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-025-p457-p476|S. 457–476]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 495–514 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-027-p495-p514|S. 495–514]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 23–42 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-003-p023-p042|S. 23–42]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 12–25 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-002-p012-p025|S. 12–25]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 26–34 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-003-p026-p034|S. 26–34]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 35–47 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-004-p035-p047|S. 35–47]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 115–134 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-007-p115-p134|S. 115–134]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 58–77 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-004-p058-p077|S. 58–77]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-005-p077-p096|S. 77–96]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-011-p191-p210|S. 191–210]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 210–229 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-012-p210-p229|S. 210–229]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 77–96 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 210–225 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-012-p210-p225|S. 210–225]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 319–338 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-021-p319-p338|S. 319–338]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 338–357 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-022-p338-p357|S. 338–357]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 191–210 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-011-p191-p210|S. 191–210]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 20–39 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-002-p020-p039|S. 20–39]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 39–58 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-003-p039-p058|S. 39–58]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 57–76 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-004-p057-p076|S. 57–76]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 95–106 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-006-p095-p106|S. 95–106]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 96–115 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-006-p096-p115|S. 96–115]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 210–229 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-012-p210-p229|S. 210–229]]

## Verwandte Themen

- Während der SMA eine Kleinste-Quadrate-Anpassung an eine Gerade ist, gibt es nichtrekursive Filter, die eine Kleinste-Quadrate-Anpassung an eine quadratische Funktion sind und so Krümmung in den Daten zulassen.
