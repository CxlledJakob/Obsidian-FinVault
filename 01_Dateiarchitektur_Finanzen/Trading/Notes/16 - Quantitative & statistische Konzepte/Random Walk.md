---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Zeitreihen"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Random Walk


## Kurzdefinition

- Im Chow-Typ-Dickey-Fuller-Test ist die Nullhypothese, dass die Reihe einem Random Walk folgt, also Rho gleich 1 ist.
- Im Roll-Modell folgt der Mid-Price einem Random Walk ohne Drift, mt = mt−1 + ut.
- Ein Random Walk ist definitionsgemäß frei von echten Trends, Mustern oder ausnutzbarer Ordnung jeder Art.
- Eine Fassung der Random-Walk-Hypothese besagt, dass die bedingte Verteilung F(rit | ri,t−1, …, ri1) gleich der Randverteilung F(rit) ist. Die Renditen sind dann zeitlich unabhängig und deshalb nicht prognostizierbar.
- Eine Reihe {pt} ist ein Random Walk, wenn pt gleich pt−1 plus at gilt, mit reellem Startwert p0 und weißem Rauschen {at}.
- Der Random Walk mit Drift lautet pt gleich µ plus pt−1 plus at, wobei µ der Erwartungswert von pt minus pt−1 ist und {at} weißes Rauschen mit Mittel null ist; µ heißt Drift und ist der Zeittrend des Logpreises.

## Kernaussagen

- Mit steigender Halbwertszeit steigt phi, definiert als zwei potenziert mit minus eins durch die Halbwertszeit, und der Prozess rückt an einen Random Walk heran.
- Geht phi gegen 1, bleiben keine erkennbaren Bereiche, in denen eine Handelsregel die Performance zuverlässig maximiert.
- Bei Prognose 0 spreizen sich die Gebiete hoher und niedriger Performance mit wachsender Halbwertszeit, und die Sharpe Ratios sinken.
- Bei Prognose 5 und Halbwertszeit 100 ist der Prozess so nah an einem Random Walk, dass die höchste Sharpe Ratio nur noch 0,32 beträgt.
- Bei Prognose 5 und Halbwertszeit 100 ist der Prozess so nah an einem Random Walk, dass die höchste Sharpe Ratio nur 0,32 beträgt.
- Bei negativer Prognose wirkt die Annäherung an den Random Walk mildernd, weil das schlechteste Gebiet sich spreizt und die Sharpe Ratio weniger negativ wird.
- Bei Prognose minus 5 und Halbwertszeit 10 wird aus dem Rechteck ein Quadrat, und die Sharpe Ratios liegen etwa bei minus 9.
- Steigen die Halbwertszeiten weiter auf 25, 50 und 100, verflacht die Performance.
- Sobald die Performance bei langer Halbwertszeit verflacht, wird das Optimieren der Handelsregel eine Übung in Backtest-Overfitting.
- Bei Prognose minus 10 wiederholt sich das gedrehte Gegenbild des Falls mit positivem langfristigem Gleichgewicht.
- Die Alternative ist, dass die Reihe als Random Walk beginnt und zum Bruchzeitpunkt in einen explosiven Prozess mit Rho größer als 1 wechselt.
- Der Bruchzeitpunkt ist ein Anteil Tau zwischen 0 und 1 der Stichprobenlänge.
- Exponentielles Wachstum oder Kollaps ist mit einem Random Walk unvereinbar und auf Dauer unhaltbar.
- Chows Ansatz unterstellt genau ein Bruchdatum, und die Blase läuft bis zum Stichprobenende, ohne Rückwechsel zum Random Walk.
- Für die Folge Random Walk, Blase, Random Walk ist der Supremum-Augmented-Dickey-Fuller-Test vorgesehen.
- Im Null-Lag-Modell auf Logpreisen verhält sich das System bei Beta gleich 0 als nichtstationäres Martingal.
- Die Änderungen des Mid-Price sind unabhängig und identisch normalverteilt mit Varianz σ²u.
- Die beobachteten Preise weichen vom Mid-Price um die halbe Spanne ab, pt = mt + bt c.
- Empirisch haben Finanzzeitreihen einen Drift, sind heteroskedastisch, zeigen serielle Abhängigkeit, und ihre Renditeverteilung ist nicht normal.
- Mit einem geeigneten Sampling, wie in Kapitel 2 beschrieben, müssen die Random-Walk-Annahmen nicht allzu unrealistisch sein.
- Das Rauschen des unbeobachteten Preises ohne Mikrostrukturrauschen ist σ²u = σ²[Δpt] + 2 σ[Δpt, Δpt−1].
- Die meisten Preisreihen sind geometrische Random Walks; die Renditen verteilen sich gewöhnlich zufällig um einen Mittelwert von null.
- Beim geometrischen Random Walk wächst die Varianz der Logpreisänderung linear mit der Zeitspanne τ, und der Hurst-Exponent ist 0,5.
- Kann die ADF-Null λ gleich 0 nicht verworfen werden, hängt der nächste Schritt nicht vom aktuellen Niveau ab, und ein Random Walk bleibt möglich.
- Stationarität bedeutet, dass Preise langsamer diffundieren als ein geometrischer Random Walk.
- Hurst-Exponent und Variance-Ratio-Test sind dafür gebaut, diese Stationarität gegen den geometrischen Random Walk zu prüfen.
- Aktienkurse folgen langfristig geometrischen Random Walks, auch wenn sie kurzfristig unter normalen Umständen mean-reverting sind.
- Der geometrische Random Walk beschreibt tägliche Einzelaktien gut: einmal weggegangen, kehren sie selten zu ihrem Startpunkt zurück; Intraday- und saisonale Mean Reversion sind Sonderfälle.
- Dass Aktienkurse geometrischen Random Walks folgen, wie es viele Forscher und Malkiel 2008 betonen, gilt nur, wenn die Reihe streng in regelmäßigen Abständen auf Mean Reversion getestet wird, etwa an den täglichen Schlüssen.
- Experten-Chartisten können echte Aktiencharts nicht von Charts unterscheiden, die ein Zufallsprozess erzeugt hat.
- Die inhärente Komplexität und Zufälligkeit der Finanzmärkte und die Unmöglichkeit kontrollierter Experimente machen es unwahrscheinlich, dass die technische Analyse Regeln mit der Präzision physikalischer Gesetze findet.
- Prognosegenauigkeit von der Art physikalischer Gesetze ist nicht die Definitionsbedingung von Wissenschaft; diese besteht in der kompromisslosen Offenheit, falsche Ideen zu erkennen und auszuscheiden.
- Dieselben Muster und Trends, denen die technische Analyse Bedeutung zuschreibt, erscheinen regelmäßig auch in rein zufälligen Daten.
- Studien zeigen, dass geübte Chartleser echte Marktcharts nicht zuverlässig von Charts unterscheiden können, die ein Zufallsprozess erzeugt.
- Solche Charts entstehen durch zufällige Ziehungen aus einer Stichprobe tatsächlicher Preisänderungen, enthalten konstruktionsbedingt keine echten Trends und Muster und sind deshalb unmöglich vorherzusagen, sehen für erfahrene Chartisten aber aus wie echte Preischarts.
- Prognosen auf Basis echter Charts wären auf dieser Grundlage nicht vertrauenswürdig.
- Offensichtliche Gültigkeit ist ein unzureichender Maßstab dafür, ob Marktmuster gültig sind.
- Studien zeigen, dass Experten im Chartlesen echte Marktcharts nicht zuverlässig von Charts eines Zufallsprozesses unterscheiden können.
- Prognosen aufgrund echter Charts wären damit nicht vertrauenswürdig, und offensichtliche Gültigkeit ist kein hinreichender Maßstab für die Gültigkeit von Marktmustern.
- In vielen Fällen ist das, was man erlebt, nichts weiter als die Launen des Zufalls.
- Die Evolution hat das Sehen von Ordnung begünstigt, nicht aber in gleichem Maß die Fähigkeit, gültige von ungültigen Mustern zu unterscheiden, sodass neben gültigem Wissen viele falsche Überzeugungen entstanden.
- Von den beiden Fehlern, eine Falschheit zu lernen oder eine Wahrheit zu verfehlen, neigen wir stärker dazu, Falschheiten zu übernehmen.
- Roberts zeigte, dass dieselben Chartmuster, denen die technische Analyse Bedeutung beimisst, mit großer Regelmäßigkeit in Random Walks erscheinen, darunter Schulter-Kopf-Schulter-Tops und -Böden, Dreieckstops und -böden, Dreifachtops und -böden sowie Trendkanäle.
- Zwei Gründe der Illusion nach Roberts: Die übliche Darstellung zeigt aufeinanderfolgende Kursniveaus statt der Kursänderungen, und Niveaus können einen künstlichen Eindruck von Muster oder Trend erzeugen; außerdem erzeugt das Zufallsverhalten selbst Muster, die zu irrigen Deutungen einladen.
- Ein solcher Chart lässt sich aus Münzwürfen bauen: Start bei einem beliebigen Preis, etwa 100 Dollar, plus ein Dollar bei Kopf und minus ein Dollar bei Zahl; jeder simulierte Preis ist der Startwert plus die kumulative Summe aller bisherigen Zufallsänderungen.
- Nach etwa dreihundert Würfen erscheinen Muster, die denen echter Finanzcharts ähneln, und diese Muster können die weitere Entwicklung des Münzwurf-Charts nicht vorhersagen.
- Wenn dieselben Muster in Random Walks regelmäßig auftreten und dort bekanntermaßen nicht vorhersagen, ist nicht begründet, warum sie vorhersagen sollen, nur weil sie auf einem echten Chart stehen.
- Was nichtzufällig aussieht, ist nicht notwendig nichtzufällig.
- Nur große Stichproben bilden den erzeugenden Prozess verlässlich ab; kleine Stichproben eines Zufallsprozesses sehen oft nach echten Mustern und Trends aus, obwohl es sie konstruktionsbedingt nicht geben kann.
- Ein verlässlicher Schluss, ob eine Stichprobe zufällig oder nichtzufällig erzeugt wurde, lässt sich aus einer kleinen Stichprobe nicht gewinnen.
- Menschen stellen sich Zufallsfolgen mit deutlich mehr Wechseln vor, als wirklich vorkommen; Zufallsprozesse zeigen weniger Wechsel und längere Serien gleicher Ergebnisse, als weithin geglaubt wird.
- Die Folge Kopf, Zahl, Kopf, Zahl, Kopf, Zahl und die Folge Kopf, Kopf, Kopf, Kopf, Kopf, Kopf sind gleich wahrscheinlich; der Eindruck, nur die erste sei zufällig und die zweite ein Trend, ist falsch.
- Weil echt zufällige Folgen weniger wechseln und mehr serien, als das intuitive Bild erwartet, sehen sie nichtzufällig aus.
- Random Walks haben kein Gedächtnis, und frühere Ergebnisse wirken nicht auf nachfolgende Ereignisse.
- Nach dem Einfachheitsprinzip, auch Ockhams Rasiermesser, ist bei gleich guter Anpassung an die Fakten die Theorie mit den wenigsten und am wenigsten verwickelten Annahmen vorzuziehen.
- Die Pseudo-Preisverläufe im Schulter-Kopf-Schulter-Test wurden erzeugt, indem tatsächliche historische Preisänderungen in zufälliger Reihenfolge aneinandergereiht wurden.
- Sie hatten dieselben statistischen Eigenschaften wie echte Aktien, aber jede Vorhersagbarkeit aus echter zeitlicher Struktur, also der Struktur, die TA-Muster ausnutzen sollen, war beseitigt.
- Obwohl diese Verläufe zufällig erzeugt waren, entstanden Schulter-Kopf-Schulter-Muster, die der Definition von Chang und Osler entsprachen.
- Das bestätigt die früheren Ergebnisse von Harry Roberts.
- Die Muster in den echten Aktienkursen verloren etwas mehr Geld als die Signale auf diesen zufällig zusammengesetzten Verläufen.
- Händler, die das Muster verwenden, werden als Noise Trader bezeichnet, weil sie ein Zufallssignal für ein informatives halten.
- Finanzmärkte sind wegen ihrer inhärenten Komplexität und Zufälligkeit extrem schwer vorherzusagen.
- Technische Analyse ist genau dann vertretbar, wenn Preisbewegungen in einigem Grad und während eines Teils der Zeit nichtzufällig sind; wären die Schwankungen vollständig zufällig, wäre sie sinnlos.
- Die EMH behauptet, Kursänderungen seien zufällig und deshalb unvorhersagbar; ihre Pioniere hielten Random Walks für eine notwendige Folge effizienter Märkte.
- In jüngerer Zeit argumentieren manche, die EMH impliziere nicht notwendig unvorhersagbare Random Walks und effiziente Märkte könnten mit Preisvorhersagbarkeit koexistieren.
- Ein effizienter Markt lässt sich nicht schlagen: keine fundamentale oder technische Strategie erzielt eine risikoadjustierte Rendite über einem Benchmark-Index, und das Beste ist Kaufen und Halten des Index, weil der aktuelle Preis alle bekannte und wissbare Information abbildet und die beste Wertschätzung ist.
- Preise ändern sich nur, wenn neue Information eintrifft, und dann fast sofort auf ein neues rationales Niveau; sie ziehen nicht allmählich von einem rationalen Niveau zum nächsten, sondern zeichnen eine Stufenfunktion, und weil günstige oder ungünstige Nachrichten nicht vorhersagbar sind, sind es auch die Kursänderungen nicht.
- Nach Samuelson folgen die Preise einem Random Walk, weil viele intelligente Investoren unterbewertete Anlagen kaufen und überbewertete verkaufen; im Extrem wirft ein verbundener Affe mit Dartpfeilen auf die Finanzseiten ebenso gut wie sorgfältig auswählende Experten.
- Die EMH schließt Handelssysteme auf verfügbarer Information aus, deren erwartete Gewinne die gleichgewichtige erwartete Rendite übersteigen; ein durchschnittlicher Anleger, ob Privatperson, Pensionsfonds oder Publikumsfonds, kann nicht hoffen, den Markt dauerhaft zu schlagen, und der dafür betriebene Aufwand ist verschwendet.
- Ohne Nachrichten oszillieren die Preise zufällig und unverzerrt um das rationale Niveau; weil dieses Niveau selbst unsicher ist, kann kein technischer oder fundamentaler Indikator verlässlich anzeigen, ob der Preis darüber oder darunter liegt, und Aktien mit niedrigem Kurs-Buchwert-Verhältnis steigen nicht eher als solche mit hohem.
- Effizienz verlangt nicht, dass der Marktpreis jederzeit gleich dem rationalen Wert ist, sondern dass die Abweichungen unverzerrt und zufällig sind: positive und negative Abweichungen sind gleich wahrscheinlich, und die Zeitreihe der Fehlbewertungen ist eine Zufallsvariable, deren Verteilung am rationalen Preis zentriert und ungefähr symmetrisch ist.
- In jeder Periode übertreffen etwa 50 Prozent der Investoren den Benchmark und 50 Prozent verfehlen ihn; dass niemand den Markt langfristig schlagen könne, ist ebenfalls falsch.
- Taleb zeigt: selbst wenn Manager nicht besser sind als ein Dartpfeile werfender Affe, mit Wahrscheinlichkeit 0,5 den Markt zu schlagen, und es 10.000 Manager gibt, haben nach fünf Jahren wahrscheinlich etwa 312 Firmen den Markt fünf Jahre in Folge geschlagen; die übrigen 9.682 klopfen seltener an.
- EMH-Vertreter nehmen sich stillschweigend die Freiheit, neue Risikofaktoren zu erfinden, wann immer sie wollen, sodass sich kaum widerlegen lässt, dass Strategien auf veralteter Information den Markt nicht schlagen; einen Faktor erst nach Entdeckung einer solchen Strategie vorzuschlagen, ist eine Ad-hoc-Hypothese zur Immunisierung vor Falsifikation, vorher identifizierte Faktoren sind dagegen kein wissenschaftlicher Fehler, und diese Freiheit entleert die Theorie ihres Informationsgehalts.
- Die für die technische Analyse entscheidende Vorhersage lautet, dass bereits öffentliche, veraltete Information keine Prognosekraft hat; alle von der technischen Analyse genutzte Information gilt als veraltet, also sollten alle ihre Methoden scheitern.
- Die schwache Form, veraltete Preise und daraus abgeleitete Indikatoren wie Preismomentum seien wertlos, stützt sich auf Autokorrelationsstudien; sie bestätigten lineare Unabhängigkeit der Renditen, und EMH-Vertreter schlossen daraus auf einen unvorhersagbaren Random Walk.
- Autokorrelationsstudien entdecken nur lineare Abhängigkeiten; Edgar Peters sowie Andrew Lo und A. Craig MacKinlay zeigen mit anderen Verfahren, dass Finanzzeitreihen sich nicht wie Random Walks verhalten, und die Varianz-Ratio von Lo und MacKinlay kann nichtlineares nichtzufälliges Verhalten sichtbar machen, das Autokorrelationen verborgen bleibt.
- Die EMH muss Überreaktionen und Unterreaktionen auf Nachrichten bestreiten, weil beide eine vorhersagbare Bewegung zurück zum oder hin zum rationalen Niveau erzeugen würden.
- Famas Ereignisstudien zu Unternehmensnachrichten wie Gewinnen, Dividenden, Übernahmen und Fusionen fanden nach der fast sofortigen, nicht ausnutzbaren Anfangsbewegung keine weitere Bewegung und sind damit mit der EMH vereinbar.
- Eine zweite EMH-Vorhersage lautet, dass Preise sich nur ändern, wenn Nachrichten eintreffen, also nicht dramatisch ohne Nachrichten oder als Reaktion auf nichtinformative Ereignisse.
- Gewinne einer Strategie auf veralteter Information widerlegen die EMH erst nach Risikoadjustierung: 20 Prozent im Jahr gegen 10 Prozent des Benchmarks sind kein Sieg, wenn die Strategie das dreifache Risiko zumutet.
- Das CAPM erklärt Renditeunterschiede durch einen Faktor, die Volatilität relativ zum Markt: ist eine Aktie doppelt so volatil, sollte ihre Rendite doppelt so hoch sein, und Überrendite liegt vor, wenn sie mehr als das Doppelte verdient; das misst das Risiko einer einzelnen Aktie oder eines Long-only-Portfolios, nicht das komplexerer Strategien, wofür das APT mehrere unabhängige Risikofaktoren ansetzt.
- Eine Random-Walk-Folge hat kein Gedächtnis. Das Auftreten eines positiven Laufs ändert die Wahrscheinlichkeit des nächsten Ergebnisses in keiner Weise.
- Beobachtet jemand wirklich unabhängige Preisänderungen und glaubt vorher, der Prozess sei zufällig, ist der wahrscheinliche Fehler der Spielerfehlschluss.
- Der gesunde Menschenverstand erwartet bei Zufallsprozessen mehr Wechsel und weniger Läufe, als tatsächlich vorkommen. Nach einem Lauf positiver Preisänderungen schließen naive Beobachter fälschlich, eine Umkehr sei fällig.
- Nach fünfmal Kopf wird fälschlich geschlossen, Zahl sei wahrscheinlicher als 50 zu 50. Am Rouletterad soll eine Serie von Schwarz die Chance von Rot erhöhen. Beides ist falsch.
- Hat der Beobachter keine Vorannahme darüber, ob der datenerzeugende Prozess zufällig oder nichtzufällig ist, entsteht die Clustering-Illusion: Ordnung wird in Daten gesehen, die tatsächlich ein Random Walk sind.
- Kleine Stichproben eines Random Walk wirken oft trendförmiger, als der gesunde Menschenverstand erwartet, analog zur heißen Hand im Basketball.
- Eine Folge positiver Preis- oder Gewinnänderungen wird dann fälschlich als legitimer Trend gelesen, obwohl sie nur ein gewöhnlicher Lauf in einem Random Walk ist.
- Welcher der beiden Fehler entsteht, der Spielerfehlschluss oder die Clustering-Illusion, hängt von der Vorannahme des Beobachters über den beobachteten Prozess ab.
- Der Fehler der kleinen Zahlen missachtet, wie viele Beobachtungen eine Stichprobe enthält. Aus zehn Münzwürfen mit siebenmal Kopf auf eine Kopfwahrscheinlichkeit von 0,7 zu schließen, ist unzulässig.
- Die wahre Kopfrate einer Münze lässt sich verlässlich nur aus einer großen Zahl von Würfen schließen. Eine kleine Gruppe positiver Quartale kann leicht in einem zufälligen Gewinnstrom vorkommen.
- Anleger, die die Stichprobengröße vernachlässigen, täuschen sich leicht, wenn sie entscheiden, ob eine Zeitreihe zufällig ist, und können aus zu wenig Evidenz voreilig einen gültigen Wachstumstrend schließen.
- Das Random-Walk-Modell der Effizienzmarkthypothese sagt voraus, dass systematisches Preisverhalten im Markt nicht beobachtet werden sollte. Die später beschriebenen Hypothesen der Behavioral Finance sagen systematisches Preisverhalten voraus und bieten eine Erklärung, warum es auftreten sollte.
- Keine der Hypothesen ist eine umfassende Theorie des Marktverhaltens, aber sie teilen eine für die technische Analyse wichtige Botschaft: Es gibt guten Grund zur Annahme, dass Finanzmärkte nicht vollständig Random Walks sind.
- Im Modell von Barberis, Shleifer und Vishny folgt der Gewinnstrom einem Random Walk, die Anleger erkennen das aber nicht und ziehen die Möglichkeit eines Random Walk nicht in Betracht. Sie glauben, die Gewinne wechselten zwischen Wachstumstrend und Mean Reversion.
- Ein Random Walk zeigt weniger Mean Reversion als ein echt mittelwertumkehrender Prozess und kürzere Läufe als die eines echt trendenden Prozesses. Dreimal derselbe Ausgang in Folge ist in einem Zufallsprozess nicht ungewöhnlich.
- Nur unter einer speziellen Bedingung erzwingt Markteffizienz notwendig, dass die Preisbewegung zufällig und damit unvorhersagbar ist: wenn alle Anleger dieselbe Haltung zum Risiko haben. Diese Bedingung ist schlicht nicht plausibel.
- Hätten alle Menschen dieselbe Risikohaltung, gäbe es entweder zu viele Testpiloten und Höhenarbeiter oder zu wenige, und entweder würden alle Fallschirm springen und mit Alligatoren ringen oder niemand.
- Es gibt spezielle statistische Verfahren wie den Runs-Test, die Abweichungen von zufälligem Verhalten erkennen.
- Die Beispiele von Roberts enthielten keine Volumendaten, obwohl manche behaupten, Volumen sei für die Mustererkennung notwendig.
- Sind Ereignisse unabhängig, hat das Eintreten eines Ereignisses keinen Einfluss auf das Eintreten eines anderen. Flugzeugabstürze werden als unabhängige Ereignisse genannt.
- Sind Ereignisse abhängig, macht das Eintreten eines Ereignisses ein weiteres wahrscheinlicher. Ein Erdbeben wird typischerweise von einer Reihe kleinerer Beben, den Nachbeben, gefolgt.
- Beschreibungen der schwachen Effizienzmarkthypothese weichen voneinander ab. Manche sagen, nur historische Preisdaten könnten keine Überrenditen erzeugen. Andere Fassungen sagen, keine veralteten Marktdaten, also Preis, Volumen oder irgendeine andere von der technischen Analyse studierte Reihe, könnten Überrenditen erzeugen.
- Samuelson lieferte 1965 einen Beweis, dass richtig antizipierte Preise zufällig schwanken, Proof That Properly Anticipated Prices Fluctuate Randomly, Industrial Management Review 6, Seiten 41–49.
- Der Text stellt die Position dar, dass Random Walks keine notwendige Folge der Effizienzmarkthypothese sind und dass die Effizienzmarkthypothese Preisprognostizierbarkeit zulassen kann.
- In einer zufälligen Reihe fallen die Korrelationen der Preisänderungen mit dem Lag typischerweise sehr schnell. Unterscheiden sich einige Autokorrelationskoeffizienten signifikant von diesem Muster, ist die Reihe der Preisänderungen linear nichtzufällig.
- In echten Random-Walk-Prozessen enthalten frühere Beobachtungen keine Prognoseinformation. In echt trendenden und in echt mean-reverting Prozessen enthalten sie welche.
- Echte Trends sind Strähnen, die länger dauern als die in Random Walks. Echte Mean Reversion bedeutet kürzere Strähnen, also häufigere Wechsel zwischen positiven und negativen Ergebnissen.
- Es gibt drei Formen der Effizienzmarkthypothese: die starke, die halbstrenge und die schwache Form.
- Die starke Form behauptet, dass keine Information, auch keine Insiderinformation, benutzt werden kann, um den Markt auf risikobereinigter Basis zu schlagen.
- Die starke Form ist nicht testbar, weil nicht zuverlässig feststellbar ist, wer was wusste und wann er es wusste. Die Aussagen derer, die auf Insiderinformation handeln, sind notorisch unzuverlässig.
- Die schwache Form spricht typischerweise nur über vergangene Preise und vergangene Preisänderungen. Aronson meint, ihre Vertreter würden zusätzlich behaupten, dass auch jede andere von der technischen Analyse genutzte Datenreihe für die Prognose künftiger Renditen nutzlos sei.
- Ein Verwalter ohne Können hat eine Wahrscheinlichkeit von 0,5, den Markt in einer gegebenen Zeitperiode, zum Beispiel einem Jahr, zu schlagen.
- Die meisten Finanzpreisreihen sind geometrische Random Walks. Um einen Mittelwert von null verteilt sind gewöhnlich die Renditen, nicht die Preise.
- Wird die ADF-Null λ gleich 0 nicht verworfen, hängt der nächste Preisschritt nicht vom aktuellen Niveau ab und die Reihe gilt als Random Walk.
- Für USD.CAD bleibt die Random-Walk-Null bestehen: vratiotest ergibt h gleich 0 und pValue 0,367281. Die ADF-Statistik minus 1,84 liegt über dem 90-Prozent-Wert minus 2,594, die AR(1)-Schätzung ist 0,994120. λ ist negativ, ein Trend ist damit nicht angezeigt.
- Ist im Mehrreihenmodell Λ gleich 0, hängt der nächste Schritt des Preisvektors nicht vom aktuellen Niveau ab und es gibt keine Mean Reversion.
- Aktienkurse folgen geometrischen Random Walks, wie Malkiel (2008) betont, aber nur wenn die Reihe streng in regelmäßigen Abständen geprüft wird, etwa an den Tagesschlüssen.
- Der geometrische Random Walk beschreibt einzelne Aktien auf Tagesbasis gut: einmal weggelaufen, kehren sie selten zum Ausgangspunkt zurück. Intraday- und saisonale Mean Reversion sind Sonderfälle.
- Die Aufgabe ist, besondere Bedingungen oder Zeiträume zu finden, in denen Mean Reversion regelmäßig auftritt, und dabei Data-Snooping-Bias zu vermeiden.
- Preisreihen, die auf Tagesbars keine Mean Reversion zeigen, können in bestimmten Perioden stark mean-reverten.
- Für den Zwei-Jahres-Treasury-Future TU beträgt der Hurst-Exponent 0,44, und der Variance-Ratio-Test verwirft die Random-Walk-Hypothese nicht.
- Die Korrelationstests zeigen trotzdem Momentum auf bestimmten Zeitrahmen; der Variance-Ratio-Test kann diese Zeitrahmen, in denen die Korrelationen überdurchschnittlich sind, nicht prüfen.
- Dieselbe Reihe zeigt auf verschiedenen Zeitrahmen Momentum und Mean Reversion.
- Hurst-Exponent und Variance-Ratio-Test sollen gemeinsam die Null eines Random Walk ausschließen, wenn langfristiges Trendverhalten ohne festes Zeitfenster geprüft wird.
- Unterschiedliche Verteilungsannahmen führen in der Finanztheorie zu unterschiedlichen Theorien; die genannte Random-Walk-Fassung ist dafür das Beispiel des Buches.
- Kapitel 2 behandelt unter den linearen Modellen auch Unit-Root-Nichtstationarität.
- Ist pt der Logpreis einer Aktie, kann p0 der Logpreis beim Börsengang sein.
- Ist at symmetrisch um null verteilt, hat pt bedingt auf pt−1 eine Chance von 50 zu 50, zu steigen oder zu fallen.
- Als AR(1) gelesen hat der Random Walk den Koeffizienten 1 und erfüllt die Bedingung schwacher Stationarität nicht; er ist unit-root-nichtstationär und das bekannteste Beispiel einer solchen Reihe.
- Der Random Walk ist ein verbreitetes statistisches Modell für logarithmierte Aktienkurse; unter ihm ist der Kurs nicht prognostizierbar und nicht mean-reverting.
- Die l-Schritt-Prognose ist für jeden Horizont l größer als 0 der Wert am Prognoseursprung und hat keinen praktischen Wert.
- Die Moving-Average-Darstellung ist pt gleich der Summe aller Schocks at plus at−1 plus at−2 und so weiter; jedes ψ-Gewicht ist 1, vergangene Schocks klingen nicht ab und wirken ökonomisch dauerhaft, und die Reihe behält alle vergangenen Schocks im Gedächtnis.
- Die Varianz des l-Schritt-Prognosefehlers ist l mal σa zum Quadrat und divergiert mit dem Horizont; die Länge einer Intervallprognose geht gegen unendlich, und die unbedingte Varianz von pt ist unbeschränkt, sodass pt für hinreichend großes t theoretisch jeden reellen Wert annehmen kann.
- Für den Logpreis einer einzelnen Aktie ist diese unbeschränkte Spannweite plausibel; negative Logpreise von Marktindizes sind sehr selten, sodass die Angemessenheit eines Random Walk für Indizes fraglich ist.
- Mit Startwert p0 gilt pt gleich t mal µ plus p0 plus der Summe der Schocks bis t; die bedingte Standardabweichung Wurzel aus t mal σa wächst langsamer als der bedingte Erwartungswert.
- Ein positiver Drift lässt den Logpreis gegen unendlich laufen, ein negativer gegen minus unendlich.
- Die Stichprobenautokorrelationen einer Random-Walk-Reihe gehen mit wachsender Stichprobe gegen 1.
- Der Benchmark für die IBM-Monatsprognosen 1998 und 1999 setzt das Stichprobenmittel als Ein-Schritt-Prognose und entspricht der Annahme, dass der monatliche Logpreis einem Random Walk mit Drift folgt.
- Der mittlere quadratische Prognosefehler dieses Random-Walk-Benchmarks ist 91,85, der des AR(1) 91,70 und der des 3–2–1-Netzes 91,74.
- Im direktionalen Simulationsvergleich mit 500 Läufen prognostiziert der Random Walk mit Drift eine Aufwärtsbewegung, wenn 1,19 + ε_t ≥ 0 ist; 1,19 ist die mittlere monatliche IBM-Logrendite von Januar 1926 bis Dezember 1997, und ε_t ist iid N(0, 1).
- Dieser Random Walk hat im Mittel 10,53 Richtungsfehler, das 8–4–1-Netz 11,28; das Netz schlägt den Random Walk mit Drift nicht.
- Die Kontingenztabelle des Netzes hat χ² = 0,137 und p = 0,71 und schlägt damit auch einen Random Walk mit gleichen Wahrscheinlichkeiten für Auf- und Abwärtsbewegungen nicht signifikant.
- In der realistischeren Fassung des Roll-Modells folgt der fundamentale Preis einem Random Walk: ΔP*_t = ε_t ist iid mit Mittel null und Varianz σ² und unabhängig vom Auftragsindikator.
- Dann ist Var(ΔP_t) = σ² + S²/2, die Autokovarianzen bleiben gegenüber dem Fall ohne fundamentalen Random Walk unverändert, und ρ1(ΔP_t) = (−S²/4) / (S²/2 + σ²) ≤ 0.
- Der negative Lag-1-Effekt des Spreads bleibt erhalten, solange S = P_a − P_b > 0 ist, sein Betrag wird aber durch die Varianz des Random Walk verkleinert.
- Nichtsynchroner Handel kann beobachtete Renditen seriell abhängig machen, obwohl die wahren stetigen Renditen iid sind, also der Logpreis einem Random Walk mit Drift μ folgt.
- RiskMetrics modelliert den Logpreis als Random-Walk-IGARCH: pt minus pt minus 1 = at, wobei at = σt εt ein IGARCH(1,1) ohne Drift ist.
- Für dieses Modell ist die k-Perioden-Logrendite bedingt normal mit Mittelwert null, und ihre bedingte Varianz wächst proportional zum Horizont k.
- Für das Pairs-Trading-Modell wird angenommen, dass der Logpreis Unit-Root-nichtstationär ist und einem Random Walk pit = pi,t−1 + rit folgt, wobei die Renditen eine Folge unkorrelierter Innovationen bilden.
- Im mittleren Regime des Schwellenmodells für Indexfuture und Kasse bestimmen normale Marktkräfte die Dynamik, die beiden Logpreise verhalten sich ungefähr wie ein Random Walk und sind frei von Arbitrageeffekten und von der Kointegrationsbeschränkung. Der Fehlerkorrekturkoeffizient dieses Regimes soll insignifikant sein.
- Im lokalen Trendmodell ist der latente Zustand μt ein reiner Random Walk mit Startwert μ1: μt plus 1 gleich μt plus ηt, ηt normal mit Mittel null und Varianz σ²η.
- Die Beobachtung ist dieser Random Walk plus Messrauschen, yt gleich μt plus et. Ohne Messfehler, σe gleich 0, fällt yt mit dem Random Walk zusammen und ist ein ARIMA(0,1,0).
- Für die realisierte Volatilität ist μt die nicht direkt beobachtete Logvolatilität und entwickelt sich nach diesem Random-Walk-Modell. yt ist ihr Logarithmus, gebaut aus Hochfrequenzdaten und mit Mikrostrukturrauschen behaftet.
- Im CAPM mit zeitvariablen Koeffizienten folgen Achsenabschnitt und Steigung Random Walks: αt plus 1 gleich αt plus ηt und βt plus 1 gleich βt plus εt, mit unabhängigen gaußschen Innovationen der Varianzen σ²η und σ²ε.
- Die diffuse Initialisierung des lokalen Trendmodells behandelt das latente Random-Walk-Niveau bei unendlicher Startvarianz so, dass μ2|1 gleich der ersten Beobachtung y1 wird und die Varianz Σ2|1 gleich σ²e plus σ²η ist.
- Ist die Varianz der Steigungsinnovation σς gleich 0, folgt das Trendniveau μt einem Random Walk mit Drift β1.
- Sind σς und ση beide null, ist μt kein Random Walk, sondern ein linearer deterministischer Trend.
- Die übliche Trendkomponente setzt μt plus 1 gleich μt plus βt plus ηt und lässt die Steigung selbst als Random Walk laufen, βt gleich βt minus 1 plus ςt.
- Die lokale Trendkomponente im Komponentenmodell erfüllt µt+1 = µt + ηt mit ηt ∼ N(0, σ²η).
- Aufgabe 11.2 schätzt das lokale Trendmodell der Gleichungen (11.1) und (11.2) für die Logarithmen der realisierten Alcoa-Volatilität und fragt nach den Schätzungen von σe und ση.
- Die Rechtfertigung fast zufälliger Marktbewegungen hat eine Teilindustrie von Rauscherzeugern hervorgebracht, die erklären, warum die Preise gestern um 2 Prozent gestiegen oder gefallen sind.
- Cutler et al. (1989) finden, dass über die Hälfte der 50 größten Bewegungen des US-Aktienmarkts zwischen 1947 und 1987 in keiner Beziehung zu Fundamentaldaten steht. Die von der Presse genannten Ursachen sind meist nicht besonders wichtig.
- Bei Handzic (2001) ist die naive Prognose ein Random Walk: Die beste Schätzung der heutigen Produktionsquote ist der Absatz von gestern. Solche Modelle ignorieren den Kontext und schneiden gewöhnlich schlecht ab.
- Ein RNE von 1 bedeutet Gleichstand mit diesem Random Walk. Ein Wert unter 1 ist eine Verbesserung gegenüber ihm.
- Die Gruppe mit nur einem Informationshinweis verbesserte den Random Walk knapp. Die Gruppe mit allen drei Hinweisen unterbot den Random Walk und zugleich die informationsärmere Gruppe deutlich.
- Aus der Aussage der Effizienzmarkthypothese, dass der Preis alle verfügbaren Informationen voll widerspiegelt, wurde abgeleitet, dass aufeinanderfolgende Preisänderungen unabhängig und meist auch identisch verteilt sind; beide Hypothesen zusammen bilden das Random-Walk-Modell.
- Das Random-Walk-Modell verlangt zusätzlich, dass die Wahrscheinlichkeitsdichte für alle Zeiten gleich ist; Ehlers hält das Modell für klar fehlerhaft.
- Random-Walk-Rauschen (Brownsche Bewegung) hat keine Korrelation zwischen den Inkrementen, und Brownsche Pfade lassen sich aus einer Funktion mit spektraler Dichte proportional zu 1/F^α erzeugen.
- Ein Hurst-Koeffizient von 0,5 zeigt einen echten Random Walk (Brownsche Zeitreihe) an.
- Louis Bachelier verglich 1900 in seiner Dissertation Käufer und Verkäufer am Aktienmarkt mit der Zufallsbewegung von Teilchen in einer Flüssigkeit und schloss, Kursbewegungen seien zufällig und Vorhersagen unmöglich.
- Jules Regnault sagte 1863 mit einem Zufallsmodell, die Abweichung der Aktienkurse sei direkt proportional zur Quadratwurzel der Zeit.
- Bachelier modellierte als Erster stochastische Prozesse genau; sie heißen Brownsche Bewegung nach Robert Brown, der 1826 die Zufallsbewegung von Pollenkörnern in Wasser bemerkte.
- Einstein erklärte die Brownsche Bewegung 1905 mathematisch; Bachelier hatte das fünf Jahre früher in der Dissertation getan und war mit seiner Wahrscheinlichkeitstheorie seiner Zeit voraus.
- Bacheliers Dissertation erschien 1900 als The Theory of Speculation, blieb lange unbeachtet und wurde Mitte der 1950er von Leonard Savage wiederentdeckt, der Postkarten an etwa ein Dutzend Ökonomen schickte.
- Viele Akademiker hielten Aktienrenditen für einen Random-Walk-Prozess ähnlich der Brownschen Bewegung, bei dem der Wettbewerb um vorhersagbare Muster Preisänderungen zufällig und unvorhersagbar macht.
- Akademiker begannen, Persistenz der Aktienkurse durch positive serielle Korrelation zu dokumentieren, was der Random-Walk-Theorie der Kursbewegung widerspricht.
- Die Joint Hypothesis besagt, Effizienz lasse sich nur relativ zu einem Modell der Gleichgewichtsrenditen beurteilen: kann das Modell den Markt vorhersagen, ist entweder das Modell falsch oder der Markt nicht effizient.
- Mandelbrot: selbst wenn Preise nicht autokorreliert sind, ist ihre Volatilität über die Zeit korreliert, große Ausschläge clustern, und die Unabhängigkeitsannahme ist damit falsch.
- Manche Kommentatoren sagen, die Aktienkurse folgten einem Random Walk. Sie meinen damit, dass künftige Kursänderungen nicht prognostizierbar sind und deshalb niemand eine abnormale Rendite verdienen kann.
- Penman gibt als Hinweis: Sind alle Anleger passiv und kaufen nur Indexfonds, fließt keine Information in die Preise ein.
- Er fragt, ob die Kurse einem Random Walk folgten, wenn alle Anleger Fundamentalanleger wären, die gesamte verfügbare Information zur Preisbildung nutzten und sich über die Bedeutung dieser Information einig wären.
- Marktwerte folgen einem Random Walk. Änderungen des Marktwerts prognostizieren künftige Änderungen deshalb nicht.
- Unrealisierte Gewinne und Verluste aus der Marktbewertung von Beteiligungen unter 20 Prozent sind transitorisch zu behandeln. Der Marktwert der Bestände zeigt ihren Wert, die Änderung des Marktwerts nicht.
- Unrealisierte Ergebnisse aus der Fair-Value-Option sind ebenfalls transitorisch, außer sie saldieren eine Komponente des Core-Ergebnisses. Währungs- und Derivateergebnisse einer Industriefirma haben den Erwartungswert null, auch wenn sie jedes Jahr auftreten.
- Die Random-Walk-Theorie ist eine Erweiterung der Effizienzmarkthypothese und behauptet, dass Assetpreise sich zufällig bewegen, unabhängig vom inneren Wert.
- Das stärkste Argument gegen die technische Analyse ist die Effizienzmarkthypothese, wonach vergangene Preise die Zukunft nicht vorhersagen können.
- Eugene Fama von der University of Chicago fand signifikante Evidenz, dass die Effizienzmarkthypothese gültig ist.
- Samuelson (1965) und Mandelbrot (1966) bewiesen frühe Theoreme, dass in Wettbewerbsmärkten mit rationalen risikoneutralen Investoren die Renditen unvorhersagbar sind und Werte sowie Preise Random Walks folgen.
- In komplizierteren Modellen mit risikoaversen Investoren, im Zeitverlauf wechselndem Risiko und wechselnder Risikotoleranz wird nicht mehr vorhergesagt, dass die Kurse Random Walks folgen; die Rationalität impliziert weiter nur, dass überlegene risikoadjustierte Renditen unmöglich sind.
- Unter Risikoneutralität reduziert sich die schwache Effizienzmarkthypothese auf die Random-Walk-Hypothese, also darauf, dass Aktienrenditen anhand vergangener Renditen völlig unvorhersagbar sind (Fama 1965).
- Bernard vermutet anhand der Gewinnreihen 1974 bis 1986, die Marktteilnehmer glaubten, Gewinne folgten einem Random Walk, und unterreagierten auf Gewinnmeldungen, weil sie die positiven Autokorrelationen der Gewinnänderungen nicht erkennen.
- Die gemessenen Autokorrelationen der Quartalsgewinnänderung gegenüber dem Vorjahresquartal betragen bei 2.626 Firmen etwa 0,34, 0,19, 0,06 und −0,24 bei Lags von einem bis vier Quartalen, also kein reiner Random Walk.
- Das Sentiment-Modell unterstellt dagegen, dass die Gewinne tatsächlich einem Random Walk folgen, die Anleger aber typischerweise Mean Reversion annehmen und die Gewinne für stationärer halten, als sie sind.
- Autokorrelationen der Renditen auf Tageshorizont, Lehmann (1990), hält Shleifer für ein Verhaltensmodell nicht für wesentlich, weil sie sich durch das Pendeln der notierten Preise zwischen Geld- und Briefkurs erklären lassen.
- Die Gewinne folgen einem Random Walk N_t = N_{t−1} + Y_t. Das ist nicht ganz genau, weil die Gewinnwachstumsraten auf ein bis drei Quartale leicht positiv autokorreliert sind; die Annahme dient der Konkretheit.
- Entscheidend für die Unterreaktion ist, dass die Anleger die Gewinne zeitweise für stationärer halten, als sie wirklich sind.
- Bei Risikoneutralität und konstantem Diskontsatz sind die Renditen unprognostizierbar, wenn der Anleger den wahren Prozess kennt, Samuelson (1965). Prognostizierbarkeit entsteht nur, weil er das falsche Modell benutzt.
- Kennt er den Random Walk, ist der bedingte Erwartungswert von N_{t+j} gleich N_t und der Preis gleich N_t/δ. Im Modell weicht der Preis davon ab, weil er eine Mischung aus Modell 1 und Modell 2 benutzt, die beide keine Random Walks sind.
- Proposition 1: P_t = N_t/δ + Y_t (P1 − P2 q_t). Der erste Term ist der Preis bei korrektem Random Walk, der zweite die Abweichung; P1 und P2 hängen von π_L, π_H, λ1 und λ2 ab.
- Nach einer Serie positiver Schocks erwartet der Anleger einen weiteren positiven Schock; unter dem Random Walk geht der nächste Gewinn gleich wahrscheinlich hinauf oder hinunter.
- Der Anleger nimmt den Random Walk nie in sein Modell auf und lernt ihn deshalb auch nach einer sehr langen Reihe nicht. Läge er im Träger der Vorverteilung, würde er ihn mathematisch irgendwann lernen.
- Die Simulation erzeugt mit dem wahren Random Walk 2.000 unabhängige Gewinnfolgen von je sechs Realisationen, eine Periode ungefähr ein Jahr. Die Schockvolatilität ist konstant und nicht proportional zum Gewinnniveau, deshalb können Gewinne und Preise negativ werden; der Betrag von Y wird klein gegen den Startgewinn N_1 gewählt, die Stichprobe bleibt bei sechs Jahren, und es zählt das Vorzeichen mehr als der Betrag.
- Die Random-Walk-Theorie der Preise besagt, dass Preisänderungen im Zeitablauf einem Random Walk folgen, und hat die ersten Tests der zeitlichen Preiseigenschaften angestoßen.
- Eine serielle Korrelation von null weist die Idee zurück, aus vergangenen Preisänderungen auf künftige zu schließen, und ist mit unkorrelierten aufeinanderfolgenden Änderungen vereinbar.
- Lange Ketten von Anstiegen und Rückgängen allein sind kein Beleg gegen den Zufall, weil solches Verhalten mit Preisänderungen im Random Walk vereinbar ist.
- Erst die Wiederkehr solcher Ketten kann als Beleg gegen Zufälligkeit der Preise gelten.
- Die Effizienzmarkthypothese hat nach Burton G. Malkiel, A Random Walk down Wall Street, 4. Auflage, 1985, S. 174–175, drei Formen.
- Die schwache Form besagt, vergangene Aktienkurse lieferten keine nützliche Information über die künftige Kursrichtung. Die technische Analyse vergangener Kursschwankungen kann Anlegern nicht helfen.
- Die halbstrenge Form besagt, keine veröffentlichte Information helfe, unterbewertete Papiere auszuwählen, weil der Markt alle öffentlich verfügbare Information bereits in die Kurse eingepreist hat.
- Die strenge Form besagt, keine Information, öffentlich oder privat, nütze den Anlegern. Aus halbstrenger und strenger Form folgt, dass Fundamentalanalyse nutzlos ist und Anleger Aktien ebenso gut zufällig wählen könnten.
- Klarman hält nur die schwache Form für gültig und die technische Analyse für Zeitverschwendung. Der Markt nimmt neue Information in die Preise auf, die Kurse sind weder zufällig noch ignorieren sie verfügbare Information völlig, doch der Markt ist weit von Effizienz entfernt.
- Im Nagelbrett, auch Quincunx oder Galton-Brett, folgt die Kugel einem Random Walk. An jedem Nagel geht sie mit 50 Prozent nach links und mit 50 Prozent nach rechts. Nach dem Eintritt lässt sich der Weg weder ändern noch vorhersagen.
- Viele Kugeln häufen sich in der Mitte und werden nach außen seltener. Unendlich viele Kugeln nähern eine symmetrische Glockenkurve an, mit dem Gipfel in der Mitte und mit Schwänzen, die vom Zentrum weg nach unten laufen.
- Dieselbe Kurve kann das Ergebnis von 15 Münzwürfen darstellen. Trog 0 ist keinmal Kopf, Trog 15 ist fünfzehnmal Kopf. Alles Kopf oder alles Zahl wäre überraschend. Ein Ausgang dazwischen ist wahrscheinlicher, wenn die Münze ausgeglichen ist.
- Wird die Seitwärtsbewegung als Kurs des Underlyings und die Abwärtsbewegung als Zeit gelesen, stehen die Kurven für Preisverteilungen bei mittlerer, niedriger und hoher Volatilität, sofern der Kurs einem Random Walk folgt. Weniger Seitwärtsbewegung ergibt einen höheren Gipfel und schmalere Schwänze. Größere Seitwärtsschritte ergeben einen niedrigeren Gipfel und eine schnellere Ausbreitung. Die Verteilung bleibt normal.
- Louis Bachelier nahm als Erster an, die Preise des Underlyings seien normalverteilt. Die Annahme hat logische Probleme und wurde später angepasst. In der angepassten Form trägt sie viele Preismodelle, darunter Black-Scholes.
- Black-Scholes nimmt an, die Preise folgen einem Random Walk bei konstanter Volatilität. Auf einem einzelnen solchen Pfad weicht der Wert aus dem dynamischen Hedging fast sicher vom Black-Scholes-Wert ab; im Mittel über sehr viele normalverteilte Pfade derselben Volatilität liegt jeder Strike nahe am Modellwert.
- Der Kurs einer Anleihe folgt keinem Random Walk. Gegen Fälligkeit läuft er unausweichlich auf Pari zu und hat bei Fälligkeit einen festen, bekannten Wert, unabhängig vom Zinsniveau.
- Selbst wenn die Zinsen zufällig laufen und ihre Volatilität konstant ist, ändert sich die Preisvolatilität von Zinsinstrumenten über die Zeit, weil verschiedene Restlaufzeiten verschieden stark auf Zinsänderungen reagieren. Ein Black-Scholes-Modell ist dafür ungeeignet.
- Akademische Finanzökonomen bezeichnen die Aktienmärkte als Phänomene aus innerem Wert und Random Walk. Die meisten Fundamentalanalysten schlagen den Markt deshalb nicht; nur sehr wenige, die schwer entdeckbare Daten finden, erzielen Überrenditen.
- Nach der Effizienzmarkthypothese enthält der aktuelle Kurs alle dem Markt verfügbare Information, und nur neue Information ändert die Kurse. Weil neue Information zufällig eintrifft, gibt es keinen Grund, systematische Bewegungen von Kursen oder Renditen zu erwarten.
- Fama (1965, 1970) und andere prüften die Hypothese früh. Das Spektrum reicht von der Chartisten- oder Technikerthese, vergangene Kurse prognostizierten künftige, bis zur Fundamentalthese, unterbewertete Aktien ließen sich über berichtete Gewinne, Umsätze, Kurs-Gewinn-Multiples und andere ökonomische, bilanzielle oder finanzielle Daten finden.
- Bei so vielen Analysten, die Schnäppchen und überteuerte Leerverkaufskandidaten suchen, halten die Vertreter der Effizienzmarkthypothese es für unmöglich, den Gesamtmarkt dauerhaft zu übertreffen.
- In den Quellen des Kapitels stehen Fama, „Random Walks in Stock Market Prices“, Financial Analysts Journal, September–Oktober 1965, S. 55–59, und Fama, „Efficient Capital Markets: A Review of Theory and Empirical Work“, Journal of Finance, Mai 1970, S. 383–423, sowie Cootner als Herausgeber von The Random Character of Stock Market Prices, M.I.T. Press, Cambridge 1964.
- Die Zusammenfassung des Kapitels wiederholt die Effizienzmarkthypothese: neue Information trifft zufällig ein, deshalb ist kein Grund für systematische Bewegungen von Kursen oder Renditen zu erwarten.
- Der Crash von 1929 ist für die Autoren ein Beleg, dass Markteffizienz gelten mag, aber nur in einer Welt, in der die Teilnehmer überhaupt nicht rational sind.
- Die frühesten empirischen Arbeiten zur Random-Walk-Hypothese richteten sich gegen technische Analysten, die aus vergangenen Preisbewegungen künftige Bewegungen und übernormale Gewinne vorhersagen wollten.
- Cootner (1964, S. 232): Außer der Wertsteigerung durch einbehaltene Gewinne ist die bedingte Erwartung des morgigen Preises gegeben den heutigen der heutige Preis. Neue Information tritt ohne Grund nichtzufällig auf, also sollten Preisänderungen von Periode zu Periode zufällig und statistisch unabhängig sein.
- Die frühen Arbeiten zeigten statistische Unabhängigkeit aufeinanderfolgender Preisänderungen, keine dem Buy-and-Hold statistisch überlegenen mechanischen Regeln und Preisänderungen von Transaktion zu Transaktion als unabhängige, identisch verteilte Zufallsvariablen mit endlichen Varianzen. Nach dem zentralen Grenzwertsatz sind die Änderungen über zahlreiche Transaktionen dann normalverteilt, siehe Fama, S. 399.
- Neuere Theorie: Preisänderungen folgen keinem echten Random Walk mit Erwartungswert null, sondern einem Submartingal mit Erwartungswert größer als null.
- Ein Martingal setzt die bedingte Erwartung der (n+1)-ten Beobachtung gleich der n-ten. Oft wird E(Pt gegeben It−1) gleich Pt−1 angenommen. Ein Submartingal hat E(Pt gegeben It−1) größer oder gleich Pt−1, und Aktienkurse werden allgemein so modelliert.
- Ein Random Walk ist die sehr strenge Martingalform, die nicht nur den Mittelwert, sondern die gesamte Verteilung als unverändert annimmt. Die verfeinerte Theorie kann langfristige Preistrends und eine sehr bescheidene serielle Korrelation akzeptieren.
- Sind finanzielle Logrenditen nicht iid, widerspricht das der verbreiteten Random-Walk-Hypothese für die zeitdiskrete Entwicklung der Logpreise oder Indexstände.
- Sind die Logrenditen weder iid noch normal, widerspricht das der geometrischen Brownschen Bewegung für die zeitstetige Preisentwicklung, auf der die Black-Scholes-Merton-Preistheorie beruht.
- Die Ljung-Box-Tests der 30 Dow-Jones-Titel 1993 bis 2000 liefern besonders für die Beträge der Tagesrenditen starke Evidenz gegen die iid-Hypothese und damit gegen diesen Random Walk der Logpreise.
- Lo und MacKinlay (1999) behandeln die Random-Walk-Hypothese für Aktienrenditen und ihre Schwächen.
- Ein echter geometrischer Random Walk hat in jeder Minute 50 Prozent Chance auf plus 1 Prozent und 50 Prozent auf minus 1 Prozent.
- Wer diese Aktie kauft, verliert langfristig und ohne Finanzierungskosten Geld, und zwar 0,005 Prozent oder 0,5 Basispunkte pro Minute. Die Antwort, die Position bleibe flach, ist falsch.
- Die durchschnittliche zusammengesetzte Rendite eines geometrischen Random Walk ist nicht die Einperiodenrendite m, hier null, sondern g = m − s hoch 2 / 2. Das folgt aus der Wachstumsformel mit Hebel f = 1 und risikofreiem Satz r = 0.
- Das geometrische Mittel ist stets kleiner als das arithmetische Mittel, außer alle Werte sind identisch. Ist das arithmetische Mittel der Renditen null, muss die zusammengesetzte Durchschnittsrendite negativ sein.
- Risiko senkt damit immer die langfristige Wachstumsrate.
- Handelsstrategien sind nur profitabel, wenn die Kurse mean-reverting oder im Trend sind. Folgen sie einem Random Walk, ist Handel vergeblich.
- Die akademische Forschung findet Aktienkurse im Durchschnitt sehr nah am Random Walk. Das schließt Mean Reversion oder Trend unter besonderen Bedingungen und auf einem bestimmten Zeithorizont nicht aus.
- Die meisten Aktienkursreihen sind nicht stationär. Sie zeigen einen geometrischen Random Walk, der sie immer weiter von ihrem Ausgabekurs entfernt.
- Eine stationäre Reihe entfernt sich nie immer weiter von ihrem Anfangswert und ist I(0). Ein geometrischer Random Walk der Kurse ist das Gegenstück dazu.
- Thorp 1969: In akademischen Kreisen ist die Auffassung verbreitet, Aktienkurse seien in erster Ordnung ein Random Walk und Kursänderungen lognormal mit einem bestimmten Mittel und einer bestimmten Standardabweichung.
- Praktiker bestreiten diese Auffassung. Ein Teil des Streits kommt von Ansprüchen, die nicht wissenschaftlich geprüft werden, ein Teil vom Erfolg weniger Praktiker, die viel mehr Information als nur die vergangene Preishistorie nutzen.
- Eine damals neue Studie legt nahe, dass relative Stärke einer Preisreihe anhält und vergangene Preise damit einen gewissen Wert für die Prognose künftiger Preise haben.
- Thorp 1971: Es scheint keine etablierte Methode zu geben, die Wertpapierpreise allgemein mit einer Kante von auch nur wenigen Prozent prognostiziert. Der Random Walk ist das beste heutige Modell der Wertpapierpreise.
- Diese Prognoselücke und der Umfang der nötigen Inputs sind Schwierigkeiten jeder Portfolioauswahl, auch der von Kelly und der von Markowitz.
- Unter einer festen Strategie ist der Logarithmus des Vermögens ein Random Walk. Der Zuwachs je Periode ist der Logarithmus der mit den Anteilen gewichteten Bruttorendite und ein stationärer Sprungprozess.
- Alternativ lässt sich der diskrete Vermögensprozess durch eine geometrische Brownsche Bewegung annähern, wie bei Ethier (1987).
- Wahrscheinlichkeit und erwartete Zeit der Erstpassage werden über diesen additiven Random Walk berechnet. Eine Lösung der Trefferwahrscheinlichkeit hat die Form einer Linearkombination von Exponentialtermen, deren Basen die Gleichung E[θ hoch Sprung] = 1 erfüllen, im Anschluss an Feller (1962).
- Die Logpreise bilden einen arithmetischen Random Walk mit normalen Inkrementen, den Logarithmen der Bruttorenditen. Das diskrete Modell ist das Analogon der geometrischen Brownschen Bewegung.
- Der Vorwärtsprozess der Preise ist ein Random Walk mit intertemporal unabhängigen Inkrementen. Die Randverteilung der Logpreise zur Zeit t ist normal mit Mittel μ t und Kovarianz t Σ plus t² Γ.
- Der Logarithmus des angesammelten Vermögens ist unter der Portfoliopolitik ebenfalls ein arithmetischer Random Walk. Deshalb lässt sich die periodenweise Drawdown-Wahrscheinlichkeit auf die einperiodige Portfoliorendite zurückführen.
- Brownsche Bewegung und ein Random Walk sind nicht stationär. Das typische Beispiel eines stationären ergodischen Prozesses ist eine Folge unabhängiger identisch verteilter Zufallsvariablen.
- Oft wird angenommen, die Renditen seien unabhängig, sodass der Preis einen geometrischen Random Walk bildet. Dieses Postulat ist stärker als die bloße Stationarität der Renditen und steht im Zentrum der klassischen Preistheorie von Black, Scholes und Merton.
- Folgt der Preis einem geometrischen Random Walk, ist die Menge seiner Werte im Allgemeinen unbeschränkt, und zu jedem Wert gibt es einen kleineren und einen größeren. Bei iid-Renditen haben hoch und tief keine Bedeutung.
- Ein stationärer Prozess wird als ein zum Martingal entgegengesetzter Begriff beschrieben. Über einen endlichen Horizont gibt es genau dann keine Arbitrage, wenn ein äquivalentes Martingalmaß existiert.
- Die Stationarität der Renditen ist ein Merkmal des Binomialmodells von Cox, Ross und Rubinstein. Sie lässt erwartetes exponentielles Wachstum, Mean Reversion, Volatilitätscluster und lange Erinnerung zu.
- Bei iid-Münzwurfrenditen ändert sich das Auf- und Abwärtspotenzial eines Assets über die Zeit nicht. Das Asset ist zu keinem Zeitpunkt billig oder teuer.
- Im Binomialbeispiel folgt der riskante Preis einem geometrischen Random Walk: Er springt mit gleicher Wahrscheinlichkeit um den Faktor u > 1 nach oben oder um 1/u nach unten. Beide Titel haben die Wachstumsrate null; die Volatilität des riskanten Titels ist ln u.
- Im stetigen Beispiel genügen die Preise unabhängigen geometrischen Brownschen Bewegungen dS/S = μ dt + σ dW mit Startwert 1. Die explizite Lösung ist S = exp[μt − (σ²/2)t + σ W].
- Das Gesetz der großen Zahlen hebt wiederholte unabhängige Risiken nicht auf. Viele gleichartige Risiken zu stapeln verstärkt das Risiko wie die Wurzel aus n.
- Bei iid-Renditen eines geometrischen Random Walk haben hoch und tief keine Bedeutung, weil die Wertemenge unbeschränkt ist und zu jedem Preis ein kleinerer und ein größerer Wert existiert.
- Der Randomness Bias hat zwei Seiten: die Annahme, der Markt sei zufällig und Preise bewegten sich nach Zufall, und falsche Annahmen darüber, was solcher Zufall bedeuten würde.
- Tops und Bottoms zu suchen gefällt, weil angenommen wird, der Markt könne und werde jederzeit drehen.
- Der Markt kann Merkmale von Zufälligkeit haben, ohne zufällig zu sein. Balkencharts aus einem Zufallszahlengenerator sehen aus wie Marktcharts. Aussehen wie Zufall ist nicht Zufall sein.
- Marktdaten unterscheiden sich von normalverteilten Zufallsreihen, weil die Preisverteilung extreme Ränder hat, die aus solchen Zufallspreisen nie vorhersagbar wären.
- Die Stichprobenvariabilität wird mit mehr Daten immer größer. Der Rückgang des S&P um 500 Punkte am 19. Oktober 1987, innerhalb eines Jahrzehnts nach Start des Kontrakts, wäre aus einer Zufallsreihe schwer vorherzusagen. Er käme vielleicht einmal in 10.000 Jahren vor, geschah aber und könnte innerhalb eines Jahrzehnts wieder geschehen.
- Am 27. Oktober 1997 fiel der S&P um 70 Punkte, und am nächsten Tag betrug die Tagesspanne 87 Punkte.
- Preisverteilungen neigen zu unendlicher oder nahezu unendlicher Varianz. Extremere Szenarien als vorgestellt stehen unmittelbar bevor, und jede abgeleitete Risikoschätzung wird deutlich unterschätzt.
- Selbst wenn die Märkte zufällig wären, wird Zufall missverstanden. Ein langer Trend in einer Zufallsfolge gilt als nicht zufällig, und es werden Theorien und unberechtigte Kausalität gesucht, wo keine sind.
- Der Gambler's Fallacy ist die Überzeugung, ein etablierter Trend in einer Zufallsfolge oder im Markt werde jederzeit drehen. Nach vier steigenden Tagen wird ein fallender Tag erwartet.
- Top- und Bottom-Fishing ist nach Tharp die schwierigste Art zu handeln, weil Märkte nicht zufällig sind und selbst zufällige Märkte lange Serien haben können.
- Ohne Trends wäre eine ziemlich zufällige Verteilung der Preisänderungen zu erwarten. Die Verteilung der Preisänderungen über die Zeit zeigt in fast jedem Markt einen sehr langen Schwanz in Richtung der großen Preisänderungen.
- Diese abnormal großen Preisänderungen über kurze Zeit würde man durch Zufall in einem gegebenen Zeitraum nie erwarten. Sie machen die Trendfolge funktionsfähig, und man sieht sie ständig.
- Gäbe es keine Trends, bräuchte es keine organisierten Märkte. Produzenten könnten ohne Hedge verkaufen, Endabnehmer wüssten, dass sie die Ware zu einem vernünftigen Preis bekommen, und Aktien würden nur wegen der Dividende gekauft. Blieben Trends längere Zeit aus, würden diese Märkte wahrscheinlich aufhören zu existieren.
- Der Effizienzbegriff der Effizienzmarkthypothese stützt sich auf die Random-Walk-Theorie von Burton G. Malkiel in „A Random Walk Down Wall Street“.
- Das Modell zeigt, dass sich der Preis in zufälligen und unvorhersagbaren Bewegungen entwickelt, sodass sich nach dieser Hypothese keine Verhaltensmuster finden lassen, die wiederkehrend Renditechancen erzeugen.
- Der zufällige Marktansatz besagt, dass der aktuelle Preis bereits die gesamte Information über vergangene Ereignisse und über künftig erwartete Ereignisse enthält.
- Damit ist die Information über das Asset vollständig eingepreist, und die künftige Preisaktion ist nicht prognostizierbar.
- Zufälligkeit meint, dass hinter der Marktbewegung keine logische Absicht steht, sondern eine Preisschwankung.
- Sie entsteht aus den unzähligen Variablen des Marktes; niemand kann wissen, wie die übrigen Teilnehmer handeln werden.
- Wüsste es jemand, würde er ein deterministisches System einsetzen, das jedes Mal das richtige Ergebnis vorhersagt.
- Zufälligkeit stützt sich auf Markteffizienz, Determinismus auf Ineffizienz.
- Wären Effizienzmarkthypothese und Zufälligkeit gültig, wären wiederkehrende Gewinne unmöglich; große Akteure haben mit technischer, fundamentaler und quantitativer Analyse dennoch gewonnen.
- Ein vollständig deterministisches Modell ohne Zufall ergäbe Strategien mit 100 Prozent Erfolgswahrscheinlichkeit, was nach dem Text nicht vorliegt.
- Finanzmärkte bestehen deshalb aus einem Anteil Zufall und einem Anteil Determinismus, ohne zuschreibbare Proportion.
- Andrew Lo schloss 1988 in „Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test“ mit einem einfachen mathematischen Modell, dass die Aktienmarktrenditen von September 1962 bis Dezember 1985 nicht zufällig waren.
- Tests gegen die Zufälligkeit zeigen zeitweise deterministisches Verhalten mit gewisser Vorhersagekraft und damit eine Anomalie; der Trader soll diesen Vorteil identifizieren und ausnutzen.
- Der deterministische Ansatz führt Preisbewegungen auf externe Faktoren zurück: Kennt man sie, lässt sich die künftige Preisaktion prognostizieren und durch richtige Interpretation Gewinn erzielen.
- Beim Wurf einer fairen Münze wächst die erwartete Differenz zwischen der Zahl der Köpfe und der Zahl der Zahlen in N Versuchen wie N hoch 1/2. Das ist ein Kennzeichen der Brownschen Bewegung.
- Allgemein gilt für die Spannweite R ungefähr c mal N hoch h. Im Münzwurf ist der Skalenexponent h gleich 0,5, Gleichung 9.9.
- Hurst (1951) verallgemeinerte diesen Sonderfall h gleich 0,5. Die reskalierte Spannweite erfüllt R/S gleich (a mal N) hoch h.

## Funktionsweise

- Die Hot Hand, eine angebliche Serie überdurchschnittlicher Treffsicherheit, ist nach strenger statistischer Analyse der Spielerleistung eine Illusion; die Intuition erwartet zu Unrecht, dass Zufallsprozesse wechseln statt zu serien.
- Ob ein Wurf trifft, bestimmen nichtzufällige Faktoren, vor allem das Können der beteiligten Spieler, und nicht die jüngste Trefferquote; dass die Serien nicht länger sind, als der Zufall erlaubt, bedeutet nicht, die Leistung sei zufallsbestimmt.
- Das Nervensystem sieht Formen, ob sie real sind oder nicht; John Elder nennt das den Effekt, Hasen in den Wolken zu sehen.
- Intuitive Urteile in hoch unsicheren Lagen wie den Finanzmärkten sind verzerrungsanfällig, und die spezifische Verzerrung subjektiver Techniker ist, Trends und Muster auch dort zu sehen, wo diese Strukturen nicht wirklich vorliegen.
- Die fehlerhafte Kette lautet: Zufallsdaten sollten formlos und ohne Muster aussehen; dieses Bild gelte für jede Stichprobe unabhängig von der Beobachtungszahl; eine kleine Stichprobe passt nicht dazu; also sei sie nichtzufällig erzeugt; nichtzufällige Prozesse seien prognostizierbar, also lohne die Suche nach Mustern.
- Der Hauptfehler dieser Kette ist die Missachtung der Stichprobengröße und damit des Gesetzes der großen Zahlen.
- Auf Basis der Repräsentativität wird angenommen, ein zufälliger Prozess müsse Daten erzeugen, die zufällig aussehen; jede Abweichung von diesem Stereotyp wird als Zeichen eines nichtzufälligen Prozesses gelesen.
- Aktiencharts entsprechen der intuitiven Vorstellung von Ordnung; ob eine prognostizierbare Struktur per Augenschein erkannt werden kann, ist damit nicht beantwortet, denn Märkte können teilweise nichtzufällig sein.
- Ehlers unterstellt genug Marktteilnehmer für eine statistische Random-Walk-Analyse, mit zwei Einschränkungen: Preise können sich nur in einer Dimension auf oder ab bewegen, und die Zeit schreitet monoton voran.
- Beim Drunkard’s Walk bewegt sich ein Betrunkener auf einem eindimensionalen Gitter regelmäßig verteilter Punkte und macht nach jedem Münzwurf einen Schritt nach rechts oder links; nach n Schritten kann er an einem von 2n + 1 Orten sein.
- Lässt man Gitterabstand ΔL und Schrittzeit ΔT so gegen null gehen, dass (ΔL)²/ΔT gleich der Diffusionskonstante D bleibt, folgt die Verteilung der Auslenkung der Diffusionsgleichung.
- Der einfache Drunkard’s Walk hat kein Analogon zu Momentum. Bewegt sich der Betrunkene mit Wahrscheinlichkeit p in dieselbe Richtung wie zuvor und mit 1 − p in die Gegenrichtung, ergibt sich im Grenzfall nicht die Diffusionsgleichung, sondern die Telegrafengleichung; p = 1/2 ist der gewöhnliche Drunkard’s Walk.
- Die Telegrafengleichung beschreibt Diffusion in begrenzten Bereichen mit x² < c²t² und beschreibt harmonische Bewegung von P(x, t).

## Voraussetzungen


## Anwendung im Trading

- Nach Ehlers ergibt gleich verteilte Schrittwahrscheinlichkeit den Trendmodus (Diffusionsgleichung), und eine verzerrte Wahrscheinlichkeit der Bewegungsrichtung ergibt den Zyklusmodus (Telegrafengleichung).
- Fragen sich die Trader „Geht der Markt hoch oder runter?“, ist die Wahrscheinlichkeit etwa 50 zu 50 und es entsteht ein Trendmodus; lautet die Frage „Setzt sich der Trend fort?“, gilt die Telegrafengleichung und es entsteht ein Zyklusmodus.
- Im Rauchfahnen-Bild entspricht die Verbreiterung der Fahne der abnehmenden Genauigkeit von Trendpreisprognosen weiter in der Zukunft.
- Wie Flussmäander sind Marktzyklen kurzfristig kohärent, über längere Spannen aber zufällig; man kann diese kurzfristigen Zyklen messen und nutzen, wenn man weiß, dass sie längerfristig kommen und gehen.
- Weil die DSP-Werkzeuge Zyklen analysieren, lässt sich ein Trendmodus nach Ehlers daran festmachen, dass der Zyklusmodus versagt; mit zwei Modi kann man die Handelsstrategie zwischen ihnen umschalten.

## Regeln und Kriterien

- Der Variance-Ratio-Test prüft die Null, dass der Hurst-Exponent wirklich 0,5 ist; h gleich 1 verwirft den Random Walk auf 90 Prozent, h gleich 0 lässt ihn zu.

## Risiken und Grenzen

- Eine Handelsregel auf einem Random Walk über historische Simulationen zu kalibrieren, führt zu Backtest-Overfitting, weil eine zufällig günstige Schwellenkombination gewählt wird.
- Backtests auf synthetischen Daten sollen verhindern, dass eine Strategie nur wegen eines statistischen Ausreißers auf einem einzelnen historischen Pfad gewählt wird.
- Diese Ergebnisse bedeuten nicht, dass Finanzmärkte zufällig und ohne gültige Trends und Muster sind; es gibt solide empirische Evidenz für Muster mit Vorhersagekraft.
- Die visuelle Inspektion ist trotzdem ein unzureichendes Mittel, solche Muster zu entdecken oder ihre Echtheit zu prüfen: Eine Methode, die echte Charts nicht von Fälschungen trennen kann, kann die echten nicht verlässlich analysieren.
- Finanzmärkte können in einem gewissen Grad nichtzufällig und damit prognostizierbar sein; die offene Frage ist, ob diese Struktur durch Augenschein und intuitive Beurteilung erkannt werden kann.
- Die Repräsentativitätsheuristik erzeugt ein falsches Stereotyp davon, wie Zufallsdaten aussehen sollten, nämlich formlos, ungeordnet und ohne jeden Trend; weicht eine Stichprobe davon ab, wird sie automatisch für das Produkt eines nichtzufälligen Prozesses gehalten.
- Man erwartet, die Wirkung ähnele der Ursache: Ist der erzeugende Prozess zufällig, sollten die Daten zufällig aussehen, und jede Abweichung von diesem Bild gilt als Zeichen eines nichtzufälligen Prozesses.
- Malkiel hält den Markt für zufällig; der Text teilt diese extreme Position nicht, stimmt aber zu, dass Menschen Ordnung in zufälligen Daten falsch wahrnehmen, und deshalb ist die visuelle Inspektion von Preischarts nicht vertrauenswürdig.
- In einer zufälligen Lichtfolge mit festen Anteilen von 70 und 30 Prozent suchen Menschen ein Muster, selbst wenn ihnen gesagt wird, die Folge sei zufällig. Frequency Matching trifft nur in 58 Prozent der Fälle, immer das häufigere Licht zu wählen in 70 Prozent.
- Ratten und Tauben wählen die optimale Strategie und schlagen damit die meisten Menschen. Wolford et al. (2000) führen das darauf zurück, dass Menschen auch in einer als zufällig bezeichneten Folge ein Muster vermuten und es entschlüsseln wollen.
- Der statistische Fall gegen die absolute Unabhängigkeit aufeinanderfolgender Preisänderungen war angesichts des Aufwärtstrends überraschend schwach. Die Herausforderung an die Techniker wurde, größere als normale Gewinne ihrer Regeln zu zeigen.
- Es wurde vertreten, Preisänderungen gehörten nicht zur Normalverteilung um einen Trend, sondern zu stabilen Pareto-Verteilungen, deren Grenzfall die Normalverteilung ist. Diese fat-tailed Verteilungen haben unendliche Varianz, sodass der übliche Portfolioansatz mit σ nicht verwendet werden kann. Fama (1965) zeigt eine ähnliche Analyse mit einem anderen Streuungsparameter.
- Effizienz ist eine notwendige Bedingung für das Gleichgewicht, aber nicht hinreichend. Ein Beweis der Kapitalmarkteffizienz bestätigt nicht alle Annahmen von Kapitel 9.

## Beispiele

- USD.CAD sieht in der Abbildung nicht stationär aus; die ADF-Statistik von etwa minus 1,84 verwirft die Null auf 90 Prozent nicht, der kritische Wert ist minus 2,594, und die AR(1)-Schätzung liegt bei 0,994120.
- Der Variance-Ratio-Test auf den Logpreisen von USD.CAD ergibt h gleich 0 und pValue gleich 0,367281, also rund 37 Prozent Wahrscheinlichkeit, dass die Reihe ein Random Walk ist.
- λ ist bei USD.CAD dennoch negativ, die Reihe trendet also zumindest nicht, und der Hurst-Exponent von 0,49 deutet auf schwache Mean Reversion.
- Bei Arditti unterschieden Chartisten echte Charts, gemischt mit Random-Walk-Charts, nicht genauer als ein Raten.
- Siegel legte vier echte und vier zufällige Charts, Abbildung 2.18, Wall-Street-Maklern vor, die sich für kompetente Chartleser hielten; sie konnten echt und zufällig nicht verlässlich trennen, und die echten Charts sind mit X markiert.
- Wirtschaftsstudenten, die gerade einen Kurs in technischer Analyse abgeschlossen hatten, lagen in einem gleichartigen Versuch auf dem Niveau des Ratens.
- Ein durchschnittlicher Basketballspieler trifft etwa 50 Prozent seiner Würfe; bei 20 Würfen in einem Spiel ist die Chance gut, vier, fünf oder sogar sechs Treffer in Folge zu haben, und was als Hot Hand gilt, ist dann nur eine für eine Zufallsfolge typische Serie.
- Eine formale Analyse der V-1- und V-2-Einschläge in London zeigte, dass sie vollständig mit einem Zufallsmuster vereinbar waren, obwohl die Karten sofort Cluster sehen ließen.
- Bei 5.000 Census Tracts in Kalifornien und 80 möglichen umweltbedingten Krebsarten liegen manche Tracts allein durch Zufall weit über dem Durchschnitt; manche solcher Cluster gehen wirklich auf Umweltgifte zurück, aber nicht immer und nicht annähernd so oft, wie die Intuition nahelegt.
- Prechter behauptet, das als Expertensystem umgesetzte EWAVES habe profitable Signale erzeugt und solle echte Preishistorien von Pseudopreishistorien eines Zufallsprozesses unterscheiden können. Stand Juni 2006 waren diese Ergebnisse nicht veröffentlicht.
- Ein Test, der echte von zufälligen Preisdaten unterscheidet, würde die Prognosekraft der objektiven Elliott-Wave-Signale nicht belegen. Nach Prechter wird ein getrennter Test dieser Behauptung ebenfalls durchgeführt.
- Scheitern hieße, dass künstlich erzeugte Zufallscharts von echten Preischarts nicht unterscheidbar sind und dass Elliott-Wave-Signale keine Gewinne erzeugen, die Zufallssignalen überlegen sind.
- Selbst wenn Elliott-Wave-Signale für sich genommen nutzlos sind, haben sie sich in einem multivariaten Modell durch Synergien mit anderen Indikatoren als wertvoll erwiesen.
- Die kleinen, aber statistisch signifikanten positiven Mittel der Logrenditen des wert- und des gleichgewichteten CRSP-Index passen zu einem Random Walk mit positivem Drift für den Logpreis.
- Die monatlichen Logrenditen von 3M von Februar 1946 bis Dezember 2008 folgen rt gleich 0,0103 plus at mit Residualstandardabweichung 0,0637, weil keine signifikante serielle Korrelation vorliegt; 0,0103 ist der Stichprobenmittelwert mit Standardfehler 0,0023.
- Setzt man den Logpreis vom Januar 1946 auf null, ist der kumulierte Logpreis die Summe der Logrenditen und der mittelwertbereinigte kumulierte Logpreis die Summe der um 0,0103 bereinigten Schocks; die Gerade 0,0103 mal t plus 1946 ist die Steigung dieses Drift.
- 1987 fiel der Aktienmarkt an einem Tag um über 20 Prozent und wich damit ernsthaft von fairen Werten ab.
- Andrew Lo fand vorhersagbare Muster in Aktienkursen; ein MIT-Kollege antwortete, die Daten müssten falsch sein.
- Prämien auf geschlossene Fonds und staatlich besicherte Hypothekenpapiere werden nicht wegarbitrage, und allgegenwärtige Blasen bedeuten langanhaltende Abweichungen der Preise von inneren Werten.
- Fama (1965) findet, dass Aktienkurse näherungsweise Random Walks folgen, und keine systematische Profitabilität technischer Strategien wie Kauf nach gerade gestiegenen oder Verkauf nach gerade gefallenen Kursen.
- An einem gegebenen Tag steigt der Kurs nach einem Anstieg des Vortags ebenso wahrscheinlich wie nach einem Rückgang des Vortags.
- Frühe Tests komplizierterer Handelsregeln scheiterten ebenfalls daran, im Durchschnitt Gewinne zu erzielen, indem sie Renditen aus vergangenen Renditen vorhersagten.
- Niederhoffer und Osborne (1966) vergleichen bei den Dow-30-Aktien tatsächliche und unter Zufälligkeit erwartete Runs: täglich 735,1 gegen 759,8, über vier Tage 175,7 gegen 175,8, über neun Tage 74,6 gegen 75,3, über 16 Tage 41,6 gegen 41,7.
- Weniger Runs als erwartet bedeuten positive Korrelation, mehr Runs negative; die Tageszahlen zeigen positive Korrelation, die längeren Intervalle keine Abweichung von der Normalität.
- Fama (1965) findet bei großen US-Aktien kleine serielle Korrelationen, bei 8 von 30 Dow-Titeln negative Werte und meist Beträge unter 0,05; Alexander (1964) und Cootner (1962) kommen zum selben Bild.
- Der S&P-Futuresmarkt eröffnete 1982 und hatte innerhalb von fünf Jahren eine Preisbewegung, die man etwa einmal in hundert Jahren erwarten würde.

## Unterschiedliche Quellenpositionen

- Lässt sich ein Abschnitt der Marktgeschichte entweder als Random Walk erklären, der sehr wenig annimmt, oder als Elliott-Wellen-Muster mit Wellen in Wellen, goldenen Schnitten, Fibonacci-Folgen und weiteren Komplexitäten, ist der Random Walk vorzuziehen, es sei denn, das Elliott-Wellen-Prinzip prognostiziert genauer als die Random-Walk-Theorie.
- Um ausnutzbare Ordnung zu finden, die in den Schwankungen der Finanzmärkte existieren mag, braucht es strengere Methoden als visuelle Analyse und Intuition.
- Manche Ökonomen halten systematische Preisbewegungen auch dann für möglich, wenn die Märkte vollständig effizient sind. Nichtzufälliges Preisverhalten und die Möglichkeit der Preisvorhersage bedeuten nicht notwendig, dass die Finanzmärkte ineffizient sind.
- Andere Ökonomen sagen es schärfer: Ein gewisses Maß an Vorhersagbarkeit sei nicht nur möglich, sondern nötig, damit Märkte richtig funktionieren. Lo und MacKinlay schreiben in A Non-Random Walk Down Wall Street, Vorhersagbarkeit sei das Öl, das die Zahnräder des Kapitalismus schmiert.
- Grossman und Stiglitz argumentieren, effiziente Märkte müssten Gewinngelegenheiten bieten, um Anleger zu den kostspieligen Tätigkeiten der Informationsverarbeitung und des Handelns zu motivieren, denn genau diese Tätigkeiten treiben die Preise zu rationalen Bewertungen.
- Warren Buffett schrieb 1988, wer richtig beobachtet, dass der Markt häufig effizient ist, und schließt, er sei immer effizient, verwechsle zwei Sätze, die so verschieden sind wie Tag und Nacht.
- George Soros, mit 39,6 Milliarden Dollar Nettogewinnen, nannte die Effizienzmarkthypothese market fundamentalism.
- Robert Shiller nannte 1992 das Argument für die Effizienzmarkthypothese einen der bemerkenswertesten Irrtümer in der Geschichte des ökonomischen Denkens.
- Die schwachen Tests betreffen die Unfähigkeit, künftige Preise aus vergangenen Preisen gewinnbringend vorherzusagen. Die semi-starken Tests prüfen, ob neue Information, etwa Splits, Gewinne, Dividenden und Zinsänderungen, schnell und unverzerrt in einen neuen Gleichgewichtspreis eingeht, sodass spätere Anpassungen ebenso wahrscheinlich in die eine wie in die andere Richtung gehen.
- Die Tests fanden eher schnelle Anpassungen nach der ersten öffentlichen Bekanntgabe und eine im Allgemeinen unverzerrte erste Anpassung. Ein Preistrend aus langsamer Verbreitung, der schnelles Handeln belohnen würde, tritt danach nicht auf.
- Die starke Form fragt, ob irgendeine Information nicht im Preis steckt, sodass jemand überdurchschnittliche Gewinne erwarten kann. Gälte sie, wäre jeder Tag so gut wie jeder andere, irgendein Papier zu kaufen. Auch in akademischen Kreisen hat sie eine deutlich kleinere Anhängerschaft als die beiden anderen Tests.
- Studien deuten an, dass Unternehmensinsider überlegene Information und höhere erwartete Renditen haben können. Andere Anleger haben nicht durchgängig höhere Renditen erzeugt. Die durchschnittliche Fondsperformance ist, wenn überhaupt, schlechter als der Markt, und vergangener Erfolg einzelner Fonds ist ein unzuverlässiger Wegweiser.
- Der Anleger könnte bei zufälliger Auswahl besser abschneiden als mit dem durchschnittlichen Fonds. Weil Fonds als Träger von ebenso viel Information, Analyse und Diversifikation gelten wie irgendein Anleger, gilt das als starker Beleg der starken Form. Die starken Tests beruhen fast ganz auf der Fondsperformance.
- Das Ausbildungsniveau einer Anzahl von Fondsmanagern ist nicht sehr hoch. Viele Fonds werden von kompetent ausgebildeten Managern geführt, noch mehr aber nicht.
- Die Vergütung der meisten Fonds fördert suboptimales Verhalten: kleine Fonds gehen übermäßige Risiken ein, um die Jahresperformance-Listen anzuführen, neue Anteilseigner zu gewinnen und prozentuale Verwaltungsgebühren auf das Vermögen zu verdienen.
- Große Fonds können wesentliche Beträge einer aussichtsreichen Emission nicht erwerben, ohne den Preis zu beeinflussen, außer die Position wird über die Zeit aufgebaut, und eine große Position in einem dünn gehandelten Titel lässt sich nicht leicht auflösen, ohne den Preis zu beeinflussen.
- Selbst sehr lukrative kleine Unternehmen machten nur einen kleinen Prozentsatz des Vermögens eines großen Fonds aus, sodass die Fondsrendite nicht wesentlich stiege.
- Gesetzliche Vorgaben zwingen offene Investmentfonds zu überdiversifizierten Portfolios.
- Viele Akademiker halten den Markt weiter für zufällig. Tharp verweist auf Burton G. Malkiel, A Random Walk Down Wall Street, Norton 1996, und hält die Annahme für falsch, weil die Verteilungen long tails und über die Zeit unendliche Varianz zeigen.
- Larry Williams, The Definitive Guide to Futures Trading, Vol. II, Windsor Books 1989, S. 202: Nach drei oder vier Verlusttrades sei die Wahrscheinlichkeit, dass der nächste Trade ein erheblicher Gewinner ist, stark zu den eigenen Gunsten. Tharp hält das für den Gambler's Fallacy.
- Behavioral Finance setzt dagegen, die Preisbildung der Assets sei nicht zufällig, sondern unvorhersagbar, weil auch die Reaktion der Akteure auf neu entstehende Information unvorhersagbar ist.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 267–286 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-015-p267-p286|S. 267–286]]
- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 1–20 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-001-p001-p020|S. 1–20]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 39–58 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-003-p039-p058|S. 39–58]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 58–77 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-004-p058-p077|S. 58–77]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 77–96 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-005-p077-p096|S. 77–96]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 96–115 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-006-p096-p115|S. 96–115]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 153–172 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-009-p153-p172|S. 153–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 324–343 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-018-p324-p343|S. 324–343]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 343–362 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-019-p343-p362|S. 343–362]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 362–381 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-020-p362-p381|S. 362–381]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 476–495 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-026-p476-p495|S. 476–495]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 495–514 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-027-p495-p514|S. 495–514]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-003-p039-p058|S. 39–58]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-006-p096-p115|S. 96–115]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-013-p229-p248|S. 229–248]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-031-p571-p590|S. 571–590]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-032-p590-p609|S. 590–609]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-033-p609-p628|S. 609–628]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-034-p628-p647|S. 628–647]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 58–77 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-004-p058-p077|S. 58–77]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 77–96 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-005-p077-p096|S. 77–96]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 153–172 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-009-p153-p172|S. 153–172]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 71–83 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-007-p071-p083|S. 71–83]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 1–20 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-001-p001-p020|S. 1–20]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 20–39 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-002-p020-p039|S. 20–39]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-003-p039-p058|S. 39–58]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 419–438 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-023-p419-p438|S. 419–438]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 58–77 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-004-p058-p077|S. 58–77]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 1–20 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-001-p001-p020|S. 1–20]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 115–134 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-007-p115-p134|S. 115–134]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 134–153 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-008-p134-p153|S. 134–153]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-007-p115-p134|S. 115–134]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-005-p077-p096|S. 77–96]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 20–39 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-002-p020-p039|S. 20–39]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 495–514 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-027-p495-p514|S. 495–514]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 134–153 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-008-p134-p153|S. 134–153]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-005-p077-p096|S. 77–96]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-025-p457-p476|S. 457–476]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-002-p020-p039|S. 20–39]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 77–96 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-005-p077-p096|S. 77–96]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 115–134 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-007-p115-p134|S. 115–134]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 195–198 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-015-p195-p198|S. 195–198]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 96–115 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-006-p096-p115|S. 96–115]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 115–134 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-007-p115-p134|S. 115–134]]

## Verwandte Themen

- Alexander untersucht in zwei Arbeiten von 1961 und 1964, ob Preisbewegungen in spekulativen Märkten Trends oder Random Walks sind.
- Lo und MacKinlay stellen die Gegenthese in A Non-Random Walk Down Wall Street (1999) dar.
- Malkiel wird mit A Random Walk Down Wall Street angeführt.
- Paul Samuelson fügte 1965 Bacheliers Ideen über effiziente Märkte und seinen eigenen Beweis zu einem einheitlichen Gleichgewichtsrahmen zusammen und unterstützte die Effizienzmarkthypothese in seinem Lehrbuch; 1970 erhielt er als erster Amerikaner den Nobelpreis für Wirtschaftswissenschaften.
- Charles Dow sagte, der Markt verdichte alles in- und ausländische Finanzwissen zu einem blutleeren Urteil; die Kursbewegungen stellten alles dar, was jeder wisse, hoffe, glaube und erwarte.
- George Gibson schrieb 1889 in The Stock Markets of London, Paris, and New York, der Wert, den Aktien am offenen Markt annehmen, gelte als Urteil der besten Intelligenz über sie; Anhänger der Effizienzmarkthypothese beanspruchten später die Idee, Preise spiegelten alle öffentliche Information.
