---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Oszillatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Stochastic Oscillator


## Kurzdefinition

- Die Fallstudie bezeichnet Stochastics als Kanalnormierung. George Lane beschrieb Anfang der 1970er Jahre einen praktisch identischen Operator und nannte ihn Stochastic. Der Name ist ein Fehlgriff, denn Stochastic bezeichnet mathematisch die Entwicklung einer Zufallsvariablen über die Zeit, während an der Kanalnormierung nichts Zufälliges ist; sie ist eine vollständig deterministische Datentransformation.
- Der Stochastic ist ein sehr verbreiteter Indikator und in jeder Handelssoftware enthalten.
- Er hat Overbought- und Oversold-Zonen sowie eine schnelle und eine langsame Linie; beide Eigenschaften sind für diese Momentumstrategien hilfreich.
- Die langsame Linie ist gewöhnlich nur ein gleitender Durchschnitt der schnellen Linie und reagiert langsamer auf Momentumänderungen.
- Der Stochastic ist ein glatter, gleichmäßiger Indikator und zwischen 0 und 100 begrenzt. Der Rate of Change ist dagegen gezackt und hat keine endliche obere Grenze.
- Der Stochastic, bekannt gemacht von George Lane, verfolgt die Lage jedes Schlusses in der jüngsten Hoch-Tief-Spanne und besteht aus der schnellen Linie %K und der langsamen Linie %D.
- %K = (Ctod − Ln) ÷ (Hn − Ln) · 100. Ctod ist der heutige Schluss, Ln das tiefste Tief und Hn das höchste Hoch der vom Trader gewählten Tageszahl n.
- Die Standardbreite des Zeitfensters ist 5 Tage, manche Trader nehmen höhere Werte. Ein enges Fenster fängt mehr Wendepunkte, ein breiteres identifiziert wichtigere Wendepunkte.

## Kernaussagen

- Ehlers behandelt Interpretation und Nutzung des Stochastic mit vorgeschaltetem Roofing Filter nicht und überlässt es dem Leser zu untersuchen, wie Standardindikatoren durch den vorgeschalteten Roofing Filter verbessert werden können.
- Stochastic-Oszillatoren wurden von George Lane entwickelt und sind am nützlichsten in Seitwärtsmärkten, in Trendmärkten nicht hilfreich.
- Die Idee ist, dass Schlusskurse bei steigenden Preisen tendenziell an die obere Grenze einer Preisspanne rücken und bei fallenden Preisen das Umgekehrte gilt.
- Es entstehen zwei Linien, %K und %D.
- %K setzt den aktuellen Schlusskurs ins Verhältnis zur Spanne aus höchstem Hoch und tiefstem Tief der letzten 14 Perioden und liefert 0 bis 100 Prozent.
- Diese Annahme ist in Trendmärkten gefährlich und genau der Grund, Stochastics vor allem in nicht trendenden Märkten zu nutzen.
- Ein Wert über 70 Prozent zeigt überkauft an, unter 30 Prozent überverkauft.
- %D ist ein Drei-Perioden-Durchschnitt von %K; %K ist die schnelle Linie, %D die langsame.
- Die meisten Techniker nutzen die %D-Linie für Handelssignale.
- Auf Bloomberg öffnet man die Charts mit TAS <GO> und setzt die Box %K/%D.
- Oszillatoren sind am wertvollsten an Extremen, für sich aber schwächer als Preischart oder Trendanalyse und mit anderen Indikatoren zu kombinieren.

## Funktionsweise

- Der Kanalnormierungs-Operator entfernt den Trend einer Zeitreihe und macht dadurch kurzfristige Schwankungen um den Trend deutlich. Er misst die aktuelle Position der Reihe innerhalb eines gleitenden Kanals.
- Der Kanal ist durch das Maximum und das Minimum der Zeitreihe über eine festgelegte Rückschau definiert und darin dem Kanalausbruch ähnlich.
- Die kanalnormierte Fassung ist auf den Bereich 0 bis 100 skaliert. Liegt die rohe Reihe an ihrem Maximum innerhalb der Rückschau, nimmt der Operator den Wert 100 an. Liegt sie am Minimum, ist der Wert null. Ein Wert von 50 zeigt, dass die Reihe gerade in der Mitte zwischen Maximum und Minimum liegt.
- Die Formel teilt die Differenz aus dem Wert der Reihe zur Zeit t und dem Minimum der letzten n Tage durch die Differenz aus Maximum und Minimum der letzten n Tage und multipliziert mit 100.
- Im Rechenbeispiel der Abbildung beträgt das Kanalmaximum 83, das Kanalminimum 60 und der aktuelle Wert 75. Die kanalnormierte Größe wird als (75 minus 60) geteilt durch (83 minus 60) gleich 0,65 angegeben.
- In seinen Filtereigenschaften wirkt der Operator als Hochpass. Im Gegensatz zum gleitenden Durchschnitt, einem Tiefpass, drückt er die kurzperiodischen, hochfrequenten Schwingungen in der Ausgabe aus und filtert die langperiodischen Schwankungen, den Trend, heraus.
- Die Eingabereihe kann einen deutlichen Aufwärtstrend haben, während die Ausgabereihe keinen Trend hat.
- Ein Stochastic mit zwei Linien macht eine Momentum-Umkehr, wenn die schnelle Linie über oder unter die langsame kreuzt.
- Die schnelle Linie ist gewöhnlich die Rohdaten, die langsame gewöhnlich ein gleitender Durchschnitt der schnellen Linie.
- In Abbildung 2.1 hat der Stochastic zusammen mit RSI, DT Oscillator und einem einfachen ROC eine Lookback-Periode von acht Perioden.
- Der DT Oscillator ist eine Kombination aus RSI und Stochastic.
- Die Momentum-Umkehren des Stochastic, bei denen die schnelle die langsame Linie kreuzt, liegen innerhalb von ein oder zwei Balken der Umkehren der anderen Indikatoren in dieser Abbildung.
- In Abbildung 2.2 lagen die Umkehren von Stochastic und DTosc plus oder minus einen Balken voneinander; beide wären gleich hilfreich gewesen, die Momentum-Umkehren dieser Daten zu erkennen.
- Auch ohne Justierung der Einstellungen stellte der Stochastic die Momentum-Zyklen etwa gleich gut dar wie die anderen Indikatoren.
- Fast jeder preisbasierte Indikator, einschließlich des Stochastic, eignet sich für die Multiple-Time-Frame-Momentum-Strategie, weil alle die Änderungsrate und dieselben Zyklen darstellen.
- Overbought und Oversold beschreiben schlecht, dass der Indikator lediglich extreme Werte erreicht.
- Das Erreichen der Overbought-Zone am oberen Extrem heißt nicht zwangsläufig, dass der Markt zur Abwärtswende bereit ist, sondern nur, dass der Indikator nahe dem Extrem steht.
- Erst nach Historie und dem Betrachten vieler Momentumzyklen lässt sich sagen, ob der Preis gewöhnlich an oder nahe einer Umkehr steht, wenn der Indikator Overbought oder Oversold erreicht.
- Kreuzt die schnelle Linie über die langsame, ist das eine bullische Momentumumkehr; kreuzt sie darunter, eine bärische.
- Diese Umkehr warnt, dass sich die Momentumrate ändert, und oft geht eine richtungsgebende Preisänderung um ein paar Bars voraus oder folgt.
- Die Momentumumkehren sind keine Handelssignale, sondern Bedingungen, die erfüllt sein müssen, um einen Trade zu erwägen.
- Bei einem Zweilinien-Indikator wie dem Stochastic müssen schnelle und langsame Linie beide in der Zone liegen, damit er als overbought oder oversold gilt.
- Ein Stochastic hängt in der Overbought-Zone, wenn der Trend bullisch ist, macht relativ flache Momentumkorrekturen und erreicht auf Preiskorrekturen oft nicht die Oversold-Zone.
- Die Trendneigung größeren Grades beeinflusst, wie der Stochastic zykliert.
- Im weiten Sinn wirkt der klassische Stochastic als einpoliger Filter, weil der Zähler seiner Berechnung nur einen einzigen Differenzterm enthält.
- Ehlers berechnet den Stochastic über eine 20-Bar-Rückschau wie den Standard, verwendet zur Glättung jedoch einen SuperSmoother statt gleitender Durchschnitte.
- Beim modifizierten Stochastic geht ein Roofing Filter voraus, der die zyklischen Komponenten auf Perioden von 10 bis 48 Bars begrenzt; dadurch wird der Indikator dramatisch verändert.
- Im Code des modifizierten Stochastic werden Höchst- und Tiefstwert des gefilterten Signals über die Länge ermittelt, Stoc = (Filt − LowestC) / (HighestC − LowestC) berechnet und mit einem SuperSmoother zu MyStochastic geglättet.
- Der adaptive Stochastic nutzt die Variable Filt statt der Schlusskurse, damit nur die vom Roofing-Filter durchgelassenen Frequenzkomponenten eingehen.
- Zuerst werden höchster und tiefster Filt-Wert über die aktuelle dominante Zyklusperiode bestimmt; Stoc = (Filt − LowestC) / (HighestC − LowestC) ist der ungefilterte Wert des adaptiven Stochastic.
- Statt Zähler und Nenner getrennt zu mitteln, glättet Ehlers das Verhältnis Stoc mit dem SuperSmoother-Filter.
- Der SwamiCharts Stochastic berechnet für jeden Lookback von 5 bis 48 auf der Ausgabe des Roofing-Filters das Verhältnis (Filt − LowestC) / (HighestC − LowestC), wobei HighestC und LowestC Maximum und Minimum des gefilterten Werts über den Lookback sind.
- Der SwamiCharts Stochastic wird für jeden Lookback mit einem 10-Bar-SuperSmoother geglättet, auf 0 bis 1 begrenzt und als Heatmap in Ampelfarben dargestellt.
- Die Berechnung des Stochastic nimmt an, dass der Schluss am Ende eines Aufwärtstrends nahe dem Tief der Handelsspanne liegt und am Ende eines Abwärtstrends nahe dem Hoch.
- %K ist der schnellere und volatilere der beiden Stochastic-Indikatoren. %D ist es nicht.
- %D glättet %K, gewöhnlich über drei Tage: %D = [3-Tage-Summe von (Ctod − Ln) ÷ 3-Tage-Summe von (Hn − Ln)] · 100.
- Fast Stochastic zeichnet %K und %D gemeinsam. Er ist sehr empfindlich und erzeugt viele Whipsaws. Beim Slow Stochastic wird %D des Fast Stochastic zum %K und durch Wiederholen der Glättung zum %D des Slow. Slow Stochastic filtert Marktrauschen besser und erzeugt weniger Whipsaws.
- Der Stochastic schwankt zwischen 0 und 100. Referenzlinien werden gewöhnlich bei 20 Prozent und 80 Prozent gezogen und markieren überkaufte und überverkaufte Zonen.
- Jeder Preis ist der Wertkonsens im Moment des Geschäfts; Tagesschlüsse sind wichtig, weil die Abrechnung davon abhängt. Das Hoch einer Periode ist die maximale Kraft der Bullen, das Tief die maximale Kraft der Bären.
- Der Stochastic misst, ob Bullen oder Bären den Markt nahe dem oberen oder unteren Rand der jüngsten Spanne schließen können. In Rallyes schließen Märkte tendenziell nahe dem Hoch. Heben Bullen die Preise am Tag, schließen sie aber nicht nahe oben, dreht der Stochastic nach unten: die Bullen sind schwächer, als sie wirken, und das ist ein Verkaufssignal.
- In Abwärtstrends liegen die Schlüsse tendenziell nahe den Tiefs. Schließt ein Balken nahe seinem Hoch, konnten die Bären die Preise nicht unten halten. Die Aufwärtsdrehung des Stochastic zeigt schwächere Bären und gibt ein Kaufsignal.

## Voraussetzungen


## Anwendung im Trading

- Spätestens 1965 nutzte Heiby den Operator, um Divergenzregeln zu formulieren. Er verglich den kanalnormierten Wert des S&P 500 mit dem kanalnormierten Wert eines Marktbreite-Indikators.
- Nach Heiby lag eine Divergenz vor, wenn eine Reihe im oberen Quartil ihrer 50-Tage-Spanne lag, Wert größer als 74, und die andere Reihe im unteren Quartil ihrer Spanne, Wert kleiner als 26.
- Die Fallstudie nutzt den Operator für zwei Arten von Regeln: Extreme und Übergänge sowie Divergenzen.
- Dieser Text verwendet den Ausdruck Kanalnormierung statt Lanes Ausdruck, weil er beschreibt, was der Operator tut. Die meisten Schriften der technischen Analyse verwenden weiter den Ausdruck Stochastics.
- Die bärische Stochastic-Umkehr der höheren Zeitebene eröffnet das Setup. Ausgeführt wird erst, wenn die kleinere Zeitebene ebenfalls bärisch dreht und der Preis das verlangte Bar- oder Swing-Tief nimmt.
- Für die inverse Fisher-Transformation des adaptiven Stochastic wird Value1 = 2 · (AdaptiveStochastic − 0,5) mit dem Faktor 3 verstärkt. Die Triggerlinie ist der um einen Bar verzögerte, auf 90 Prozent gedämpfte Wert.
- Kreuzt die inverse Fisher-Linie des adaptiven Stochastic über die Triggerlinie, wird gekauft; kreuzt sie darunter, wird short gegangen oder die Long-Position geschlossen. Die Kreuzungen liefern klare Kauf- und Verkaufspunkte.
- Stochastic, RSI und Elder-ray arbeiten gut als zweite Leinwand des Triple Screen, neben dem Force Index, den Elder bevorzugt.
- Stochastic und RSI geben Handelssignale, wenn sie in ihre Kauf- oder Verkaufszonen laufen.
- Steigt das wöchentliche MACD-Histogramm und fällt der tägliche Stochastic unter 30, kennzeichnet das einen überverkauften Bereich und eine Kaufgelegenheit.
- Fällt das wöchentliche MACD-Histogramm und steigt der tägliche Stochastic über 70, kennzeichnet das einen überkauften Bereich und eine Short-Gelegenheit.
- Ist der Wochentrend aufwärts, werden nur die Kaufsignale des Tagesoszillators genommen und seine Verkaufssignale nicht geshortet.

## Regeln und Kriterien

- Für den Stochastic gelten dieselben vier Dual-Time-Frame-Regeln wie für den DTosc, weil auch er Overbought- und Oversold-Zonen hat.
- Im Chartbeispiel liegen die Zonen bei 75 Prozent Overbought und 25 Prozent Oversold.
- Höchster und tiefster Schluss über die dominante Zyklusperiode sind nur sicher gefunden, wenn die gesamte Periode durchsucht wird; der adaptive Stochastic verwendet daher die volle dominante Zyklusperiode als Beobachtungsbereich.
- Der adaptive Stochastic hat Referenzlinien bei 30 und 70 Prozent; sie lassen sich leicht auf 20/80 Prozent oder andere passende Werte ändern.
- Die konventionelle Stochastic-Regel wartet auf Bestätigung: long, wenn der Oszillator über 20 Prozent kreuzt, Umkehr in short, wenn er unter 80 Prozent kreuzt.
- Die Antizipationsregel lautet: long, wenn der Oszillator unter 20 Prozent kreuzt, Umkehr in short, wenn er über 80 Prozent kreuzt.
- Drei Signalarten, in der Rangfolge: Divergenzen, das Niveau der Stochastic-Linien und ihre Richtung.
- Kaufsignale entstehen, wenn der Stochastic über seine untere Referenzlinie steigt; Verkaufssignale, wenn er unter seine obere Referenzlinie sinkt. Breite, abwärts geneigte Stochastic-Gipfel verstärken die Signale.
- Nicht kaufen, wenn der Stochastic überkauft ist, und nicht shorten, wenn er überverkauft ist. Diese Regel filtert die meisten schlechten Trades.
- Zeigen beide Linien in dieselbe Richtung, bestätigen sie den kurzfristigen Trend.
- Die Form des Bodens zeigt, ob eine Rally stark oder schwach wird: eng und flach heißt schwache Bären und wahrscheinlich starke Rally; tief und breit heißt starke Bären und wahrscheinlich schwache Rally. Nur starke Kaufsignale werden genommen.
- Die Form des Gipfels zeigt, ob ein Rückgang steil oder träge wird: ein enger Gipfel heißt schwache Bullen und einen wahrscheinlich scharfen Rückgang; ein hoher, breiter Gipfel heißt starke Bullen, und das Verkaufssignal lässt man besser aus.
- Im Wochen-Aufwärtstrend wird eine Kauforder über dem Hoch des letzten Balkens gelegt, sobald der Tages-Stochastic unter die untere Referenzlinie fällt, ohne die Kreuzung abzuwarten. Der Stop liegt unter dem tieferen der Tiefs von Handelstag und Vortag.
- Im Wochen-Abwärtstrend wird eine Short-Order unter das Tief des letzten Balkens gelegt, sobald der Tages-Stochastic über die obere Referenzlinie steigt, ohne die Kreuzung abzuwarten. Der Stop liegt über dem höheren der Hochs von Handelstag und Vortag.

## Risiken und Grenzen

- Es gibt keinen magischen oder mystischen Stochastic für Momentum-Handel; ein angeblich geheimer narrensicherer Indikator ist wahrscheinlich schon einer aus dem Chartprogramm.
- Ein Stochastic bleibt in einem Aufwärtstrend auch bei relativ kurzer Rückschau nahe seiner Obergrenze, weil größere und längere zyklische Komponenten in den Daten vorhanden sind (Spectral Dilation).
- Im Aufwärtstrend liegt der aktuelle Kurs tendenziell im oberen Bereich der Spanne aus Höchst- und Tiefstwert der Rückschau.
- Da der Stochastic die relative Position in einem Kanal misst, liegt er in Trends nahe der oberen oder unteren Grenze, hat kurzfristig keinen Nullmittelwert und eignet sich daher nicht für die Fisher-Transformation.
- Ein Stochastic mit passenden Parametern kann den KST ersetzen. Der KST führt an großen Wendepunkten typischerweise den Stochastic und leidet dadurch nicht übermäßig unter Whipsaws.
- In der Trading Range trifft der Stochastic kurzfristige Hochs und Tiefs; bricht ein Trend aus der Range, versagt er. Ein scharfer Abwärtstrend kann ein Stochastic-Kaufsignal überstimmen.
- Im Aufwärtstrend wird der Stochastic schnell überkauft und gibt weiter Verkaufssignale, während der Markt steigt; im Abwärtstrend wird er schnell überverkauft und gibt verfrühte Kaufsignale. Deshalb wird er mit einem langfristigen Trendfolgeindikator kombiniert.
- Der letzte Trade in einer Range erzeugt immer einen Verlust, wenn der Trend beginnt; deshalb gehören Schutzstops dazu.

## Beispiele

- Am S&P über etwa vier Monate mit einer Serie klarer Schwünge und bullischer Neigung machte der Stochastic Momentumumkehren innerhalb von ein oder zwei Bars zu jeder Preisumkehr.
- In diesem Abschnitt erreichten beide Linien vor einer bärischen Momentumumkehr weit die Overbought-Zone, vor den bullischen Umkehren aber typischerweise nicht die Oversold-Zone.
- In einem anderen viermonatigen starken Aufwärtstrend mit nur kleinen Korrekturen und denselben Einstellungen hing der Stochastic lange in der Overbought-Zone und fiel nur bei größeren, mehrere Bars dauernden Korrekturen unter die Overbought-Linie.
- Am 15-Minuten-EUR/USD drehte das Stochastic-Momentum einige 15-Minuten-Bars vor dem DTosc bärisch, doch die erste bärische 15-Minuten-Stochastic-Umkehr lag ebenfalls nach dem starken Aufwärtsstoß.
- Obwohl der Stochastic an den Momentumhochs dieses bärischen Momentumtrends die Overbought-Zone nicht erreichte, folgte auf jede bärische 15-Minuten-Umkehr ein Rückgang.
- Alle diese Stochastic-Setups waren gute Daytrade-Setups, und die meisten waren gute Swingtrade-Setups.
- Abbildung 2.24 zeigt bärische Stochastic-Umkehren der kleineren Zeitebene während eines Bärentrends der größeren Zeitebene.
- Mitte Dezember machte das tägliche Stochastic-Momentum eine bärische Umkehr, der Preis lag am 50-Prozent-Retracement. Zwei Tage später nahm IBM das Trailing-One-Bar-Low und führte den Short aus. Einige Tage später folgte ein kleiner Verlust am Stop.
- Für diesen Tages-Short musste das Wochenmomentum bärisch oder bullisch overbought sein.
- Am letzten Wochenbar hatte der wöchentliche Stochastic eine bärische Umkehr gemacht und damit das Swing-Entry-Short-Setup auf den Tagesdaten eröffnet, in der Woche zum 19. Oktober.
- Erst am 31. Oktober machte IBM eine bärische Stochastic-Umkehr auf Tagesbasis. Der Kurs hatte das 50-Prozent-Retracement am 100-Prozent-Zeitretracement berührt, sieben Handelstage abwärts und sieben aufwärts.
- Auf Dollar General (DG) über etwa ein Jahr zeigt der adaptive Stochastic die relativen trendbereinigten Preise über die Länge der dominanten Zyklusperiode genau an und hat viele Eigenschaften mit dem adaptiven RSI gemeinsam (Abbildung 11.2).
- Bei einem Monatszyklus wird die Stochastic-Länge auf 10 gesetzt, weil er etwa 10 Tage auf und 10 Tage ab hat. Auf 10 Jahren S&P-Futures ergibt die konventionelle Regel mit dem Zwei-Pol-Stochastic sehr schlechte Ergebnisse, weil Einstiege etwa 8 Bars zu spät bei einer 10-Bar-Bewegung kommen; die Antizipationsregel ist allgemein profitabel.

## Unterschiedliche Quellenpositionen

- Im direkten Vergleich der adaptiven Indikatoren hat der Bandpassfilter mehr hochfrequente Komponenten, während RSI, Stochastic und CCI im groben Sinn ziemlich dasselbe anzeigen (Abbildung 11.5).
- Ein konventioneller RSI und ein konventioneller Stochastic scheinen auf demselben Chart verschiedene Informationen zu geben; laut Ehlers liegt das teils an fehlender Kompensation der spektralen Dilatation, im Kontext zeigen beide fast dasselbe.
- Gegenüber dem SwamiCharts RSI zeigt der SwamiCharts Stochastic kurzfristige Abschwünge lebhafter und bei längeren Lookbacks viel weniger Gelb; er legt sich bei den Marktsignalen also weniger unentschieden fest.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 400–419 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-022-p400-p419|S. 400–419]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 419–438 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-023-p419-p438|S. 419–438]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 23–42 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-003-p023-p042|S. 23–42]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 61–62 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-005-p061-p062|S. 61–62]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 84–96 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-008-p084-p096|S. 84–96]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 140–159 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-012-p140-p159|S. 140–159]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 159–178 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-013-p159-p178|S. 159–178]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 197–216 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-015-p197-p216|S. 197–216]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 77–96 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 96–115 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]

## Verwandte Themen
