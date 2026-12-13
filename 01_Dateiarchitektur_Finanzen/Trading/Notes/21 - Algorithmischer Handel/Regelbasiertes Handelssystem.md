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
aktualisiert: 2026-12-13
---

# Regelbasiertes Handelssystem


## Kurzdefinition

- Eine Investmentstrategie ist ein Algorithmus, der eine Marktunvollkommenheit behauptet, und die Handelsregel ist die Taktik für Ein- und Ausstieg.
- Eine Regel ist eine Funktion, die eine oder mehrere Informationseinheiten, die Eingabe, in eine empfohlene Marktposition verwandelt, etwa long, short oder neutral.
- Objektive Methoden heißen auch mechanische Handelsregeln oder Handelssysteme; in diesem Buch heißen alle objektiven Methoden einfach Regeln.
- Eine Methode ist genau dann objektiv, wenn sie als Computerprogramm eindeutige Marktpositionen long, short oder neutral erzeugen kann; alles, was sich nicht so reduzieren lässt, ist subjektiv.
- Eine künstliche Handelsregel ist ein computersimuliertes Handelssignal, dessen Genauigkeit, der Anteil richtiger Signale, experimentell gesetzt werden kann, sodass die erwartete Rendite bekannt ist.
- Eine Regel ist ein Eingabe-Ausgabe-Prozess. Sie verwandelt eine oder mehrere Zeitreihen in eine neue Zeitreihe aus +1 und −1, die Long- und Short-Positionen im gehandelten Markt, dem S&P 500, anzeigen.
- Ein Handelssystem ist ein Satz vollständig objektiver Regeln, die die genauen Einstiegs-, Stop-Loss- und Ausstiegspreise bestimmen.
- Systematisches Trading nutzt vordefinierte Regeln und Modelle, um ein gewünschtes Portfolio zu erzeugen, und findet Handelsgelegenheiten mit regelbasierten Modellen.
- Quantitatives Trading, auch algorithmisches Trading, handelt Wertpapiere strikt nach den Kauf- und Verkaufsentscheidungen von Computeralgorithmen.
- Die Algorithmen entwerfen und gegebenenfalls programmieren die Trader selbst, anhand der historischen Performance der kodierten Strategie, geprüft an historischen Finanzdaten.

## Kernaussagen

- Strategien können sehr unterschiedlich sein, während die Taktiken vergleichsweise einheitlich sind.
- Es gibt Dutzende Hedgefonds-Stile, und jeder Stil betreibt Dutzende eigener Strategien.
- Eine Position wird eröffnet, wenn das Signal der Strategie einen festgelegten Wert erreicht.
- Der Ausstieg wird oft durch ein Gewinnziel und einen Stop-Loss festgelegt.
- Die Handelsregel ist das Paar aus Stop-Schwelle und Gewinnschwelle.
- Die rohe Kalibrierung definiert alternative Paare, testet jedes historisch und wählt das Paar mit der höchsten Sharpe Ratio.
- Die bei der Auswahl maximierte Sharpe Ratio ist der mittlere Gewinn der Regel geteilt durch die Standardabweichung des Gewinns.
- Trotz des Bemühens, den Handelsprozess wissenschaftlich und regelbasiert zu machen, bleiben Bereiche, in denen subjektives Urteil wichtig ist.
- Dass manchmal Urteil nötig ist, macht quantitative Regeln nicht nutzlos und algorithmische Händler nicht weniger fähig als diskretionäre.
- Kahneman schreibt, Experten seien Algorithmen in jedem Bereich mit erheblicher Unsicherheit einheitlich unterlegen, vom Sieger von Fußballspielen bis zur Lebenserwartung von Krebspatienten.
- Man kann hoffen, dass der Finanzmarkt keine Ausnahme dieser Regel ist.
- Fondsmanager behalten eine aktive Rolle: Sie urteilen, ob die Modelle nach einem Strukturwandel noch gültig sind.
- Objektive Signalmethoden haben einen klaren Endpunkt, das nachfolgende Signal zum Schließen der Position, und der Gewinn oder Verlust wird vom Kaufsignal bis zu diesem Verkaufssignal gerechnet.
- Nur objektive Methoden erzeugen Signale ausschließlich aus Information, die zum jeweiligen Zeitpunkt bekannt war, und bewerten diese Signale objektiv.
- Vorhersageregeln, oft wissenschaftliche Gesetze genannt, sagen einen wiederkehrenden Prozess aus, etwa dass Ereignis A dazu neigt, Ereignis B vorherzusagen, und sie erklären nicht, warum das geschieht.
- Erklärende Theorien gehen weiter und sagen, warum B auf A zu folgen tendiert; Theorien der Behavioral Finance versuchen zu erklären, warum Finanzmärkte zeitweise nichtzufällig sind, und können erklären, warum bestimmte Methoden der technischen Analyse funktionieren können.
- Gesetze und Theorien unterscheiden sich in ihrer Reichweite: Eine Regel, die auf allen Märkten und allen Zeitskalen wirkt, hätte höheren wissenschaftlichen Rang als eine, die nur bei Kupfer-Futures auf Stundendaten funktioniert.
- In Wissenschaft und Geschäftswelt übernimmt eine neue Praktikergruppe, die Quants, einen wissenschaftlichen Ansatz, und einige der erfolgreichsten Hedgefonds nutzen Strategien, die sich wissenschaftliche technische Analyse nennen ließen.
- Objektive und subjektive Wahrnehmungen sind wesentlich verschieden: Objektive Beobachtungen lassen sich teilen und von anderen bestätigen, subjektive Deutungen und Gefühle nicht, und dieser Mangel allein disqualifiziert subjektive technische Analyse als legitime Erkenntnis.
- Beobachtungen müssen auf Zahlen gebracht werden, wenn sie rational und streng analysiert werden sollen; wer sein Tun nicht in mathematischen Begriffen beschreiben kann, betreibe nach der Mehrheit der Wissenschaftler keine Wissenschaft.
- Als Beispiel für neu zu etablierendes Wissen nennt der Text, dass eine TA-Regel wirksamer vorhersagt als ein zufällig erzeugtes Signal.
- Hat die TA-Regel Vorhersagekraft, dann sollte sie im Backtest Gewinne erzeugen; aus diesen Gewinnen folgt die Vorhersagekraft nicht.
- Ein profitabler Backtest kann ebenso damit verträglich sein, dass die Regel nur Glück hatte.
- Übernähme die Technische Analyse die wissenschaftliche Methode, wäre die wichtigste Folge die Beseitigung subjektiver Ansätze, weil sie nicht prüfbar, vor empirischer Herausforderung geschützt und damit bedeutungslose Aussagen ohne Information sind, schlimmer als falsch.
- Ihre Beseitigung machte die Technische Analyse zu einer vollständig objektiven Praxis.
- Subjektive Ansätze würden entweder in objektive Methoden umgewandelt oder aufgegeben.
- Gann-Linien, subjektive Divergenzen, Trendkanäle und viele subjektive Muster mögen gültige Aspekte des Marktverhaltens enthalten, doch in subjektiver Form bleibt dieses Wissen versagt.
- Die Umwandlung eines subjektiven Verfahrens in ein objektives ist nicht trivial; als Beispiel dient ein Algorithmus zur automatischen Erkennung von Schulter-Kopf-Schulter-Mustern.
- Wer subjektiv weiterarbeitet, sollte künftig nur falsifizierbare Prognosen abgeben, damit das Gelieferte gehaltvoll ist; gehaltvoll heißt hier nicht richtig, sondern dass der Wahrheitsgehalt an der nachfolgenden Marktaktion klar entscheidbar ist.
- Eine Prognose, die nicht klar macht, welche künftigen Ereignisse Vorhersagefehler sind, sagt im Kern, dass jedes Ergebnis eintreten kann.
- Die meisten subjektiven Marktaufrufe sind derzeit bedeutungslos, wahrscheinlich weder den Abnehmern noch den Analysten offensichtlich.
- Die Technische Analyse wird in vier Teilmengen geteilt: subjektive TA, objektive TA mit unbekannter statistischer Signifikanz, objektive TA ohne statistischen Wert und objektive TA mit statistischer Signifikanz.
- Subjektive TA sind Methoden, die sich nicht auf einen backtestbaren Algorithmus reduzieren lassen.
- Die zweite Teilmenge besteht aus objektiven Methoden von unbekanntem Wert: Sie sind objektiv und können gebacktestet sein, ihre Ergebnisse wurden aber nicht auf statistische Signifikanz geprüft.
- Die dritte Teilmenge, nutzlose TA, sind objektive Regeln, die umfassend gebacktestet und statistisch bewertet wurden und weder allein noch in Kombination mit anderen Methoden einen Mehrwert liefern.
- Die Mehrheit der objektiven TA-Methoden fällt vermutlich in diese dritte Teilmenge, weil Finanzmärkte wegen Komplexität und Zufall extrem schwer vorhersagbar sind und in allen Wissenschaften die meisten vorgeschlagenen Ideen nicht funktionieren.
- Fehlschläge werden typischerweise weder in der Laienpresse noch in wissenschaftlichen Zeitschriften berichtet; am wichtigsten ist ein Verfahren, das Methoden entfernt, die nicht funktionieren.
- Die vierte Teilmenge, nützliche TA, sind objektive Methoden mit statistisch signifikanten oder, besser, ökonomisch signifikanten Ergebnissen.
- Einige Regeln sind für sich nützlich; wegen Komplexität und Zufälligkeit der Märkte ist es wahrscheinlich, dass die meisten erst in Kombination mit anderen Regeln, als komplexe Regeln, einen Mehrwert liefern.
- Evidence-based Technical Analysis bezeichnet die dritte und vierte Teilmenge, also objektive TA, die gebacktestet und einer statistischen Analyse unterzogen wurde.
- Auf Währungen wurde der verhältnismäßig komplizierte Schulter-Kopf-Schulter-Algorithmus von einem viel einfacheren objektiven Zigzag-Signal deutlich übertroffen, und als bestätigendes oder widerlegendes Signal fügte das Muster keinen Wert hinzu.
- Informelle Datenanalyse kann gültiges Wissen aus Finanzmärkten nicht ziehen, weil Scheinmuster zahlreich und gültige Muster von Rauschen verhüllt sind; strenge statistische Verfahren sind dafür deutlich besser geeignet.
- Wenn die Technische Analyse ihre Ansprüche einlösen soll, muss sie auf einem wissenschaftlichen Vorgehen mit formaler statistischer Analyse ruhen.
- Ist eine Regel in einer Stichprobe historischer Daten profitabel gewesen, ist diese Stichprobenstatistik eine unbestreitbare Tatsache. Offen bleibt, ob die künftige Leistung wahrscheinlich profitabel ist, weil echte Vorhersagekraft vorliegt, oder unwahrscheinlich, weil die vergangenen Gewinne Zufall waren.
- Der Hypothesentest ist ein formales und strenges Schlussverfahren, das entscheidet, welche dieser Alternativen eher richtig ist, und kann damit helfen zu entscheiden, ob es rational wäre, die Regel künftig im echten Handel zu verwenden.
- Die Studien zu Regeln in Teil 2 verwenden die Schätzung als Ergänzung zu den Hypothesentests.
- Die Ausgaben einer Regel sind plus 1 für long und minus 1 für short.
- Die Rendite eines Tages ist das Produkt aus dieser Ausgabe und der Preisänderung des Marktes einen Tag voraus.
- Eine Rauschregel paart die Ausgaben zufällig mit den Preisänderungen und zerstört damit jede Vorhersagekraft.
- Die Nullhypothese lautet, die Regel habe keine Vorhersagekraft und ihre erwartete Rendite sei null oder kleiner; die Alternative behauptet eine erwartete Rendite größer als null.
- Die mittlere Rendite in der historischen Stichprobe ist eine unverzerrte Schätzung der mittleren Rendite in der unmittelbar praktischen Zukunft.
- Ein Fehler erster Art führt zum Einsatz einer wertlosen Regel und setzt Kapital einem Risiko ohne Ausgleichsaussicht aus; ein Fehler zweiter Art lässt eine nützliche Regel ungenutzt.
- Der Fehler erster Art wiegt schwerer, weil erschöpftes Kapital aus dem Spiel wirft, während verpasste Gelegenheiten nachkommen.
- Vor dem Bootstrap werden die Tagesrenditen der Regel nullzentriert, indem der mittlere Tagesertrag von jedem Tag abgezogen wird; das ist von der Trendbereinigung zu unterscheiden, die den mittleren täglichen Marktänderungssatz bereits auf null setzt.
- Die Spezifikationen einer Regel sind die mathematischen oder logischen Operationen auf einer oder mehreren Marktreihen, die daraus eine Zeitreihe von Positionen machen.
- Data Mining sucht die Spezifikationen mit der höchsten Leistung.
- Bei der Kreuzung zweier Durchschnitte kauft die Regel, wenn der kurze Durchschnitt den längeren nach oben kreuzt, und verkauft, wenn er ihn nach unten kreuzt; die Parameter sind die beiden Rückblickfenster.
- Trendfolge, einschließlich Kanalausbrüchen und Bändern um gleitende Durchschnitte, ist eine Klasse neben Mean-Reversion, Extremwertregeln, Divergenzregeln und Diffusionsregeln.
- Teil Zwei untersucht drei Themen, Trends, Extremwerte und Übergänge sowie Divergenz, jedes mit einer in Kapitel 8 definierten Regelform.
- Bei der Regelsuche bleibt die Komplexität, die Zahl der Parameter, fest, und einfache Regeln werden nicht zu komplexeren verbunden.
- Die Regelinduktion sucht die Komplexität mit der besten Leistung und lernt, Regeln mit logischen Operatoren oder mathematischen Funktionen zu verbinden.
- Der objektive Techniker sucht eine künftig profitable Regel; der Schluss von der Backtest-Kennzahl auf die erwartete Leistung ist der Kern der objektiven technischen Analyse.
- Unter ziemlich allgemeinen Bedingungen erhöht mehr gebacktestete Regeln die Chance, eine gute Regel zu finden.
- Noch vor einem Jahrzehnt begrenzten die Kosten das Data Mining auf Institutionen; Rechner, Software und Datenbanken machen es für Einzelne praktikabel.
- Scheitert die einzige geprüfte Regel, endet die Forschung; beim Data Mining wird die Regel verfeinert oder neu definiert, über Zehner, Hunderte, Tausende oder mehr Regeln.
- Die beobachtete Leistung einer Regel besteht aus echter Vorhersagekraft, falls vorhanden, und aus Zufall.
- Vorhersagekraft ist ein wiederkehrendes Merkmal des Marktverhaltens, das die Regel ausnutzt und das in der unmittelbar praktischen Zukunft anhalten sollte; der Zufallsanteil sollte das nicht.
- Selbst die wirksamsten Regeln der technischen Analyse haben relativ wenig Vorhersagekraft, weil Finanzmärkte komplex und hochgradig zufällig sind.
- Für eine Regel mit erwarteter Rendite null ist null die wahrscheinlichste Rendite, deutlich höhere oder niedrigere Renditen bleiben durch Glück oder Pech möglich.
- Glück auf einer wertlosen Regel erzeugt eine positive Rendite und kann wie ein Fund wirken; die Signale trafen die Marktschwankungen nur zufällig.
- Eine extrem hohe oder niedrige Durchschnittsrendite ist für eine einzelne Regel unwahrscheinlich und wird wahrscheinlicher, je mehr Regeln gebacktestet werden; der Data Miner wählt diese glückliche Regel.
- Die überlegene Regel mit der höchsten erwarteten Rendite wird nicht immer gewählt, weil eine schwächere Regel durch eine glückliche beobachtete Leistung gewinnen kann.
- Ist der Merit-Abstand zum nächsten Konkurrenten groß, weist die beste beobachtete Leistung verlässlicher auf die überlegene Regel; ist er klein, lässt die Überlappung eine erhebliche Chance, dass die schwächere gewählt wird.
- Von zwei oft unterstellten Leistungen eines Mehrfachvergleichs trifft zu, dass die Regel mit der besten beobachteten Leistung künftig am ehesten die beste ist, sofern viele Beobachtungen eingehen; eine verlässliche Schätzung ihrer künftigen Leistung liefert er bei Backtests der technischen Analyse nicht.
- White zeigt, dass die Wahrscheinlichkeit gegen 1 geht, dass die Regel mit der höchsten erwarteten Rendite die beste beobachtete Leistung hat, wenn die Stichprobengröße gegen unendlich geht.
- Experimente später im Kapitel zeigen außerdem, dass die Regel mit der höchsten beobachteten Leistung bei genügend Beobachtungen eine höhere erwartete Rendite hat als eine zufällig gezogene Regel.
- Wo Zufall das Ergebnis kaum beeinflusst, wie beim Vomblattspiel um eine erste Geige, sagt die vergangene Leistung die künftige voraus, und selbst ein unglücklicher besserer Kandidat schlägt einen glücklichen schwächeren, weil die Verteilungen sich nicht überlappen.
- Die Performancehistorien dieser Regeln bestehen aus Monatsrenditen, und die erwartete Rendite wird über die Wahrscheinlichkeit eines profitablen Monats gesteuert.
- Wird nur eine Regel gebacktestet, gibt es kein Data Mining und keinen Data-Mining-Bias.
- Beim Optimieren einer Crossover-Regel aus zwei gleitenden Durchschnitten unterscheiden sich die Regeln nur in der Tageszahl des kurzfristigen und des langfristigen Durchschnitts; 26 und 55 Tage sind mit 27 und 55 hoch korreliert.
- Im Walk-Forward heißt der In-Sample-Abschnitt Trainingsdatensatz, weil dort die besten Parameterwerte der Regel gelernt werden, und der Out-of-Sample-Abschnitt Testdatensatz, weil die gelernten Parameter dort auf Performance geprüft werden.
- In jeder neuen Realisierung des Datenfensters kann eine neue Regel formuliert werden.
- Hsu und Kuan fanden adaptive Handelsregeln, von ihnen Lernstrategien genannt, in einem Test von über 36.000 objektiven Regeln wirksam.
- Die Verwandlung ist durch einen oder mehrere mathematische, logische oder Zeitreihen-Operatoren definiert, die auf die Eingabe-Zeitreihen angewendet werden. Eine Regel ist also durch eine Menge von Operationen definiert.
- Die Fallstudie testet 6402 einzelne Regeln aus drei Themen. Trendregeln erzeugen Long und Short anhand des aktuellen Trends der untersuchten Reihe. Extrem- und Übergangsregeln erzeugen Long und Short, wenn die Reihe ein extremes Hoch oder Tief erreicht oder zwischen Extremwerten wechselt.
- Divergenzregeln erzeugen Signale, wenn der S&P-500-Index in die eine Richtung trendet, während eine begleitende Datenreihe in die andere trendet.
- Die Regeln nutzen mehrere geläufige Analysemethoden, darunter gleitende Durchschnitte, Kanalausbrüche und Stochastics, die der Text Kanalnormierung nennt.
- Um den Umfang handhabbar zu halten, wurden nur einzelne Regeln getestet. Komplexe Regeln aus der Verbindung von zwei oder mehr Einzelregeln mit mathematischen oder logischen Operatoren wurden nicht betrachtet.
- Das ist aus zwei Gründen nachteilig. Wenige Praktiker verlassen sich auf eine einzelne Regel, und komplexe Regeln nutzen Informationssynergien. Mindestens eine Studie zeigt gute Performance komplexer Regeln, selbst wenn die einfachen Bestandteile einzeln unprofitabel sind. Intuitives Kombinieren ist extrem schwierig, automatisierte Verfahren existieren.
- Die Performancestatistik ist die durchschnittliche Rendite jeder Regel über 1980 bis 2005 auf trendbereinigten S&P-500-Daten. Die Trendbereinigung setzt die durchschnittliche tägliche Preisänderung auf null und entfernt den Effekt eines Long- oder Short-Bias.
- Ist die Long-Bedingung schwerer zu erfüllen als die Short-Bedingung, verbringt die Regel die meiste Zeit short. Auf Daten mit positiver durchschnittlicher Tagesänderung würde ihre Durchschnittsrendite bestraft, ohne dass diese Strafe ihre Vorhersagekraft misst.
- Die Nullhypothese der Fallstudie lautet, keine der 6402 Regeln habe Vorhersagekraft. Das Signifikanzniveau für die Verwerfung ist 5 Prozent.
- Manche Regeln nutzen rohe Zeitreihen, die vor der Positionslogik nicht transformiert werden, etwa den S&P-500-Schluss. Andere nutzen Indikatoren, etwa den Negative Volume Index aus S&P-500-Schluss und gesamtem täglichem NYSE-Volumen.
- Bei wiederkehrenden Prognoseproblemen sind subjektive Prognosen über viele Felder selten besser als Prognosen auf Basis selbst einfacher statistischer Regeln.
- Ein wiederkehrendes Prognoseproblem ist eines, bei dem dieselbe Art von Prognose wiederholt auf einem ähnlichen Informationssatz zu stellen ist. Technische Analyse ist ein solches Problem.
- Ist die Beziehung komplex und umfasst sie mehr als nur wenige Faktoren, steht der Entscheider vor einem konfiguralen Denkproblem, das die menschlichen Grenzen übersteigt, und der subjektive Experte fällt auf Intuition zurück.
- Meehls Metaanalyse von 1954 über 20 Studien fand in jedem Fall, dass das statistische Modell genauere Prognosen lieferte oder beide Methoden gleichauf lagen.
- Die von Meehl zusammengefassten Studien betrafen Studienerfolg, die Wahrscheinlichkeit erneuter Straffälligkeit und die Ergebnisse von Elektroschocktherapie.
- Sawyers Metaanalyse von 45 Studien fand keine einzige Studie, in der das klinische Globalurteil der statistischen Prognose, von Sawyer mechanische Kombination genannt, überlegen war.
- Das galt auch in Studien, in denen der menschliche Experte Zugang zu Information hatte, die das statistische Modell nicht berücksichtigte.
- Die Studienleistung von 37.500 Matrosen in einer Marineausbildung wurde durch ein Modell auf Testwerten genauer vorhergesagt als durch Urteiler, die die Testwerte hatten und persönliche Interviews geführt hatten.
- Die Urteiler gaben der nuancierten Information aus den Interviews zu viel Gewicht und den objektiv messbaren Fakten zu wenig.
- Bei Camerer waren die subjektiven Expertenurteile am ungenauesten und das lineare Regressionsmodell am genauesten. Die mittlere Korrelation betrug 0,64 für das Modell und 0,33 für die Experten.
- Im Informationsgehalt, gemessen am quadrierten Korrelationskoeffizienten, waren die Modellprognosen im Mittel 3,76-mal so informativ wie die der Experten.
- Bei der Prognose der Gewalttendenz neu aufgenommener männlicher psychiatrischer Patienten aus 19 Eingaben lag 1983 die mittlere Expertenkorrelation bei 0,12, der beste Experte bei 0,36 und ein lineares Modell auf denselben Eingaben bei 0,82, nahezu 50-mal informativer.
- Meehl schloss 1986, dass bei damals gegen 90 und inzwischen mehr als 150 Untersuchungen, von Fußballspielausgängen bis zur Leberdiagnose, kaum ein halbes Dutzend Studien auch nur eine schwache Tendenz zugunsten des Klinikers zeigt.
- Grove und Meehl fanden 1996 über 136 Studien, dass die Regeln in 96 Prozent der Studien die Experten übertrafen oder ihnen gleichkamen.
- Swets, Monahan und Dawes verglichen 2000 subjektives Expertenurteil, statistische Regeln und eine Kombination, in der der Experte die Ausgabe der statistischen Regel abändert. Weiter allein subjektiv zu urteilen sei nicht nur prognostisch falsch, sondern vielleicht auch ethisch falsch.
- Tetlock findet den subjektiven Stil des Fuchses den anderen menschlichen Stilen überlegen, zeigt aber, dass alle menschlichen Prognosen gegenüber formalen Modellen verblassen.
- Formale Modelle auf verallgemeinerten autoregressiven verteilten Lags übertreffen menschliche Experten in der zweidimensionalen Bewertung aus Diskrimination und Kalibrierung deutlich.
- Cowles zeigte, dass von 1902 bis 1929 die Hälfte der Prognosen von Hamilton, dem Herausgeber des Wall Street Journal, zur Richtungsänderung falsch war. Auch 20 Versicherungen, 16 Finanzdienste und 24 Finanzpublikationen hatten unscheinbare Ergebnisse.
- In einer Hulbert-Studie wurden 57 Newsletter von August 1987 bis August 1998 verfolgt. Weniger als 10 Prozent schlugen die zusammengesetzte Rendite des Wilshire 5000.
- Die Dual-Time-Frame-Momentum-Strategie ist ein vollständig objektiver Ansatz, um Trade-Setups als einen Teil eines umfassenden Tradingplans zu identifizieren.
- Dieser Teil des Tradingplans hat vollständig objektive Regeln, unabhängig davon, welcher Indikator verwendet wird.
- Zuerst wird definiert, was bei dem gewählten Indikator eine Momentumumkehr ist.
- Hat der Indikator Overbought- oder Oversold-Zonen, werden sie anhand seines typischen Verhaltens bei Momentumänderungen in die Regeln aufgenommen.
- Die Setups sind keine Ausführungssignale, sondern objektive Bedingungen, die erfüllt sein müssen, um einen Trade zu erwägen.
- Zur Momentumlage und zu ihrer Verwendung für konkrete Handelsentscheidungen gibt es keine Interpretation.
- Die Regeln gelten für jedes Paar von Zeitebenen, von Wochen- und Tagesdaten bis zu 15-Minuten- und 5-Minuten-Daten.
- Es wird nie ein eigener Momentumsatz für Bullen-, Bären- oder Seitwärtsmarkt oder für volatile und ruhige Märkte aufgestellt, weil die vorausliegende Marktart unbekannt ist.
- Indikator und Einstellungssatz werden beibehalten, bis ein sehr zwingender Grund zur Änderung vorliegt.
- Der Glossartext formuliert den Satz „You can't buy success.“.
- Nach Kenntnis des Autors ist kein verkauftes Handelssystem im Echtzeithandel über die Zeit durchgehend profitabel gewesen.
- Statt ein System zu kaufen, sollen die Systemkosten und das Handelskonto an eine Wohltätigkeitsorganisation der eigenen Wahl gegeben werden.
- Die lineare Mean-Reversion-Regel wird auf den 12-Monats-Kalenderspread von CL und auf VX-Kalenderspreads angewendet.
- Beim VX-Spread nutzt die Regel das Verhältnis Back zu Front und einen Lookback von 15 Tagen für Durchschnitt und Standardabweichung.
- Die ES-VX-Regel shortet das aus der Preisregression gebaute Portfolio, sobald der Wert um eine Residual-Standardabweichung des Trainingssets abweicht.
- Eine weitere Regel auf VX gegen ES stützt sich nicht auf die Mean Reversion dieses Spreads und wird als Momentum-Strategie im nächsten Kapitel behandelt.
- Die beschriebenen Strategien sind Illustrationen von Technik und Prinzip, keine Rezepte und keine schrittweise Implementierung, und sie sind nicht garantiert frei von den Fallstricken aus Kapitel 1.
- Der Prozess bildet eine Hypothese als quantitatives Modell ab und prüft sie an neuen, ungesehenen Daten; scheitert sie, werden Gründe gesucht und das Modell angepasst, statt blind Regeln zu häufen.
- Einfache lineare Regeln werden bevorzugt, sobald die Marktunvollkommenheit verstanden ist, etwa Regression zum Mittel, Rollrenditen oder das Schluss-Rebalancing gehebelter ETFs.
- Trotz des regelbasierten Anspruchs bleibt subjektives Urteil nötig, etwa ob vor einem großen Ereignis der Hebel gesenkt oder das Modell abgeschaltet wird und ob Kelly über das Gesamtportfolio oder je Strategie gilt.
- Dass Urteil nötig bleibt, macht Regeln nicht nutzlos: Kahneman zufolge sind Experten Algorithmen in unsicheren Bereichen einheitlich unterlegen, und der Finanzmarkt sei hoffentlich keine Ausnahme.
- Auch eine automatische Strategie verlangt weiter die Beurteilung, ob die Modelle nach einem Regimewechsel noch gültig sind.
- Grove et al. (2000) fanden in 136 Studien, dass 64 klar für das einfache Quant-Modell sprachen, 64 ungefähr gleich lagen und nur acht für das menschliche Urteil; in diesen acht hatten die Menschen mehr Information als das Modell.
- Über diese Studien lag die durchschnittliche Trefferquote der Fachleute bei 66,5 Prozent und die der Quant-Modelle bei 73,2 Prozent.
- Der Schlüssel der Modellleistung ist eine bekannte Fehlerrate, während die eigenen Fehlerraten unbekannt sind.
- Die häufigste Antwort auf die Befunde ist, Quant als Input zu nutzen und das Modell bei Bedarf zu übersteuern; die Evidenz zeigt die Modelle eher als Decke denn als Boden für das Verhalten.
- Leli und Filskov (1981): Eine einfache Regel erkannte 83 Prozent neuer Fälle; unerfahrene Profis lagen bei 63 Prozent, erfahrene bei 58 Prozent, und selbst mit der Modellausgabe nur bei 68 Prozent beziehungsweise 75 Prozent.
- Chris Snijders untersuchte Einkaufsmanager in 300 Organisationen: Die Urteile von Profis sind bestenfalls dürftig und nicht besser als die weniger Erfahrener oder von Amateuren, und weder allgemeines noch spezifisches Humankapital beeinflusst die Leistung.
- Eine einfache Formel schlägt bei Snijders den durchschnittlichen und den überdurchschnittlichen Manager, selbst wenn sie nur die halbe Information des Managers hat.
- Ashenfelter et al. (1995) erklären mit einer Gleichung aus vier Faktoren, dem Alter des Jahrgangs, der Durchschnittstemperatur von April bis September, dem Regen im September und August und dem Regen von Oktober bis März, 83 Prozent der Preisvariation von Bordeaux-Weinen.
- Junge Weine sind relativ zu Wetter und Preis alter Weine meist überteuert; mit der Reife konvergieren die Preise zur Gleichung, schlechte Jahrgänge sind jung zu teuer, und gute Jahrgänge können zu billig sein.
- Dawes (1989) berichtet, dass die Interviewränge der University of Texas die späteren Medizinstudenten nicht trennten: DeVaul und Kollegen fanden zu keinem Zeitpunkt einen Unterschied, und 82 Prozent jeder Gruppe erhielten den MD.
- LSV und Fuller & Thaler nutzen einen ausdrücklich quantitativen Prozess; mit nur einer Ausnahme haben ihre Fonds seit Auflegung sehr signifikantes positives Alpha geliefert.
- Montier stellt klar, dass diese Fonds Quant-Überlegenheit nicht beweisen, weil dafür eine viel größere Stichprobe nötig wäre.
- Meehl schreibt, keine Kontroverse der Sozialwissenschaft zeige eine so große und qualitativ vielfältige Studienlage so einheitlich in dieselbe Richtung, von Football-Ergebnissen bis zur Leberdiagnose, und kaum ein halbes Dutzend Studien zeige auch nur eine schwache Tendenz zugunsten des Klinikers.
- Quant-Investing bleibt nach Montier voraussichtlich eine Randaktivität, weil die Furcht vor technologischer Arbeitslosigkeit, die Trägheit großer Häuser und die schwerere Verkäuflichkeit eines als Black Box gescholtenen Modells dagegen stehen.
- Yaniv und Kleinberger (2000): Statt die eigene Schätzung und den Rat gleich zu gewichten, legten die Teilnehmer 71 Prozent Gewicht auf die eigene Antwort und in mehr als der Hälfte der Durchgänge 90 bis 100 Prozent.
- In einigen Feldern sind Quant-Modelle akzeptierter geworden; Abbildung 22.5 zeigt die Zahl der US-Bundesstaaten, in denen die Bewährungsentscheidung ein quantitatives Prognoseinstrument einbezieht.
- Es ist schwer, sich einzugestehen, dass eine einfache Regel einen leicht outperformen kann; alle meinen, Aktien oder Anlageklassen besser wählen zu können als eine Regel oder ein Modell, und die Evidenz stützt diese Sicht nicht.
- Statt einer einfachen Regel, etwa die untersten 20 Prozent des MSCI-Universums nach dem KGV zu kaufen, verlassen sich Anleger lieber auf ihre Fähigkeiten der Aktienauswahl.
- Graham: In 44 Jahren Wall Street hat er nie verlässliche Berechnungen von Aktienwerten gesehen, die über einfache Arithmetik oder die elementarste Algebra hinausgingen.
- Höhere Analysis ist für Graham ein Warnsignal, dass Theorie an die Stelle von Erfahrung gesetzt wird und die Spekulation den trügerischen Anstrich von Anlage erhält.
- Graham: Es braucht keinen Genius, um ein erfolgreicher Value-Analyst zu sein, sondern erstens leidlich gute Intelligenz, zweitens solide Arbeitsprinzipien und drittens und am wichtigsten Festigkeit des Charakters.
- Psychologen finden, dass aktuelle Absichten bei der Vorhersage des eigenen künftigen Verhaltens massiv übergewichtet werden; die Wahrscheinlichkeit, eine angekündigte Value-Regel wirklich zu befolgen, liegt weit unter dem, was man glauben möchte.
- Eine solche Value-Regel, der Kauf der 20 Prozent mit den niedrigsten KGV, hätte global 6 Prozent pro Jahr Outperformance geliefert und vermeidet die Abhängigkeit von Analystenprognosen.
- Der Kauf der obersten 20 Prozent nach trailing PE hätte seit 1975 fast 6 Prozent pro Jahr Underperformance geliefert.
- Es ist schwer einzugestehen, dass eine einfache Regel einen leicht schlägt; die Evidenz stützt die Ansicht nicht, man könne besser auswählen als die Regel.
- Einfachen Regeln und Verfahren zu folgen ist kein großer Spaß, und wer den Spielinstinkt hat, zahlt dafür nach Keynes den entsprechenden Zoll.
- Samuelson: Investieren sollte langweilig sein wie Farbe, die trocknet, oder Gras, das wächst.
- Koehler und Poon (2006): Aktuelle Absichten wirken überstark auf die Vorhersage des Verhaltens, nicht auf das Verhalten; die Wahrscheinlichkeit, die angekündigte Regel wirklich zu befolgen, ist gering.
- Value-Investieren ist das Eingeständnis der eigenen Grenzen und bietet durch den Kauf billiger Aktien eine Sicherheitsmarge gegen Fehler.
- Die strategische Aktienquote wird an die Bewertung gekoppelt statt als feste Long-Run-Vorgabe der Treuhänder im Mandat festgeschrieben. Im obersten KGV-Quartil beträgt das varianzminimale Aktiengewicht 30 Prozent, im untersten 55 Prozent.
- Das taktische Allokationsmodell, bezogen auf Global Equity Strategy vom 23. April 2003, erzeugte in den dismal years 1964 bis 1982 reale Renditen von 4,5 Prozent pro Jahr gegen kaum 1 Prozent bei Buy-and-hold und mit deutlich geringerer Volatilität.
- Die Strategien der dismal years kaufen Aktien unter benannten Bedingungsgruppen: Value und Momentum unter I, II und III, nur Value unter I und II, nur Momentum unter I und III, Buy-and-hold unter I, II, III und IV.
- Einfache statistische Modelle schlagen sogenannte Experten in so verschiedenen Feldern wie Baseball, Weinpreisen, medizinischer Diagnose, Hochschulzulassung und Rückfallprognose. Für Finanzmärkte gibt es keinen Grund, das anders zu erwarten.
- Grove et al. sichteten über 130 Arbeiten. Nur acht sprachen für das menschliche Urteil, und in allen acht hatten die Menschen Information, die dem Modell fehlte. Bei gleicher Information waren die Modelle deutlich besser. Die mittlere Genauigkeit betrug 66,5 Prozent bei Menschen und 73,2 Prozent bei den Modellen.
- Goldberg (1968) bildete aus zehn MMPI-Scores eine einfache Formel auf mehr als 1000 Patienten. Außer Stichprobe lag sie bei rund 70 Prozent und schlug erfahrene wie unerfahrene Kliniker, auch dann, wenn diese die Vorhersage der Regel als Eingabe bekamen.
- Leli und Filskov (1981) erkannten mit einer einfachen Regel auf Standardtests 83 Prozent neuer Fälle. Unerfahrene lagen bei 63 Prozent, erfahrene bei 58 Prozent, mit Modellausgabe bei 68 und 75 Prozent. Die Verbesserung hing davon ab, wie stark das Modell genutzt wurde.
- Das Modell ist eine Decke der Leistung und kein Boden, auf den geschickte Nutzer qualitativ aufsetzen. Montier fragt, ob Fondsmanager aus der Liste eines Quant-Modells, etwa zur Little-Book-Strategie, nur die Titel herauspicken, die sie mögen, so wie die Psychologen die Goldberg-Regel nur selektiv als Eingabe nutzten.
- Über die Hälfte der US-Bundesstaaten nutzt ein quantitatives Modell bei Bewährungsentscheidungen für Verurteilte.
- Quantitative Forschung wandelte Momentum von einem diskretionären in einen regelbasierten Ansatz und mindert damit Verhaltensverzerrung und emotionale Fehlentscheidungen.
- Levy prägte relative strength für den systematischen quantitativen Stil; die Verwechslung mit diskretionärem Momentum besteht bis heute, und Levys Begriff beschreibt das regelbasierte Vorgehen genauer.
- Cowles und Jones lieferten 1937 die erste wirklich wissenschaftliche veröffentlichte Momentum-Studie, per Hand für 1920 bis 1935; Levy lieferte 1967 die erste computerbasierte Studie, zunächst über fünf Jahre und 625 NYSE-Aktien.
- Bernhardt und Gartley waren frühe Pioniere quantitativer, regelbasierter Momentum-Strategien; Gartley führte 1935 trendfolgende gleitende Durchschnitte ein.
- DWA führte 2007 das erste öffentlich verfügbare systematische Momentum-Programm ein.
- Für die meisten Anleger ist ein disziplinierter, regelbasierter Ansatz vorzuziehen, wie ihn dieses Buch vorstellt.
- Privatanleger reagieren überemotional auf Marktvolatilität, halten hochvolatile Lotterieaktien und unterdiversifizierte Portfolios, sind überkonfident, handeln zu viel und sind informational im Nachteil.
- Smart Beta ist ein Sammelbegriff für regelbasierte Strategien, die nicht die üblichen Kapitalisierungsgewichte verwenden.
- Marshall, Cahan und Cahan (2008) fanden über 7.000 quantitative Timing-Regeln auf 15 Rohstoffmärkten von 1984 bis 2005 nach Bootstrap und Data-Snooping-Bereinigung für sich genommen nicht profitabel.
- Managed Futures nutzen typischerweise Trendfolgemethoden und sind auf der Long- und der Short-Seite der Rohstoff-Futures aktiv.
- Vordefinierte Faktoren führen zum Kauf oder Verkauf eines bestimmten Assets.
- Diskretionärer Makro lässt Raum für menschliche Emotion und kann deshalb oft weniger Risikokontrolle haben; das Vordefinieren von Regeln, Maß und Risiko nimmt die Emotion aus der Gleichung.
- Die Modelle sind typischerweise computergestützt, und die Strategien werden streng gebacktestet, um Performance zu optimieren, Sharpe Ratios zu maximieren und Drawdowns zu minimieren.
- Systematisches Trading hat weniger Variablen und bietet mehr Risikokontrolle als diskretionäres Trading.
- Nach Cliff Asness in How I Became a Quant sind Quants Data Miner und haben große Vorteile bei Produktdesign und Risikokontrolle, etwa Marktneutralität und die Trennung von Alpha und Beta; die Nachteile sind die Grenzen, die der LTCM-Kollaps zeigt, und das Fahren mit dem Rückspiegel.
- Systematische Makrostrategien sind das am schnellsten wachsende Teilsegment im Makro.
- Expected Returns von Antti Ilmanen ist die genannte Quelle für den Hintergrund systematischen Makros.
- Zuerst werden die Assetgruppen bestimmt, dann die Stile Value, Carry, Trend und Fundamentals, dann Risikofaktoren wie Handelskosten und Tail Risks; man beginnt beim ersten Asset, legt die Strategien darüber und dann die Risikofaktoren.
- Die vier Assets in diesem Buch sind Währungen, Aktien, Festzins und Rohstoffe, und einsetzbar sind directional und relative value.
- Die Summe der vier Stile auf einem Asset ist 100 Prozent.
- Relative Value ist über die Zeit wünschenswerter, braucht aber größeren Hebel und größere Positionsgrößen als Directional-Trades.
- Systematisches Trading kann relative und direktionale Trades zugleich enthalten.
- Eine Strategie aus der technischen Analyse kann Teil eines quantitativen Systems sein, wenn sie sich vollständig als Computerprogramm kodieren lässt.
- Charttechniken wie die Suche nach einer Kopf-Schulter-Formation bleiben draußen, wenn sie subjektiv und nicht quantifizierbar sind.
- Viele quantitative Systeme verarbeiten Fundamentaldaten, darunter Umsatz, Cashflow und das Verhältnis von Schulden zu Eigenkapital.
- Beim Vergleich der aktuellen Unternehmensleistung mit Wettbewerbern oder mit der eigenen Historie ist der Computer oft ebenso gut wie menschliche Analysten und kann Tausende Firmen gleichzeitig prüfen.
- Fortgeschrittene Systeme können Nachrichten als Input nutzen, indem ein Computer Berichte einliest und ungefähr versteht.
- Information, die sich in Bits und Bytes fassen lässt, die der Computer versteht, kann Teil des quantitativen Tradings sein.
- Die intelligenteren Chartschüler geben zu, dass sich keine Verfahrensregeln aufstellen lassen, deren automatisches Befolgen Erfolg sichert. Marktprognose ist für sie eine Kunst aus Talent, Urteil, Intuition und anderen persönlichen Eigenschaften.
- Daraus folgt in der Wall Street die Neigung zu einem zusammengesetzten Ansatz: ein sehr gründliches Studium der Marktperformance wird vor den allgemeinen wirtschaftlichen Hintergrund gestellt, und das Ganze wird mit erfahrenem Urteil bewertet.
- Die zweite Art mechanischer Prognose baut Indizes wirtschaftlicher Faktoren, etwa Geldzinsen, Waggonladungen und Stahlproduktion, und leitet bevorstehende Marktänderungen aus einer jüngsten Änderung dieser Indizes ab. Werden die Indizes gezeichnet, nimmt die Prognose die Form des Chartlesens an.
- Die Plausibilität des Chartlesens kommt nach Graham weitgehend von der Spielmaxime, Verluste kurz zu schneiden und Gewinne laufen zu lassen. Sie verhindert gewöhnlich plötzliche große Verluste und erlaubt manchmal einen großen Gewinn. Das Ergebnis ist eher besser als das planlose Folgen von Markttipps.
- Die Kardinalregel, Verluste zu kürzen und Gewinne zu sichern, indem man bei einsetzendem Rückgang verkauft, führt zum regen Handel. Die Kosten von Kauf und Verkauf werden dadurch in der Summe stark nachteilig. Geschäfte aus der Wertpapieranalyse sind gewöhnlich vom Anlagetyp und brauchen diesen Handel nicht.
- Die einfachen Regeln, die zuerst in den späten 1980er-Jahren angewandt wurden, waren wirksam; ihr statistischer Gehalt beschränkte sich auf die Messung der Variationsspanne, ohne Verteilungsuntersuchung, Modellformulierung, Schätzung, Fehleranalyse oder Prognose, bevor die Beobachtung ausgebeutet wurde.
- Verteilung, Modell, Schätzung, Fehleranalyse und Prognose folgten, nachdem die Gewinne sich häuften; zusammen mit Handelserfahrung an historischen Daten ergaben sie Einsicht in die Feinheiten der ausgenutzten Kursbewegungen und in die Marktkräfte der wiederkehrenden Gelegenheiten.
- Kapitel 3 erweitert die Modellierung von einfachen Beobachtungsregeln für Paare auf formale statistische Modelle für allgemeinere Portfolios.
- Mehrere gängige Zeitreihenmodelle werden beschrieben; der Schwerpunkt liegt auf gewichteten gleitenden Durchschnitten am einen Ende der Komplexität und auf der Faktorenanalyse am anderen.
- Volatilitätsmodellierung und stochastische Resonanz werden in Kapitel 3 und Kapitel 6 gesondert behandelt; sonst geht die Diskussion im Prozess der Mittelprognose auf.
- Der Satz aus Kapitel 4 beleuchtet, wie häufig Preisbewegungen vorkommen, die sich mit diesen einfachen Regeln ausbeuten lassen, und dient der Prüfung, ob Ergebnisse aus der Brillanz des Modellierers stammen oder aus längst öffentlicher struktureller Dynamik.
- Computerprogramme verwalten nach Kapitel 10 über 60 Prozent der US-Aktiengeschäfte untereinander, und zum großen Teil haben die Algorithmen die Marktvolatilität aufgezehrt.
- Der Handel ist von der NYSE-Parkettfläche auf interne Börsen gewandert, in Gestalt von Computeralgorithmen großer Brokerhäuser und Investmentbanken; der Wandel ist langsam, massiv und nicht aufzuhalten.
- Eine strukturelle Folge, gespeist auch vom technischen Fortschritt der Kreditmärkte und von ETFs, ist die Neubildung von Preisverhaltensmustern durch das Zusammenwirken von Computeralgorithmen als Agenten der Aktiengeschäfte; zugleich ändern sich SEC-Vorschriften und NYSE-Regeln.
- Modelle können nützlich sein, auch wenn sie falsch sind; die Struktur der Fehler, also der Abweichungen zwischen Beobachtung und Modellprognose, zeigt die Art des Falschseins, und den Nutzen eines Modells zu erhalten ist ein Thema des Buches.
- Pole spricht absichtlich von Regeln und nicht von einem Modell: es wird kein Prozess zur Erklärung des Verhaltens ausgearbeitet, sondern nur auffällige Muster beschrieben. Die frühen Regeln waren mehrere Jahre außerordentlich profitabel.
- Regel 1 für den CAL-AMR-Spread von minus 2 bis 6 Dollar: bei 4 Dollar die Spread-Wette eingehen und bei 0 Dollar auflösen. Daraus entsteht in den Jahren 2002 und 2003 ein einziger Trade.
- Regel 2 ersetzt das Auflösen durch die Umkehr der Positionen, nach Art des Turtle Trade. Eine Position wird immer gehalten, auf steigenden Spread aus der Tiefe oder fallenden Spread aus der Höhe, mit mehr Trades und mehr Gewinn ohne Mehrarbeit.
- Regel 3 legt einen zweiten, gestuften Einstieg: eine weitere Wette, wenn der Spread 6 Dollar erreicht. Die doppelten Schrumpfungswetten steigern den Gewinn um 150 Prozent; die Umkehrwette von Regel 2 bleibt unverändert, und 2003 wurde die Position ins Jahr 2004 getragen.
- Der Begriff Statistical Arbitrage wurde Anfang der 1990er-Jahre geprägt, als die eingesetzten Modelle technischer wurden und Paarhandel als Bezeichnung nicht mehr genügte.
- Die Verfahren reichen vom einfachen Paarschema bis zu dynamischen nichtlinearen Modellen mit neuronalen Netzen, Wavelets und Fraktalen; viele Mustertechniken aus Statistik, Physik und Mathematik wurden erprobt und aufgegeben.
- Algorithmen haben keine Emotionen. Der algorithmische Handel beschleunigt sich, Werkzeuge bieten inzwischen mehr als 20 Anbieter an. Beginnend mit Goldman Sachs Ende 2006 kamen mindestens zwei Angebote einer allgemeinen Hedgefonds-Nachbildung auf algorithmischem Weg an den Markt.
- Elektronische Börsen haben die meisten von Menschen besetzten Handelsplätze der Welt bereits verdrängt.
- Kapitel 11 beschreibt die Statistical Arbitrage als Phoenix aus dem Feuer der technischen Entwicklung des algorithmischen Handels. Neue, anhaltende Muster der Aktienpreisdynamik entstehen. Der in Kapitel 11 für 2005 entworfene Aufschwung ist eingetreten: seit mindestens Anfang 2006 steigt die Leistung der Praktiker, die die Änderungen 2003 bis 2005 durchgehalten haben, und neben neuen Mustern relativer Aktienpreise haben auch alte wieder Kraft.
- Die Black Box von Morgan Stanley, 1985 unter Tartaglia gebaut, kaufte und verkaufte Aktien in Paaren. Die SEC sah darin früh ein Mittel, ungewöhnliche und möglicherweise illegale Preisbewegungen zu markieren, noch vor neuronalen Netzen.
- Algorithmen sind formelhaft, stumpfsinnig konsistent und einfallslos, während die meisten Händler inkonsistent und ihren Modellen untreu sind.
- Bei vielen algorithmischen Interaktionen können emergente Verhaltensweisen entstehen, die aus der Analyse der einzelnen Interaktion von Algorithmus zu Algorithmus nicht vorhersagbar sind.
- Die Interaktion von Algorithmus zu Algorithmus und die wachsende Verwendung von Handelsalgorithmen anstelle direkten menschlichen Handelns sind beobachtete Tatsachen.
- Die bislang beste Regel für das Ende einer Katastrophenwette kombiniert die Dauer und die Größe der katastrophischen Bewegung.
- Eine Wette wird erst gemacht, wenn die prognostizierte Rendite eine festgelegte Mindestrendite, die Hurdle, erreicht.
- Bei erhöhtem allgemeinem Risiko, gezeigt durch gestiegene Volatilität, wird diese Hurdle angehoben; die Regel gilt breit, wenn die Variation allgemein steigt und nicht auf bestimmte Sektoren oder Aktien fokussiert ist.
- Länger in einem lokalen Trend zu warten ist ein Dauerkriterium statt eines Kriteriums der erwarteten Rendite.
- Algorithmen werden von Menschen entworfen und kodiert, deshalb steckt die Regel, auf einen deutlichen Rückgang zu warten, in ihrem Verhalten, auch ohne dass sie Furcht haben.

## Funktionsweise

- Der numerische Weg schätzt zuerst Sigma und phi des Ornstein-Uhlenbeck-Prozesses.
- Danach wird ein Gitter aus Stop- und Gewinnschwellen gebildet, im Beispiel 20 mal 20 Knoten vom halben Sigma bis zum zehnfachen Sigma.
- Auf jedem Knoten werden die künstlichen Pfade ausgewertet und eine Sharpe Ratio berechnet.
- Gewählt wird das beste Paar, oder der beste Stop zu einem vorgegebenen Gewinnziel, oder das beste Gewinnziel zu einem vorgegebenen maximalen Stop.
- Die lineare Regel setzt die gehaltenen Einheiten proportional zum negativen Z-Score des Einheitsportfolios, mit Lookback gleich der Halbwertszeit.
- Es gibt dabei keine Strategieparameter, die anhand der Performance optimiert werden.
- Ein- und Ausstieg laufen fortlaufend mit dem Z-Score, nicht über selektive Schwellen.
- Die Eingabe besteht aus einer oder mehreren Finanzmarkt-Zeitreihen, und mathematische sowie logische Operatoren verwandeln sie in eine Zeitreihe empfohlener Marktpositionen.
- Die Ausgabe wird üblicherweise als vorzeichenbehaftete Zahl dargestellt; positive Werte bedeuten Long-Positionen, negative Werte Short-Positionen.
- Eine Regel erzeugt ein Signal, wenn sich der Wert der Ausgabezeitreihe ändert, und das Signal verlangt eine Änderung der zuvor empfohlenen Marktposition.
- Die einfachste Regel hat eine binäre Ausgabe mit nur zwei Werten, zum Beispiel +1 und −1, und kann auch Long gegen neutral oder Short gegen neutral empfehlen.
- Alle in diesem Buch betrachteten Regeln sind binäre Long/Short-Regeln mit der Ausgabe {+1, −1}.
- Eine Strategie auf einer binären Long/Short-Regel ist immer entweder long oder short; solche Regeln heißen Reversal-Regeln, weil jedes Signal von long nach short oder von short nach long umkehrt.
- Ein Schwellenwert ist das kritische Niveau, das informative Änderungen der Eingabe von irrelevanten Schwankungen trennt; die Eingabe gilt als Mischung aus Information und Rauschen, und die Schwelle wirkt als Filter.
- Regeln mit Schwelle setzen ein Signal, wenn die Zeitreihe die Schwelle nach oben oder nach unten kreuzt, erkannt über Ungleichungen wie größer-als und kleiner-als: oberhalb ist die Ausgabe +1, sonst −1.
- Eine Schwelle kann fest sein oder sich mit der analysierten Reihe ändern; variable Schwellen passen zu Reihen mit Trends, also großen und lang anhaltenden Niveauänderungen, bei denen feste Schwellen unpraktisch werden.
- Der gleitende Durchschnitt und der Alexander-Reversal-Filter, auch Zickzack-Filter genannt, sind Operatoren, mit denen variable Schwellen definiert werden.
- Feste Schwellenregeln passen zu Reihen ohne Trend, die hier locker stationär heißen: relativ stabiler Durchschnitt und Schwankungen in einer ungefähr horizontalen Spanne.
- Trendbehaftete Reihen werden durch Differenzen oder Verhältnisse detrendet; das Verhältnis zum gleitenden Durchschnitt erzeugt eine stationäre Fassung, auf der feste Schwellenregeln möglich sind.
- Eine einzige Schwelle erzeugt eine binäre Regel, weil die Zustände darüber und darunter sich ausschließen und zusammen alle Fälle abdecken.
- Zwei Schwellen erzeugen drei Zustände, über der oberen, unter der unteren oder dazwischen, und dafür genügt die einfache Ungleichung nicht.
- Bei mehreren Schwellen setzt ein Ereignis die Ausgabe, das Kreuzen einer bestimmten Schwelle in einer bestimmten Richtung, und diese Ausgabe bleibt bis zum gegenseitig ausschließenden zweiten Ereignis bestehen.
- Das Aufwärtskreuzen der oberen Schwelle setzt +1 und das Abwärtskreuzen der unteren Schwelle −1; der Operator heißt Flip-Flop und gilt für feste und für variable Schwellen.
- Hayes ergänzt Schwellen um einen Richtungsmodus auf einer stationären Reihe wie einem Diffusionsindikator: die Zone plus die Richtung über die jüngsten fünf Wochen, mit Zonenschwellen wie 40 und 60.
- Zwei Schwellen und zwei Richtungen ergeben sechs einander ausschließende Zustände; eine binäre Regel kann einem davon +1 und den anderen fünf −1 zuweisen, so Hayes bei seinem Indikator Big Mo.
- Komplexe Regeln werden abgeleitet, indem die Information aus zwei oder mehr einfachen Regeln verbunden wird, um die Vorhersagekraft zu erhöhen.
- Zwei Fragen sind dabei zentral: welche Regeln verbunden werden und in welcher mathematischen oder logischen Form ihre Ausgänge zum Ausgang der komplexen Regel werden.
- Die einfachste Verbindung ist linear und summiert die Ausgänge der einfachen Regeln; jede Regel trägt so bei, als leiste sie einen von den anderen unabhängigen Beitrag.
- Die allgemeine gewichtete lineare Form ist Y gleich a0 plus a1 mal r1 plus a2 mal r2 bis an mal rn, wobei ri der Ausgang der i-ten Regel, ai ihr Gewicht und a0 eine Konstante, der Achsenabschnitt, ist.
- Eine nichtlineare Verbindung berücksichtigt Wechselwirkungen: der Beitrag einer einzelnen Regel zum kombinierten Wert Y hängt in irgendeiner Weise von den Ausgängen der anderen Regeln ab.
- Der Vorteil der nichtlinearen Verbindung ist, dass sie komplexere Informationsmuster ausdrücken kann; der Nachteil ist, dass sie sich oft nicht als saubere, leicht verständliche Gleichung schreiben lässt.
- Weil unklar bleibt, wie die Regelausgänge zusammenwirken, werden nichtlineare Modelle manchmal Blackbox-Formeln genannt; Kombinationen aus neuronaler Netzsoftware sind ein Beispiel.
- Bei stetigen Eingaben ist die Antwortfläche einer linearen Kombination eben, ohne Hügel und Täler, und die Steigung bezüglich jeder Eingabe bleibt über den ganzen Bereich dieser Eingabe konstant.
- Die Steigung bezüglich der Eingabe X1 ist der Koeffizient a1, die bezüglich X2 der Koeffizient a2; a1 und a2 werden typischerweise per Regression aus Daten geschätzt und richten zusammen mit dem Achsenabschnitt a0 die Ebene so aus, dass sie die Datenpunkte am besten schneidet.
- In einem nichtlinearen Modell ist der Wert Y nicht einfach eine gewichtete Summe der einzelnen Eingaben, und die Steigung der Antwortfläche bezüglich einer Eingabe Xi ist nicht über ihren ganzen Bereich konstant, sodass Hügel und Täler entstehen.
- Die Little-Book-Strategie ist ein quantitatives Screening: zwei Ränge, Kapitalrendite und Earnings Yield, werden addiert, und es werden die 30 bestgereihten Titel gekauft, bei nur jährlichem Rebalancing.
- Einem quantitativen Modell oder einem Satz Regeln zu folgen nimmt der Aktienanlage viel Aufregung, weil weder Firmen noch die Sell-Side getroffen werden müssen.
- Keynes wird zitiert: das professionelle Anlagespiel sei unerträglich langweilig und übergenau für jeden, dem der Spieltrieb fehle; wer ihn habe, zahle den entsprechenden Zoll.
- Absolute Momentum ist hier ein einfacher regelbasierter Ansatz und leicht umzusetzen.
- Die Regel verlangt nur zu prüfen, ob die Renditen gegenüber Treasury Bills im vorangegangenen Jahr gestiegen oder gefallen sind.
- Quantitatives Trading ist von Natur aus hoch automatisiert.
- Je stärker die Entscheidung des Systems manuell übersteuert wird, desto schlechter kann die Performance werden.
- Der tägliche Zeitbedarf hängt vom Automatisierungsgrad ab; in einem Hedgefonds kamen Kollegen nur einmal im Monat ins Büro und überwachten die handelnden Rechner sonst aus der Ferne.
- Bei mittlerer Automatisierung dauern vor der Eröffnung Datendownload, Nachrichten auf dem Alert-Schirm, Ordererzeugung, das Starten der Orderkörbe, das Tagesprogramm und die Aufzeichnung der Vortages-P&L etwa zwei Stunden.
- Nahe dem Schluss braucht es etwa eine halbe Stunde, um Positionen schließen zu lassen, die Exit-Orders zu prüfen und die Programme herunterzufahren.
- Zwischen Eröffnung und Schluss soll der Betrieb auf Autopilot laufen.

## Voraussetzungen

- Benötigt werden Schätzwerte für Sigma und phi sowie der Einstiegspreis und die Prognose der Gelegenheit.

## Anwendung im Trading

- Manche Strategien nutzen makroökonomische Größen wie BIP oder Inflation, andere Fundamental- und Bilanzdaten, wieder andere suchen arbitrageähnliche Fehlpreise von Derivaten.
- Die Positionsgröße skaliert den Gewinn und lässt die Sharpe Ratio unverändert, deshalb werden die Ergebnisse je gehaltener Einheit angegeben.
- Ein Urteilspunkt ist ein bevorstehendes Großereignis, bei dem zu entscheiden ist, ob dem Modell getraut, der Hebel gesenkt oder das Modell vorübergehend abgeschaltet wird.
- Ein zweiter ist, ob Kelly auf das Eigenkapital des Gesamtportfolios oder auf jede Strategie einzeln angewendet wird.
- Die Mathematik bevorzugt die erste Lösung nur bei unveränderten erwarteten Renditen und Volatilitäten; der Autor bevorzugt praktisch die zweite, damit schwache Strategien schnell auslaufen.
- Forschung und Backtests neuer Strategien sind nötig, damit Wettbewerb die laufenden Gewinne nicht auffrisst, und lassen sich zu selbst gewählten Zeiten erledigen.
- Mit mehr Ertrag lässt sich der Betrieb so weit automatisieren, dass Programme sich selbst starten, Daten laden, Nachrichten deuten, handeln und nach Börsenschluss enden.
- Der Tagesbetrieb kann dann auch im Urlaub weiterlaufen, solange bei Störungen das Handy oder ein technischer Support alarmiert wird.

## Regeln und Kriterien

- Eine Behauptung ist nur prüfbar, wenn der Zustand der Welt, falls sie wahr ist, erkennbar anders ist als der Zustand, falls sie falsch ist.
- Vertreter subjektiver Methoden stehen vor der Wahl, die Methode objektiv zu reformulieren und damit der empirischen Widerlegung auszusetzen, wie es ein Praktiker des Elliott-Wave-Prinzips getan hat, oder zuzugeben, dass sie nur im Glauben angenommen werden kann.
- Traditionell ist die Moving-Average-Cross-Regel bullisch mit Ausgabe +1 oberhalb des gleitenden Durchschnitts und bärisch mit Ausgabe −1 unterhalb.
- Inverse Regeln kehren diese Ausgabe um, −1 oberhalb und +1 unterhalb, und werden mitgetestet, weil ein traditionell als steigend gelesenes Muster fallende Kurse vorhersagen kann oder keine der beiden Lagen Prognosewert hat.
- Der Maßstab ist die Performance einer Regel ohne Prognosekraft, eines Zufallssignals, so wie ein Medikament ein Placebo schlagen muss; ein strengerer Maßstab ist zulässig, ein schwächerer nicht.
- Der Vorsprung über den Benchmark muss groß genug sein, um Glück auszuschließen, weil auch eine Regel ohne Prognosekraft den Benchmark in einer Stichprobe durch Zufall schlagen kann.
- Für den Vergleich eigenständiger Handelsregeln sind die Handelskosten anzusetzen, weil häufige Umkehrsignale höhere Kosten verursachen als seltene.
- In diesen Studien wurden keine Handelskosten angesetzt, weil das Ziel Prognosekraft war und nicht eine eigenständige Strategie; Kosten können den Wert einer häufig umkehrenden Regel verdecken.
- Eine positive Backtest-Abweichung von null führt nur dann dazu, die Regel als vorhersagend zu behandeln, wenn sie größer ist, als die um null zentrierte Stichprobenverteilung als Zufallsschwankung plausibel macht.
- Ist die höhere Zeitebene bullisch und nicht overbought, werden nur Long-Positionen nach einer bullischen Umkehr der kleineren Zeitebene erwogen, solange diese Umkehr unterhalb der Overbought-Zone entsteht.
- Ist die höhere Zeitebene bullisch, aber overbought, wird keine neue Long-Position genommen, und eine Short-Position darf nach einer bärischen Umkehr der kleineren Zeitebene erwogen werden.
- Ist die höhere Zeitebene bärisch und nicht oversold, folgt eine Short-Position auf eine bärische Umkehr der kleineren Zeitebene, solange diese Umkehr oberhalb der Oversold-Zone entsteht.
- Ist die höhere Zeitebene bärisch, aber oversold, wird keine neue Short-Position genommen, und Long-Trades dürfen nach einer bullischen Umkehr der kleineren Zeitebene erwogen werden.
- Für den Stochastic werden dieselben vier Regeln verwendet wie für den DTosc, weil auch der Stochastic Overbought- und Oversold-Zonen hat.
- Für MACD oder einen anderen bekannten Indikator wird zuerst die Aktivität bestimmt, die eine Momentumänderung darstellt, also Kreuzung von schneller und langsamer Linie, höherer oder tieferer Histogrammbalken oder ein Stoß über oder unter eine Overbought- oder Oversold-Linie, und danach werden die vier Lagen der höheren Zeitebene in Regeln gefasst.
- Die Mindestbedingungen, die auf beiden Zeitebenen erfüllt sein müssen, um einen Trade zu erwägen, sind der erste Teil eines Tradingplans mit einem Vorteil bei der Setup-Erkennung.
- Die in diesem Buch empfohlenen Einstiegsstrategien sind vollständig objektiv, sobald die Trade-Bedingungen erfüllt sind.
- Das ungleiche Währungssystem schätzt jeden Tag die Hedge Ratio aus den Log-Preisen der vorangehenden 250 Tage mit dem Johansen-Test, bildet über 20 Tage Mittel und Standardabweichung des Portfoliomarktwerts und setzt die Stückzahl auf den negativen Z-Score.
- Es handelt AUD.USD gegen CAD.USD und nicht den Kreuzkurs, weil die Hedge Ratio nicht eins ist. Die berichtete Leistung nach den ersten 250 Tagen ist 11 Prozent annualisierte Rendite und eine Sharpe Ratio von 1,6.
- Das einfache System auf AUD.CAD setzt die Position auf das negative Vorzeichen der Abweichung vom 20-Tage-Durchschnitt und addiert den Übernacht-Rollover zur Log-Rendite, mit Verdreifachung mittwochs für AUD und donnerstags für CAD.
- Der Kalenderspread von CL hält den fernen Zwölfmonatskontrakt long und den nahen short, solange der Z-Score der Rollrendite nicht positiv ist, andernfalls umgekehrt, über 61 Handelstage und mit Roll zehn Tage vor Verfall.
- Lookback ist die gerundete Halbwertszeit der Rollrendite, etwa 36 Tage. Die ungehebelt Rendite teilt den Gewinn durch zwei. Vom 2. Januar 2008 bis 13. August 2012 sind annualisierte Rendite 8,3 Prozent und Sharpe Ratio 1,3.
- Dieselbe Kontraktregel ist nicht auf VX übertragbar über die Gleichung für gehandelte Basiswerte, weil VIX nicht gehandelt wird und die vorgeschlagenen Alternativformeln die Mean Reversion der VX-Spreads nicht erklären.
- Die dargestellte Pairs-Regel kauft eine Aktie 1 und shortet γ Aktien 2, wenn der Spread wt gleich μw minus einer Zielabweichung ist, und löst auf, wenn der Spread μw plus dieser Zielabweichung erreicht, vorausgesetzt das Doppelte der Zielabweichung übersteigt die Kosten η.
- Eine zweite Regel löst bereits bei wt = μw auf, wenn die Zielabweichung größer als η ist. Bei negativer Zielabweichung werden die Seiten getauscht: eine Aktie 1 short und γ Aktien 2 long. η hängt von Gebühren und Bid-Ask-Spreads ab.
- Die Regel lautet, die stärksten 10 bis 30 Prozent der Aktien der letzten 6 bis 12 Monate zu kaufen, sie 1 bis 3 Monate zu halten und dann neu zu bewerten und zu rebalancieren.
- Donchian veröffentlichte ab 1960 ein Trendfolgesystem aus 5- und 20-Tage-Durchschnitten und eine 4-Wochen-Kanalausbruchsmethode; Dennis lehrte den Turtles eine Version davon, Seykota entwickelte das erste großmaßstäbliche kommerzielle computergestützte Handelssystem.
- Regeln 1 bis 3 behalten ihre Grundform, brauchen aber je Spread und je Epoche eine eigene Kalibrierung. Am 20-Dollar-Spread von CAL-AMR im Jahr 2000 sind die alten Schwellen 4 und 6 Dollar unbrauchbar.
- Die automatische Kalibrierung nimmt Maximum und Minimum und eine Marge von 20 Prozent. Aus minus 2 und 7 Dollar werden Einstieg und Ausstieg 5 und 0 Dollar, aus 3 und 22 Dollar werden 18 und 7 Dollar.
- Im Drei-Monats-Fenster ist die Short-Grenze das Maximum minus 20 Prozent der Spanne und die Long-Grenze das Minimum plus 20 Prozent der Spanne. Das ist ein Fünftel der Spanne und an jedem Tag nur aus öffentlicher Historie gerechnet.
- Regel 2 auf diesen Grenzen über 2000 bis 2003, ohne das erste Quartal 2000, ergibt 19 Trades, 4 Verlierer und 15 Gewinner, mit Mark-to-Market-Verlusten auf beiden Seiten vor dem Gewinn am Ende des Trades.
- Regel 4: bei einem Anstieg weit genug über das Mittel, etwa k Standardabweichungen, den Spread verkaufen, bei einem entsprechenden Rückgang kaufen, und auflösen, wenn der Spread zum Mittel zurückkehrt.
- Der Popcorn-Prozess yt gleich It mal sin(t), It gleich 1 oder minus 1, ersetzt den Sinus yt gleich sin(t) als Archetyp. Der Turtle Trade macht im Bild einen Trade mit 2 Dollar, der Ausstieg am Mittel vier Trades mit 4 Dollar und Zeiten ohne Kapital. Viele spätere Modelle folgen dieser Rückkehr zum Mittel. Stochastische Resonanz ändert den Ausstieg von Regel 4.
- Früh war jedes Paar innerhalb einer groben Branchengruppe ein Kandidat. Barra-Modelle maßen die Faktorexposures des gebauten Portfolios, der Ausgleich lag außerhalb des Paarbuchs.
- Der frühe Korrelationsfilter rechnete zum Beispiel zwei Jahre Tagesdaten und behielt nur Paare über einem Minimum, unter der Annahme, vergangene Korrelation sage künftige voraus.
- Der Wendepunktalgorithmus nutzt im General-Motors-Beispiel 20 Tage für die lokale Volatilität, den Annualisierungsfaktor 16 und 30 Prozent dieser Volatilität als Qualifikation. 25 und 20 Prozent lockern das Kriterium.
- Credit Suisse First Boston sucht Fenster fester Breite und die Bollinger-Bandbreite mit dem höchsten simulierten Gewinn. Goldman Sachs, Reynders Gray und Lehman Brothers bieten Ähnliches. Allein auf diese flache Analyse zu setzen ist gefährlich. Werkzeuge für Wendepunkte und Korrelationen zwischen Ereignissen sind kommerziell nicht bekannt.
- Regelsätze ohne explizite Prognosefunktion bauen zuerst das Portfolio und sichern danach die gemessenen Faktorexposures getrennt ab. Andere legen Exposure und Renditeprognose direkt in die Konstruktion, einschließlich des Defactor-Modells.
- Die operative Zielfunktion maximiert p′f minus k p′Σp und zieht Markt- und Sektorneutralität sowie Market Impact der Umschichtung p minus c ab.
- Als rohe Standardabweichungsregeln eine erwartete Traderendite unter den Transaktionskosten lieferten, bei sinkender Volatilität etwa der Versorger nach Gatev und anderen, behob eine Untergrenze der Mindestrendite das Problem und wurde später ein Risikowerkzeug.
- In den späten 1980er- und frühen 1990er-Jahren war der praktische Wert der technischen Feinheiten gering, weil die Reversion so groß war, dass gute Renditen nur durch absichtlich schlechte Praxis ausblieben. Die Bereinigung der Preise um Unternehmenereignisse, einschließlich Dividenden und Splits, bleibt dagegen entscheidend für die Gewinnrechnung der Regeln.

## Risiken und Grenzen

- Transaktionskosten können in das Verfahren aufgenommen werden, und die Abbildungen zeigen den Fall ohne sie, damit die Symmetrie der Funktionen sichtbar bleibt.
- Die üblichen Stop-Losses lassen sich bei Mean-Reversion-Strategien logisch nicht einsetzen.
- Unbekanntes Höchstkapital und nicht handelbare infinitesimale Stückzahlen machen die einfachste Regel unpraktisch.
- Subjektive technische Analyse ist nicht einmal falsch, sondern schlimmer als falsch: eine falsche Aussage hat wenigstens kognitiven Gehalt und lässt sich prüfen, die Sätze subjektiver Methoden sind leere Behauptungen und gegen empirische Prüfung abgeschirmt.
- Viel populäre technische Analyse wird mit Tradition oder Autorität gerechtfertigt statt mit formaler Logik und objektiven Belegen: Heutige Autoritäten zitieren frühere, diese noch frühere, zurück bis zu einer Quelle, deren Wissen vor allem intuitiv war, und die beiden Fehlschlüsse verstärken sich gegenseitig.
- Die wissenschaftliche Methode ist kein Kochbuch, das die Entdeckung von Wissen automatisiert, sondern eine Menge von Verfahren, um Phänomene zu beschreiben und zu deuten, mit dem Ziel, Behauptungen zu prüfen und einen Wissensbestand aufzubauen, der für Ablehnung oder Bestätigung offen ist.
- Informelle Beobachtung und intuitiver Schluss scheitern besonders, wenn die Phänomene komplex oder hoch zufällig sind, und das Verhalten der Finanzmärkte zeigt beides.
- Eine Regel, die nur Long- oder Neutral-Signale, also plus 1 oder 0, erzeugt und nur in steigenden Märkten getestet wurde, hätte auch ohne Vorhersagekraft wahrscheinlich Gewinn gemacht, und der Schluss auf fallende Märkte ist unwahrscheinlich zutreffend.
- Studien, die aus einer kleinen Zahl erfolgreicher Signale auf Vorhersagekraft schließen, sind wahrscheinlich voreilige Verallgemeinerungen, also Induktionen aus zu wenigen oder zu schlechten Belegen.
- Schlüsse aus induktiver Verallgemeinerung sind von Natur aus unsicher, weil sie über die beobachteten Fälle hinaus auf noch nicht beobachtete gleichartige Fälle springen und nur mit einer gewissen Wahrscheinlichkeit wahr sind.
- Selbst ein über die Zeit aufgebauter profitabler Track Record bedeutungsvoller subjektiver Prognosen lässt unklar, was er darstellt, weil die Ableitung unbestimmt ist und nicht erkennbar ist, ob ein konsistentes, wiederholbares Verfahren dahintersteht.
- Studien zum subjektiven Expertenurteil zeigen, dass Experten Information von einem Urteil zum nächsten nicht konsistent kombinieren.
- Intuitive Urteile leiden unter ernsthaften zufälligen Inkonsistenzen durch Ermüdung, Langeweile und alle Faktoren, die Menschen ausmachen.
- Bei exakt demselben Muster von Marktdaten zu verschiedenen Zeiten ist es gut möglich, dass ein subjektiver Analyst nicht dieselbe Prognose gibt.
- Bedeutungsvolle Track Records können auch aus konkreten Transaktionsempfehlungen entstehen, die in Echtzeit abgegeben werden.
- Die Beschränkung der Fallstudie auf einfache Regeln bildete nicht ab, was subjektive oder objektive Analysten tun, die sich selten auf eine einzige Regel stützen.
- Subjektive Analysten sind zudem stark darin beschränkt, das Informationsmuster einer Konfiguration aus mehreren Regeln richtig zu deuten.
- Eine nichtlineare Kombination einfacher Regeln kann informativer sein als die summierte Information ihrer einzelnen Bestandteile.
- Evidence-based Technical Analysis hat als wichtigste Grenze, dass kontrollierte Experimente nicht möglich sind. Technische Analyse ist zwangsläufig eine Beobachtungswissenschaft, die neues Wissen in der Historie suchen muss.
- Quant bleibt Randaktivität, weil Anwender glauben, dem Modell etwas hinzufügen zu können, weil das Modell eine bekannte Fehlerrate hat und die eigene unbekannt bleibt, weil 18 von 20 um ihren Platz fürchten, weil ein zwanzigjähriger Prozess kaum verschrottet wird und weil Black-Box-Vorwürfe den Verkauf erschweren.
- Für das monatliche Rebalancing der Momentum-Portfolios und der Benchmark-Portfolios sind keine Transaktionskosten abgezogen.
- Handelsmodelle auf Popcorn- und Katastrophendynamik haben unbestreitbare Track Records; das belegt die Wirksamkeit, nicht eine Theorie, warum die Muster so sind.
- Für die Vorschrift der Handelsregel zum Ende einer Katastrophe bleibt viel Raum zur Verbesserung.
- Das neue Paradigma ist noch unausgeformt und mischt eine fortgesetzte Variante des alten Reversionsparadigmas bei steigender Interstock-Volatilität mit dem neuen Trend- und Umkehrparadigma.

## Beispiele

- Verkaufen Finanzintermediäre Off-the-Run-Anleihen zwei Tage vor einer Auktion von US-Treasuries, verkauft die Regel diese Anleihen drei Tage vor der Auktion.
- Ein Wechsel der Ausgabe von +1 auf −1 verlangt, eine zuvor gehaltene Long-Position zu schließen und eine neue Short-Position zu eröffnen.
- Eine komplexe Regel mit Ausgabe im Bereich {+10, −10} kann die Positionsgröße variieren; +10 kann long 10 Kupferkontrakte bedeuten, und ein Wechsel von +10 auf +5 verlangt, 5 Kontrakte zu verkaufen.
- Einfache technische Regeln, einzeln und in Kombination, können statistisch und ökonomisch signifikante Gewinne erzielen, wenn sie auf Aktienindizes aus relativ jungen Unternehmen angewendet werden, den Russell 2000 und den NASDAQ Composite.
- Teil 2 bewertet ungefähr 6.400 binäre Long/Short-Regeln auf dem S&P 500.
- Hayes verbindet den Zustand über 60 bei Aufwärtsrichtung mit einer Rendite des Value Line Composite Index von 50 Prozent per annum; dieser Zustand trat zwischen 1966 und 2000 etwa 20 Prozent der Zeit auf.
- Liegt der Diffusionsindikator über 60 und ist die jüngere Änderung negativ, ist die annualisierte Marktrendite null; dieser Zustand trat etwa 16 Prozent der Zeit auf.
- Beim Renditedifferenzial zwischen BAA- und AAA-Unternehmensanleihen wurden Auf- und Abwärtstrends beide als mögliche Kaufsignale geprüft, weil die Lesart nicht offensichtlich ist.
- Ein Long-Bias entsteht, wenn die Long-Bedingung leichter erfüllt ist als die Short-Bedingung, und hebt die Backtest-Rendite in einem steigenden Markt ohne Prognosekraft an; im Beispiel ist man im S&P 500 nur short, solange der Dow Jones Transportation Average unter dem Band von −3 Prozent um seinen gleitenden Durchschnitt liegt, und sonst long.
- Gab Regel X in 20 Jahren 1.000 Kaufsignale und lag der Markt in 700 Fällen nach 10 Tagen höher, setzt der induktive Schluss die künftige Wahrscheinlichkeit eines höheren Marktes nach 10 Tagen auf 0,7.
- Die Aussage, die Indikatoren sagten einen Anstieg um unendlich viel Prozent, einen Fall um 100 Prozent oder irgendetwas dazwischen voraus, ist offensichtlich nicht falsifizierbar.
- Die Aussage, auf Basis der Indikatoren bullisch zu sein, ist ebenso bedeutungslos, weil unklar bleibt, wann der Anstieg eintreten soll oder unter welchen Umständen die Prognose falsch wäre.
- Gehaltvoll wird die Aussage, wenn der Markt um mehr als 10 Prozent vom aktuellen Niveau steigen soll, bevor er um mehr als 5 Prozent fällt; jeder Rückgang von mehr als 5 Prozent vor einem Anstieg von 10 Prozent stuft die Prognose als Fehler ein.
- Die Regel MA50 hält eine Long-Position im S&P 500, wenn der Schlusskurs größer ist als ein 50-Tage-Durchschnitt, und andernfalls eine Short-Position.
- Für MA50 behauptet die Alternativhypothese Vorhersagekraft und eine erwartete Rendite größer als null auf trendbereinigten Daten. Null ist die erwartete Rendite einer Regel ohne Vorhersagekraft. Die Nullhypothese behauptet eine erwartete Rendite von null oder weniger.
- Die Regel TT-4-91 ist ein 91-Tage-Kanalausbruch auf dem Dow-Jones-Transportation-Index und lieferte von November 1980 bis Juni 2005 Signale auf den S&P 500.
- Auf trendbereinigten S&P-500-Daten betrug die annualisierte Rendite 4,84 Prozent, und eine Regel ohne Vorhersagekraft hat auf solchen Daten die erwartete Jahresrendite null.
- Der Bootstrap-p-Wert 0,0692 gilt als möglicherweise signifikant, wenn nur diese eine Regel zum Backtest vorgeschlagen wurde; die Monte-Carlo-Permutation kommt zum fast gleichen p-Wert.
- Das Beispiel geht im S&P 500 long, wenn der Schlusskurs des Dow-Jones-Transportation-Average geteilt durch den Schlusskurs des S&P 500 über dem 50-Tage-Durchschnitt dieses Verhältnisses liegt, sonst short.
- Die Spezifikation nutzt Verhältnis und gleitenden Durchschnitt, Größer-als, Wenn-dann-sonst, die Konstante 50 und die beiden Reihen; dieser Satz schlug jede andere geprüfte Spezifikation.
- Hsu und Kuan probierten drei Methoden für komplexe Regeln: Voting-Regeln und Fractional-Position-Regeln, beide linear, sowie eine Learning Rule.
- Die Learning Rule verbindet Regeln nicht, sondern wählt aus einer Menge ähnlicher einfacher Regeln diejenige mit der besten jüngeren Leistung.
- Voting und Fractional Position sind im Wesen additive Kombinationen aller einfachen Regeln innerhalb eines Themas, etwa aller Channel-Breakout-Regeln oder aller Regeln auf einem gleitenden Durchschnitt des On-Balance Volume.
- Ashbys Gesetz der erforderlichen Varietät verlangt, dass ein Problem und seine Lösung ähnliche Grade von Komplexität haben; ein Modell, das einen Finanzmarkt vorhersagen soll, muss deshalb ebenfalls komplex sein.
- Nichtlineare Kombinationen lassen sich mit autonomen Lernsystemen erzeugen, darunter neuronale Netze, Entscheidungsbäume und ihre Ensembles, multiple Regressionssplines, Kernelregression, polynomiale Netze, genetische Programmierung und Support-Vector-Machines.
- Diese Systeme synthetisieren per induktiver Verallgemeinerung eine komplexe nichtlineare Regel, indem sie aus einer großen Menge historischer Beispiele lernen; jedes Beispiel ist ein Fall mit Indikatorwerten zu einem Datum und dem Wert der vorherzusagenden Ergebnisvariable.
- Komplexe nichtlineare Regeln ließen sich auf zwei Wegen ableiten: die Regeln in binärer Form als Kandidateneingaben vorlegen oder die von den Regeln verwendeten Indikatoren vorlegen.
- Für BHP gegen VALE wird die Pairs-Regel mit γ̂ = 0,718, Spreadmittel 1,81 und Zielabweichung 0,045 kalibriert. Die Grenzen sind 1,81 plus und minus 0,045, der Logreturn je abgeschlossenes Geschäft ist 0,09, und die Wahl von 0,045 liegt knapp über dem Standardfehler 0,044 des Spreads.
- Anfang der 1980er verteilte der Autor über Commodity Pools mit einem eigenen bayesianischen Portfoliooptimierungsmodell Kapital auf Trader wie Paul Tudor Jones, Louis Bacon, Richard Dennis, John W. Henry, Al Weiss, Tom Baldwin und Jim Simons, deren Ergebnisse wegen verschiedener Ansätze und Portfolios weitgehend unkorreliert waren.
- Nach Dalbar 2014 erzielte der durchschnittliche US-Aktienanleger über 20 Jahre annualisiert 5,02 Prozent, 4,2 Prozentpunkte weniger als die 9,22 Prozent des S&P 500.
- Im Bullenmarkt der letzten drei Jahre gewann dieser Anleger jährlich 10,87 Prozent und lag damit 5,31 Prozentpunkte hinter den 16,18 Prozent des S&P 500.
- Der durchschnittliche Rentenanleger erzielte annualisiert nur 0,71 Prozent, 5,03 Prozentpunkte weniger als die 5,74 Prozent des Barclays US Aggregate Bond Index über 20 Jahre.
- Aktien- und Rentenanleger lagen über 1, 3, 5, 10 und 20 Jahre hinter ihren Märkten, zu einem großen Teil wegen schlechten Timings aus emotionalen Reaktionen: sie verkaufen nach anhaltenden Verlusten und sind draußen, wenn der Markt steigt.
- Ein frühes und sehr einfaches Verfahren dieser Art stammt von Colonel Leonard P. Ayres, Cleveland Trust Company: Kurse erreichen gewöhnlich einen Boden, wenn der Anteil der betriebenen Hochöfen durch 60 Prozent fällt, und einen Hochpunkt, wenn er im Aufschwung durch 60 Prozent steigt. Der Höchststand der Anleihekurse liegt danach etwa 14 Monate und der Höchststand der Aktienkurse etwa zwei Jahre nach dem Tief der Roheisenproduktion.
- Die A-, B- und C-Linien des Harvard Economic Service erschienen in wöchentlichen Briefen vom 3. Januar 1922 bis zum 26. Dezember 1931 und danach bis 1939 in größeren Abständen in The Review of Economic Statistics.
- Der Independence Fund of North America, Inc. bot 1939 einen Investment Timing Service mit einer einzigen zusammengesetzten Indexlinie an.

## Unterschiedliche Quellenpositionen

- Die Zertifizierungsprüfung der Market Technicians Association zum Chartered Market Technician verkörpert die subjektive Tradition von Dow, Gann, Shabacker, Elliott sowie Edwards und Magee.
- Der Wechsel zu einem evidenzbasierten objektiven Ansatz würde vieles davon als bedeutungslos oder statistisch nicht hinreichend gestützt angreifen; manche Methoden überstehen die Objektivierung und die statistische Prüfung.
- Das Falsifizierbarkeitskriterium soll nicht jede Forschung an gerade entstehenden Methoden abschneiden.
- Die Sozionomik, ein Auswuchs der Elliott-Wellen-Theorie, gilt derzeit als vorwissenschaftlich und kann nach einem Gespräch mit Professor John Nofsinger noch keine prüfbaren Vorhersagen machen, weil dafür die soziale Stimmung quantifiziert werden muss, die nach der Sozionomik die entscheidende Bestimmungsgröße der Marktbewegung ist.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 206–225 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-015-p206-p225|S. 206–225]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 1–20 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-001-p001-p020|S. 1–20]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 58–77 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-004-p058-p077|S. 58–77]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 96–115 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-006-p096-p115|S. 96–115]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 115–134 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-007-p115-p134|S. 115–134]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 134–153 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-008-p134-p153|S. 134–153]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 153–172 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-009-p153-p172|S. 153–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 210–229 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-012-p210-p229|S. 210–229]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 229–248 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-013-p229-p248|S. 229–248]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 267–286 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-015-p267-p286|S. 267–286]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 305–324 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-017-p305-p324|S. 305–324]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 457–476 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-025-p457-p476|S. 457–476]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 270–289 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-019-p270-p289|S. 270–289]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 248–267 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 267–286 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-015-p267-p286|S. 267–286]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 286–305 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-016-p286-p305|S. 286–305]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 305–324 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-017-p305-p324|S. 305–324]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 324–343 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-018-p324-p343|S. 324–343]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 362–381 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-020-p362-p381|S. 362–381]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 20–39 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-002-p020-p039|S. 20–39]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 58–77 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-004-p058-p077|S. 58–77]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 23–30 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-002-p023-p030|S. 23–30]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 742–761 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-040-p742-p761|S. 742–761]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 1–20 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-001-p001-p020|S. 1–20]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-002-p020-p039|S. 20–39]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 210–225 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-012-p210-p225|S. 210–225]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 319–338 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-021-p319-p338|S. 319–338]]

## Verwandte Themen

- Die statistische Prüfung der zweiten Teilmenge ist die Anwendung der Methoden aus den Kapiteln 4, 5 und 6; nicht die Anwendung wird als einfach bezeichnet, sondern die Entscheidung, sie vorzunehmen.
- Die Werkzeuge einer Disziplin begrenzen, was sie entdecken kann; Verbesserungen dieser Werkzeuge öffnen den Weg zu mehr Wissen, so wie das frühe Teleskop die zehnfache Auflösung des bloßen Auges hatte.
