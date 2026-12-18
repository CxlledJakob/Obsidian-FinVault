---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Overfitting


## Kurzdefinition

- Overfitting erzeugt vielversprechende Ergebnisse, die sich nicht liefern lassen.
- Overfitting führt zu vielversprechenden Ergebnissen, die sich nicht liefern lassen.
- Overfitting ist der Varianzfehler: Das Modell hat das Trainingsset überangepasst, kleine Änderungen der Trainingsdaten ändern die Prognosen stark, und Rauschen wird als Signal genommen.
- Underfitting ist der zugehörige Biasfehler aus unrealistischen Annahmen, sodass wichtige Beziehungen zwischen Features und Outcomes unerkannt bleiben.
- Backtest-Overfitting lässt sich als Selection Bias auf mehreren Backtests definieren.
- Backtest-Overfitting liegt vor, wenn eine Strategie so entwickelt wird, dass sie auf einem Backtest gut abschneidet, indem sie zufällige historische Muster versilbert.
- Eine Handelsregel ist überangepasst, wenn die erwartete Out-of-Sample-Sharpe-Ratio der in-sample besten Regel unter dem Median der alternativen Regeln liegt.
- Überanpassung bezeichnet hier eine Regel, die nicht nur die gültigen Muster der Stichprobendaten ausdrückt, sondern auch deren zufällige Effekte oder das Rauschen.
- Überangepasste Regeln generalisieren schlecht: ihre Leistung außerhalb der Stichprobe ist typischerweise schwach im Vergleich zu ihrer Leistung in der Stichprobe, und das ist ein Beispiel für Data-Mining-Bias.
- Overfitting-Bias liegt vor, wenn ein statistisches Modell übermäßig komplex ist und Zufallsfehler oder Rauschen stärker beschreibt als den zugrunde liegenden Zusammenhang; kennzeichnend ist eine schwache Prognoseleistung.
- Curve Fitting ist zufällige Musterbildung in historischen Daten, die künftig unwahrscheinlich wiederkehrt, und verweist auf den Overfitting-Bias.
- Ein Freiheitsgrad ist ein Parameter, der für jeden zulässigen Wert ein anderes System ergibt. Die Länge eines gleitenden Durchschnitts ist ein Freiheitsgrad, weil 10 Tage andere Ergebnisse liefern als 24 Tage.
- Übertraining ist das Analogon zum Curve Fitting regelbasierter Handelssysteme und eine der großen Fallgruben beim Entwickeln neuronaler Netze.
- Optimierung sucht die Parameter und Indikatoren, die Preisänderungen in historischen Daten am besten vorhersagen. Ein stark optimiertes System sagt künftige Preise gewöhnlich schlecht voraus.

## Kernaussagen

- Standardverfahren der Kreuzvalidierung versagen in der Finanzwelt.
- Die meisten Entdeckungen in der Finanzwelt sind falsch, wegen Mehrfachtests und Selektionsverzerrung.
- Es gibt drei Backtesting-Paradigmen, von denen die historische Simulation nur eines ist.
- Jeder Backtest ist immer in gewissem Maße überangepasst.
- Das Ausmaß dieser Überanpassung muss quantifiziert werden.
- Die Allokation darf In-Sample-Signale nicht zulasten der Out-of-Sample-Performance überanpassen.
- Die Branche bezahlt nur für Out-of-Sample-Renditen.
- Backtest-Overfitting gehört zu den Hindernissen, die Finanzanwendungen für Machine Learning besonders schwierig machen.
- Wissentlich betrieben ist Overfitting wissenschaftlicher Betrug.
- Backtest-Overfitting ist das wichtigste offene Problem der mathematischen Finanzwelt und das Gegenstück zu P versus NP.
- Mit einem präzisen Verfahren zur Verhinderung wäre ein Backtest fast so gut wie Bargeld und kein Verkaufsargument.
- Hedgefonds könnten Managern dann vertrauensvoll Mittel zuweisen, Anleger weniger Risiko tragen und höhere Gebühren zahlen, und Aufsichten Lizenzen anhand belastbarer Nachweise von Können erteilen.
- Die empirischen Grundlagen von CAPM, APT, Allokationsverfahren und Risikomanagement wurden ausgewählt, ohne die Wahrscheinlichkeiten falscher Entdeckungen zu bestimmen.
- Als Gegenmittel nennt das Buch Backtests auf synthetischen Daten und die deflated Sharpe Ratio.
- Allokationsverfahren sollen In-Sample-Signale nicht auf Kosten der Out-of-Sample-Performance überanpassen.
- Ein Backtest mit annualisiertem Sharpe Ratio über 2 bei 95 Prozent Konfidenz ist laut Übung trotzdem wahrscheinlich falsch, auch wenn er auf demselben Datensatz unabhängig reproduziert wird.
- Entscheidungsbäume neigen zum Overfitting und erhöhen damit die Prognosevarianz. Der Random Forest wurde gebaut, um Ensemble-Prognosen mit niedrigerer Varianz zu erzeugen.
- Bagging senkt die Prognosevarianz und wirkt damit dem Overfitting entgegen. Der Random Forest tut das ebenfalls, solange die mittlere Korrelation der Bäume unter 1 bleibt, und senkt nicht notwendig den Bias einzelner Bäume.
- Boosting senkt Varianz und Bias, die Biaskorrektur erhöht aber das Overfitting-Risiko.
- Auf Finanzdaten ist Overfitting oft das größere Problem, weil das Signal-Rausch-Verhältnis niedrig ist und sich ein Algorithmus leicht überanpassen lässt. Bagging zielt auf Overfitting, Boosting auf Underfitting.
- Sind viele Stichproben redundant und nicht unabhängig und identisch verteilt, überanpasst auch ein Random Forest: Ziehen mit Zurücklegen erzeugt viele nahezu gleiche, jeweils überangepasste Bäume.
- Anders als allgemeines Bagging ist jede Bootstrap-Stichprobe im Random Forest so groß wie das Trainingsset.
- Cross-Validation soll den Generalisierungsfehler schätzen und Overfitting verhindern. Bei Finanzproblemen tritt Overfitting trotzdem auf, die übliche CV erkennt es nicht und verstärkt es durch Hyperparameter-Tuning.
- Leakage wird entwertet, wenn der Klassifikator nicht überangepasst wird, auch falls noch etwas Information hinüberläuft. Der Text nennt dafür frühes Stoppen und diverses Bagging.
- Selbst wenn eine Support Vector Machine auf einer Million Beobachtungen konvergiert, ist weder ein globales Optimum noch Freiheit von Overfitting garantiert.
- Frühes Stoppen der einzelnen Basisschätzer erhöht deren Varianz. Beim Bagging kann die Varianzreduktion vieler unabhängiger Schätzer diesen Anstieg mehr als ausgleichen.
- Eine PCA vor dem Random Forest kann etwas Overfitting abbauen, weil eine achsennahe Drehung des Merkmalsraums typischerweise weniger Baumebenen braucht.
- Viele erfahrene Portfoliomanager erkennen nicht, wie leicht sich ein Backtest überfitten lässt.
- Overfitting ist ein durchgehendes Risiko des Buches, weil ML-Algorithmen immer ein Muster finden, auch wenn es ein statistischer Zufallstreffer ist.
- Angeblich wichtige Features aus MDI, MDA und SFI sind stets mit Skepsis zu betrachten.
- PCA ordnet Features ohne Kenntnis der Labels und damit ohne Overfitting im Sinne einer Klassifikation.
- Stimmen die von MDI, MDA oder SFI als am wichtigsten gewählten Features mit denen überein, die PCA ohne Labels als prinzipiell einstuft, ist das ein bestätigender Hinweis, dass das gefundene Muster nicht vollständig überfittet ist.
- Wären die Features völlig zufällig, hätte die PCA-Rangfolge keine Entsprechung in der Feature-Importance-Rangfolge.
- Weil diese zufälligen Muster in der Zukunft kaum wieder auftreten, wird die so entwickelte Strategie scheitern.
- Jede backgetestete Strategie ist infolge von Selection Bias in gewissem Maß überfittet, denn die einzigen Backtests, die die meisten Leute teilen, sind die angeblich gewinnenden.
- Wie man Backtest-Overfitting begegnet, ist wohl die grundlegendste Frage der quantitativen Finanzwelt.
- Was die Beurteilung so schwer macht, ist, dass sich die Wahrscheinlichkeit falsch positiver Ergebnisse mit jedem neuen Test auf demselben Datensatz ändert und diese Information dem Forscher unbekannt ist oder Investoren und Gutachtern nicht mitgeteilt wird.
- Es gibt keinen leichten Weg, Overfitting zu verhindern; mehrere Schritte können es mindern.
- Selbst ein fehlerfreier Backtest ist wahrscheinlich eine falsche Entdeckung, weil Fachwissen aus Zehntausenden früherer Backtests entsteht und dieses Ergebnis dann nicht der erste Test auf dem Datensatz ist.
- Je besser man im Backtesten wird, desto wahrscheinlicher tauchen falsche Entdeckungen auf.
- Profis können fehlerfreie Backtests erzeugen und dennoch an Multiple Testing, Selection Bias oder Backtest-Overfitting scheitern.
- Das Modell anhand des Backtests nachzubessern, ist gefährlich; scheitert der Backtest, beginnt man von vorn, und die Chance einer falschen Entdeckung sinkt deutlich, wird aber nicht null.
- Die Probability of Backtest Overfitting wird nach Bailey et al. 2017a über die combinatorially symmetric cross-validation geschätzt.
- Sie ist das Integral der Dichte der Rang-Logits von minus unendlich bis 0 und damit die Wahrscheinlichkeit, dass in-sample optimale Strategien out-of-sample unter dem Median liegen.
- Hohe Logits bedeuten Übereinstimmung von In-Sample- und Out-of-Sample-Leistung und damit geringes Backtest-Overfitting; der Logit ist 0, wenn die in-sample beste Variante dem Out-of-Sample-Median entspricht.
- Wer Ein- und Ausstiegsschwellen an historischen Simulationen kalibriert, trifft einzelne Beobachtungen und bindet die Strategie so an die Vergangenheit, dass sie für die Zukunft ungeeignet wird.
- Ein triviales Overfitting entsteht, wenn ein Paar aus Stop und Gewinnziel nur wenige Ausreißer trifft.
- Overfitting ist schwer zu vermeiden, wenn freie Parameter einzelne In-sample-Beobachtungen treffen können oder die Menge der Alternativen groß ist.
- Die Handelsregel führt solche freien Parameter ein, weil Stop und Gewinnziel unabhängig von der Strategie festgelegt werden können.
- Mit zwei freien Schwellen auf einer Stichprobe der Größe I ist die Sharpe Ratio leicht überangepasst.
- Bei serieller Abhängigkeit der Gewinnänderungen entsteht out of sample eine negative Performance.
- Die Wahrscheinlichkeit von Backtest-Overfitting hilft, überflüssige Strategien zu verwerfen.
- Besser ist es, das Overfitting schon bei der Kalibrierung der Handelsregel zu vermeiden.
- Backtest-Overfitting wird als eines der wichtigsten offenen Probleme der mathematischen Finanzwissenschaft bezeichnet.
- Walk-Forward-Backtests haben eine hohe Varianz, weil wenige Beobachtungen die Sharpe Ratio stark gewichten.
- Die hohe Varianz von Walk-Forward-Backtests erzeugt Fehlentdeckungen, weil die höchste geschätzte Sharpe Ratio gewählt wird, auch wenn der wahre Wert null ist.
- Ohne die Zahl der Versuche lassen sich Family-Wise Error Rate, False Discovery Rate und Probability of Backtest Overfitting nicht bestimmen.
- Die kombinatorische purged Cross-Validation erzeugt weniger Fehlentdeckungen als Cross-Validation und als Walk-Forward.
- Eine historische Kalibrierung auf einem Random Walk wählt eine zufällig günstige Kombination aus Stop und Gewinnziel und ist deshalb Overfitting.
- Erkennt die Simulation kein stabiles Leistungsmuster, wird keine vermeintlich optimale Regel aus einem einzelnen Zufallspfad ausgewählt.
- Nähert sich der Prozess einem Random Walk, verflacht die Performance, und das Optimieren der Handelsregel wird eine Übung in Backtest-Overfitting.
- Die experimentell bestimmte Regel wird aus dem Preisprozess abgeleitet und vermeidet so das Overfitting auf einen einzelnen historischen Pfad.
- Die optimale Regel wird aus den Eigenschaften des zugrunde liegenden Preisprozesses abgeleitet.
- Derselbe Weg lässt sich auf andere Prozesse als den Ornstein-Uhlenbeck-Prozess anwenden, der hier zur Anschauung dient.
- Das Kapitel bestimmt die optimale Handelsregel numerisch und lässt eine geschlossene Lösung offen.
- Weil die Regel numerisch innerhalb weniger Sekunden bestimmt werden kann, besteht wenig praktischer Anreiz für eine geschlossene Form.
- Ein Beweis der Vermutung könnte Jahre oder Jahrzehnte dauern, und alle bisherigen Experimente bestätigen sie empirisch.
- Die Wahrscheinlichkeit, dass die Vermutung falsch ist, ist klein gegenüber der Wahrscheinlichkeit, die Handelsregel durch ihr Ignorieren überanzupassen.
- Die rationale Handlungsweise ist, die Vermutung als zutreffend zu behandeln und die Regel auf synthetischen Daten zu bestimmen.
- Im ungünstigsten Fall bleibt die auf synthetischen Daten bestimmte Regel suboptimal und übertrifft dennoch fast sicher eine überangepasste Regel.
- Einfache und lineare Strategien sind das durchgehende Gegenmittel gegen Overfitting und Data-Snooping-Verzerrungen, die komplexe Strategien oft plagen.
- Viele technische Indikatoren oder Regeln auf eine Preisreihe zu werfen, bis eine davon profitabel aussieht, lädt diese Verzerrung ein. Stattdessen wird die grundlegende Eigenschaft der Reihe in einem einfachen mathematischen Modell gefasst.
- Ein Modell mit wenigen Parametern, aber vielen komplizierten Handelsregeln, ist für die Anpassung an zufällige historische Muster ebenso anfällig wie eines mit vielen Parametern.
- Nichtlineare Modelle sind anfälliger als lineare, weil sie komplizierter sind und gewöhnlich mehr freie Parameter haben.
- Bei einfacher Extrapolation der historischen Preise passt ein nichtlineares Modell die Historie besser an. Das garantiert keine bessere Prognose eines künftigen Wertes.
- Selbst bei gleicher Parameterzahl lässt sich ein nichtlineares Modell gewöhnlich durch eine Taylor-Entwicklung approximieren. Zu jedem nichtlinearen Modell gibt es daher meist eine einfachere lineare Näherung, und es braucht einen guten Grund, warum das lineare Modell nicht genügt.
- Die Ausnahmen sind die singulären Fälle, in denen die Terme niedriger Ordnung verschwinden. Solche Fälle beschreiben realistische Finanzzeitreihen selten.
- Lineare Modelle meinen hier nicht nur eine lineare Preisprognose, sondern auch eine lineare Kapitalallokation.
- Wer ein Modell so lange nachjustiert, bis es auf dem vermeintlichen Out-of-Sample-Satz ebenfalls gut aussieht, hat diese Daten in Trainingsdaten verwandelt.
- Beim neuronalen Netz ist die Zahl der mit In-Sample-Trainingsdaten anzupassenden Parameter proportional zur Zahl der Knoten.
- Mit mindestens 100 Parametern lässt sich das Modell an jede gewünschte Zeitreihe anpassen und eine fantastische Sharpe Ratio erzielen, vorwärts aber mit wenig oder keiner Vorhersagekraft wegen Data-Snooping-Bias.
- Der Alarm des Autors geht an, sobald von einem neuronalen Handelsmodell die Rede ist, erst recht bei einem mit 100 Knoten.
- Jedes hinreichend flexible Modell kann eine frühere Menge von Beobachtungen perfekt anpassen.
- Ein Polynom mit so vielen Termen wie Datenpunkten erzeugt eine perfekte nachträgliche Anpassung.
- Ein Modell mit unbegrenzter Fähigkeit, vergangene Beobachtungen anzupassen, das aber keine prüfbaren Prognosen künftiger Beobachtungen machen kann, ist weder sinnvoll noch nützlich.
- Zwei mathematische Funktionen werden an dieselben Daten angepasst. Die lineare hat zwei Freiheitsgrade, Steigung und y-Achsenabschnitt. Das andere ist ein Polynom mit zehn Koeffizienten, und jeder Koeffizient erlaubt eine zusätzliche Biegung.
- Mit dieser Flexibilität kann die komplexe Kurve sich so winden, dass sie jeden Datenpunkt berührt.
- Bei der Kleinste-Quadrate-Regression ist ein perfekter Fit garantiert, wenn die Funktion so viele Freiheitsgrade enthalten darf, wie es Datenpunkte gibt.
- Die lineare Funktion berührt nicht jeden Punkt, beschreibt aber die Tendenz, dass größere X mit größeren Y einhergehen, und ist damit eher die echte Beziehung. Die komplexe Funktion beschreibt höchstwahrscheinlich zusätzlich zur positiven Korrelation die zufälligen Schwankungen der Daten.
- Je mehr Annahmen, Bedingungen und Nebenbedingungen eine Erklärung hat, desto eher passt sie Beobachtungen durch Zufall.
- Komplexe Kurven sind nicht grundsätzlich unberechtigt. Gibt es genug Daten und hat ein komplexer Prozess sie erzeugt, kann ein aufwendiges Modell gerechtfertigt sein. Unter sonst gleichen Bedingungen ist die einfachere Erklärung eher richtig.
- Höhere Komplexität durch zusätzliche Parameter erhöht die Rendite in den Trainingsdaten vorhersagbar.
- Komplexität wird hinzugefügt, bis die Leistung im Testset zu sinken beginnt. Das zeigt, dass die Grenze zwischen Underfitting und Overfitting überschritten ist.
- Jenseits dieser Grenze hat die zusätzliche Komplexität begonnen, das Rauschen in den Trainingsdaten anzupassen.
- Die optimale Regel ist die Regel der höchsten Komplexität, die im Testset die beste Leistung erbracht hat.
- Die besten Einstellungen für einen begrenzten Zeitraum von nur wenigen Monaten täglicher SPX-Daten zu wählen, wird hier Optimieren der historischen Daten genannt.
- Ob diese historisch gewählten Einstellungen künftig nützlich bleiben, gilt gewöhnlich, nicht immer.
- Perfektion gibt es nicht; gesucht wird die beste Passung, und besser als diese beste Passung wird es nicht.
- Einfache und lineare Strategien gelten als Gegenmittel gegen Overfitting und Data-Snooping-Bias, die komplexe Strategien oft befallen.
- Den Lookback als kleines Vielfaches der Halbwertszeit zu wählen, vermeidet die Brute-Force-Optimierung eines freien Parameters anhand der Performance der Handelsstrategie.
- Underperformt eine Strategie den Backtest, sollen nicht blind weitere Regeln und Indikatoren ergänzt werden in der Hoffnung, die Leistung stelle sich wieder ein; gesucht wird ein fundamentaler Grund, der dann quantitativ geprüft wird.
- Einfache lineare Strategien werden betont, weil eine verstandene Marktunvollkommenheit durch ein einfaches Modell ausgenutzt werden kann und beliebige Zusatzregeln unnötig sind.
- Nichtparametrische Methoden sind stark datenabhängig und können leicht zu Overfitting führen.
- Geht die Bandbreite h des Nadaraya-Watson-Schätzers mit Epanechnikov-Kern gegen null, reproduziert der Glätter die beobachteten Punkte. Geht h gegen unendlich, entsteht die überglättete Kurve des Stichprobenmittels.
- Ist h sehr klein, konzentrieren sich die Gewichte auf wenige Nachbarn jedes x_t. Ist h sehr groß, verteilen sie sich über eine weite Nachbarschaft. Die Wahl von h ist damit das zentrale Bandbreitenproblem der Kernregression.
- Handelssysteme sollten einfach sein, um Curve Fitting an den Entwicklungsdatensatz zu vermeiden. Mit wenigen Parametern ist die Strategie weniger auf den Datensatz zugeschnitten und eher über mehrere Symbole und Zeitebenen robust.
- Stark optimierte Methoden sind oft komplex, fragil und fehleranfällig. Zusätzliche Komplexität kann ein Modell zu starr machen, weil es perfekt auf die Vorhersage der Vergangenheit geformt wird und dann die Zukunft schlecht prognostiziert.
- López de Prado (2013): Weil Finanzdaten Gedächtnis verschiedener Art aufweisen, führt Overfitting nicht nur zu Rauschen, sondern oft zu systematischen Out-of-Sample-Verlusten durch Mean Reversion. Je besser die Backtest-Ergebnisse, desto schlechter die folgenden Echtzeit-Ergebnisse.
- Werden die Daten zweimal benutzt, einmal zum Optimieren der Strategie und ihrer Parameter und dann noch einmal zum Beurteilen der Prognose, sind komplexe oder stark optimierte Modelle zu bestrafen und auf frischen, nicht zur Entwicklung genutzten Daten zu bewerten.
- Standardverfahren gegen Overfitting, etwa Development-Set und Holdout-Set, können beim Backtesting ungenau bleiben, weil die Holdout-Methode die Zahl der Versuche nicht berücksichtigt und Forscher die zweite Datenhälfte oft schon kennen.
- Die In- und Out-of-Sample-Ergebnisse und die Einfachheit von GEM minimieren Data-Mining- und Overfitting-Bias. Beim Momentum gibt es nur einen Parameter. Die meisten Modelle tragen das Risiko von Overfitting und Überspezifikation.
- Studien vergangener CAPE-Niveaus können die Daten überangepasst haben. Das normale Gewinnniveau kann sich über die Zeit geändert haben.
- Wird ein Anlageschema aus Hunderten durch Sichtung der Daten einer Periode gewonnen und danach auf derselben Periode getestet, schneidet es vorhersehbar außerordentlich gut ab und erzielt immense Renditen.
- Overfitting an das Rauschen historischer Kursdaten bleibt in der Finanzprognose verbreitet.
- Dieselben Sicherungen gegen flüchtiges Rauschen tragen im Konsumentenmarketing und bei der Kreditkartenbetrugserkennung, weil diese Muster über die Zeit stabil sind; in Finanzmärkten wirken sie deutlich schwächer.
- Sorgfältig gebaute Modelle auf Basis künstlicher Intelligenz, die im Backtest hervorragend aussahen, haben in der späteren Anwendung ausnahmslos schwach abgeschnitten.
- Neuronale Netze, Entscheidungsbäume und genetische Algorithmen passen vergangene Punkte an Funktionen mit sehr vielen Parametern an und können kleine Muster treffen, die Zufallsrauschen sind und nie wiederkehren.
- Tick-für-Tick-Daten sind seriell korreliert und weit von Unabhängigkeit entfernt, sodass viel weniger unabhängige Finanzdaten vorliegen, als die Menge vermuten lässt.
- Ein Handelsmodell ohne freie Parameter senkt die Gefahr, das Modell an mehrere Eingabeparameter zu überanzupassen, den sogenannten Data-Snooping-Bias. Die Backtest-Performance sollte der späteren Performance dadurch viel näher kommen.
- Die notwendige Schwäche aller mechanischen Prognosesysteme liegt im Zeitfaktor. Dass eine Phase hoher Zinsen zu einem scharfen Marktrückgang führt, ist leicht und sicher vorherzusagen. Wie bald, lässt sich wissenschaftlich nicht beantworten.
- Die Prognose von Kursänderungen anhand mechanischer Indizes unterliegt denselben Einwänden wie das Chartlesen. Sie ist nicht wirklich wissenschaftlich, weil keine überzeugende Begründung sie trägt, und eine völlig verlässliche Prognose im wirtschaftlichen Feld ist logisch unmöglich.
- Je mehr Modelle an denselben Daten getestet werden, desto größer ist die Wahrscheinlichkeit einer scheinbar guten Anpassung.
- Überspezifität führt zu übergroßer Prognosevarianz, weil endliche Daten kein unendlich teilbares Informationsreservoir sind.
- Je feiner die Daten zerschnitten werden, desto weniger Information bleibt je Gruppe; für den Zweck gleiche Gruppen werden gepoolt.
- Ein gemeinsamer Volumenfußabdruck für alle Aktien, der Elefantenfuß aus einem generischen Säugetierfuß, leidet unter unnötig großer Fehlervarianz.
- Die Sorge um alles kann zu fortwährendem Basteln an einem korrekt arbeitenden System führen, als Reaktion auf eingebildete Phantome in den Daten.
- Getrennte Modelle für Auf- und Abwärtstage können Interaktionen zwischen Volumen, Tagesrichtung und Kauf oder Verkauf nicht schätzen; für das Verständnis ist das eine ernste Lücke.
- Ein System mit perfekter historischer Passung an einem einzigen Wertpapier ist schlechter als eines mit profitabel konsistenter, aber unvollkommener Passung über viele Wertpapiere. Ein riesiger Gewinn aus einem oder zwei Signalen macht ein System ebenfalls nicht besser.
- Backtesting simuliert nicht notwendig, was tatsächlich geschehen wäre.
- Ein großer Gewinn am Start in Echtzeit bedeutet nicht, dass das System gesichert ist.
- Die Behauptung, zu wenige Regeln machten die Stichprobendaten und die Echtzeitanwendung unprofitabel, trifft nicht zu.
- Jeff Miller grenzt richtiges Testen ausdrücklich vom Backfitting über einen kurzen Zeitraum ab: die Methode wird in einer Epoche entwickelt und danach an Daten anderer Märkte außerhalb dieser Epoche geprüft.
- Rob Hanna nutzt den Test, um zu sehen, welche Indikatoren und Setups eine quantifizierbare Edge haben und welche nur Marktweisheit oder Hype sind.
- Wer historische Muster mechanisch als feste Systeme handelt, ist nach Beobachtung des Autors überdurchschnittlich oft hochgegangen, weil die Muster an die untersuchte Periode gebunden sind.
- Muster aus wenigen Jahren eines Bullenmarkts können im Bärenmarkt vollständig verschwinden; ein zu langer Lookback mischt Marktregime, die sich radikal unterscheiden.
- Genug durchsuchte Kombinationen erzeugen per Zufall verlockende Muster; ohne sachlichen Grund bleibt so ein Muster wertlos, ganz gleich was die Daten sagen.
- Jede zusätzliche Bedingung verkleinert die Stichprobe; die einfachsten Muster sind tendenziell die robustesten, und unter 20 Vorkommen im Lookback verdient ein Muster nicht die größte Aufmerksamkeit.
- David Aronson fand unter mehr als 6.000 Indikatoren keinen signifikanten Prädiktor künftiger Marktrenditen; gängige Trading-Weisheit ist ungewöhnlich oft falsch.
- Algorithmische Strategien haben besonders die kurzfristigen Muster umgebaut; wer ältere Daten so behandelt, als gälten dieselben Beziehungen noch, verfehlt diesen Bruch.
- Zu viele Kontextbedingungen erzeugen eine sehr kleine Stichprobe, und unter 20 passenden Anlässen wird die Verallgemeinerung schwer; dann sind Kriterien zu lockern oder zu streichen.
- Ein suggestiver, aber nicht schlagender Unterschied, minus 0,04 gegen minus 0,18 Prozent nach einem Aufwärtstag über beziehungsweise unter dem 20-Tage-Durchschnitt, rechtfertigt für sich keine Handelshypothese.
- Durchschnitte können durch wenige Ausreißer viel größer wirken, als der Unterschied ist; die Dummy-Codierung der Richtung prüft, ob nur die Größe oder auch die Häufigkeit betroffen ist.
- Die Auswertung soll Hypothesen erzeugen und nicht beweisen und kein statistisch signifikantes mechanisches System begründen.
- Überlappende Fenster auf einer feineren Datenfrequenz als der untersuchten Frist verletzen die Unabhängigkeit und gehören nicht in einen Signifikanztest.
- Die Fälle, die nicht ins Muster passen, zeigen die Drawdowns eines mechanischen Handels; oft sind gerade die Ausnahmen die großen Trendbewegungen.
- Verhalten sich die letzten etwa fünf Fälle anders als die Historie, kann das alte Muster sich verschoben haben und nicht mehr gelten.
- Black Boxes werden mit starken historischen Track Records verkauft, weil sie an alte Daten angepasst wurden.
- Märkte ändern sich weiter, und diese an die Vergangenheit angepassten Black Boxes fliegen auf. Neue Verlierer kaufen trotzdem die nächste Generation.
- Was in der Black Box geschieht, bleibt geheim. Man liefert Daten und bekommt gesagt, was und wann zu kaufen und zu verkaufen ist.
- MACD-Linien lassen sich mit anderen Durchschnitten als den Standardwerten 12, 26 und 9 persönlich einstellen; wer lange genug daran dreht, kann ihnen jedes gewünschte Signal entlocken.
- Der MACD wird nicht zu oft optimiert.
- Für das EMA-Paar gibt es kein magisches Zahlenpaar; die Werte dürfen eigen sein, das Verhältnis bleibt nahe 2:1.
- Trader optimieren Systeme gern auf vergangene Daten. Der Broker lässt aber nicht in der Vergangenheit handeln. Märkte ändern sich, und Parameter, die den Trend des letzten Monats getroffen hätten, treffen ihn einen Monat später wahrscheinlich nicht.
- Statt zu optimieren, soll das System de-optimiert werden. Ein robustes System hält Marktveränderungen aus und schlägt im echten Handel ein stark optimiertes System.
- Die besten Systeme sind einfach und robust und haben sehr wenige Elemente. Je komplexer ein System, desto höher das Risiko, dass ein Bauteil bricht.
- Robert Prechter: Die meisten Trader nehmen ein gutes System und zerstören es, indem sie es zu einem perfekten System machen wollen. Wer gern bastelt, baut ein anderes System, statt das funktionierende weiter zu verbiegen.
- Sobald ein gutes System steht, wird es nicht mehr angefasst.
- Menschen wollen so viele Freiheitsgrade wie möglich. Je mehr Indikatoren, desto besser lassen sich historische Preise beschreiben, und desto eher passt sich das System an die Entwicklungsdaten an.
- Je besser ein System die Daten trifft, auf denen es entwickelt wurde, desto unwahrscheinlicher sind Gewinne in der Zukunft.
- Mit genug Spielraum in der Systemsoftware entsteht ein System, das historische Bewegungen auf dem Papier perfekt trifft und mit bestimmten historischen Märkten Tausende Dollar macht, im echten Handel aber erbärmlich läuft.
- Software für ein paar hundert Dollar erlaubt, in wenigen Minuten zahlreiche Studien über vergangene Daten zu legen. Dann entsteht der Glaube, die Märkte seien perfekt vorhersagbar. Er hält, bis der wirkliche Markt statt des historisch optimierten gehandelt wird.
- Tharp empfiehlt, nicht mehr als vier oder fünf Freiheitsgrade zu verwenden. Zwei Indikatoren mit je einem Freiheitsgrad und zwei Filter im gesamten System sind wahrscheinlich das Äußerste.
- Je besser das gehandelte Konzept verstanden ist, desto weniger historische Tests braucht man. Das Verständnis soll so weit gehen, dass nicht einmal der Wunsch zu optimieren bleibt.
- Trotz der Warnung rechnet Tharp damit, dass die meisten trotzdem so stark wie möglich optimieren.
- Statt zu optimieren, soll man durchdenken, wie das Konzept extreme Ereignisse behandeln würde, darunter den nächsten Krieg, einen nuklearen Terroranschlag, eine gemeinsame Währung in Europa, eine gemeinsame Währung in Asien, China und Japan als gemeinsame Macht und einen Arbeitslosenbericht, der um 120 Prozent springt.
- Optimierung bedeutet, das Konzept an die Vergangenheit anzupassen. Je stärker das geschieht, desto unwahrscheinlicher arbeitet das System künftig.
- Gearbeitet werden soll auf ein möglichst tiefes Verständnis des Konzepts. Je besser die wirkliche Natur des Konzepts verstanden ist, desto weniger historische Tests sind nötig.
- Eine sehr hohe Falsch-positiv-Rate bedeutet, dass kein gutes Konzept vorliegt und es kaum besser als der Zufall sein kann.
- Übertraining liegt vor, wenn das Netz Feinheiten und Eigentümlichkeiten merkt, die nur zur Trainingsmenge gehören, und dadurch neue Daten schlechter generalisiert.
- Das übertrainierte Netz arbeitet auf der Trainingsmenge gut, auf einer Out-of-Sample-Testmenge schlecht und später im echten Handel schlecht.
- Neuronale Netze sind komplex und grenzen ans Curve Fitting. Viel Aufwand kann darauf gehen, nur zu prognostizieren, ob ein Markt morgen höher oder tiefer liegt, mit etwa 55 Prozent Genauigkeit.
- Die meiste Software optimiert Ergebnisse so, dass ein großartiges System erscheint, obwohl vielleicht nicht einmal ein profitables System vorliegt.
- Diese Software testet typischerweise einen Markt über viele Jahre. Die sehr optimistischen Ergebnisse sind an diesen Markt kurvenangepasst.
- Zu viele Filter, also Indikatoren, die nur Daten nach bestimmten Kriterien durchlassen, führen zur Überoptimierung.
- Freiheitsgrade sind die Zahl der unabhängigen Beobachtungen minus der Zahl der zu schätzenden Parameter. Mehr Freiheitsgrade helfen allgemein, die vergangene Preisbewegung zu beschreiben, und schaden der Vorhersage der künftigen Preisbewegung.
- Ein Post-dictive Error entsteht, wenn künftige Daten einfließen, die man nicht kennen darf. Wer jeden Tag zur Eröffnung kauft, falls der Schluss höher liegt, erhält potenziell ein großartiges System, aber nur wegen dieses Fehlers.
- Ein Best-Case-Beispiel ist die ausgewählte Illustration, die den Markt scheinbar perfekt vorhersagt. Die meisten Beispiele desselben Punkts sind längst nicht so gut wie dieses eine.
- Trader, die handelbare Systeme suchen, überanpassen oft nichtstationäre Märkte, indem sie universelle Muster über sehr verschiedene Märkte hinweg suchen.
- Mehr Prädiktoren in den Gleichungen erzeugten in der Stichprobe scheinbare Vorhersagekraft, die out-of-sample und besonders in Echtzeit vollständig zusammenbrach, weil die Gleichungen kompliziert waren.
- Overfitting entstand, weil komplizierte Gleichungen passgenau auf die historischen Daten zugeschnitten waren und sich schlecht an neue Daten anpassten.
- Es erzeugte ein falsches Sicherheitsgefühl.
- Die scheinbare Vorhersagekraft zusätzlicher Prädiktoren hielt in der Stichprobe und fiel out-of-sample und in Echtzeit auseinander.
- Gleichungen mit weniger, aber starken Prädiktoren waren fast immer die robustesten und einfach in ihrer Raffinesse.
- Charles Kirk beschreibt, dass eine Zeit lang Faktoren hinzugefügt werden: mehr zu beobachten, mehr Indikatoren, mehr Bildschirme, mehr Backtests, mehr Leute.
- Die Komplexität selbst wird dann zur großen Ablenkung.
- Als Regel wird einer funktionierenden Strategie nichts hinzugefügt, ohne zugleich etwas wegzunehmen.
- Mut gehört dazu, das Nicht-Wesentliche zu streichen. Wer Krücken hinzufügt, dem fehlt oft das Vertrauen in die wenigen wesentlichen Bestandteile.
- Vieles ist interessant, aber nicht hilfreich und nicht handlungsleitend, und wird ein weiteres Hindernis.
- Erfahrung schlecht zu nutzen heißt, an vergangene Daten überanzupassen. Noch nie gesehene große Abweichungen bedeuten nicht den besten Trade; die bisherige Erfahrung kann irrelevant geworden sein.
- Erfahrung gut zu nutzen heißt, das Wissen defensiv einzusetzen: aktiv nach Dingen suchen, die nicht zu dem passen, was man früher gesehen hat, und dann besonders vorsichtig zu sein.

## Funktionsweise

- Parameterlos heißt nicht, dass Lookback oder Ein- und Ausstiegsschwellen fehlen. Der Autor hält das für unmöglich. Es heißt, dass diese Größen in einem gleitenden Lookback-Fenster dynamisch optimiert werden und keine festen Eingaben sind. Ein Gewinn-Cap ist dann kein Input, sondern eine Ausgabe des Modells.
- Die Optimierung muss nicht den einen Parametersatz mit der besten Backtest-Performance wählen. Oft ist eine Handelsentscheidung aus einer Art Mittel über verschiedene Parametersätze besser.

## Voraussetzungen


## Anwendung im Trading

- Im Sisyphus-Paradigma bleibt oft ein falsch positives Ergebnis, das in einem überangepassten Backtest gut aussieht.
- Dieselbe Suche endet oft bei überfülltem Faktor-Investing mit niedrigem Sharpe Ratio und akademischer Stützung.
- Der Text hält es für nicht schwierig, einen ML-Algorithmus an Finanzdaten überanzupassen, und begründet damit, Bagging gegenüber Boosting zu bevorzugen.
- Eine Zeitschrift kann die Versuche mit einer kombinatorischen purged Cross-Validation bei vorgegebenem N und k wiederholen lassen.
- Weil die Pfade erst durch das vorgegebene N und k festliegen, wird eine Anpassung an einen einzelnen Walk-Forward-Pfad aufgedeckt.

## Regeln und Kriterien

- Stets ist zu fragen, auf welche Weise die eigene Arbeit überanpassen könnte.
- Der eigenen Arbeit ist mit Skepsis zu begegnen, und der Nachweis eines geschaffenen Mehrwerts ist ständig zu verlangen.
- Dass viele Akademiker überanpassen, macht es nicht richtig, denn sie riskieren weder fremdes noch eigenes Vermögen.
- max_features niedriger setzen, damit sich die Bäume unterscheiden.
- min_weight_fraction_leaf groß genug wählen, zum Beispiel 5 Prozent, sodass die Out-of-Bag-Genauigkeit gegen die k-Fold-Genauigkeit außerhalb der Stichprobe konvergiert.
- max_samples auf die mittlere Eindeutigkeit der Beobachtungen setzen.
- Den gewöhnlichen Bootstrap durch den sequenziellen Bootstrap ersetzen.
- Bei einer SVM nennt der Text ein max_iter von 100.000 statt minus 1 oder ein tol über dem Standard von 10 hoch minus 3. Bei anderen Verfahren entsprechen dem die Baumtiefe und der minimale Gewichtsanteil eines Blatts.
- Modelle sollen für ganze Anlageklassen oder Universen statt für einzelne Titel entwickelt werden; ein Fehler, der nur bei einem Titel auftaucht, ist wahrscheinlich eine falsche Entdeckung.
- Bagging soll Overfitting vorbeugen und die Varianz des Prognosefehlers senken; verschlechtert Bagging die Leistung, war die Strategie wahrscheinlich auf wenige Beobachtungen oder Ausreißer überfittet.
- Es soll nicht backgetestet werden, bevor die Forschung abgeschlossen ist.
- Jeder Backtest auf einem Datensatz ist festzuhalten, damit die Probability of Backtest Overfitting des gewählten Ergebnisses geschätzt und die Sharpe Ratio um die Zahl der Versuche deflationiert werden kann.
- Szenarien sollen statt der Geschichte simuliert werden, weil ein historischer Pfad leicht zu überfitten ist und Tausende Was-wäre-wenn-Szenarien schwerer zu überfitten sind.
- Findet der Backtest keine profitable Strategie, wird von vorn begonnen und das Wiederverwenden der Ergebnisse unterlassen.
- Den Lookback auf ein kleines Vielfaches der Halbwertszeit zu setzen, vermeidet die Brute-Force-Optimierung eines freien Parameters anhand der Performance der Handelsstrategie.
- Die lineare Mean-Reversion-Strategie wird als wirklich parameterfrei beschrieben.
- Data-Snooping-Bias wird minimiert, indem das Modell so einfach wie möglich und mit so wenigen Parametern wie möglich gebaut wird.
- Wenige Parameter bei vielen komplizierten Handelsregeln bleiben anfällig; nichtlineare Modelle sind anfälliger als lineare, weil sie komplizierter sind und gewöhnlich mehr freie Parameter haben.
- Einfache Modelle sind ein einfaches Heilmittel gegen Data-Snooping-Bias.
- Strategien mit hoher Rendite und niedriger Sharpe Ratio, im Beispiel 30 Prozent bei 0,3 und zwei Jahren maximaler Drawdown-Dauer, lohnen den Backtest nicht, weil die hohe Rendite wahrscheinlich Data-Snooping ist.
- Ein Anlageschema soll auf einem anderen Zeitraum getestet werden als dem, aus dem es gewonnen wurde, oder auf einem anderen Universum als dem, aus dem es abgeleitet wurde.
- Was sich bewährt hat, ruht auf ökonometrischer oder rationaler Grundlage, hat wenige an die Vergangenheit anzupassende Parameter, nutzt nur lineare Regression, ist konzeptionell einfach und optimiert nur in einem Lookback-Fenster ohne künftige ungesehene Daten.
- Die Wirkung dieser Optimierung muss fortlaufend an den ungesehenen künftigen Daten gezeigt werden; erst dann wird das knappe historische Material zum Test freigegeben.
- Occams Rasiermesser gilt damit auch in der Finanzwelt.
- Vermieden wird das, indem das Training periodisch an festgelegten Intervallen stoppt, im Recall-Modus auf der Testmenge an vorher bestimmten Fehlerkriterien geprüft wird und weiterläuft, bis die Testleistung sich verschlechtert. Das deutet an, dass das Übertraining begonnen hat.
- Genetische Algorithmen und Simulated Annealing beschleunigen die Suche in den Parameterräumen aus Trainingsparametern, Vorverarbeitung und Architektur. Bei hoher Temperatur lernt das Netz schnell, sinkt die Temperatur, verlangsamt sich das Lernen, während das Netz sich auf eine Lösung setzt.
- Anpassbare Trainingsparameter sind Lernrate, Temperatur, Gain und Rauschen. Die Gewichtsänderungen sind proportional zur Lernrate.
- Ein korrekter Strategietest berücksichtigt Overfitting und Underfitting zusammen mit Marktverzögerungen und API-Verzögerungen.
- Änderungen, nachdem die letzten 20 Prozent einmal getestet und die Strategie committed wurde, überanpassen an das finale Testset.
- Die Test-Checkliste verlangt, Overfitting und Underfitting einzurechnen, neben verspäteten Marktdaten und API-Verzögerungen.
- Zusätzliche Regeln, die gescheiterte Trades ausfiltern, sind so zu bauen, dass Overfitting vermieden wird.
- Jede objektive Ergänzung wird streng auf positive Wirkung getestet, bevor sie dauerhaft eingebaut wird. Genau diese Elemente können beim Backtesting zum Overfitting führen.
- Begonnen wird mit einem einfachen profitablen System. Die Regeln, die das System immer befolgen oder meiden muss, kommen danach, erhalten den profitablen Kern und sollen die Rendite steigern.

## Risiken und Grenzen

- Wissentlich betrieben ist Overfitting wissenschaftlicher Betrug.
- Dass viele Akademiker überanpassen, macht es nicht richtig, denn sie riskieren weder fremdes noch eigenes Vermögen.
- Overfitting verschwendet Zeit, Ressourcen und Chancen.
- Falsch eingesetzte ML-Verfahren halten statistische Zufallstreffer für Muster.
- Diese Verwechslung erzeugt zusammen mit dem niedrigen Signal-Rausch-Verhältnis der Finanzmärkte bei unvorsichtigen Anwendern falsche Entdeckungen in immer höherem Tempo.
- Missbrauchte ML-Algorithmen verwechseln statistische Zufallstreffer mit Mustern.
- Ist Backtest-Overfitting schon in der ökonometrischen Analyse ein Problem, macht die Flexibilität von ML es zu einer ständigen Bedrohung.
- In der Finanzwelt gilt das besonders, weil die Datensätze kürzer sind, das Signal-Rausch-Verhältnis niedriger ist und Labore fehlen, die alle Umgebungsvariablen kontrollieren.
- Ein ML-Buch, das diese Gefahr nicht behandelt, kann der Laufbahn mehr schaden als nützen.
- Die Korrektur des Bias durch Boosting geht mit einem höheren Overfitting-Risiko einher.
- Übliche Cross-Validation auf Finanzdaten erkennt Overfitting nicht zuverlässig und kann es über die Wahl der Hyperparameter verstärken.
- Bei hoher Redundanz bleibt Overfitting trotz Ensemble bestehen, weil die gezogenen Mengen nahezu dieselben überangepassten Bäume ergeben.
- MDI ist ein In-Sample-Verfahren, und jedes Feature erhält eine gewisse Importance, selbst wenn es keinerlei Vorhersagekraft hat.
- Feature-Stacking liefert allgemeinere Schlüsse und ist weniger durch Ausreißer oder Overfitting verzerrt als die Mittelung über einzelne Instrumente.
- Einen Klassifikator auf einer Menge von Instrumenten zu fitten, senkt die Wahrscheinlichkeit, den Schätzer auf ein einzelnes Instrument oder einen kleinen Datensatz zu überfitten.
- Ein Walk-Forward lässt sich leicht überfitten, weil es ohne Zufallsziehung nur einen Testpfad gibt, der bis zu einem falsch positiven Ergebnis wiederholt werden kann.
- Ein gewöhnlicher Backtest prüft nur den historischen Pfad, und dieser einzelne Pfad lässt sich leicht überfitten.
- Ein Walk-Forward-Backtest lässt sich ebenso leicht überfitten wie ein Walk-Backward-Backtest; widersprüchliche Ergebnisse bei geänderter Beobachtungsfolge sind ein Beleg für dieses Overfitting.
- Abbildung 11.1 zeigt einen starken und anhaltenden Leistungsabfall, verursacht durch Backtest-Overfitting.
- In dieser Abbildung ist die Wahrscheinlichkeit einer negativen Out-of-Sample-Sharpe-Ratio 0,74, und die angepasste Beziehung ist eine Out-of-Sample-Sharpe-Ratio von 0,87 minus 0,75 mal die In-Sample-Sharpe-Ratio plus Fehler, bei einem adjustierten R² von 0,17.
- Abbildung 11.2 zeigt für dieselbe Auswahl eine Probability of Overfit von 0,74.
- Bei genügend vielen Pfaden kann die Wahrscheinlichkeit einer Fehlentdeckung vernachlässigbar werden.
- Eine Varianz von genau null bleibt unerreichbar, weil die Zahl der Pfade nach oben begrenzt ist.
- Hohe nachträgliche Anpassungskraft, verbunden mit der Unfähigkeit zu falsifizierbaren Prognosen, beseitigt widersprechende Belege, weil sich jede vergangene Marktbewegung in Übereinstimmung mit der Methode bringen lässt.
- Ohne Theorie werden viele Regeln vorgeschlagen und getestet; das Risiko dieses Schrotschussverfahrens ist Narrengold, also Regeln, die den Daten zufällig passen.
- Die Komplexität zu optimieren, statt nur die Parameter einer Regel mit festgelegter Komplexität zu suchen, erhöht die Chance, eine überlegene Regel zu finden, vergrößert aber die Zahl der betrachteten Regeln und damit die Chance, dass die beste Regel überangepasst ist.
- Mit genug Komplexität lässt sich immer eine Regel formen, die an jedem Markttief kauft und an jedem Markthoch verkauft; perfektes Timing auf Vergangenheitsdaten oder etwas, das ihm nahekommt, bedeutet fast sicher, dass die Regel in störendem Maß vergangenes Zufallsverhalten beschreibt.
- Mehr Komplexität verbessert die Leistung im Trainingssatz immer, sichtbar an der stetig steigenden Trainingsleistung.
- Die Grenze zwischen einer zu einfachen und einer zu komplexen Regel ist der Punkt, an dem die Leistung im Testsatz einen Gipfel erreicht und zu fallen beginnt.
- Das erste Zeichen der Überanpassung während der Komplexitätsoptimierung ist ebendieser Gipfel mit anschließendem Abfall der Testleistung.
- Die im Testsatz erreichte Leistung der optimal komplexen Regel ist positiv verzerrt, weil der Testsatz wiederholt benutzt wurde; eine unverzerrte Schätzung liefert erst der unberührte Validierungssatz.
- Der Fluch der Dimensionalität nach Richard Bellman besagt, dass die Beobachtungen in einem Raum exponentiell dünner werden, wenn die Zahl der Indikatoren, jeweils eine Dimension, zunimmt.
- Eine bestimmte Datendichte ist nötig, damit Data-Mining-Software gültige Muster vom Hintergrundzufall unterscheiden kann.
- Reichen 100 Beobachtungen für die nötige Dichte in zwei Dimensionen, werden 1.000 in drei Dimensionen und 10.000 in vier Dimensionen benötigt.
- Trotz dieser Grenze ist moderne Data-Mining-Software im konfiguralen Schlussfolgern und in der Erkennung komplexer Muster unendlich besser als die klügsten Menschen.
- Die Beispiel-Backtests optimieren Parameter und messen die Leistung oft auf denselben In-Sample-Daten und blähen die Ergebnisse damit auf.
- Eine nichtlineare Extrapolation passt die historischen Preise besser, garantiert aber keine bessere Prognose künftiger Werte.
- Wer ein Modell so lange nachjustiert, bis In-Sample und Out-of-Sample beide gut aussehen, hat die Out-of-Sample-Daten in Trainingsdaten verwandelt.
- Die Auswahl eines ARMA(p, q) über AIC oder BIC für alle Ordnungen von 0 bis zu vorgegebenen Obergrenzen P und Q verlangt Maximum-Likelihood-Schätzungen vieler Modelle und kann in manchen Fällen auf Overfitting in der Schätzung stoßen.
- Setups und Muster beruhen oft auf wenigen Beobachtungen und sind daher anekdotisch oder heuristisch; dass sie für statistische Signifikanz zu wenige Fälle haben, wird meist übersehen.
- Optimierung auf modernen Plattformen ist alles andere als optimal und kann ein falsches Vertrauen in die Strategie erzeugen.
- Wird das Testset durch zusätzliche Bedingungen oder nachjustierte Parameter verbessert, ist es faktisch zum Trainingsset geworden, und die Überanpassung kann zurückkehren.
- Bei dynamischen Faktormodellen ist es leicht und verlockend, so viel Flexibilität zuzulassen, dass das Modell kaum mehr tut, als den Daten zu folgen; mehr als ein Manager hat sich so in die Optimierung verloren.
- Neuronale Netze erkennen Muster gut und passen sich bei einem Strukturbruch schnell an neu stabile Muster an; die Gefahr derselben Flexibilität ist, dass die erkannten Muster flüchtig sind und keine nutzbare Prognose tragen.
- Deuten lässt sich ein Netz nur im kleinen Fall, höchstens eine verborgene Schicht, eine Handvoll Knoten je Schicht und gutartige Transferfunktionen, und das ist nicht der gewöhnliche Fall.
- Mechanische Whipsaw-Filter, etwa zwei Schlüsse jenseits des Durchschnitts oder ein festes Durchstoßen, mindern Gewinne ebenso wie Verluste und nehmen dem Durchschnitt die frühe Trenderfassung.
- Märkte ändern sich mit dem Charakter der Teilnehmer. Der Aktienmarkt wird von professionellen Fondsmanagern beherrscht, und von den mehreren tausend haben weniger als zehn die langen Bärenmärkte der 1970er erlebt.
- Der Futuresmarkt wird von professionellen CTAs beherrscht, die meist Trendfolgestrategien mit sehr großen Geldbeträgen einsetzen. In weiteren 10 bis 20 Jahren können die Teilnehmer und damit der Charakter der Märkte ganz anders sein.
- Tharp stimmt nicht allen Schlüssen in Chandes Buch zu, besonders dort, wo Portfolios getestet und Schlüsse über die Positionsgröße gezogen werden.
- Enthält der untersuchte Zeitraum wild verschiedene Marktbedingungen, zum Beispiel 2008 und 2014 bei Aktien, werden Äpfel mit Birnen verglichen.
- Bevor sich Muster oder Regeln identifizieren lassen, braucht es eine stabile Analyseperiode.
- Innerhalb eines stationären Regimes lässt sich trennen, wie viel der Preisaktion einem Trend, wie viel zyklischem Verhalten und wie viel unerklärtem Rauschen zuzuschreiben ist.
- Der Filter, der Optionen nur bei einem VIX unter seinem gleitenden Durchschnitt verkauft, ist erheblich weniger robust als der Filter über das Niveau des VIX.
- Das Potenzial für Curve Fitting bei diesem Moving-Average-Filter ist erheblich.
- Der Moving-Average-Filter übertrifft den Niveaufilter vor allem wegen der Ergebnisse vor 2004.
- Nach 2004 verdoppeln beide Strategien ihr Equity-Niveau.
- Die Turbulenz von 2008 lässt sich mit fast jeder Wahl des gleitenden Durchschnitts vergleichsweise einfach vermeiden.
- Phasen, in denen der VIX in einer Spanne oszilliert, etwa von 2000 bis 2003, sind damit nicht einfach zu handhaben.
- Preisschocks sind selbst beim Backtesten sehr schwer zu erkennen.
- Wird eine Strategie auf einem Timeframe mit zwei Preisschocks überangepasst und fängt beide, wirkt sie sehr gut, fängt aber den Gewinn einer volatilen Lage, die nichts mit den Indikatoren zu tun hat.
- Mit echtem Kapital kann dieselbe Strategie ebenso das andere Ende des Schocks erwischen.

## Beispiele

- Im Beispiel korrelieren die Eigenwerte mit den MDI-Werten mit einem Pearson-Koeffizienten von 0,8491 bei einem p-Wert unter 1E-150, was belegt, dass PCA informative Features ohne Overfitting richtig geordnet hat.
- Das Beispiel eines neuronalen Handelsnetzes mit etwa 100 Knoten hat eine Backtest-Sharpe-Ratio von 6.
- Im geführten Beispiel steigt die Trainingsrendite von 30 Prozent bei der Regel mit zwei Durchschnittsparametern auf 50 Prozent bei der Vier-Parameter-Regel, die zusätzlich Wilders Relative Strength Index nutzt.
- Die Testrendite steigt in demselben Beispiel von 15 Prozent auf 20 Prozent; bessere Testleistung der komplexeren Regel spricht dafür, dass die zusätzliche Komplexität weitere systematische Anteile des Marktverhaltens ausgenutzt hat.
- Weitere Komplexität wird ergänzt, bis die Leistung im Testsatz nachlässt; die optimale Regel ist dann die Regel der höchsten Komplexität, die im Testsatz am besten abgeschnitten hat.
- Eine Regel, deren Komplexitätswachstum vor diesem Testgipfel gestoppt wird, hat nicht alle gültigen Muster erfasst und heißt unterangepasst.
- Die Vier-Parameter-Regel verdiente in den Trainingsdaten 50 Prozent, die Zwei-Parameter-Vorgängerregel 30 Prozent.
- Ein neuronales Netz mit etwa 100 Knoten passt mindestens etwa 100 Parameter an die In-Sample-Daten an, kann eine Backtest-Sharpe-Ratio von 6 erzeugen und hat danach wenig oder keine Prognosekraft.
- Wer ein System auf einem Jahr Tagesdaten als Polynom 250. Ordnung schreibt, kann es theoretisch exakt an die Daten anpassen; auf ein anderes Jahr angewendet hätte es sehr wahrscheinlich katastrophale Ergebnisse.
- Colonel Leonard P. Ayres von der Cleveland Trust Company: die Aktienkurse erreichen gewöhnlich einen Boden, wenn der Anteil der betriebenen Hochöfen durch 60 Prozent der Gesamtzahl fällt, und einen Hochpunkt, wenn er im Aufschwung die Marke von 60 Prozent durchläuft. Bulletin der Cleveland Trust Company vom 15. Juli 1924, zitiert bei David F. Jordan, Practical Business Forecasting, S. 203, Anmerkung, New York 1927.
- Eine begleitende These von Ayres lautet, der Höchststand der Anleihekurse liege etwa 14 Monate nach dem Tief der Roheisenproduktion und der Höchststand der Aktienkurse etwa zwei Jahre nach diesem Tief. Pamphlet Business Recovery Following Depression, Cleveland Trust Company 1922, die Schlüsse sind auf S. 31 zusammengefasst.
- Diese einfache Hochofen-Regel steht stellvertretend für alle mechanischen Prognosesysteme.
- Im Beispiel der Kontrollillusion ist die kleine Änderung am Indikator nicht der Grund, dass die Strategie funktioniert, sondern die kleine Stichprobe, an die überangepasst wurde.
- Eine Strategie auf 20 oder sogar 100 Prozent Profitabilität zu tweaken, indem nur der gerade getestete Markt angepasst wird, ist Overfitting an diesen Markt.
- Der Parameter default_qty_value gleich 100000 verwandelte die MA-Cross-Strategie in eine Anzeige von 374.353,5 Prozent Nettogewinn.

## Unterschiedliche Quellenpositionen

- Manche Handelschulungen behaupten einen einzigen besten Einstellungssatz eines Indikators für die ganze Zeit; dem wird entgegengehalten, dass sich Marktvolatilität und Momentumzyklen ändern und die bisherigen Einstellungen dann deutlich weniger nützlich werden.
- Wer lehrt, ein Indikator und eine Einstellung erzeugten verlässlich Umkehren an Preishochs und -tiefs, lehrt nicht die Wahrheit eines erfahrenen und erfolgreichen Traders.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 20–39 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-002-p020-p039|S. 20–39]]
- Advances in Financial Machine Learning.pdf, S. 39–58 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-003-p039-p058|S. 39–58]]
- Advances in Financial Machine Learning.pdf, S. 115–134 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-007-p115-p134|S. 115–134]]
- Advances in Financial Machine Learning.pdf, S. 134–153 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-008-p134-p153|S. 134–153]]
- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 206–225 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-015-p206-p225|S. 206–225]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 58–77 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-004-p058-p077|S. 58–77]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 210–229 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-012-p210-p229|S. 210–229]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 267–286 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-015-p267-p286|S. 267–286]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 305–324 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-017-p305-p324|S. 305–324]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 457–476 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-025-p457-p476|S. 457–476]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-005-p077-p096|S. 77–96]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-012-p210-p229|S. 210–229]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 115–134 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-007-p115-p134|S. 115–134]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 742–761 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-040-p742-p761|S. 742–761]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 210–225 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-012-p210-p225|S. 210–225]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 319–338 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-021-p319-p338|S. 319–338]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 338–357 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-022-p338-p357|S. 338–357]]
- The New Trading For a Living.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-004-p058-p077|S. 58–77]]
- The New Trading For a Living.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-007-p115-p134|S. 115–134]]
- The New Trading For a Living.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-016-p286-p305|S. 286–305]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-002-p020-p039|S. 20–39]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 59–78 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-004-p059-p078|S. 59–78]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 411–430 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-024-p411-p430|S. 411–430]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 163–175 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-013-p163-p175|S. 163–175]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 229 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-022-p229-p229|S. 229]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 210–229 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-012-p210-p229|S. 210–229]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 229–248 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-013-p229-p248|S. 229–248]]

## Verwandte Themen

- Overspecification verweist im Glossar auf den Overfitting-Bias.
- Rauschen sind unvorhersagbare und nicht wiederholbare Muster aus Willkür und Unsicherheit, im Gegensatz zu Information, und wird oft mit Information verwechselt.
