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
aktualisiert: 2026-12-18
---

# Relative Strength Index


## Kurzdefinition

- Welles Wilder definierte den RSI als RSI = 100 − 100 / (1 + RS) mit RS = CU / CD; CU ist die Summe der positiven Schlusskursdifferenzen über die Beobachtungsperiode, CD die Summe der negativen Schlusskursdifferenzen, ausgedrückt als positive Zahl.
- Nach Einsetzen und Vereinfachen ist der RSI der prozentuale Anteil der Summe der Aufwärts-Schlusskursdifferenzen an der Summe aller Schlusskursdifferenzen der Beobachtungsperiode: RSI = 100 · CU / (CU + CD).
- Wilders ursprünglicher RSI ist RSI = 100 − 100 / (1 + RS), mit RS = Durchschnitt der Closes Up über 14 Tage geteilt durch Durchschnitt der Closes Down über 14 Tage.
- Der RSI ist nicht mit der vergleichenden Relative Strength zu verwechseln.
- Der Relative Strength Index ist ein Oszillator von J. Welles Wilder, Jr. Er misst die Stärke eines Handelsvehikels über die Änderungen seiner Schlusskurse und ist ein führender oder gleichlaufender Indikator, nie ein nachlaufender.
- Der RSI schwankt zwischen 0 und 100. Die Beobachtungsperiode ist die vom Trader gewählte Zahl von Tagen.
- Der Relative Strength Index zeigt die relative Stärke des Preises und gehört mit dem exponentiellen gleitenden Durchschnitt zu den meistgenutzten Indikatoren.
- Er wurde 1978 von J. Welles Wilder Jr. entwickelt und stellt bullisches und bärisches Preismomentum dar.

## Kernaussagen

- Der DTosc ist ein proprietärer Indikator der Software Dynamic Trader.
- Der DTosc ist eine Kombination aus Stochastic und Relative Strength Index.
- Der Autor bevorzugt einen Indikator wie den DTosc oder einen Stochastic oder einen anderen Indikator mit Overbought- und Oversold-Zonen.
- Im Indikatorfenster des DTosc stehen vier Zahlen: Die erste ist die rohe Lookback-Periode, die übrigen sind die Perioden, über die die Rohdaten geglättet werden.
- Bei einem Zweilinien-Indikator wie dem DTosc müssen schnelle und langsame Linie beide in der Overbought- oder Oversold-Zone liegen, damit der Indikator als overbought oder oversold gilt.
- Der MACD oder ein anderer vertrauter Indikator kann ebenso nützlich sein wie ein Indikator mit Overbought- und Oversold-Zonen.
- Der modifizierte RSI mit vorgeschaltetem Roofing Filter ist deutlich reaktionsschneller und hat weniger Lag als der Standard-RSI, weil der Hochpassteil des Roofing Filters die niederfrequenten Komponenten entfernt.
- Die übliche Interpretation von Indikatoren wie RSI oder Stochastic enthält die Frequenzverzerrungen der Spectral Dilation in ihrer Ausgabe.
- Das Einfügen des Roofing Filters verändert Nutzung und Interpretation von Standardindikatoren dramatisch und macht sie im Grunde zu neuen Indikatoren.
- In Abbildung 7.5 verwendet Ehlers für den Standard-RSI einen SuperSmoother als Glättung.
- Der RSI ist ein Oszillator von J. Welles Wilder aus New Concepts in Technical Trading Systems und misst Stärke oder Schwäche der Schlusskurse.
- Für Tagescharts wird 14 Tage genutzt, für Wochencharts 14 Wochen; je kürzer die Periode, desto empfindlicher wird der RSI.
- Der RSI läuft von 0 bis 100; über 70 gilt er als überkauft, unter 30 als überverkauft.
- Die angegebenen Formeln sind RSI gleich 100 minus 100 geteilt durch 1 plus RS, und RS gleich dem Durchschnitt der Aufwärts-Schlusskurse über x Tage geteilt durch den Durchschnitt der Abwärts-Schlusskurse über x Tage.
- Auf Bloomberg erzeugt man den RSI mit RSI <GO>.
- Oszillatoren sind am nützlichsten in nicht trendenden, range-gebundenen Märkten, in denen viele Trendfolge-Strategien nicht funktionieren, und am wertvollsten an den Extremen überkauft und überverkauft.
- Sie können helfen, das Ende eines Trends zu timen, sind für sich aber nicht so kraftvoll wie Preischart oder Trendanalyse und müssen mit anderen Indikatoren kombiniert werden.
- Oszillatoren werden unten im Preischart gezeichnet; der Mittelpunkt heißt Nulllinie, auch wenn die Skala von 0 bis 100 läuft und 50 die Nulllinie ist.
- Kreuzen Oszillatoren nach diesem Text den Mittelpunkt von oben, erzeugen sie ein Kaufsignal; kreuzen sie von unterhalb der Mittellinie, erzeugen sie ein Verkaufssignal.
- Gegenüber dem Rate of Change ist der RSI glatter, zwischen 0 und 100 begrenzt und besser geeignet, das Momentum verschiedener Titel zu vergleichen.
- Die Standardbänder für überkauft und überverkauft eines 14-Tage-RSI liegen bei 70 und 30.
- Der RSI wird volatiler, je kürzer die Zeitspanne wird. Ein 9-Tage-RSI hat eine volatile Handelsspanne. Ein 45-Wochen-RSI ist ein relativ glattes und gleichmäßiges Band.
- Comparative Relative Strength darf nie mit dem Relative Strength Indicator verwechselt werden.
- Relative Stärke im vergleichenden Sinn misst die Beziehung zwischen zwei Wertpapieren und ist nicht der RSI.

## Funktionsweise

- Ein Relative Strength Index mit zwei Linien macht eine Momentum-Umkehr, wenn die schnelle Linie über oder unter die langsame kreuzt.
- Die schnelle Linie ist bei den meisten Zwei-Linien-Indikatoren gewöhnlich die Rohdaten, die langsame gewöhnlich ein gleitender Durchschnitt der schnellen Linie.
- In Abbildung 2.1 werden Stochastic, RSI und der DT Oscillator verglichen, der eine Kombination aus RSI und Stoch ist; alle vier Studien einschließlich eines einfachen ROC haben eine Acht-Perioden-Rückschau.
- Die Momentumtrends von Stochastic, RSI und DTosc sind ungefähr gleich, und die Umkehren der schnellen über die langsame Linie liegen innerhalb von ein oder zwei Balken voneinander, auch ohne Justierung der Einstellungen.
- Fast jeder preisbasierte Momentum-Indikator, also auch der RSI, kann für die Multiple-Time-Frame-Momentum-Strategie genutzt werden, weil alle die Änderungsrate und dieselben Momentum-Zyklen darstellen.
- Der RSI ist funktional dasselbe wie ein einpoliger Hochpassfilter, weil der CU-Term im Zähler nur eine Summe von Ein-Bar-Differenzen ist.
- Der modifizierte RSI nach Ehlers beginnt mit einem Roofing Filter aus zweipoligem 48-Bar-Hochpass und 10-Bar-SuperSmoother, danach folgt die übliche RSI-Berechnung über eine Länge von standardmäßig 10 Bars.
- Im Code des modifizierten RSI wird ClosesUp durch die Summe aus ClosesUp und ClosesDn geteilt, optional mit einem SuperSmoother zu MyRSI geglättet und mit Referenzlinien bei 0,7 und 0,3 dargestellt.
- Ohne den optionalen Glättungsfilter lässt sich der Lag des modifizierten RSI etwas verringern, allerdings wird der Indikator dadurch unregelmäßiger.
- Closes Up: Liegt der heutige Schluss über dem gestrigen, wird die Differenz der Schlusskurse zum Durchschnitt addiert. Closes Down: Liegt er darunter, wird die positive Differenz addiert.
- Mit CU und CD lässt sich der RSI zu 100 · CU / (CU + CD) vereinfachen. Verallgemeinert können CU und CD die Summen über ein beliebiges Intervall sein, und der Faktor 100 ist nur eine Skalierung.
- Der RSI ist damit das Verhältnis der Summe der Closes Up zur Summe der Absolutwerte aller Schlusskursdifferenzen.
- In einer idealen Welt mit Preisen als Sinuswelle der dominanten Zyklusperiode berührt der RSI gerade 1, wenn die Aufwärtshälfte des Zyklus summiert wird, und gerade 0 bei der Abwärtshälfte; die beste adaptive Summationslänge ist daher die Hälfte des gemessenen dominanten Zyklus.
- Der adaptive RSI nutzt als Eingabe die Variable Filt statt der Schlusskurse, damit nur die vom Roofing-Filter durchgelassenen Frequenzkomponenten eingehen.
- Statt Zähler und Nenner getrennt zu mitteln, glättet Ehlers das Verhältnis mit dem SuperSmoother-Filter; dessen Koeffizienten stammen aus der Messung des dominanten Zyklus im selben Code.
- Der SwamiCharts RSI berechnet mehrere RSIs über Lookbacks von 5 bis 48 und stellt sie als Heatmap dar; der Bereich schließt laut Code die Hälfte der kürzesten interessierenden Periode ein.
- Der SwamiCharts RSI wird auf der Ausgabe des Roofing-Filters statt auf den Schlusskursen berechnet, um spektrale Dilatation zu beseitigen, und anschließend mit einem 10-Bar-SuperSmoother geglättet und auf 0 bis 1 begrenzt.
- ClosesUp summiert über den Lookback die positiven, ClosesDn die negativen Änderungen des gefilterten Werts; das Verhältnis ist ClosesUp / (ClosesUp + ClosesDn).
- Erreicht der RSI einen Gipfel und dreht nach unten, identifiziert er ein Hoch; fällt er und dreht dann nach oben, identifiziert er einen Boden.
- Das Muster der RSI-Gipfel und -Täler ändert sich nicht mit der Breite des Zeitfensters. Die Signale werden bei kürzerem RSI sichtbarer, etwa 7 oder 9 Tage.
- Der RSI nutzt ausschließlich Schlusskurse und ist weniger verrauscht als der Stochastic.
- Der Schluss ist der wichtigste Konsens des Tages, weil die Abrechnung der Konten davon abhängt. In den Futures wird am Ende jedes Handelstags Geld von Verlierern zu Gewinnern gebucht. Der RSI zeigt, ob Bullen oder Bären zur Abrechnungszeit stärker sind.
- Überkaufte und überverkaufte RSI-Niveaus unterscheiden sich von Markt zu Markt und sogar von Jahr zu Jahr im selben Markt. Es gibt keine magischen Stände für alle Hochs und Tiefs. Dieselben Stände bedeuten zu verschiedenen Marktzeiten Verschiedenes, wie dieselbe Temperatur im Sommer und im Winter.
- Die Formel im Buch lautet RSI = 100 - [100 / (1 + ((Prev AvgGain x Period) + CrtGain) / ((Prev AvgLoss x Period) + CrtLoss))].
- Prev AvgGain ist der durchschnittliche Gewinn der vorherigen Perioden, Period die Zahl der Perioden, typisch 14 Kerzen, und CrtGain der aktuelle Gewinn, der 0 ist, wenn die aktuelle Preisänderung negativ oder null ist.
- CrtLoss ist der aktuelle Verlust und ist 0, wenn die aktuelle Preisänderung positiv oder null ist.
- Der erste RSI ist 100 - [100 / (1 + AvgGain / AvgLoss)]; ist AvgGain 0, wird der RSI auf 0 gesetzt, und ist AvgLoss 0, wird er auf 100 gesetzt.
- Sind AvgGain und CrtGain hoch und der RSI über 70, haben nach dieser Lesart zu viele den Token gekauft, er ist überkauft und muss verkauft werden.
- Sind AvgLoss und CrtLoss höher und der RSI unter 30, haben zu viele verkauft, der Token ist überverkauft und kann wieder steigen.

## Voraussetzungen


## Anwendung im Trading

- Im Beispiel der geführten Komplexitätsoptimierung wird eine Umkehrregel aus zwei gleitenden Durchschnitten um eine Regel auf Wilders Relative Strength Index ergänzt, einem Indikator, der die Rate der Preisänderung misst.
- Der Relative Strength Index dient als Filter: liegt er beim Verkaufssignal des Doppel-Durchschnitt-Crossover über der Schwelle rsi_max, wird eine neutrale Position statt einer Short-Position genommen.
- Liegt der Relative Strength Index beim Kaufsignal unter der Schwelle rsi_min, wird eine neutrale Position statt einer Long-Position genommen.
- Diese komplexere Regel hat vier optimierbare Parameter: die Spanne des kurzen gleitenden Durchschnitts, die Spanne des langen gleitenden Durchschnitts, rsi_max und rsi_min.
- Im unterstellten Zahlenbeispiel verdient die Vier-Parameter-Regel 50 Prozent im Training gegenüber 30 Prozent der Zwei-Parameter-Regel und 20 Prozent im Test gegenüber 15 Prozent.
- Schneidet eine komplexere Regel im Testsatz besser ab, ist die vernünftige Annahme, die zusätzliche Komplexität habe weitere systematische Aspekte des Marktverhaltens ausgenutzt.
- Der aus einer Spektralschätzung gewonnene dominante Zyklus ändert sich mit der Zeit und kann genutzt werden, um Indikatoren wie den RSI automatisch abzustimmen.
- Für die Fisher-Transformation des adaptiven RSI wird MyRSI mit 2 · (MyRSI − 0,5) auf −1 bis +1 gebracht und mit 1,5 verstärkt. Ein Fall unter −2 kündigte im Beispiel den Aufwärtstrend an, ein Anstieg über +2 den Abwärtstrend.
- Im SwamiCharts RSI erscheinen kurzfristige Abschwünge im Kontext von Vorsicht gegenüber Aufwärtstrends; dreht der Markt nach unten, dehnen sich die kurzfristigen roten Bereiche in den längerfristigen Abwärtsmarkt aus.
- Die Antizipationsregel, long unter der unteren und short über der oberen Schwelle, gilt auch für den Zwei-Pol-RSI.
- Im Vergleich in Abbildung 16.4 sagen SwamiCharts RSI und SwamiCharts Stochastic im Wesentlichen dasselbe über den Markt; beim Vergleich der Standardversionen ist diese Übereinstimmung kaum zu erkennen.
- Der RSI lässt sich über die Abfolge von Gipfeln und Tälern deuten.
- Zur Deutung dienen Trendlinien und Preismuster, gleitende Durchschnitte, Failure Swings sowie die Overbought-Oversold-Analyse.
- Der Chande Momentum Oscillator erreicht Überkauft- und Überverkauft-Extreme häufiger als der RSI und eignet sich deshalb besser für diese Extremzonen-Analyse.
- Ein Overbought-Oversold-Oszillator wie Wilders RSI kann für den Handel mit engen Stops genutzt werden. Erst ein klares preisbasiertes Trendsignal, dann eine leichte Gegenbewegung, deren Oszillator ein wahrscheinliches Extrem zeigt, dann der Einstieg in Richtung des vorherigen Trends, wenn der Markt die Wiederaufnahme signalisiert, zum Beispiel die Rückkehr zum Hoch vor dem Extremsignal.
- Dieser Ablauf kann ein hoch zuverlässiges Signal mit sehr kleinem Stop am Extrem der Gegenbewegung erzeugen. Das Risiko ist klein, das mögliche Verhältnis von Gewinn zu Risiko sehr hoch. Es ist ein Retracement-Setup und nach der Meinung des Autors der beste Gebrauch von Oszillatoren.
- Steigt der ADX, funktionieren Overbought- und Oversold-Oszillatoren nicht. Sie funktionieren nur, wenn der ADX fällt.
- Unter den besten Einstiegen steht ein Oszillator, der ein Extrem gegen den Haupttrend anzeigt und dem eine klare Wiederaufnahme des Trends folgt.
- Eine Prognose bestätigt der Autor gewöhnlich mit mindestens drei Indikatorenkategorien, die einander wenig beeinflussen.
- Ein dem Autor bekannter Trader handelt einen längeren RSI, um der allgemeinen Tradermasse voraus zu sein; die Tests hat der Autor nicht angesehen.
- Indikatoren an die eigene Hand anzupassen, hält er für eine gute Richtung, weil man vielen Bots und Neulingen zuvorkommt.
- Ohne den Oszillator erkennt man die RSI-Divergenz an gutem Aufwärtsmomentum, einem Gipfel und danach schwachem Aufwärtsmomentum: die Formel fällt, wenn der Kurs Kraft verliert, und das schwache Momentum nach dem starken erzeugt die Divergenz.
- Ein Entry-Trigger kann ein Crossover des RSI sein, zusammen mit einem Preis über dem VWAP.
- Die Bestätigung kann die Einstiegsgröße erhöhen, wenn der RSI nicht überkauft ist.
- Mit gleitendem Durchschnitt, RSI, ATR und On-Balance Volume soll vertraut gehandelt werden, bevor ein Indikator außerhalb dieser Vorschläge hinzukommt.
- Beim eigenen Aufbau werden Monats- und Wochenlinien von Unterstützung und Widerstand auf den BTC-Chart gelegt und der RSI nur bei einem bestimmten Signal genutzt: überverkauft, überkauft oder eine Divergenz.
- Im Review kann neben dem Handel nach RSI und Pivot Points geprüft werden, ob ein Schnitt der exponentiellen gleitenden Durchschnitte die Strategie verbessert; damit wird nicht gehandelt, sondern nur auf eine mögliche Korrelation gesehen, bevor sie getestet wird.
- Eine öffentliche RSI-Strategie auf TradingView ist ein genanntes Beispiel, dessen Ein- und Ausstiege und Ergebnisse zu verstehen sind, neben Supertrend und Parabolic SAR.
- RSI-Divergenzen oder Oversold-Signale filtern, welche Coins für Einstiege geprüft werden.
- Eine bärische Divergenz der Klasse B auf dem RSI wird als Entscheidgrund geführt.
- Überkaufte und überverkaufte RSI-Signale steuern im Kanal den Short am oberen und den Long am unteren Teil, wenn die Historie des Paares diese Signale sehr gut befolgt.
- Fehlt ein tatsächlich gefangenes Oversold-Signal, läuft man dem Trade hinterher, und der Preis kann noch tiefer gehen.
- Ein überkaufter RSI und eine kleine Divergenz stehen zusammen mit bei hohem Volumen abgelehnten oberen Dochten als Einstiegsgründe.
- Eine RSI-Divergenz am oberen Keltner-Band plus ein überkauftes RSI-Signal begründen einen Short.
- Unter vFMSS wird der RSI ignoriert; es gilt nur das Signal des eigenen Indikators.
- Der Crypto Pairs Screener sucht Binance-Spot-Token gegen BUSD, die außerhalb der Spanne 20 bis 80 des RSI 14 liegen, also überverkauft oder überkauft sind.
- Liegt BTC ebenfalls in dieser Lage, finden sich gewöhnlich mehr Token, die BTC spiegeln; Investment und Risiko werden dann auf demselben Muster multipliziert.
- Ein paralleler Kanal, der mit überkauften und überverkauften RSI-Signalen synchron läuft, gilt als extrem leicht zu handeln; nach einem Spike nach oben wird geshortet.
- Ein überkaufter RSI gehört zu den Einstiegsgründen, zusammen mit starker Überdehnung, unentschlossenen Dojis und einem Widerstand vor dem Stop.
- Der stetige Anstieg von 13 Kerzen im Tages-Timeframe und der überdehnte RSI gaben einen ausreichend starken Grund für ein Retracement, als der Preis den Widerstand traf.

## Regeln und Kriterien

- Die komplexere Regel hat vier optimierbare Parameter, darunter rsi_max und rsi_min, neben der Spanne des kurzen und der Spanne des langen gleitenden Durchschnitts.
- Eine große Zahl von Kombinationen dieser Parameter wird gegen die Trainingsdaten laufen gelassen.
- Die einzige Variable des RSI ist die Beobachtungsperiode; für maximale Wirksamkeit soll sie die Hälfte der gemessenen Zyklusperiode betragen.
- Ist die Beobachtungsperiode der halbe dominante Zyklus, entspricht bei einer reinen Sinuswelle die Summe der Aufwärtsschlüsse vom Tal bis zum Gipfel genau der Gesamtsumme, sodass der RSI 100 beträgt; in der folgenden Halbperiode gibt es keine Aufwärtsschlüsse und der RSI ist null.
- Der adaptive RSI hat Referenzlinien bei 30 und 70 Prozent; sie lassen sich leicht auf 20/80 Prozent oder andere passende Werte ändern.
- Der RSI ist über die halbe Periode des gemessenen dominanten Zyklus optimiert, um volle Ausschläge ohne Übersättigung zu erreichen.
- Referenzlinien schneiden die höchsten Gipfel und tiefsten Täler des RSI. Sie werden oft bei 30 Prozent und 70 Prozent gezogen. Manche Trader nutzen 40 Prozent und 80 Prozent in Bullenmärkten oder 20 Prozent und 60 Prozent in Bärenmärkten.
- Nach der 5-Prozent-Regel wird jede Linie so gelegt, dass der RSI in den letzten 4 bis 6 Monaten weniger als 5 Prozent seiner Zeit jenseits der Linie verbracht hat. Die Linien werden alle drei Monate angepasst.
- Der RSI gibt drei Signalarten, in der Rangfolge: Divergenzen, Chartmuster und das Niveau des RSI.
- Der RSI bricht Unterstützung oder Widerstand oft einige Tage vor den Preisen und deutet damit Trendwechsel an. RSI-Trendlinien brechen gewöhnlich ein oder zwei Tage vor der Preis-Trendwende.
- Bricht der RSI über seine Abwärtstrendlinie, liegt eine Kauforder über dem letzten Kursgipfel, um den Aufwärtsausbruch zu fangen. Bricht er unter seine Aufwärtstrendlinie, liegt eine Short-Order unter dem letzten Kurstief.
- Steigt der RSI über die obere Referenzlinie, sind die Bullen stark, der Markt aber überkauft und in der Verkaufszone. Fällt er unter die untere Referenzlinie, sind die Bären stark, der Markt aber überverkauft und in der Kaufzone.
- Gekauft wird, wenn der RSI unter seine untere Referenzlinie fällt und dann wieder darüber steigt. Geshortet wird, wenn er über seine obere Referenzlinie steigt und dann darunter kreuzt.
- Signale des täglichen RSI werden mit dem Wochentrend gefiltert: gekauft wird nur bei Aufwärtstrend der Woche, geshortet nur bei Abwärtstrend der Woche.
- RSI-Signale erscheinen früher als die des Stochastic. Beide arbeiten gut in Trading Ranges und geben verfrühte, gefährliche Signale, sobald die Preise zu trenden beginnen. Schutzstops sind nötig, weil der letzte Trade einer Range beim neuen Trend leicht einen Verlust erzeugt.
- Typisch gilt ein RSI unter 30 als überverkauft und ein RSI über 70 als überkauft.
- Trader kaufen typischerweise im überverkauften Bereich, gewöhnlich im Zusammenfluss mit anderen Indikatoren, und verkaufen im überkauften Bereich.
- Da der RSI standardmäßig auf den letzten 14 Kerzen beruht, ist sein Gedächtnis kurz, und eine Divergenz darauf wird im Bereich von 15 bis 30 Kerzen erwartet.
- Begann sie vor 50 Kerzen auf einem 14-Kerzen-RSI, nennt der Autor das keine RSI-Divergenz.
- Man kann die Historie des Indikators verlängern und prüfen, was dann sichtbar wird.

## Risiken und Grenzen

- Es gibt keinen magischen Indikator für Momentum-Handel; alle Momentum-Indikatoren stellen dieselben Zyklen dar und kehren etwa zur selben Zeit um.
- Bei sehr langer Summationslänge sind die Closes Up etwa die Hälfte der absoluten Kursdifferenzen; der RSI pendelt dann um 0,5 und ist praktisch wertlos.
- Bei sehr kurzer Summationslänge bleibt der RSI in Aufwärtstrends lange bei 1 und in Abwärtstrends lange bei 0 stecken.
- Die übliche Länge von 14 Tagen wurde laut Ehlers' Broker verwendet, weil Wilder es so sagte; diese unbefriedigende Antwort war für Ehlers der Anlass, jahrzehntelang nach optimalen Indikatoreinstellungen zu suchen.
- Technische Indikatoren sind präzise, aber wenig treffsicher: Man weiß genau, wann ein RSI die Schwelle von 80 Prozent kreuzt. Diese Präzision gibt Tradern nach Ehlers ein falsches Sicherheitsgefühl und verdeckt, dass Indikatoren im Grunde Darstellungen eines statistischen Prozesses sind.
- Die meisten Trader kennen die richtige Lookback-Einstellung nicht, sodass der präzise Indikator je nach Parametern fast alles zeigen kann.
- Ein konventioneller RSI und ein konventioneller Stochastic auf demselben Chart scheinen verschiedene Informationen zu liefern. Ein Teil des Grundes ist, dass keiner für spektrale Dilatation kompensiert ist; im Kontext betrachtet zeigen beide fast dasselbe.
- Der RSI legt sich bei längeren Lookbacks naturgemäß nicht fest, weil sich die Summe der Aufwärtsschlüsse über den längeren Durchschnitt der Summe der Abwärtsschlüsse annähert.
- Ein Einstieg links im Chart auf einem überverkauften Signal und das Warten auf den überkauften Bereich zum Verkauf endete im Beispiel mit Verlust, weil der Kurs dagegen lief.
- Deshalb braucht es den Zusammenfluss und den Backtest; allein auf das Signal des Indikators zu kaufen, sieht nur leicht aus.

## Beispiele

- Die Vier-Parameter-Regel, die die RSI-Schwellen einschließt, verdiente im Trainingsset 50 Prozent gegenüber 30 Prozent der Zwei-Parameter-Vorgängerregel.
- Im Testset verdiente diese Vier-Parameter-Regel 20 Prozent gegenüber 15 Prozent der einfachen Regel aus zwei gleitenden Durchschnitten.
- Die bessere Testset-Leistung der komplexeren Regel legt nahe, dass die zusätzliche Komplexität weitere systematische Aspekte des Marktverhaltens ausgenutzt hat.
- Am täglichen S&P 500 mit 21 Tagen roher DTosc-Lookback-Periode oszillierte der Indikator mit den Preisschwüngen, doch die meisten Momentumumkehren erreichten die Overbought- oder Oversold-Zone nicht.
- Dieselbe Serie mit 8 Tagen roher Lookback-Periode machte die Momentumumkehren an Hochs und Tiefs tendenziell in den Overbought- und Oversold-Zonen und auf oder innerhalb von ein oder zwei Bars zum Preishoch oder -tief.
- Mit 13 Tagen roher Lookback-Periode war der DTosc unter den drei geprüften Einstellungen die beste für diese Daten.
- Auf Dollar General (DG) über etwa ein Jahr erreicht der adaptive RSI 0 oder 1 nur, wenn die Preise einen zyklischen Schwung über die halbe dominante Zyklusperiode hatten. Das geschieht relativ selten und zeigt, dass der Indikator richtig abgestimmt ist (Abbildung 11.1).
- Von zwei RSIs im selben Chart ist der volatilere im mittleren Panel der wahrscheinlichere 6-Tage-RSI, weil die kürzere Zeitspanne den Indikator volatiler macht.
- Bei DATA/BUSD zeigte der RSI oversold, und es gab eine RSI-Divergenz zum letzten Oversold-Abschnitt. Sie lag weit auseinander und deutete auf ein längerfristiges Umkehrpotenzial.
- Für den Trade sprachen überverkaufter RSI, BTC auf der Kanalunterstützung, die RSI-Divergenz und ein schwächer werdender Trend. Dagegen sprachen steigendes Volumen im Preisrückgang und ein fallendes Messer ohne Umkehrbestätigung.
- Zehn Tage später gab der RSI bei DATA/BUSD ein Overbought-Signal, und der Trade war beendet.
- Gültige Gründe gegen den Einstieg lassen sich immer finden. Gehandelt wird, wenn eine Seite deutlich größer ist. Sonst bleibt man draußen.

## Unterschiedliche Quellenpositionen

- Im direkten Vergleich der adaptiven Indikatoren zeigen RSI, Stochastic und CCI im groben Sinn ziemlich dasselbe; ohne Indikator-Transformationen gibt es keinen zwingenden Grund, einen dem anderen vorzuziehen.
- Oszillatoren wie RSI, Stochastik und Williams %R sind dafür gebaut, Tops und Böden zu suchen. Der Autor hält das für ein Spiel für Narren. Es gibt keinen Beleg, dass Einstiege auf Oszillatoren viel zuverlässiger sind als der Zufall, und meist keinen Beleg, dass der Markt die Annahmen der Oszillatoren erfüllt.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 457–476 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-025-p457-p476|S. 457–476]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 23–42 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-003-p023-p042|S. 23–42]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 84–96 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-008-p084-p096|S. 84–96]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 121–140 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-011-p121-p140|S. 121–140]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 140–159 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-012-p140-p159|S. 140–159]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 159–178 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-013-p159-p178|S. 159–178]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 197–216 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-015-p197-p216|S. 197–216]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 77–96 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 96–115 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-006-p096-p115|S. 96–115]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 134–153 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-008-p134-p153|S. 134–153]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 96–115 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-006-p096-p115|S. 96–115]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 115–134 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-007-p115-p134|S. 115–134]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 172–191 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-010-p172-p191|S. 172–191]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 229–248 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-013-p229-p248|S. 229–248]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 248–267 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-014-p248-p267|S. 248–267]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 267–286 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-015-p267-p286|S. 267–286]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 286–305 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-016-p286-p305|S. 286–305]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 305–324 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-017-p305-p324|S. 305–324]]

## Verwandte Themen

- Professionelle Trader nutzen den Rate of Change, um den Wechsel der Momentumrichtung zu bestimmen, und der Autor legt ihn neben die Divergenzen.
