---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Verlustrisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Stop-Loss


## Kurzdefinition

- Der Stop-Loss ist die untere horizontale Barriere und eine dynamische Funktion der geschätzten Volatilität.
- Der Stop-Loss ist die negative Schwelle, bei deren Erreichen die offene Gelegenheit mit Verlust geschlossen wird.
- Der Stop-Loss ist die Bedingung, eine Position mit Verlust zu schließen.
- Der Stop-Loss dieses Kapitels ist der erste schützende Stop. Er steht immer genau an dem Preis, der das Setup ungültig macht.
- Ein Stop-Loss ist ein vorab festgelegter Preis, zu dem ein Long verkauft oder ein Short mit Verlust zurückgekauft wird.
- Sein Zweck ist eine festgelegte Verlustgrenze für den einzelnen Trade.
- Ein Stop-Loss ist idealerweise der Punkt, der anzeigt, dass die ursprüngliche Trade-Idee falsch war.

## Kernaussagen

- Nach einem Bruch durch eine Decke kann der Stop-Loss in den unteren Bereich der Preisstauzone gelegt werden.
- Der neue Boden ist der natürliche Schutz bei einem Rücktest. Ein Weg zurück durch diese Zone bräuchte Aufwand und Volumen.
- Abwärts wird die neue Decke zum Schutz gegen einen kurzen Rücksetzer, und der Stop liegt sinngemäß jenseits dieser neuen Barriere.
- Der Stop unter dem Docht eines Hammers wird vom Markt gesetzt.
- Nach der Shooting-Star-Folge liegt der Stop der Short-Position über dem Docht der ersten Shooting-Star-Kerze.
- Die sichtbaren Stauzonen aus Volume at Price helfen beim Platzieren der Stops. Risiko- und Geldmanagement geben die Regeln vor.
- Nach dem Bruch einer langen Stauzone liegt der Stop unter dem letzten Pivot-Tief, weil darunter ein tiefes natürliches Schutzpolster steht.
- Der beste Platz ist die andere Seite der Stauzone, hinter der Barriere, die der Markt selbst gebaut hat.
- Ist im aufsteigenden Dreieck die Decke zur Unterstützung geworden, ist das die natürliche Barriere für den Stop.
- Das Risiko des Trades ist niedriger, wenn mit dem dominanten Trend der langsameren Zeitebene gehandelt wird, und höher, wenn dagegen gehandelt wird.
- Jede Anlagestrategie hat Stop-Loss-Grenzen, ob der Portfolio-Manager sie selbst setzt, die Risikoabteilung sie erzwingt oder ein Margin Call sie auslöst.
- Gewinne aus Positionen zu modellieren, die an der Börse ausgestoppt worden wären, ist unrealistisch.
- Stop-Loss und Gewinnmitnahme sollen vom Risiko der Wette abhängen.
- Wird die untere Barriere zuerst berührt, ist das Label -1.
- Die Breite der unteren Barriere ist der Faktor ptSl[1] mal dem Ziel trgt.
- Ist dieser Faktor 0, gibt es keine untere Barriere.
- Soll die Seite der Wette gelernt werden, sind die horizontalen Barrieren symmetrisch oder sie entfallen, weil Stop und Gewinnziel ohne Seite nicht unterscheidbar sind.
- Ist die Seite bekannt, wie beim Meta-Labeling, lassen sich Gewinnmitnahme und Stop-Loss unterscheiden, und die horizontalen Barrieren müssen nicht symmetrisch sein.
- Die Stop-Schwelle entspricht einer horizontalen Barriere des Meta-Labeling.
- Bei Prognose null und kurzer Halbwertszeit ist der optimale Stop weit und lässt nicht realisierte Verluste bis zum Fünf- oder Siebenfachen des kleinen Gewinnziels zu.
- Bei Prognose null und kurzer Halbwertszeit ist ein kurzer Stop zusammen mit einem hohen Gewinnziel die schlechteste Regel.
- Bei Prognose 5 und Halbwertszeit 5 liegen die guten Stops zwischen 4 und 10.
- Bei Prognose 5 und Halbwertszeit 10 liegen die guten Stops zwischen 7 und 10.
- Bei Prognose 5 und Halbwertszeit 25 liegen die guten Stops zwischen 9 und 10.
- Ist ein Gewinnziel vorgegeben, wird der passende Stop aus den simulierten Pfaden bestimmt.
- Ist ein maximaler Stop vorgegeben, wird dazu das passende Gewinnziel bestimmt.
- Bei Prognose minus 5 und Halbwertszeit 5 liegt die schlechteste Region um einen Stop von 6, mit Gewinnzielen zwischen 4 und 10.
- Bei Prognose minus 5 und Halbwertszeit 5 markiert das Rechteck die schlechteste Performance.
- Die schlechteste Region bei negativer Prognose ist das gedrehte Gegenbild der besten Region bei positiver Prognose.
- Mit steigender Halbwertszeit spreizt sich das schlechteste Gebiet, und die negativen Sharpe Ratios werden flacher.
- Eine schon bestehende Position mit erwartetem Verlust braucht einen Stop, der diesen Verlust begrenzt.
- Ein rationaler Teilnehmer eröffnet keine neue Position, wenn der erwartete Ausgang ein Verlust ist.
- Auch ohne gesetzten Stop besteht eine implizite Grenze durch einen Margin Call oder durch einen nicht mehr tragbaren Buchverlust.
- Im asymmetrischen Modell liegt die Verlustauszahlung unter der Gewinnauszahlung.
- Wird die Verlustauszahlung bei gleichem Gewinnziel negativer, steigt die Trefferwahrscheinlichkeit, die für eine Ziel-Sharpe-Ratio nötig ist.
- Wird die Verlustauszahlung negativer, steigt auch die Wettfrequenz, die bei gleicher Trefferwahrscheinlichkeit für die Ziel-Sharpe-Ratio nötig ist.
- Verlustschwelle, Gewinnschwelle und Wettfrequenz setzt der Portfoliomanager, während die Trefferwahrscheinlichkeit vom Markt kommt.
- Stop-Losses gehören mit schwarzen Schwänen und Constant Proportion Portfolio Insurance zu der praktischen Erfahrung, mit der die Kelly-Formel im Risikomanagement gemildert wird.
- Der Stop-Loss ist neben dem zeitbasierten Ausstieg eine der zwei üblichen Ausstiegsarten für Momentum-Strategien.
- Er kann die Ausstiegsbedingung selbst oder eine zusätzliche Ausstiegsbedingung sein.
- Stop-Losses sind mit Momentum-Strategien voll verträglich: wechselt das Momentum die Richtung, wird die Gegenposition eröffnet, die ursprüngliche Position hat verloren, und der neue Einstieg hat als Stop-Loss gewirkt.
- Stop-Losses sind mit Mean-Reversion-Strategien nicht verträglich, weil sie deren Einstiegssignalen widersprechen; das wird in Kapitel 8 wieder aufgenommen.
- Durch einen zeitbasierten Ausstieg oder einen Stop-Loss ist der Verlust einer Momentum-Position immer begrenzt, und das Abwärtspotenzial einer Momentum-Strategie ist begrenzt.
- Das Auslösen von Stops ist eine zusätzliche Momentum-Ursache vor allem auf kurzen Horizonten und führt oft zu Breakout-Strategien.
- Viele Stop-Orders liegen auf oder nahe Unterstützung und Widerstand, einschließlich runder Zahlen nahe dem aktuellen Preis.
- Stop Hunting stützt sich auf genau diese Orders.
- Das Buch lehrt, optimale Handelsbedingungen zu erkennen, objektive Einstiegsstrategien mit dem exakten Einstiegs- und Ausstiegspreis und das Führen des Trades mit Stop-Loss-Anpassungen bis zum Ausstieg.
- Die Strategien in Kapitel 6 sollen jedes Raten beseitigen, zu welchem Preis ein Markt betreten wird und welcher Stop-Loss-Preis gelten soll.
- Kapitel 7 lehrt, alle praktischen Strategien anzuwenden: vom Erkennen der Setups hoher Wahrscheinlichkeit über die konkrete Einstiegsstrategie und die Stop-Loss-Anpassung bis zur Ausstiegsstrategie.
- Die zweite tägliche bärische Momentumumkehr, nur einen Tag nach dem Swing-Tief im März, hätte je nach Einstieg und anfänglichem Schutz-Stop zu keinem Trade oder zu einem Verlust geführt.
- Ist eine Momentumumkehr des Indikators Teil des Tradingplan-Setups, bevor ausgeführt werden darf, müssen die Stops bei einer relativ langen Lookback-Periode typischerweise weit vom Einstiegspreis entfernt liegen.
- Der Zweck aller Handelsstrategien ist, Bedingungen mit einem Ergebnis hoher Wahrscheinlichkeit und akzeptablem Kapitaleinsatz zu identifizieren.
- Das Geschäft des Tradings ist, Bedingungen mit einem Ergebnis hoher Wahrscheinlichkeit und akzeptablem Kapitaleinsatz zu identifizieren.
- Man wird nicht immer recht haben, soll es aber die meiste Zeit sein, und wenn nicht, sollen die Kosten akzeptabel sein.
- Strategien sind wichtig, um Verluste zu begrenzen, wenn Daten, Strategie und Plan nicht wie erwartet aufgehen.
- Handelsstrategien und Handelsmanagement sind genauso wichtig wie die technische Analyse, die das Setup hoher Wahrscheinlichkeit identifiziert.
- Später im Buch folgen konkrete Strategien von Einstieg bis Ausstieg, die Verluste klein halten, wenn ein Setup scheitert, und Gewinne vergrößern, wenn es aufgeht.
- Erfolgreiche Trader haben immer einen relativ engen Stop. Ein damit entstandener Verlust ist akzeptabel. Verluste zu minimieren, ist absolut entscheidend.
- Sobald die Hochwahrscheinlichkeitsbedingungen erkannt sind, bestimmen Marktposition und Einstiegsstrategie den Einstiegspreis und den anfänglichen Schutz-Stop-Loss. Das maximale Kapitalrisiko je Einheit ist vor der Ausführung bekannt.
- Ein Stop-Loss kann bei Momentum die Ausstiegsbedingung sein oder zusätzlich zum zeitbasierten Ausstieg gelten.
- Stop-Losses sind mit Momentum-Strategien vereinbar: dreht das Momentum, wird die Gegenposition eröffnet, und weil die ursprüngliche Position verloren hätte, wirkt der neue Einstieg als Stop.
- Der übliche Stop-Loss verlässt eine Position, wenn der unrealisierte Gewinn und Verlust unter eine Schwelle fällt, und erlaubt später einen neuen Einstieg, auch in derselben Richtung; der kumulierte Drawdown der Strategie ist dabei nicht der Maßstab.
- Der seltenere Gebrauch verlässt die ganze Strategie, wenn der Drawdown unter eine Schwelle fällt. Das kann nur einmal im Leben der Strategie vorkommen, deshalb ist CPPI für denselben Schutz vorzuziehen.
- Der Stop hält das Limit nur, solange der Markt während der Position offen ist: ohne Overnight-Positionen oder in Währungen und manchen Futures, deren elektronischer Markt außer an Wochenenden und Feiertagen immer offen ist.
- Gapt der Preis bei der Wiedereröffnung, kann die Ausführung weit schlechter sein als der erlaubte Verlust. Optionskäufe können das beseitigen, sind aber teuer und lohnen nur für erwartete Marktschließungen.
- Selbst bei offenem Markt ist der Stop nutzlos, wenn alle Liquiditätsanbieter zugleich die Liquidität abziehen. Am 6. Mai 2010 genügte ein Stub Quote von 0,01 Dollar, und eine Sell-Stop-Order auf Accenture wurde zu 0,01 Dollar je Aktie ausgeführt.
- Bei Mean Reversion widerspricht der Stop der Annahme, dass der Preis nach weiterem Fall zurückkehrt. Der Autor hat keine solche Strategie gebacktestet, deren APR oder Sharpe Ratio durch einen Stop-Loss stieg.
- Wechselt die Reihe dauerhaft zum Trend, verhindert der Stop katastrophale Verluste und gibt Zeit, die Strategie vor einem Verlust von 100 Prozent abzuschalten.
- Wegen Survivorship Bias senkt ein Stop die ausgewiesene Performance erfolgreich gebacktesteter Mean-Reversion-Strategien, verbessert sie aber, wenn die Preise zu trenden beginnen.
- Der Stop wird größer gewählt als der maximale Intraday-Drawdown des Backtests, damit er dort nie auslöst, ein künftiges Black-Swan-Ereignis aber am Ruin hindert.
- Bei Momentum ist ein Verlust das Signal, dass das Momentum gedreht hat; Ausstieg und vielleicht Umkehr sind logisch, und ein fortlaufend aktualisiertes Signal ist ein faktischer Stop-Loss.
- In Bullenmärkten bleibt absolutes Momentum gewöhnlich ruhend und wirkt wie eine Form von Stop-Loss.
- Anders als ein tatsächlicher Stop-Loss hat absolutes Momentum einen eingebauten Wiedereinstieg, sobald der Trend wieder positiv wird.
- Absolutes Momentum reagiert nicht auf kurze Korrekturen wie die vom Oktober 1987, die oft überverkaufte Lagen und schnelle Erholungen erzeugen.
- An den Gipfeln 1981, 1989, 2000 und 2007 stieg es nicht exakt aus, begrenzte aber den Rückschlag der aufgelaufenen Gewinne und verließ den Markt früh im jeweiligen Bärenmarkt.
- Technische Analyse im Prozess hilft, Verzerrungen zu vermeiden und objektive Gewinnmitnahme-Niveaus und Stop-Losses zu setzen, die die eigenen Chance-Risiko-Ziele treffen.
- Eine Stop-Loss-Order kann wenige Punkte unter dem aktuellen Marktpreis eingegeben werden, um das Abwärtsrisiko zu begrenzen. Wird dieser Preis erreicht, kommt die Order in die Reihe zur Ausführung.
- Manche Händler setzen gutes Risikomanagement mit einem Stop-Loss auf jeden Trade gleich: bei einem bestimmten Prozentverlust wird die Position geschlossen.
- Die Vorstellung, ein Stop-Loss bewahre das Portfolio vor katastrophalen Verlusten, ist ein verbreiteter Fehlschluss. Bei einem Katastrophenereignis springen die Kurse unstetig, und die Stop-Orders werden zu viel schlechteren Preisen gefüllt. Der Ausstieg realisiert den katastrophalen Verlust.
- Ein Stop-Loss nützt nur, wenn innerhalb der erwarteten Haltedauer ein Momentum- oder Trendregime gilt und die Preise weiter gegen die Position laufen. Gilt in dieser Haltedauer Mean Reversion, holt das Halten den Verlust wieder auf, und der frühe Ausstieg schadet.
- Welches der beiden Regime vorliegt, ist nicht leicht zu erkennen.
- Geht die Bewegung auf Nachrichten oder Fundamentaldaten zurück, etwa sinkende Unternehmensumsätze, liegt wahrscheinlich ein Momentumregime vor, und der Stop-Loss ist angebracht. Eine fundamental ausgewiesene Überbewertung führt den Kurs voraussichtlich allmählich, mindestens relativ zum Index, auf ein neues niedrigeres Gleichgewicht, und diese Bewegung bleibt unumkehrbar, solange sich die Ökonomik der Firma nicht ändert.
- Eine heftige Bewegung ohne erkennbare Nachricht ist wahrscheinlich ein kurzes Liquiditätsereignis, große Halter liquidieren aus eigenen Gründen oder Spekulanten decken Shorts, und die Rückkehr auf die vorherigen Niveaus ist wahrscheinlich. Dann schadet der Stop-Loss.
- Die passenden Ausstiege für Mean-Reversion- und Momentum-Strategien werden in Kapitel 7 genauer behandelt.
- Nach einem irrtümlichen Einstieg durch Softwarefehler, Bedienfehler oder ein Datenproblem mit schon großem Verlust ist der rationale Schritt der sofortige Ausstieg. Auf Mean Reversion zu warten, vergrößert den Verlust, wenn kein Mean-Reversion-Modell den Einstieg jetzt stützt.
- Ein Stop-Preis ist eine der vier üblichen Grundlagen von Ausstiegssignalen, neben fester Haltedauer, Zielpreis oder Gewinnobergrenze und dem jüngsten Einstiegssignal.
- Bei Momentum ist ein jüngeres Einstiegssignal gegen die offene Position fast ein Stop-Loss: die Momentumrichtung hat gedreht, und ein Drawdown ist entstanden.
- Ein willkürlicher Stop-Preis wäre ein zusätzlicher justierbarer Parameter und lädt Data-Snooping ein. Der Ausstieg über das jüngste Einstiegssignal ist aus der Begründung des Momentum-Modells gerechtfertigt.
- Ein Reversal-Modell für den Einstieg empfiehlt nie einen Stop-Loss. Nach einem Verlust hat das neue Signal dasselbe Vorzeichen.
- Es kann stattdessen einen Zielpreis oder eine Gewinnobergrenze empfehlen, wenn die Umkehr die gegenüberliegende Einstiegsschwelle erreicht.
- Bei einer Mean-Reversal-Position ist der Ausstieg über Haltedauer oder Gewinnobergrenze deutlich sinnvoller als ein Stop-Loss, weil der Stop oft den schlechtesten Zeitpunkt trifft.
- Die Ausnahme ist der Glaube, wegen jüngster Nachrichten plötzlich in ein Momentum-Regime geraten zu sein.
- Ein Stop-Loss kann zu Momentum-Strategien passen, zu Reversal-Strategien aber nicht.
- Ausstiegssignale sollen für Mean Reversion und Momentum unterschiedlich gebildet werden.
- Die zunehmende Nutzung von Stop-Loss-Orders, früher ein hilfreiches technisches Mittel des Händlers, hat ihren Wert als Schutz stark geschmälert, weil mehr Leute demselben System folgen und etwa gleichzeitig verkaufen, sodass die Gruppe einen niedrigeren Durchschnittspreis erzielt.
- Die Plausibilität des Chartlesens stammt weitgehend von der Spielmaxime, Verluste kurz zu schneiden und Gewinne laufen zu lassen. Sie verhindert gewöhnlich plötzliche große Verluste und erlaubt manchmal einen großen Gewinn, besser als das planlose Folgen von Markttipps. In dem Schluss, weitere Verfeinerung sichere dauerhafte Gewinne, steckt ein doppelter Fehlschluss.
- Die Varianz des Renditestroms bestimmt die Schwankung der Mark-to-Market-Gewinne und -Verluste, solange die Wette offen ist, und damit das Risikoprofil, an dem Stop-Loss-Regeln ansetzen.
- Mark-to-Market-Verluste zeigen ein mögliches Problem an; das Muster der Prognose-Ergebnis-Abweichungen erlaubt reichere Reaktionen als ein pauschaler Stop in Form eines einfachen Prozentverlusts.
- Der hier gemeinte Stop-Loss ist der frühe Ausstieg aus einer Wette, die nicht gemäß der Prognoseerwartung läuft, und soll Verluste kappen, ohne die Gewinne zu begrenzen.
- Wo das möglich ist, lässt sich ein Modell mit nur lehrbuchmäßigem Chancenverhältnis innerhalb vorgegebener Risikotoleranzen profitabel handeln.
- Technisch ändern solche Regeln die Nutzenfunktion, indem sie die Eigenschaften der Ergebnismenge verändern; das Prognosemodell ist nur eines von mehreren Elementen.
- Eine solche Rationierung erhöht den Durchschnittsgewinn der gesetzten Wetten und kann Trades, deren mittlerer Gewinn unter den Transaktionskosten liegt, in Gewinntrades verwandeln.
- Der Stop-Loss ist der Plan für einen verlierenden Trade.
- Der selbstbewusste Trader kann einem Stop-Loss-Niveau ins Auge sehen und weiß, dass er in Ordnung ist, wenn es ausgelöst wird.
- Verlust ist Teil des Spiels. Manche der besten Marktinformation kommt aus guten Trade-Ideen, die nicht aufgehen.
- Jeder geplante Verlust ist eine Erfahrung von Kontrolle.
- Positionsgrößengrenzen, Tradingpläne und Stop-Loss-Niveaus helfen, mit widrigen Bedingungen umzugehen. Ohne sie wird der Stress eines gegenläufigen Trades eher zu Distress.
- Der erfahrene Trader weiß, dass Verluste immer begrenzt werden können.
- Die Unwilligkeit, am vorgesehenen Stop einen Verlust zu nehmen, endet in einem viel größeren Verlust.
- Feste Stops liegen näher am Einstieg als die Kursziele und sollen ein günstiges Chance-Risiko-Profil jedes Trades sichern.
- Den Profi erkennt man daran, wie er einen Verlusttrade schließt: der Ausstieg ist automatisch und kein Anlass zur Bestürzung. Verlust ist akzeptierter Teil des Spiels.
- Gute Trader lernen aus diesen Verlusten, revidieren die Marktsicht, und ein Verlusttrade kann den nächsten Gewinner vorbereiten.
- Wer Stop-Losses strikt einhält, kann dennoch Mühe haben, Gewinne laufen zu lassen, und stoppt Gewinne vorzeitig. Das verkleinert den Belohnungsteil, sodass die Gewinner über die Zeit nicht viel größer als die Verlierer sind, manchmal kleiner.
- Wird der Stop nach einem günstigen Verlauf umsichtig auf Breakeven angehoben, trifft eine plötzliche, ungewöhnliche Adverse Excursion das Konto nicht.
- Bei kleinen Trades wurden größere Punktverluste zugelassen als bei großen, weil die Stop-Losses weniger wachsam gesetzt und gehalten wurden. Der einzelne Dollarverlust war nicht riesig, summierte sich aber über die Zeit.
- Die neue Routine schreibt das Chance-Risiko-Verhältnis jedes Trades ausdrücklich auf, bevor die Order gelegt wird, und hält dadurch das Setzen und Halten der Stops auch bei kleinen Trades bewusst.
- Ein häufiges Muster ist, Stop-Loss-Niveaus zu ignorieren, um die Verluste nicht zu realisieren.
- Fehlt die Meisterung der Angst, die über negatives Selbstgespräch läuft, wird das Einhalten der Stops inkonsequent. Ist diese Angst gemeistert, wird das Einhalten konsistenter, und die Trades laufen eher bis zu den vorgesehenen Zielen.
- Statt auszusteigen, wenn der Schmerz des Verlusts zu groß ist, ein Muster, das allzu natürlich kommt, wird ein regelbasiertes Stop-Loss-Niveau gesetzt. Die Regel wird von Gedanken begleitet, die ihre Wichtigkeit, die Verluste aus dem Nichtbefolgen und den Nutzen des Einhaltens betonen.
- Der Trader verweigert in diesem Moment, was er tun möchte, und will regelgesteuert sein.
- Eine Einstiegsregel misst zuerst das Stop-Loss-Niveau als Risiko und das Gewinnziel als Belohnung und verlangt ein Verhältnis von Belohnung zu Risiko von 2:1 oder besser.
- Zu den getrackten Regeln gehören Verlustgrenzen je Trade, je Tag und je Woche.
- Wer vor dem Stop-out-Level Geld verliert, Angst spürt und vorzeitig aussteigen will, benennt die Angst laut. Der Verlust dieser einzelnen Position ist nicht das eigentliche Thema. Man reagiert auf Verluste aus dem letzten Jahr oder auf den Verlust einer Beziehung, und die Handelsidee aufzugeben nimmt diese alten Verluste nicht weg.
- Aus Angst vor Verlust wird es unmöglich, Trades bis zum logischen Stop-Loss oder bis zum Gewinnziel zu halten. Die Sorge, einen Gewinn zu schützen oder einen Verlust zu verkleinern, lässt dem Plan vorgreifen und führt zum frühen Ausstieg.
- Das Muster ist eine Abwehr. Es soll das Unbehagen des Verlusts fernhalten, indem man vorzeitig aus dem Markt geht.
- Der Preis ist, nie voll an der Oberseite der eigenen Ideen teilzunehmen.
- Solange das Muster läuft, bleibt man nicht in Kontakt mit der Verlustangst und kann sie nicht meistern. Die Wiederholung verstärkt es.
- Die neue Endung ist, die Abwehr zu verweigern und absichtlich im Trade sitzen zu bleiben, während die Angst bleiben darf.
- Ist die Position richtig bemessen und das Chance-Risiko in der Platzierung von Stops und Zielen angemessen, wird entweder das Ziel erreicht oder am vorbestimmten Niveau ausgestoppt. Keines von beiden ist katastrophal.
- Hoffnung auf die Rückkehr zum Breakeven führt oft zur Verletzung der Stop-Loss-Regeln.
- Das maladaptive Coping hält Positionen aus Hoffnung über die Stop-Loss-Punkte hinaus und legt bei Verlusttrades nach.
- Das Schema darunter sagt, Geld zu verlieren sei nicht in Ordnung und Verlust sei gleich Versagen. Selbst normale Marktverluste werden dadurch übermäßig belastend.
- Eine Kardinalregel lautet, Trades, die sich um einen Schwellenbetrag zugunsten bewegt haben, nicht zu Verlusttrades werden zu lassen. Der Ausstieg, sobald der Gewinntrade den Breakeven durchläuft und rot wird, nimmt einen kleinen statt eines viel größeren Verlusts.
- Starre Forderungen, man müsse an Bewegungen teilnehmen oder Geld machen, führen dazu, kleine Verluste abzulehnen.
- Angst vor Geldverlust setzt die Stops zu eng. In choppiger Bewegung entstehen dadurch mehr Verluste und noch mehr Angst. Dasselbe Geldrisiko mit weiteren Stops durchbricht diesen Zyklus.
- Ein Stop nach einer unerwarteten Zinserhöhung bleibt ein Trade, den man nimmt, wenn die Idee hohe Wahrscheinlichkeit hatte und die Verluste in den geplanten Grenzen blieben.
- Ein Stop innerhalb weniger Minuten durch starken Verkauf kann als Bezahlung für Information gelesen werden, dass wichtige Niveaus in allen Indizes gebrochen sind.
- Bei anhaltendem Verkauf testet der Markt dann die Overnight-Tiefs.
- Diese Lesart führte im Beispiel dazu, den ersten Bounce zu verkaufen und den Trade bis zu den Overnight-Tiefs zu führen.
- Ein Ausstoppen am vorab gesetzten Niveau bei sehr günstigem Chance-Risiko und ein späterer Wiedereinstieg mit Gewinn ist eine positive Episode.
- Der Autor hielt eine Position weit über den ursprünglichen Stop, weil er eine Gewinnserie nicht beenden wollte.
- Aussteigen war mit dem Bruch der Serie verknüpft, und zu Ende gedacht hätte dieser eine Trade jeden Gewinn der Serie zurückgeben können.
- Wer aus Angst in einem volatilen Markt vorzeitig aussteigt, verwaltet Emotionen und nicht Kapital.
- Die Erleichterung, draußen zu sein, wiegt dann Chance und Risiko auf.
- Nach großen Verlusten kann der Ausstieg sofortige Erleichterung bringen, und spätere Angst löst denselben Ausstieg aus, auch wenn Halten finanziell besser wäre.
- Diese Verknüpfung kann die vorherige Planung überwältigen.
- Nach einem emotional zerrüttenden Verlust können auch zufällige situative Faktoren des Trades mit dem Schmerz verknüpft werden und später den Ausstiegsimpuls auslösen.
- Sind Größe und Stop so gelegt, dass die Sorge um den einzelnen Trade unnötig ist, maskiert die Sorge eine größere Angst.
- Ein Trader hielt nicht den geplanten Ausstieg, sondern wartete auf die Hochwassermarke der Buchgewinne und kürzte damit die Idee.
- Der Stop-Loss ist das Ergebnis, das die Trade-Hypothese falsifiziert, das Gegenstück zum Gewinnziel: er fasst die adverse Bewegung, die hingenommen wird, bevor der Trade verlassen und die Hypothese für falsch erklärt wird.
- Viele Trader machen den Fehler, Stops auf einen bestimmten Dollarverlust zu setzen.
- Der Stop soll auf einem Niveau liegen, das klar sagt, dass die Trade-Idee falsch ist.
- Einen Stop zu unterlaufen und nach Ermessen vor dem Niveau auszusteigen ist riskant, weil es impulsives Verhalten einlädt, sobald der Markt gegen die Position tickt.
- Erfahrene Trader haben für jeden Trade einen Plan für den Umgang mit dem Verlust; ihr Self-Coaching soll Verluste antizipieren und steuern, nicht vermeiden.
- Chris Perruna hat gelernt, Verluste zu schneiden; ohne diese Regel gäbe es die weiteren Regeln nicht, und sie gilt bei ihm auch außerhalb des Handels.
- Einen falschen Trade schnell zu erkennen soll die durchschnittliche Größe der Verlusttrades unter der der Gewinner halten.
- Ausstiege sind an das Volatilitätsniveau des Marktes anzupassen: zu frühes Verlassen lässt möglichen Gewinn liegen, zu langes Bleiben gibt ihn wieder her.
- Beim Rückblick auf die eigenen Ausstiege ist zu prüfen, worauf man hätte sehen können, um länger zu bleiben oder früher zu gehen.

## Funktionsweise

- Der Markt legt mit seinem eigenen Preisverhalten die Barriere, die eine plötzliche Richtungsänderung erst überwinden muss. Deshalb ist Ausbruchshandel verbreitet.
- Das Volumen des Bruchs entscheidet, ob dieser Schutz real ist. Ein Bruch auf niedrigem Volumen ist eine Falle und liefert keinen verlässlichen Stop-Anker.
- Die alten Zonen bleiben als Karte liegen und zeigen später, wo ein Stop an historischem Kampf, an Umkehr oder an Unterstützung orientiert werden kann.
- Bei positivem Faktor liegt der Stop auf dem Negativen von ptSl[1] mal trgt.
- Gemessen wird das an der Pfadrendite, die mit der Positionsseite multipliziert wurde.
- Der Stop-Zeitpunkt ist der früheste Index, an dem diese Pfadrendite unter der Stop-Schwelle liegt.
- Die Vorgabewerte für die Grenzen stammen aus der Tagesvolatilität von getDailyVol.
- Über Nacht oder am Wochenende können Stops auf verschiedenen Preisen an der Eröffnung gleichzeitig ausgelöst werden.
- Die Ausführung kann kaskadieren und weiter vom Open entfernte Stops ebenfalls auslösen.
- Nach einem Bruch der Unterstützung werden Verkaufs-Stops ausgelöst und treiben den Preis weiter nach unten.
- High-Frequency-Händler legen nahe der Unterstützung große Sell Orders, um diese Stops auszulösen, und decken danach die Shorts.
- Die übliche Verwendung schließt eine einzelne Position, wenn ihr unrealisiertes Ergebnis unter eine Schwelle fällt, und erlaubt später einen neuen Einstieg, auch in dieselbe Richtung; die kumulierte Strategie-P&L ist dabei nicht der Gegenstand.
- Die seltenere Verwendung schließt die ganze Strategie, wenn der Drawdown unter eine Schwelle fällt; das kann nur einmal im Leben der Strategie vorkommen und soll idealerweise nie eintreten.
- Für denselben Schutz des Maximal-Drawdowns wird deshalb CPPI vorgezogen.
- Er hält das Verlustlimit nur ein, wenn der Markt während der Position offen ist, etwa ohne Overnight-Positionen oder in Währungen und manchen Futures, die außer an Wochenenden und Feiertagen elektronisch offen sind.
- Eine objektive Ausstiegsform zieht den Stop nach einer Momentum-Umkehr am One-Bar-High oder One-Bar-Low nach.

## Voraussetzungen

- Dieses Beispiel setzt voraus, dass die Position verantwortungsvoll bemessen und der Stop-Loss vernünftig gesetzt ist. Fehlt das, können schlechtes Trading und nicht Probleme aus der Vergangenheit die Angst und den Wunsch auszusteigen ganz vernünftig auslösen.

## Anwendung im Trading

- Eine starke sichtbare Plattform hilft, das Risiko zu beurteilen. Ist sie schwach, kann der Einstieg warten.
- Eine schon bestehende Position, deren erwartetes Ergebnis ein Verlust ist, braucht einen Ausstieg, der diesen Verlust begrenzt.
- Ein rationaler Marktteilnehmer eröffnet keine Position, deren erwartetes Ergebnis ein Verlust ist.
- Weil Devisen von Sonntag 17:00 Uhr ET bis Freitag 17:00 Uhr ET nahezu durchgehend gehandelt werden, lassen sich Stop-Losses dort sinnvoll einsetzen.
- Stop-Losses mildern zusammen mit der Erfahrung aus schwarzen Schwänen und mit Constant Proportion Portfolio Insurance die Anwendung der Kelly-Formel im Risikomanagement.
- Ehlers entwickelt die Strategie ohne Stop-Loss, untersucht danach die Maximum Adverse Excursions und fügt eine Stop-Regel ein, die nur die maximalen Verluste begrenzt, ohne die Gewinntrades stark zu stören.
- Techniker schätzen Stops, weil sie signalisieren, wann ein- und wann ausgestiegen wird.
- Im Gewinnverlauf kann der Stop auf Breakeven nachgezogen werden. Die anschließende Unruhe ist darauf zu prüfen, ob der Trade vom Plan abweicht oder ob der Wunsch, einen Gewinn zu schützen, eine normale Konsolidierung zur Bedrohung macht.
- Ist das Stop-Niveau gesetzt, wird visualisiert, wie man sich im Worst Case fühlen und reagieren würde und was der nächste Schritt einschließlich eines möglichen nächsten Trades wäre.
- In der Bildarbeit wird ein Trade vorgestellt, der durch das mentale Stop-Niveau läuft, bevor der Ausstieg ausgeführt werden kann. Das ruft eine milde Form der Angst oder Frustration unerwarteten Verlusts hervor, in der die geplanten Reaktionen geprobt werden.
- Ein Szenario ist die Versuchung, aufzustocken, wenn die Position durch das Stop-Loss-Niveau läuft. Geprobt wird, diese Versuchung zu prüfen und stattdessen den Stop auszuführen.
- Die Trades, die vor dem Erreichen des Stops verlassen werden, sollen verfolgt werden, um zu sehen, ob dieses ermessensbasierte Management Geld spart oder Geld kostet.

## Regeln und Kriterien

- Ein Rücklauf über das Bracket-Extrem hinaus soll den Ausstieg auslösen.
- Den Trade aus eigenem Entschluss beenden, statt zu warten, bis Stops einen herausnehmen.
- Beginnt die anfängliche Zuversicht eines Open-Drive nachzulassen, ist das der Anlass zum Ausstieg.
- Beim Balance-Area-Bruch liegt der Ausstiegsstop ein paar Ticks jenseits des Bruchpunkts, weil die Rückkehr in die Area die Ablehnung anzeigt.
- Beim Gap-Trade liegt der Stop dort, wo eine Preisrotation die Gap vollständig durchhandelt und damit löscht.
- Fehlt die Folge, wird mit kleinem Verlust ausgestiegen, sobald der Preis zurück in die Balance-Area handelt.
- Stops werden an zuvor bekannte Referenzpunkte gelegt.
- Ausgestiegen wird, sobald Bedingungen entstehen, die der angenommenen Marktstimmung widersprechen.
- In der Konfiguration [1,1,1] gibt es neben Gewinnziel und Haltedauer eine maximale Verlusttoleranz.
- In der Konfiguration [0,1,1] endet die Position nach einer Anzahl Bars, sofern sie nicht vorher ausgestoppt wird.
- Die Konfiguration [0,1,0] hält ausschließlich bis zum Stop und gilt als ziellos.
- Die Konfigurationen [1,0,1] und [1,0,0] führen die Position ohne Rücksicht auf zwischenzeitliche nicht realisierte Verluste.
- Für Mean Reversion wird er größer gesetzt als der maximale Intraday-Drawdown des Backtests, sodass die Backtest-Performance unverändert bleibt und ein Black Swan künftig nicht in den Ruin führt.
- Bei Momentum ist er logisch, weil Verluste gedrehtes Momentum anzeigen und Ausstieg oder Umkehr nahelegen.
- Ein fortlaufend aktualisiertes Momentum-Signal ist ein De-facto-Stop-Loss; Momentum-Modelle haben deshalb nicht dasselbe Tail-Risiko.
- Nur CPPI oder ein Stop-Loss können garantieren, dass der künftige Drawdown ein vorgegebenes Maximum nicht überschreitet.
- Die Key Points nennen ihn als Schutz vor Black Swans trotz meist schlechterer Mean-Reversion-Backtests, fordern, dass er im Backtest nie auslöst, und sehen ihn bei Momentum als natürlichen Bestandteil.
- Wird das Extrem von Wave-B genommen, ist das korrektive Hoch oder Tief eher wahrscheinlich abgeschlossen, und daraus wird je nach Hoch oder Tief von Wave-B ein entschiedenes Long- oder Short-Signal.
- Der Stop dieses Signals liegt nicht jenseits des möglichen Extrems von Wave-C.
- Was der Markt tun kann, um die Bedingung des Trades aufzuheben, ist die Stelle des Stops. Wird sie erreicht, wird schnell mit akzeptablem Verlust ausgestiegen, statt einen möglicherweise ruinösen Verlust laufen zu lassen.
- Beim Trailing-One-Bar-Entry und beim Swing Entry liegt der erste Stop einen Tick jenseits des Swing-Hochs oder Swing-Tiefs vor dem Einstieg.
- Nur ein Handel jenseits dieses Extrems hebt das Setup auf. Ein näherer, willkürlicher Stop zwischen Einstieg und Extrem ist nicht zulässig.
- Das Nachziehen des Stop-Loss, wenn der Markt in die erwartete Richtung läuft, und die Ausstiegsstrategie sind nicht Gegenstand dieses Kapitels, sondern von Kapitel 7.
- Erfolgreiche Trader haben immer einen relativ engen Stop. Ein Verlust am Stop muss akzeptabel sein.
- Ein weiter Stop, nur um der Position Luft zu geben, bricht die Risikosregel.
- Der Markt soll die Position über einen nachgezogenen Stop herausnehmen, indem er gegen sie läuft. Ein vorher festgelegtes Kursziel ist nie der Ausstiegspreis, außer man kann die Daten im Urlaub nicht jede Nacht nachführen. Dann liegen Schutzstop und Take-Profit-Order gleichzeitig im Markt.
- Vor dem Einstieg stehen die Bedingungen fest, unter denen der Stop jeder Unit angepasst wird. Konkrete Handlungen folgen, wenn diese Bedingungen eintreten.
- Neue Information darf den Plan ändern. Jede Änderung muss aus denselben Faktoren folgen wie der Einstieg: Momentum, Muster, Preis und Zeit. Entscheidungen lassen sich nicht durch Regeln, Systeme oder Software ersetzen, wenn die Rendite maximiert werden soll.
- Stops werden nie nur wegen einer bestimmten Höhe des nicht realisierten Gewinns angepasst und nie um einen festen, willkürlichen Abstand vom aktuellen Preis. Es gibt immer einen logischen Grund.
- Ein zu nah nachgezogener Stop ist ein Hauptgrund, vor den Abschlussbedingungen ausgestoppt zu werden und die Trendrendite nicht zu maximieren. Solange das Momentum der höheren Zeitebene und fünf Abschnitte den Abschluss nicht anzeigen, bleibt der Stop weit genug, auch ein Welle-4-Retracement von typischerweise 38,2 bis 50 Prozent der Welle 3 auszuhalten.
- Der anfängliche Schutzstop steht vor dem Trade fest. Danach wird er nur angepasst, wenn die Marktposition einen logischen Grund liefert. Es gibt keine feste Formel.
- Die zweite Unit kann zuerst auf Breakeven bleiben, bis die Korrekturstruktur einen engeren logischen Platz ergibt, und erst danach nah an das Ein-Bar-Tief der arbeitenden Zeitebene rücken.
- Nach einer überkauften höheren Zeitebene gehört der Stop nah an den Markt, besonders wenn die niedrigere Zeitebene bärisch umkehrt. Vorher bleibt er weit genug, um die frühe Trendphase nicht zu verlieren.
- Weite Umkehrbars können den Preis deutlich bewegen, bevor ein Momentum-Signal kommt. Hochs und Tiefs entstehen manchmal außerhalb typischer Zeitfaktoren. Der Stop folgt trotzdem der Information bis zum letzten Bar.
- Der Stop der zweiten Einheit bleibt relativ weit vom Markt und wird nur nach einer Momentumumkehr der unteren Zeitebene oder einem anderen technischen Grund angepasst.
- Wer den Stop zu nah nachzieht, wird mit kleinem Gewinn ausgestoppt und verschenkt den größeren Lauf.
- Erfolgreiche Trader halten den Stop auf den meisten Trades weit und ändern ihn erst, wenn ein technischer Grund vorliegt.
- Ist der nötige Anfangsstop für einen Future zu weit, kann der passende ETF die Kapitalbindung begrenzen, statt das Setup wegen des Hebels zu verwerfen.
- Ein nachgezogener Stop, der bei Auslösung mindestens einen kleinen Gewinn lässt, sichert die zweite Einheit, auch wenn die größere Bewegung ausbleibt.
- Erfolgreiche Trader halten den Stop weit vom Markt und passen ihn nur an, wenn eine konkrete Marktaktion das rechtfertigt.
- Die künftige Struktur ist nicht im Voraus bekannt, deshalb darf sich die konkrete Stop-Führung im Lauf des Trades ändern.
- Ein Swing-Tief wird erst nach mindestens zwei Tagen Abverkauf als Strukturpunkt akzeptiert, an den der Stop gezogen werden darf.
- Struktur für Stop-Anpassungen sind Lücken, kleinere Swing-Tiefs und Ausbrüche aus Konsolidierungen.
- Steigt die Volatilität, nimmt der Markt diese Struktur oft mit und stoppt die Position aus; wer die Regel beibehält, fängt Ausreißer und macht in unruhigen Lagen kleine Gewinne oder kleine Verluste.
- Der Stop bleibt relativ weit, bis ein logischer technischer Grund vorliegt, und wird danach häufiger an die jeweils neue Struktur gelegt.
- Nahe einem möglichen Abschluss des Trends wird der Stop näher an den Markt gezogen, um einen vernünftigen Gewinn zu sichern.
- Ist das Setup erfüllt, sind Einstiegsart, Einstiegspreis und erster Schutzstop objektiv festgelegt; darüber fällt keine weitere Entscheidung.
- Bei der Momentumumkehr und beim Swing-Breakout liegt der erste Schutzstop einen Tick jenseits des Swing-Extrems, das vor dem Einstieg entstanden ist.
- Ein objektiver Ausstieg zieht den Stop einer Einheit am Ein-Bar-Tief oder Ein-Bar-Hoch nach, nach der ersten Momentumumkehr der kleineren Zeitebene gegen den Trend der größeren.
- Ein weiterer objektiver Ausstieg zieht den Stop einer Einheit nach, wenn der Markt die 100-Prozent-APP erreicht.
- Diese objektiven Ausstiege leisten gute Dienste; der Großteil der Entscheidungen liegt trotzdem in der weiteren Führung.
- Preis, Zeit und Musterlage gehören zur Führung, und der Plan darf sich ändern, wenn der Trend neue Information liefert.
- Die Kapitalbindung je Einheit ist der Abstand von Einstieg und erstem Schutzstop.
- Greift der erste Schutzstop nicht, werden im weiteren Verlauf die signifikanten Entscheidungspunkte festgehalten und die Stop-Anpassungen notiert.
- Ein mechanisches System legt Einstieg, Stop-Loss und Ausstieg vollständig objektiv fest.
- Beim Swing-Breakout liegt der initiale Schutz-Stop-Loss einen Tick unter beziehungsweise über dem Swing-Hoch oder Swing-Tief, das vor dem Einstieg entstanden ist.
- Bei der Momentum-Reversal-Strategie liegt der initiale Schutzstop nach Ausführung einen Tick unter dem Swing-Tief oder über dem Swing-Hoch vor dem Einstieg.
- Ein Handelssystem bestimmt mit vollständig objektiven Regeln auch den genauen Stop-Loss-Preis.
- Laut Ehlers sollten Stop-Loss-Techniken nur eingesetzt werden, um große Verluste zu begrenzen.
- Stop-Loss-Regeln sollten sparsam eingesetzt und nicht so eingebettet werden, dass der Stop fester Bestandteil der Strategie ist; die Hälfte des Namens ist Verlust.
- Stop-Loss-Techniken sollten nur dazu dienen, große Verluste zu begrenzen.
- Ehlers' Regel setzt den Stop als Prozentsatz des Einstiegspreises: Long wird am nächsten Open verkauft, wenn Close < (1 − PctLoss/100) · EntryPrice; Short wird am nächsten Open eingedeckt, wenn Close > (1 + PctLoss/100) · EntryPrice.
- PctLoss kann je Symbol unterschiedlich gesetzt werden; für die meisten Aktien funktionieren 2 bis 5 Prozent, bei Futures sollte der Wert wegen des Hebels etwas kleiner sein.
- Der Stop soll vor dem Trade feststehen, damit kein Bias hineinkommt.
- Einen Stop zu setzen ist selbst eine Form von Anchoring Bias. Passende Positionsgröße und historische Volatilität mildern das und machen den Stop quantifizierbar.
- Als Abstand empfiehlt der Text 2N statt 1N, damit man etwa einmal alle 43,5 Tage statt einmal alle 6,25 Tage ausgestoppt wird.
- Viele erfolgreiche diskretionäre Macro-Trader nutzen Stop-Orders, weil Menschen, anders als ein systematischer Fonds, die Disziplin brauchen, Verluste zu nehmen.
- Mit einer Einheit bei einem Maximum von drei hält ein definierter Stop-Loss den Verlust klein, weil die Größe ein Drittel des Maximums ist.
- Einen Verlusttrade nicht vorzeitig verlassen, ihn aber auch nicht so weit gegen sich laufen lassen, dass ein Trauma entsteht.
- Neben dem Stop für den einzelnen Trade braucht es einen Plan für eine Serie verlustreicher Tage: die Größe kürzen und sich auf die Trades höchster Wahrscheinlichkeit konzentrieren.
- Ausstiegsregeln setzen klare Stop-Loss-Niveaus neben klaren Gewinnzielen. Sie gehören mit Einstieg und Positionsgröße zu den ersten Regeln, die zu verinnerlichen sind.
- Regeln zu Stop-Loss-Niveaus gehören zu den Regeln, die Kontrolle einpflanzen, neben Positionsgröße, Einstieg, Draußenbleiben und Handel mit dem Trend.
- Bei bescheidener Volatilität über die letzten 20 Tage liegen die Stops näher an den Einstiegspunkten.
- Bei expandierender Volatilität über die letzten 20 Tage werden die Stops weiter gesetzt, damit die Trades mehr atmen können.
- Unveränderliche Stop-Regeln, die Volatilitätswechsel nicht berücksichtigen, erzeugen stark unterschiedliche Ergebnisse.
- Ist die Nervosität Angst vor einem höheren Risiko je Trade und nicht ein Marktproblem, reicht das Erinnern an die Stop-Niveaus und den Gesamtplan, um die Angst auszuhalten, statt den Trade zu verlassen.
- Für den aktiven Trader ist vorher geplant, wo Verluste begrenzt werden.
- Simulierte Trades im parallelen Paper Trading werden mit Stop-Losses geführt wie echte, samt Entscheidungen, aufzustocken oder zu reduzieren.
- Ein separates kleines Konto für neue Ideen arbeitet mit sehr kleinen Beträgen und denselben Stop-Entscheidungen.
- Trader fürchten oft die Folgen, beim Stop zu bleiben; ein Experiment, die Regel strikt zu befolgen, soll zeigen, dass diese Folgen beherrschbar sind.
- Im positiven Journal ist das Befolgen von Gewinnzielen und Stops eine eigene Kategorie der Ausstiegsausführung.
- Der junge Trader hatte gelernt, Verlusttrades zu schneiden, und gab diese Disziplin auf, als die Größe sprang.
- Ausgestiegen wird an den geplanten Stop-Punkten oder am bezeichneten Gewinnziel, und diese Regel wird in der Konfrontationsübung geprobt.
- Das Ziel steht zu Beginn, sodass das Gewinnpotenzial den Verlust übersteigt, den man zu nehmen bereit ist.
- Im Live-Üben wird der Plan einschließlich des Stops bei kleiner Größe durch die störenden Rücksetzer gehalten, und die Größe steigt erst nach Erfolg.
- Wer sich sorgt, ob ein bestimmter Trade aufgeht, prüft, ob Größe und Stop schon so gelegt sind, dass diese Sorge unnötig ist.

## Risiken und Grenzen

- Eine solche Strategie trägt eigenes Risiko, auch wenn die gehaltenen Instrumente eine niedrige Volatilität haben.
- Bei Mean-Reversion-Strategien ist Risikomanagement besonders wichtig und besonders schwierig, weil sich die üblichen Stop-Losses logisch nicht einsetzen lassen.
- Warum das so ist und welche Verfahren dann passen, wird in Kapitel 8 behandelt.
- Der seltene Verlust nach einer Erfolgsserie beim maximalen Leverage ist oft sehr schmerzhaft und manchmal katastrophal.
- Ist ein Markt lange geschlossen, sind Stop-Losses nutzlos, weil der Markt bei der Wiedereröffnung nach oben oder unten gappen kann.
- Der aufsummierte Verlust aufeinanderfolgender verlierender Momentum-Positionen kann trotzdem in die Insolvenz führen.
- Bei einem Gap zur Wiedereröffnung kann die Ausführung viel schlechter sein als der erlaubte Maximalverlust.
- Optionskäufe können dieses Gap-Risiko beseitigen, sind aber teuer und nur für erwartete Marktschließungen wertvoll.
- Selbst bei offenem Markt ist der Stop-Loss nutzlos, wenn alle Liquiditätsanbieter gleichzeitig die Liquidität abziehen, wie beim Flash Crash am 6. Mai 2010.
- Moderne Market Maker mussten im Stress nur ein Bid von 0,01 Dollar halten, das Stub Quote; eine Verkaufs-Stop-Order auf Accenture wurde an diesem Tag zu 0,01 Dollar je Aktie ausgeführt (Arnuk und Saluzzi, 2012).
- CPPI und Stop-Loss verhindern einen Drawdown im Overnight-Gap oder bei ausgesetztem Handel nicht.
- Bei Mean Reversion scheint der Stop-Loss der Annahme zu widersprechen, und der Autor hat keine solche Strategie gebacktestet, deren APR oder Sharpe Ratio dadurch stieg.
- Ein weiter Stop, nur um der Position Raum zu geben, und weiteres Aufstocken bei Gegenlauf enden in einem großen Verlust oder darin, dass der Broker die Position schließt, wenn das Margin-Kapital aufgebraucht ist.
- Bei Mean-Reversion-Strategien lassen sich die üblichen Stop-Losses logisch nicht einsetzen. Das Risikomanagement ist deshalb besonders wichtig und besonders schwierig; warum das so ist und welche Techniken passen, behandelt Kapitel 8.
- Der seltene Verlust fällt oft beim maximalen Hebel nach einer ungebrochenen Erfolgsserie und ist dann sehr schmerzhaft oder katastrophal, weil die hohe Stetigkeit zuvor zu Überkonfidenz geführt hat (Dever, 2011).
- Ist der Stop-Loss fest eingebaut und integraler Teil der Strategie, zerstört er nach Ehlers' Erfahrung ihre Robustheit.
- Für den Ausstieg aus Verlusttrades bei antizipierten Swing-Trades hält Ehlers einen Stop-Loss nicht für wirksam, weil er so eng gesetzt werden müsste, dass man aus Trades herausgeworfen wird, die am Ende profitabel geworden wären.
- Stops sind dem Gap Risk ausgesetzt und können das Abwärtsrisiko trotzdem begrenzen.
- Für größere Geldmanager und Hedgefonds können mentale Stops passender sein, damit Banken oder Händler nicht auf den Orders sitzen und in einer Weise handeln, die einem schadet.
- Viele Roulettespieler begrenzen den Verlust einer Sitzung und realisieren manchmal einen erheblichen Gewinn. Am Ende übersteigen die kleinen Verluste die wenigen großen, weil die mathematischen Quoten über die Zeit unerbittlich sind. Beim Aktienhändler beschweren zusätzlich die Handelskosten die Würfel gegen ihn.
- Mit wachsender Verbreitung der Chartmethoden werden die in unprofitablen Trades hingenommenen Verluste eher größer und die Gewinne eher kleiner.
- Eine Darstellung aus typischen kleinen Verlusten und gelegentlichem sehr großem Gewinn kann den großen kumulierten Verlust aus den vielen kleinen Verlusten vor dem großen Gewinn auslassen; das Spiel bleibt unsicher.
- Im wiederkehrenden Skript werden aus Frustration die Stop-Loss-Punkte ignoriert, und es folgen ernste Verluste.
- Volle Größe machte kurze, scharfe Gegentrendbewegungen unerträglich. Die Risikomanagementregeln sorgten dafür, dass die Idee keine Ausdauer hatte, und der Trader wurde zu den schlechtesten Zeiten ausgestoppt.
- Wer auf niedrige Volatilität geeicht ist und die Stops relativ nah am Einstieg setzt, wird ausgestoppt, wenn die Märkte volatiler werden, auch wenn der Trade am Ende richtig gewesen wäre. Die wahrscheinliche Folge ist Frustration und ein Bruch der Disziplin.
- Trifft die Nervosität, kann die richtige Antwort sein, ganz aus dem Markt zu gehen, weil das Risiko zu groß ist, um weiterzumachen. Das entspricht der Warnleuchte, bei der man das Fahren einstellt.
- Bei Erschöpfung wird nicht mehr kalibriert, wo Verluste zu begrenzen sind. Man fällt auf einfache Heuristiken zurück.
- Dieselben Trader, die Kontakt aus Verlegenheit über Verluste meiden, vernachlässigen, Verluste zu begrenzen.

## Beispiele

- Im SLV lag ein Stop unter dem Docht des Hammers.
- Im AUD/USD auf 15 Minuten lag der Short-Stop über dem Docht der ersten Shooting Star.
- Bei Procter & Gamble lieferten die Volumenunterschiede der beiden Stauzonen einen Anhalt für die Stop-Orders.
- Im GBP/USD auf 15 Minuten saß der Stop unter dem letzten Pivot-Tief der etwa 70 Kerzen langen Stauung.
- Auf der Stunde lag der Schutz über dem Markt, nachdem der alte Boden zur Decke geworden war.
- Im Beispiel beträgt die Verlustschwelle minus 0,01 und das Gewinnziel 0,005.
- Bei Verlustauszahlung minus 0,01 und Gewinnauszahlung 0,005 zehrt ein Rückgang der Trefferwahrscheinlichkeit von 0,7 auf 0,67 den erwarteten Gewinn auf, weil die Schwelle für eine Sharpe Ratio von null bei zwei Dritteln liegt.
- Im 60-Minuten-Long lag der Sell-Stop bei 1406,50, ein Tick unter dem Swing-Tief, bei 24,75 Punkten Abstand zum Einstieg bei 1431,25, ein Tick über dem Ein-Bar-Hoch.
- Im Trailing-Short lag der Buy-Stop einen Tick über dem Hoch von Bar 3. Im IBM-Tages-Short einen Tick über dem Swing-Hoch vor dem Einstieg, und der Trade endete mit kleinem Verlust.
- Im EUR/GBP lag der Buy-Stop einen Pip über dem korrektiven Hoch. Im EUR/USD-Long einen Tick unter dem Swing-Tief vor der bullischen Umkehr.
- Beim Swing Entry im ES lag der Schutz-Sell-Stop bei 1411,25, sobald der Buy-Stop bei 1449,50 ausgeführt wurde.
- Im 5-Minuten-Short lag der Buy-Stop einen Tick über dem Swing-Hoch bei 1362,75.
- Im ES-Beispiel liegt der anfängliche Schutz-Sell-Stop bei 1435,25, einen Tick unter dem Tief, der Einstieg bei 1441,75.
- Im Google-Beispiel liegt der anfängliche Schutz-Sell-Stop einen Tick unter dem kleineren Swing-Tief bei 505,79.
- XAU-Long am 20. August auf dem TR-1BH bei 132,34, einen Tag nach der bullischen Tagesumkehr. Anfänglicher Schutz-Sell-Stop 120,40, einen Tick unter dem Tief vom 16. August, Kapitalrisiko 11,94. Der Ein-Bar-Hoch am 17. August lag bei 132,33, das Swing-Tief bei 120,41, fast 12 Punkte.
- Nachdem das kleinere Swing-Hoch vom 24. August genommen war, wurde der Stop beider XAU-Positionen auf 132,59 gesetzt, einen Tick unter dem kleineren Swing-Tief der bullischen Momentum-Umkehr. Das war nicht eigens im Plan vorgesehen.
- Ein Bruch des Tiefs vom 28. August hätte jedes logische bullische Muster entwertet. Wäre der neue Stop sofort getroffen worden, wäre wenigstens ein kleiner Gewinn entstanden.
- Am 4. September, nach dem 61,8-Prozent-Retracement und vor der zweiten bärischen Tagesumkehr, wird nur der Stop der kurzfristigen XAU-Unit am Ein-Bar-Tief nachgezogen.
- Am 9. September nimmt das XAU dieses nachgezogene Ein-Bar-Tief und stoppt die kurzfristige Unit bei 150,36 aus.
- Der Stop der zweiten XAU-Unit wird auf einen Schluss bei oder unter 139,42 gesetzt, das mögliche Schluss-Hoch von Welle 1 oder A.
- Nach dem weiten Aufwärtstag am 18. September wird dieser Stop auf das Tief vom 5. September gelegt, ein Stück unter dem 61,8-Prozent-Retracement des Hochs vom 18. September und am Tief eines engen Tages vor einem weiteren weiten Aufwärtstag.
- Am 9. Oktober wird der Stop auf 163,48 gesetzt, einen Tick unter dem möglichen Tief der Welle 4.
- Handelt das XAU 179,15 oder macht das Tagesmomentum eine bärische Umkehr, liegt der Stop einen Tick unter dem täglichen Ein-Bar-Tief.
- Die zweite XAU-Unit wurde drei Tage nach Erreichen des Preisziels ausgestoppt, mit 46,11 Punkten Gewinn, 178,45 minus 132,34.
- S&P am 27. November: Einstieg 1431,25, Stop 1406,50, in der Ausführung 24,75 Punkte Kapitalrisiko je Kontrakt. Die Rückschau nennt dasselbe anfängliche Risiko mit 24,25 Punkten.
- Ist dieses Kapitalrisiko je Future-Kontrakt für den Tradingplan zu groß, wird der Trade im SPY-ETF ausgeführt.
- Der Stop der kurzfristigen S&P-Unit geht ans Ein-Bar-Tief, wenn 1462 erreicht ist oder die zweite bärische 60-Minuten-Umkehr vorliegt. Ausstieg am ersten Bar des 29. November bei 1466,25.
- Der Stop der langfristigen S&P-Unit wird auf 1462,75 gesetzt, einen Tick unter dem Tief der Welle B.
- Er geht danach auf das Ein-Bar-Tief, wenn 1510,25 gehandelt wird oder das 60-Minuten-Momentum bärisch umkehrt. Ausgestoppt wurde bei 1507,00.
- 15-Minuten-S&P: Stop 1411,25, einen Tick unter dem Swing-Tief, Einstieg 1422,50, Kapitalrisiko 11,25 Punkte, gegen 24,25 Punkte auf 60 Minuten. Danach Breakeven auf der zweiten Unit, bis zwei ABC-Abschnitte fertig sind, dann das mögliche Tief der Welle B, dann das 60-Minuten-Ein-Bar-Tief bei überkauftem 60-Minuten-Momentum und erreichter Welle-C-Zone.
- OIH: Einstieg am 23. Februar bei 136,93, einen Tick über dem Trailing-One-Bar-High, Stop 132,00, einen Tick unter dem möglichen Welle-C-Tief vom 20. Februar, Risiko 4,93. Am 5. März ausgestoppt, der Stop wurde nicht angepasst. Verlust beider Units 4,93.
- EUR/USD erster Long 1,3479, Stop ausgelöst bei 1,3458, Verlust 21 Pips. Zweiter Long 1,3469, Stop 1,3451, Risiko 18 Pips.
- Nachdem am 22. August über das Hoch von Welle 1 oder A gehandelt wurde, wandert der Stop beider Units auf 1,3465, einen Tick unter dem kleineren Swing-Tief.
- Kurzfristige EUR/USD-Unit: bei 1,3636 das 60-Minuten-Ein-Bar-Tief, und zusätzlich einen Tick unter das Tief vor jeder bullischen 60-Minuten-Umkehr. Am letzten Bar des betreffenden Charts 1,3544. Ausstieg 1,3625, einen Tick unter dem nachgezogenen Ein-Bar-Tief, Gewinn 156 Pips.
- Langfristige Unit: weit vom Markt, bis das Tagesmomentum wieder bullisch umkehrt, dann 1,3549. Bis zur überkauften Wochenlage unter das Swing-Tief vor jeder folgenden bullischen Tagesumkehr. Danach unter das Swing-Tief nach der nächsten bullischen Tagesumkehr, und nach der nächsten bärischen Tagesumkehr einen Tick unter dem täglichen Ein-Bar-Tief.
- Am 5. Oktober Stop auf 1,4030, das Tief vor der bullischen Tagesumkehr. Am 9. Oktober ausgestoppt bei 1,4030, als unter 1,4031 gehandelt wurde. Gewinn 561 Pips bei Einstieg 1,3469. In der frühen Trendphase lag der Stop relativ weit weg. Das Tagesmomentum hatte vor dem Ausstopp weder die überkaufte Zone erreicht noch bärisch umgekehrt.
- Im EUR/USD lag der Long bei 1,4341 am 21. Dezember um 2 Uhr MEZ, mit 35 Pips Stop bei 1,4306; der Stop der zweiten Einheit wurde jeweils ein Tick unter das Tief vor jeder bullischen Umkehr des 34er 60-Minuten-DTosc gesetzt.
- Die erste Einheit wurde mit dem nachgezogenen 60-Minuten-Ein-Bar-Tief geführt, sobald das 50-Prozent-Retracement erreicht war, und ging bei 1,4387 heraus.
- Beim GBP lag der erste Kaufstop ein Tick über dem Hoch vom 24. September bei 2,0322, der Short bei 2,0254; später lag der Stop ein Pip über dem kleineren Swing-Hoch bei 2,0230.
- Beim Yen lag der Einstiegsstop ein Pip unter dem nachgezogenen 60-Minuten-Ein-Bar-Tief, zwei Einheiten bei 115,33; nach der nächsten bärischen 60-Minuten-Umkehr wurde der Stop auf das Swing-Hoch 115,16 gesetzt, die zweite Einheit ging mit 26 Pips heraus.
- Beim ES lag der Einstieg bei 1311,25 und der erste Verkaufsstop bei 1269, ein Tick unter dem kleineren Swing-Tief; empfohlen wurde ersatzweise der SPY-ETF.
- Am Tag nach dem ES-Einstieg sollte der Stop 10 Punkte unter das jüngste Hoch gezogen werden, sodass ein Ausstoppen mindestens einen kleinen Gewinn lässt.
- Der ES-Stop der zweiten Einheit wurde am Morgen des 25. Januar auf 1356,25 gesetzt, ein Tick unter ein kleineres Swing-Tief, und später mit 45 Punkten Gewinn ausgelöst.
- Sojabohnen: erster Stop 743'75, dann Break-even nach dem Tief bei 765, dann auf das Tief vom 30. Mai bei 823, später auf das Tief vom 29. Juni bei 875.
- Vom 18. bis 22. Juni liefen die Bohnen 68 Cent gegen die Position, der Stop blieb bei 823 und wurde knapp nicht erreicht; die Lücke vom 29. Juni nahm den Druck.
- Der ES-Short-Stop lag bei 1294,50; der Ausstiegs-Kaufstop ein Tick über dem Ein-Bar-Hoch bei 1281,75 griff auf der nächsten Bar.
- Im USD/CAD lag der erste Stop bei 1,0328; an der 100-Prozent-APP wurde eine Einheit mit einem Stop 10 Pips über dem Markt geführt und die zweite auf Break-even gesetzt.
- Nachdem das Welle-3-Tief vom 24. Januar genommen war, lag der Stop wenige Pips über dem Welle-4-Hoch vom 28. Januar; am möglichen Welle-5-von-5-Tief wenige Pips über 0,9972, Ausstieg bei 0,9980.
- Ein zuverlässiges Setup sagt eine höhere Aktie. Sie läuft zunächst in die Richtung und dreht dann unter den Einstieg, auf signifikantem Volumen. Der Verlust wird genommen. Danach wird geprüft, ob Sektor oder Gesamtmarkt verkaufen, ob Nachricht kam, ob das Setup in einem verpassten größeren Abwärtstrend lag, oder ob zu spät der Stärke hinterhergekauft wurde.
- Beharrlichkeit nach Stops: eine starke Idee wurde ausgestoppt, auf einem frischen Signal neu eingegangen, wieder ausgestoppt, ein drittes Mal eingegangen, und dann lief ein Trend zu einem sehr großen Gewinner. Die Resilienz kam aus der Fähigkeit, den Zweck durch Ermüdung und Entmutigung zu halten, nicht daraus, den Stop zu ignorieren.
- Im Beispiel liegt der Stop bei 48 Dollar, ein Punkt unter dem Kauf bei 49 Dollar, weil frühere Verkäufe das Tief des Vortags von 47,50 Dollar nicht genommen haben; das Ziel liegt bei 51 Dollar.
- Steenbarger steigt aus einem Long in den ES-Futures vor dem Stop aus, wenn der Russell 2000, ER2, einbricht oder ein paar Schlüsselsektoren neue Tiefs machen, weil die Chancen gering sind, dass höher getrendet wird.
- Der vorzeitige Ausstieg spart in diesem Fall Geld und öffnet den nächsten Trade.

## Unterschiedliche Quellenpositionen

- Praktisch keine Veröffentlichung berücksichtigt den Stop-Loss, wenn sie Beobachtungen labelt, und das kennzeichnet für den Autor den Zustand der Anlage-Literatur.
- Die pauschale Aussage, der Stop-Loss senke immer die Performance von Mean-Reversion-Strategien, ist durch Survivorship Bias verzerrt.
- Er senkt sie, solange Mean Reversion bleibt, und verbessert sie, wenn ein Regimewechsel zum Trend einsetzt.
- Manche Anleger legen Stop-Loss-Orders, die gewöhnlich knapp unter ihren Einstandskosten liegen.
- Steigen die Kurse, werden diese Orders nicht ausgeführt; fallen die Kurse ein Stück, in der Annahme eines danach steileren Falls, werden sie ausgeführt.
- Die Strategie scheint das Abwärtsrisiko zu begrenzen, ist nach Klarman aber verrückt.
- Wer sie nutzt, stockt bei Rückgängen nicht auf, sondern handelt so, als kenne der Markt die Vorzüge der Anlage besser als er selbst.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 181–200 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-014-p181-p200|S. 181–200]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 269–288 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-017-p269-p288|S. 269–288]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 288–296 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-018-p288-p296|S. 288–296]]
- A Complete Guide to Volume Price Analysis.pdf, S. 96–115 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-006-p096-p115|S. 96–115]]
- A Complete Guide to Volume Price Analysis.pdf, S. 115–134 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-007-p115-p134|S. 115–134]]
- A Complete Guide to Volume Price Analysis.pdf, S. 134–153 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-008-p134-p153|S. 134–153]]
- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 17–22 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-002-p017-p022|S. 17–22]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 63–82 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-006-p063-p082|S. 63–82]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 172–176 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-013-p172-p176|S. 172–176]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 177–196 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-014-p177-p196|S. 177–196]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 196–214 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-015-p196-p214|S. 196–214]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 215–234 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-016-p215-p234|S. 215–234]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 234–250 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-017-p234-p250|S. 234–250]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 251–270 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-018-p251-p270|S. 251–270]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 270–289 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-019-p270-p289|S. 270–289]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 235–239 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-017-p235-p239|S. 235–239]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 58–77 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-004-p058-p077|S. 58–77]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 229–248 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-013-p229-p248|S. 229–248]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 175–178 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-012-p175-p178|S. 175–178]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 742–761 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-040-p742-p761|S. 742–761]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 42–52 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-004-p042-p052|S. 42–52]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 53–72 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-005-p053-p072|S. 53–72]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 72–86 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-006-p072-p086|S. 72–86]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 87–106 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-007-p087-p106|S. 87–106]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 106–118 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-008-p106-p118|S. 106–118]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 119–138 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-009-p119-p138|S. 119–138]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 138–150 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-010-p138-p150|S. 138–150]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 151–170 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-011-p151-p170|S. 151–170]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 170–182 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-012-p170-p182|S. 170–182]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 183–202 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-013-p183-p202|S. 183–202]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 202–214 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-014-p202-p214|S. 202–214]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 215–234 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-015-p215-p234|S. 215–234]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The New Trading For a Living.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-005-p077-p096|S. 77–96]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-007-p115-p134|S. 115–134]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- The New Trading For a Living.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-009-p153-p172|S. 153–172]]
- The New Trading For a Living.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-010-p172-p191|S. 172–191]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-015-p267-p286|S. 267–286]]
- The New Trading For a Living.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-016-p286-p305|S. 286–305]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- The New Trading For a Living.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-018-p324-p343|S. 324–343]]
- The New Trading For a Living.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-019-p343-p362|S. 343–362]]

## Verwandte Themen
