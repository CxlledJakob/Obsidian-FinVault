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
aktualisiert: 2026-12-15
---

# Entry-Logik


## Kurzdefinition

- Eine Long-Position bedeutet, das Wertpapier zu besitzen und darauf zu hoffen, es später zu einem höheren Preis zu verkaufen.
- Eine Short-Position bedeutet, das Wertpapier verkauft zu haben, ohne es zu besitzen, mit der Pflicht, es später zurückzukaufen. Der Inhaber gewinnt durch einen späteren Kursrückgang, weil der Rückkauf unter dem Verkaufspreis liegt.
- Neutral bezeichnet den Fall, dass der Anleger keine Position im Markt hält.
- Es gibt genau zwei Einstiegsstrategien, den Trailing-One-Bar-Entry und den Swing Entry. Beide verlangen, dass der Markt sich vor dem Einstieg in die erwartete Richtung bewegt.

## Kernaussagen

- Gehandelt werden Vielfache eines Einheitsportfolios, dessen Stückzahlen der Johansen-Eigenvektor festlegt. Das Vielfache ist negativ, wenn das Einheitsportfolio geshortet wird.
- Der Preis eines Einheitsportfolios ist sein Marktwert, analog zum Preis eines Fonds oder ETF. Hat es nur eine Long- und eine Short-Position in zwei Instrumenten, heißt es gewöhnlich Spread.
- Fortlaufendes Ein- und Aussteigen hat voraussichtlich mehr statistische Signifikanz als Strategien mit komplizierteren und selektiveren Ein- und Ausstiegsregeln.
- Bei VX-Kalenderspreads ist das Signal das Verhältnis aus Back- und Front-Kontrakt, mit einem Lookback von 15 Tagen für gleitenden Durchschnitt und Standardabweichungen.
- Die ES-VX-Strategie shortet das Portfolio aus 0,3906 VX und einem ES, sobald der Portfoliowert um eine Standardabweichung der Trainingsresiduen abweicht.
- Dieselbe lineare Mean-Reversion-Strategie wird auf den 12-Monats-Kalenderspread von CL angewendet.
- Die Vorlage von Moskowitz, Yao und Pedersen kauft bei positiver und verkauft bei negativer 12-Monats-Rendite und hält einen Monat; hier wird täglich entschieden, und jeden Tag nur ein Fünfundzwanzigstel des Kapitals eingesetzt.
- Für TU ist die Long-Bedingung, dass der Schluss über dem Schluss vor 250 Tagen liegt, und die Short-Bedingung, dass er darunter liegt; die Signale der letzten 25 Tage werden zur Positionsgröße aufsummiert.
- Als saubereres Signal dient die verzögerte Rollrendite: long über einer Schwelle, short unter dem Negativen dieser Schwelle, sonst wird eine bestehende Position geschlossen.
- Für TU ist diese Schwelle eine annualisierte Rollrendite von 3 Prozent.
- Weitere Einstiege sind ein neues N-Tage-Hoch, ein Schluss über dem N-Tage-Durchschnitt oder dem exponentiellen Durchschnitt, ein Schluss über dem oberen Bollinger-Band und mehr Aufwärts- als Abwärtstage in einem gleitenden Fenster.
- Der Alexander-Filter kauft, wenn die Tagesrendite um mindestens x Prozent steigt, und verkauft und geht short, wenn der Preis von einem späteren Hoch um mindestens x Prozent fällt, nach Fama und Blume 1966.
- Bei CL wird zum Schluss gekauft, wenn der Preis unter dem von vor 30 Tagen und über dem von vor 40 Tagen liegt; für Shorts gilt das Umgekehrte, und ist keine Bedingung erfüllt, wird glattgestellt.
- Der S&P Diversified Trends Indicator geht einen Future long, wenn er über seinem exponentiellen gleitenden Durchschnitt liegt, und short, wenn er darunter liegt, mit monatlichem Rebalancing.
- Ist die Rollrendite negativ, also Contango, wird der Basiswert gekauft und der Future geshortet; bei positiver Rollrendite, Backwardation, wird umgekehrt gehandelt.
- Short USO und long XLE, wenn CL in Contango ist; long USO und short XLE, wenn CL in Backwardation ist.
- Liegt der VX-Frontkontrakt um 0,1 Punkte mal der Zahl der Handelstage bis zum Settlement über dem VIX, werden 0,3906 VX und ein ES geshortet und einen Tag gehalten; liegt er um denselben Betrag darunter, werden beide gekauft und einen Tag gehalten.
- Die querschnittliche Regel kauft unter 52 physischen Rohstoffen den Future mit der höchsten 12-Monats-Rendite und shortet den mit der niedrigsten, jeweils für 25 Handelstage.
- Bei US-Aktien wird das oberste Dezil der um 12 Monate verzögerten Renditen einen Monat gekauft und das unterste Dezil geshortet.
- Nach News Sentiment wird ein Portfolio mit positiver Sentimentänderung gekauft und eines mit negativer Änderung geshortet.
- Nach dem PRESSURE-Faktor wird das unterste Dezil, also der höchste Verkaufsdruck, geshortet und das oberste Dezil, also der höchste Kaufdruck, gekauft.
- Die Opening-Gap-Strategie kauft, wenn das Open über dem Vortageshoch mal (1 plus 0,1 mal der um einen Tag verschobenen 90-Tage-Standardabweichung der Close-to-Close-Renditen) liegt, und leerverkauft spiegelbildlich unter dem Vortagestief.
- Für GBPUSD wird der Close auf 17:00 Uhr ET und das Open auf 5:00 Uhr ET, die Londoner Eröffnung, gesetzt.
- Die PEAD-Strategie steigt nur ein, wenn die Gewinnmeldung nach 16:00 Uhr ET des vorigen Handelstags und vor 9:30 Uhr ET der heutigen Eröffnung lag.
- Long, wenn die Rendite vom vorigen Schluss zum Open mindestens eine halbe 90-Tage-Standardabweichung dieser Rendite beträgt und eine solche Meldung vorliegt; Short bei höchstens minus einer halben. Die Deutung als gut oder schlecht und der Vergleich mit Analystenerwartungen entfallen.
- Die DRN-Strategie kauft, wenn die Rendite vom Vortagesschluss bis 15 Minuten vor Handelsschluss größer als 2 Prozent ist, und verkauft, wenn sie kleiner als minus 2 Prozent ist.
- Der Ratio Trade tritt dem Bid nur bei, wenn die ursprüngliche Bid-Size viel größer ist als die Ask-Size.
- Beim Ticking liegt die Kauforder auf dem Best Bid plus einem Tick, sofern der Spread größer als zwei Ticks ist.
- Stop Hunting legt große Verkaufsorders, wenn der Preis nah genug an einer Unterstützung ist, um den nächsten Tick nach unten zu treiben.
- Innerhalb des Handelstags zeigen die Kursmuster Momentum und nicht Reversion; Reversion innerhalb des Tages tritt spasmodisch auf, ist schwer vorherzusagen, und Umkehr beschreibt die Dynamik treffender.
- Die Ausbeutung der großen Intraday-Hochfrequenz-Gelegenheit braucht andere Modelle als den traditionellen Mean-Reversion-Typ.
- Eine Wette wird erst eingegangen, wenn die vom Manager festgelegte Mindestrendite, die Hurdle, erfüllt ist, damit keine Ansammlung von Wetten entsteht, die in der Summe probabilistisch sichere Verlierer sind.
- Bei wahrgenommenem erhöhtem allgemeinem Risiko, typischerweise durch gestiegene tatsächliche oder erwartete Volatilität, wird die Hurdle angehoben, um Reversionswetten nicht früh einzugehen, solange die Divergenz noch stark ist, und so Anfangsverluste zu vermeiden und die Rendite zu erhöhen.
- Das Anheben der Hurdle ist eine breite Maßnahme, wenn die Sorge einer allgemeinen Zunahme der Variation gilt, die nicht auf bestimmte Marktsektoren oder Aktien fokussiert ist; sie lässt sich auf bestimmte Sektoren oder andere Aktiengruppen richten, wenn dazu Anlass besteht.
- Wird beim Popcorn-Prozess höhere Volatilität erwartet, werden größere Pops erwartet, und das Warten auf größere Pops ist sinnvoll.
- Bei Katastrophenbewegungen ist längeres Warten in einem lokalen Trend ein Dauerkriterium statt eines Kriteriums der erwarteten Rendite.
- Länger auf einen größeren Aufbau zu warten bedeutet weniger Gelegenheiten, und die katastrophische Reaktion bleibt unverändert, weil sie auf ein altes, nicht wirklich relevantes Benchmark-Niveau zielt statt auf das Mittel.
- Online müssen Handelsentscheidungen getroffen werden, bevor spätere Daten eine Katastrophenbewegung bestätigen können; in Vergangenheitsdaten darf diese Bestätigung der Klassifikation vorausgehen.
- Ein System, das ein Kaufsignal gibt und kein gegenläufiges Verkaufssystem hat, ist nicht präzise entworfen.
- Gut entworfene mechanische Systeme lassen den Händler an jeder lohnenden Bewegung teilnehmen.
- Jedes Signal eines bewährten Systems ist ohne Frage zu befolgen.
- Ein Verlusttrade kann als bezahlte Information gelesen werden, dass der Markt bei anhaltendem Verkauf die Overnight-Tiefs testet, und diese Lesart führte im Beispiel zum nächsten Trade.
- Bauchhinweise aus jahrelangem implizitem Lernen, etwa zu Volumen und Intraday-Stimmung, beruhen nicht auf Hoffnung oder Angst, und die Performance leidet, wenn sie übergangen werden.
- Eine Sieg-Wette zahlt nur bei Platz 1, eine Place-Wette bei Platz 1 oder 2 und eine Show-Wette bei Platz 1, 2 oder 3; alle Wetten haben begrenzte Haftung.
- Technische Systeme nutzen nur die aktuellen Wettbeträge und setzen auf Overlays mit positivem Erwartungswert; fundamentale Systeme nutzen Vergangenheitsdaten aus Racing Forms und setzen, wenn die Gewinnwahrscheinlichkeit die Quote weit genug übersteigt, um den Track Take zu decken.
- Die operative Näherung setzt nur auf das Pferd i*, das (Wi/W) geteilt durch (Pi/P) maximiert, zum Place, und auf j*, das (Wj/W) geteilt durch (Sj/S) maximiert, zum Show; oft ist i* gleich j*, und beides ist an der Totalisatortafel ablesbar.
- Die Einsätze gehen gewöhnlich auf Favoriten und fast immer auf die Pferde mit dem höchsten Verhältnis aus theoretischer Gewinnwahrscheinlichkeit und take-unbereinigter Place- oder Show-Quote.
- Die meisten Einsätze gehen auf Show, und es wird etwa einmal am Tag gesetzt.
- Nebenrechnungen reduzieren die möglichen Wetten eines Rennens gewöhnlich auf drei oder weniger.
- In Exhibition Park wurden nur Pferde mit erwarteter Rendite mindestens 1,20 erwogen, in Santa Anita ab 1,16, weil die größeren Pools die Gewinnwahrscheinlichkeiten genauer schätzen.
- Ein Pferd lässt sich shorten, indem Tickets auf alle anderen Pferde des Rennens gekauft werden; das Ergebnis ist vollkommen negativ korreliert zur normalen Wette auf dieses Pferd.
- Das ideale Vorgehen prüft für jedes Pferd den erwarteten Place- und Show-Ertrag und setzt im nichtlinearen Programm alle unerwünschten Einsätze auf null.
- Die Verhältnisse (Wi/W) geteilt durch (Pi/P) und (Wj/W) geteilt durch (Sj/S) messen einfach die Ineffizienz der Place- beziehungsweise Show-Wette.
- Ritter setzt auf i*, wenn (Pi*/P) geteilt durch (Wi*/W) höchstens 0,7 ist, und auf j* bei derselben Schwelle für Show; die Gleichungen (7) und (9) entsprechen den engeren Schwellen 0,6373 und 0,5912 und liefern etwa ein Drittel so viele Wetten.
- Eine Coupled Entry gewinnt, platziert oder zeigt, sobald eines ihrer Pferde dies tut; kommen zwei Pferde der Entry als Erste und Zweite ins Ziel, geht der gesamte Place-Pool an ihre Place-Scheine, und sind zwei der drei Geldplätze die Entry, gehen typischerweise zwei Drittel des Show-Pools an sie.
- Die Entry wird als ein Pferd mit Gewinnwahrscheinlichkeit W1/W behandelt; die Aufteilung in zwei Pferde ändert die geschätzte Place-Wahrscheinlichkeit nicht, erhöht aber den Erwartungswert, weil ein Einlauf der beiden Entry-Pferde den gesamten Place-Pool netto an diese Scheine zahlt.
- Für die Korrektur wird angenommen, dass die beiden Pferde ungleiche Fähigkeit haben, mit zwei Dritteln und einem Drittel der Entry-Gewinnwahrscheinlichkeit.
- Die Kopplungskorrektur ist gegen andere Gewichte ziemlich robust; im Extrem, wenn ein Pferd fast die ganze Wahrscheinlichkeit trägt, ist die Behandlung als einzelnes Pferd besser.
- Der zusätzliche Nutzen von drei oder mehr Pferden in einer Entry über die Zweipferdekorrektur hinaus ist klein, und die Überschätzung des Erwartungswerts eines Einzelpferdes gegen eine Entry ist meist klein; beides bleibt unkorrigiert.
- Das System in Ziemba und Hausch verlangt keinerlei Handicapping.
- An schnellen Bahntagen ist der Sieg-Markt effizienter als bei langsamem, schlammigem, schwerem, nassem oder rutschigem Boden.
- In England gibt es Win- und Place-Wetten; Place bedeutet im Geld, und die Zahl der platzierten Pferde hängt von den Startern ab: bei höchstens vier Startern nur der Sieger, bei fünf bis sieben Sieger und Zweiter, bei acht bis fünfzehn die ersten drei, bei sechzehn und mehr die ersten vier.
- Die Place-Pools stehen nicht auf der Totalisatortafel; die aktuellen Place-Auszahlungen werden auf dem Bildschirm gezeigt, während Buchmacher einen Bruchteil der Sieg-Quote zahlen.
- Die britische Place-Auszahlung hängt davon ab, wie viel auf dieses Pferd gesetzt ist, und nicht davon, wie viel auf die anderen Geldpferde gesetzt ist.
- Die Mindestauszahlung ist 1 Pfund je 1 Pfund Einsatz; sie ist erreicht, sobald der Anteil eines Pferdes am Place-Pool gleich Qp geteilt durch m ist, mit m als Zahl der Geldplätze.
- Bei acht bis fünfzehn Startern, Qp etwa 0,735 und m gleich 3 liegt dieser Punkt bei 24,5 Prozent des Place-Pools, weil 0,735 geteilt durch 3 gleich 0,245 ist; danach lohnt weiteres Setzen auf dieses Pferd nicht.
- Bei zwei, drei oder vier Startern platziert nur der Sieger; eine Systemwette entsteht dort, wenn die Place-Quote geteilt durch die Sieg-Quote mindestens 1,44 ist, bei einer Sieg-Rückzahlung von 0,794 und einer Erwartungswertschwelle von 1,14, denn 1,14 geteilt durch 0,794 ist 1,44.
- Der optimale Kelly-Einsatz ist (Wahrscheinlichkeit zu platzieren mal Place-Quote minus 1) geteilt durch (Place-Quote minus 1), als Anteil des Wettvermögens, unter der Annahme kleiner Einsätze.

## Funktionsweise

- Die lineare Strategie steigt nicht auf einem Schwellenwert ein, sondern hält fortlaufend eine Stückzahl proportional zur Abweichung vom gleitenden Mittel.
- Im Vergleich von Schoenberg und Corwin bedeutet all-in bei L1, das gesamte Kapital zu investieren, sobald der Preis L1 erreicht, ohne darauf zu warten, ob er noch nach L2 fällt.
- All-in bei L2 wartet, bis der Preis L2 erreicht, und verdient null, wenn L2 nie kommt; average-in kauft einen Kontrakt bei L1 und einen weiteren bei L2.
- Für nicht wirklich kointegrierte Paare kann das Preisverhältnis als Einstiegssignal die dynamische Hedge Ratio ersetzen.
- Beim MACD ohne Overbought- und Oversold-Zonen gilt ein kürzerer Bar von unterhalb der Signallinie als bullische Umkehr der höheren Zeitebene. Ein längerer Bar von oberhalb der Signallinie ist die bullische Umkehr der kleineren Zeitebene.
- Die Buy-Stop-Order des Swing Entry kann nach den regulären Handelszeiten gelegt werden. Wird sie ausgeführt, setzt eine Kontingenz sofort den Sell-Stop. Wird sie nicht ausgeführt, wird am Abend geprüft, ob die Bedingungen für den nächsten Tag noch stehen.
- Beim konventionellen Stochastic hat der Roofing-Filter etwa zwei Bars Lag, die Stochastic-Berechnung kaum Lag und der glättende SuperSmoother weitere zwei Bars, zusammen vier Bars. Das Signal kommt etwa drei Bars nach dem Wendepunkt, der Einstieg erst am Folgetag, also etwa 8 Bars zu spät bei einer 10-Bar-Bewegung.
- Mit der Antizipationsregel bleiben die vier Bars Rechen-Lag und ein Bar Einstiegsverzögerung, der Netto-Lag gegenüber dem echten Wendepunkt beträgt nur zwei Bars; das Timing ist damit etwa richtig.
- Eine amplitudenkorrigierte Kosinuswelle lässt sich als Cosine = (Period / 2π) · (BP − BP[1]) aus der Bandpass-Ausgabe berechnen, wenn die Periode bekannt oder geschätzt ist.
- Die Sinuswelle kreuzt unter null, wenn die Kosinuswelle im Tal ist, und über null, wenn sie am Gipfel ist; deshalb lassen sich Kauf- und Verkaufssignale aus den Nulldurchgängen der Sinuswelle bilden.
- Eine Triggerlinie, die der Kosinuswelle um einen oder zwei Bars nachläuft, ist etwas konservativer, gibt aber einen Teil des mühsam reduzierten Lags zurück.
- Einige Whipsaw-Trades lassen sich vermeiden, wenn die Nulldurchgänge der Sinuswelle nur dann als Einstieg gelten, wenn die Kosinuswelle sie durch Kreuzen mit sich selbst, um einen Bar verzögert, bestätigt.
- Anhaltende Kursrückgänge veranlassen das Spread-Modell, neue Positionen aufzunehmen, die anschließend verlieren, wenn die Spreads unter fortgesetztem Verkauf weiter auseinanderlaufen.
- Nach Ende des Verkaufs erholen sich manche Aktien unter anhaltendem Kaufdruck; für sie werden neue Spread-Positionen eröffnet, sobald der Kurs verlorenes Terrain zurückholt, und die verlierende Spread-Wette wird in der Gegenrichtung erneut gesetzt.
- Hochfrequente Reversionsstrategien setzen viele Wetten auf kleine relative Bewegungen.
- Die Wyckoff-Methode koppelt visuelle Schemata für Akkumulation und Distribution mit der Checkliste von neun Kauf- und neun Verkaufstests.
- Preis, Volumen, Sentiment und Zeit sind konzeptionell unabhängig, lassen sich quantifizieren und addieren und sollen so stärkere und verlässlichere Kauf- oder Verkaufssignale liefern.
- Ein wissenschaftlicher Grund unter dem Trade soll nach Pruden mehr Vertrauen beim Einstieg, beim Ausstieg und beim Folgen von Trends geben.

## Voraussetzungen

- Es wird angenommen, dass alle vom Verfahren benötigten Marktinformationen bekannt und öffentlich verfügbar sind, wenn das Verfahren die Empfehlung erzeugt.
- Ein- und Ausstiegsregeln sollten prädiktiv sein. Die meisten regelbasierten Strategien beruhen auf Indikatoren, Setups oder Mustern, die von historischen Daten abhängen und eher dokumentieren, was geschehen ist; einen prädiktiven Indikator zu finden ist wohl der schwierigste Teil.
- Indikatoren für Swing-Signale müssen einen Nullmittelwert haben; dazu ist der Roofing-Filter oder ein Äquivalent nötig, um die Verzerrung durch spektrale Dilatation zu beseitigen.

## Anwendung im Trading

- Die Alternativhypothese für MA50 behauptet Vorhersagekraft und deshalb eine erwartete Rendite größer als null auf trendbereinigten Daten. Null ist die Rendite, die von einer Regel ohne Vorhersagekraft erwartet wird. Die Nullhypothese behauptet eine erwartete Rendite von null oder weniger.

## Regeln und Kriterien

- Beim Bollinger-Band wird erst eingestiegen, wenn der Preis um mehr als entryZscore Standardabweichungen vom Mittel abweicht.
- Long, wenn der Z-Score unter minus entryZscore liegt, und short, wenn er über entryZscore liegt; im GLD-USO-Beispiel ist entryZscore gleich 1.
- Zu jedem Zeitpunkt wird null oder eine Einheit gehalten.
- Für Scaling-in liegen die Einstiegsniveaus bei 1, 2, 3 bis N Standardabweichungen.
- Beim Kalman-Filter auf dem Spread wird gekauft, wenn der Prognosefehler e kleiner als minus der Wurzel aus Q ist, und verkauft, wenn e größer als die Wurzel aus Q ist.
- Ein kurzer Lookback und kleine Z-Score-Beträge verkürzen die Haltedauer, erhöhen die Zahl der Round-Trips und steigern in der Regel den Gewinn.
- Soll ein Mean-Reversion-Portfolio während der Trade-Dauer eine feste Stückzahl je Bestandteil halten, werden die Hedge Ratios aus der Preisreihe bestimmt.
- Bei Währungspaaren ist oft das Ratio statt des Spreads ein guter Indikator.
- Können Hedge Ratio, Mittel und Standardabweichung eines Spreads künftig variieren, werden ein gleitender Look-back oder der Kalman-Filter verwendet.
- Eine praktische Umsetzung einer linearen Handelsstrategie sind Bollinger-Bänder mit Scaling-in.
- Der erwartete Preis eines Instruments lässt sich anhand des letzten Trades, also Preis und Größe, mit dem Kalman-Filter dynamisch aktualisieren.
- Buy-on-Gap wählt nahe der Eröffnung alle Aktien, deren Rendite vom Tief des Vortags zum heutigen Open kleiner als minus eine Standardabweichung ist; die Standardabweichung kommt aus den täglichen Close-to-Close-Renditen der letzten 90 Tage, und diese Aktien sind die nach unten gegappten.
- Die Liste wird darauf verengt, dass der Eröffnungskurs über dem 20-Tage-Durchschnitt der Schlusskurse liegt.
- Gekauft werden die 10 Aktien dieser Liste mit den niedrigsten Renditen seit dem Tief des Vortags; hat die Liste weniger als 10 Titel, wird die ganze Liste gekauft.
- Die Short-Variante shortet Aktien, die um eine Standardabweichung nach oben gappen und deren Kurs dennoch unter dem 20-Tage-Durchschnitt liegt.
- Einstiegssignale zum Open werden aus Preopen-Preisen bestimmt, zum Beispiel an ARCA, weil der offizielle Open nicht zugleich Signal und Füllung sein kann.
- Im linearen Long-Short werden die Gewichte nahe dem Schluss aus der Tagesrendite bestimmt; eine Intraday-Variante nutzt die Rendite vom vorigen Schluss zum heutigen Open für den Einstieg zum Open.
- Regel 2 des Buy-on-Gap ist ein Momentum-Filter auf der Mean-Reversion-Strategie und wird im Text oft wiederverwendet.
- Wechselt das Momentum die Richtung, wird die Gegenposition eröffnet; weil die ursprüngliche Position dann verloren hat, wirkt dieses neue Einstiegssignal als Stop-Loss.
- Kointegriert oder korreliert ein Instrument, etwa ein ETF oder ein anderer Future, mit Spotpreis oder Spot-Rendite eines Rohstoffs, wird die Rollrendite des Rohstoff-Futures extrahiert, indem dieses Instrument bei Backwardation geshortet und bei Contango gekauft wird.
- Opening Gap auf Futures: Long, wenn das Open über dem Vortageshoch mal (1 plus 0,1 mal der verschobenen 90-Tage-Standardabweichung der Close-to-Close-Rendite) liegt, Short spiegelbildlich unter dem Vortagestief, Ausstieg am Schluss.
- Für GBPUSD werden Close um 17:00 Uhr ET und Open um 5:00 Uhr ET verwendet; andere Öffnungs- und Schlusszeiten lassen sich je Währung ausprobieren.
- Nach Gewinnmeldungen wird zur Eröffnung gekauft, wenn die Close-to-Open-Rendite mindestens eine halbe 90-Tage-Standardabweichung beträgt, und leerverkauft, wenn sie höchstens minus eine halbe beträgt, sofern die Meldung nach dem vorigen Schluss und vor der Eröffnung lag.
- Diese Gewinnmeldungs-Regel verlangt weder die Deutung der Meldung als gut oder schlecht noch den Vergleich mit Analystenerwartungen; liquidiert wird am selben Schluss.
- DRN wird gekauft, wenn die Rendite vom Vortagesschluss bis 15 Minuten vor Schluss größer als 2 Prozent ist, und verkauft, wenn sie kleiner als minus 2 Prozent ist; der Ausstieg liegt am Marktschluss.
- Der Ratio Trade tritt dem Bid nur bei, wenn die ursprüngliche Bid-Size viel größer ist als die Ask-Size.
- Ticking kauft zum Best Bid plus einem Tick, wenn der Spread größer als zwei Ticks ist, und verkauft zum Best Ask minus einem Tick.
- Stop Hunting legt große Sell Orders, wenn der Preis nah genug an einer Unterstützung liegt, um den nächsten Tick nach unten zu treiben.
- Der kumulative oder durchschnittliche Orderflow über ein Look-back-Fenster dient als Signal, ob der Preis steigt oder fällt.
- Ein Leerverkaufssignal wegen Penetration der Nackenlinie ist erst zulässig, wenn die rechte Schulter, Punkt E, durch den Zigzag-Filter erkannt wurde.
- Der Kurs kann die Nackenlinie kreuzen, bevor diese Erkennung vorliegt.
- Chang und Osler setzen den Einstieg deshalb erst an, nachdem die rechte Schulter objektiv erkannt ist.
- Dieser Einstieg ist in manchen Fällen preislich ungünstiger und hält den Backtest frei von Look-ahead Bias.
- Liegt die rechte Schulter nur 4 Prozent über der Nackenlinie, die Zigzag-Schwelle aber bei 10 Prozent, darf nicht zu einem Preis nur 4 Prozent unter der Schulter eingestiegen werden; nötig ist die Bewegung von 10 Prozent unter der Schulter, die das Muster erst vollständig erkennbar macht.
- Die Regel MA50 hält eine Long-Position im S&P 500, wenn der Schlusskurs über einem 50-Tage-Durchschnitt liegt, und andernfalls eine Short-Position.
- Eine traditionelle Trendregel geht long im S&P 500, sobald der Channel-Breakout-Operator einen Aufwärtstrend anzeigt, und short, sobald er einen Abwärtstrend anzeigt.
- Inverse Trendregeln stellen dieselben Zustände mit umgekehrtem Vorzeichen: short im S&P 500, wenn die analysierte Reihe im Aufwärtstrend bestimmt wird.
- Signale der Extremwert-Regeln entstehen, wenn die geglättete und kanalnormierte Reihe eine Schwelle kreuzt.
- Es gibt vier Schwellenereignisse: Die untere Schwelle wird abwärts gekreuzt, die untere Schwelle wird aufwärts gekreuzt, die obere Schwelle wird aufwärts gekreuzt, und die obere Schwelle wird abwärts gekreuzt.
- Jede E-Regel koppelt zwei dieser Ereignisse, eines für Long-Einstieg und Short-Ausstieg und eines für Short-Einstieg und Long-Ausstieg.
- Das Schema ergibt 12 E-Regeltypen; Typ 7 ist die Umkehrung von Typ 1 und Typ 8 die Umkehrung von Typ 2, sodass eigene inverse Versionen überflüssig sind, weil alle Möglichkeiten abgedeckt sind.
- Nach Tabelle 8.3 gilt für Typ 1 Long-Einstieg und Short-Ausstieg bei Ereignis 1 und Short-Einstieg und Long-Ausstieg bei Ereignis 2; Typ 6 koppelt Ereignis 3 mit Ereignis 4 und Typ 12 Ereignis 4 mit Ereignis 3.
- Vor der Kanalnormierung wird jede Eingabe mit einem viertägigen linear gewichteten gleitenden Durchschnitt geglättet, damit die Reihe nicht um die Schwelle pendelt und zu viele Signale erzeugt.
- Alle Reihen wurden aus Gründen der Einheitlichkeit mit diesem Durchschnitt behandelt, auch bereits geglättete wie der 30-Tage-Durchschnitt des Negative Volume.
- Die Fallstudie beschränkte den Regelsatz auf einen Typ binärer Regel, die Long-Short-Umkehr, die immer eine Marktposition halten muss.
- Die Pflicht, immer eine Position zu halten, ruht auf der unwahrscheinlichen Annahme, der Markt sei dauerhaft ineffizient und biete fortlaufend Gewinngelegenheiten.
- Selektive Regeln, die nur dann Exposition suchen, wenn sie gerechtfertigt ist, passen zur vernünftigeren Annahme, Märkte seien nur gelegentlich ineffizient.
- Tristate-Regeln mit long, short und neutral oder binäre Regeln, die long und neutral oder short und neutral unterscheiden, wurden nicht geprüft und könnten überlegen sein.
- Braucht eine Regel den Schlusskurs, um das Signal zu berechnen, ist ein Ein- oder Ausstieg zu ebendiesem Schluss nicht zulässig; der erste zulässige Preis ist der nächste Preis.
- Bei Tagesdaten, wie in der Fallstudie, liegt der erste zulässige Ausführungspreis erst auf der Eröffnung des Tages nach dem Signal; Ein- und Ausstiege wurden zum Open des Folgetags eines Umkehrsignals angenommen.
- Im Beispiel mit Wilders Relative Strength Index wird aus einem Doppel-Durchschnitt-Crossover, der immer von long nach short oder von short nach long dreht, eine Regel, die ganz aus dem Markt bleiben kann.
- Liegt der Relative Strength Index beim Verkaufssignal über der Schwelle rsi_max, wird neutral statt short; liegt er beim Kaufsignal unter rsi_min, wird neutral statt long.
- Beim Voting innerhalb eines Themas wird eine Position von einer Einheit in Richtung der Mehrheit genommen; sind die meisten Regeln short, wird eine Einheit short.
- Bei der Fractional Position ist die Größe proportional zum Nettoanteil, Zahl long minus Zahl short, geteilt durch die Zahl aller Regeln.
- Bei 2.040 On-Balance-Volume-Regeln, von denen 1.158 short und 882 long signalisieren, wird eine Short-Position von 0,135 Einheiten genommen, weil (882 minus 1.158) geteilt durch 2.040 gleich −0,135 ist.
- Ein Diffusionsindikator aus den 6.402 Regeln muss die inversen Regeln weglassen, sonst nimmt er immer den Wert null an.
- Ein Diffusionsindikator der Trendregeln wird nur aus den TT-Regeln gebaut, die TI-Regeln entfallen; bei Extremen und Übergängen werden nur die Typen 1 bis 6 verwendet und die Typen 7 bis 12 ausgeschlossen, weil sie die Umkehrungen der Typen 1 bis 6 sind.
- Die komplexere Regel nimmt eine Long-Position und hat vier optimierbare Parameter: die Spanne des kurzen gleitenden Durchschnitts, die Spanne des langen gleitenden Durchschnitts, rsi_max und rsi_min.
- Eine große Zahl von Kombinationen dieser Parameterwerte wird gegen die Trainingsdaten laufen gelassen.
- Die Möglichkeit, dass die Zeitreihe genau gleich dem gleitenden Durchschnitt ist, wird beseitigt, indem der Durchschnitt mit höherer Genauigkeit berechnet wird als das Preisniveau.
- An einem Preisziel wird nicht gekauft oder verkauft. Eine Einstiegsstrategie braucht einen konkreten Kauf- oder Verkaufspreis und einen konkreten ersten Schutzstop, weil Broker keine ungefähren Orders annehmen.
- Sobald die Bedingungen für eine wahrscheinliche Korrektur- oder Trendumkehr stehen, ist der Einstieg vollständig objektiv. Bis dahin steckt Urteil in der Auswahl der Bedingungen, danach nicht mehr.
- Der Trailing-One-Bar-High- oder -Low-Einstieg legt nach der Umkehrbedingung und der Momentumumkehr der kleineren Zeitebene einen Buy-Stop oder Sell-Stop einen Tick über das Hoch oder unter das Tief des letzten abgeschlossenen Bars.
- Der erste Schutzstop liegt einen Tick jenseits des Swing-Hochs oder Swing-Tiefs, das vor dem Einstieg entstanden ist.
- Der Einstieg muss nicht am nächsten Bar erfolgen. Es kann mehrere Bars dauern, bis das nachgezogene Ein-Bar-Hoch oder Ein-Bar-Tief genommen wird.
- Nach einer bärischen Momentumumkehr läuft der Trailing-One-Bar-Low weiter, solange das Momentum bärisch bleibt und die Oversold-Zone nicht erreicht. Eine bullische Umkehr oder Oversold vor der Ausführung streicht den Einstieg, bis die nächste bärische Umkehr kommt und die höhere Zeitebene weiter bärisch und nicht oversold ist.
- Läuft der Markt nicht sofort in die erwartete Richtung, liegt der Einstieg oft zu einem besseren Preis oder mit geringerem Kapitaleinsatz als direkt nach der Umkehr.
- Wird ein Trade ausgestoppt, läuft dieselbe Strategie weiter, solange die Bedingungen gelten.
- Der Swing Entry verlangt, dass ein Swing-Hoch oder Swing-Tief in Richtung des erwarteten Trends genommen wird. Das höhere Momentum ist für einen Long bullisch oder bärisch oversold, für einen Short bärisch oder bullisch overbought, und die kleinere Zeitebene dreht in diese Richtung.
- Reines Swing-Trading kauft jedes neue Swing-Hoch oder verkauft jedes neue Swing-Tief in Trendrichtung. Das funktioniert in einem starken Trend und scheitert, wenn der Swing der letzte Abschnitt ist oder der Markt in eine seitwärts hackende Trading-Range läuft.
- Hier wird der Swing Entry nur gesetzt, wenn die Umkehrbedingungen stehen, und er erfolgt auf einem kleinen Swing der niedrigeren Zeitebene, um den Anfangseinsatz zu begrenzen.
- Ein Handel über das Swing-Hoch, der ein Wave-5-Tief bestätigen soll, hebt jedes logische Bärenmuster auf und ist ein Grund, long zu sein. Das wird Pattern-Reversal-Signal genannt.
- Für Daytrades sollen zwei höhere Zeitebenen das Momentum in Richtung der kleineren Zeitebene haben. Dieselben zwei Strategien gelten für jeden Markt, jede Zeitebene und jede Bedingung.
- Nie an einem Zielpreis kaufen oder verkaufen. Immer verlangen, dass der Markt in Richtung des erwarteten Trends läuft, bevor der Trade ausgeführt wird.
- Die erwarteten Punktgewinne bei garantierter Rückkehr nach F sind 2(F minus L1) für all-in bei L1, 2p(F minus L2) für all-in bei L2 und (F minus L1) plus p(F minus L2) für average-in. Unterhalb von p-Dach gleich (F minus L1)/(F minus L2) ist all-in bei L1 besser, oberhalb all-in bei L2; average-in ist in keinem Fall am profitabelsten.
- In diesem Vergleich wird jeder Kontrakt erst beim Endpreis F geschlossen, also ohne average-out, und die Kaufkraft reicht für zwei Kontrakte. Die Wahrscheinlichkeit p, vor der Rückkehr noch L2 zu erreichen, wird als konstant angenommen.
- Beim Kalman-Filter auf EWC gegen EWA wird der Spread long gekauft, wenn der Prognosefehler e unter minus der Wurzel von Q liegt, und short, wenn e über der Wurzel von Q liegt.
- Für die Ratio USO/GLD haben Long- und Short-Seite dasselbe Dollarkapital: die Position ist das Vielfache mal minus 1 und plus 1, nicht mal den Preisen.
- Auf AUD.USD gegen CAD.USD soll CAD gekauft werden, wenn CAD.USD deutlich unter AUD.USD liegt. Die Stückzahl des Einheitsportfolios ist der negative Z-Score.
- Die Hedge Ratio ist nicht eins, deshalb lässt sich das Paar nicht als einzelner Kreuzkurs AUD.CAD eröffnen.
- Auf dem fertigen AUD.CAD ist die Position das negative Vorzeichen von Schluss minus gleitendem 20-Tage-Durchschnitt, nicht ein vollständiger Z-Score, und sie wird über 17:00 Uhr ET gehalten.
- Beim CL-Kalenderspread wird zunächst der ferne Kontrakt long und der nahe short gehalten. Ist der Z-Score der Rollrendite positiv, drehen alle Vorzeichen. Ist der Z-Score nicht endlich, wird die Position auf null gesetzt.
- Gilt für die Zielabweichung des Logpreisspreads vom Mittel das Doppelte dieser Abweichung größer als die Kosten η, wird eine Aktie der ersten Reihe gekauft und γ Aktien der zweiten Reihe geshortet, sobald der Spread gleich Mittel minus Zielabweichung ist.
- Der Einstiegszeitpunkt lässt sich bestimmen, solange die Zielabweichung gegenüber der Standardabweichung des Spreads nicht zu groß ist.
- Ist die Zielabweichung negativ, wird eine Aktie der ersten Reihe geshortet und γ Aktien der zweiten Reihe gekauft; der Nettogewinn ist dann minus das Doppelte der Zielabweichung minus η.
- Die Antizipationsregel für den Stochastic lautet: long gehen, wenn der Oszillator unter 20 Prozent kreuzt, und in eine Short-Position drehen, wenn er über 80 Prozent kreuzt. Sie liefert das Signal nominal drei Bars vor dem Wendepunkt des Indikators.
- Die konventionelle Regel wartet auf Bestätigung: long erst, wenn der Stochastic über 20 Prozent kreuzt, short erst, wenn er unter 80 Prozent kreuzt.
- Ein führendes Long-Signal entsteht, wenn eine Kosinuswelle über sich selbst, um ein oder zwei Bars verzögert, kreuzt; ein führendes Short-Signal, wenn sie darunter kreuzt.
- Weniger konservativ ist ein Long-Signal, wenn die Sinuswelle unter null kreuzt, und ein Short-Signal, wenn sie über null kreuzt.
- Swing-Einstiegssignale zeigen bei Always-in-the-Market-Strategien Positionsumkehrungen an.
- Man bleibt im S&P 500, wenn seine Überschussrendite über Treasury Bills in den letzten 12 Monaten positiv ist.
- Ist diese Überschussrendite negativ, wird der S&P 500 verlassen und der Barclays US Aggregate Bond Index gehalten, bis sie wieder positiv ist.
- Relatives Momentum wählt monatlich die stärkere der beiden ACWI-Komponenten nach der relativen Performance der vorangegangenen 12 Monate.
- GEM wählt zuerst den besseren von S&P 500 und ACWI ex-US über das letzte Jahr und investiert nur, wenn dieser Index die Treasury Bills geschlagen hat, sonst in Aggregate Bonds.
- Die Entscheidung wird jeden Monat wiederholt.
- Bei breiten Marktindizes wird der jüngste Monat nicht ausgelassen.
- Der Large-Cap-S&P 500 wird verwendet, damit die US-Seite zur Art der Aktien im Nicht-US-Teil des ACWI passt; mit Russell 3000 oder MSCI US Broad Market Index sind die Ergebnisse nahezu identisch.
- Die Regel, zu kaufen, wenn die Aktie innerhalb von 1 Prozent des Tagestiefs liegt, enthält Look-ahead Bias, weil das Tagestief erst zum Handelsschluss dieses Tages bekannt sein kann.
- Signale werden aus gelaggten Daten berechnet: gleitende Durchschnitte, Hoch, Tief und auch Volumen nur bis zum Schluss der vorigen Handelsperiode. Das Laggen entfällt, wenn der Einstieg nur zum Ende der Periode erfolgt.
- Ob zum Open oder zum Close eingestiegen wird und ob über Nacht gehalten wird, sind qualitative Entscheidungen. Wiederholtes Testen auf demselben Datensatz kann sie auf die historische Performance trimmen, ohne dass sie vorwärts optimal bleiben.
- Einstiegsschwellen zählen zu den freien Parametern. Die Faustregel erlaubt höchstens fünf Parameter insgesamt, zusammen mit Ausstiegsschwellen, Haltedauer und Lookback.
- Die Prämisse des Paarhandels lautet: ein Aktienpaar mit ähnlichem historischem Preisverhalten finden und bei Auseinanderlaufen der Preise auf die anschließende Konvergenz setzen.
- Am Beispiel CAL und AMR, Tageskurse 2002 bis 2004, heißt das: die billigere Aktie kaufen und die teurere leerverkaufen, wenn der Spread weit ist, und die Positionen auflösen, wenn der Spread sich schließt.
- Für einen Spread wie CAL gegen AMR, der von minus 2 bis 6 Dollar läuft, lautet die einfache Regel: die Spread-Wette eingehen, wenn der Spread 4 Dollar beträgt, und sie auflösen, wenn er 0 Dollar beträgt.
- Die 4-Dollar-Regel erzeugt in den Kalenderjahren 2002 und 2003 genau einen Trade; das ist die Lage, die Tartaglia 1985 über Tausende von Aktienpaaren vorfand.
- Regel 2, eine Variante des Turtle Trade, ersetzt das Auflösen bei 0 Dollar durch die Umkehr von Long und Short. Es wird stets eine Position gehalten, die darauf wartet, dass der Spread von einem tiefen Wert steigt oder von einem hohen fällt.
- Regel 3 setzt einen zweiten Einstieg: eine weitere Wette auf die folgende Schrumpfung, wenn der Spread auf 6 Dollar steigt. Im ersten Quartal 2002 läuft der CAL-AMR-Spread über 6 Dollar, von 7 Dollar oben bis 1 Dollar unten.
- Verdoppelte Wetten auf die Schrumpfung in den Jahren 2002 und 2003 steigern den Gewinn um 150 Prozent. Gegenüber Regel 2 ist der Zuwachs 2002 kleiner, weil die Umkehrwette unverändert bleibt; 2003 gab es keine Umkehrwette, die Position lief ins Jahr 2004.
- 1985 variierten Spreads routinemäßig über eine noch weitere Spanne als in diesen Beispielen.
- Sobald die Analyse über ein einziges Paar oder eine längere Historie eines Paares hinausgeht, stellt sich das Problem der Kalibrierung der Einstiegswerte.
- Die Kalibrierung aus dem ersten CAL-AMR-Beispiel ist am Spread des Jahres 2000 unbrauchbar. Der Spread läuft über 20 Dollar, das Dreifache der Gelegenheit von Abbildung 2.1. Regel 3 würde zweimal eingehen, sobald der Spread im Januar 4 und 6 Dollar überschreitet, und bis Juli über 20 Dollar steigen; die Verluste stünden am Jahresende noch in den Büchern. Die Grundform der Regeln 1 bis 3 funktioniert, braucht aber eine andere Kalibrierung.
- Automatisch werden Maximum und Minimum genommen. In Abbildung 2.1 sind das minus 2 und 7 Dollar. Mit einer Marge von 20 Prozent ergeben sich für Regel 1 Ein- und Ausstieg bei 5 und 0 Dollar, nicht genau die Augenwerte, aber operativ ähnliche und reichere Trades, und das Verfahren lässt sich auf beliebig viele Spreads wiederholen.
- Für die Spanne von 3 bis 22 Dollar im zweiten Beispiel liefert die 20-Prozent-Marge Einstieg und Ausstieg bei 18 und 7 Dollar. Regel 1 mit dieser Kalibrierung ist im Jahr 2000 profitabel. Die Kalibrierung des ersten Beispiels, Einstieg bei 4 und 6 Dollar und Auflösung bei 0, erzeugt dort einen großen Mark-to-Market-Verlust.
- Die Kalibrierung des CAL-AMR-Spreads von 2000 auf den Handel 2002 bis 2003 anzuwenden, ergibt keine Trades und versäumt damit wertvolle Gelegenheiten. In anderen Fällen würden mit einer auf veralteter Historie kalibrierten Regel sehr teure Wetten platziert.
- Wie viel Preishistorie eine Regel braucht, ist fortlaufend entscheidend und nicht nur eine einmalige Entscheidung je Paar. Die Beispiele nutzen zwei Jahre und ein Jahr und sind nicht unrealistisch.
- Praktischer Handel wendet stets die Vergangenheit auf die unbekannte Zukunft an, im Gegensatz zur einmaligen statischen Analyse, die die Regel auf dieselbe Historie anwendet, aus der sie abgeleitet wurde.
- Über das Drei-Monats-Fenster ist die obere Grenze, den Spread shorten, das Maximum minus 20 Prozent der Spanne, und die untere Grenze, den Spread kaufen, das Minimum plus 20 Prozent der Spanne, also ein Fünftel der Spanne der letzten drei Monate.
- Am Vierjahresspread 2000 bis 2003 von CAL-AMR mit diesem Drei-Monats-Rückblick sind die Grenzen zeitweise deutlich schlechter als die Augengrenzen, behalten aber gute Eigenschaften für die Trade-Erkennung. Sie sind Out-of-Sample-Projektionen, weil an jedem Tag nur öffentlich verfügbare Historie eingeht, und damit praktisch handelbar.
- Die meisten Umsetzungen rechnen die Long- und Short-Grenzen als Abstände von der Mitte statt von den Extremen. Bollinger-Bänder sind das klassische Beispiel, weil die Mitte sich mit deutlich größerer Sicherheit projizieren lässt als die Extreme.
- Regel 4: steigt der Spread weit genug über das Mittel, etwa k Standardabweichungen, wird der Spread verkauft; fällt er entsprechend, wird er gekauft. Aufgelöst wird, wenn der Spread zum Mittel zurückkehrt.
- Früh wurden Aktien nach grober Branchenklasse gruppiert, und jedes Paar innerhalb der Gruppen war ein Kandidat.
- Die Preise von AMR sind um die Sabre-Abspaltung am 16. März 2000 bereinigt. Ohne Bereinigung fiele der Schluss von 60 auf 30 Dollar über Nacht. Pole bereinigt rückwärts in der Zeit, sodass die jüngeren Preise erhalten bleiben; im Januar 2000 hätte man am tatsächlichen Vor-Abspaltungsniveau von etwa 60 Dollar gearbeitet. Die Richtung der Bereinigung ist Geschmack, muss aber konsistent sein.
- Prognosen, deren Betrag unter den Handelskosten liegt, werden nicht gehandelt: es werden keine Wetten eingegangen, deren erwarteter Gewinn unter den Kosten des Spiels liegt.
- Im Durchschnitt hat die so verworfene Menge eine erwartete Rendite unter den Handelskosten und die behaltene Menge eine erwartete Rendite darüber, auch wenn einzelne verworfene Trades sehr profitabel und einzelne behaltene Trades unter den Kosten enden können.
- Liegt der Spread heute über dem erwarteten mittleren Spread, wird prognostiziert, dass er morgen kleiner ist als heute; liegt er darunter, wird prognostiziert, dass er morgen größer ist. Gewettet wird, sobald der heutige Spread zum Handelsschluss feststeht.
- Regel 3 verdoppelt eine Spread-Wette, wenn der Spread hinreichend groß wird; die Regel stammt aus der Fehleranalyse der schon gesetzten Regeln 1 und 2.
- Im Zwei-Aktien-Beispiel mit r1,t = mt plus ηt und r2,t = mt minus ηt wird Aktie 1 long und Aktie 2 short gesetzt, wenn η positiv ist, und umgekehrt, wenn η negativ ist, unabhängig vom Muster der Marktrendite.
- Wetten, die von der Größe der prognostizierten defaktorisierten Rendite abhängen, und eine Risikooptimierung der gewählten Portfolios sollen das Verhältnis von Rendite zu Risiko verbessern.
- Bricht die gemeinsame Struktur der Aktienrenditereihen zusammen, erfüllen die Aktien die Paarauswahlkriterien nicht mehr, und der Handel endet.
- Bleibt die gemeinsame Struktur, wobei die Spreads um ein neues Niveau schwingen oder zum jüngeren historischen Niveau zurückkehren, werden die Aktien weiter ausgewählt und nach Ende der Störung wieder profitabel gehandelt.
- Das Paarportfolio setzt Wetten auf Aktienpaare, die nach Branchenklasse, Kapitalisierung und Kurs-Gewinn-Verhältnis gematcht sind.
- Für den Spread aus der Reihe des logarithmischen Kursverhältnisses wird ein Prognosemodell erster Ordnung als Dynamic Linear Model mit einem näherungsweise GARCH-artigen Varianzgesetz unterstellt.
- Wetten werden gesetzt, wenn der Spread um 15 Prozent oder mehr, annualisiert, von seiner Prognose abweicht.
- Alle signalisierten Wetten werden genommen.
- Das Faktormodell zielt in der Optimierung zum Vergleich mit dem Paarmodell auf annualisierte 15 Prozent.
- Die Positionen des Faktormodells werden täglich nach Prognosen und Faktorexposures neu gewichtet.
- Statt eine Wette zu schließen, wenn das Modell 0 prognostiziert, wird ein Intervall um die 0 bestimmt und auf ein stark günstiges Ergebnis gewartet, das gemäß der Verteilung des Rauschens eintritt; das heißt stochastische Resonanz.
- Eingestiegen wird bei a, ausgestiegen bei b und nicht bei c.
- Gegenüber dem Modell, das nur das Signal ausbeutet, gibt es Gewinne und Verluste aus verpassten Trades und Opportunitätskosten; im Mittel gewinnt man bei guter Kalibrierung.
- Der Tausch von Rauschgewinn gegen die Opportunitätskosten gebundenen Kapitals ist bei niedriger Volatilität viel ungünstiger, weil viel weniger Rauschgewinn möglich ist.
- Ein kürzerer Lookback, also schnelleres Diskontieren, projiziert einen höheren Mittelwert, eine größere Amplitude und eine längere Phase und signalisiert den Ausstieg zu früh, was den Verlust festschreibt.
- Ein längerer Lookback, also langsameres Diskontieren, erzeugt im Beispiel den Standardgewinn, aber über eine verlängerte Dauer und damit eine viel niedrigere Rendite.
- Nirgendwo werden die Gewinne beschleunigt; ohne Eingriff muss die Rendite eindeutig sinken.
- Eine Dauerregel signalisiert den Wetteinstieg k Perioden nach Beginn der Trendbildung; der Trendanfang wird erst mehrere Perioden nach dem Start der Bewegung bekannt.
- Die statistische Analyse liefert eine Verteilung der Trenddauern vor einer katastrophischen Rücknahme, und der Einstieg wird an einem festen Punkt dieser Verteilung signalisiert.
- Das achtzigste Perzentil ist eine gute Betriebsregel.
- Die rechtzeitige Identifikation des Wechsels von Divergenz zu Reversion ist für die Ausbeutung entscheidend.
- Im Timing des Einstiegs gibt es viel weniger statistische Vergebung als bei Popcorn-Bewegungen.
- Wer vor der Klippenkante, Punkt C in Abbildung 11.5, nicht einsteigt, verpasst im Wesentlichen die ganze Gelegenheit.
- Bei der Popcorn-Bewegung in Abbildung 11.3 senkt ein später Einstieg die Rendite der Wette nur marginal.
- Idealerweise würde man den Beginn des Katastrophensprungs kurz vor dem Eintreten erkennen, mit genug Zeit für eine Wette ohne Market Impact, und das Ende kurz danach, um das Maximum zu erfassen.
- Keine der beiden Identifikationsaufgaben hat sich bisher als leicht erwiesen; Näherungen auf Basis von Dauermaßen sind etabliert.
- Langsame Volatilitätsanstiege fließen in die dynamische Neukalibrierung der Modelle; ein Anstieg von ausreichender Größe in einem kurzen Intervall außerhalb dieser automatischen Anpassung ist ein Risikoszenario.
- Die Erwartung eines solchen Volatilitätssprungs ist dem Modell aus der Datenanalyse nicht zugänglich und kann vom Modellierer mitgeteilt werden.
- Weil Katastrophenbewegungen fünf Zeitschritte nach Beginn identifiziert werden, wird der zugrunde liegende Trend geschätzt, indem mindestens die fünf jüngsten Beobachtungen ausgeschlossen werden.
- Einem davonlaufenden Markt wird nicht hinterhergejagt.
- Gewartet wird auf den ersten Rücksetzer Richtung null im NYSE-TICK.
- Eingestiegen wird auf dem nächsten Bounce nur, wenn dieses Niveau hält.
- Ein guter Preis ist wichtiger als die Beteiligung an jeder Bewegung.
- Long wird nicht bei hohem NYSE-TICK eingegangen.
- Der Markt wird nicht bei niedrigen NYSE-TICK-Werten verkauft.
- Der Einstiegspreis wird so gelegt, dass das Chance-Risiko günstig ist, und gehandelt wird nur, wenn die Marktaktion zu den Parametern passt.
- Nach einem Stop innerhalb weniger Minuten durch starken Verkauf und Bruch wichtiger Niveaus in allen Indizes wurde der erste Bounce verkauft, sofern der Verkaufsdruck anhielt.
- Dieser Verkauf wurde bis zu den Overnight-Tiefs geführt.
- Zog der Rücksetzer schärfer als erwartet und der Bounce blieb schwach, weil das Kaufen nicht anhielt, wurde dieser Bounce für einen Scalp verkauft.
- Im Trend wird auf einen Rücksetzer gewartet, bevor eine Position eröffnet wird.
- In einer Trading-Range liegen die Einstiege nahe den Extremen und nicht in der Mitte, und die Ziele bleiben bescheiden.
- Erfolgreiche Trades in choppy Märkten waren selektiver, nahe den Rändern und kürzer gehalten.
- Sie nutzten Ausbruch, Fehlausbruch oder die Rückkehr in die Range.
- Handelsideen entstehen, indem Themen identifiziert werden, die über Sektoren oder Assetklassen hinweg gelten.
- Das Kursziel steht zu Beginn, damit das Gewinnpotenzial den akzeptierten Verlust übersteigt.
- Die Größe riskiert einen festen, kleinen Prozentsatz des Portfoliowerts auf die Idee.
- Längerfristige Trades werden auf Rücksetzern aufgestockt, nachdem sie in die richtige Richtung gelaufen sind und profitabel bleiben.
- Vor der Eröffnung wird ein recherchiertes Setup und seine Ausführung visualisiert.
- Der Privattrader darf auf die beste Gelegenheit warten. Banken müssen im Anleihemarkt und Getreideproduzenten im Getreidemarkt fast zu jedem Preis aktiv sein.
- Ein brauchbarer Plan ist schriftlich und nennt genau, unter welchen Bedingungen eingestiegen wird. Im Augenblick wird nicht entschieden, weil man dann von der Menge eingesogen wird.
- Die Gründe für den Einstieg werden vor dem Trade aufgeschrieben. Bei offener Position darf der Plan nicht geändert werden.
- Bauchgefühl ist keine Methode. Die zwei Alternativen sind Fundamentalanalyse und technische Analyse.
- Gekauft wird nicht, weil eine Prognose dramatisch klingt. Aus dem Markt ist zu lesen, ob Bullen oder Bären die Kontrolle haben und wie wahrscheinlich der Trend weiterläuft.
- Vor dem Einstieg werden drei Zahlen aufgeschrieben: Einstieg, Ziel und Stop. Ein Trade ohne diese drei Zahlen ist Glücksspiel.
- Bei Aufwärtstrend der Woche und fallendem Tagesoszillator liegt der Kauf unter dem schnellen Tages-EMA auf dem Niveau einer durchschnittlichen Abwärtsdurchdringung oder einen Tick über dem Hoch des Vortags.
- Der Buy-Stop wird täglich auf einen Tick über den letzten Balken gesenkt, bis der Einstieg kommt oder der Wochenindikator umkehrt und das Kaufsignal aufhebt.
- Bei Abwärtstrend der Woche wird eine Rally des Tagesoszillators abgewartet; der Short liegt über dem schnellen Tages-EMA auf dem Niveau einer durchschnittlichen Aufwärtsdurchdringung oder einen Tick unter dem Tief des letzten Balkens und wird bei fortgesetzter Rally täglich angehoben.
- Das Impulse-System ist ein Zensursystem: Es sagt, was zu unterlassen ist. Ist Woche oder Tag rot, ist kein Kauf erlaubt. Ist Woche oder Tag grün, ist kein Shorten erlaubt.
- Ein kurzfristiger Momentum-Trader darf kaufen, sobald beide Zeitebenen grün werden.
- Beim Versuch, Wendepunkte zu fangen, kommen die besten Signale vom Verlust der Farben Grün oder Rot, nicht von Grün oder Rot selbst.
- Die beste Kaufzeit ist unmittelbar nach dem Verschwinden von Rot.
- Fällt die Aktie und zeigt auch nur Woche oder Tag weiter Rot, ist Kaufen nicht erlaubt.
- Beim Daytrading wird zuerst der 25- oder 30-Minuten-Chart als langfristige Zeitebene gelesen und dort die strategische Entscheidung Bulle oder Bär getroffen; Einstieg und Stop kommen danach vom 5-Minuten-Chart.
- Für Aktien-Daytrading teilt ein 39-Minuten-Chart den Handelstag von 9:30 bis 16:00 Uhr, 390 Minuten, in zehn Bars für die strategische Entscheidung; der fünfmal schnellere 8-Minuten-Chart dient den taktischen Ein- und Ausstiegen.
- Beim Swing-Trading darf ein Intraday-Chart den Einstieg kurz timen, danach wird zum Tageschart zurückgekehrt. Wer den Intraday-Chart weiter beobachtet, wird voraussichtlich vorzeitig aus dem Trade geschüttelt.
- Hören Wochen- und Tagesimpuls auf, rot zu sein, ist der Kauf erlaubt. Verschwindet Grün auf beiden Zeitebenen, darf geshortet werden.
- Der Tagesimpuls wechselt fast immer vor dem Wochenimpuls die Farbe. Für einen Boden wird der Kauf erst erlaubt, wenn der Tag nicht mehr rot ist und der Woche von Rot nach Blau wechselt. Für ein Top wird der Short erst erlaubt, wenn der Tag Grün verloren hat und die Woche ebenfalls Grün verliert.
- Gegen den Zensor wird nicht gehandelt. Das Impulse-System sagt, was nicht erlaubt ist.
- Wert liegt in der Zone zwischen einem kurzen und einem langen gleitenden Durchschnitt. Gekauft wird unter dem Wert mit Gewinnmitnahme am Wert, oder über dem Wert geshortet und am Wert gedeckt.
- Eine strenge Regel verbietet Käufe über der oberen Kanallinie und Shorts unter der unteren Kanallinie.
- Profis faden Ausbrüche: Sie shorten, sobald ein Aufwärtsausbruch stockt, und kaufen, wenn ein Abwärtsausbruch in die Range zurückkehrt. Die meisten Ausbrüche sind Erschöpfungsbewegungen, die bald abgebrochen werden.
- Kanallinien markieren Zonen für Einstiege gegen Ausbrüche, mit Gewinnzielen in der Wertzone.
- Gerald Appel: Ist der Kanal relativ flach, ist der Markt fast immer ein guter Kauf nahe dem Boden seines Handelskanals und ein guter Verkauf nahe der Oberseite.
- Steigt der Kanal scharf, ist die Rückkehr zum gleitenden Durchschnitt nach einem Stoß über die obere Linie eine ausgezeichnete Kaufgelegenheit. In einem scharfen Abwärtstrend ist der Rücklauf zum Durchschnitt nach einem Bruch unter die untere Linie eine weitere Short-Gelegenheit.
- Steigt der Kanal, wird nur long in der Wertzone zwischen schnellem und langsamem Durchschnitt gekauft. Fällt er, wird in der Wertzone geshortet.
- Kauf an der unteren Kanallinie plus bullische Divergenz. Verkauf an der oberen Kanallinie plus bärische Divergenz.
- Käufe auf dem Tag, wenn die Woche steigt. Shorts auf dem Tag, wenn die Woche sinkt.
- Bei Lovvorns ATR-Kanälen ist der Kauf der falsche Abwärtsausbruch, der minus 3 ATRs erreicht und dieses Tief verwirft.
- Wer einen starken Trend nicht hinterherlaufen will, geht eine Zeitebene tiefer. Die Tiefen mehrerer jüngerer Durchstiche unter den langsamen EMA werden zur durchschnittlichen Penetration gemittelt. Die Kauforder für den nächsten Tag liegt in diesem Abstand unter dem EMA und wird täglich nachgezogen. Das Rauschen liefert den Einstieg in den Trendfolge-Trade.
- Bei SLB wurde während der Signalbar gekauft, ohne den Schluss abzuwarten: 2.000 Stück zu 60,80 Dollar, Stop bei 59,12 Dollar. Die Bar hatte über das Bruchniveau zurückgeschlossen, und das Histogramm war nach oben getickt.
- Die Kaufnote ist (Hoch minus Kaufkurs) geteilt durch (Hoch minus Tief) der Tagesbar. Über 50 Prozent ist sehr gut, also die untere Hälfte der Bar. 100 Prozent wäre der tiefste Tick, 0 Prozent der höchste Tick und die Erinnerung, ausreißende Kurse nicht zu jagen.
- Lautet die Antwort auf die Frage, ob dies ein A-Trade ist, nein, wird weitergesucht. Lautet sie ja, beginnen Risikorechnung, Positionsgröße und Einstiegsplan.
- Gehandelt werden nur drei Systeme: falscher Bruch mit Divergenz, Rücksetzer zur Value Zone, also Käufe von Rücksetzern im Aufwärtstrend und Shorts von Rallyes im Abwärtstrend, und selten das Extrem, also stark geschlagene Aktien oder ins Stocken geratene wilde Rallyes. Eine Idee oder ein Tipp außerhalb dieser Systeme wird nicht gehandelt.
- Der Plan nennt die Strategie, prüft die Termine von Zahlen, Dividenden oder Kontrakt-Rolls und legt Einstieg, Ziel, Stop und Größe fest. Ein privater Trader darf auf exzellente Setups warten. Die meisten verschenken diesen Vorteil aus Handelsdrang.
- Die Art zu handeln ist so persönlich wie eine Handschrift. Eine Strategie wird definiert, getestet, und ein Chart, der sie vollkommen zeigt, wird neben den Schreibtisch gehängt. Gesucht werden Charts, die am Einstiegstag so aussahen.
- Passt ein scheinbar attraktiver Trade in kein Handelssystem, gibt es keinen Trade. Zuerst wird das System gewählt, dann werden Datum und Ticker notiert und der Trade bewertet; nur bei genug hohem Score wird der Plan fertiggestellt, sonst wandert das Blatt in den Papierkorb.
- Elder handelt nur Ideen mit einem Trade-Apgar von 7 oder höher und ohne eine einzige Zeile mit null. Erst dann legt er Einstieg, Ziel und Stop fest und entscheidet die Größe.
- Die drei Kästen im Kern des Tradebills verlangen für jeden Trade drei Zahlen: den Einstieg, das Ziel und den Stop.
- Beim Long-Apgar der Strategie „false breakout with a divergence“ verbietet ein roter Weekly Impulse den Kauf, Grün ist in Ordnung und kann zu spät sein, Blau nach Rot zeigt, dass die Bären Kraft verlieren, und ist eine gute Kaufzeit. Der Daily Impulse wird mit denselben Fragen und derselben Skala von null, eins und zwei bewertet.
- Der Tagespreis auf dem Tageschart erhält null, wenn der letzte Preis über dem Wert liegt, eins in der Value-Zone und zwei unter dem Wert. Über dem Wert kann der Kauf zu spät sein, in der Zone ist er in Ordnung, unter dem Wert kann es ein Schnäppchen sein.
- Der False Breakout erhält null, wenn keiner vorliegt, einen Punkt, wenn er schon geschehen ist, und zwei Punkte, wenn er kurz davor ist.
- Elder analysiert immer zwei Zeitebenen, und für den Einstieg muss mindestens eine ein perfektes Muster der Strategie zeigen. Sehr selten sind beide perfekt; eine perfekt und die andere nur gut genügt. Sieht keine perfekt aus, ist es kein A-Trade, und die Aktie wird fallengelassen.
- Wird die rote Spalte angekreuzt, kann daneben der Preis notiert werden, ab dem die Antwort auf Gelb oder Grün wechselt. Das hebt den Score und erlaubt den Einstieg auf diesem Niveau.
- Im Einklang mit dem Primärtrend: im Bullenmarkt Käufe an mittleren bis tiefen Stellen, im primären Bärenmarkt Verkäufe an Zwischenhochs, in einer langgezogenen Trading Range, auch Dow Theory Line genannt, long und short an den Wendepunkten.
- Gegen den Primärtrend einzusteigen ist nur zulässig, wenn sehr starke Zwischenzyklus- und starke Nebenzyklus-Anzeichen eine Gegentrendkorrektur unmittelbar ankündigen. Diese Stöße können ein Drittel bis zwei Drittel einer vorigen unkorrigierten Primärbewegung zurückholen.
- Drei Szenarien bleiben gleichzeitig frisch, und für jedes wird vorab festgehalten, welche Ereignisse es herbeiführen müssten, damit der Trader die Position ändern oder umkehren kann, sobald der Markt Optionen abschneidet.

## Risiken und Grenzen

- Unter der Annahme, dass die Wahrscheinlichkeit p eines weiteren Abtauchens konstant ist und erst bei einem festen Endpreis F alles geschlossen wird, ist average-in nie die profitabelste der drei Einstiegsarten.
- Scaling-in muss im Backtest nicht optimal sein, ist im Live-Handel aber oft nützlich, weil Volatilitäten und Wahrscheinlichkeiten sich ändern.
- Die meisten Privattrader verspielen den Vorteil des Wartens durch Overtrading.

## Beispiele

- Im Short-Beispiel nahm Bar 4 das nachgezogene Ein-Bar-Tief. Weder Bar 2 noch Bar 3 hatten das Tief des vorigen Bars genommen. Der Schutz-Buy-Stop lag einen Tick über dem Hoch von Bar 3, dem höchsten Bar seit der bärischen Momentumumkehr.
- Beim EUR/USD entstand die bullische Wochen-MACD-Umkehr in der Woche zum 20. Oktober. Drei Tagesbars später drehte der Tages-MACD bullisch. Am Folgetag wurde einen Tick über dem Hoch des Vortags gekauft, mit Stop einen Tick unter dem Swing-Tief vor der bullischen Umkehr.
- Im 5-Minuten-Daytrade lag der Swing-Entry-Short unter 1356,25 und wurde am nächsten Bar ausgeführt, mit Buy-Stop einen Tick über dem Swing-Hoch bei 1362,75.
- Im GLD-USO-Vergleich arbeitet der adaptive Preisspread deutlich besser als die Ratio, obwohl das Paar nicht wirklich kointegriert ist und die Ratio dann eine dynamische Hedge Ratio ersparen kann.
- Bei einem Monatszyklus wird die Stochastic-Länge auf 10 gesetzt, weil er etwa 10 Tage auf und 10 Tage ab hat. Die konventionelle Regel mit dem Zwei-Pol-Stochastic ergibt auf 10 Jahren S&P-Futures-Daten eine sehr schlechte Equity-Kurve, die Antizipationsregel eine allgemein profitable.
- Die Antizipationsregel gilt für die meisten Oszillatoren, etwa den Bandpassfilter und den Zwei-Pol-RSI. Mit dem Zwei-Pol-Stochastic ist sie kein vollständiges System: Die 10-Bar-Periode dient nur der Demonstration, kann je Symbol optimiert werden, und Stop-Loss-Werte wurden nicht verwendet.
- Im Spread GLD minus Hedge-Ratio mal GDX wird der Spread gekauft, wenn der Z-Score auf oder unter −2 fällt, und geshortet, wenn er auf oder über 2 steigt. Mittel und Standardabweichung des Z-Scores stammen nur aus dem Trainingsset. Die P&L verwendet die Position des Vortags.
- Die Regel von Khandani und Lo kauft die Aktien mit der schlechtesten Rendite des vorigen Tages und shortet die mit der besten. Das Gewicht ist der negative Abstand der Aktienrendite von der gleich gewichteten Indexrendite, geteilt durch die Zahl der Titel mit endlichem Schluss dieses Tages. Titel ohne gültigen Preis oder ohne gültige Tagesrendite erhalten Gewicht 0.
- Dieselbe Auswahl, aber mit Aktualisierung zur Markteröffnung statt zum Schluss, hebt im S&P 500 im Jahr 2006 die Sharpe Ratio vor Kosten von etwa 0,25 auf 4,43 und nach 5 Basispunkten je Trade von etwa −3,19 auf 0,78.
- Von 87 Wetttagen an Exhibition Park waren 57 schnelle Bahntage; die Regression setzt dort 32.501 Dollar und erhält 38.364 Dollar zurück, Gewinn 5.863 Dollar, an den übrigen Tagen 17.180 Dollar Einsatz und 16.515 Dollar Rückfluss, Verlust 665 Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 153–172 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-009-p153-p172|S. 153–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 210–229 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-012-p210-p229|S. 210–229]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 400–419 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-022-p400-p419|S. 400–419]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 457–476 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-025-p457-p476|S. 457–476]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-002-p020-p039|S. 20–39]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 210–225 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-012-p210-p225|S. 210–225]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 202–214 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-014-p202-p214|S. 202–214]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The New Trading For a Living.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-004-p058-p077|S. 58–77]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-018-p324-p343|S. 324–343]]
- The New Trading For a Living.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-019-p343-p362|S. 343–362]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 39–58 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-003-p039-p058|S. 39–58]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-002-p020-p039|S. 20–39]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 39–40 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-003-p039-p040|S. 39–40]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]

## Verwandte Themen
