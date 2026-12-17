---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/03 - Unterstützungen & Widerstände/03 - Unterstützungen & Widerstände|03 - Unterstützungen & Widerstände]]"
weitere_hauptthemen: []
unterthema: "Reaktionen"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-15
---

# Breakout


## Kurzdefinition

- Der Channel-Breakout-Operator CBO hat in der Indicator Scripting Language zwei Argumente: Indicator gleich CBO(Time Series, n).
- Die Swing-Breakout-Einstiegsstrategie eröffnet long oder short einen Tick über dem jüngsten Swing-Hoch oder unter dem jüngsten Swing-Tief, sobald die Trade-Bedingungen erfüllt sind.
- Die zwei in diesem Buch empfohlenen Einstiegsstrategien sind der Momentum-Reversal-Trailing-One-Bar-High/Low und der Swing-Breakout.

## Kernaussagen

- Ein Gap-up oder Gap-down war früher oft ein starkes Ausbruchssignal, besonders mit Volumenbestätigung.
- Solche Gaps sind heute selten und weitgehend auf Aktienmärkte beschränkt, die am nächsten Tag zum elektronischen Handel aufschließen.
- Ein Ausbruch aus einer Konsolidierung zusammen mit Volumen ist immer ein starkes Signal.
- Nach bestandenem Test mit niedrigem Volumen nehmen die Insider den Markt höher; der Test ist ihre Ansage, dass der Ausbruch nach oben kommt.
- Scheitert der Test mit hohem Volumen, geht der Markt zurück in die Kongestion, und der Ausbruch wird erst nach einem weiteren Test neu angesetzt.
- Der Ausbruch aus der Akkumulation läuft zunächst stetig und mit durchschnittlichem Volumen, ohne Eile, weil der Großteil der Distribution erst an der Spitze zu den höchsten Preisen stattfindet.
- Sobald der Preis die Stauzonen von Akkumulation oder Distribution verlässt, ist die nächste Phase der Kampagne im Gang.
- Nach einem gescheiterten Test kehrt der Markt in die Stauzone zurück, spült den Gegendruck aus und bereitet einen neuen Ausbruch mit erneutem Test vor.
- Je länger ein Markt auf einem bestimmten Niveau seitwärts läuft, desto wahrscheinlicher werden Ausbruch und Umkehr.
- Der Bruch aus der Stauzone ist der Auslöser, entweder die Fortsetzung des laufenden Trends zu bestätigen oder eine Umkehr zu signalisieren.
- Ein gültiger Bruch braucht klaren Abstand über der Decke, einen eindeutig definierten Schluss darüber und starkes, steigendes Volumen.
- Ein paar Ticks über oder unter der Linie sind kein Ausbruch. Die Linien sind elastisch.
- Ein Ausbruch aus einer langen Stauzone nach oben auf einer Kurslücke ist ein starkes Signal und wird mit Volume Price Analysis bestätigt.
- Ein Ausbruch auf hohem Volumen zusammen mit einer höheren Eröffnungslücke ist keine Falle nach oben, sondern eine echte Bewegung, weil das Volumen sie ausweist.
- Sieht man unter dem Ausbruch ein starkes Volumenfundament, steigt das Vertrauen, die Position zu nehmen und zu halten. Bei einem schwachen Fundament wartet man auf weitere Signale.
- Nach einer langen Stauzone wird auf einen klaren Schluss deutlich außerhalb der Zone gewartet. Die erste weite Kerze kann diesen Schluss liefern, und das Volumen muss den Bruch bestätigen.
- Eine ausgedehnte Stauung braucht für den Wegbruch erheblichen Aufwand. Die Käufer müssen den Markt klar anheben.
- Die Richtung ist gleichgültig, gebrochen werden kann die Decke oder der Boden.
- Gehandelt wird der mit Volumen bestätigte Bruch.
- Eine Stauzone kann den laufenden Trend fortsetzen oder in eine Umkehr übergehen. Eine Kerze, die sofort auf gutem Volumen davonläuft, war nur eine Pause und keine ausgebildete Stauung.
- Je länger die Ursache in der Stauung aufgebaut wurde, desto länger soll der folgende Trend dauern.
- Beim Pennant gibt es vor dem Bruch meist keinen Hinweis auf die Richtung. Für einen Trendtrade wird auf den Ausbruch gewartet.
- Je länger die Spannung im Pennant anhält, desto stärker ist die Entladung.
- Das Auslösen von Stops ist eine zusätzliche Momentum-Ursache vor allem auf kurzen Horizonten und führt oft zu Breakout-Strategien.
- Breakout-Momentum bedeutet, dass ein Preis eine Trading Range überschreitet.
- Die Opening-Gap-Strategie ist eine Breakout-Strategie, die bei manchen Futures und Währungen funktioniert.
- Breakout-Momentum kann durch das Auslösen von Stop-Orders entstehen.
- Ein Beispiel steigt zum Market Open ein, ein anderes intraday an verschiedenen Unterstützungs- oder Widerstandsniveaus.
- Nach der Doktrin der technischen Analyse sollen Aufwärtsausbrüche Aufwärtstrends vorhersagen; bleibt der Aufwärtstrend aus, ist das als Prognosefehler zu zählen.
- Beobachtet wird, dass ein Aktienindex wie der Dow-Jones-Durchschnitt oder der S&P 500, sobald er über seinen 200-Tage-Durchschnitt steigt, über die nächsten mehreren Monate in der Regel weiter zulegt.
- Die Hypothese 200-H lautet, dass Aufwärtsdurchbrüche des 200-Tage-Durchschnitts durch den DJIA im Durchschnitt über die nächsten drei Monate profitable Long-Positionen erzeugen.
- Die Nullhypothese Null-200 lautet, dass Aufwärtsdurchbrüche eines 200-Tage-Durchschnitts über die folgenden drei Monate keine Gewinne erzeugen.
- Trotz extremer Einfachheit hat sich der Kanalausbruch-Operator als so wirksam erwiesen wie komplexere Trendfolge-Methoden.
- In der Praxis wird der Kanal mit jedem neuen Datenpunkt neu gezeichnet. Die Rückschau auf der Zeitachse ist konstant, die vertikale Breite passt sich dynamisch der Spanne der Reihe über die letzten n Perioden an.
- Diese dynamische Spanne kann die Wahrscheinlichkeit falscher Signale senken, die durch einen Anstieg der Volatilität der Reihe entstehen und nicht durch eine tatsächliche Änderung ihres Trends.
- Der Zweck aller Methoden der Trendidentifikation ist, am zugrunde liegenden Rauschen vorbeizusehen, an den erratischen Bewegungen, die bedeutungslos scheinen, und die aktuelle Richtung der Reihe zu finden. In der Fallstudie identifiziert der Kanalausbruch die Trends der Trendregeln.
- Die Turtles, eine Gruppe von Rohstoffhändlern, handeln auf der Grundlage von Ausbrüchen.
- Eine Bullenfalle oder ein Breakout Failure liegt vor, wenn die Preise kurz nach dem Ausbruchsdurchbruch das Ausbruchsniveau in der Gegenrichtung wieder durchstoßen.
- Dieses Wieder-Durchstoßen wird Turtle-Soup-Signal genannt, weil die Turtles bei Breakout Failures in Schwierigkeiten geraten.
- Aus längerfristiger Sicht ist ein Ausbruch des XAU aus der mehr als einjährigen Trading-Range nach oben wahrscheinlich, nicht nach unten, und zwar in einen neuen Bullentrend zu einem neuen Hoch.
- Über etwa ein Jahr machte das XAU mehrere Wochentiefs und danach Anstiege über mehrere Wochen, brach aber nie zu einem neuen Hoch aus. Die Strategie blieb dieselbe: long für einen möglichen bullischen Ausbruch positionieren.
- Ein Bruch über 825,50 im Februar-2008-Goldfuture ist ein erster möglicher Long-Einstieg, auch wenn der Kurs vorher auf 808 bis 800 zurücklaufen kann, entsprechend 807 bis 797 in den kontinuierlichen Tagesdaten.
- Solange Silber den ersten kleineren Widerstand bei 1485 nicht bricht, fehlt dem Aufwärtsschub zusätzliche Kraft; ein Ausbruch darüber würde Gold und Silber nach oben stärken.
- Breakout-Momentum-Strategien liegen vor, wenn der Preis eine Handelsspanne überschreitet, und auf der kurzen Zeitskala führt das Auslösen von Stops oft zu solchen Strategien.
- Ein Beispiel steigt zur Markteröffnung ein, ein anderes intraday an verschiedenen Unterstützungs- oder Widerstandsniveaus.
- Die Opening-Gap-Strategie ist die zum Buy-on-Gap gegenläufige Momentum-Strategie: Futures oder Währungen werden bei einem Gap-up gekauft und bei einem Gap-down leerverkauft.
- Die lange Pause über Nacht oder am Wochenende macht den Eröffnungspreis oft deutlich verschieden vom Schluss, sodass Stop-Orders auf verschiedenen Preisen bei der Eröffnung zugleich ausgelöst werden und eine Kaskade auch weiter entfernte Stops treffen kann.
- Alternativ können wesentliche Ereignisse über Nacht das Gap-Momentum auslösen.
- Auf den Dow-Jones-STOXX-50-Index-Futures FSTX an der Eurex liefert die Strategie vom 16. Juli 2004 bis 17. Mai 2012 eine APR von 13 Prozent und eine Sharpe Ratio von 1,4.
- Long, wenn das Open über dem Vortageshoch mal (1 plus 0,1 mal der um einen Tag verschobenen 90-Tage-Standardabweichung der Close-to-Close-Renditen) liegt; Short spiegelbildlich unter dem Vortagestief. Die Position ist plus 1 oder minus 1, die Rendite ist Position mal (Open minus Close) geteilt durch Open.
- Dieselbe Strategie auf GBPUSD, mit Close um 17:00 Uhr ET und Open um 5:00 Uhr ET zur Londoner Eröffnung, ergibt vom 23. Juli 2007 bis 20. Februar 2012 eine APR von 7,2 Prozent und eine Sharpe Ratio von 1,3.
- Die meisten Devisenmärkte sind von Freitag 17:00 Uhr bis Sonntag 17:00 Uhr geschlossen; dieses Wochenend-Gap ist ein natürliches Gap für die Strategie.
- Die besten Elliott-Muster entstehen aus wichtigen langfristigen Ausbrüchen aus ausgedehnten seitwärtigen Basismustern, wie bei Kaffee, Sojabohnen, Zucker, Gold und Silber zu verschiedenen Zeiten in den 1970ern.
- Zum Stand von 1978 sind wahrscheinlich zwei Primary-Wellen abgeschlossen, und die dritte Primary des Cycle ab 1974 sollte einen Ausbruch zu neuen Allzeithochs begleiten.
- Der Ausbruch nach oben aus dem trägen inversen Schulter-Kopf-Schulter-Muster im Dow fiel auf Freitag, den 14. April 1978. Montag, der 17. April, war der explosive Tag mit einem Rekordumsatz von 63,5 Millionen Aktien.
- Die Charts von Kmart und Houston Oil and Minerals brechen ihre langfristigen Unterstützungskanallinien erst, nachdem zufriedenstellende Wellenzählungen abgeschlossen sind.
- Bricht die RS-Linie des UK FTSE nach oben gegen den World Stock Index aus und die des schwedischen Marktes nicht, ist bei ignorierten Währungsschwankungen allein aus dieser Beziehung der FTSE der bessere Kauf.
- Der Bruch einer starken Aufwärtstrendlinie im NASDAQ/S&P-Verhältnis zusammen mit einem vollendeten Schulter-Kopf-Schulter-Top zeigt, dass der S&P den NASDAQ nun übertrifft; der NASDAQ wird geshortet und der S&P gekauft, ohne dass eine der Komponenten den eigenen Trend umgekehrt haben muss.
- Ein Schluss, der den Preis über den gleitenden Durchschnitt und über die Abwärtstrendlinie hebt, gibt eine vernünftige Chance, dass der Preis steigt. Im Beispiel lag die Schwelle bei 19,50 Dollar.
- In choppy Bedingungen waren die erfolgreichen Trades selektiver, geringer an der Zahl, nahe den Rändern der Trading-Ranges platziert und kürzer gehalten.
- Sie nutzten Ausbrüche, Fehlausbrüche oder die Rückkehr in die Range.
- Verlusttrades in denselben Phasen lagen eher in der Mitte der Range, wurden länger gehalten und drehten, bevor ferne Kursziele erreicht waren.
- Nach einem entschiedenen Ausbruch nach oben wird der frühere Widerstand zur Unterstützung. Die Barriere wird mit jedem Berühren und Abprallen stärker.
- Amateure folgen Ausbrüchen. Profis faden sie, handeln also dagegen.
- Märkte verbringen mehr Zeit in Trading Ranges als in Trends. Die meisten Ausbrüche aus diesen Ranges sind Fehlausbrüche und saugen Trendfolger ein, kurz bevor der Preis zurückläuft.
- Ein echter Ausbruch nach oben soll nicht von einem Rücklauf in die Range gefolgt werden.
- Echte Ausbrüche werden von schwerem Volumen bestätigt und davon, dass Indikatoren neue Extreme in Richtung des neuen Trends erreichen. Falsche Ausbrüche haben tendenziell leichtes Volumen und oft Divergenzen zwischen Preis und Indikator.
- Ein Ausbruch ist oft von einem dramatischen Volumenanstieg begleitet, weil Verlierer zu den Ausgängen laufen.
- Ein Ausbruch auf niedrigem Volumen zeigt wenig emotionales Engagement für den neuen Trend und deutet an, dass die Preise in ihre Trading Range zurückkehren.
- Schrumpfendes Volumen bei Rally-Versuchen begleitet falsche Aufwärtsausbrüche.
- Liegen die Preise in einer Trading Range und bricht das On-Balance Volume auf ein neues Hoch aus, ist das ein Kaufsignal; bricht es auf ein neues Tief nach unten, ist das ein Short-Signal.
- Ein Ausbruch des Accumulation/Distribution auf ein neues Hoch kann dem Kurs-Gap vorausgehen und zeigt Käufe, bevor der Preis folgt.
- Die endgültige Bestätigung einer wichtigen Umkehr ist die Fähigkeit des Marktes, über das Hoch der letzten Rally zu steigen, im Beispiel um 150 am 18. Dezember.
- Am 3. Januar steigen die Durchschnitte über 152 und bestätigen damit eine Aufwärtsschwingung, die sich zu einem Anstieg von erheblichem Ausmaß entwickeln kann.
- Am 3. Januar geht der Durchschnitt in neues Hochgebiet und überwindet die vorherigen Hochs vom 18., 19. und 20. Dezember und vom 2. Januar.
- Das Volumen nimmt auf den Rally-Tagen vom 30. Dezember bis zum 3. Januar tendenziell zu, ein für einen bullischen Trend kennzeichnendes Zeichen.
- Am 9. Februar, nach einem Schluss fast am Hoch am vorigen Samstag, wird mit 160 5/8 neues Hochgebiet erreicht. Das ist das Markup.
- Eine seitliche Spanne ist eher Absorption als Distribution, wenn das Volumen auf der Reaktion niedrig bleibt und die Abnehmer auf der nächsten Reaktion prompt erscheinen, wenn die Preisbewegung sich in eine vergleichsweise kleine Spanne verengt, statt halbwegs zum vorigen Tief zurückzufallen, und wenn nach der Rezession das Volumen stetig aufbaut, während die Stützpunkte angehoben werden. Das ist typisch für den Abschluss von Akkumulation oder Absorption vor dem Mark-up.
- Arbeitet der Preis an die Obergrenze einer Trading Range und bricht auf großem Volumen aus, ist jemand bereit, alle überhängenden Angebote um die früheren Hochs aufzunehmen, um den Preis höher zu drücken. Beim Abwärtsbruch gilt das umgekehrt. Der Erfolg hängt vom Marktzustand ab. Die Regel ist nicht mechanisch anzuwenden.
- Schweres Volumen beim Vorstoß in neues Hochgebiet über der vorigen Handelszone betont die Bedeutung des Ausbruchs. Gekauft wird in der Session mit engem Stop oder erst, wenn der Preis die früheren Hochs durchbricht, um den Schluss dieses Tages oder die nächste Eröffnung.
- Solange der Markt in der Zone arbeitet, bleibt die Haltung neutral. Erst die Seite, auf der er die Zone verlässt, entscheidet.
- Nach dem Mark-up wird das untere Niveau der verlassenen Handelszone als neue kritische Unterstützung definiert, und die Long-Stops werden auf etwa einen Punkt dieser Tiefs nachgezogen.
- Wie auch immer die Aktie aus der Spanne 46 bis 50 ausbricht, ist ein beträchtlicher Swing zu erwarten, aufwärts oder abwärts; viel hängt davon ab, wie sie sich auf der Rally zurück Richtung 50 verhält.
- Der nächste Punkt oder zwei ist entscheidend: eine erneute Reaktion von 50 würde die Verteilung bestätigen, und ein Gang auf 47 ergäbe auf dem 3-Punkt-Chart noch tiefere Kurse als die zuvor bei 50 angezeigten 12 Punkte.
- Der Vorstoß auf 51 1/4 kann zunächst wie ein falscher Move einen Punkt über der Formation wirken, der Shorts mit Ein-Punkt-Stops über den alten Hochs fangen soll; der weitere Anstieg auf 53 widerlegt diese Lesart.
- Berührt der Preis 36, steht die Aktie wieder auf dem Sprungbrett für ein scharfes Mark-up; der Operator kann sie nicht länger unten halten, ohne eine Menge Aktien zu verkaufen.
- Der Lauf auf 61 7/8 mit hohem Volumenschub fängt die über 60 angesammelten Short-Stops und hakt Käufer, die jeden Anstieg auf ein neues Hoch mechanisch als Kaufsignal nehmen.
- Der New York Times Average arbeitet einige Zeit zwischen 88 und 95 und verlässt die Spanne auf der Oberseite nach einer Basis von sieben 90ern; 7 mal 3 sind 21 Punkte über 88 bis 90, Ziel 309 bis 311, und das wurde das endgültige Hoch.
- Vom Apex um 300 ist ein sehr wichtiger Move zu erwarten, je nachdem, auf welcher Seite der Markt die Spanne 293 bis 311 verlässt.
- Der 3-Punkt-Chart sagte, beim Verlassen von 300 gehe es entweder auf 377 oder auf 264 und dann wahrscheinlich auf 227, weil das Angebot auf der 300er-Linie 84 Punkte beträgt; man soll den Ausbruch beobachten und mit ihm gehen.
- Der Durchschnitt hielt weder bei 300 noch bei 293 und machte 290; bei 292, 291 oder 290 war es gerechtfertigt, alle Longs zu verlassen und die Short-Seite zu nehmen.
- Die zwei Ausrutscher unter die Juli-August-Zone auf 74 und 72 erscheinen als Shake-outs und nicht als gültige Abwärtsausbrüche; das hartnäckige Halten von 93 bis 95 in der Spanne 88 bis 95 gibt die Anzeige eines neuen Advances.
- Manche erkennen das Sprungbrett nur am Bruch einer alten Widerstands- oder Unterstützungslinie in höheres oder tieferes Gebiet; Wyckoff setzt den Beginn an den Boden der Akkumulation oder in die oberen Niveaus der Verteilung.
- Es ist schlechte Praxis, eine Aktie nur deshalb zu kaufen, weil sie eine etablierte Supply Line durchstoßen oder eine ausgedehnte Stauzone verlassen hat, und aus keinem anderen Grund.
- Der Bruch einer Trendlinie allein ist weder abschließend noch umfassend; entscheidend ist, wie die Linie gebrochen wird und unter welchen Bedingungen der Schrittwechsel erfolgt.
- Die Qualität von Kauf oder Verkauf an und um den Durchstoß entscheidet, ob eine weitere Bewegung in Durchbruchsrichtung oder nur eine vorübergehende Änderung vorliegt.
- Steigt der Preis mit einem Maß an Kraft durch die Supply Line, also mit zunehmendem Volumen oder einem wesentlichen Preisgewinn oder beidem, ist das eine ziemlich abschließende Anzeige, dass die in der Spanne erzeugte Nachfrage freigesetzt wird und ein lohnender Aufwärtsmove wahrscheinlich beginnt.
- Ein solcher Durchbruch lässt sich vor seinem Eintreten voraussehen, und eine Long-Position kann genommen werden, bevor der Anstieg beginnt, wenn das Verhalten in der Formation schon die Vorbereitung eines wesentlichen Anstiegs gezeigt hat.
- Ein entschiedener Bruch einer mittleren Trendlinie impliziert gewöhnlich eine relativ weiter reichende Fortsetzung in Durchbruchsrichtung als der Bruch einer kleinen Linie.
- Ausnahme: ein Wechsel des kleinen Trends kann zugleich den Beginn eines neuen mittleren oder großen Trends anzeigen, wenn die Lage dafür steht.
- Die Pattstellung am Scharnier löst sich nach oben, wenn die Kurse durch das Vormittagshoch stoßen und die Aktivität beim Anstieg durch die früheren Tops zunimmt. Dann haben die Bullen genug Gefolgschaft, um die Bären zum Rückzug zu zwingen.
- Am Morgen des 29. August brechen die Bullen die Widerstandslinie und drücken die Summe der fünf Führer auf ein neues Hoch bei 421. Publikum und Boardrooms lesen den Bruch als Sieg und erschöpfen die restliche Kaufkraft.
- Die Führer geben den ganzen Gewinn der ersten Ausbeulung bei noch sehr hohem Volumen und sehr hoher Aktivität sofort wieder ab. Der Bruch hält nicht und markiert den Höhepunkt des Anstiegs.
- Im Koordinieren von Balken- und Figure-Chart ist die Action der Ausbruch über die jüngste Handelsspanne, im Beispiel bei 77 Dollar um den 15. August.
- Der Test ist der Rücklauf zum Ausbruchspunkt, im Beispiel bei 72 Dollar, und das Ende dieses Rücklaufs ist der Last Point of Support.
- Im Merrill-Lynch-Chart bewiesen Ausbruch und Test, dass der Aufwärtstrend aus der Spanne von 65 bis 72 Dollar nach dem Anstieg von 54 auf 81 Dollar wieder aufgenommen wurde.
- Auf der Kaufseite liefert Wyckoff Jumps und Backups, also Ausbrüche und Rückläufe, entlang der Oberkante einer Trading Range.
- Auf der Verkaufsseite, am unteren Rand eines Distributionsmusters, liegen der Breakdown und sein Test.
- Ist die Position in der Kaufzone aufgebaut und verlassen Aktie oder Markt die Basis, läuft der Anstieg weiter, weil neue Gruppen Kaufkraft auf die begrenzte verfügbare Menge bringen.

## Funktionsweise

- Die meisten Währungsmärkte sind von Freitag 17:00 Uhr bis Sonntag 17:00 Uhr geschlossen; das ist eine natürliche Lücke für diese Strategien.
- Die lange Zeit ohne Handel macht den Eröffnungspreis oft deutlich verschieden vom Schluss, sodass Stop-Orders auf verschiedenen Preisen an der Eröffnung gleichzeitig ausgelöst werden.
- Die Ausführung kann kaskadieren und auch weiter vom Open entfernte Stops auslösen.
- Alternativ können über Nacht wesentliche Ereignisse eingetreten sein, und viele Nachrichtenarten erzeugen Momentum.
- Die Trendregeln der Fallstudie nutzen den CBO, der die Eingangsreihe in eine binäre Reihe aus +1 und −1 verwandelt.
- Die Erkennung von Trendumkehren durch den CBO unterliegt einem Lag zwischen der tatsächlichen Umkehr der Reihe und dem Zeitpunkt, zu dem der Operator sie entdeckt.
- Ein kürzerer Look-back macht den CBO empfindlicher und mindert den Lag, erhöht aber die Zahl falscher Signale; zwischen Lag und Treffsicherheit besteht ein Zielkonflikt.
- Optimal ist, was die Leistung des Indikators maximiert, etwa die Durchschnittsrendite oder die risikobereinigte Rendite.
- Weil sich das Verhalten der Finanzmarkt-Zeitreihen über die Zeit ändert, würde sich auch der optimale Look-back des CBO ändern; adaptive CBO-Versionen wurden in der Fallstudie nicht verwendet.
- Zeitreihenoperatoren umfassen unter anderem den gleitenden Durchschnitt, die gleitende Kanalnormalisierung, also die Stochastik, Ausbruchskanäle und gleitende Steigungen.
- Der erste Schutzstop liegt einen Tick jenseits des Swing-Hochs oder Swing-Tiefs, das vor dem Einstieg entstanden ist.
- Das Prinzip ist, dass Umkehr oder Trendfortsetzung vorbereitet sind und der Trade erst ausgeführt wird, wenn der Markt ein Swing-Extrem in der erwarteten Richtung nimmt.
- Neben der Momentumumkehr ist der Swing-Breakout eine der zwei objektiven Einstiegsstrategien; beide zusammen genügen.
- Ist das Setup erfüllt, bleibt über Art, Preis und ersten Schutzstop keine weitere Entscheidung.
- Sind die Bedingungen für einen Trade erfüllt, wird ein Go-long- oder Go-short-Einstieg einen Tick über beziehungsweise unter dem jüngsten Swing-Hoch oder Swing-Tief ausgelöst.
- Der initiale Schutz-Stop-Loss wird einen Tick unter beziehungsweise über dem Swing-Hoch oder Swing-Tief platziert, das vor dem Einstieg entstanden ist.
- Das Prinzip ist, dass die Bedingungen für eine Umkehr oder eine Trendfortsetzung erfüllt sind und der Trade eingegangen wird, wenn der Markt ein Swing-Hoch oder Swing-Tief in der erwarteten Trendrichtung über- oder unterschreitet.
- Ein Breakaway-Gap entsteht, wenn der Preis aus einer Trading Range ausbricht.
- In Tabells Schilderung der Pools vor 1929 folgt der Breakout auf die Markup-Phase, nachdem der Pool alles akkumuliert hat, was er akkumulieren konnte, und geht der Liquidation mit enormem Gewinn voraus.
- Die Action ist der Ausbruch über die jüngste Trading Range, im Merrill-Lynch-Chart bei 77 Dollar um den 15. August; der Test ist der Rücksetzer auf den Ausbruchspunkt bei 72 Dollar.
- Dieser Endpunkt bei 72 Dollar ist der Last Point of Support, von dem die Ursache auf dem Figure Chart gemessen und eine Long-Position eröffnet wird.
- Die Zählung entlang der 72-Dollar-Linie des Ein-Punkt-Umkehrcharts ergab eine Aufwärtsprojektion von 27 Punkten und ein Ziel von 92 bis 99 Dollar.
- Zuerst wird auf dem Balkenchart der Abschluss der horizontalen Formation über Action und Test erkannt, danach wird auf dem Figure Chart gezählt.
- Nach dem panischen Abverkauf und der Akkumulation bei niedrigen Kursen führt der Composite Operator den Ausbruch nach oben bei gutem Volumen an und beginnt damit die Markup-Phase.

## Voraussetzungen

- Ein Ausbruch aus der Akkumulation wird erst dann als tragfähig gelesen, wenn ein erfolgreicher Test auf niedrigem Volumen gezeigt hat, dass der Verkauf absorbiert ist.
- Ein neuer Trend, der gerade so begonnen hat, wird kaum sofort wieder umgekehrt, besonders wenn diesem Test ein erfolgreicher Check gefolgt ist.

## Anwendung im Trading

- Entspricht die Balance der eigenen Zeitebene, wird jeder Ausbruch aus dieser Balance mitgenommen und auf Fortsetzung geprüft.
- Kommt der Markt aus der Balance, den Breakout mitnehmen. Nach einem neutralen oder balancierenden Tag mit dieser Auktion handeln; es gibt immer mindestens eine kurzfristige Gelegenheit.
- Fällt der Preis unter die Range des Vortags, ist mit der Bewegung zu gehen, mit der Erwartung, dass die Value zum Preis gezogen wird.
- Das Volumen muss bestätigen, dass tiefere Preise zusätzliche Aktivität anziehen.
- Frühe hohe Überzeugung lässt ein gestrecktes Profil erwarten; bleibt es aus, ist auszusteigen, auch wenn der Preis weiter läuft.
- Beim Open-Drive und beim Open-Test-Drive wiegt der frühe Einstieg schwerer als die perfekte Trade Location. Wer den Rücksetzer abwartet, verpasst den Bruch oft.
- Ein laufendes Profil ab der Periode des Bruchs, getrennt von den früheren Perioden, überwacht den Übergang.
- Liegt die Kerze in einer Preiszone, in der der Markt früher bereits drehte, liefert das zusätzlich einen Hinweis auf die mögliche Tiefe der Bewegung nach dem Ausbruch.
- Drei Folgen sind klar: eine bestehende Position in Ausbruchsrichtung wird gehalten, ohne Position ist der bestätigte Bruch der Einstieg, eine Umkehr gegen die Position ist der Ausstieg.
- Viele Trader handeln nur Ausbrüche. Die Zone wird mit Pivots definiert, die Preisaktion mit Volumen-Preis-Analyse gelesen, und die Position kommt, wenn das Volumen den Bruch bestätigt.
- Nach dem Bruch werden die alten Zonen zu zukünftigen Plattformen und zu Zielen für das Management des Ausstiegs.
- Ist der bestätigte Bruch da, kann mitgegangen werden. Darunter liegt dann ein tiefes natürliches Schutzpolster, und der Stop sitzt unter dem letzten Pivot-Tief.
- Volumen kann die Nachricht bestätigen. Reagiert der Markt mit hohem Volumen, haben die Market Maker die Meldung als gute Nachricht bestätigt.
- Die fünf getesteten Trendfolge-Systeme waren Channel-Breakout, das Kreuz zweier gleitender Durchschnitte, zwei Fassungen von Momentum und MACD gegen seine Signallinie.
- Der Ausbruch des britischen Pfunds auf ein neues Tief nach einem monatelangen Bärentrend ist für Swingtrader typischerweise ein sehr bärisches Signal, kann aber bei erfüllten Wellen 1 bis 4 gerade dann nahe am Ende des Bärentrends liegen, wenn viele Trader extrem bärisch sind.
- Im ursprünglichen Trading for a Living empfahl Elder, Longs über dem Hoch des Vortags ausbrechen zu kaufen und Shorts unter dem Tief des Vortags zusammenbrechen zu lassen, also eine Kräuselung in Richtung der Gezeit.
- Der Nachteil waren weite Stops. Ein Kauf über dem Hoch des Vortags mit Stop unter dem Tief dieses Tages kann nach einem Tag mit weiter Range einen weiten Stop bedeuten, also viel Geld im Risiko oder eine kleinere Position.
- War der Tag vor dem Ausbruch sehr eng, setzt ein Stop direkt unter seinem Tief den Trade dem Risiko aus, vom Marktrauschen ausgestoppt zu werden.
- Die Technik bleibt gültig, Elder nutzt sie aber selten. Mit leicht verfügbaren Intraday-Daten wechselt er auf 25-Minuten- und 5-Minuten-Charts und nutzt Daytrading-Techniken für den Einstieg in Swing-Trades.
- Wer keine Live-Daten hat und die Order morgens legen muss, bevor er für den Tag geht, soll statt einer Prämie für den Ausbruchskauf die durchschnittliche EMA-Durchdringung nutzen und im Rücksetzer unter dem Wert kaufen.
- Die Kauforder auf Stop liegt bei 17 1/8, weil der Ausbruch aus der langen Zone 14-16 nach oben die Aktie nach zehn Wochen Vorbereitung auf das Sprungbrett setzt; man kauft auf der Aufwärtswelle, bleibt nahe am Boden und zahlt einen bescheidenen Aufschlag für die Versicherung, dass der Move wirklich startet.
- Fällt der Kurs zurück, wird die Stop-Kauforder nicht ausgeführt, und man bleibt frei für die weitere Entwicklung.
- Haben die Sponsoren genug, stoßen sie die Aktie prompt durch den Widerstand bei 16; dann bleibt noch Zeit einzusteigen.
- Soll der vom Figure Chart versprochene Anstieg von 8 Punkten sofort erfüllt werden, muss das Markup auf anhaltendem Volumen weiterlaufen oder zumindest so wenig reagieren, dass das Momentum nicht verloren geht.
- Stop-Orders dienen auch dazu, neue Trades zu Preisen über oder unter dem laufenden Markt zu beginnen.
- Ein Buy-Stop eröffnet einen neuen Long über dem laufenden Markt und kann über den Broker auf dem Parkett in der üblichen Weise gelegt werden.
- Ein Sell-Stop, der einen neuen Short unter dem Markt eröffnen soll, darf nach einer Regel der Stock Exchange nicht auf dem Parkett liegen. Stattdessen beobachtet der Broker das Tape und verkauft zum Markt leer, sobald der genannte Kurs gedruckt wird. Das ist eine Market-Order auf der Short-Seite.
- Ein kaufender Stop wird genutzt, wenn die Erfüllung eines verlangten Rally-Zeichens einen weiteren Anstieg oder den Beginn eines wichtigen Vorstoßes ohne weitere wesentliche Reaktion erwarten lässt und das Verpassen der ersten Bewegung an diesem Tag den Trade oder einen höheren Preis kosten würde.
- Diese Lage besteht am Ende einer Akkumulation oder Absorption, wenn die Aktie auf dem Sprungbrett steht, wenn sie auf dem Hinge im toten Punkt steht, oder wenn sie in einer Handelsspanne liegt und ein Überwinden des bisherigen Widerstands einen klaren Markup erwarten lässt.
- Im Beispiel ist der Kurs um 30 bei jedem Rückgang kräftig gestützt. Ein schneller Anstieg auf 32 gilt als Zeichen für das Sprungbrett. Die Order kauft 10 ZYX zu 32 1/8 Stop. Wird 32 1/8 nicht berührt, wird nicht ausgeführt. Läuft der Kurs noch am selben Tag auf 33 oder 34, ist man nahe am Beginn der Bewegung.
- Ein Bruch auf 29 oder 28 bei steigendem Volumen würde in demselben Beispiel einen weiteren sofortigen scharfen Rückgang bringen. Wer den Anstieg für wahrscheinlicher hält und den Markt nicht beobachten kann, bleibt abseits, solange das Aufwärtssignal fehlt.
- Der Nachteil ist, dass das Risiko mit der Ausführung beginnt und sofort ein schützender Stop gelegt werden muss. Nach dem Kauf bei 32 1/8 müsste dieser zweite Stop unter 28 liegen. Weil der Buy-Stop auf einer Aufwärtswelle ausgeführt wird, ist das Risiko größer als beim Kauf um 30.
- Erweist sich der Lauf auf 32 1/8 als Strohfeuer und dreht die Aktie nach unten, schließt der schützende Sell-Stop unter 28 den Trade mit einem verhältnismäßig großen Verlust.
- Ohne große Erfahrung und ohne genau zu wissen, was man tut, besteht die Gefahr, durch den Einstieg per Stop gesägt zu werden. Der Sell-Stop ist die Umkehrung und eröffnet den Short, wenn eine Reaktion auf einen bestimmten Kurs den Beginn eines weiteren Abschwungs oder eines großen Rückgangs ohne weitere wesentliche Rally erwarten lässt.

## Regeln und Kriterien

- Ein versuchter Bruch mit fallendem Volumen führt wahrscheinlich dazu, dass der Preis zum Mittel zurückkehrt.
- Ein versuchter Bruch mit steigendem Volumen zeigt neue aggressive Teilnehmer. Neue Value Areas für alle Timeframes sind dann wahrscheinlich.
- Der Bruch aus der Balance gehört zu den Lagen mit ausgeprägter Veränderung, zusammen mit Short-Covering-Rally und Liquidating Break.
- Range Extension ist die Verlängerung des Profils über die Initial Balance, die Spanne der ersten zwei Handelsperioden. Neues Kaufen darüber zeigt Kaufstärke, Akzeptanz darunter Verkaufsstärke.
- Jeder Bruch aus einer Balance-Area zeigt an, dass Value neu bewertet wird.
- Langfristige Brüche binden Teilnehmer aller Timeframes und können große Momentum-Verschiebungen erzeugen. Kurze Balancen dürfen längere Timeframes übergehen, langfristige Brüche nicht.
- Ein Aufwärtsbruch liegt vor, wenn der Markt aufhört, unter bedeutende Referenzpunkte zu laufen.
- Eine negative Einschätzung wäre bestätigt durch geringeres Volumen in Aufwärtsauktionen, keinen Aufwärtsbruch aus der langfristigen Balance und eine Aufwärtsbewegung, die nicht weit vom unteren Balance-Bereich wegführt.
- Leichte Bracket-Ausweitungen werden bedeutsam, sobald steigendes Volumen einen neuen Trend aus dem Bracket trägt.
- Je breiter die Balance vor dem Ausbruch, desto mehr Zeitebenen sind beteiligt und desto größer ist die Chance auf eine bedeutsame Bewegung.
- Zum Aufwärtstrend hin erzeugen höhere Preise mehr Volumen und den Ausbruch nach oben. Zum Abwärtstrend hin ziehen tiefere Preise mehr Verkauf und den Ausbruch nach unten.
- Eine enge Balance, oft durch Balancen an den Extremen des größeren Brackets, geht dem Ausbruch häufig voraus. Das bleibt eine häufige, keine ausnahmslose Stufe.
- Hohes Volumen und ein Schluss nahe dem Tageshoch zeigen, dass höhere Preise mehr Aktivität anziehen und die Auktion weiterlaufen sollte.
- Neue Kontrakthochs haben echte Stärke, wenn das Volumen das obere Ende der üblichen Spanne überschreitet.
- Eine große Meldung ist häufig der letzte Auslöser für den Übergang vom Bracket zum Trend.
- Ein Breakout aus einer Balance-Area nach einem Inside Day ist ein eigenes Setup.
- Dieses Setup kann ein Trade mit hoher Wahrscheinlichkeit sein.
- Nach dem Breakout ist die Auktion eng auf Fortsetzung zu prüfen.
- Ein Breakout aus einem mittelfristigen Bracket ist für Intermediate- und Long-Term-Händler derselbe Trade, im Unterschied zu Breakouts aus Balance-Areas.
- Bei großen Breakouts laufen mehrere Zeitebenen zusammen, und die Volatilität steigt.
- Für Intermediate Term und Long Term fehlen feste Definitionen; nahezu jeder Breakout aus der Balance kommt infrage.
- Das Gegenteil ist ein Lauf bei abnehmendem Volumen an ein Extrem der Balance.
- Der Breakout mit der längerfristigen Auktion ist bedeutsamer als der gegen sie.
- Bei langfristig fallender Auktion ist der Ausbruch aus einem Inside Day nach unten wahrscheinlicher bedeutsam als nach oben.
- Fehlt unter einem Abwärtsbruch die Balance-Struktur als Unterstützung, kann aus einem kurzfristigen Trade ein bedeutsamer langfristiger werden.
- Käufe in einen Markt ohne strukturelle Unterstützung sollen über Optionen laufen, nicht über Outrights.
- Ein Breakout aus einer Balance-Range wird gesucht, wenn die Bewegung steigendes Volumen anzieht.
- Eine der interessantesten Gelegenheiten entsteht, wenn der Preis knapp über das Extrem einer Balance-Area hinaus auktioniert.
- Breakouts aus Balance-Ranges werden gesucht, wenn die Bewegung zunehmendes Volumen anzieht.
- Setzt sich der Markt nach dem Auslösen der Stops jenseits des Extrem fest, liegt ein Balance-Area-Breakout vor und wird mit dem Ausbruch gehandelt.
- Schwaches Volumen beim Ausbruchsversuch und das Verfehlen des Vortageshochs sprechen gegen einen gelungenen Ausbruch und für die Rückkehr zum Mean.
- Ein Abwärts-Breakout aus mehreren Tagen überlappendem Preis und Value scheitert am langen Buying Tail aggressiver Responsive Buyer.
- Ein Gap abwärts, Zeichen von Krise oder Reorganisation, ein den Tag über elongiertes Profil, ordentliches Volumen und ein Close nahe dem Tief sprechen für eine Fortsetzung des Abwärtsausbruchs am nächsten Tag.
- Verlässt der Markt die Balance, zieht der Ausbruch wahrscheinlich mehrere Zeitebenen an und die Volatilität steigt.
- Verlässt der Preis die Balance, sind Volatilität und Range voraussichtlich größer als innerhalb der Balance.
- Mit dem Verlassen der Balance ändert sich der Status quo, und in der Regel kommen weitere Zeitebenen hinzu.
- Kehrt der Markt nicht in die Range des Vortags zurück, steigen die Chancen auf eine bedeutende Richtungsbewegung in Richtung dieser Eröffnung.
- Scheitert der Blick über ein vorheriges Hoch oder unter ein vorheriges Tief, ist eine Auktion zum gegenüberliegenden Extrem möglich.
- Wird der Preis über oder unter einem bekannten Bracket-Extrem akzeptiert, kann daraus ein neuer Trend werden. Der Bruch ist auf Fortsetzung und Akzeptanz zu prüfen.
- Die größte Chance und das größte Risiko liegen bei einer Eröffnung außerhalb der Range des Vortags, weil der Markt aus der Balance ist.
- Ein Open-Auction außerhalb der Range kann ein Trend Day werden, häufig ein Double-Distribution-Trend-Day.
- Ein initiative Bruch muss neues Geschäft anziehen und sich sofort fortsetzen.
- Öffnet der Markt in der Value und treibt in der ersten halben Stunde heraus, ohne doppelte TPOs, kann das der Ausbruch aus der Balance sein.
- Liegt der Preis danach vollständig außerhalb der Range des Vortags, sind Risiko und Chance hoch und die Range-Schätzung in Initiative-Richtung unbegrenzt.
- Eine Eröffnung außerhalb der Range gilt als akzeptiert, solange der Preis nicht zurückkehrt. Danach läuft der Markt entweder weiter in Ausbruchsrichtung oder hin und her auf den neuen Niveaus.
- Die größte Imbalance entsteht, wenn die Eröffnung jenseits der Range in Ausbruchsrichtung weiterläuft. Gegen diesen Ausbruch zu handeln, ist das größte Risiko.
- Ein Gap ist eine Eröffnung klar außerhalb der Range des Vortags durch Initiative des Other Timeframe und zeigt einen Markt aus der Balance.
- Nach einer engen Initial Balance und einer Eröffnung aus der Balance kann ein Double-Distribution-Trend-Day in beide Richtungen entstehen.
- Nahe einem Referenzpunkt, der Unterstützung oder Widerstand ist, kann der Bruch aus der Trading Range eine Trendsituation auslösen.
- Wird das Bracket-Tief durchhandelt und akzeptiert, verkaufen die Teilnehmer, die auf das Halten gewartet haben, und verstärken die Initiative-Verkaufsauktion.
- Neue Initiative-Aktivität trägt die Fortsetzung über den Referenzpunkt. Das ist der gelingende Ausbruch.
- Der obere Bracket-Rand kann eine Rally nur bremsen. Bricht der Preis durch, setzt sie in der Regel mit erneuerter Kraft fort; das ist vom Short Covering ohne neues Kaufen zu trennen.
- Eine Ledge ist Day-Timeframe-Balance und entspricht dem Ausbruch aus einem längerfristigen Balancebereich. Ihr Bruch ist das Verlassen dieser Balance.
- Mehr als ein paar Ticks von der Ledge weg wird in Ausbruchsrichtung gehandelt, außer bei Nachrichten oder anderen fremden Bedingungen.
- Fehlende Fortsetzung nach der ersten Rally zeigt sich daran, dass jede folgende Halbstundenauktion gleich hoch oder tiefer bleibt und das Hoch nicht erweitert. Hält der Käufer das erreichte Hoch, kann die Rally weiterlaufen.
- Durchstößt eine Preisprobe das Extrem eines Low-Volume-Bereichs, läuft die folgende Bewegung oft schnell durch den Rest des Bereichs.
- Der Bereich gibt nach, bevor er bricht. Unterstützung oder Widerstand fällt oft erst weg, wenn der Preis deutlich hindurch gehandelt hat.
- Baut der Preis jenseits des Low-Volume-Bereichs Akzeptanz auf, sind Strategien auf diesem Bereich zu beenden.
- Auktioniert der Preis über das Bracket-Hoch, kann die Balance verlassen werden. Wird der Preis darüber akzeptiert, werden Shorts geschlossen und Longs mit dem Ausbruch eröffnet.
- Kehrt der Preis am Widerstand ins Bracket zurück, ist der Ausbruch nicht akzeptiert und der Short am Extrem gut platziert. Die Bewegung vom Bracket weg ist oft schnell und in beiden Fällen eng zu überwachen.
- Ein Abwärtsbruch liegt erst vor, wenn Akzeptanz und Folgeaktivität unter dem Bracket sichtbar sind. Sonst läuft der Preis höchstwahrscheinlich zum oberen Extrem zurück.
- In der großen Mehrheit beginnt ein Breakout mit einer Gap oder einer Failed Auction.
- Nach mehreren Tagen überlappender Value zeigt eine Gap-Eröffnung einen Markt aus der Balance, der in Richtung der Gap ausbrechen kann.
- Die subtilere Form testet ein Extrem ohne Fortsetzung und bricht in die Gegenrichtung aus, als Outside Day über beide Extreme der vorigen Session.
- Wegen der Schnelligkeit wird das Verhalten vor der Sonde erkannt und die Order im Voraus gelegt.
- Ein Ausbruch aus der Value wird gewöhnlich in den folgenden Perioden auf Fortsetzung geprüft. Liegt er am oder nahe dem Tagesende, fehlt die Zeit, und Folge und Überzeugung werden erst am nächsten Tag beurteilt.
- Ein Spike beginnt mit der Zeitperiode, die den Ausbruch von der etablierten Value markiert.
- Eine Eröffnung in Richtung des Spikes zeigt, dass die Erkundung weitergeht. Der Markt sucht dann wahrscheinlich neue Value in dieser Richtung.
- Eine Eröffnung über einem Buying Spike wird mit Longs nahe dem oberen Spike-Ende gehandelt. Fällt der Preis in den Spike zurück, kann er sehr schnell laufen.
- Eine Gap ist eine Eröffnung außerhalb der Range des Vortags und zeigt einen Markt aus der Balance. Gehandelt wird mit der Initiative, die sie erzeugt hat; der Stop liegt dort, wo eine Rotation die Gap vollständig löscht.
- Ein Balance-Area-Bruch hat minimales Risiko und sehr hohes Gewinnpotenzial und ist ein fast zwingender Trade.
- Ein solcher Bruch ist gewöhnlich der Beginn einer viel größeren Bewegung. Trades mit dem Initiator sind letztlich früh, auch wenn sie sich nach seitlichen Tagen spät anfühlen.
- Fehlt die Folge und kehrt der Preis in die Balance-Area zurück, wird mit kleinem Verlust ausgestiegen und der Gegenausbruch vorbereitet.
- Schaut der Markt über oder unter die Balance und beschleunigt, ist der Breakout vollendet. Das sind Mitgeh-Gelegenheiten.
- Brüche oder Rallys definieren oft die Extreme der Brackets, die danach entstehen.
- Eine Gap ist eine Eröffnung außerhalb des Hochs oder Tiefs des Vortags. Gemessen wird nicht vom Schluss des Vortags.
- Je größer die Gap, desto kleiner ist die Chance, dass sie noch am selben Handelstag geschlossen wird.
- Je größer die Gap, desto wahrscheinlicher liegen längere Timeframes falsch.
- Längerfristige Händler liegen falsch und müssen in Richtung der Gap handeln, um ihr bestehendes Inventar anzupassen.
- Wie viel klarer Abstand nötig ist, hat keine feste Regel und hängt von Urteil, Erfahrung und dem Preisverhalten des Instruments ab. Sichtbar muss eine Lücke im Schlusskurs der Kerze sein, die die Decke bricht.
- Das Volumen der ersten Bewegung durch die Decke muss stark und steigend sein. Auf einem gültigen Bruch liegt es deutlich über dem Durchschnitt und steigt weiter.
- Ein Rücksetzer zum Test der Decke auf niedrigem oder fallendem Volumen ist danach normal. Abwärts gilt dasselbe durch den Boden, mit niedrigem Volumen auf dem Test und steigendem Volumen im Fall.
- Ein normaler Bruch durch ein Widerstandsgebiet braucht gutes, steigendes Volumen. Stetig und überdurchschnittlich genügt und ist oft besser als explosives Volumen.
- Ein Bruch mit Aufwärtslücke verlangt Volumen deutlich über dem Durchschnitt, bei einer dramatischen Bewegung ultrahohes Volumen.
- Ein normaler Bruch durch Widerstand braucht gutes steigendes Volumen, stetig und überdurchschnittlich, nicht explosiv. Eine Aufwärtslücke verlangt Volumen deutlich über dem Durchschnitt, bei dramatischer Bewegung ultrahohes Volumen.
- Im Equivolume-Chart ist die erwartete Ausbruchsform eine Power-Box, also hohes Volumen und weiter Preis.
- Die zum Buy-on-Gap gegenläufige Momentum-Strategie kauft Futures und Währungen bei einem Gap-up und leerverkauft sie bei einem Gap-down.
- Long, wenn das Open über dem Vortageshoch mal (1 plus 0,1 mal der um einen Tag verschobenen 90-Tage-Standardabweichung der Close-to-Close-Rendite) liegt.
- Short, wenn das Open unter dem Vortagestief mal (1 minus 0,1 mal derselben Standardabweichung) liegt.
- Die Positionsrendite ist die Position mal (Open minus Close) geteilt durch Open; der Ausstieg liegt also am Schluss desselben Tages.
- Der n-Perioden-Kanalausbruch signalisiert Long, wenn die untersuchte Reihe ihr Maximum über die vergangenen n Perioden überschreitet, und Short, wenn sie unter ihr n-Perioden-Minimum fällt.
- Die untere Grenze ist das Minimum der Reihe über die vergangenen n Perioden ohne die aktuelle Periode, die obere Grenze das Maximum über dieselben Perioden ohne die aktuelle Periode.
- Der einzige freie Parameter ist die Rückschau, die Zahl der Zeitperioden, die die Grenzen festlegen. Die Fallstudie testet 11 Rückschauen, deren Längen um ungefähr den Faktor 1,5 getrennt sind: 3, 5, 8, 12, 18, 27, 41, 61, 91, 137 und 205 Tage.
- Je größer die Rückschau, desto breiter der Kanal und desto unempfindlicher der Indikator. Größere Werte von n dienen dazu, größere Trends zu identifizieren.
- Von 40 Eingabereihen dienten 39 den Trendregeln; der Eröffnungskurs des S&P 500 wurde ausgeschlossen, weil er gegenüber dem Schluss redundant ist.
- Jede Trendregel hat zwei Parameter, den CBO-Look-back und eine der 39 Reihen; getestet wurden 3, 5, 8, 12, 18, 27, 41, 61, 91, 137 und 205 Tage, jeweils etwa um den Faktor 1,5 getrennt.
- Daraus entstanden 858 Trendregeln, 429 traditionelle aus 39 mal 11 und zusätzlich 429 inverse Trendregeln.
- Die Benennung lautet TT oder TI, dann Eingabereihennummer, dann Look-back; TT-15-137 ist die traditionelle Trendregel auf Reihe 15, Cumulative Money Flow, mit 137 Tagen, und TI-40-41 die inverse Regel auf Reihe 40, den Quality Spread BAA minus AAA, mit 41 Tagen.
- Neben dem Channel Breakout nennt der Text als weit verbreitete Trendindikatoren gleitende Durchschnitte, Moving-Average-Bänder und Alexander-Filter, auch Zickzack-Filter genannt, beschrieben bei Kaufman.
- Eine Channel-Breakout-Regel gibt nach traditioneller Lesart der technischen Analyse ein Kaufsignal, wenn die Eingabereihe am aktuellen Tag und an allen früheren Tagen im Look-back-Fenster auf dem Maximum steht, und ein Verkaufssignal, wenn sie auf dem Minimum steht.
- Ein Ausbruch aus einer mehrtägigen Konsolidierung nach oben ist Anlass, den Stop unter das Tief dieser Konsolidierung zu ziehen.
- Ein Short kann ausgeführt werden, wenn ein kleineres Swing-Tief oder ein Ein-Bar-Tief unterschritten wird.
- Ein alternativer Auslöser neben dem Bruch des Ein-Bar-Tiefs ist ein Indikator-Kreuz, hier der 3-Minuten-CCI mit Periode 14 unter die Nulllinie.
- Die empfohlenen Einstiegsstrategien sind vollständig objektiv, sobald die Trade-Bedingungen erfüllt sind.
- Zur Gültigkeit eines Ausbruchs gehören die Volatilität des Titels und die Frage, ob der Ausbruch länger als zwei Sitzungen hält. Der Chart-Zeitrahmen ändert die Gültigkeit nicht, nur die Bedeutung: ein Tageschart-Ausbruch ist weniger wichtig als ein Monatschart-Ausbruch.
- Das Volumen eines Aufwärtsausbruchs ist wichtig. Nimmt es beim Ausbruch ab, ist der Ausbruch verdächtig. Steigt es deutlich, gibt das erweiterte Volumen dem Ausbruch Glaubwürdigkeit.
- Der vorherrschende Trend gilt so lange als intakt, bis das Gewicht der Evidenz das Gegenteil zeigt. Der wahrscheinliche Ausbruch liegt in Richtung dieses Trends.
- Nahe der Mitte der Range wird ruhige Vorsicht geprobt, Einstiege liegen nahe den Extremen, und die Kursziele bleiben bescheiden.
- Im Trend wird auf einen Rücksetzer gewartet, bevor eine Position eröffnet wird.
- Die beste Zeit, einen Aufwärtsausbruch auf dem Tageschart zu kaufen, ist, wenn die Wochenanalyse einen neuen Aufwärtstrend nahelegt.
- Profis warten, bis ein Aufwärtsausbruch keine neuen Hochs mehr macht oder ein Abwärtsausbruch keine neuen Tiefs, dann faden sie ihn mit Schutzstop nahe dem letzten Extrem. Das Risiko ist klein, das Potenzial ist die Rückkehr zur Mitte der Stauzone, und die Hälfte der Fälle darf falsch sein.
- Umkehren an einem Niveau geschehen gewöhnlich beim ersten, zweiten oder dritten Treffer. Der vierte Treffer zeigt, dass der Markt wirklich dorthin will.
- Wer einen Ausbruch aus einer Trading Range erwartet, entscheidet, ob er im Vorgriff, während des Ausbruchs oder auf dem Rücksetzer nach einem gültigen Ausbruch kauft.
- Bei Unsicherheit wird die geplante Position in drei Schritten aufgebaut: ein Drittel im Vorgriff, ein Drittel beim Ausbruch und ein Drittel auf dem Rücksetzer.
- Der Abstand vom Einstieg zum Schutzstop mal der Positionsgröße darf nie mehr als 2 Prozent des Kontokapitals sein. Ist das für den Ausbruch nicht einzuhalten, wird der Trade ausgelassen.
- Elders Lieblingsstrategie ist ein falscher Ausbruch mit einer Divergenz. Er nimmt nur Trades, die zu einer seiner Strategien passen.
- Elder verbietet sich, über der oberen Kanallinie zu kaufen und unter der unteren Kanallinie zu shorten.
- Die abgebildete Long-Signallage lautet EMA-Durchdringung oder Aufwärtsausbruch.
- Eine Kauforder einen Tick über dem Hoch des Vortags wird zum Long, sobald die Rally dieses Hoch ausnimmt.
- Wird der Buy-Stop nicht berührt, wird er am nächsten Tag auf einen Tick über den letzten Kursbalken gesenkt und täglich weiter nachgezogen, bis der Einstieg erfolgt oder der Wochenindikator das Kaufsignal aufhebt.
- Im unteren linken Quadranten des Life-Cycle-Modells, der Akkumulation, soll jeder Ausbruch nach oben mit hohem Volumen gekauft werden; erscheinen die Umstände des oberen rechten Quadranten, der Distribution, nicht.
- Der Ausbruch des Preises über ein zentrales Widerstandsniveau gehört zu den Werkzeugen, die einen Wendepunkt anzeigen.
- Der gemeinsame Durchbruch von Trendlinien oder Wendepunkten durch Dow Industrials, Transports, Utilities, S&P und NASDAQ hat wesentlich mehr Gewicht als die Bewegung eines einzelnen Index.
- Ein Ausbruch aus einer Trading Range in beide Richtungen ist gültig, wenn schweres Volumen und ein weiter Preisspread ihn begleiten; die weitere Bewegung läuft wahrscheinlich in der Ausbruchsrichtung, und Markup oder Markdown ist bestätigt.
- Der vierte Schritt der Wyckoff-Methode prüft die Bereitschaft der Aktie, sich zu bewegen, reiht die Titel nach Präferenz und wendet die neun Tests für Kauf oder Verkauf an, an Balken- und Point-and-Figure-Charts.
- Gekauft wird nicht der Ausbruch selbst, sondern der Pullback-Test nach einem Sign of Strength.
- Für die Reakkumulation ist der Bruch der horizontalen Widerstandslinie an der Oberkante der Trading Range der Kauf-Test anstelle des erreichten Abwärtsziels.
- Erscheint ein Keil oder ein Dreieck, wird beim bedeutenden Preis- und Volumenbruch der Widerstands- oder Unterstützungslinie eingestiegen.
- Punkte, die als Jump und Backup gelesen werden, sind legitime Stellen für einen Long.

## Risiken und Grenzen

- Anfang und Ende von Trend oder Balance sind keine exakte Wissenschaft.
- Wer einen langfristigen Bruch aus der Balance nicht erkennt, riskiert große Verluste und verpasste Gelegenheiten.
- Ein blindes Mitgehen der Gap führt in vielen Fällen schließlich zum Erfolg. Ohne Blick auf die frühe Aktivität kann ein zu früher Einstieg unnötiges Exposure erzeugen.
- Je weiter die Gap von der Range des Vortags entfernt ist, desto eher ist der Markt überdehnt. Dann wird die Aktivität kurz nach der Eröffnung beobachtet, bevor der Trade gelegt wird.
- Ein Ausbruch aus einer solchen Preiszone auf niedrigem Volumen ist eine klassische Falle, oft Fake-out genannt. Nur das sichtbare Volumen zeigt sie.
- Sieht man den Aufwand in den nächsten Bars nicht, ist es entweder eine Falle nach oben oder mangelndes Interesse, den Markt jetzt höher zu nehmen.
- Eine Aufwärtslücke auf niedrigem Volumen vor einem früheren Widerstand, an dem der Kurs schon gescheitert ist, ist doppelt verdächtig und kann eine Falle der Insider sein.
- Ein profitabler Backtest eines solchen Aufwärtsdurchbruchs beweist die Hypothese nicht; ein unprofitabler Backtest falsifiziert sie.
- Ein Trend verzeiht einen unsauberen Einstieg, solange die Richtung stimmt. In der Range ist ein präziser Einstieg nötig, weil das Gewinnpotenzial begrenzt ist.
- Der Kauf am 3. Januar auf der Aufwärtswelle ist die am wenigsten günstige der drei Gelegenheiten, weil er das Risiko wesentlich erhöht. Die früheren Verpflichtungen wurden auf Abwärtswellen nahe dem Gefahrenpunkt eingegangen.
- Ein Bruch durch 135 1/2 vom 17. Dezember auf der nächsten Abwärtsschwingung widerruft die Drehung, weil die Liquidation dann nicht abgeschlossen war.
- Der Durchbruch in neues Hochgebiet bei 17 5/8 wird nicht prompt mit einem kräftigen Markup fortgesetzt, weder im Gleichklang mit einem aggressiven Anstieg des Gesamtmarkts noch mit dem weiteren Anstieg des Utilities-Durchschnitts.
- Der schnelle Lauf von fast zwei Punkten ist eine Aussperrbewegung, die die Shorts einnäht und potenzielle Käufer im Schlaf trifft; damit steht die Aktie auf dem Sprungbrett.

## Beispiele

- Procter & Gamble brach aus der mehrmonatigen unteren Stauzone mit einer Aufwärtslücke aus und stieg danach stark.
- Bei Microsoft bestätigte das Volumenhistogramm der dreitägigen Stauung beim Ausbruch ein starkes Unterstützungsfundament.
- Bei Honeywell kam der Ausbruch mit steigendem Volumen, weiten Aufwärtskerzen, hohem Volumen und einer Aufwärtslücke.
- Duke Energy lieferte nach einer Stauzone eine weitere Aufwärtslücke und einen Ausbruch auf hohem Volumen.
- GBP/USD auf 15 Minuten brach nach etwa 70 Kerzen Stau mit einer weiten Aufwärtskerze klar durch die Decke. Das Volumen bestätigte, und es zog an, als der Markt sich entfernte.
- Auslöser war eine britische Datenveröffentlichung. Der genaue Bericht ist für die Beurteilung nebensächlich.
- Auf dem Stundenchart brach der GBP/USD später mit überdurchschnittlichem Volumen aus der nächsten Stauzone.
- Ein Hanging Man mit deutlich überdurchschnittlichem Volumen brach den Boden mit einer weiten Abwärtskerze. Diese Stauung wurde zur Umkehr, nicht zur Fortsetzung.
- Der ES eröffnete am dritten Tag mit einer Aufwärtslücke auf hohem Volumen. Das war ein echter Bruch, im Gegensatz zur Falle vom Vortag auf niedrigem bis durchschnittlichem Volumen.
- Auf den Dow-Jones-STOXX-50-Indexfutures FSTX an der Eurex liefert die Opening-Gap-Strategie vom 16. Juli 2004 bis 17. Mai 2012 eine APR von 13 Prozent und eine Sharpe Ratio von 1,4.
- Dieselbe Strategie auf GBPUSD, mit Close um 17:00 Uhr ET und Open um 5:00 Uhr ET als London-Open, liefert vom 23. Juli 2007 bis 20. Februar 2012 eine APR von 7,2 Prozent und eine Sharpe Ratio von 1,3.
- Die Regel TT-4-91 ist ein 91-Tage-Kanalausbruch und nutzt den Dow-Jones-Transportation-Index als Eingangsreihe 4.
- Sie gab von November 1980 bis Juni 2005 Long- und Short-Signale auf den S&P 500.
- Auf trendbereinigten S&P-500-Daten betrug ihre annualisierte Rendite 4,84 Prozent; die erwartete Jahresrendite einer Regel ohne Vorhersagekraft ist auf solchen Daten null.
- Der Bootstrap-p-Wert 0,0692 gilt als möglicherweise signifikant, sofern dies die einzige zum Backtest vorgeschlagene Regel war; das Ausmaß der Suche kann den p-Wert verändern.
- Die Monte-Carlo-Permutation ergibt einen fast identischen p-Wert.
- Diese Regel und alle anderen in Teil Zwei geprüften Regeln werden in Kapitel 8 im Einzelnen beschrieben.
- Eine Studie von Dunn & Hargitt aus dem Jahr 1970 fand einen Channel-Breakout mit einer Spanne von vier Wochen, Donchians Vier-Wochen-Regel, als bestes von mehreren populären Systemen, getestet auf 16 Jahren Daten von sieben Rohstoffmärkten.
- Kaufman vergleicht Channel-Breakout mit exponentieller Glättung, der Steigung der linearen Regression, Swing-Breakout und Point-and-Figure an Eurodollars über die zehn Jahre 1985 bis 1994.
- In diesem Vergleich hatte die Channel-Breakout-Methode über die zehn Jahre die höchste risikobereinigte Performance.
- Die Erwartung zum 17. August 2007 ist, dass das XAU die lange Range schließlich nach oben verlässt und ein neues Hoch deutlich über dem Juli-Hoch 2007 macht.
- Übersteigt das XAU das Juli-Hoch, liegt die mögliche Belohnung deutlich über dem Dreifachen des Risikos, wenn die Order über dem Hoch vom 17. August ausgeführt wird.
- Der Goldausbruch erfolgte am 26. Dezember, bestätigte Welle 3, brach aus dem Dreieck und schloss die kleine Lücke vom 27. November.
- Der ES-Long wurde als Kaufstop ein Tick über dem kleineren Swing-Hoch bei 1311,00 geplant und bei 1311,25 ausgeführt.
- Die Sojabohnen brachen aus einer sechstägigen Konsolidierung nach oben aus; der Stop wurde auf das Tief vom 29. Juni bei 875 gelegt.
- Vier Sessions nach diesem Ausbruch erreichten die Bohnen am 13. Juli die Oberseite des Regressionskanals.
- Im ES wurde der Short ausgeführt, als das Ein-Bar-Tief 1291,75 genommen wurde, mit Stop bei 1294,50; der alternative Einstieg lag zwei Ticks unter dem nachgezogenen Ein-Bar-Tief von 1291,50.
- Im Costco-Chart wird der Ausbruch nach oben erwartet, weil der vorherrschende Trend als weiter in Kraft angenommen wird, bis er widerlegt ist.
- Gold traf 1.000 Dollar je Unze viermal und fiel jedes Mal zurück. Erst der fünfte Versuch brach darüber, und das Niveau wurde danach zur massiven Unterstützung.
- Dehnt sich die Seitwärtsbewegung von L nach M, würde eine wesentliche Rally am rechten Ende den Preis durch die zuvor etablierte Abwärts-Supply-Line D-K drücken und einen Schrittwechsel von einiger Bedeutung anzeigen, weil die Aktie gefährlich nahe an der kritischen Unterstützung der 30er stand.
- Auf dem 1-Punkt-Figure-Chart reichte die Basis über 46 für eine mögliche Erholung von 13 Punkten auf 57–59 und zeigte im Voraus, dass die nächste Rally die Supply Line A-B-C wahrscheinlich durchstoßen würde; erfüllt, bestätigt das den Wechsel von technischer Schwäche zu technischer Stärke.
- Die scharfe Rally vom 14. Juni durchstieß die Linie bei D entschieden und lenkte die Aufmerksamkeit auf einen möglichen Trendwechsel.
- Am 9. Juli stand die Aktie im toten Punkt des breiten Apex aus A-L und H-K bereit, aus dieser Scharnierlage in einem schnellen Mark-up auszubrechen.
- Auf dem Figure Chart wurde die Abwärtslinie A-B-C scheinbar entschieden durchstoßen, während der Vertikalchart die Rally bei G an der Supply Line als technischen Rebound gestoppt zeigte; bei Widerspruch gilt der Vertikalchart.
- Bei Nokia hätte ein Long auf dem Pullback nach dem Jump über den kleineren Creek um 104 eröffnet werden können, mit Stop unter der Unterstützung um 95; ein Schüler der Methode nimmt ihn typischerweise nicht, weil der Hauptarm des Creek noch vorne liegt.
- Der Einstieg nach dem Sprung über den großen Creek und dem Backup lag in der Nähe von 110 bis 115, mit Verkaufs-Stop knapp unter 100.
- Bei der San Francisco Company waren die Punkte 15 und 16 sowie 17 und 18 Jumps and Backups.
- Der Bruch des Widerstands bei 31 Dollar auf dem Weg zu Punkt 22 auf weiter Aufwärtsbewegung und ausgedehntem Volumen erfüllte den Test der gebrochenen Widerstandslinie.
- Der Ausbruch aus dem Keil durch die fallende Linie, die die Punkte 27 und 30 verbindet, erfüllte denselben Test erneut.
- In der zweiten Aktion hat der Markt alle auf dem Chart sichtbaren Widerstandspunkte überwunden und ist in eine Markup-Phase eingetreten. Das Sign of Strength mit weiter Spanne und schwerem Volumen Ende September und Anfang Oktober bestätigte den Kauf der ersten Sequenz.
- Auf dem Rücklauf-Test oder an jedem Tag danach konnte ein zweiter Kauf gelegt werden.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 62–79 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-006-p062-p079|S. 62–79]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 80–97 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-007-p080-p097|S. 80–97]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 98–117 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-008-p098-p117|S. 98–117]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 120–139 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-010-p120-p139|S. 120–139]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 139–158 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-011-p139-p158|S. 139–158]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 162–181 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-013-p162-p181|S. 162–181]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 181–200 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-014-p181-p200|S. 181–200]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 200–213 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-015-p200-p213|S. 200–213]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 72–78 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-006-p072-p078|S. 72–78]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 79–98 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-007-p079-p098|S. 79–98]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 98–117 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-008-p098-p117|S. 98–117]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 117–136 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-009-p117-p136|S. 117–136]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 136–155 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-010-p136-p155|S. 136–155]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 155–174 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-011-p155-p174|S. 155–174]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 193–212 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-013-p193-p212|S. 193–212]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 212–231 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-014-p212-p231|S. 212–231]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 231–250 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-015-p231-p250|S. 231–250]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 250–269 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-016-p250-p269|S. 250–269]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 269–288 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-017-p269-p288|S. 269–288]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 288–296 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-018-p288-p296|S. 288–296]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 317–336 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-021-p317-p336|S. 317–336]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 336–355 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-022-p336-p355|S. 336–355]]
- A Complete Guide to Volume Price Analysis.pdf, S. 20–39 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-002-p020-p039|S. 20–39]]
- A Complete Guide to Volume Price Analysis.pdf, S. 39–58 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-003-p039-p058|S. 39–58]]
- A Complete Guide to Volume Price Analysis.pdf, S. 58–77 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-004-p058-p077|S. 58–77]]
- A Complete Guide to Volume Price Analysis.pdf, S. 96–115 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-006-p096-p115|S. 96–115]]
- A Complete Guide to Volume Price Analysis.pdf, S. 115–134 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-007-p115-p134|S. 115–134]]
- A Complete Guide to Volume Price Analysis.pdf, S. 134–153 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-008-p134-p153|S. 134–153]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 58–77 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-004-p058-p077|S. 58–77]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 134–153 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-008-p134-p153|S. 134–153]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 229–248 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-013-p229-p248|S. 229–248]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 400–419 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-022-p400-p419|S. 400–419]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 476–495 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-026-p476-p495|S. 476–495]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 495–514 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-027-p495-p514|S. 495–514]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 82–96 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-007-p082-p096|S. 82–96]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 177–196 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-014-p177-p196|S. 177–196]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 215–234 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-016-p215-p234|S. 215–234]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 234–250 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-017-p234-p250|S. 234–250]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 251–270 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-018-p251-p270|S. 251–270]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 270–289 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-019-p270-p289|S. 270–289]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Elliott Wave Principle_ Key to Market Behavior.pdf, S. 96–115 → [[Trading/Pilot/blocks/elliott-wave-principle/elliott-wave-principle-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 58–77 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-004-p058-p077|S. 58–77]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 58–77 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-004-p058-p077|S. 58–77]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 134–153 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-008-p134-p153|S. 134–153]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 210–225 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-012-p210-p225|S. 210–225]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The New Trading For a Living.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-005-p077-p096|S. 77–96]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-009-p153-p172|S. 153–172]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-003-p039-p058|S. 39–58]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-004-p058-p077|S. 58–77]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-007-p115-p134|S. 115–134]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-009-p153-p172|S. 153–172]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-010-p172-p191|S. 172–191]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-013-p229-p248|S. 229–248]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-017-p305-p324|S. 305–324]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-018-p324-p343|S. 324–343]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-019-p343-p362|S. 343–362]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 20–39 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-002-p020-p039|S. 20–39]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 77–96 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-005-p077-p096|S. 77–96]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 96–115 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-006-p096-p115|S. 96–115]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 115–134 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-007-p115-p134|S. 115–134]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 134–153 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-008-p134-p153|S. 134–153]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 172–191 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-010-p172-p191|S. 172–191]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 229–248 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-013-p229-p248|S. 229–248]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 248–267 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-014-p248-p267|S. 248–267]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 93–112 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-009-p093-p112|S. 93–112]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 1–15 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-001-p001-p015|S. 1–15]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 16–18 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-002-p016-p018|S. 16–18]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 19–33 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-003-p019-p033|S. 19–33]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 34–53 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-004-p034-p053|S. 34–53]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 54–73 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-005-p054-p073|S. 54–73]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 73–78 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-006-p073-p078|S. 73–78]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 79–98 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-007-p079-p098|S. 79–98]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 101–111 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-009-p101-p111|S. 101–111]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 112–120 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-010-p112-p120|S. 112–120]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 121–129 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-011-p121-p129|S. 121–129]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 130–149 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-012-p130-p149|S. 130–149]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 168–187 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-014-p168-p187|S. 168–187]]

## Verwandte Themen

- Balance
