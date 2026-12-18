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

# Out-of-Sample-Test


## Kurzdefinition

- Ein Backtest bewertet out-of-sample die Leistung einer Anlagestrategie anhand vergangener Beobachtungen.
- In-sample sind die Gelegenheiten von 1 bis I, und out of sample sind die späteren Gelegenheiten von I plus 1 bis J.
- Der Out-of-Sample-Test prüft, ob das Portfolio mit minimaler Varianz in der Stichprobe auch außer Stichprobe die geringste Varianz hat.
- Out-of-Sample-Daten sind Daten, die nicht für das Backtesten der Regel verwendet wurden.
- Out-of-Sample-Testen heißt, die Strategie auf dasselbe Symbol über einen anderen Zeitraum oder auf mehrere andere Symbole anzuwenden, ohne die Parameter zu ändern.
- Out-of-Sample ist ein vollständig neuer Datensatz, der sich von dem unterscheidet, auf dem eine Strategie optimiert oder ein Modell gebaut wird.
- In-Sample sind die Daten, die benutzt wurden, um ein Modell oder eine Strategie zu bauen.

## Kernaussagen

- Ein in der Stichprobe optimales Verfahren kann außerhalb der Stichprobe schlecht abschneiden.
- Für Anlageerfolg gibt es keinen mathematischen Beweis.
- Die Forschung soll sich auf experimentelle Methoden stützen.
- Die Branche bezahlt nur für Out-of-Sample-Renditen.
- Erfolg tritt erst ein, nachdem für die Anleger substanzielles Vermögen entstanden ist.
- Mittel sind den Strategien mit einem robusten Verfahren zuzuweisen, das außerhalb der Stichprobe gut funktioniert.
- Robuste Allokation darf In-Sample-Signale nicht auf Kosten der Out-of-Sample-Performance überanpassen.
- Die Machine-Learning-Asset-Allokation umfasst als eigenen Abschnitt Out-of-Sample-Monte-Carlo-Simulationen.
- Gesucht ist ein echtes Out-of-Sample-Verfahren, das das Modell an den Beobachtungen bewertet, die am wenigsten mit den zum Training verwendeten Beobachtungen korreliert oder redundant sind.
- Beim Walk-Forward ist Geschichte eine Filtration, und nachlaufende Daten garantieren ein Out-of-Sample-Testset ohne Leakage, sofern das Purging korrekt umgesetzt ist.
- Das Ziel der Backtest-Cross-Validation ist, künftige Leistung aus einer Reihe von Out-of-Sample-Szenarien zu erschließen, nicht eine historisch genaue Performance abzuleiten.
- Für jeden Zeitraum wird die Leistung eines Klassifikators simuliert, der alles außer diesem Zeitraum kannte.
- Jede Beobachtung gehört bei dieser Cross-Validation zu genau einem Testset, es gibt kein Aufwärm-Subset, und die Out-of-Sample-Simulation wird so lang wie möglich.
- Das CV-Ergebnis simuliert nicht, wie die Strategie in der Vergangenheit gelaufen wäre, sondern wie sie künftig unter verschiedenen Stressszenarien abschneiden kann.
- Eine in-sample optimale Handelsregel ist überangepasst, wenn ihre erwartete Out-of-Sample-Sharpe-Ratio unter dem Median der alternativen Regeln liegt.
- Der Backtest verdient dann am Rauschen der Stichprobe, und die Regel ist für die späteren Gelegenheiten ungeeignet.
- Serielle Abhängigkeit der Gewinnänderungen dreht das Overfitting in eine negative Out-of-Sample-Performance.
- Synthetische Testmengen bleiben für die Regel ungesehen und binden sie weniger an eine bestimmte Stichprobe.
- Das Minimum-Varianz-Portfolio in der Stichprobe ist nicht notwendig das mit minimaler Varianz außer Stichprobe.
- Im Zahlenbeispiel hat CLA in der Stichprobe die geringere Standardabweichung, 0,4486 gegen 0,4640, außer Stichprobe aber die höchste Varianz.
- CLA erzeugt das Minimum-Varianz-Portfolio in der Stichprobe, weil das seine Zielfunktion ist.
- Monte-Carlo-Experimente zeigen für Hierarchical Risk Parity eine geringere Varianz außer Stichprobe als für CLA und für das Inverse-Varianz-Portfolio.
- Die Varianzen außer Stichprobe betragen 0,1157 für CLA, 0,0928 für das Inverse-Varianz-Portfolio und 0,0671 für Hierarchical Risk Parity.
- Damit verbessert Hierarchical Risk Parity die Sharpe-Ratio einer CLA-Strategie außer Stichprobe um etwa 31,3 Prozent, weil die mittleren Renditen im Wesentlichen 0 sind.
- Naive gleichgewichtete Portfolios haben nach De Miguel und Koautoren (2009) Mean-Variance- und risikobasierte Optimierung außer Stichprobe geschlagen.
- Gespeichert wird je Iteration die kumulierte Rendite außer Stichprobe am Pfadende minus eins.
- Berichtet werden Standardabweichung, Varianz und die Varianz im Verhältnis zu Hierarchical Risk Parity.
- Der Backtest einer veröffentlichten Strategie erlaubt einen echten Out-of-Sample-Test in der Zeit nach der Veröffentlichung. Fällt er schwach aus, besteht die Sorge, dass die Strategie nur auf einem begrenzten Datensatz funktioniert hat. Dieser Punkt ist wichtiger, als viele annehmen.
- Viele Autoren schreiben, die Backtest-Ergebnisse seien mit Out-of-Sample-Daten verifiziert. Waren diese Ergebnisse schwach, konnten sie Parameter ändern oder das Modell so nachziehen, dass es auf den sogenannten Out-of-Sample-Daten gut aussieht. Echter Out-of-Sample-Test beginnt erst, wenn die Strategie veröffentlicht und festgeschrieben ist.
- Data-Snooping wird erkannt, indem das Modell auf Out-of-Sample-Daten getestet und bei Misserfolg verworfen wird. Nachjustieren, bis beide Teile gut aussehen, verwandelt die Out-of-Sample-Daten in In-Sample-Daten.
- Wer ein Modell wegen eines festen Out-of-Sample-Satzes nicht verwerfen will, weil die schwache Leistung Pech sein kann, oder wer einen kleinen Datensatz fast vollständig zum Justieren braucht, soll Cross-Validation erwägen.
- Der abschließende echte Out-of-Sample-Test ist ein Walk-Forward-Test. Er kann als Paper Trading laufen, besser aber mit echtem Geld bei minimalem Hebel.
- Die meisten Trader wären zufrieden, wenn der Live-Handel eine Sharpe Ratio besser als die Hälfte des Backtest-Wertes erzeugt.
- Out-of-Sample-Tests, Cross-Validation und hohe Sharpe Ratios sind gute Praktiken, um Data-Snooping-Bias zu mindern. Maßgeblicher ist der Walk-Forward-Test.
- Dass eine Momentum-Strategie vor 2008 gut abschnitt, bedeutet nicht, dass sie danach gut abschneidet, selbst wenn der Backtest ohne erkennbare Fallstricke ist.
- Weil das Backtest-Ergebnis vom konkreten Parametersatz abhängt, ist eine Reihe, die den Stationaritätstest besteht oder eine kurze Halbwertszeit hat, die sicherere Grundlage dafür, dass sich überhaupt eine profitable Strategie finden lässt.
- Schoenberg und Corwin zeigen, dass Scaling-in in der Stichprobe nie optimal ist, außer Stichprobe aber besser abschneiden kann als die All-in-Methode.
- entryZscore, der Lookback und die Zahl N der Bänder sind freie Parameter, die auf einem Trainingsset optimiert werden; der Lookback kann stattdessen gleich der Halbwertszeit gesetzt werden.
- Das optimale δ des Kalman-Filters wird aus Trainingsdaten bestimmt, analog zum optimalen Lookback einer gleitenden Regression.
- Aktienpaare kointegrieren selten out of sample: in einem gewählten Zeitraum ist Kointegration leicht zu finden und in der folgenden Out-of-Sample-Periode leicht wieder zu verlieren.
- Das Gesetz der großen Zahlen hilft einem Portfolio vieler Paare nur, wenn die erwartete Rendite eines einzelnen Paars in der Out-of-Sample-Periode positiv ist; der Autor hat das bei Aktienpaaren nicht gefunden.
- ETF-Paare, die einmal kointegrieren, fallen in Out-of-Sample-Daten seltener auseinander als Aktienpaare, weil sich die Ökonomie eines Korbs langsamer ändert als die einer einzelnen Firma.
- Wegen weniger Trades und langer Haltedauern droht in diesen Momentum-Ergebnissen Data Snooping, und der eigentliche Test ist echtes Out-of-Sample-Testing.
- Eine Hypothese lässt sich prüfen, weil sie Vorhersagen über Beobachtungen macht, deren Ergebnisse noch nicht bekannt sind; das müssen keine künftigen Ereignisse sein.
- In historischen Wissenschaften beziehen sich solche Vorhersagen auf Ereignisse, die bereits stattgefunden haben, deren Ergebnisse aber noch nicht beobachtet wurden.
- Beobachtungen mit bereits bekanntem Ergebnis können diese Prüfung nicht leisten, weil sich im Nachhinein immer eine passende Erklärung formen lässt.
- In der Finanzwissenschaft erzeugt der Backtest der TA-Regel die Beobachtungen, mit denen die aus der Effizienzmarkthypothese abgeleitete Vorhersage verglichen wird.
- Eine Hypothese wird geprüft, indem ihre Vorhersagen mit neuen Beobachtungen verglichen werden, deren Ergebnisse noch nicht bekannt sind.
- Eine Hypothese, die nur vergangene Beobachtungen erklären kann und keine Vorhersagen über neue Beobachtungen macht, ist nicht wissenschaftlich.
- Elliott-Wave-Theorie, Gann-Linien, klassische Chartmuster und andere Deutungsverfahren erklären vergangenes Marktverhalten je nach eigenem Paradigma und sind damit empirisch gleichwertig; welche besser sind, entscheidet nur die Vorhersage von Beobachtungen mit noch unbekanntem Ergebnis.
- Verfahren ohne prüfbare Vorhersagen über neue Beobachtungen scheiden als wissenschaftlich bedeutungslos aus, Verfahren mit Vorhersagen, die künftigen Beobachtungen widersprechen, als falsifiziert.
- Fehlerhafte objektive technische Analyse zeigt sich als Verschlechterung außer Stichprobe: Die Regel läuft in der Backtest-Stichprobe gut und auf den nicht verwendeten Daten schlechter.
- Out-of-Sample-Daten sind die im Data Mining oder Backtest nicht verwendeten Daten; In-Sample-Daten sind die dafür verwendeten.
- Die vollständigere Erklärung nennt zwei Ursachen: Zufall ist ein großer Teil der beobachteten Leistung, und die beste Regel wird erst gewählt, nachdem alle Backtests vorliegen; zusammen überzeichnet das ihre erwartete künftige Leistung.
- Die künftige Leistung der besten Regel ist deshalb wahrscheinlich schlechter als das Niveau, dessentwegen sie ausgewählt wurde.
- Der Rückgang außer Stichprobe ist am ehesten der Fall von einer unrealistisch hohen Erwartung und kein echter Rückgang der Vorhersagekraft.
- Die In-Sample-Leistung mischt ein Niveau an Vorhersagekraft, möglicherweise null, mit einem großen Glücksanteil; das Glück wiederholt sich nicht, und die Leistung setzt sich nahe der innewohnenden Vorhersagekraft.
- Bloße Zufallsvariation ist die am wenigsten plausible Erklärung: Die Leistung außer Stichprobe wäre dann etwa ebenso oft besser wie schlechter, erfahrene Backtests zeigen sie aber weit öfter schlechter.
- Finanzmärkte als nichtstationär anzunehmen ist vernünftig; nicht vernünftig ist, jedes Scheitern außer Stichprobe darauf zurückzuführen, dass sich die Marktdynamik geändert hat.
- Der Markt müsste sein Verhalten jedes Mal ändern, wenn eine Regel das Labor verlässt, und zwar so oft, wie Regeln außer Stichprobe scheitern.
- Auch die Annahme, zu viele Händler hätten die Regel übernommen und das Muster zerstört, ist unplausibel, weil sich fast unendlich viele Regeln formulieren lassen.
- Selbst bei Futuresfonds mit ähnlichen objektiven Trendfolgeregeln scheint die schwächere Leistung an Volatilitätsänderungen zu liegen, die nicht an der Nutzung der technischen Systeme hängen.
- Eine nähere, aber unvollständige Erklärung trennt ein systematisches Marktmerkmal, das sich außer Stichprobe fortsetzt, von einmaligem Glück durch nicht wiederkehrendes Rauschen; der Zufall ist nur eine der beiden Ursachen.
- Unter Erklärungen, die gleich gut passen, ist die über den Data-Mining-Bias vorzuziehen, weil sie keine geänderte Marktdynamik annimmt; das ist Occams Rasiermesser.
- Die Leistung der besten Regel verschlechtert sich außer Stichprobe nicht wirklich; es sieht nur so aus, weil die Leistung das Niveau der wahren Vorhersagekraft ohne das Glück annimmt, das die anderen Regeln schlug.
- Die In-Sample-Leistung verband ein Niveau an Vorhersagekraft, möglicherweise null, mit einem großen Glücksanteil; dieses Glück liegt danach woanders.
- Die erwartete Leistung außer Stichprobe der leistungsstärksten durch Data Mining gefundenen Regel liegt unter der beobachteten In-Sample-Leistung, mit der sie die übrigen Regeln schlug.
- Jensen und Cohen halten fest, dass die beobachtete Leistung des besten Kandidaten die erwartete künftige Leistung überschätzt, wenn Zufall einen wesentlichen Teil der beobachteten Leistung ausmacht.
- In solchen Problemen wird die künftige Leistung des gewählten Kandidaten aller Wahrscheinlichkeit nach schlechter sein als die Leistung, mit der er den Vergleich gewann.
- Der Data Miner sieht die vollen Folgen erst, wenn die Zukunft vergangen ist.
- Bei zwölf Regeln mit erwarteter Rendite null würde die bei plus 60 Prozent beobachtete Regel gewählt, und ihre künftige Leistung enttäuscht mit hoher Wahrscheinlichkeit; bei dreißig Regeln gilt dasselbe für eine beobachtete Leistung von 100 Prozent.
- Die Performance einer durch Data Mining gefundenen Regel in Out-of-Sample-Daten liefert eine unverzerrte Schätzung ihrer künftigen Performance.
- Wegen der Stichprobenstreuung kann die Regel in der Zukunft anders abschneiden als im Out-of-Sample-Test, es gibt aber keinen Grund anzunehmen, sie werde schlechter sein.
- Weil die Out-of-Sample-Performance unverzerrt ist, ist es sinnvoll, Daten für diesen Test zurückzuhalten.
- Das einfachste Schema bildet zwei Teilmengen: der frühe Teil der Historie dient dem Data Mining, der spätere dem Out-of-Sample-Test.
- Ein feineres Schema zerlegt die Historie schachbrettartig, sodass In-Sample- und Out-of-Sample-Daten aus allen Teilen der Historie stammen.
- Um der Möglichkeit von Data Mining zu begegnen, verwendete Michael Cooper eine Walk-forward-out-of-sample-Simulation, um Portfolios aus Long- und Short-Positionen über den Zeitraum 1978 bis 1993 zu bilden.
- Die aus 300 Aktien großer Kapitalisierung gebildeten Long-Short-Portfolios erzielten eine annualisierte Rendite von 44,95 Prozent gegen eine Buy-and-hold-Benchmarkrendite von 17,91 Prozent.
- Das außerhalb der Stichprobe geprüfte Muster sind Aktien, die über die vorangegangenen zwei Wochen bei fallendem Volumen scharf gefallen sind und über die folgende Woche eine systematische Neigung zum Steigen zeigen.
- Die Leistung der Regel optimaler Komplexität im Testset ist positiv verzerrt, weil das Testset wiederholt aufgesucht wurde, um diese Komplexität zu bestimmen.
- Das Validierungsset bleibt unberührt, weil es weder bei der Suche nach optimalen Parameterwerten noch bei der Suche nach der optimalen Komplexität verwendet wurde.
- Die unverzerrte Schätzung der künftig erwarteten Leistung der Regel optimaler Komplexität kommt aus dem Validierungsset.
- Schneidet eine komplexere Regel im Testset besser ab, ist anzunehmen, dass die zusätzliche Komplexität weitere systematische Aspekte des Marktverhaltens ausgenutzt hat.
- Kidd und Borsen untersuchen, warum die Renditen der technischen Analyse nachgelassen haben, und betrachten die Verschlechterung der System-Performance im Verlauf der Out-of-Sample-Daten. Diese Verschlechterung kann deshalb nicht auf den Data-Mining-Bias zurückgehen.
- Prognose meint hier nicht notwendig das Vorhersagen der Zukunft, sondern noch nicht gemachte Beobachtungen, gleich ob sie in der Zukunft liegen.
- Nur der Vergleich solcher Prognosen mit neuen Beobachtungen kann zeigen, welche der vielen Hypothesen, die vergangene Beobachtungen im Nachhinein erklären, stimmen könnte.
- Ob die besten Einstellungen für einen begrenzten Zeitraum von nur wenigen Monaten täglicher SPX-Daten auch künftig nützlich bleiben, wird mit gewöhnlich beantwortet und nicht mit immer.
- Dieselben Einstellungen, die für die früheren Monate nützlich waren, blieben in den daran anschließenden Monaten nützlich.
- Man prüft einige Lookback-Perioden des bevorzugten Indikators über zwei oder drei verschiedene Zeitabschnitte derselben Daten und wählt die nützlichsten Einstellungen.
- Danach wird angenommen, dass diese Einstellungen nützlich bleiben; mehr ist nicht möglich, weil sich die Zukunft nicht sehen lässt.
- Ob Volatilität und Momentumzyklen sich künftig ändern, lässt sich nie wissen, und es muss angenommen werden, dass sie fortbestehen.
- Ändern ein Markt später Trendgeschwindigkeit und Volatilität und sind die früher besten Einstellungen nach einigen Momentumzyklen nicht mehr optimal, kann die Lookback-Periode verkürzt oder verlängert werden.
- Der bekannte Weg, Data-Snooping-Bias zu erkennen, ist der Test auf Out-of-Sample-Daten und die Verwerfung eines Modells, das ihn nicht besteht.
- Wer das Modell danach so nachjustiert, dass es auf In-Sample und Out-of-Sample vernünftig läuft, hat die Out-of-Sample-Daten in In-Sample-Daten verwandelt.
- Wahrer Out-of-Sample-Test beginnt erst nach der Veröffentlichung, weil der Autor bei schlechten Zwischenergebnissen Parameter ändern oder das Modell wesentlich nachjustieren kann, bis die sogenannten Out-of-Sample-Daten gut aussehen.
- Scaling-in über mehrere Bollinger-Bänder ist in der Stichprobe nie optimal, kann die All-in-Methode außerhalb der Stichprobe aber übertreffen, wenn die Wahrscheinlichkeit einer weiteren Abweichung nicht konstant ist.
- δ im Kalman-Filter und der Lookback einer gleitenden Regression sollen auf Trainingsdaten bestimmt werden. In den Beispielen sind δ gleich 0,0001, Ve gleich 0,001 und der Lookback 20 mit Wissen im Nachhinein gesetzt.
- Kointegrierende Aktienpaare findet man in einem gewählten Fenster leicht, out of sample verlieren sie die Kointegration ebenso leicht.
- Ein einzelnes Aktienpaar bleibt nur mit fundamentalem Verständnis der Firmen konsistent profitabel, das den Ausstieg erlaubt, bevor schlechte Nachrichten einer Seite öffentlich werden.
- Viele Paare helfen nur, wenn die erwartete Out-of-Sample-Rendite des einzelnen Paares positiv ist. Bei Aktienpaaren hat der Autor das nicht gefunden.
- EWA gegen EWC kointegrierte im November 2012 noch, nachdem das Paar 2009 genannt worden war, weil sich die Ökonomie eines ETF-Korbs langsamer ändert als die einer Firma.
- GLD gegen GDX kointegrierte bis etwa 14. Juli 2008 mit 99 Prozent und verlor die Beziehung danach. Die Hypothese teuren Öls lässt sich prüfen: mit USO kointegriert das Triplett über 2006 bis 2012 mit 99 Prozent.
- Hört eine Strategie auf zu funktionieren, wird eine Hypothese über den Grund gebildet und an den Daten geprüft. Oft entsteht eine geänderte Strategie, die wieder profitabel wird.
- Das SPY-Modell trainiert vom 1. Januar bis 31. Dezember 2007 und testet vom 2. Januar 2008 bis 9. April 2012. Die Performance fällt mit der Zeit, teils weil Bestandteile und Hedge Ratios nicht nachtrainiert werden.
- Beim linearen Long-Short-Modell ist die Leistung ab Anfang 2008 echt out of sample, weil die Strategie 2007 veröffentlicht wurde. 2008 lag die annualisierte Rendite bei 30 Prozent, 2011 bei 11 Prozent.
- Die Regressionskoeffizienten für ES gegen VX werden nur auf den ersten 500 Tagen nach August 2008 geschätzt, damit die Statistiken anschließend das Handelsmodell bauen.
- Die gemeldete Leistung gilt für das Testset vom 29. Juli 2010 bis zum 8. Mai 2012: 12,3 Prozent annualisierte Rendite und eine Sharpe Ratio von 1,4.
- Dieses Testfenster liegt nach dem Trainingsfenster, aus dem Residual-Standardabweichung und Hedge Ratio stammen.
- Die verfügbaren Daten werden in eine Schätz- und eine Prognoseteilstichprobe geteilt: die erste baut das nichtlineare Modell, die zweite bewertet seine Prognoseleistung.
- In manchen Studien wandert beim rollierenden Prognoseverfahren mit jedem neuen Ursprung ein Datenpunkt aus der Prognoseteilstichprobe in die Schätzteilstichprobe.
- Es gibt kein allgemein akzeptiertes einzelnes Maß zum Modellvergleich; eine Nutzenfunktion, die am Ziel der Prognose hängt, kann den Vergleich besser fassen.
- Das Richtungsmaß fasst Treffer und Fehler bei Auf- und Abwärtsbewegungen von x_{T+ℓ} in einer 2×2-Kontingenztabelle zusammen; große Werte von m11 und m22 bedeuten bessere Prognosen.
- Die zugehörige χ²-Statistik ist unter milden Bedingungen asymptotisch chi-quadrat-verteilt mit einem Freiheitsgrad; ein großer Wert bedeutet, dass das Modell die zufällige Wahl schlägt.
- Als Betragsmaße dienen MSE(ℓ), MAD(ℓ) und MAPE(ℓ) über die m verfügbaren ℓ-Schritt-Prognosen; gewählt wird oft das Modell mit dem kleinsten Wert auf dem gewählten Maß.
- Verschiedene Horizonte ℓ können verschiedene Modelle auswählen; die Maße haben weitere Grenzen im Modellvergleich, siehe Clements und Hendry (1993).
- Das Verteilungsmaß setzt das Perzentil der Beobachtung in der bedingten prädiktiven Bootstrap-Verteilung an; bei angemessenem Modell sind diese Perzentile auf [0, 1] gleichverteilt und lassen sich mit der Kolmogorov-Smirnov-Statistik prüfen.
- Im außerstichprobenartigen Vergleich für die US-Arbeitslosenquote verbessert das TAR das lineare Modell in Kontraktionen bei MSE und Verzerrung, während in Expansionen das lineare Modell beide nichtlinearen Modelle schlägt.
- Der Beitrag der nichtlinearen Modelle liegt damit hauptsächlich in Kontraktionsphasen.
- Für die monatlichen GE-Renditen von Januar 1926 bis Dezember 2008 sollen die letzten drei Jahre der Bewertung von Ein-Schritt-Prognosen dienen, einmal mit einem 3–2–1-Netz auf r_{t−1}, r_{t−2} und r_{t−3} und einmal mit einem 6–5–1-Netz, das zusätzlich die Vorzeichen dieser Lags für die Richtung verwendet.
- Die Richtungsvariable ist 1, wenn die Rendite positiv ist, und sonst 0; bewertet wird jeweils der mittlere quadratische Prognosefehler.
- Leli und Filskov (1981) identifizierten mit einer einfachen Regel aus Standardtests der intellektuellen Funktion 83 Prozent neuer, also Out-of-Sample-Fälle fortschreitender Hirnfunktionsstörung.
- Unerfahrene Fachleute erreichten mit denselben Daten 63 Prozent und erfahrene 58 Prozent; mit der Modellausgabe stiegen die Werte auf 68 Prozent beziehungsweise 75 Prozent und blieben unter der Trefferquote des Modells.
- Die Verbesserung hing davon ab, in welchem Ausmaß das Modell benutzt wurde.
- Die Preisdaten zu den Bordeaux-Jahrgängen stammen aus einer anderen Stichprobe als die ursprüngliche Schätzung der Gleichung von Ashenfelter et al. (1995) und sind damit ein Out-of-Sample-Test.
- Grove et al. (2000) betrachteten 136 Studien einfacher Quant-Modelle gegen menschliches Urteil, von krimineller Rückfälligkeit über Berufswahl und Herzinfarktdiagnose bis zur akademischen Leistung.
- Davon sprachen 64 klar für das Modell, 64 zeigten ungefähr dasselbe Ergebnis, und nur acht sprachen für das menschliche Urteil.
- Allen acht Studien zugunsten des Menschen war gemeinsam, dass die Menschen mehr Information hatten als die Quant-Modelle; hätte das Modell dieselbe Information gehabt, hätte es sehr wahrscheinlich besser abgeschnitten.
- Goldbergs einfache statistische Formel auf zehn MMPI-Scores war außer Stichprobe rund 70 Prozent genau und schlug selbst die besten klinischen Psychologen. Selbst als die Vorhersagen der Regel vorlagen, blieben die Psychologen hinter dem Modell zurück.
- Die Regel von Leli und Filskov (1981) erkannte 83 Prozent der neuen, also außer Stichprobe liegenden Fälle von intellektuellem Defizit nach Hirnschädigung. Unerfahrene Kliniker lagen bei 63 Prozent, erfahrene bei 58 Prozent. Mit der Modellausgabe stiegen sie auf 68 und 75 Prozent und blieben beide deutlich unter dem Modell.
- Grove et al. fanden in über 130 Arbeiten nur acht Studien, in denen menschliches Urteil die quantitativen Modelle schlug. In allen acht hatten die Menschen Information, die den Modellen fehlte. Bei demselben Informationsstand waren die Modelle deutlich besser.
- Über das ganze Spektrum der Arbeiten lag die mittlere Treffergenauigkeit der Menschen bei 66,5 Prozent und die mittlere Hit Ratio der quantitativen Modelle bei 73,2 Prozent.
- Selbst wenn die Menschen die Modellergebnisse als frei nutzbare Eingabe bekamen, unterperformten sie die Modelle. Das Modell ist eine Decke, von der die eigene Bearbeitung Leistung abzieht, und kein Boden, auf dem man aufbaut.
- Dickson, Padmawar und Hammer (2012) finden, dass der durchschnittliche neue Indexfonds den breiten US-Aktienmarkt in den fünf Jahren vor dem Launch um 10,3 Prozent jährlich übertraf und in den fünf Jahren nach dem Launch um 1,0 Prozent untertraf.
- Die gebacktestete Performance besteht im Schnitt nicht über das Live-Datum des Index hinaus.
- Ein möglicher Grund ist, dass Benchmarks neuer Produkte oft wegen ihrer attraktiven Vergangenheit ausgewählt werden.
- Nur rund 15 Jahre Backtest-Historie lassen eine Strategie unbelegt, und das Fortschreiben solcher Ergebnisse ist sehr gefährlich.
- Robustheit heißt hier, dass ein Ansatz über mehrere Märkte oder verschiedene Zeiträume konsistent ist.
- Der Zwölfmonats-Lookback ist in Hunderten von In- und Out-of-Sample-Momentum-Studien über viele Märkte und über zwei Jahrhunderte Marktdaten validiert.
- Fang, Jacobsen und Qin (2013) fanden schwache Out-of-Sample-Performance, als sie genau dieselben 26 Handelsregeln von Brock et al. auf 25 Jahre neuer Daten erneut testeten.
- López de Prado (2013): Overfitting führt wegen des Gedächtnisses der Finanzdaten oft zu systematischen Out-of-Sample-Verlusten durch Mean Reversion. Je besser der Backtest, desto schlechter das anschließende Echtzeit-Ergebnis.
- Die Leistung ist auf frischen Daten zu bewerten, die nicht für die Modellentwicklung verwendet wurden. Werden die Daten zuerst zum Optimieren und danach noch einmal zum Beurteilen benutzt, sind komplexe Modelle zu bestrafen.
- Die Holdout-Methode berücksichtigt die Zahl der unternommenen Versuche nicht, und Forscher kennen oft schon die zweite Hälfte der Daten.
- Backtests auf nur 15 Jahren Daten geben nach den auseinanderlaufenden Varianzverhältnissen der 15-Jahres-Intervalle des S&P 500 von 1954 bis 2013 kaum verlässliche vorausschauende Prognosen.
- Seit der Veröffentlichung hat sich relatives Strength-Momentum out of sample nach vorn in der Zeit gehalten, nach Grundy und Martin (2001) und Asness et al. (2013), und zurück bis zum Jahr 1801, nach Geczy und Samonov (2012).
- Ein Zwölfmonats-Formationszeitraum mit einem Monat Haltedauer ist in vielen Forschungsarbeiten die Benchmark-Strategie und soll neben den Transaktionskosten auch das Risiko von Data Snooping begrenzen.
- Die besten Formationsperioden des absoluten Momentums wurden zusätzlich in Teilproben je Jahrzehnt von 1974 bis 2012 geprüft. Gezählt wird, wie oft eine Lookback-Länge je Asset die höchste Sharpe Ratio hat oder bis auf zwei Prozentpunkte heranreicht.
- Der Cutoff, der die Summe der Ausfallprognosefehler vom Typ I und Typ II minimiert, wird aus historischen Daten ermittelt, vorzugsweise an Firmen, die nicht zur Schätzung des Kreditmodells verwendet wurden.
- Diese historische Prüfung kann durch spätere Erfahrung aktualisiert werden.
- Altmans ursprüngliche Analyse fand so einen Z-Score von 2,675 als Cutoff mit der geringsten Gesamtfehlerzahl. Bei Ohlsons Logit lag der entsprechende Cutoff bei einer Wahrscheinlichkeit von 0,038.
- Dieses einfache Kriterium setzt voraus, dass Fehler vom Typ I und Typ II gleich teuer sind. Sind sie es nicht, werden die Fehler nach ihren Kosten gewichtet. Viele halten den Fehler vom Typ I für teurer.
- Paper Trading ist ein echter Out-of-Sample-Test. Läuft es einen Monat oder länger, kann es Data-Snooping-Bias sichtbar machen.
- Die Aufmerksamkeit für die Paper-Performance sinkt mit der Zeit, weil echte Programme Vorrang haben. Vernachlässigung und Bedienfehler verschlechtern das Ergebnis, sodass der Bias gewöhnlich erst beim Handel mit wenig echtem Kapital erkannt wird.
- Die bisher beschriebene Analyse ist ein einmaliger statischer Test: die Regel wird auf dieselbe Preishistorie angewandt, aus der sie abgeleitet wurde. Praktischer Handel ist immer die Anwendung der Vergangenheit auf die unbekannte Zukunft.
- Die Grenzen aus dem Drei-Monats-Rückblick sind Out-of-Sample-Projektionen. An jedem Tag geht nur öffentlich verfügbare Historie ein, deshalb sind die gerechneten Grenzen praktisch handelbar, im Gegensatz zu den früheren In-Sample-Rechnungen.
- Die Kalibrierung des CAL-AMR-Spreads von 2000 auf 2002 bis 2003 anzuwenden, erzeugt in diesem Fall keine Trades und versäumt wertvolle Gelegenheiten. In anderen Fällen setzt eine auf veralteter Historie kalibrierte Regel sehr teure Wetten.
- Die Frage, wie viel Preishistorie die Kalibrierung nutzen soll, ist fortlaufend entscheidend und nicht nur einmal je Paar zu beantworten.
- Die Einstiege bei 4 und 6 Dollar, vom Auge aus einem anderen Abschnitt abgelesen, auf den Spread von 2000 übertragen, lassen den Spread bis über 20 Dollar laufen, und die Verluste stehen am Jahresende noch in den Büchern.
- Ein Werkzeug von Credit Suisse First Boston simuliert den Handel über eine Spanne von Fenstern fester Breite und nimmt den simulierten Gewinn als Maß, um Fensterlänge und Bollinger-Bandbreite zu vergleichen. Die Gefahr, sich allein auf eine so flache Analyse zu verlassen, liegt auf der Hand. Ähnliche Werkzeuge gibt es bei Goldman Sachs, Reynders Gray und Lehman Brothers.
- Das CSFB-Werkzeug maximiert den simulierten Handelsgewinn über Fensterlänge und Zahl der Standardabweichungen, wird aber durch den alleinigen In-Sample-Fokus entwertet.
- Von Interesse ist die Gewinnmaximierung out of sample unter Beachtung von Drawdown-Grenzen, analog zur tatsächlichen Nutzung der Regeln; das führt das Werkzeug in Richtung eines Strategiesimulators.
- Jeff Miller: Vertrauen entsteht erst, wenn die Methode in einer Epoche entwickelt und an Out-of-Sample-Daten über verschiedene Märkte getestet wurde; Backfitting über einen kurzen Zeitraum genügt nicht.
- Auch nach diesem Out-of-Sample-Test sind regelmäßige Performance-Reviews nötig, um zu prüfen, ob eine Schwächephase vorhersehbar ist oder die Umstände wirklich anders geworden sind.
- Selbst die besten Ideen haben eine begrenzte Haltbarkeit; der Review soll erkennen, ob die Edge sich über die Zeit verändert.
- Die an Exhibition Park kalibrierte Regression wird auf Santa Anita angewendet, ohne die Koeffizienten neu zu schätzen, und hebt 2.500 Dollar auf 8.104 Dollar.
- Die Daten von Aqueduct, Santa Anita und Exhibition Park 1978 wurden nach Saisonschluss gesammelt; Exhibition Park 1980 und die Kentucky-Derby-Tage wurden Rennen für Rennen an der Bahn erfasst.
- Ritter prüft verwandte Schwellen an 229 Trabrennen in Chicago, außerhalb der Kalibrierungsbahnen, und findet mit 2-Dollar-Wetten Gewinne von 24 und 16 Prozent.
- Dieselbe 15-Prozent-Kante fällt auf minus 1 Prozent, sobald zwischen Entscheidungszeitpunkt und Wettende ein Zufallsschock liegt.
- Zusätzliche Prädiktoren in quantitativen Marktgleichungen schienen in der Stichprobe Vorhersagekraft zu geben und fielen out-of-sample und besonders in Echtzeit vollständig auseinander, weil die Gleichungen kompliziert waren.
- Was in der Stichprobe durch zusätzliche Prädiktoren vorhersagestark schien, brach out-of-sample und besonders in Echtzeit vollständig zusammen.
- Die komplizierten Gleichungen waren passgenau auf die historischen Daten zugeschnitten und deshalb schlecht geeignet, sich an neue Daten anzupassen.
- Gleichungen mit weniger, aber starken Prädiktoren waren fast immer am robustesten und lieferten eher künftigen Vorhersagewert.

## Funktionsweise

- In der combinatorially symmetric cross-validation ist der relative Rang der out-of-sample Performance jener Variante, die in-sample als beste gewählt wurde, eine Zahl in (0, 1).
- Ohne Overfitting sollte diese Variante out-of-sample systematisch besser abschneiden als die übrigen Testvarianten, so wie sie es in-sample tat.
- Der Logit dieses Rangs ist 0, wenn die in-sample beste Variante dem Median der Out-of-Sample-Performances entspricht.
- Hohe Logits bedeuten Übereinstimmung zwischen In-Sample- und Out-of-Sample-Leistung und damit geringes Backtest-Overfitting.
- Die Probability of Backtest Overfitting ist die Wahrscheinlichkeit, dass in-sample optimale Strategien out-of-sample unter dem Median liegen, also das Integral der Logit-Dichte von minus unendlich bis 0.
- Im Monte-Carlo-Code werden die Portfolios auf dem Fenster vor dem Zeiger in der Stichprobe geschätzt.
- Die Renditen außer Stichprobe werden auf den folgenden Rebalancing-Beobachtungen berechnet.
- Die Zeiger laufen vom Ende des Rückblicks bis zum Stichprobenende in Schritten der Rebalancing-Länge, sodass der erste Abschnitt nur der Schätzung dient.
- Legitime Muster eines Trainingssatzes kehren im Testsatz wieder, das Rauschen des Trainingssatzes kehrt nicht wieder.
- Profitabilität im Training, die sich im Test nicht wiederholt, war höchstwahrscheinlich eine Folge von Überanpassung.
- Das erste Zeichen, dass die Regel bei der Komplexitätsoptimierung überangepasst ist, ist der Punkt, an dem ihre Leistung im Testsatz einen Gipfel erreicht und danach nachlässt.
- Steigt die Testleistung mit wachsender Komplexität, wurden zunehmend feinere, aber gültige Muster des Trainingssatzes gefunden.
- Beginnt die Testleistung zu fallen, hat der letzte Komplexitätsschritt angefangen, die zufälligen, nicht wiederkehrenden Effekte des Trainingssatzes zu beschreiben.
- Die Grenze zwischen Underfitting und Overfitting ist der Punkt, an dem die Leistung im Testsatz gipfelt und zu sinken beginnt.
- Wird die Komplexität vor diesem Punkt angehalten, erfasst die Regel nicht alle gültigen Muster der Daten und gilt als unterangepasst.
- Im Beispiel der Zwei-Durchschnitt-Regel ist die Testrendite von 15 Prozent eine unverzerrte Schätzung, solange der Testsatz nur einmal benutzt wird; sobald weitere Komplexitätsstufen denselben Testsatz erneut besuchen, ist die spätere Testleistung, etwa 20 Prozent der Vier-Parameter-Regel, nicht mehr unverzerrt.
- Im Sonnenfleckenproblem werden die jüngsten 250 Monate der Aktivität zensiert, ungefähr die letzten zwei Zyklen. Die davor genutzten Daten nennt der Text In-Sample-Daten.
- Mit diesen In-Sample-Daten sollen Zeitpunkt und Intensität der Sonnenfleckenaktivität bis zur Gegenwart prognostiziert werden. Das sind die Out-of-Sample-Daten von vor 250 Monaten bis heute.
- Die Vorhersage ist auf den nächsten Monat einzuengen.
- Die Historie wird in zwei Teile geteilt. Der jüngere Teil wird für den Out-of-Sample-Test zurückgehalten. Parameter und qualitative Entscheidungen werden auf dem älteren Teil, dem Trainingsset, optimiert. Das fertige Modell wird auf dem jüngeren Teil, dem Testset, geprüft.
- Die beiden Teile sollen ungefähr gleich groß sein. Reichen die Trainingsdaten nicht, soll das Testset mindestens ein Drittel so groß sein wie das Trainingsset. Die Mindestgröße des Trainingssets folgt aus der Faustregel, 252 Datenpunkte je freiem Parameter.
- Eine strengere und rechenintensivere Form optimiert die Parameter gleitend. Sie passen sich fortlaufend an, und der Data-Snooping-Bias bezüglich der Parameter entfällt.
- Paper Trading, das Modell auf tatsächlich ungesehenen Daten, ist der ultimative Out-of-Sample-Test und der verlässlichste Weg außer dem echten Handel. Es deckt oft Look-ahead-Fehler und operative Fragen auf. Die Ausführung steht in Kapitel 5.
- In den meisten Finanzanwendungen wird die Faktenmenge in einander ausschließende Trainings- und Testteilmengen getrennt.
- Haben zwei Fakten exakt dieselben Ein- und Ausgabewerte, wird nur eines in die Faktenmenge aufgenommen.
- Im Lernmodus ändert das Netz seine innere Darstellung anhand der Trainingsmenge über Gewichtsänderungen. Im Recall-Modus verarbeitet es Eingaben der Testmenge und erzeugt mit der zuvor gelernten Darstellung die zugehörigen Ausgaben.
- Die relative Leistung verschiedener trainierter Netze auf der Testmenge entscheidet, welches Netz in die endgültige Anwendung kommt.
- Um Übertraining zu vermeiden, wird das Training in festgelegten Abständen angehalten und das Netz im Recall-Modus auf der Testmenge an vorher bestimmten Fehlerkriterien bewertet. Danach läuft das Training von der Haltestelle weiter, bis die Testleistung sich zu verschlechtern beginnt. Alle Zwischenergebnisse, die die Fehlerkriterien erfüllt haben, werden weiter bewertet.
- Die Validierung an Out-of-Sample-Daten prüft die Performance mit unverarbeiteten Daten.
- Sie folgt auf den Test an historischen In-Sample-Daten und auf die Optimierung, die Parameter mit besserer und mit schlechterer Performance trennt.
- Danach wird das endgültige Modell erstellt und zunächst im Demomodus, dann live eingesetzt.

## Voraussetzungen


## Anwendung im Trading

- Auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 beträgt die annualisierte Rendite der Bollinger-Band-ähnlichen Mean-Reversion-Strategie 12,3 Prozent bei einer Sharpe Ratio von 1,4.

## Regeln und Kriterien

- Statt eines einzelnen historischen Datensatzes folgt der Test dem Backtesting-Paradigma aus Kapitel 13, um Selection Bias aus Kapitel 11 zu vermeiden.
- Die Regressionskoeffizienten von ES auf VX werden nur auf den ersten 500 Tagen nach August 2008 geschätzt, damit die daraus gewonnenen Statistiken anschließend das Handelsmodell bauen.
- Fehlt ein gegen den Data-Mining-Bias robuster Signifikanztest, müssen Suchen nach komplexen nichtlinearen Regeln auf einen Out-of-Sample-Test mit drei Datensätzen setzen: Training, Test und Evaluation.
- Ist die Komplexität der Regel fest und wird nur nach den optimalen Parameterwerten gesucht, genügen zwei Datensegmente, Training und Test.
- Darf die Suche die Komplexität optimieren, sind oft drei Segmente nötig: Training, Test und Validierung.
- Der Lernalgorithmus durchläuft zwei Schleifen: die innere sucht bei gegebener Komplexität die optimalen Parameter, die äußere sucht die optimale Komplexitätsstufe.
- Sobald die beste komplexe Regel gefunden ist, wird sie auf dem dritten Segment bewertet, dem Validierungssatz, der bis zur Entdeckung von Parametern und Komplexitätsgrad zurückgehalten wurde.
- Weil der Validierungssatz in dieser Entdeckung nicht benutzt wurde, ist die Leistung der besten Regel dort eine unverzerrte Schätzung ihrer künftigen Leistung.
- Die Leistung, die die Regel optimaler Komplexität im Testsatz erreicht, ist positiv verzerrt, weil der Testsatz wiederholt aufgesucht wurde; das ist der Data-Mining-Bias.
- Schwache Leistung auf einem festen Out-of-Sample-Satz kann Pech sein; dann kommt Cross-Validation mit mehreren Trainings- und Prüfmengen infrage.
- Der abschließende echte Out-of-Sample-Test ist ein Walk-Forward, als Paper-Trading oder besser mit echtem Geld bei minimalem Hebel.
- Die meisten Trader sind zufrieden, wenn der Live-Handel eine Sharpe Ratio besser als die Hälfte des Backtest-Werts erzeugt.
- Out-of-Sample-Tests sind der letzte allgemeine Aspekt der Strategieentwicklung, der nicht übersehen werden darf.
- Wer für den Out-of-Sample-Test neu optimiert, betrügt nur sich selbst und wird im realen Handel enttäuscht.
- Sind die Out-of-Sample-Ergebnisse zufriedenstellend, ist die Strategie robust und kann mit größerem Vertrauen gehandelt werden.
- Der Vergleich der Prognose mit den tatsächlichen Daten soll MAE, RMSE und MAPE der Vorhersagen liefern.
- Prognosen ausgewählter SCI-Kennzahlen vom 31. Dezember 2013 bis zum 31. Dezember 2018, darunter auch der Aktienkurs, dürfen an Abschlussdaten geprüft werden, die später verfügbar geworden sind.
- Idealerweise ist der optimale Satz des ersten Abschnitts auch im zweiten optimal. Das ist selten. Die Performance auf dem zweiten Teil soll wenigstens vernünftig sein. Sonst steckt Data-Snooping-Bias im Modell, und ein Gegenmittel ist, es zu vereinfachen und Parameter zu streichen.
- Bedingungen werden gestrichen, solange das Testset nicht wesentlich schlechter wird, auch wenn das Training leidet. Bedingungen oder Parameter dürfen nicht hinzugefügt und Werte nicht so geändert werden, dass das Testset besser wird. Dann wäre das Testset als Trainingsset benutzt, und der Bias kann zurückkehren.
- Kleine Variationen der verbliebenen Parameter und Bedingungen dürfen die Out-of-Sample-Performance nicht drastisch ändern. Danach kann das Kapital über verschiedene Parameterwerte verteilt werden.
- Jede Änderung, die das Training verbessert, muss auch das Testset verbessern.
- Wird eine veröffentlichte Strategie nur nachgerechnet und werden ihre Parameter auf der Spanne zwischen Veröffentlichung und eigenem Test nicht optimiert, ist diese Spanne ein echtes Out-of-Sample und so gut wie Paper Trading.
- Der durchschnittliche Fehler ist die Differenz zwischen der tatsächlichen Statistik, etwa einem Wert des gleitenden Durchschnitts, und der Netzausgabe, über alle Fakten der Testmenge summiert und durch die Zahl der Fakten geteilt.
- Weitere Fehlermaße sind der durchschnittliche absolute Fehler, die Summe der Fehlerquadrate und der Root-Mean-Squared-Fehler.
- Die Gewichte werden typischerweise mit kleinen Zufallswerten initialisiert. Stehen am Anfang alle Gewichte auf demselben Wert, lernt das Netz möglicherweise nie, weil die Fehleränderungen proportional zu den Gewichtswerten sind.
- Nach der Modellwahl wird regelmäßig neu trainiert. Laufende Forschung ändert Eingaben, Ausgaben, Architektur und den Test- und Trainingsprozess, um Leistung und Vorhersagegenauigkeit zu verbessern.
- Die Aufteilung ist 60 Prozent Training, 20 Prozent Validation und 20 Prozent Test.
- Im Training wird das ganze Wissen genutzt, um die Strategie zu entwickeln und den Markt möglichst zu schlagen.
- Auf den nächsten 20 Prozent der Zeitreihe wird getestet und modifiziert oder per Hyperopt verbessert.
- Die letzten 20 Prozent werden nur einmal getestet, nachdem die Strategie ins private Repository committed wurde. Änderungen danach überanpassen die Strategie an dieses finale Testset.
- Immer 100 Trades forward-testen, bevor paper-getradet und live gegangen wird.
- Ein Freund, der mit denselben Bedingungen handelt, soll die Ergebnisse reproduzieren können.

## Risiken und Grenzen

- Die Varianzreduktion außer Stichprobe ist für Risk-Parity-Investoren wegen erheblichen Hebels kritisch.
- Jedes CLA-Rebalancing verursacht Transaktionskosten, die sich zu prohibitiven Verlusten summieren können.
- Bailey und Koautoren (2014) diskutieren den Unterschied zwischen Performance in und außer Stichprobe breiter.
- Werden In-Sample-Daten zugleich zur Optimierung der Parameter und zur Messung der Performance verwendet, blähen sich die Ergebnisse auf.
- Dieser Fallstrick steht in den Beispielen, weil die vereinfachte Fassung anschaulicher und lesbarer ist. Solche Prototyp-Strategien sind nicht zum Handel unverändert gedacht.
- Die Halbwertszeit und damit der Lookback der linearen USD.CAD-Strategie werden an denselben In-Sample-Daten bestimmt, auf denen die Strategie ausgewertet wird.
- Dieselben Daten für diese Optimierung und für den Backtest zu verwenden, ist Look-ahead Bias.
- Die im Text gesetzten Werte, 20 Tage für GLD und USO sowie δ gleich 0,0001 und Ve gleich 0,001, sind mit Wissen im Nachhinein gewählt.
- Die Aufgabe des Traders ist, besondere Bedingungen oder Perioden zu finden, in denen Mean Reversion regelmäßig auftritt, und dabei Data-Snooping-Bias zu vermeiden.
- Wird eine Regel mit schwerer Stichprobenverteilung der mittleren Rendite vom Data Miner gewählt, ist der Data-Mining-Bias groß und die Out-of-Sample-Performance wahrscheinlich enttäuschend.
- Der jungfräuliche Status der zurückgehaltenen Daten ist kurzlebig: sobald sie einmal benutzt wurden, liefern sie keine unverzerrten Leistungsschätzungen mehr.
- Out-of-Sample-Tests nehmen Teile der Daten aus dem Mining und verringern so die Menge, in der Muster gesucht werden können; bei hohem Rauschen und wenig Information sind zusätzliche Beobachtungen extrem wertvoll.
- Die Aufteilung zwischen In-Sample und Out-of-Sample ist willkürlich, keine Theorie nennt den Anteil für Training und Test, die Ergebnisse können auf diese Wahl sehr empfindlich reagieren, und oft ist es ein Bauchentscheid.
- Die Verschlechterung der künftigen Performance gegenüber dem Backtest ist im Data Mining eine Tatsache: sie liegt aller Wahrscheinlichkeit nach unter der gebacktesteten Performance.
- Das Absinken der Leistung im Testset ist das Signal, dass die Grenze zwischen Underfitting und Overfitting überschritten wurde und zusätzliche Komplexität begonnen hat, das Rauschen der Trainingsdaten anzupassen.
- Übertraining zeigt sich als gute Leistung auf der Trainingsmenge und schlechte Leistung auf einer Out-of-Sample-Testmenge und später im echten Handel.
- Liegen die 60 Prozent Training in einem Abwärtstrend und die letzten 40 Prozent in einem Aufwärtstrend, kann eine long-lastige Strategie besser aussehen, als sie ist. GroupTimeSeriesSplit verteilt die Daten besser.

## Beispiele

- Abbildung 11.1 stellt die In-Sample-Sharpe-Ratio der besten ausgewählten Strategie der Out-of-Sample-Sharpe-Ratio derselben Strategie gegenüber und zeigt einen starken, anhaltenden Abfall durch Backtest-Overfitting.
- In dieser Abbildung beträgt die Wahrscheinlichkeit, dass die Out-of-Sample-Sharpe-Ratio negativ ist, 0,74.
- Die Anpassung in der Abbildung lautet: die Out-of-Sample-Sharpe-Ratio ist 0,87 minus 0,75 mal die In-Sample-Sharpe-Ratio plus einen Fehler, bei einem adjustierten R² von 0,17.
- Abbildung 11.2 weist für diese Strategieauswahl eine Probability of Overfit von 0,74 aus.
- Trainiert man auf 2009 bis 2017 und testet auf 2008, ist die Leistung für 2008 kein historisch genauer Out-of-Sample-Pfad, weil der Klassifikator Daten verwendet, die erst nach 2008 verfügbar waren.
- GLD gegen GDX kointegriert vom 23. Mai 2006 bis 14. Juli 2008 mit 99 Prozent und hat die Kointegration vom 15. Juli 2008 bis 9. April 2012 verloren.
- Die SPY-Komponenten-Arbitrage trainiert vom 1. Januar 2007 bis 31. Dezember 2007 und testet vom 2. Januar 2008 bis 9. April 2012.
- Die Performance des linearen Long-Short seit Anfang 2008 ist ein echter Out-of-Sample-Test, weil die Strategie 2007 veröffentlicht wurde.
- Der Look-back von 5 für Mittel und Standardabweichung der SPY-Arbitrage ist mit dem Vorteil des Hindsight festgelegt.
- Die annualisierte Rendite von 6,9 Prozent und die Sharpe Ratio von 1 der VX-ES-Rollrendite-Strategie gelten für den 29. Juli 2010 bis zum 7. Mai 2012, und dieser Zeitraum wurde nicht zur Bestimmung der Hedge Ratio verwendet.
- Die Vier-Parameter-Regel verdiente im Testset 20 Prozent, die einfache Regel aus zwei gleitenden Durchschnitten 15 Prozent.
- Für IBM 1998 und 1999 beträgt der mittlere quadratische Ein-Schritt-Prognosefehler 91,85 beim Mittelwert-Benchmark, 91,70 beim AR(1) und 91,74 beim 3–2–1-Netz; je nach Schätzung liegt der Netz-MSE zwischen 89,46 und 93,65.
- Die 2×2-Tabelle des 8–4–1-Netzes über 24 Monate lautet 12 und 2 in der Zeile prognostiziertes Aufwärts sowie 8 und 2 in der Zeile prognostiziertes Abwärts; χ² = 0,137 mit p = 0,71.
- Das Netz trifft Aufwärtsbewegungen gut und Abwärtsbewegungen schlecht und schlägt einen Random Walk mit gleichen Wahrscheinlichkeiten für Auf und Ab nicht signifikant.
- Ab dem Ursprung 1968.II liegt der relative Fünf-Schritt-MSE des TAR-Modells der Arbeitslosenquote im Gesamtvergleich bei 1,03 und der des Markov-Switching-Modells bei 1,61, der MSE des linearen Benchmarks bei 1,54.
- Im GLD-GDX-Beispiel sind die ersten 252 gemeinsamen Tage das Trainingsset, der Rest das Testset. Hedge Ratio, Mittel und Standardabweichung des Spreads kommen nur aus dem Training. Mit Einstieg bei 2 und Ausstieg bei 1 Standardabweichung liegt die Sharpe Ratio bei etwa 2,3 im Training und etwa 1,5 im Test.
- Einstieg bei 1 und Ausstieg bei 0,5 Standardabweichungen heben sie auf etwa 2,9 und etwa 2,1. Oft senkt eine Optimierung auf dem Training das Testset. Dann wird ein Satz mit guter Performance auf beiden Mengen gewählt, nicht unbedingt der beste auf dem Training.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 20–39 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-002-p020-p039|S. 20–39]]
- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 248–267 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-014-p248-p267|S. 248–267]]
- Advances in Financial Machine Learning.pdf, S. 267–286 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-015-p267-p286|S. 267–286]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 1–20 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-001-p001-p020|S. 1–20]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 58–77 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-004-p058-p077|S. 58–77]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 115–134 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-007-p115-p134|S. 115–134]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 134–153 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-008-p134-p153|S. 134–153]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 267–286 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-015-p267-p286|S. 267–286]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 305–324 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-017-p305-p324|S. 305–324]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 457–476 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-025-p457-p476|S. 457–476]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 476–495 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-026-p476-p495|S. 476–495]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-013-p229-p248|S. 229–248]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 267–286 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-015-p267-p286|S. 267–286]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 286–305 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-016-p286-p305|S. 286–305]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 115–134 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-007-p115-p134|S. 115–134]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 134–153 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-008-p134-p153|S. 134–153]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 704–723 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-038-p704-p723|S. 704–723]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 210–229 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-012-p210-p229|S. 210–229]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 134–153 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-008-p134-p153|S. 134–153]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 411–430 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-024-p411-p430|S. 411–430]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]

## Verwandte Themen
