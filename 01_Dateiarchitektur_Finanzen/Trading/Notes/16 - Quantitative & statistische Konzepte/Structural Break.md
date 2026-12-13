---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Zeitreihen"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Structural Break


## Kurzdefinition

- Ein Structural Break entsteht, wenn ein Ereignis die Natur der untersuchten Zeitreihe verändert und nicht sachgerecht behandelt wird.
- Ein Strukturbruch ist der Übergang von einem Marktregime in ein anderes, zum Beispiel von einem Mean-Reversion-Muster zu einem Momentum-Muster.
- Sub- und Super-Martingal-Tests prüfen eine explosive Zeittrendkomponente, ohne die übliche ADF-Spezifikation zu verwenden.

## Kernaussagen

- Unbehandelt leitet ein solcher Bruch die Forschung fehl.
- Das Problem tritt auf bei Spreads mit wechselnden Gewichten, bei Körben mit wiederangelegten Dividenden oder Kupons, bei Rebalancing, bei Wechseln der Indexmitglieder und beim Ersatz ausgelaufener Kontrakte.
- Portfolio-Manager setzen eine Wette typischerweise nach einem Ereignis wie einem Strukturbruch, einem extrahierten Signal oder einem mikrostrukturellen Phänomen.
- Diese Ereignisse können mit einer Makroveröffentlichung, einem Volatilitätssprung oder einer deutlichen Abweichung eines Spreads vom Gleichgewicht verbunden sein.
- Strukturbruchtests fallen in CUSUM-Tests und Explosivitätstests.
- CUSUM-Tests prüfen, ob kumulative Prognosefehler signifikant von weißem Rauschen abweichen.
- Explosivitätstests prüfen, ob der Prozess exponentiell wächst oder kollabiert, was mit Random Walk oder Stationarität unvereinbar und auf Dauer unhaltbar ist.
- Explosivitätstests unterteilen sich in Right-Tail-Unit-Root-Tests unter einer autoregressiven Spezifikation und in Sub- oder Super-Martingal-Tests unter verschiedenen Funktionsformen.
- Zusätzlich unterscheiden sich Explosivitätstests danach, ob sie eine Blase oder mehrere Blasen zulassen.
- Blasen umfassen hier nicht nur Kursanstiege, sondern auch Ausverkäufe.
- Ein Zyklus aus Blase, Platzen und neuer Blase lässt die Reihe für Ein-Blasen-Tests stationär erscheinen, deshalb sind Mehr-Blasen-Tests robuster.
- Strukturbrüche bieten einige der besten Chance-Risiko-Verhältnisse, weil die Verliererseite ihren Fehler typischerweise zu spät erkennt.
- Eine Erklärung der Verschlechterung außer Stichprobe lautet, die Dynamik des Marktes habe sich geändert, als die Out-of-Sample-Periode begann.
- Eine weitergehende Fassung nimmt an, die Änderung sei eingetreten, weil zu viele Händler die Regel übernommen und das Muster durch ihr Handeln zerstört haben.
- Beide Fassungen setzen eine Änderung der Marktdynamik voraus; die Erklärung über den Data-Mining-Bias passt ebenfalls dazu, dass die Leistung außer Stichprobe tendenziell schlechter ist, und kommt ohne diese Annahme aus.
- Es wäre seltsam, fast teuflisch, wenn der Markt sein Verhalten immer genau dann änderte, wenn eine Regel aus dem Labor in den Handel wechselt, und zwar so oft, wie Regeln außer Stichprobe scheitern.
- Um die Finanzkrise 2008 ändern VIX und seine Futures das Regime, was den Leistungssprung der VX-Kalenderspread-Strategie um Oktober 2008 erklären kann.
- Das Streudiagramm ES gegen VX zeigt zwei Hauptregime, 2004 bis Mai 2008 und August 2008 bis 2012; kürzere Abschnitte können Übergänge sein und werden ignoriert.
- Eine lineare Regression oder ein Johansen-Test auf der Mischung beider Regime wäre ein Fehler.
- Der Crack Spread steigt dramatisch etwa vom 9. März 2007 bis zum 3. Juli 2008 und fällt danach scharf.
- Das ETF-Paar GLD gegen GDX verlor 2008 die Kointegration; die ergänzte Hypothese war der hohe Rohölpreis, und mit dem Ölpreis als zusätzlicher Eingabe arbeitete das Modell wieder.
- Abweichungen des Live-Handels vom Backtest werden oft als Strukturbruch der Marktstruktur durch Regulierung oder Makroökonomie erklärt und nicht als Backtest-Fallstrick.
- Auch eine algorithmische Strategie verlangt danach die Beurteilung, ob das Modell nach dem Bruch noch gültig ist.
- Tsay (1989) überführt das SETAR der Alternative in ein Problem des Modellwechsels, indem die Autoregression nach der Schwellengröße x_{t−d} geordnet wird und die Schwelle r1 als Änderungspunkt dient.
- Unterhalb von r1 gelten die Koeffizienten des ersten Regimes, ab r1 die des zweiten; die geordnete Autoregression ändert die Abhängigkeit von den eigenen Verzögerungen nicht, sie stellt sie nur im Schwellenraum statt im Zeitraum dar.
- Unter der Null eines linearen AR(p) gibt es in dieser geordneten Autoregression keinen Modellwechsel, und die standardisierten Vorhersageresiduen bleiben ohne Zusammenhang mit den Regressoren.
- Der TAR-F-Test prüft genau diesen ausbleibenden Modellwechsel und braucht dafür weder den Wert der Schwelle noch die Zahl der Regime.
- Hochfrequente Finanzdaten werden oft von äußeren Ereignissen beeinflusst, etwa einer Zinsänderung des Offenmarktausschusses der US-Notenbank oder einem Sprung des Ölpreises; ACD-Anwendungen stehen dann vor Interventionen von außen.
- Die Wirkung solcher externen Ereignisse lässt sich mit der Interventionsanalyse von Box und Tiao (1975) erfassen.
- Für die Apple-Range ist der Interventionszeitpunkt der 26. Januar 2001, t0 = 522, der letzte Handelstag vor der Umstellung der Tickgröße; die Indikatorvariable ist 1 für i ≤ t0 und 0 sonst.
- Das Dauer-Modell mit Intervention lautet ψi = α0 + γ I(t0)i + α1 xi−1 + β1 ψi−1; γ ist der Rückgang der erwarteten Duration durch die Dezimalisierung der Aktienkurse.
- Die Schätzung γ̂ = 0,0011 bei Standardfehler 0,0003 ist auf dem 1-Prozent-Niveau signifikant und positiv, sodass die Dezimalisierung den erwarteten Wert der täglichen Range senkt.
- Im Interventionsmodell folgen die Innovationen W(2,2835) unterhalb und W(2,7322) oberhalb der Schwelle 0,04753, mit Standardfehlern 0,0413 und 0,0780.
- Selbst wenn die Daten zu einer statistischen Verteilung passen oder historische Verteilungen vorliegen, können Verschiebungen der Marktstruktur die Verteilung verschieben. In manchen Fällen ändert sich die Form, in anderen die Parameter.
- Mittelwert und Varianz, die aus historischen Daten für einen normalverteilten Input geschätzt wurden, können in der nächsten Periode andere sein. Gebraucht würden vorausschauende Wahrscheinlichkeitsverteilungen, die sich selten bestimmen lassen.
- Stufensprünge und Trends im Spread sind die Fälle, in denen Reversionswetten scheitern: der Spread verengt sich plötzlich und schwankt danach um ein neues, niedrigeres Mittel.
- Ein großer Prognosefehler am Tag des Sprungs löst die Überwachung aus, weil eine Verletzung der Modellannahmen die Prognosen ungültig machen kann.
- Ein fundamentaler Grund für das neue Verhalten kann die Wette beenden; wird keiner gefunden, wird einige Tage beobachtet, ob der Spread in die alte Spanne zurückwandert oder auf dem neuen Niveau bleibt.
- Wandert er zurück, ist kein Eingriff nötig; bleibt er auf dem neuen Niveau, wird dieses Wissen ins Modell gegeben, beim EWMA durch einen einmalig höheren Diskontfaktor.
- Nicht jeder Niveauwechsel ist ein einzelner Sprung; oft wird das neue Niveau über mehrere Tage gewandert.
- Änderung kann abrupt in einem Kalenderjahr eintreten, Beispiel 11. September 2001, oder langsam über ein oder mehrere Jahre.
- Eine einzelne Verschiebung des Mittelwerts zerstört die Mean-Reversion-Eigenschaft nur, wenn der Prozess zu einem globalen Mittel zurückkehren muss. Das wäre eine ungewöhnlich enge Deutung.
- Ein einzelner Wechselpunkt kann die Randverteilung zweigipflig machen, ohne die Reversion innerhalb der Abschnitte aufzuheben.
- Ein Bruchpunkt entsteht hier, wenn eine fundamentale Entwicklung, eine Übernahmeankündigung, das lehrbuchmäßige Reversionsverhalten eines Paares beendet.
- Verluste entstehen durch das anhaltende Wachstum des Spreads, nicht durch seine Größe: die Glattstellung erfolgt später und bei deutlich verschobenem lokalem Mittel.
- Wirkt der Bruch auf die gemeinsame Struktur der Renditereihen, erfüllen die Aktien die Auswahlkriterien nicht mehr und der Handel endet. Bleibt die Struktur und schwingt der Spread um ein neues oder das bisherige Niveau, wird nach der Störung wieder profitabel gehandelt.
- Die Kreditkrise 1998 veränderte die Kursdynamik, indem das Kreditrating vorübergehend zur Preisdiskriminierung im Aktienmarkt wurde. Eine solche Episode hatte es in der Statistical Arbitrage zuvor nicht gegeben.
- Gilt der Bruch der gemeinsamen Struktur der Aktienrenditereihen, erfüllen die Aktien die Paarauswahl nicht mehr und der Handel endet; bleibt die Struktur, mit Spreads um ein neues Niveau oder zurück zum jüngeren historischen Niveau, geht der Handel nach der Störung weiter.
- Die Spaltung in Misserfolge und Erfolge im Jahr 2000 markiert einen Zustandswechsel in der Dynamik der Hochfrequenz-Reversion.
- Die Performance-Wasserscheide 2002 galt vielen als Tod der Statistical Arbitrage als Absolute-Return-Generator; andere sahen vorübergehende Strukturprobleme und Bedingungen einer Wiederkehr.
- Die Chancenarmut der Risk Arbitrage 2002 bis 2005 kam vom Strukturwandel der Wirtschaft.
- Performanceprobleme entstehen durch Änderungen der Marktstruktur, die die zeitliche Dynamik ändern und die prognostizierten Muster stören.
- Die anerkannten strukturellen Änderungen der Preisbewegungen innerhalb des Tages durch Dezimalquotierung und Cent-Schritte können die Struktur der Tagesendkurse über die Zeit geändert haben; alternativ erklären andere Faktoren das schlechte Simulationsergebnis 2003 bis 2004.
- Massiver Strukturwandel durch Reaktionen auf Terroranschläge, Kriege und eine Reihe von Unternehmensverfehlungen wurde für das eine Geschäft als vorübergehende Unterbrechung akzeptiert und für das andere, wie sich zeigte zu Unrecht, als Ende.
- Die Hypothese einer geänderten zeitlichen Kursstruktur, die frühere Modelle zu Rauschen macht, wird durch die positive und statistisch signifikante Korrelation von Prognose und Ergebnis eines Fonds widerlegt.
- Die Dynamik wurde erratisch, mit variabel längeren oder kürzeren Haltedauern.
- Das Erkennen einer Dynamikänderung in stark verrauschten Daten dauert, weil sich Evidenz ansammeln muss, und die Verzögerung senkt die Rendite aus der systematischen Signalausbeutung.
- Selten springt ein System augenblicklich von einem Gleichgewicht zum nächsten; häufiger ist ein Änderungsprozess, und Überschießen sowie elastisches Zurückprallen fügen Volatilität hinzu.
- Für die relativen Aktienpreise gibt es keine Theorie, die den Modellbau bei solchen Verzerrungen leitet.
- Abbildung 9.5 zeigt einen Spread, der durch undiszipliniertes Anlegerverhalten ungewöhnlich weit aus dem normalen Variationsbereich gestoßen wird und nach der Panik das normale Muster wieder aufnimmt.
- Zum Zeitpunkt t2 hat das Modell eine andere Einschätzung des normalen Spread-Verhaltens als zum Zeitpunkt t1.
- Ein kürzerer Lookback signalisiert den Ausstieg zu früh und schreibt einen Verlust fest; ein längerer liefert den Standardgewinn über längere Dauer und eine viel niedrigere Rendite.
- Ohne Eingriff muss die Rendite in dieser Störung sinken.
- Ab März 2003 zeigten die Indikatoren gleichzeitig eine Verschiebung zu positivem Bias und fortgesetzten negativen Bias, einzigartig in mehr als einem Jahrzehnt: die Struktur ist durcheinander, ungefestigt und im Übergang.
- Große abrupte und wiederholte Verschiebungen sind immens schwer zu beherrschen, und Modelle funktionieren während des Strukturwechsels oft nicht.
- Zustandswechsel sind typischerweise unbelohnend oder negativ; Verluste zu vermeiden und die Modelle auf die neuen Strukturen umzubauen, heißt, es gut gemacht zu haben.
- Ein Drittel der historischen Performance kann durch nicht umkehrbare Marktentwicklungen 2000 bis 2002 weg sein; die Störungen 2002 bis 2003 waren in ihrer Wirkung auf Statistical Arbitrage wahrscheinlich früh 2004 ausgestanden, und die Häufigkeit der Störungen ist stark gesunken.
- Seit Anfang 2004 hat sich der Spread-Prozess vom Popcorn-Prozess zum Katastrophenprozess geändert.
- Der kritische Bruch ist das Auftreten lokaler Trends innerhalb der Periode, die klassisch als hinreichend lokal galt, um konstant zu sein.
- Die genannte Grenze der Gültigkeit liegt vor 2002 für den Popcorn-Prozess und nach Mitte 2004 für den Katastrophenprozess, mit 18 Monaten dazwischen, die von den störenden Einflüssen des Wandels beherrscht sind.
- Über die verlängerte Dauer verschiebt sich der lokale Mittelwert stärker, als sich wegdefinieren lässt, und entwertet den grundlegenden Popcorn-Prozess.
- Die Cuscore-Statistik erkennt eine Trendänderung: Q ist die Summe von (yt minus β mal t) mal t.
- Im Beispiel wechselt die Steigung zum Zeitpunkt 10 von 1,0 auf 1,3; der Knick ist mit dem Auge kaum sichtbar, der Cuscore steigt von einem konstanten zu einem exponentiellen Verlauf.
- Mit addiertem Rauschen einer Student-t-Verteilung auf fünf Freiheitsgraden ist die Steigungszunahme praktisch unsichtbar, und der Cuscore signalisiert bis Zeitpunkt 15 hohe Wahrscheinlichkeit und ein oder zwei Perioden später praktische Sicherheit.
- Finanzreihen liefern die Änderungsrate nicht mit, und der geglättete lokale Trend vor der Katastrophe wird verunreinigt.
- Penny-Ticks haben die Trägheit des Achtel-Ticks beseitigt und die Dynamik zu den beschriebenen Katastrophenbewegungen geändert.
- Weitreichende Strukturänderungen aus Kapitel 10 erzeugen die Bedingungen eines neuen Paradigmas.
- Verhält sich der Markt in den letzten etwa fünf Fällen eines Musters deutlich anders als historisch, erwägt der Autor eine Verschiebung der Marktmuster.
- Verhalten sich die letzten Fälle über viele verschiedene Variablen und Zeiträume abnormal, verstärkt das den Eindruck eines Marktshifts.
- Das wiederholte Durchrechnen historischer Ergebnisse schärft das Gespür dafür, wann Muster sich ändern und historische Präzedenzfälle nicht mehr gelten.
- Weicht der Markt von seiner historischen Tendenz ab, können besondere situative Kräfte am Werk sein, und daraus können gute Trades entstehen.
- Analysen informieren nur über historische Tendenzen; ein Markt, der sich nicht konsistent mit seiner Geschichte verhält, weist auf diese Kräfte hin.

## Funktionsweise

- Der Brown-Durbin-Evans-Test schätzt rekursive Kleinste Quadrate auf wachsenden Teilstichproben und bildet standardisierte Ein-Schritt-Prognoseresiduen.
- Unter einer konstanten Beta ist die CUSUM-Statistik des Brown-Durbin-Evans-Tests normalverteilt mit Mittelwert 0 und Varianz t minus k minus 1.
- Der Chu-Stinchcombe-White-Test lässt die Features weg, setzt die Null auf keine prognostizierte Änderung und arbeitet direkt mit den Logpreis-Niveaus.
- Die standardisierte Abweichung des Chu-Stinchcombe-White-Tests ist unter der Null standardnormal.
- Der einseitige kritische Wert dieses Tests ist die Quadratwurzel aus der Summe von b und dem Logarithmus des Abstands der beiden Zeitpunkte.
- Der Chow-Typ-Dickey-Fuller-Test schätzt die Differenz der Reihe auf den verzögerten Stand mal einer Dummyvariablen, die vor dem Bruch 0 und ab dem Bruch 1 ist.
- Die Prüfgröße ist der geschätzte Koeffizient geteilt durch seine Standardabweichung, und bei unbekanntem Bruchdatum nimmt Andrews das Supremum über ein inneres Intervall.
- SADF ist an jedem Endpunkt das Supremum der ADF-Statistiken über rückwärts expandierende Startpunkte bei festem rechtem Rand.
- Der gewöhnliche ADF ist der Spezialfall, in dem die minimale Länge gleich Endpunkt minus 1 ist.
- SADF wird an jedem zulässigen Endpunkt berechnet, der Chow-Supremumstest nur am Stichprobenende, und SADF führt keine Dummyvariable ein.
- QADF ersetzt das Supremum durch ein Quantil der ADF-Werte im Fenster und misst die Dispersion als Abstand der Quantile q plus v und q minus v.
- Der bedingte ADF ist der Mittelwert der ADF-Werte oberhalb eines Quantils und ist nach Konstruktion höchstens so groß wie SADF.
- Die Null ist Beta gleich 0, die Alternative Beta ungleich 0, unter polynomialen, exponentiellen oder Potenztrends.
- Das Polynom ersten Typs regressiert den Stand auf eine Konstante, einen linearen Trend und ein Quadrat der Zeit.
- Das Polynom zweiten Typs regressiert den Logpreis auf eine Konstante, einen linearen Trend und ein Zeitquadrat.
- Der exponentielle Trend schreibt den Stand als Alpha mal e hoch Beta t, gleichbedeutend mit einem linearen Trend im Logpreis.
- Der Potenztrend schreibt den Stand als Alpha mal t hoch Beta, gleichbedeutend mit einem Log-Zeit-Trend im Logpreis.
- Wie bei SADF wird jede Spezifikation an jedem Endpunkt mit rückwärts expandierenden Startpunkten geschätzt, und die Statistik ist das Supremum des Betrags der t-Statistik von Beta.
- Der Betrag wird verwendet, weil explosives Wachstum und Kollaps gleichermaßen interessieren.
- Gegen die Bevorzugung langer Fenster wird die t-Statistik zusätzlich durch die Fensterlänge hoch Phi geteilt, mit Phi zwischen 0 und 1.

## Voraussetzungen

- Am Anfang und am Ende müssen mögliche Bruchpunkte ausgespart werden, damit jedes Regime mit genug Beobachtungen geschätzt wird.
- Für die gezeigte SADF-Schätzung werden Logpreise, eine minimale Stichprobenlänge, eine Trendvorgabe und die Lagzahl gebraucht.
- Die Trendvorgabe ist entweder nur eine Konstante, eine Konstante plus linearer Trend oder eine Konstante plus quadratischer Trend.

## Anwendung im Trading

- Der ML-Algorithmus soll lernen, ob es unter diesen Umständen eine treffende Prognosefunktion gibt.
- Ein CUSUM-Filter kann ein Ereignis markieren, wenn eine Strukturbruchstatistik wie SADF ausreichend von einem vorherigen Reset-Niveau abweicht.
- Bevor die Verliererseite den Verlust akzeptiert, hält sie die Position, hofft auf eine Rückkehr und vergrößert sie manchmal, bis sie zum Stop gezwungen wird.
- Die SADF-Linie des E-mini S&P 500 nach dem ETF-Trick springt bei blasenartigem Verhalten und fällt, wenn die Blase platzt.

## Regeln und Kriterien

- Für den einseitigen Chu-Stinchcombe-White-Test ist die per Monte Carlo bestimmte Konstante b bei Alpha 0,05 gleich 4,6.
- Im Null-Lag-Modell auf Logpreisen ist der Zustand bei Beta kleiner als 0 steady mit Grenzwert minus Alpha geteilt durch Beta, bei Beta gleich 0 ein Martingal und bei Beta größer als 0 explosiv.
- Bei Beta kleiner als 0 ist die Halbwertszeit im steady-Zustand der Quotient aus minus dem Logarithmus von 2 und dem Logarithmus der Summe aus eins und Beta.
- Bei Beta größer als 0 ist der erwartete Logpreis gleich minus Alpha geteilt durch Beta, plus (eins plus Beta) hoch t mal der Summe aus dem Logarithmus des Startpreises und dem Bruch Alpha durch Beta.
- SADF testet die Null Beta kleiner oder gleich 0 gegen die Alternative Beta größer als 0.
- Ein Beispiel für QADF ist das Quantil 0,95 mit v gleich 0,025, und SADF selbst ist das Quantil 1, dessen Dispersion nicht definiert ist.
- Für den bedingten ADF nennt der Text als Beispiel das Quantil 0,95.
- Bei Phi gleich 0,5 wird in der einfachen Regression die mit der Fensterlänge sinkende Standardabweichung von Beta ausgeglichen.
- Geht Phi gegen 0, zeigt die Statistik längere Trends, weil langfristige Blasen kurzfristige überdecken.
- Geht Phi gegen 1, wird die Statistik rauschiger, weil mehr kurzfristige Blasen ausgewählt werden.
- Phi ist damit ein Filter auf Gelegenheiten mit einer bestimmten Haltedauer, und als Merkmale können Schätzungen über viele Phi-Werte dienen.
- Wenn eine Strategie aufhört zu funktionieren, wird eine Hypothese über den Grund gebildet und empirisch geprüft, ob die Daten sie stützen; das Ergebnis ist oft eine geänderte Strategie, die wieder profitabel wird.
- Selbst wenn ein Triplet zu umständlich ist, soll eine Regel den Handel von GLD gegen GDX beenden, sobald der Ölpreis eine bestimmte Schwelle überschreitet.
- Regression und Johansen-Test dürfen nicht auf der Mischung beider ES-VX-Regime laufen.

## Risiken und Grenzen

- Beim Brown-Durbin-Evans-Test ist der Startpunkt willkürlich, und die Ergebnisse können dadurch inkonsistent sein.
- Beim Chu-Stinchcombe-White-Test ist das Referenzniveau etwas willkürlich, als Abhilfe dient das Supremum über rückwärts verschobene Fenster.
- Chow unterstellt nur ein Bruchdatum, und die Blase läuft bis zum Stichprobenende ohne Rückkehr zum Random Walk.
- SADF als Supremum der ADF-Werte reagiert empfindlich auf die Abtastfrequenz und die konkreten Zeitstempel.
- Wächst SADF über minus 1,5, zeigen sich im Vergleich zum bedingten ADF horizontale Verläufe, passend zu einer plötzlichen Verbreiterung des rechten Randes.
- Ausreißer verzerren SADF nach oben, auch wenn der bedingte Mittelwert noch klein ist.
- Der SADF-Algorithmus läuft quadratisch in der Stichprobenlänge.
- In der Literatur werden Strukturbruchtests oft auf Rohpreisen gerechnet, bei langen Reihen mit Blasen sind aber Logpreise vorzuziehen, weil sonst die Renditevarianz vom Preisniveau abhängt.
- In der einfachen Regression geht die Standardabweichung von Beta mit der Fensterlänge gegen 0, weil die Varianz von Beta die Restvarianz geteilt durch die Trendvarianz mal die Fensterlänge ist.
- Deshalb kann eine schwache langfristige Blase eine kleinere Standardabweichung haben als eine starke kurzfristige Blase und die Methode zu langfristigen Blasen verzerren.
- Dasselbe Grenzresultat gilt für die multivariate lineare Regression.
- Wer die jährlichen Änderungen der langfristigen Treasury-Bond-Sätze von 1928 bis 2010 als Verteilung künftiger Änderungen nutzt, unterstellt, dass keine Strukturverschiebung die historischen Daten unbrauchbar gemacht hat.
- Dieselbe Einschränkung gilt, wenn Parameter aus der Historie oder aus einer Vergleichsgruppe geschätzt werden. Eine Strukturverschiebung macht die Historie unzuverlässig, und die Vergleichsfirmen sind nicht immer wirklich vergleichbar.
- Den Wechsel zu erkennen, gelingt typischerweise erst kurz nach dem Ereignis, ihn zu charakterisieren kurz darauf. Verlusttrades im Moment der Änderung abzuschneiden bleibt schwierig, siehe Kapitel 3 und Pole et al. 1994.
- Dieselben Strukturverschiebungen treffen nicht nur Paare. Ein Faktormodell für Aktiengruppen ist ähnlich verwundbar.

## Beispiele

- Für Dollar Bars des E-mini S&P 500 mit 356.631 Beobachtungen und drei Regressoren braucht eine ADF-Schätzung 11.412.245 Gleitkommaoperationen.
- Ein einzelnes SADF-Update braucht dafür rund 2,035 TFLOPs und die volle Reihe rund 242 PFLOPs, ohne Alignment, Vorverarbeitung und Ein- und Ausgabe.
- Dafür kann ein parallelisierter HPC-Cluster nötig sein, Parallelisierungsstrategien stehen in Kapitel 20.
- Der Kehrwert jedes Preises verwandelt Blasen in Einbrüche und Einbrüche in Blasen.
- GLD gegen GDX kointegriert vom 23. Mai 2006 bis 14. Juli 2008 mit 99 Prozent Wahrscheinlichkeit und verliert die Kointegration vom 15. Juli 2008 bis 9. April 2012.
- Am 14. Juli 2008 erreichte WTI etwa 145 Dollar je Barrel, ein Allzeithoch; teures Öl verteuert die Goldförderung, senkt die Minengewinne und lässt die Minenaktien gegenüber dem Gold-Spot underperformen.
- Nimmt man den Öl-Fonds USO in das Portfolio, kointegrieren GLD, GDX und USO über 2006 bis 2012 laut Johansen mit 99 Prozent Wahrscheinlichkeit in einer Beziehung.
- Um die Finanzkrise 2008 liegt ein Regimewechsel im Verhalten von VIX und seinen Futures, und die VX-Kalenderspread-Strategie läuft vor Oktober 2008 deutlich schlechter.
- Die Beziehung von ES und VX zerfällt in die Regime 2004 bis Mai 2008 und August 2008 bis 2012, mit kürzeren Phasen, die Übergänge sein können.
- Der Crack Spread steigt um den 9. März 2007 bis zum 3. Juli 2008 dramatisch und fällt danach scharf.
- GLD und GDX verlieren die Kointegration um den 14. Juli 2008, als WTI bei etwa 145 Dollar je Barrel ein Allzeithoch markierte. Teures Öl verteuert die Goldförderung, und die Minenaktien bleiben hinter dem Goldspot zurück.
- Vom 23. Mai 2006 bis 14. Juli 2008 kointegrieren sie im Johansen-Test mit 99 Prozent, vom 15. Juli 2008 bis 9. April 2012 nicht mehr.
- Die Erklärung lässt sich prüfen: mit USO kointegriert das Triplett über 2006 bis 2012 mit 99 Prozent für genau eine Beziehung.
- Hört eine Strategie auf zu arbeiten, wird eine Ursache als Hypothese formuliert und an den Daten geprüft. Oft wird daraus eine geänderte Strategie, hier das Triplett oder ein Stopp von GLD gegen GDX ab einer Ölpreisschwelle.
- Der CAL–AMR-Spread fiel von 20 Dollar im Jahr 2000 auf 6 Dollar im Jahr 2002; die Long-Wette vom 7. September verlor 11 Dollar und schloss ohne Eingriff am 11. Oktober, mit EWMA-Eingriff am 21. September.
- Der BP–RD-Spread wanderte 2003 mehrfach, darunter um 4 Dollar im ersten Quartal, mit weiteren Verschiebungen im April, Juni und Ende Juli.
- Die erzwungene Liquidation von 4,4 Milliarden Dollar im Oktober 2003 nach massiven Rückgaben infolge der Untersuchung des New Yorker Attorney General gegen Janus wegen Market Timing verlangte nach einem Eingriff; die erwartete Marktreaktion auf die Anschläge im September 2001 verlangte eine sorgfältige, selektive Intervention.
- Im Beispiel springt das Abschnittsmittel von 4,5 auf 8,5. Bei Tagesdaten wären die zwei Jahre vor dem Bruch unbestreitbar mean-reverting, kurz nach der Erhöhung ebenfalls, nun zum höheren Mittel, und danach folgen zwei weitere Jahre Reversion zum neuen Mittel.
- FRE und SAI liefen bis zum 31. März 1998 eng zusammen. Bis zum 6. August 1998 weitete sich der Spread auf mehr als das Doppelte des jüngeren historischen Maximums.
- Am Donnerstag, dem 20. August 1998, wurde die Übernahme von SAI durch AIG bekannt gegeben. Der Schluss am Mittwoch lag bei 64 3/8 Dollar, der reine Aktientausch bewertete SAI mit 25 Prozent Aufschlag vor Börsenöffnung.

## Unterschiedliche Quellenpositionen

- Phillips, Wu und Yu (2011) halten Standard-Unit-Root- und Kointegrationstests für ungeeignet zur Blasenerkennung, weil periodisch zusammenbrechende Blasen wie ein Unit-Root- oder stationärer autoregressiver Prozess aussehen.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 267–286 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-015-p267-p286|S. 267–286]]
- Advances in Financial Machine Learning.pdf, S. 286–305 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-016-p286-p305|S. 286–305]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-013-p229-p248|S. 229–248]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 913–932 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-049-p913-p932|S. 913–932]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 932–951 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-050-p932-p951|S. 932–951]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-007-p115-p134|S. 115–134]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-009-p153-p172|S. 153–172]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 338–357 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-022-p338-p357|S. 338–357]]

## Verwandte Themen

- SADF wird im Buch erst in Kapitel 17 definiert, ebenso die weitere Behandlung von Strukturbrüchen.
