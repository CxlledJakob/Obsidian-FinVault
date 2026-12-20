---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Systementwicklung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Signaldefinition


## Kurzdefinition

- Das Signal ist der negative Z-Score des Preises des Einheitsportfolios: Nettomarktwert minus gleitender Durchschnitt, geteilt durch die gleitende Standardabweichung, mit negativem Vorzeichen.
- Eine Regel erzeugt ein Signal, wenn sich der Wert der Ausgabezeitreihe ändert.
- Ein Signal verlangt eine Änderung der zuvor empfohlenen Marktposition.
- Das Signal der Regel MA50 lautet: Liegt der Schlusskurs des S&P 500 über einem 50-Tage-Durchschnitt, wird eine Long-Position im S&P 500 gehalten, andernfalls eine Short-Position.
- Die Spezifikationen einer Regel sind die mathematischen oder logischen Operationen auf einer oder mehreren Marktdatenreihen, die sie in eine Zeitreihe der diktierten Positionen überführen.
- Eine Regel verwandelt Eingaben aus einer oder mehreren Zeitreihen in eine Ausgabe aus +1 und −1, die Long und Short im S&P 500 anzeigen. Definiert wird diese Verwandlung durch mathematische, logische oder Zeitreihen-Operatoren.
- Die in der Fallstudie geprüften Regeln fallen in drei Themen der technischen Analyse: Trends, Extremwerte und Übergänge sowie Divergenz.
- Die allgemeinste Form eines Indikatorausdrucks in der Scripting-Sprache ist Indicator gleich Operator(Argument1, Argument2, bis Argumenti), wobei i die Zahl der vom Operator verlangten Argumente ist.
- Der Lookback oder die Formationsperiode ist die Historie, mit der Momentum gemessen und das Momentum-Portfolio ausgewählt wird.

## Kernaussagen

- Ohne objektiv definierte Signale oder Muster und ohne objektiv definierte Maßstäbe für ihre Ergebnisse lassen sich die Zählungen nicht gewinnen, die nötig sind, um die Wirksamkeit des Signals zu bewerten.
- Objektive Definitionen sind die einzige Lösung dieses Problems fehlender Daten.
- Die Alternativhypothese behauptet, MA50 habe Vorhersagekraft und erziele auf trendbereinigten Daten eine erwartete Rendite größer als null. Null ist die erwartete Rendite einer Regel ohne Vorhersagekraft.
- Die Nullhypothese behauptet, die erwartete Rendite von MA50 sei gleich null oder kleiner.
- Die Teststatistik zu diesem Signal ist die mittlere Rendite, die der Backtest der Regel in einer historischen Stichprobe liefert.
- Das Signal der VX-Kalenderspread-Strategie ist das Verhältnis aus Back- und Front-Kontrakt.
- Gleitender Durchschnitt und Standardabweichungen dieses Verhältnisses verwenden einen Lookback von 15 Tagen.
- Das Signal der ES-VX-Strategie ist die Abweichung des Portfoliowerts um mindestens eine Standardabweichung der Residuen, die im Trainingsset bestimmt wurden.
- Im Beispiel der verrauschten Reihe signalisiert der Cuscore bis Zeitpunkt 15 eine hohe Wahrscheinlichkeit einer Trendzunahme und eine oder zwei Perioden später praktische Sicherheit.
- Die modifizierte Cuscore-Statistik lautet Q als Summe der Terme (yt minus β̂t mal t) mal t, wobei β̂t der geschätzte aktuelle Steigungskoeffizient ist.
- In den Beispielen mit konstantem bekanntem Trend wurde der Koeffizient β im Cuscore auf 1,0 gesetzt; Finanzreihen liefern diese Änderungsrate nicht fertig mit.
- Liegt keine Steigungsänderung vor, ist Q identisch null; der Wendepunkt im Cuscore zeigt das Eintreten der Änderung.
- Wird statt der wahren Steigungen durchgehend 1,0 unterstellt, zeigt der Cuscore zusätzlich, dass die Reihe mit kleinerer Steigung als unterstellt beginnt und zu einer größeren wechselt.
- Katastrophenbewegungen werden fünf Zeitschritte nach Beginn identifiziert, und die Trendschätzung schließt mindestens die fünf jüngsten Beobachtungen aus.
- Der Cuscore für das Ende sucht einen Spike in der Gegenrichtung des Katastrophenaufbaus, und ein Spike darf eine oder zwei Perioden umfassen.
- Die lokale Steigung β̂t gleich 0,25 mal (EWMA zum Zeitpunkt t minus EWMA zum Zeitpunkt t minus 4) zeigt die Änderung ohne die Trägheit des EWMA-Cuscore, verschlechtert sich bei bescheidenem Rauschen aber erheblich.
- Eine Analysemethode hat die Form: Wenn A geschieht, dann ist B wahrscheinlich.
- Märkte haben viele Dimensionen; mehrere Analysemethoden sollen einen Trade bestätigen.
- Alles zuerst an historischen Daten und danach im Markt mit echtem Geld testen.
- Märkte ändern sich; man braucht verschiedene Werkzeuge für Bullenmärkte, Bärenmärkte und Übergangsphasen sowie eine Methode, diese Lagen zu unterscheiden.
- Der ernsthafte technische Analyst sucht das Kräfteverhältnis von Bullen und Bären und setzt auf die stärkere Gruppe; sind beide etwa gleich stark, bleibt er draußen, bis einigermaßen klar ist, welche Seite gewinnt.
- Jeder Preis ist ein momentaner Wertkonsens, und Preise sowie Volumen samt ihren Indikatoren spiegeln das Mengenverhalten.
- Das System oder die Methodik des Tradingplans erzeugt die Kauf- und Verkaufssignale.
- Die Regeln legen fest, was der Preis tun muss, um das endgültige Signal für den Markteinstieg zu geben, in welchem Bereich auf den Trigger gewartet wird und wie der Preis sich bewegen muss, bevor er die Zone erreicht.
- Die Definition des Einstiegstriggers gehört mindestens in die Strategie, neben Kontextanalyse, Marktstruktur, Handelszonen, Szenarioprognose und Trade-Arten.
- Auf H4, täglich und wöchentlich heißt Geduld, die Kerzen sich entwickeln zu lassen, bevor ausgeführt wird.
- Der Einstieg wird nicht vorweggenommen; gewartet wird, bis das Signal voll entwickelt ist.
- Wie ein Scharfschütze wird gewartet, bis der Markt das Signal gibt, das das System sucht, und dann ohne Emotion abgedrückt.
- Stimmen die Bedingungen nicht, ist Nichtstun besser; zweifelhafte Ausführungen sind das Produkt der Ungeduld.
- Das vFMSS-Signal besteht aus Kerzenzählen und spezifischen Kerzenbedingungen für starke Pullbacks oder eine Trendwende.
- Befolgt wird nur, was der Indikator sagt; RSI, Volumen und die übrigen Informationen werden ignoriert.

## Funktionsweise

- Bei Paar- und anderen Arbitragestrategien hängen die Handelssignale oft von den Differenzen der Preisquotes verschiedener Instrumente ab.
- Bei Währungspaaren ist oft das Ratio statt des Spreads ein guter Indikator.
- Eine praktische Umsetzung einer linearen Handelsstrategie sind Bollinger-Bänder mit Scaling-in.
- Ein Wechsel der Ausgabe von +1 auf −1 verlangt, die bisherige Long-Position zu schließen und eine neue Short-Position zu eröffnen.
- Ein Wechsel von +10 auf +5 verlangt, die Long-Position von 10 Kontrakten auf 5 zu senken, also 5 zu verkaufen.
- Regeln mit Schwelle erzeugen das Signal, wenn die Zeitreihe die Schwelle nach oben oder nach unten kreuzt.
- Bei der Moving-Average-Cross-Regel ist die Ausgabe +1, solange die Zeitreihe über ihrem gleitenden Durchschnitt liegt, und sonst −1.
- Bei einer festen Schwelle von 75 ist die Ausgabe +1, wenn die Reihe über der Schwelle liegt, und −1 zu allen anderen Zeiten.
- Bei mehreren Schwellen löst nicht der bloße Zustand das Signal aus, sondern ein Ereignis: das Kreuzen einer bestimmten Schwelle in einer bestimmten Richtung.
- Das Aufwärtskreuzen der oberen Schwelle setzt +1, und dieser Wert bleibt, bis das Abwärtskreuzen der unteren Schwelle −1 setzt.
- Nach traditioneller Lesart ist das Signal der Moving-Average-Cross-Regel +1, wenn die Reihe über dem Durchschnitt liegt, und −1, wenn sie darunter liegt.
- Die inverse Regel signalisiert genau umgekehrt: −1 oberhalb des Durchschnitts und +1 unterhalb.
- Signale werden aus den tatsächlichen Marktdaten gebildet, nicht aus der detrendeten Reihe; detrendete Daten dienen nur der Renditeberechnung.
- Der technische Analyst legt für das Data Mining die Zielvariable fest, also das Problem, das die Software lösen soll.

## Voraussetzungen

- Es wird angenommen, dass alle vom Verfahren benötigten Marktinformationen bekannt und öffentlich verfügbar sind, wenn das Verfahren die Empfehlung erzeugt.

## Anwendung im Trading


## Regeln und Kriterien

- Der Lookback von Durchschnitt und Standardabweichung wird auf die gerundete Halbwertszeit gesetzt und nicht frei optimiert.
- Der Preis des Einheitsportfolios ist sein Marktwert, analog zum Preis eines Fonds oder ETF.
- Linear bedeutet, dass die Stückzahl proportional zum Z-Score ist, nicht der Marktwert der Anlage.
- Weil diese Regel nur eine Schwelle verwendet, sind die Signale gegenseitig ausschließend und die Zustände erschöpfend: die Reihe liegt entweder darüber oder darunter, und die Signale können nicht miteinander in Konflikt stehen.
- Eine gehaltvolle Prognose muss ausdrücklich oder klar implizit machen, welche Ergebnisse sie als falsch erweisen.
- Eine Prognose, die nicht klar macht, welche künftigen Ereignisse Vorhersagefehler sind, sagt im Kern, dass jedes Ergebnis eintreten kann.
- Drei Wege, einer subjektiven Prognose Gehalt zu geben, sind ein künftiger Bewertungszeitpunkt, das höchste noch zulässige gegenläufige Ausmaß und die Vorhersage eines festgelegten günstigen Ausmaßes vor einem festgelegten ungünstigen Ausmaß, also X Prozent günstig vor Y Prozent ungünstig.
- Die Prüffragen lauten, wie viel gegenläufige Bewegung die Prognose als Irrtum erwiese, welche Ergebnisse ausgeschlossen sind, und wann sowie unter welchen Bedingungen sie bewertet werden kann, etwa nach Zeitablauf, Preisänderung oder einer bestimmten Indikatorentwicklung.
- Die objektiven Regeln stufen einen Kandidaten eindeutig als Schulter-Kopf-Schulter oder als Nicht-Schulter-Kopf-Schulter ein.
- Das Verkaufssignal der Abbildung ist die Kreuzung der Nackenlinie, ein Short-Signal ist aber erst zulässig, nachdem der Zigzag die rechte Schulter erkannt hat.
- Liegt die rechte Schulter nur 4 Prozent über der Nackenlinie und die Filterschwelle bei 10 Prozent, ist ein Einstieg 4 Prozent unter der Schulter kein zulässiges Signal; gewartet wird auf die Bewegung, die die rechte Schulter identifiziert.
- Ohne die Erfüllung von Kopfhöhe, vorherigem Aufwärtstrend, vertikaler und horizontaler Symmetrie sowie der Abschlusszeit gibt es kein gültiges Signal.
- Trendregeln erzeugen Long- und Short-Positionen anhand des aktuellen Trends der von der Regel untersuchten Datenreihe. Der Kanalausbruch geht long, wenn die Reihe das Maximum der letzten n Perioden ohne die aktuelle Periode überschreitet, und short, wenn sie unter das entsprechende Minimum fällt.
- Die getesteten Rückschauen des Kanalausbruchs sind 3, 5, 8, 12, 18, 27, 41, 61, 91, 137 und 205 Tage, getrennt um ungefähr den Faktor 1,5.
- Extrem- und Übergangsregeln erzeugen Long und Short, wenn die untersuchte Reihe einen extrem hohen oder extrem niedrigen Wert erreicht oder wenn sie einen Übergang zwischen Extremwerten vollzieht.
- Divergenzregeln erzeugen Signale, wenn der S&P 500 in die eine Richtung trendet und eine begleitende Datenreihe in die andere. Nach Heiby lag eine Divergenz vor, wenn eine kanalnormierte Reihe über 74 lag, oberes Quartil der 50-Tage-Spanne, und die andere unter 26, unteres Quartil.
- Die Kanalnormierung skaliert die aktuelle Lage im Kanal auf den Bereich 0 bis 100. Am Maximum der Rückschau ist der Wert 100, am Minimum 0, und 50 bedeutet die Mitte. Die Formel teilt die Differenz aus aktuellem Wert und Minimum durch die Differenz aus Maximum und Minimum und multipliziert mit 100.
- Ein linear gewichteter gleitender Durchschnitt über vier Tage glättet Indikatoren, die signalisieren, wenn der Indikator eine kritische Schwelle über- oder unterschreitet. Die Glättung mildert zu viele Signale, die eine ungegättete Fassung durch Hin- und Herpendeln um die Schwelle erzeugen würde.
- Die Grundform einer Indikatorformel in der Skriptsprache ist der Operator, gefolgt von seinen Argumenten. Der gleitende Durchschnitt braucht zwei Argumente, die Datenreihe und die Zahl der Perioden der Rückschau.
- Verschachtelung macht die Ausgabe eines Operators zum Argument des nächsten. Die 60-Tage-Kanalnormierung eines 10-Tage-Durchschnitts des Dow Jones Transportation Index wird als Kanalnormierung des Durchschnitts dieser Reihe geschrieben.
- Zweigs Volumenregel signalisiert Long, wenn das tägliche Verhältnis von Aufwärts- zu Abwärtsvolumen an der NYSE innerhalb von drei Monaten an zwei Fällen den Wert 9 überschreitet.
- Ein Grundsatz der technischen Analyse in diesem Abschnitt ist, dass Preise und Renditen in Trends laufen, die rechtzeitig genug erkennbar sind, um Gewinne zu erzeugen.
- Die Trendregeln nutzen den Channel-Breakout-Operator und geben +1 oder −1 aus; von 40 Reihen wurden 39 verwendet, der Eröffnungskurs des S&P 500 wurde als redundant zum Schluss ausgeschlossen.
- Getestet wurden die Look-backs 3, 5, 8, 12, 18, 27, 41, 61, 91, 137 und 205 Tage, etwa um den Faktor 1,5 gestuft, woraus 858 Trendregeln entstehen, 429 traditionelle und 429 inverse.
- Die Namenssyntax, verschieden von der Syntax der Indicator Scripting Language, lautet Regel TT oder TI, Eingabereihennummer, Look-back.
- TT-15-137 ist die traditionelle Trendregel auf Eingabereihe 15, Cumulative Money Flow, mit einem Look-back von 137 Tagen; TI-40-41 ist die inverse Trendregel auf Reihe 40, den Quality Spread, mit 41 Tagen.
- Extremwert-Regeln beruhen darauf, dass eine Reihe Information trägt, wenn sie ein extremes Hoch oder Tief annimmt oder zwischen Extremen wechselt.
- Hohe und tiefe Extreme lassen sich über feste Schwellen definieren, wenn Mittelwert und Schwankungsbreite relativ stabil sind, die Reihe also stationär ist.
- Alle Eingaben der Extremwert-Regeln wurden mit dem Kanalnormierungsoperator stationär gemacht, nachdem ein viertägiger linear gewichteter Durchschnitt geglättet hatte: CN(LMA(Input Series, 4), N-days).
- Vier Schwellenübertritte sind möglich, und jede Extremwert-Regel definiert Long-Einstieg und Short-Ausstieg sowie Short-Einstieg und Long-Ausstieg über je eines davon, was 12 Typen ergibt.
- Weil die 12 Typen alle Möglichkeiten abdecken, wurden keine zusätzlichen inversen Extremwert-Regeln aufgenommen; Typ 7 ist die Umkehrung von Typ 1, Typ 8 die von Typ 2, und so weiter.
- Die komplexere Signalregel nimmt eine Long-Position und wird durch vier optimierbare Parameter festgelegt: Spanne des kurzen gleitenden Durchschnitts, Spanne des langen gleitenden Durchschnitts, rsi_max und rsi_min.
- Ein Diffusionsindikator wendet dieselbe Regel, etwa ein Kreuz des gleitenden Durchschnitts, auf alle Zeitreihen eines festgelegten Universums an, zum Beispiel alle NYSE-Aktien.
- Jede Reihe wird als Aufwärtstrend oder Abwärtstrend eingestuft, je nach ihrer Lage zum eigenen gleitenden Durchschnitt. Der Wert des Diffusionsindikators ist der Prozentsatz der Reihen im Aufwärtstrend und liegt zwischen 0 und 100.
- Auf dem fertigen AUD.CAD ist das Signal nicht der Z-Score, sondern das Vorzeichen von Schluss minus 20-Tage-Durchschnitt. Die Position ist das um einen Tag verzögerte negative Vorzeichen. Der Rollover steckt in der Rendite, nicht im Signal.
- Das Handelssignal eines Kalenderspreads hängt im Modell nicht vom Spot ab, nur von der Rollrendite. Der Z-Score wird auf diese Rollrendite gebildet, mit einem Lookback gleich ihrer Halbwertszeit von etwa 36 Tagen.
- Ist dieser Z-Score positiv, wird die Ausgangsposition long fern und short nah umgekehrt. Ist er nicht endlich, ist die Position null.
- Im ungleichen Währungspaar bleibt das Signal der negative Z-Score des Portfoliomarktwerts über 20 Tage, während die Hedge Ratio selbst aus 250 Tagen kommt.
- Positives absolutes Momentum liegt vor, wenn die Überschussrendite, Rendite minus Treasury-Bill-Satz, über die letzten 12 Monate über null liegt, und negatives, wenn sie darunter liegt.
- Für den S&P 500 heißt ein positives Signal, investiert bleiben, und ein negatives Signal, in den Barclays US Aggregate Bond Index zu wechseln.
- Das relative Signal wählt den besseren von S&P 500 und ACWI ex-US nach der Performance des letzten Jahres.
- Das GEM-Signal investiert in den so gewählten Index, wenn er die US-Treasury-Bills geschlagen hat, und sonst in US-Aggregate-Anleihen.
- Das Vorzeichen der 12-Monats-Überschussrendite des S&P 500 bestimmt den Trend aller verwendeten Aktienindizes.
- Beide Signale werden jeden Monat neu berechnet, ohne den letzten Monat auszulassen.
- Absolutes Momentum ist positiv, wenn die Überschussrendite, Assetrendite minus Rendite der Treasury Bills, über die Formationsperiode positiv ist. In diesen Zeiten wird eine Long-Position in den gewählten Assets gehalten.
- Wird die Überschussrendite negativ, wird das Asset verlassen und in 90-Tage-US-Treasury-Bills gewechselt, bis das absolute Momentum wieder positiv ist.
- Die Positionen werden monatlich neu bewertet und angepasst.
- Dual Momentum Sector Rotation ist vollständig in Aktiensektoren, solange absolutes Momentum keinen Abwärtstrend des US-Aktienmarktes anzeigt, und wechselt dann das gesamte Vermögen in den Barclays Capital U.S. Aggregate Bond Index. Die Sektoren selbst werden nach relativer Stärke gleichgewichtet ausgewählt.
- Global Balanced Momentum wählt auf der Festzinsseite das über die Lookback-Periode stärkste Instrument aus Long Treasuries, globalen Staatsanleihen, US-High-Yield und 90-Tage-Treasury-Bills. Dieselbe Regel kann bei schwachen Aktien auch den Aktienanteil dorthin legen.
- Das Absolute-Momentum-Signal verlangt nur zu prüfen, ob die Renditen gegenüber Treasury Bills im vorangegangenen Jahr gestiegen oder gefallen sind.
- Die ersten Regeln für Paare sind mathematische Ausdrücke des sichtbaren Spread-Bildes, ohne einen erklärenden Prozess.
- Für einen Spread von minus 2 bis 6 Dollar, wie CAL gegen AMR, lautet das Signal: die Wette eingehen, wenn der Spread 4 Dollar ist, und sie auflösen, wenn er 0 Dollar ist.
- Das Paarsignal lautet: die niedriger notierte Aktie kaufen und die höher notierte leerverkaufen, wenn der Spread weit ist, und die Positionen auflösen, wenn der Spread sich schließt.
- Regel 2 ändert das Signal am engen Spread: nicht auflösen, sondern Long und Short umkehren, sodass immer eine Position offen ist.
- Regel 3 definiert ein zweites Signal: eine weitere Wette auf die Schrumpfung, sobald der Spread auf 6 Dollar steigt.
- Die Grundwette ist die Konvergenz, nachdem die Preise eines historisch ähnlichen Paares auseinandergelaufen sind.
- Ein A-Trade ist ein selbst definiertes Setup mit hoher Wahrscheinlichkeit eines exzellenten Trades. Kerry Lovvorn 2012: Wer seinen A-Trade nicht kennt, hat im Markt nichts zu suchen. Perfekt garantiert keinen Gewinn, meint aber einen starken positiven Erwartungswert und ein Muster, das man schon gehandelt hat und das sich vertraut anfühlt.
- Elders A-Trades sind eine Divergenz zusammen mit einem falschen Bruch, oder ein Rücksetzer zur Value Zone. Sieht er keinen A-Trade, griff er früher zu B-Trades und an sehr ruhigen Tagen zu C-Trades. Die Frage, ob dies ein A-Trade ist, steht seitdem auf dem Bildschirm. Die Zahl der Nicht-A-Trades sank, und die Equity-Kurve stieg steiler.
- Die Kaufnote lautet (Hoch minus Kaufkurs) geteilt durch (Hoch minus Tief). Beispiel: Hoch 20 Dollar, Tief 19 Dollar, Kauf 19,25 Dollar, Note 75 Prozent. Über 50 Prozent ist sehr gut. 100 Prozent ist der tiefste Tick des Tages und nicht einzuplanen. 0 Prozent ist der höchste Tick und die Mahnung, keine ausreißenden Kurse zu jagen.
- Die Verkaufsnote lautet (Verkaufskurs minus Tief) geteilt durch (Hoch minus Tief). Beispiel: Hoch 20 Dollar, Tief 19 Dollar, Verkauf 19,70 Dollar, Note 70 Prozent. Über 50 Prozent ist sehr gut, also die obere Hälfte der Bar. 0 Prozent ist der Verkauf am tiefsten Tick und die Mahnung, früher zu verkaufen statt zu paniken.
- Die Tradenote lautet (Verkauf minus Kauf) geteilt durch (Kanalhoch minus Kanaltief) am Einstiegstag. Ein Kanal, der 90 bis 95 Prozent der Preise der letzten 100 Bars enthält, begrenzt die normale Bewegung. Zulässig sind Kanäle parallel zum EMA, Autoenvelope, Keltner oder ATR, solange die Wahl gleich bleibt. 30 Prozent oder mehr der Kanalhöhe sind ein A-Trade. Auf das Maximum zu schießen, ist sehr gefährlich.
- ADSK am 10. Februar 2014: Hoch 52,49 Dollar, Tief 51,75 Dollar, oberer Kanal 53,87 Dollar, unterer 47,61 Dollar, Kauf 51,77 Dollar, Kaufnote 97 Prozent. Verkauf am Donnerstag bei Hoch 54,49 Dollar und Tief 53,39 Dollar zu 53,78 Dollar, Verkaufsnote 35 Prozent, Tradenote 32 Prozent. Unter 400 Dollar Gewinn auf 200 Stück, aber 32 Prozent des Kanals sind ein A.
- Die bullische Divergenz ist vollständig, wenn das MACD-Histogramm nach roten Bars auf der ersten blauen Bar nach oben tickt und der Schluss über dem Bruchniveau liegt. Ein Histogrammgebiet, das null nicht nach oben kreuzt, ist ein einziger Boden.
- System und Strategie werden gleichbedeutend benutzt. Beide meinen einen Trade-Plan. Im September 2013 waren drei Systeme aktiv, nummeriert 1, 4 und 7. Die fehlenden Nummern sind aufgegebene Strategien. Eine Idee außerhalb der drei Systeme ist kein Signal.
- Der Scanner definiert kein Einstiegssignal. Er markiert nur, dass Teil C einer möglichen Divergenz beginnt. Einstieg, Ziel und Stop schreibt der Händler selbst, nachdem er das Vollständigkeitsniveau bestimmt hat.
- Ein handelbares Signal der Strategie „false breakout with a divergence“ ist ein Trade-Apgar von 7 oder höher ohne eine Zeile mit null. Darunter wird die Aktie verworfen.
- Weekly Impulse: null bei Rot, eins bei Grün, zwei bei Blau auf dem Wochenchart. Rot verbietet den Kauf, Grün ist in Ordnung und kann zu spät sein, Blau nach Rot bedeutet, die Bären Kraft verlieren, und ist eine gute Kaufzeit. Der Daily Impulse nutzt dieselben Schwellen.
- Der Tagespreis erhält null über dem Wert, eins in der Value-Zone und zwei unter dem Wert.
- Der False Breakout erhält null, wenn keiner vorliegt, eins, wenn er schon geschehen ist, und zwei, wenn er kurz bevorsteht.
- Perfection erhält null, wenn keine der zwei Zeitebenen perfekt aussieht, eins, wenn nur eine, und zwei, wenn beide. Für den Einstieg muss mindestens eine Zeitebene ein perfektes Muster der Strategie zeigen.
- Diese fünf Fragen gelten für dieses eine System. Andere Systeme brauchen einen anderen Test. Eine rote Antwort kann um den Preis ergänzt werden, ab dem sie auf Gelb oder Grün springt; erst dieses Niveau hebt den Score.
- Das Signal ist ausgelöst, sobald die Einstiegsbedingungen erfüllt sind, auch wenn der Preis schon 10 Prozent in Handelsrichtung gelaufen ist; der verspätete Einstieg wird im Journal als nicht perfektes Timing markiert, weil ein Bot den Zeitpunkt der Erfüllung genommen hätte.
- Der Entry-Trigger ist die erste Bedingung, zum Beispiel ein RSI-Crossover bei einem Preis über dem VWAP; die Bestätigung ist ein zusätzliches Argument, der Re-Entry die Bedingung für einen neuen Einstieg nach dem Stop. Long und Short werden getrennt definiert.
- Ein Nachkauf bei 17 Dollar, obwohl die Bedingungen nur zwischen 10 und 16 Dollar gelten und der mittlere Einstieg bei 13 Dollar liegt, ist kein Signal der Strategie, sondern der emotionalen Strategie, und wird getrennt ausgewertet.
- Spielraum und Gefühl sind kein Signal, dessen Erfolg sich automatisieren oder in der Trefferstatistik abbilden lässt.
- Drei Indikatoren aus drei Kategorien müssen konkrete Bedingungen liefern, sonst entsteht kein handelbares Signal; nach 20 Trades wird entschieden, ob ab 100 Trades je Richtung aufsteigend, absteigend und seitwärts getestet wird.
- Ohne eine so klare Definition, dass das Setup aus dem Schlaf rezitiert werden kann, bleibt die gezeigte Performance mehrdeutig: sie kann gegen BTC oder gegen den Dollar gerechnet sein, auf 15 Minuten Live-Handel beruhen oder aus einem Marktregime stammen, das nicht mehr gilt.

## Risiken und Grenzen

- Ein Datenfehler, der einen Spread von 5 auf 6 Dollar erhöht, also um 20 Prozent, kann ein Signal auslösen, das der wahre Spread nicht ausgelöst hätte.
- Eine vorherige Festlegung, wann und wie die Prognose bewertet wird, nimmt den nachträglichen Spielraum.
- Selbst ein profitabler Track Record solcher Prognosen lässt offen, was er darstellt, weil subjektive Prognosen unbestimmt abgeleitet werden und Studien zeigen, dass Experten Information von Urteil zu Urteil nicht konsistent verbinden.
- Bei demselben Marktdatenmuster zu verschiedenen Zeiten ist es gut möglich, dass derselbe subjektive Analyst nicht dieselbe Prognose gibt, unter anderem wegen Ermüdung und Langeweile.
- Bedeutungsvolle Track Records können auch aus konkreten Echtzeit-Transaktionsempfehlungen entstehen.

## Beispiele

- Hayes leitet aus sechs einander ausschließenden Zuständen eines Diffusionsindikators ein binäres Signal ab, indem er einem Zustand +1 und den anderen fünf −1 zuweist.
- Die sechs Zustände entstehen aus der Zone zwischen Schwellen wie 40 und 60 und aus der Richtung über die jüngsten fünf Wochen.
- Ist Big Mo über 60 und die Richtung aufwärts, nennt Hayes eine Jahresrendite des Value Line Composite Index von 50 Prozent, und dieser Zustand trat zwischen 1966 und 2000 etwa 20 Prozent der Zeit auf.
- Ist Big Mo über 60 und die jüngere Änderung negativ, ist die annualisierte Marktrendite null, und dieser Zustand trat etwa 16 Prozent der Zeit auf.
- Tabelle 2.1 ordnet subjektiven Signalen ein erwartetes Ergebnis zu: einem Head-and-Shoulders-Top einen Abwärtstrend, einer vollendeten fünften Elliott-Welle eine Korrekturwelle, einem starken Aufwärtstrend mit anschließender Flagge die Fortsetzung des Aufwärtstrends und extrem bullischen Stimmungswerten einen Bärenmarkt.
- Die Prognose, der Markt steige um mehr als 10 Prozent vom aktuellen Niveau, bevor er um mehr als 5 Prozent fällt, wird durch jeden Rückgang von mehr als 5 Prozent vor einem Anstieg von 10 Prozent als Fehler eingestuft.
- Die Prognose, der Markt steige um unendlich viel Prozent, falle um 100 Prozent oder tue irgendetwas dazwischen, ist nicht falsifizierbar, und dieser Mangel ist offensichtlich.
- Die Aussage, auf Basis der Indikatoren bullisch zu sein, lässt unklar, wann der Anstieg eintreten könnte und unter welchen Umständen sie falsch wäre.
- Das Beispiel geht long im S&P 500, wenn der Schlusskurs des Dow-Jones-Transportation-Average geteilt durch den Schlusskurs des S&P 500 größer ist als der 50-Tage-Durchschnitt dieses Verhältnisses, sonst short.
- Verwendet werden Verhältnis, gleitender Durchschnitt, der Vergleich Größer-als, die Bedingung Wenn-dann-sonst, die Konstante 50 und zwei Datenreihen.
- Das Data Mining fand, dass dieser Spezifikationssatz besser abschnitt als jede andere geprüfte Alternative.
- Bei der Kreuzung zweier Durchschnitte ist das Signal das Kreuzen des kurzen Durchschnitts über oder unter den längeren; die Parameter sind die beiden Rückblickfenster.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 1–20 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-001-p001-p020|S. 1–20]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 77–96 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-005-p077-p096|S. 77–96]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 134–153 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-008-p134-p153|S. 134–153]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 153–172 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-009-p153-p172|S. 153–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 210–229 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-012-p210-p229|S. 210–229]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 400–419 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-022-p400-p419|S. 400–419]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 457–476 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-025-p457-p476|S. 457–476]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 134–153 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-008-p134-p153|S. 134–153]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-002-p020-p039|S. 20–39]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-018-p324-p343|S. 324–343]]
- The New Trading For a Living.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-019-p343-p362|S. 343–362]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 419–438 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-023-p419-p438|S. 419–438]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 172–191 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-010-p172-p191|S. 172–191]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 248–267 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-014-p248-p267|S. 248–267]]

## Verwandte Themen
