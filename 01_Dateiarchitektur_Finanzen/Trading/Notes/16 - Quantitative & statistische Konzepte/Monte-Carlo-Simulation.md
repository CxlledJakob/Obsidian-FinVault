---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Modelle"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Monte-Carlo-Simulation


## Kurzdefinition

- Die numerische Bestimmung der Handelsregel zieht sehr viele künstliche Gewinnpfade aus den geschätzten Prozessparametern.
- Die Monte-Carlo-Simulation vergleicht hier die Performance von Hierarchical Risk Parity, dem Minimum-Varianz-Portfolio des Critical Line Algorithm und dem Inverse-Varianz-Portfolio außer Stichprobe.
- Snippet 16.5 setzt Monte-Carlo-Experimente für Hierarchical Risk Parity, den Critical Line Algorithm und das Inverse-Varianz-Portfolio um.
- Die Monte-Carlo-Permutation ist nach dem bekannten europäischen Spielkasino benannt, weil sie den Computer wie ein Roulette verwendet.
- Die Monte-Carlo-Simulation, von Stanislaw Ulam (1909 bis 1984) eingeführt, löst mathematische Probleme durch zufälliges Ziehen von Stichproben.
- Die Monte-Carlo-Permutation zum Prüfen von Regeln stammt von Timothy Masters; er schlug sie als Erster vor, um die Stichprobenverteilung der gebacktesteten Regelleistung zu erzeugen, als Alternative zu Whites Reality Check.
- MCMC-Verfahren gewinnen die Verteilung P(θ|X), indem sie einen Markov-Prozess auf dem Parameterraum simulieren, dessen stationäre Übergangsverteilung gleich P(θ|X) ist.
- Monte Carlo steht hier für jedes Risikomessverfahren, das ein explizites parametrisches Modell der Risikofaktoränderungen simuliert. Es ist bedingt, wenn das Modell ein dynamisches Zeitreihenmodell ist, und unbedingt, wenn es ein statisches Verteilungsmodell ist.

## Kernaussagen

- Alle mittleren Portfoliorenditen außer Stichprobe liegen im Wesentlichen bei 0.
- Die Varianzen der Renditen außer Stichprobe betragen 0,1157 für CLA, 0,0928 für das Inverse-Varianz-Portfolio und 0,0671 für Hierarchical Risk Parity.
- CLA hat die höchste Varianz außer Stichprobe, 72,47 Prozent über Hierarchical Risk Parity, obwohl minimale Varianz sein Optimierungsziel ist.
- Diese höhere Out-of-Sample-Varianz von CLA entspricht der historischen Evidenz von De Miguel und Koautoren (2009).
- Hierarchical Risk Parity würde die Sharpe-Ratio einer CLA-Strategie außer Stichprobe um etwa 31,3 Prozent verbessern.
- Die Varianz des Inverse-Varianz-Portfolios liegt noch 38,24 Prozent über Hierarchical Risk Parity.
- Der mathematische Beweis dieser Überlegenheit liegt außerhalb des Kapitels.
- Andere Parameterkonfigurationen führen zu ähnlichen Schlüssen, und die Überlegenheit wird bei größerem Universum, mehr Schocks, stärkerer Korrelation oder Rebalancing-Kosten noch deutlicher.
- Chu, Stinchcombe und White leiten per Monte Carlo die Konstante b bei Alpha 0,05 gleich 4,6 ab, die in den kritischen Wert ihres einseitigen CUSUM-Tests auf Niveaus eingeht.
- Monte-Carlo-Simulationen waren zuvor übergangen worden und werden hier als allgemeine Technik eingesetzt.
- Mit simulierten statt historischen Daten wird die statistische Signifikanz eines Backtests geprüft.
- Dieselben Simulationen dienen dazu, das Tail Risk einer Strategie einzuschätzen.
- Lässt sich keine analytische Lösung für den optimalen Hebel ableiten, helfen Monte-Carlo-Simulationen.
- Für Verteilungen mit endlich vielen Momenten folgt aus Thorps Herleitung ein anderer optimaler Hebel als die einfache Kelly-Formel; die Pareto-Levy-Verteilung hat nicht endlich viele Momente.
- Für manche Verteilungen gibt es gar keine analytische Antwort.
- Bei Fat Tails empfehlen die Key Points Monte Carlo statt der Kelly-Formel, um die Wachstumsrate zu optimieren.
- Das folgende Kapitel stellt zwei computergestützte Verfahren vor, Bootstrap-Resampling und Monte-Carlo-Permutation. Jedes hat Grenzen, beide sind aber nützliche Alternativen zum klassischen Ansatz, die Stichprobenverteilung aus einer einzigen Stichprobe abzuleiten.
- Es gibt zwei computergestützte Wege zur Stichprobenverteilung: Monte-Carlo-Permutation und Bootstrap. Beide werden in der Fallstudie von Teil 2 verwendet.
- Der Autor verwendet die Computersimulation, weil der klassische Ansatz eine normale Stichprobenverteilung voraussetzt und die Schlüsse ungenau werden, wenn diese Form nicht zutrifft.
- Womit die Verteilung auch erzeugt wird, sie sagt, wie weit die gebacktestete Rendite einer nicht vorhersagenden Regel zufallsbedingt über oder unter null schwanken kann, und sie ist der Maßstab, an dem Vorhersagekraft beurteilt wird.
- Die Monte-Carlo-Methode war lange bekannt, aber zuvor nicht auf Regeltests angewandt; Masters' Einsicht war, dass sie die Stichprobenverteilung einer Regel ohne Vorhersagekraft erzeugen kann.
- Die Null besagt, die Renditen der geprüften Regel seien eine Stichprobe aus einer Grundgesamtheit, die eine Regel ohne Vorhersagekraft erzeugt hat.
- Umgesetzt wird das, indem die Ausgaben plus 1 und minus 1 in ihrer ursprünglichen Reihenfolge zufällig mit künftigen Preisänderungen gepaart werden; die Ausgabe ist dann uninformatives Rauschen.
- Die Zufallspaarung zerstört jede Vorhersagekraft der Regel; der Text nennt das Ergebnis eine Rauschregel.
- Gezogen wird ohne Zurücklegen, anders als beim Bootstrap.
- Gebraucht werden die tägliche Reihe der Regelausgaben und die tägliche Reihe der Preisänderungen, nicht nur die Regelrenditen.
- Die Permutationsmethode ist gemeinfrei, während der für Regeltests geeignete Bootstrap nur von Quantmetrics kommt.
- Bootstrap und Monte-Carlo-Permutation können wegen ihrer verschiedenen Stichprobenverteilungen verschieden über die Null entscheiden; auf trendbereinigten Daten stimmen sie nach Masters' Simulationen in der Regel überein, und dieses Buch nutzt für beide solche Daten.
- Die Monte-Carlo-Permutation kann keine Konfidenzintervalle erzeugen.
- Die Monte-Carlo-Permutation hat mit dem Schätzen eines Populationsparameters oder mit dem Prüfen einer Behauptung über dessen Wert nichts zu tun und kann deshalb keine Konfidenzintervalle erzeugen.
- Ihre Nullhypothese besagt, dass die von der Regel diktierten langen und kurzen Positionen keine nützliche Information über künftige Marktänderungen enthalten.
- Weil kein Populationsparameter wie die mittlere Regelrendite vorkommt, gibt es nichts, worum ein Konfidenzintervall zu legen wäre.
- Ein Ansatz gegen den Data-Mining-Bias beruht auf Randomisierungsmethoden wie Bootstrap und Monte Carlo und wurde außerhalb der akademischen Literatur wenig diskutiert.
- Er erlaubt, so viele Regeln zu testen wie gewünscht, und eine größere Regelzahl erhöht die Chance, überlegene Regeln zu finden.
- Er verlangt nicht, Daten zurückzuhalten, sodass die gesamte verfügbare Historie für das Data Mining genutzt werden kann.
- Er erlaubt Signifikanztests und manchmal näherungsweise Konfidenzintervalle.
- Kapitel 5 führte Bootstrap und Monte-Carlo-Permutation ein; dort galten die Tests nur für eine einzelne Regel ohne Data Mining, mit den hier beschriebenen Änderungen auch für eine durch Data Mining gefundene Regel.
- Welche Informationen über jede getestete Regel aufbewahrt werden müssen, hängt davon ab, ob Monte Carlo oder Bootstrap benutzt wird.
- Die Fallstudie illustriert zwei Verfahren, die den Data-Mining-Bias berücksichtigen: eine erweiterte Fassung von Whites Reality Check und Masters Monte-Carlo-Permutationsmethode.
- Beide nutzen eine jüngere Verbesserung, die die Wahrscheinlichkeit senkt, eine gute Regel zu übersehen, den Fehler zweiter Art, und damit die Power der Tests erhöht.
- Die Nullhypothese der Monte-Carlo-Permutation lautet, alle betrachteten Regeln hätten ihre Long- und Short-Positionen auf zufällige Weise erzeugt.
- Long und Short werden zufällig mit der Ein-Tages-Vorwärts-Preisänderung des Marktes permutiert.
- Die Alternativhypothese von Masters lautet, die gebacktestete Profitabilität einer Regel sei das Ergebnis einer informativen Paarung ihrer Long- und Short-Positionen mit der Ein-Tages-Vorwärts-Preisänderung des Marktes. Mit anderen Worten hat die Regel Vorhersagekraft.
- Um die passende Stichprobenverteilung zu konstruieren, muss die Information über jede getestete Regel verfügbar sein. Fehlt sie, lässt sich die statistische Signifikanz nicht richtig beurteilen.
- Neben White’s Reality Check wurde die Monte-Carlo-Permutation verwendet, um Regeln zu bewerten, die durch Data Mining gefunden wurden, weil herkömmliche Signifikanztests den Data-Mining-Bias nicht berücksichtigen.
- Figur 9.2 legt die beste Regel E-12-28-10-30 auf die Stichprobenverteilung der Monte-Carlo-Permutation und weist den p-Wert 0,8194 aus.
- Auch diese Verteilung gehört zur besten von 6.402 wertlosen Regeln und zentriert bei etwa 11 Prozent mittlerer Rendite.
- Die annualisierte Rendite von 10,25 Prozent liegt unter diesem Zentrum und reicht nicht, die Nullhypothese bei 0,05 abzulehnen.
- Das Zentrum bei etwa 11 Prozent ist eine Folge des konkreten Satzes von 6.402 Regeln, ihrer Renditekorrelationen, der Beobachtungszahl und des verwendeten S&P-Datensatzes und nicht der Erwartungswert einer einzelnen Regel.
- MC ist die Monte-Carlo-Permutationsmethode, die Masters entwickelte, und sie übernimmt die Erweiterung von Wolf und Romano.
- Figur 9.2 zeigt die Stichprobenverteilung für die beste von 6.402 wertlosen Regeln unter der Monte-Carlo-Permutation.
- Die Spalte SR MC in Tabelle 9.1 ist der Einzelregel-p-Wert per Monte Carlo und rechnet den Data-Mining-Bias nicht ein.
- Die Spalte MC Sig prüft die Signifikanz auf dem Niveau 0,05 mit der Monte-Carlo-Permutation, die den Data-Mining-Bias berücksichtigt; keine Regel erhielt ein Sternchen.
- White’s Reality Check und die Monte-Carlo-Permutation zeigten beide, dass die beste der 6.402 getesteten Regeln nicht statistisch signifikant war.
- RC bezeichnet die bei Quantmetrics verfügbare Reality-Check-Fassung ohne die Wolf-Romano-Erweiterung, während MC diese Erweiterung enthält.
- Monte-Carlo-Simulationen waren eine zuvor übersehene allgemeine Technik.
- Wo der optimale Hebel bei einer nichtgaußschen Verteilung keine analytische Lösung hat, wird der Erwartungswert von log(1 plus f mal R) über Zufallsziehungen der ungehebelten Strategierendite je Bar maximiert, bei risikofreiem Zins null.
- Das Pearson-System baut die Verteilung aus den ersten vier Momenten als eine von sieben analytischen Formen, darunter Gauß, Beta, Gamma und Student-t; unendliche höhere Momente wie bei der Pareto-Levy-Verteilung bleiben draußen, weil ihre Schätzung Data-Snooping einlädt.
- Für die Mean-Reversion-Strategie aus Beispiel 5.1 ist der Kelly-Hebel 18,4. Aus den Tagesrenditen werden 100.000 Zufallsrenditen gezogen; der Verteilungstyp 4 ist keine Standardform wie die Student-t.
- g(f) von 0 bis 23 hat ein Maximum nahe 19, und die numerische Optimierung liefert den Hebel 19, nahe an 18,4. Ein anderer Zufallsstart kann einen etwas anderen Wert liefern.
- MATLAB hat kein fmaxbnd, deshalb wird das Negative der Wachstumsrate minimiert.
- Bei Hebel 31 ist die Wachstumsrate minus 1, also Ruin, weil die negativste Periodenrendite minus 0,0331 beträgt und jeder Hebel über 30,2 in dieser Periode zum Totalverlust führt.
- Die Optimierung auf den historischen statt den simulierten Renditen trifft ebenfalls 18,4, leidet aber am Data-Snooping-Bias und hat zu wenig Daten für viele Realisationen.
- Der maximale Drawdown der simulierten Reihe beim Hebel 19,2 ist minus 0,999. Simulierte Reihen haben höhere Signifikanz, ähnlich dem Value-at-Risk, können einen in einer Million Jahren kaum eintretenden Drawdown zeigen und verfehlen serielle Korrelationen.
- CPPI auf derselben Reihe über 100.000 Tage ergibt bei D gleich 0,5 eine tägliche Wachstumsrate von 0,002484 gegen 0,002525 beim Hebel f mal D; der CPPI-Drawdown bleibt unter 0,5, der alternative ohne Stop-Loss erreicht 0,9.
- Zur Schätzung eines stochastischen Volatilitätsmodells dient eine Quasi-Likelihood über Kalman-Filterung oder eine Monte-Carlo-Methode.
- Jacquier, Polson und Rossi (1994) vergleichen Quasi-Likelihood und Markov-Chain-Monte-Carlo bei stochastischen Volatilitätsmodellen. Eine MCMC-Schätzung wird in Kapitel 12 behandelt.
- Carlin, Polson und Stoffer (1992) schlagen einen Monte-Carlo-Zugang für nichtlineare Zustandsraummodelle vor, weil für ein nichtlineares System die gesamte bedingte Verteilung des Zustands gegeben dem Vorzustand gebraucht wird.
- McCulloch und Tsay (1994) schätzen ein allgemeines Markov-Switching-Modell mit Markov-Chain-Monte-Carlo. Die Ergebnisse für das US-GNP sind Posterior-Mittel und Posterior-Standardabweichungen eines Gibbs-Samplers mit 5000 Iterationen.
- Hamilton (1990) schätzt das Markov-Switching-Modell mit dem EM-Algorithmus, der zwischen Erwartungswertbildung und Maximierung iteriert. MCMC-Verfahren werden in Kapitel 12 behandelt.
- MCMC-Verfahren sind starke Werkzeuge für nichtlineare Zeitreihen. Ihr Potenzial ist noch nicht ausgeschöpft. Die Annahme, dass die Funktionen f_t und g_t des Zustandsraummodells bekannt sind, kann den praktischen Einsatz begrenzen.
- Montgomery et al. (1998) schätzen das Markov-Switching-Modell der Änderung der US-Arbeitslosenquote mit einem Markov-Chain-Monte-Carlo-Verfahren.
- Kritische Werte der Schwellen-Statistik l_max werden oft per Simulation gewonnen, weil die Schwelle unter der linearen Null ein störender Parameter ist; diese kritischen Werte hängen von den vorgegebenen Schranken v und u ab.
- Ein Simulationsvergleich lässt das 8–4–1-Feed-forward-Netz 500-mal laufen und zählt die Fehler bei der Richtungsprognose der monatlichen IBM-Logrenditen von Januar 1998 bis Dezember 1999.
- Über diese 500 Läufe sind Mittel und Median der Fehlerzahl 11,28 und 11, das Maximum 18 und das Minimum 4.
- Dieselbe Simulation mit einem Random Walk mit Drift, Aufwärtsbewegung wenn 1,19 + ε_t ≥ 0 mit ε_t iid N(0, 1), ergibt Mittel 10,53, Median 11, Maximum 17 und Minimum 5.
- Der Vergleich zeigt, dass das 8–4–1-Netz das einfache Modell eines Random Walk mit Drift für den monatlichen IBM-Logpreis nicht schlägt.
- Die Parameter des Ordered-Probit-Modells, also β, die Schwellen α_i und die Parameter der bedingten Varianz, lassen sich per Maximum-Likelihood oder per Markov-Chain-Monte-Carlo schätzen.
- Zur Illustration werden 500 Beobachtungen aus dem ACD(1,1) ψ_i = 0,3 + 0,2 x_{i−1} + 0,7 ψ_{i−1} erzeugt, mit x_i = ψ_i ε_i.
- Im ersten Fall folgt ε_i einer standardisierten Weibull-Verteilung mit Parameter α = 1,5, im zweiten einer standardisierten verallgemeinerten Gamma-Verteilung mit κ = 1,5 und α = 0,5.
- Die Histogramme der beiden simulierten Dauerreihen unterscheiden sich deutlich, und beide Stichproben-Autokorrelationen zeigen die serielle Abhängigkeit.
- Die sechs bedingten PCD-Modelle lassen sich gemeinsam per Maximum Likelihood oder per Markov-Chain-Monte-Carlo schätzen und wegen der Zerlegung der gemeinsamen Dichte auch getrennt.
- Für die 194 Preisänderungen von IBM am 21. November 1990 sind die berichteten Schätzungen Posterior-Mittel und Posterior-Standardabweichungen aus MCMC-Ziehungen mit 9500 Iterationen.
- Ist ein Dauer-Modell spezifiziert, kann Simulation die Referenzverteilung endlicher Stichproben für die interessierende Fragestellung liefern.
- Die kritischen Werte der Johansen-Statistiken LRtr(m) und LRmax(m) werden durch Simulation bestimmt, weil ihre asymptotische Verteilung wegen der Unit Roots eine Funktion von Standard-Brownschen Bewegungen ist.
- MCMC und Data Augmentation ermöglichen Inferenz, die wenige Jahre zuvor nicht durchführbar war, und sind auf die meisten, wenn nicht alle, Studien der Finanzökonometrie anwendbar.
- Der EM-Algorithmus von Dempster, Laird und Rubin (1977) schätzt im M-Schritt per Maximum-Likelihood und füllt im E-Schritt den fehlenden Wert durch seinen bedingten Erwartungswert, iteriert von einem beliebigen Start bis zur Konvergenz.
- Tanner und Wong (1987) ersetzen den bedingten Erwartungswert durch eine Zufallsziehung und erweitern das Verfahren durch Data Augmentation, also Hilfsvariablen.
- Ein fehlender Datenpunkt und eine unbeobachtbare Größe wie der wahre Preis gelten als Parameter; bei N Transaktionspreisen sind das N Parameter.
- Ein fehlender Wert in täglichen Renditen widerspricht der Annahme vollständiger Daten, unter der die meisten Verfahren des Buches entwickelt wurden.
- Prognosen im MCMC-Rahmen entstehen, indem das in jeder Gibbs-Iteration angepasste Modell Realisationen für den Prognosezeitraum simuliert.
- Von M + N Gibbs-Iterationen werden nur die letzten N für die Prognose verwendet; die Stichprobenmittel sind die Punktprognosen von Rendite und Volatilität, und die Stichproben-Standardabweichungen dienen als Varianzen der Prognosefehler.
- Die Effizienz der Volatilitätsprognose lässt sich mit Importance Sampling steigern, siehe Gelman, Carlin, Stern und Rubin (2003).
- Montier baut ein künstliches Universum aus 100 Fondsmanagern, jeder mit einem wahren Alpha von 3 Prozent und einem Tracking Error von 6 Prozent, und trifft sie mit zufälligen Schocks über 50 Jahre.
- Nach 50 Jahren zeigt der beste Manager ein Alpha von 5,2 Prozent und der schlechteste eines von 1 Prozent. In der Kapitelankündigung sind dieselben Enden auf 5 und 1 Prozent gerundet.
- An den Jahresrenditen ist kaum zu erkennen, wer der gute und wer der schlechte Manager ist, obwohl jeder per Konstruktion dasselbe wahre Alpha von 3 Prozent hat.
- Laut Ehlers ist die Monte-Carlo-Analyse der beste und verlässlichste Weg, die Performance einer Handelsstrategie zu beurteilen.
- Die Monte-Carlo-Analyse ist nach Ehlers der beste und verlässlichste Weg, die Performance einer Handelsstrategie zu beurteilen, sofern man programmieren kann; die Rechnungen sind relativ einfach.
- Zufall lässt sich nur in dem Sinn einführen, dass Gewinn oder Verlust je Trade über Trefferquote und Zufallszahl bestimmt und die Auszahlung zugewiesen wird; Gewinnen oder Verlieren an sich ist kein zufälliges Ereignis.
- Alternativ zur Simulation lassen sich Marktszenarien Wahrscheinlichkeiten zuweisen, unter jedem Szenario Cashflows und ein Barwert schätzen und die Varianz über diese Barwerte berechnen.
- Szenarioanalyse und Entscheidungsbäume erfassen diskretes Risiko. Simulationen untersuchen stetiges Risiko. Die meisten realen Risiken haben Hunderte möglicher Ausgänge, und die Simulation zeichnet ein vollständigeres Bild.
- In der klassischen Form wird für jeden Bewertungsparameter eine Verteilung geschätzt, etwa für Wachstum, Marktanteil, operative Marge und Beta. Jeder Lauf zieht aus jeder Verteilung ein Ergebnis und erzeugt daraus eigene Cashflows und einen Wert. Viele Läufe ergeben eine Verteilung des Wertes.
- Anders als bei Szenarien und Bäumen gibt es keine Obergrenze für die Zahl variierender Inputs. Verteilungen für jeden Input kosten Zeit und lohnen bei nur randständigen Inputs kaum. Man konzentriert sich auf wenige Größen mit deutlicher Wirkung auf den Wert.
- Eine gut gemachte Simulation liefert mehr als einen Erwartungswert. Sie zwingt dazu, historische und Querschnittsdaten jedes Inputs zu prüfen, bevor Verteilung und Parameter gesetzt werden, und vermeidet die Nachlässigkeit bloßer Punktschätzungen. Viele Discounted-Cashflow-Bewertungen stützen das erwartete Wachstum auf Angaben von Managern oder Analysten, oft ohne sachliche Grundlage.
- Die Simulation liefert eine Verteilung des Wertes statt einer Punktschätzung. Das macht sichtbar, dass Wertschätzungen riskanter Assets ungenau sind, und erklärt, warum verschiedene Analysten dasselbe Asset verschieden bewerten.
- Zwei Ansprüche werden nicht erhoben. Simulationen liefern keine besseren Erwartungswerte als konventionelle risikoadjustierte Modelle, und der simulative Erwartungswert liegt nahe an dem Wert aus den Erwartungswerten der Inputs. Zweitens führen Erwartungswert und Verteilung nicht automatisch zu besseren Entscheidungen, weil Doppelzählung und die falsche Risikoart den Nutzen mehr als aufzehren können.
- Die Simulation des dynamischen Hedgings rechnet am Ende jedes Handelstags das Delta aus Schlusskurs, Restlaufzeit und einer bekannten Volatilität und kauft oder verkauft die nötige Zahl Basiswerte, um delta-neutral zu bleiben.
- Für den 100-Straddle, 80 Tage, jeder Tag ein Handelstag, Zins 0 und Volatilität 28 Prozent, ergibt diese Simulation bei fallender Volatilität einen Straddlewert von 5,94 und bei steigender von 12,82. Black-Scholes setzt 10,46.
- Dieselbe Simulation für den 80-Put und den 120-Call liefert bei fallender Volatilität 0,44 und 0,89, bei steigender 0,05 und 0,14, gegen Black-Scholes-Werte von 0,21 und 0,54.
- Über sehr viele zufällige Preispfade mit normalverteilten Änderungen und derselben Volatilität von 28 Prozent liegt jeder Strike im Mittel der Hedge-Simulation sehr nahe am Black-Scholes-Wert. Auf einem einzelnen Pfad weicht der Wert fast sicher ab.
- Die Konstruktion des Medianportfolios ist im Voraus unbekannt. Enges Nachbilden des Index ist damit unmöglich, und es gibt keine Verzerrung durch die Konstruktion der Wettbewerber und keinen Survivorship Bias.
- Zufallsportfolios umgehen die meisten Einwände gegen Peer Groups, nämlich Survivorship Bias, ineffiziente Konstruktion, Investierbarkeit und Erreichbarkeit, und gegen Indizes, nämlich die Wahl der Titelgewichte und Closet Indexing.
- Statt sich auf naive durchschnittliche Wachstumsraten zu stützen, ist es ökonomisch sinnvoller, die natürliche Schwankung der jährlichen Wachstumsraten in die Schätzung einzubeziehen. Die zwei Hauptwege sind die parametrische und die nichtparametrische Simulation.
- Die parametrische Simulation modelliert die interessierende Größe mit einer statistischen Wahrscheinlichkeitsverteilung. Der Prognostiker zieht daraus einen Wert, etwa eine Umsatzwachstumsrate, berechnet den resultierenden Umsatz und wiederholt das N-mal, entsprechend der Zahl der Prognoseperioden.
- Es gibt unendlich viele passende Verteilungen, unterschieden nach den Parameterwerten oder nach der Form. Verteilungen können zusammengesetzt sein, zum Beispiel als Frequency-and-Severity-Modelle, und ein Bayes-Ansatz kann angebracht sein.
- Eine Normalverteilung für das Umsatzwachstum blind anzusetzen, kann grob falsch sein. Die Spezifikation verlangt erhebliche Sorgfalt und Erfahrung.
- Bei vielen möglichen Ausgängen ist die Rechnung von Hand nicht machbar. Eine deterministische Lösung auf dem Rechner, die alle Beobachtungen aller Verteilungen verrechnet, ist möglich. Mehr Flexibilität bei geringeren Kosten bringt gewöhnlich eine Monte-Carlo-Simulation.
- Die Monte-Carlo-Simulation liefert oft eine Näherung, wenn eine deterministische Lösung nicht möglich ist, indem sie zufällig aus den Verteilungen der Variablen zieht.
- Am klarsten ist der Fall, in dem alle Variablen voneinander unabhängig sind.
- Die vorgestellten Copulas lassen sich leicht simulieren und eignen sich damit besonders für Monte-Carlo-Studien des Risikos und der Sensitivität gegenüber der Abhängigkeitsspezifikation.
- Proposition 5.2 ist der Schlüssel zur stochastischen Simulation: aus einer standarduniformen Ziehung und der verallgemeinerten Inversen einer Verteilungsfunktion zieht man aus dieser Verteilung. Zusammen ergeben beide Teile, dass man ein Risiko mit stetiger Verteilung in jede andere stetige Verteilung transformieren kann.
- Algorithmus 5.9 simuliert die Gauß-Copula: man zieht Z aus Nd(0, P) und gibt U = (Φ(Z1), …, Φ(Zd)) zurück. Algorithmus 5.10 simuliert die t-Copula: man zieht X aus td(ν, 0, P) und wendet die univariaten t-Verteilungsfunktionen an.
- Ist eine Ziehung U aus der Copula C vorhanden, liefert die Quantiltransformation X = (F1^{←}(U1), …, Fd^{←}(Ud)) eine Meta-Verteilung mit den Rändern F1 bis Fd und der gemeinsamen Verteilungsfunktion C(F1(x1), …, Fd(xd)). Das ist für Monte-Carlo-Studien des Risikos nützlich.
- Beispiel 5.11 verwendet 2000 simulierte Punkte aus Gauß-, Gumbel-, Clayton- und t-Copula, mit den Parametern ρ = 0,7, θ = 2, θ = 2,2 sowie ν = 4 und ρ = 0,71.
- Für ein kalibriertes multivariates GARCH, gegebenenfalls mit VARMA-Mittel, lässt sich die bedingte Verlustverteilung simulieren, indem man den nächsten Wert Xt+1 und bei Bedarf weitere Werte viele Male mit den Schätzungen von µt+1 und Σt+1 zieht. Das ist die Monte-Carlo-Methode aus Abschnitt 2.3.3.
- Gruppierte t-Copulas, schiefe t-Copulas und überhaupt Mischungen multivariater Normalverteilungen lassen sich leicht simulieren und damit in Monte-Carlo-Risikostudien verwenden. Die leichte Simulierbarkeit war ein Hauptmotiv für die Entwicklung der gruppierten t-Copula.
- Meta-Gauß- und Meta-t-Modelle sind besonders leicht zu simulieren und werden typischerweise in einer Monte-Carlo-Risikoanalyse eingesetzt, etwa wenn Geschäftseinheiten ihre eigenen Randmodelle über eine Rangkorrelationsmatrix koppeln.
- Weil Bias und Varianz der Extremwertschätzer analytisch nicht auswertbar sind, werden sie durch Monte-Carlo-Schätzungen aus 1000 simulierten Datensätzen je Experiment bestimmt. Verglichen wird der mittlere quadratische Fehler, zerlegt in quadrierten Bias plus Varianz.
- Die Parameter der verallgemeinerten Pareto-Verteilung werden in allen Fällen per Maximum Likelihood bestimmt. Probability-weighted moments liefern leicht andere Zahlen, die Schlüsse bleiben ähnlich.
- Das Experiment zieht Stichproben von 1000 iid Beobachtungen aus einer t-Verteilung mit vier Freiheitsgraden. Der wahre Formparameter ξ, das Reziproke des Tail-Index, ist 0,25. Hill wird für k von 2 bis 200 berechnet, die Pareto-Schätzung für k von 30 bis 400 in Schritten von 10.
- Für ξ ist der Hill-Schätzer besser. Sein günstigstes k liegt etwa bei 20 bis 30. Der Pareto-Schätzer hat bei wenigen oberen Ordnungsstatistiken eine viel höhere Varianz. Die Beträge der Verzerrungen liegen näher beieinander: Hill überschätzt ξ tendenziell, die Pareto-Methode unterschätzt es. Für die Pareto-Methode läge die günstige Schwelle bei 100 bis 150 Überschreitungen.
- Für den 99-Prozent-Value-at-Risk hat Hill bei kleinem k einen negativen und bei größerem k einen schnell wachsenden positiven Bias. Der Pareto-Schätzer hat einen positiven Bias, der viel langsamer wächst. Das empirische Quantil hat einen negativen Bias.
- Der kleinste mittlere quadratische Fehler der Pareto-Schätzung des 99-Prozent-Value-at-Risk liegt um k = 100. Der Fehler ist wegen des langsam wachsenden Bias gegenüber der Wahl von k robust. Hill ist für 20 ≤ k ≤ 75 gut, sofern das Quantil jenseits der wirksamen Schwelle liegt, und verschlechtert sich danach schnell.
- Beide Extremwertschätzer des 99-Prozent-Quantils schlagen in diesem Experiment den einfachen empirischen Quantilschätzer. Die relative Robustheit des Pareto-Tail-Schätzers macht die Schwellenwahl für ihn weniger kritisch als für Hill.
- McNeil und Frey (2000) beschreiben zusätzlich eine Monte-Carlo-Methode, die das Modell der verallgemeinerten Pareto-Verteilung nutzt, um Risikomaße der Verlustverteilung über h Tage zu schätzen.
- Bernoulli-Mischungsmodelle eignen sich für Monte-Carlo-Risikostudien, weil die zweistufige Struktur die Ziehung erleichtert: zuerst die ökonomischen Faktoren, dann das Ausfallmuster gegeben diese Faktoren. Der zweite Schritt ist wegen der bedingten Unabhängigkeit einfach.
- Für ein t-Schwellenmodell mit Normal-Mischungsverteilung genügt es, einen p-dimensionalen normalen Faktorvektor mit p viel kleiner als m und eine unabhängige gammaverteilte Variable V = W⁻¹ zu ziehen und danach unabhängige Bernoulli-Experimente mit den bedingten Ausfallwahrscheinlichkeiten durchzuführen, statt eine m-dimensionale t-Verteilung zu simulieren.
- Für eine LT-archimedische Copula zieht man zuerst eine Realisation der Mischungsvariable und führt dann m unabhängige Bernoulli-Experimente mit Ausfallwahrscheinlichkeit exp(−ψ φ(p̄i)) durch.
- Die Quantile in Tabelle 8.4 wurden simuliert, indem die Schwellenmodelle als Bernoulli-Mischungsmodelle dargestellt wurden. Das Portfolio hat 10 000 Firmen; variiert werden die Freiheitsgrade sowie die Gruppen A, B und C.
- Die bedingte Verteilung der Ausfallzahl gegeben Q = q ist binomial mit Parametern q und m. Die unbedingte Verteilung entsteht durch Integration über die Mischungsverteilung, was für Beta geschlossen und für Probit-Normal und Logit-Normal numerisch geschieht.
- In CreditRisk+ lässt sich die Verteilung der Zählsumme für einen Gamma-Faktor als negative Binomialverteilung und für p Faktoren als Summe unabhängiger negativer Binomialverteilungen berechnen. Die Wahrscheinlichkeiten folgen per Panjer-Rekursion.
- Bei Niveau 0,99 liegen nur 1 Prozent der gewöhnlichen Monte-Carlo-Züge eines Kreditportfolios über dem Quantil. Der Standardschätzer von Expected Shortfall und Expected-Shortfall-Beiträgen ist dann instabil, sofern nicht sehr viele Züge gezogen werden, weil die meisten Simulationen vergeudet sind.
- Importance Sampling schreibt den Erwartungswert von h(X) als Erwartungswert von h(X) r(X) unter einer anderen Dichte g, mit Likelihood-Quotient r = f/g, wo g positiv ist. Der Schätzer ist das Mittel von h(Xi) r(Xi) bei Ziehungen aus g.
- Die Varianz des IS-Schätzers ist (1/n) mal (Eg(h² r²) − θ²), die des gewöhnlichen Monte-Carlo-Schätzers (1/n) mal (E(h²) − θ²). Für nichtnegatives h macht g*(x) = f(x) h(x) / E(h(X)) die IS-Varianz zu null, ist aber praktisch unerreichbar, weil sie den gesuchten Erwartungswert voraussetzt.
- Für eine seltene Wahrscheinlichkeit mit Schwelle c deutlich über dem Mittel soll das Ereignis unter g wahrscheinlicher sein als unter f. Exponential Tilting setzt, wenn die momentenerzeugende Funktion endlich ist, gt(x) = e^{tx} f(x) / MX(t). Der Kippparameter löst die Gleichung, dass der Mittelwert unter gt gleich c ist.
- Für eine Standardnormale ist die momentenerzeugende Funktion exp(t²/2), und Tilting verschiebt nur den Mittelwert: unter der gekippten Dichte ist die Variable N(t, 1)-verteilt.
- Bei unabhängigen Ausfallindikatoren bleiben die Indikatoren nach dem Tilting des Portfolioverlusts unabhängig, aber mit neuen Ausfallwahrscheinlichkeiten e^{t ei} p̄i / (e^{t ei} p̄i + 1 − p̄i). Für t gegen plus unendlich gehen sie gegen eins, für t gegen minus unendlich gegen null. Das optimale t legt den bedingten Erwartungswert des Verlusts auf c.
- Bei bedingt unabhängigen Ausfällen wird gegeben die Faktorrealisation ψ zuerst dieses t(c, ψ) aus den bedingten Ausfallwahrscheinlichkeiten gelöst. Danach werden n1 unabhängige Ausfallvektoren mit den gekippten Wahrscheinlichkeiten gezogen.
- Der bedingte IS-Schätzer multipliziert die bedingte momentenerzeugende Funktion, das Produkt über i von (e^{t ei} pi(ψ) + 1 − pi(ψ)), mit dem Mittel von Indikator{L(j) ≥ c} mal exp(−t L(j)).
- Für große Portfolios abhängiger Kreditrisiken genügt es nicht, diesen bedingten Schätzer über gewöhnliche Faktorzüge zu mitteln, weil der größte Teil der Variation des Verlusts aus den ökonomischen Faktoren kommt. Der volle Algorithmus verschiebt auch die Faktorverteilung.
- Bei multivariat normalen Faktoren ist die natürliche IS-Dichte normal mit neuem Mittelvektor µ und derselben Kovarianz Ω. Der Likelihood-Quotient ist exp(−µ′Ω⁻¹Ψ + ½ µ′Ω⁻¹µ). Algorithmus 8.27 zieht die Faktoren aus N(µ, Ip) und mittelt den Quotienten mal den bedingten IS-Schätzer.
- µ wird als Modus der optimalen Dichte gewählt, also als Lösung der Maximierung von P(L ≥ c | Ψ = ψ) exp(−½ ψ′Ω⁻¹ψ). Die bedingte Wahrscheinlichkeit liegt meist nicht geschlossen vor; Glasserman und Li (2003a) diskutieren Näherungen. Die Zahl der bedingten Wiederholungen je Runde soll ziemlich klein sein.
- Asymptotik und Fallstudien in Glasserman und Li (2003a) zeigen, dass volles Importance Sampling für große Bernoulli-Mischungen sehr nützlich ist. Verwandte Verfahren geben Merino und Nyfeler (2003) und Kalkbrener, Lotter und Overbeck (2004).
- Das Verfahren gilt im Prinzip auch bei zufälligem Loss Given Default, sofern die Einzelverluste gegeben die Faktoren bedingt unabhängig sind wie in Annahme (A1). Die Umsetzung kann dann deutlich aufwendiger werden.
- Für heavy-tailed Verteilungen, bei denen Exponentialfamilien nicht direkt anwendbar sind, behandeln Asmussen, Binswanger und Højgaard (2000) sowie Glasserman, Heidelberger und Shahabuddin (1999) das Importance Sampling.
- Der gewöhnliche Monte-Carlo-Schätzer, das Mittel von h an n unabhängigen Zügen aus der Originaldichte, konvergiert nach dem starken Gesetz der großen Zahlen, bei seltenen Ereignissen aber langsam.
- Die Bewertung asset-basierter CDOs erfolgt typischerweise per Monte-Carlo-Simulation.
- Ein Copula-Modell für Ausfälle wird simuliert, indem man die Hazardratenprozesse und unabhängig davon eine Realisierung von U erzeugt und die Ausfallzeiten als erste Unterschreitung der Schwelle Ui durch exp(−Γt,i) konstruiert, sofern sich die Copula C simulieren lässt.
- Bei gegebenem λ und gegebener Schadenverteilung lässt sich die Verteilung der zusammengesetzten Summe simulieren; viele Wiederholungen liefern eine empirische Schätzung nahe der wahren Verteilungsfunktion.
- Ein Weg für den oberen Rand ist, aggregierte Verluste per Monte Carlo zu simulieren und an den Rand der simulierten Summe eine verallgemeinerte Pareto-Verteilung nach Abschnitt 7.2.2 anzupassen.
- Genügen die Daten der zusammengesetzten Poisson-Annahme, ist diese GPD-Anpassung bei hohen Quantilen der Normal- und der übersetzten Gamma-Approximation überlegen.

## Funktionsweise

- Im Beispiel werden 100000 Pfade erzeugt.
- Startwerte sind der beobachtete Einstiegspreis und die Prognose der jeweiligen Gelegenheit.
- Jeder Schritt setzt den Prozess mit einem unabhängigen standardnormalen Schock fort, skaliert mit Sigma.
- Dieselben Pfade werden auf jeden Knoten eines Gitters aus Stop und Gewinnziel gelegt.
- Jeder Gitterknoten liefert aus den auf ihm ausgewerteten Pfaden eine Sharpe Ratio.
- In den berichteten Simulationen wird Sigma auf 1 gesetzt.
- Der Einstiegspreis wird auf 0 gesetzt, weil allein die Distanz zur Prognose die Konvergenz treibt.
- Ein Pfad endet beim ersten Erreichen von Gewinnziel, Stop oder maximaler Haltedauer.
- Erzeugt werden zehn Reihen zufälliger Gauß-Renditen mit 520 Beobachtungen, Mittelwert 0 und einer willkürlichen Standardabweichung von 10 Prozent, entsprechend zwei Jahren Tagesdaten.
- Weil reale Preise häufig springen und Renditen nicht querschnittlich unabhängig sind, kommen zufällige Schocks und eine zufällige Korrelationsstruktur hinzu.
- Die Portfolios werden auf 260 Beobachtungen geschätzt, also ein Jahr, und alle 22 Beobachtungen neu geschätzt und rebalanciert, also monatlich.
- Der Ablauf wird 10.000-mal wiederholt.
- Die Datenerzeugung simuliert korrelierte Reihen mit zwei Schockarten, gemeinsam für mehrere Anlagen und spezifisch für eine Anlage.
- Von jeder Schockart gibt es einen positiven und einen negativen Schock.
- Die Argumente von hrpMC sind willkürlich gewählt: 10.000 Iterationen, 520 Beobachtungen, je fünf unkorrelierte und fünf korrelierte Reihen, Mittelwert 0, Sigma 0,01, sigma1F 0,25, Rückblick 260 und Rebalancing alle 22 Beobachtungen.
- Je Iterationsschritt werden die Portfolios auf dem Rückblickfenster geschätzt und die folgende Rebalancing-Strecke bewertet.
- Gespeichert wird die kumulierte Rendite am Pfadende minus eins, berichtet werden Standardabweichung, Varianz und die Varianz im Verhältnis zu Hierarchical Risk Parity.
- Monte Carlo erzeugt simulierte historische Preisdaten und speist sie in die Strategie, um die empirische Verteilung der Gewinne zu bestimmen.
- Die Annahme ist, dass die Profitabilität subtile Muster oder Korrelationen der Preisreihe erfasst und nicht nur die ersten Momente der Preisverteilungen.
- Erzeugt werden viele simulierte Preisreihen mit denselben ersten Momenten und derselben Länge wie die echten Daten. Der Anteil p, in dem die durchschnittlichen Renditen mindestens die Backtest-Rendite erreichen, soll klein sein, damit die Null verworfen werden kann. Sonst kann die durchschnittliche Rendite allein an den Marktrenditen liegen.
- Die simulierten Tagesrenditen werden so gezogen, dass Mittelwert, Standardabweichung, Schiefe und Kurtosis den beobachteten Futures-Renditen entsprechen, die eingebetteten Korrelationen aber nicht. In MATLAB dient dafür pearsrnd aus der Statistics Toolbox.
- Aus den simulierten Renditen wird eine Preisreihe als kumuliertes Produkt aus eins plus Rendite, minus eins, gebaut. Long ist der simulierte Kurs über seinem um die Lookback-Spanne verschobenen Wert, Short darunter. Das wird 10.000-mal wiederholt.
- g(f) ist der Durchschnitt von log(1 plus f mal R) über Zufallsziehungen der ungehebelten Bar-Rendite R.
- Die unbekannte Verteilung von R wird mit dem Pearson-System aus Mittelwert, Standardabweichung, Schiefe und Kurtosis als eine von sieben analytischen Verteilungen modelliert, darunter Gauß, Beta, Gamma und Students t.
- Im Beispiel der Mean-Reversion-Strategie aus Beispiel 5.1 erzeugt pearsrnd 100.000 Zufallsrenditen aus den ersten vier Momenten; der Code steht in monteCarloOptimLeverage.m.
- Der zurückgegebene Typ war 4, also keine Standardverteilung wie Students t.
- g ist die Summe von log(1 plus f mal R) geteilt durch die Länge von R; das Maximum wird über die Minimierung von minus g mit fminbnd zwischen 0 und 24 gesucht, weil MATLAB kein fmaxbnd hat.
- Die trendbereinigten Preisänderungen eines Tages liegen in einem Behälter, werden ohne Zurücklegen mit den Regelausgaben gepaart, und jede Rendite ist das Produkt aus Ausgabe und der Preisänderung einen Tag voraus.
- Der Mittelwert dieser Renditen ist ein permutierter Mittelwert; das wird viele Male wiederholt, im Beispiel 5.000 Mal, und aus diesen Mittelwerten entsteht die Stichprobenverteilung der mittleren Rendite einer Rauschregel.
- Der p-Wert ist der Anteil der Zufallsregel-Renditen, die die Rendite der geprüften Regel erreichen oder übertreffen.
- Die Performancehistorien der künstlichen Handelsregeln wurden per Monte-Carlo-Simulation erzeugt.
- Die absoluten monatlichen Änderungen des S&P 500 wurden mit Zurücklegen aus der rund 900 Monate langen Historie von August 1928 bis April 2003 gezogen.
- Ein Monat ohne Vorzeichen wurde zufällig gewählt, und ein per Computer simuliertes Roulette entschied Gewinn oder Verlust; die Wahrscheinlichkeit setzte der Experimentator, 0,70 entspricht 70 Gewinn- und 30 Verlustfächern von 100.
- Das Verfahren wurde für eine festgelegte, ebenfalls gesteuerte Zahl von Monaten wiederholt, und die Historie wurde als annualisierte mittlere Monatsrendite zusammengefasst.
- Die Monte-Carlo-Permutation erzeugt die Stichprobenverteilung für die statistische Signifikanz von Regeln, die durch Data Mining gefunden wurden; sie nutzt andere Daten als der Bootstrap und testet eine andere Formulierung der Nullhypothese.
- Sie verwendet die historische Zeitreihe der Regelausgaben, also +1 und −1, sowie die rohen Marktrenditen, während der Bootstrap die Intervallrenditen der Regel verwendet.
- Um eine Regel ohne Prognosekraft zu simulieren, paart sie die Regelausgaben zufällig mit den täglichen Marktpreisänderungen, und zwar ohne Zurücklegen.
- Die Rendite einer Paarung ist der Regelwert mal der diesem Tag zufällig zugeordneten Marktänderung: +1 an einem Aufwärtstag verdient die Marktänderung, −1 an einem Abwärtstag verdient diesen positiven Betrag, und Verluste entstehen, wenn das Vorzeichen der Ausgabe dem der Preisänderung entgegensteht.
- Nach der Paarung der gesamten Ausgabehistorie wird für jede der N Regeln die mittlere Rendite berechnet, die maximale mittlere Rendite wird der erste Wert der Stichprobenverteilung, und der Vorgang wird viele Male mit anderen Paarungen wiederholt, mehr als 500-mal.
- Zuerst werden die täglichen Ausgabezustände aller N Regeln beschafft, dann jede Ausgabe zufällig mit einer verwürfelten Version der tatsächlichen künftigen Marktpreisänderungen gepaart, wobei dieselben Paarungen für alle Regeln gelten müssen.
- Ist die Ausgabe von Tag 7 mit der Marktrendite von Tag 15 gekoppelt, muss dieselbe Kopplung für alle konkurrierenden Regeln gelten, damit die Korrelationsstruktur erhalten bleibt.
- Aus den N mittleren Renditen wird die höchste gewählt; die Schritte werden M-mal wiederholt, wobei M gleich 500 oder eine große Zahl ist, und aus den M Höchstwerten entsteht die Stichprobenverteilung der besten mittleren Rendite unter N nutzlosen Regeln.
- Anders als bei White's Reality Check muss die Renditeverteilung nicht auf null zentriert werden, weil die Null hier nicht lautet, alle Regeln hätten die erwartete Rendite null.
- Der Mittelwert der so erzeugten Stichprobenverteilung ist die erwartete Rendite einer nutzlosen Regel in einem Data-Mining-Vorhaben; liegt sie nach der Zufallszuordnung über null, bleibt das so.
- Der p-Wert ist die Fläche im rechten Rand bei oder jenseits der mittleren Rendite der gebacktesteten Regel, gleich dem Anteil der M Werte, die größer oder gleich dieser mittleren Rendite sind.
- Zur Schätzung der Nullverteilung werden viele simulierte Preisreihen mit denselben ersten Momenten und derselben Länge wie die echten Daten erzeugt und durch die Strategie geschickt; p ist der Anteil, in dem die Durchschnittsrendite mindestens die Backtest-Rendite erreicht.
- Ein dritter Weg nach Lo, Mamaysky und Wang 2000 randomisiert die Einstiege auf der echten Preisreihe bei gleicher Zahl von Long- und Short-Trades und gleicher mittlerer Haltedauer.
- Ein Prozess {Xt} ist ein Markov-Prozess, wenn gegeben Xt die künftigen Xh, h > t, nicht von den früheren Xs, s < t, abhängen: P(Xh | Xs, s ≤ t) = P(Xh | Xt).
- In diskreter Zeit gilt P(Xh | Xt, Xt−1, …) = P(Xh | Xt); die Übergangswahrscheinlichkeit ist Pt(θ, h, A) = P(Xh ∈ A | Xt = θ).
- Die Simulation muss lang genug laufen, damit die Verteilung der aktuellen Werte nahe an der stationären Übergangsverteilung liegt; zu einem gegebenen P(θ|X) lassen sich viele solche Ketten bauen.
- Gibbs-Sampling nach Geman und Geman (1984) und Gelfand und Smith (1990) ist das wohl verbreitetste MCMC-Verfahren und zerlegt ein hochdimensionales Problem in volle bedingte Verteilungen.
- Im Dreiparameterfall wird nacheinander aus f1(θ1 | θ2, θ3, X, M), f2(θ2 | θ3, θ1, X, M) und f3(θ3 | θ1, θ2, X, M) gezogen; nötig ist nur die Fähigkeit, aus jeder bedingten Verteilung zu ziehen, nicht ihre geschlossene Form.
- Unter schwachen Regularitätsbedingungen ist (θ1,m, θ2,m, θ3,m) für großes m näherungsweise eine Ziehung aus der gemeinsamen Verteilung; von jedem Startwert aus müssen die Iterationen den ganzen Parameterraum erreichen können (Tierney, 1994).
- Die ersten m Ziehungen heißen Burn-in und werden verworfen; die Gibbs-Stichprobe besteht aus den Ziehungen m+1 bis n.
- Alternativ lassen sich viele kurze Ketten mit verschiedenen Startwerten laufen, von denen jeweils nur die letzte Ziehung behalten wird.
- Ein Problem mit N Parametern lässt sich iterativ mit N univariaten bedingten Verteilungen lösen; bei hoher Korrelation ist gemeinsames Ziehen effizienter.
- Die Theorie nennt kein konkretes m; keines der Konvergenzkontrollverfahren garantiert die Konvergenz in allen Anwendungen, deshalb wird der Sampler mit verschiedenen Startwerten wiederholt (Carlin und Louis, 2000; Gelman et al., 2003).
- Der Metropolis-Algorithmus, Metropolis und Ulam (1949) sowie Metropolis et al. (1953), zieht aus einer Verteilung, deren Normierungskonstante eine direkte Ziehung verhindert, über eine symmetrische Sprungverteilung Jt(θi|θj) = Jt(θj|θi).
- Ein Kandidat θ* wird mit Wahrscheinlichkeit min(r, 1) akzeptiert, r = f(θ*|X) / f(θt−1|X); steigt die Posteriordichte, wird angenommen, sonst mit Wahrscheinlichkeit r.
- Die Normierungskonstante fällt heraus, weil nur das Verhältnis gebraucht wird; nötig sind das Verhältnis, Ziehungen aus der Sprungverteilung und eine uniforme Ziehung für Annahme oder Ablehnung.
- Symmetrische Sprungverteilungen sind unter anderem Normal- und Student-t-Verteilungen für den Mittelwert; bei fester Kovarianz ist die multivariate Normaldichte in den beiden Argumenten symmetrisch.
- Hastings (1970) lässt eine unsymmetrische Sprungverteilung zu und setzt r = [f(θ*|X) Jt(θt−1|θ*)] / [f(θt−1|X) Jt(θ*|θt−1)]; Tierney (1994) behandelt die Recheneffizienz.
- Griddy Gibbs nach Tanner (1996) wertet die univariate bedingte Posterior auf einem Gitter aus, nähert die inverse Verteilungsfunktion und transformiert eine uniforme (0,1)-Ziehung.
- Die Normierungskonstante wird nicht gebraucht; eine einfache Näherung ist die diskrete Verteilung p(θij) = wj / Summe wv.
- Zeigt das Histogramm der Ziehungen erhebliche Wahrscheinlichkeit an den Rändern des Gitters, muss das Intervall erweitert werden; ist es zu weit, sind die meisten wj null und der Sampler ineffizient.
- Griddy Gibbs oder Metropolis–Hastings können innerhalb eines Gibbs-Samplers für einzelne Parameter eingesetzt werden.
- Unter Regularitätsbedingungen konvergiert die Metropolis-Folge in Verteilung gegen f(θ|X) (Gelman et al., 2003).
- ht wird elementweise mit Griddy Gibbs gezogen; im S&P-Beispiel mit 400 Gitterpunkten, im bivariaten Modell mit 500.
- Die Spanne der j-ten Iteration ist [η1t, η2t] mit η1t = 0,6 mal max(hj−1,t, h0t) und η2t = 1,4 mal min(hj−1,t, h0t).
- Forward Filtering and Backward Sampling zieht die ganze Logvolatilität gemeinsam und nutzt dafür eine Mischung von Normalverteilungen; das senkt die Rechenzeit deutlich.
- Die Mischung aus sieben Normalverteilungen macht das Beobachtungsrauschen bedingt gaußsch, sodass der Kalman-Filter die gemeinsame Ziehung trägt.
- Konditioniert auf {zt} wird der Mischungsindikator It aus seiner Posterior gezogen und damit ct und Ht für den Filter gesetzt.
- Im univariaten stochastischen Volatilitätsmodell wird vn+1 aus N(0, σ²v,j) gezogen und die logarithmierte Varianz als ln ht = α0,j + α1,j ln ht−1 + vt mit Var(vt) = σ²v,j fortgeschrieben.
- Anschließend wird εn+1 aus N(0,1) gezogen, an+1 = √hn+1 εn+1 gesetzt und die Rendite aus rt = β0,j + β1,j x1t + … + βp,j xpt + at berechnet; beide Schritte werden für die Horizonte 2 bis ℓ wiederholt.
- Die erklärenden Variablen xjt müssen im Prognosezeitraum vorliegen oder sich der Reihe nach prognostizieren lassen.
- In der Tabellenkalkulation stehen in B1 die Trefferquote (Startwert 55) und in B2 der Profit Factor (Startwert 1,5); beide Werte gelten als repräsentativ für ein gutes System.
- In A5 erzeugt =RAND() eine gleichverteilte Zufallszahl zwischen 0 und 1. B5 enthält =IF(A4<$B$1/100,$B$2,−1): Liegt die Zufallszahl innerhalb der Gewinnwahrscheinlichkeit, erhält der Trade den Profit Factor als Auszahlung, sonst −1.
- Spalte C kumuliert die Trade-Gewinne, Spalte D zählt die Trades, Spalte E enthält =D5*(($B$2+1)*$B$1/100 −1) als kumulierten Durchschnittsgewinn; die Zeilen werden bis Zeile 504 kopiert, was 500 Trades ergibt.
- Mit F9 wird neu berechnet und eine neue zufällige Equity-Kurve erzeugt; durch Ändern von B1 und B2 lässt sich der Einfluss der Grundparameter auf den Erfolg beurteilen.
- Die Varianz des Projektbarwerts lässt sich schätzen, indem für die Inputs, etwa Marktgröße, Marktanteil und Gewinnmarge, Wahrscheinlichkeitsverteilungen angesetzt und per Simulation die Varianz der resultierenden Barwerte ermittelt wird.
- Dieser Simulationsweg funktioniert am besten, wenn nur eine oder zwei Größen die künftigen Cashflows wesentlich unsicher machen.
- Die Verteilungen für Inputs wie Marktgröße und Marktanteil lassen sich oft aus Markttests gewinnen.
- Im ersten Schritt einer Monte-Carlo-Simulation für Realoptionen werden für jeden zentralen Cashflow-Input Wahrscheinlichkeitsverteilungen und ihre Parameter festgelegt, bei einer Normalverteilung Mittelwert und Standardabweichung.
- In jedem Lauf wird aus jeder Verteilung ein Ergebnis gezogen und daraus der Barwert der Cashflows geschätzt.
- Nach wiederholten Läufen liegt eine Verteilung der Barwerte vor. Ihr Mittelwert soll der erwartete Projektwert sein.
- Die Standardabweichung dieser Verteilung der Barwerte dient als Varianzmaß, um Optionen auf das Projekt zu bewerten.
- Verteilungen entstehen auf drei Wegen: aus historischen Daten, aus Querschnittsdaten ähnlicher Anlagen oder aus einer gewählten statistischen Verteilung samt Parametern.
- Historische Daten dienen dort, wo eine lange und verlässliche Reihe vorliegt. Die jährlichen Änderungen der langfristigen US-Treasury-Bond-Sätze von 1928 bis 2010 bilden als Histogramm die Verteilung künftiger Änderungen. Das unterstellt, dass keine Strukturverschiebung die Historie unbrauchbar gemacht hat.
- Querschnittsdaten ersetzen die Zeitreihe, wenn vergleichbare bestehende Anlagen vorliegen. Die Vorsteuer-Operativmargen der US-Softwarefirmen im Januar 2011 sind so eine Verteilung. Man nutzt sie direkt oder sucht eine nahe standardisierte Verteilung. Direkt genutzt, gilt dieselbe Margenverteilung für alle Softwarefirmen.
- Ein Beispiel setzt operative Margen gleichverteilt zwischen 0 und 35 Prozent und Umsatzwachstum normalverteilt mit Erwartungswert 15 Prozent und Standardabweichung 10 Prozent. Viele Simulationspakete bieten ein breites Menü von Verteilungen. Die Wahl der Verteilung und ihrer Parameter bleibt schwierig.
- Manche Inputs sind diskret, andere stetig, manche historisch belegt, andere über eine statistische Verteilung beschrieben.
- Die nötige Zahl der Läufe steigt mit der Zahl der zufälligen Inputs, mit der Vielfalt der Verteilungstypen und mit der Spannweite der Ausgänge je Input. Der zusätzliche Beitrag jedes weiteren Laufs sinkt. Zu viele Läufe sind besser als zu wenige.
- Zwei Hindernisse waren Information und Rechenaufwand. Eine erwartete Umsatzwachstumsrate von 8 Prozent für fünf Jahre ist leichter zu setzen als Typ und Parameter der Verteilung. Bis zum Personal Computer waren Simulationen für den typischen Analysten zu aufwendig. Beide Schranken haben nachgelassen.
- Sinkt das operative Ergebnis, sinkt der Free Cashflow und der Wert. Zusätzlich wird die Kapitalrendite bei festem investiertem Kapital neu gerechnet. Sie fällt, und zur Haltung von 2 Prozent stabilem Wachstum muss mehr reinvestiert werden. Kapitalkosten und Wachstumsrate können mitvariieren, blieben im Exxon-Beispiel aber fest.
- David Hertz schlug 1964 in der Harvard Business Review vor, für die Inputs Verteilungen statt einer einzelnen besten Schätzung zu nutzen, weil der Output informativer wird. In seinem Beispiel hatte die Anlage mit der höheren erwarteten Rendite auch die höhere Chance, Geld zu verlieren, und das galt als Zeichen ihres Risikos.
- Nach gemischten Ergebnissen einer ersten Welle ist das Interesse an Simulationen als Werkzeug der Risikobeurteilung wieder gestiegen, besonders bei Derivaten.
- Ein zweiter Gebrauch betrifft Schranken, deren Verletzung sehr hohe Kosten erzeugt und die Firma sogar untergehen lassen kann. Die Simulation prüft die Wahrscheinlichkeit der Verletzung bei den heutigen Merkmalen der Firma und die Folgen für den Wert.
- Mit Monte-Carlo-Simulationen lassen sich alle möglichen Ergebnisse unter den Restriktionen des Mandats erzeugen. Liegt die tatsächliche Performance des Managers weit oben in dieser Menge, ist sie gut; liegt sie weit unten, ist sie schlecht.
- Zur VaR-Berechnung ähnelt die Monte-Carlo-Simulation der historischen Simulation, nutzt aber statt beobachteter Änderungen der Marktfaktoren ein Modell künftiger Portfoliorenditen und einen Zufallsgenerator für tausende hypothetische Portfoliorenditen. Der Value at Risk wird aus dieser Verteilung bestimmt.
- Für jede Variable wird eine Wahrscheinlichkeitsverteilung bestimmt. Stetige Verteilungen werden in diskrete Intervalle zerlegt, jedes Intervall steht für 1 Prozent oder 0,1 Prozent oder einen anderen bequemen Anteil, und vertreten wird es durch seinen Mittelpunkt.
- Jedem Intervall wird eine Nummer von 1 bis n zugewiesen. Bei 100 Intervallen erhält das erste Perzentil die Nummer 1 und das hundertste die Nummer 100.
- Die Renditeverteilung wird in Intervalle ganzer Prozentpunkte mit Zählern bei null gelegt, zum Beispiel 0,5 Prozent kleiner oder gleich i1 kleiner als 1,5 Prozent und 1,5 Prozent kleiner oder gleich i2 kleiner als 2,5 Prozent.
- Für die erste unabhängige Verteilung wird eine Zufallszahl aus dem Rechner oder einer Tabelle gezogen, bei weniger als 101 Intervallen eine zweistellige. Das Intervall mit dieser Nummer liefert seinen Mittelpunkt. Dasselbe geschieht für die übrigen Verteilungen, sodass je Variable eine Beobachtung vorliegt.
- Aus dem gezogenen Satz wird die Rendite i gelöst aus P0 gleich der Summe von t gleich 1 bis 6 von Dt geteilt durch (1 plus i) hoch t plus P6 geteilt durch (1 plus i) hoch 6. Der Zähler des passenden Renditeintervalls steigt um eins. Ein erstes i von 5,7 Prozent erhöht den Zähler i6.
- Die Schritte werden N-mal wiederholt und erzeugen eine Häufigkeitsverteilung. Jeder Zähler wird durch N geteilt und ergibt eine Wahrscheinlichkeit. Daraus werden Mittelwert, Standardabweichung oder jede andere Statistik berechnet. Je größer N, desto besser die Schätzung, wie bei jeder Zufallsstichprobe.
- Sind zwei Variable vollkommen positiv oder negativ korreliert, werden ihre Verteilungen als eine Variable simuliert, oder es wird in jedem Durchgang für beide dieselbe Zufallszahl verwendet.
- Zuerst werden Modellwahl und Kalibrierung an den historischen Risikofaktoränderungen Xt−n+1 bis Xt vorgenommen. Dann werden m unabhängige Realisationen der Risikofaktoränderungen der nächsten Periode gezogen, der Verlustoperator darauf angewandt und aus den simulierten Verlusten die Risikomaße geschätzt.
- Die Schätzung nutzt oft empirische Quantile und Shortfalls, kann aber auch auf angepassten univariaten Verteilungen oder einem Extremwertmodell für den Rand der simulierten Verluste beruhen.
- Die Zahl der Wiederholungen m ist innerhalb der Rechenzeit frei wählbar und kann viel größer als der historische Umfang n sein. Empirische VaR- und Expected-Shortfall-Schätzungen werden dadurch genauer als bei der Historical Simulation.
- Für den Mehrperiodenverlust werden im dynamischen Fall m Pfade der Länge h simuliert und der h-Perioden-Verlustoperator auf die Summe der simulierten Änderungen angewandt. Im unbedingten Fall werden Realisationen aus einer multivariaten Verteilung gezogen.
- Der Ordnungstatistik-Schätzer des Expected Shortfall braucht ein relativ großes [n(1 − α)]. Das ist in der Praxis selten gegeben, ausgenommen bei der Monte-Carlo-Schätzung des Risikos.
- Algorithmus 5.48 zieht aus einer LT-archimedischen Copula, indem zuerst V mit derjenigen Verteilung erzeugt wird, deren Laplace-Stieltjes-Transformierte die Inverse des Generators ist, dann unabhängige uniforme Xi, und Ui = Ĝ(−ln(Xi)/V) zurückgegeben wird. Clayton nutzt eine Gamma-Variable Ga(1/θ, 1) mit θ > 0, Gumbel eine positiv stabile Variable mit θ > 1, Frank eine diskrete Verteilung mit θ > 0.
- Abbildung 5.12 zeigt 1 000 simulierte Punkte einer vierdimensionalen austauschbaren Gumbel-Copula mit θ = 2; jede bivariate Randverteilung hat obere Tail Dependence. Abbildung 5.13 zeigt 10 000 Punkte der asymmetrischen Erweiterung C4,0,95,0,7 der Gumbel-Copula mit θ = 4.
- Die multivariate Schwellensimulation erzeugt zuerst Trajektorien aller Hazard-Raten und dann einen Vektor unabhängiger standard-exponentialverteilter Schwellen; bei einem hochdimensionalen Faktorvektor kann der erste Schritt sehr zeitaufwendig werden. Die Ausfallzeiten sind die Umkehrfunktionen der kumulierten Hazards an diesen Schwellen.
- Die rekursive Simulation erzeugt die erste Ausfallzeit aus der Summe der Hazard Rates, lost die Identität des Ausfallenden mit Wahrscheinlichkeit eigene Hazard Rate geteilt durch die Summe, und wiederholt das für die Überlebenden bis zur Fälligkeit oder bis alle ausgefallen sind.
- Die rekursive Simulation ist besonders effizient, wenn nur Ausfälle vor einem Fälligkeitstermin interessieren und Ausfälle selten sind: Oft liegt schon eine frühe geordnete Ausfallzeit hinter dem Termin, sodass nur wenige Ausfallzeiten simuliert werden müssen. Die Schwellensimulation muss dagegen die Ausfallzeiten aller Schuldner erzeugen.
- Der rekursive Algorithmus lässt sich auf Reduced-Form-Modelle mit interagierenden Intensitäten verallgemeinern.
- Ein Copula-Modell wird simuliert, indem man die Hazard-Raten und unabhängig davon den Copula-Vektor erzeugt und die Ausfallzeiten als erste Zeit setzt, zu der die Überlebensfunktion der kumulierten Hazard unter die entsprechende Komponente fällt.
- In den meisten praktisch relevanten Fällen müssen Default Swaps höherer Ordnung per Monte-Carlo-Simulation bewertet werden; dafür ist die rekursive Ausfallzeitsimulation nützlich. In bestimmten Sonderfällen sind sie analytisch auswertbar.
- Algorithmus 9.42 simuliert Faktor-Copula-Modelle in zwei Schritten: zuerst eine Realisierung des Faktors V, dann unabhängige Ausfallzeiten mit der bedingten Verteilungsfunktion 1 minus der bedingten Überlebensfunktion gegeben V.
- Die Importance-Sampling-Techniken für statische Bernoulli-Mischmodelle aus Abschnitt 8.5 verbessern Algorithmus 9.42, besonders bei seltenen Ereignissen wie der Bewertung von CDO-Tranchen mit hohen Attachment Points.
- Modelle mit interagierenden Intensitäten lassen sich mit einer Variante der rekursiven Ausfallzeit-Simulation, Algorithmus 9.38, simulieren. Für großes m, bei einem Zustandsraum der Größe 2 hoch m, sind die Kolmogorov-Gleichungen nicht mehr brauchbar, und man simuliert.
- Unabhängige zusammengesetzte Poisson-Summen lassen sich zweistufig simulieren: zuerst die Komponente i mit Wahrscheinlichkeit λi/λ ziehen, dann einen Schaden aus der Verteilung dieser Komponente.
- Ein homogener Poisson-Prozess mit Rate λ wird simuliert, indem die Zwischenereigniszeiten unabhängig und identisch exponentialverteilt mit Parameter λ gezogen werden.
- Gegeben N(t) = k haben die Eintrittszeiten dieselbe Verteilung wie die geordnete Stichprobe von k unabhängigen, auf [0, t] gleichverteilten Zufallsvariablen. Die bedingte gemeinsame Dichte ist k! geteilt durch t hoch k auf 0 < t1 < … < tk < t.
- Einen gemischten Poisson-Pfad simuliert man, indem zuerst eine Realisierung der zufälligen Intensität gezogen und danach ein homogener Poisson-Pfad mit dieser Rate erzeugt. Eine einzelne Realisierung ist statistisch nicht von einem homogenen Poisson-Pfad zu unterscheiden; erst viele Wiederholungen zeigen die andere Streuung.
- Ein inhomogener Poisson-Prozess mit beschränkter Intensität λ(s) ≤ c entsteht durch Ausdünnen eines homogenen Poisson-Prozesses der Rate c: jeder Punkt wird unabhängig von den anderen mit Wahrscheinlichkeit 1 − λ(Ti)/c gelöscht.

## Voraussetzungen

- Nach der Wahl der Verteilung ist die Parameterschätzung das nächste Problem. Konfidenzgrenzen dieser Schätzungen können die Prognosen erheblich verändern, deshalb ist eine Sensitivitätsanalyse nötig.
- Keines der Schätzverfahren arbeitet sehr gut, wenn wenig historische Daten vorliegen, was bei Finanzproblemen gewöhnlich der Fall ist. Für einen Unternehmer ohne Erfolgsgeschichte oder mit sehr kurzer Historie ist das nahezu sicher ein echtes Problem.

## Anwendung im Trading

- Ist die bedingte Verteilung der Innovation nicht gaußsch, zum Beispiel eine Student-t oder eine generalized error distribution, kann der Mehrperioden-VaR durch Simulation bestimmt werden.
- Monte-Carlo-Methoden, die viele mögliche Ausgänge simulieren, sind ein nützlicher Weg, die Wirkung ökonomischer Schocks im Expectations Investing zu betrachten, etwa scharfe Änderungen von Rohstoffpreisen wie Öl, Naturkatastrophen, Inflation, geopolitische Unruhe und Änderungen der Notenbankpolitik.
- Die Schocks lassen sich über die Branchenkarte auf Wirtschaft, Branche und Firma und dann über die Expectations Infrastructure auf die Wertauslöser Umsatz, operative Kosten und Investitionen sowie auf die Wertfaktoren Menge, Preis und Mix, operativer Hebel, Skaleneffekte, Kosteneffizienz und Investitionseffizienz bis zu den Werttreibern Umsatzwachstum, operative Gewinnmarge und inkrementelle Investitionsquote durchrechnen.
- Crystal Ball und @Risk sind Excel-Zusätze, mit denen sich solche Simulationen rechnen lassen.
- Weil Projekte nicht gehandelt werden, kommt die Varianz einer Expansionsoption entweder aus Simulationen oder aus der Varianz der Firmenwerte börsennotierter Firmen in dem Geschäft.
- In der Tabelle der sonstigen Warteoptionen wird die Varianz des Barwerts aus der kommerziellen Nutzung eines Copyrights oder einer Lizenz aus einer Simulation gewonnen. Die Varianz unbebauten Lands ist die Varianz der Werte von Gewerbeimmobilien am Standort.

## Regeln und Kriterien

- Eine erwartete APR von 10 Prozent, signifikant innerhalb von 1 Prozent, bedeutet, dass unter 10.000 simulierten Preisreihen derselben Länge und mit denselben ersten drei Momenten nur 100 eine APR von mindestens 10 Prozent haben.
- Dieselbe Aussage bedeutet alternativ, dass nur eine von 100 Permutationen der Einstiegstage eine APR von mindestens 10 Prozent erreicht.
- Szenarioanalyse, auch mit mehreren Szenarien, erfasst nicht alle möglichen Ausgänge. Die Summe der Wahrscheinlichkeiten kann unter eins liegen. Entscheidungsbäume und Simulationen sollen alle Ausgänge erfassen, die Wahrscheinlichkeiten summieren sich auf eins, und die Erwartungswerte sind mit der einzelnen risikoadjustierten Schätzung vergleichbar.
- Diskretes, unabhängiges und sequenzielles Risiko wird mit einem Entscheidungsbaum bewertet. Diskretes, korreliertes und gleichzeitiges Risiko mit der Szenarioanalyse. Stetiges Risiko, gleich ob korreliert oder unabhängig und gleich ob sequenziell oder gleichzeitig, mit Simulationen.
- Simulationen hängen daran, Verteilungen und Parameter schätzen zu können, und arbeiten am besten, wenn umfangreiche historische und Querschnittsdaten vorliegen. Entscheidungsbäume brauchen Wahrscheinlichkeiten an jedem Zufallsknoten und passen, wo Vergangenheit oder Populationsmerkmale diese Wahrscheinlichkeiten tragen. Bei neuem und unberechenbarem Risiko fallen Analysten auf die Szenarioanalyse zurück.
- Als Ersatz der risikoadjustierten Bewertung werden die Cashflows mit dem risikofreien Satz abgezinst, und die Streuung der Werte ist das Risikomaß. Zwischen zwei Anlagen mit demselben so gewonnenen Erwartungswert wird die mit der geringeren Streuung der simulierten Werte gewählt. Das unterstellt, dass jedes in die Simulation eingebaute Risiko entscheidungsrelevant ist.
- Mit mehr Daten und Rechenleistung sind probabilistische Ansätze häufiger geworden. Eine Kapitalbudgetierung mit 20 bis 30 Szenarien oder eine Monte-Carlo-Simulation an einer Aktienbewertung ist nicht ungewöhnlich.
- Bei allen drei Wegen ist der Schlüssel, Risiko nicht doppelt zu zählen, also nicht gleichzeitig risikoadjustiert abzuzinsen und die Streuung des geschätzten Wertes als Risikomaß zu nehmen, und Entscheidungen nicht auf die falsche Art von Risiko zu stützen.

## Risiken und Grenzen

- Andere Eingabewerte würden andere Zahlen liefern, und die gewählten Kombinationen sollen die allgemeinen Fälle abdecken.
- Fehlt in der simulierten Performance ein stabiles Muster, existiert keine optimale Handelsregel.
- Die Varianzreduktion außer Stichprobe ist für Risk-Parity-Investoren wegen ihres erheblichen Hebels entscheidend.
- Ein einzelner historischer Datensatz, in dem Hierarchical Risk Parity gewinnt, wäre wegen Selection Bias zu leicht gewählt.
- Simulierte Renditen haben deutlich bessere statistische Signifikanz und ähneln dem Value-at-Risk großer Banken und Hedgefonds.
- Ihr Nachteil ist, dass der simulierte Maximal-Drawdown seltener sein kann als einmal in einer Million Jahren und dass serielle Korrelationen der Historie fehlen.
- Die Drawdown-Schätzung dieses Abschnitts beruht auf der simulierten Strategiereihe, nicht auf den historischen Backtest-Renditen.
- Das Verfahren kann keine Konfidenzintervalle erzeugen, weil es keine Hypothese über die mittlere Rendite der Regel testet.
- Masters prüfte seine Power gemeinsam mit White's Reality Check an künstlichen Regeln beiderseits der Benchmark; bei extrem großer Varianz einer Regel mit negativer erwarteter Rendite kann die Power drastisch sinken, in wahrscheinlicheren Fällen der technischen Analyse sind beide Verfahren einigermaßen robust.
- Die Erweiterung von Romano und Wolf scheint auch die Power dieses Verfahrens zu steigern; die erweiterte Fassung wird gemeinfrei gestellt, der Code auf www.evidencebasedta.com.
- Verschiedene Nullhypothesen liefern verschiedene Signifikanzschätzungen, weil jede simulierte Verteilung die Strategie mit einem anderen Zufalls-Benchmark vergleicht.
- Gibbs-Ausreißererkennung rechnet aufwendig, schätzt aber Parameter und Ausreißer gemeinsam; das traditionelle Verfahren trennt Schätzung und Erkennung, ist schneller und kann bei mehreren Ausreißern Scheintreffer liefern.
- Ergebnis und Effizienz des Griddy Gibbs hängen von der gewählten Spanne für ht ab.
- Hohes Alpha und eine hohe Information Ratio verhindern nicht, dass fast jeder dieser Manager irgendwann in den 50 Jahren von seinen Kunden gefeuert worden wäre.
- Der schwierigste Schritt ist die Schätzung der Verteilungen und Parameter. Das ist leichter, wenn die Firma ähnliche Projekte kennt, etwa ein Händler ein neues Geschäft, als bei einem neuen Produkt oder einem neuen Markt.
- Sind die eingehenden Verteilungen zufällig, ist das Ergebnis bedeutungslos, auch wenn es eindrucksvoll aussieht.
- Gebraucht wird die Varianz des Werts über die Zeit, nicht die Varianz zu einem Zeitpunkt. Ein Markttest zeigt die heutige Schätzunsicherheit über das Marktpotenzial. Entscheidend ist, wie sich der Markt entwickelt. Er kann heute fast sicher bekannt sein und in einem oder drei Jahren unsicher.
- Zu schätzen ist die Standardabweichung des Projektwerts, der Summe der Barwerte, nicht die Standardabweichung von Jahresgewinn oder Jahres-Cashflow.
- Der simulative Cashflow ist ein erwarteter Cashflow und nicht risikoadjustiert. Abzuzinsen ist er mit einem risikoadjustierten Satz. Die Ausnahme tritt ein, wenn die Standardabweichung der simulierten Werte selbst das Risikomaß ist und die Entscheidung darauf gestützt wird. Dann zählt ein risikoadjustierter Diskontsatz das Risiko doppelt.
- Die Varianz der simulierten Werte um den Erwartungswert erinnert sichtbar daran, dass der Wert in unsicherer Umgebung geschätzt wird. Zwischen zwei gleich unterbewerteten Aktien kann die mit der weniger volatilen Wertverteilung die bessere Anlage sein.
- Auch zufällige Inputs erzeugen gut aussehenden Output. Reale Daten passen selten in statistische Verteilungen. Korrelationen müssen stabil und prognostizierbar bleiben, sonst werden sie schwer modellierbar. Verschiebungen der Marktstruktur ändern Form oder Parameter der Verteilung.
- Ob ein Zufallsportfolio investierbar oder erreichbar ist, ist strittig. Sicher unmöglich ist, das Portfolio zu Periodenbeginn so zu bauen, dass es die Medianrendite aller möglichen Ergebnisse trifft. Der Manager muss von Anfang an Positionen eingehen.
- Die Monte-Carlo-Simulation ist aufwendiger als die anderen VaR-Verfahren und trägt ein größeres Modellrisiko.
- Die Varianz-Kovarianz-Methode ist am leichtesten umzusetzen, setzt aber normalverteilte Renditen voraus. Portfoliorenditen und insbesondere Hedgefonds-Renditen sind nicht normalverteilt.
- Die historische Simulation gilt als möglicherweise am genauesten, passt zu allen Assetarten und ist Treuhändern leichter zu erklären, verlangt aber die Verarbeitung sehr großer historischer Datenmengen.
- Das Verfahren löst nicht die Suche nach einem multivariaten Modell, und die Ergebnisse sind nur so gut wie dieses Modell. Im Marktrisiko ist ein dynamisches Modell wünschenswert, etwa eine GARCH-Struktur mit schwer schwänziger multivariater bedingter Verteilung wie der multivariaten t.
- Bei großen Portfolios ist jeder Simulationsschritt eine Neubewertung. Das wird teuer, wenn viele Derivate keine geschlossene Bewertung haben. Varianzreduktion, darunter Importance Sampling, kann helfen; für Kreditrisiko wird Importance Sampling in Abschnitt 8.5 behandelt.
- Glasserman, Heidelberger und Shahabuddin (1999) geben Delta-Gamma-Näherungen und fortgeschrittene Simulation für das VaR von Derivateportfolios bei schwer schwänzigen Risikofaktoren.
- Sowohl die schnelle Fourier-Transformation als auch die Panjer-Rekursion verlangen in der Regel eine anfängliche Diskretisierung der Schadenverteilung, die einen Approximationsfehler einführt. Ist die Wahrscheinlichkeit eines Schadens der Höhe null positiv, gilt eine korrigierte Rekursion mit dem Faktor 1 geteilt durch (1 − a mal dieser Punktmasse).

## Beispiele

- Untersucht werden die Prognosen 10, 5, 0, minus 5 und minus 10 zusammen mit den Halbwertszeiten 5, 10, 25, 50 und 100.
- Die maximale Haltedauer in diesen Simulationen beträgt 100 Beobachtungen.
- Ein idiosynkratischer Schock bestraft die Konzentration von CLA, ein Schock auf mehrere korrelierte Anlagen bestraft die ignorierte Korrelationsstruktur des Inverse-Varianz-Portfolios.
- Kolanovic und Koautoren (2017) bestätigen die Robustheit zusätzlich mit eigenen Simulationsstudien.
- Der gemeinsame Schock setzt an zwei Zeitpunkten die Werte minus 0,5 und 2 auf zwei Reihen, der spezifische Schock dieselben Werte auf eine Reihe.
- Von 10.000 Zufallsreihen haben 1.166 eine durchschnittliche Strategierendite mindestens so hoch wie die beobachtete. Die Nullhypothese wird nur mit 88 Prozent Wahrscheinlichkeit verworfen.
- Die Form der Renditeverteilung hat etwas mit dem Erfolg der Strategie zu tun. Der Mittelwert ist die weniger wahrscheinliche Ursache, weil die Position zu verschiedenen Zeiten long oder short sein kann.
- Eine erwartete APR von 10 Prozent, auf 1 Prozent statistisch signifikant, bedeutet: Von 10.000 simulierten Preisreihen mit derselben Länge und denselben ersten drei Momenten wie die historische Preisreihe haben nur 100 eine APR von mindestens 10 Prozent.
- Im zweiten Test des TU-Beispiels haben 1.166 von 10.000 Zufallsreihen eine mindestens ebenso hohe durchschnittliche Strategierendite. Die Null wird nur mit 88 Prozent Wahrscheinlichkeit verworfen.
- Die Form der Renditeverteilung hat etwas mit dem Erfolg zu tun. Jede zufällige Renditeverteilung mit hoher Kurtosis kann Momentum-Strategien begünstigen.
- Der Plot von f gleich 0 bis 23 zeigt ein Maximum nahe 19; fminbnd liefert 19, nahe dem Kelly-Wert 18,4.
- Ein anderer Zufallsstart liefert einen etwas anderen optimalen f, idealerweise nicht weit davon entfernt.
- Bei f gleich 31 ist die Wachstumsrate minus 1, weil die negativste Periodenrendite minus 0,0331 ist und jeder Hebel über 1 geteilt durch 0,0331 gleich 30,2 in dieser Periode zum Totalverlust führt.
- Dieselbe Reihe hat bei f gleich 19,2 den maximalen Drawdown minus 0,999, bei 9,6 noch minus 0,963, und bei etwa 2,7 einen Betrag von etwa 0,5.
- Nach 100.000 Tagen liegt die CPPI-Wachstumsrate bei 0,002484 pro Tag gegen 0,002525 der Alternative, bei D gleich 0,5; der CPPI-Drawdown bleibt unter 0,5, der andere ohne Stop-Loss beträgt 0,9 selbst bei halbem Optimalhebel.
- Bei TT-4-91 werden 6.800 tägliche Ausgaben von plus 1 oder minus 1 ohne Zurücklegen mit 6.800 trendbereinigten Ein-Tages-Vorwärtsänderungen des S&P 500 gepaart, multipliziert und gemittelt, und das 5.000 Mal.
- Der Monte-Carlo-p-Wert ist fast identisch mit dem Bootstrap-p-Wert, die Regel hat also möglicherweise Vorhersagekraft.
- Um die Auswahl der besten von 10 zu simulieren, wurden zehn Historien erzeugt, die höchste mittlere Rendite notiert und das 10.000-mal wiederholt; aus den 10.000 Werten entstand die Stichprobenverteilung dieser Statistik.
- Für den Fall ohne Data Mining wurden 1.000 Historien von je 24 Monaten erzeugt.
- Der Bias für die beste von 2, 10, 50 und 400 wurde jeweils über 10.000 Wiederholungen gemessen, alle Historien 24 Monate lang, Gewinnwahrscheinlichkeit 0,50 und Renditen unkorreliert.
- Die Monatszahl wurde von einem Monat bis 1.000 in Schritten von 50 Monaten variiert, und der Bias wurde bei jedem Schritt für die beste von 10 und die beste von 100 berechnet, alle mit erwarteter Rendite null.
- Im TU-Beispiel erzeugt pearsrnd 10.000 Renditepfade mit demselben Mittelwert, derselben Standardabweichung, Schiefe und Kurtosis, aber ohne die eingebetteten Korrelationen; die Preise sind das kumulative Produkt aus eins plus der simulierten Rendite, minus eins.
- Davon haben 1.166 eine mindestens so hohe durchschnittliche Strategierendite wie die beobachtete Reihe, die Null wird nur mit 88 Prozent verworfen.
- Unter 100.000 Zufallsanordnungen der Long- und Short-Einstiegstage der TU-Strategie erreicht keine die beobachtete Durchschnittsrendite.
- Von 10.000 Zufallsreihen der TU-Renditen mit denselben Momenten erreichen 1.166 mindestens die beobachtete Strategierendite, die Null wird nur mit 88 Prozent verworfen.
- Die bedingte Likelihood einer simulierten WACD(1,1)-Reihe mit 500 Beobachtungen schätzt ω = 0,364 (wahr 0,3), γ1 = 0,100 (wahr 0,2), ω1 = 0,767 (wahr 0,7) und α = 1,477 (wahr 1,5), mit Standardfehlern 0,139, 0,025, 0,060 und 0,052.
- Für die simulierte GACD(1,1)-Reihe lauten die Schätzungen ω = 0,401 (wahr 0,3), γ1 = 0,343 (wahr 0,2), ω1 = 0,561 (wahr 0,7), α = 0,436 (wahr 0,5) und κ = 2,077 (wahr 1,5), mit Standardfehlern 0,117, 0,074, 0,065, 0,078 und 0,653.
- Die Schätzungen der simulierten Reihen erscheinen vernünftig; die standardisierten Reihen êi = xi/ψ̂i zeigen keine signifikanten seriellen Korrelationen.
- Die Zinsregression wird mit 2100 Gibbs-Iterationen geschätzt, die ersten 100 werden verworfen; die Zeitplots der 2000 behaltenen Ziehungen sind stabil, und ein zweiter Lauf mit anderen Startwerten konvergiert ähnlich.
- Die Ausreißerschätzung des AR(3) läuft über 1050 Iterationen mit 50 Burn-in, Startwerte ϵ = 0,05, σ² = 0,012, φ1 = 0,2, φ2 = 0,02 und φ3 = 0,1.
- Jacquier, Polson und Rossi (1994) ziehen ht mit dem Metropolis-Algorithmus; dieser Abschnitt benutzt dafür Griddy Gibbs, mit einem Gitterbereich als Vielfachem der unbedingten Stichprobenvarianz von rt.
- Die bedingte Posterior von ht für 1 < t < n ist proportional zu ht hoch −1,5 mal exp[−(rt − x′t β)²/(2 ht) − (ln ht − µt)²/(2 σ²)], mit µt = [α0(1 − α1) + α1(ln ht+1 + ln ht−1)] / (1 + α1²) und σ² = σ²v / (1 + α1²).
- Das univariate SV-Modell läuft über 2500 Gibbs-Iterationen, die ersten 500 werden verworfen; die Dichten in Abbildung 12.5 beruhen auf 2000 Iterationen.
- Das bivariate Modell läuft ebenfalls über 2500 Iterationen mit 500 Burn-in; die Tabellenwerte beruhen auf den letzten 2000 Iterationen.
- Zur Konvergenzprüfung werden mehrere Läufe mit anderen Startwerten und Iterationszahlen verglichen; ein zweiter Lauf mit 500 + 1000 statt 500 + 2000 Iterationen liefert nahe beieinander liegende Posteriormittel.
- Die Dichten von log(χ² mit 1 Freiheitsgrad) und der Sieben-Normal-Mischung in Abbildung 12.12 beruhen auf 100.000 simulierten Beobachtungen; die Näherung ist sehr gut.
- Startwerte von {g11,t, g22,t, q21,t} stammen aus dem BEKK(1,1); die Werte bei t = 1 werden als gegeben gesetzt, und BEKK wird in Matlab geschätzt.
- Die Schätzung des stochastischen Volatilitätsmodells für die S&P-500-Monatsrenditen von Januar 1962 bis November 2004 verwendet Gibbs-Sampling mit Forward-Filtering-Backward-Sampling über 2000 plus 8000 Iterationen, die ersten 2000 als Burn-in.
- Die Prognosen des stochastischen Volatilitätsmodells in Tabelle 12.6, Ursprung Dezember 1999, stammen aus einem Gibbs-Lauf mit 2000 plus 2000 Iterationen: die Renditeprognosen der Horizonte 1 bis 5 sind 0,53, 0,78, 0,92, 0,88 und 0,84, die Volatilitätsprognosen 19,31, 19,36, 19,35, 19,65 und 20,13.
- In Illustration 28.1 liefert eine Simulation der Projekt-Cashflows eine Standardabweichung von 42 Prozent im Barwert der Cashflows bei einem Erwartungswert von 33,5 Millionen Dollar. Die eingesetzte Varianz ist 0,42 zum Quadrat, also 0,1764.
- Für den Ölpreis von Exxon dienen dreißig Jahre inflationsbereinigter Preise. Die nächste statistische Verteilung ist die Lognormalverteilung, mit Parametern nahe an der Historie. Die Preise reichen von etwa 8 Dollar je Barrel bis über 120 Dollar. Als Mittel dient der damalige Preis von 45 Dollar. Eine Ölmeinung lässt sich durch einen höheren oder niedrigeren Mittelwert einsetzen.
- Für Exxon wurden 10.000 Simulationen gerechnet, in denen der Ölpreis variiert und Firma und Wert je Aktie jeweils neu bewertet werden. Der durchschnittliche Wert je Aktie betrug 69,59 Dollar, das Minimum 2,25 Dollar und das Maximum 324,42 Dollar.
- Die Wahrscheinlichkeit, dass der Wert je Aktie unter dem Kurs von 64,83 Dollar liegt, ist größer als 50 Prozent. Die Wahrscheinlichkeit, dass die Firma wirklich unterbewertet ist, liegt damit unter 50 Prozent. Diese Information geht in die Anlageentscheidung ein.
- Neben dem Erwartungswert von 69,59 Dollar je Aktie wurden eine Standardabweichung dieses Wertes und eine Gliederung nach Perzentilen geschätzt.
- Bei SCI sprachen Vorprüfungen dafür, dass ein Normalmodell nicht schlecht ist. Dasselbe zeigt der Vergleich mit dem nichtparametrischen Ansatz. Das Modell ist Gt verteilt wie normal mit Mittel 10,04 Prozent und Standardabweichung 18,6 Prozent, geschätzt mit den Standardschätzern.
- Die Standardschätzer werden bei Thompson, Williams und Findlay (2003), Seiten 229 bis 231, dargestellt.
- Für 2011 und für 2012 wurden je 500 Simulationen gezogen. Die Medianprognosen betragen 2,425 und 2,603 Milliarden Dollar.
- Die parametrische Verteilung 2011 hat Minimum 1,216, erstes Quartil 2,135, Median 2,425, Mittel 2,418, drittes Quartil 2,703 und Maximum 3,593 Milliarden Dollar.
- Median und Mittelwert liegen sehr nahe beieinander, ein weiteres Indiz, dass die Normalverteilung nicht völlig falsch ist. Die ganze Schwankungsbreite ist auszuweisen, nicht nur ein Punkt.
- Ex post betrugen die Umsätze 2,316 Milliarden Dollar 2011 und 2,410 Milliarden 2012. Im Zweijahresvergleich hat der Normal-Median MAE 129, RMSE 133 und MAPE 0,054, der Normal-Mittelwert MAE 151, RMSE 166 und MAPE 0,063.
- Über 2011 bis 2014 lagen naive und SMA-Prognosen bei etwa 16 Prozent Prognosefehler, die stochastischen bei etwa 6 bis 7 Prozent. Der Normal-Median hat MAE 159, RMSE 170 und MAPE 0,062, der Normal-Mittelwert MAE 222, RMSE 240 und MAPE 0,085.
- Im Beispiel ist das parametrische Modell leicht besser als das nichtparametrische, nur weil das prozentuale Umsatzwachstum symmetrisch und unter Diagnose nicht signifikant nichtnormal ist. Ist ein parametrisches Modell angezeigt und verfügbar, soll man es nutzen.
- Die abgebildete Trajektorie des Basic Affine Jump Diffusion nutzt die Parameter κ = 0,6, Niveau 0,02, σ = 0,14, Sprungintensität 0,2 und mittlere Sprunghöhe 0,1 und startet auf dem Langfristmittel.
- Abbildung 10.3 zeigt n = 100 000 Realisierungen einer zusammengesetzten Poisson-Verteilung mit λ = 100 und standard-exponentialen Schäden, zusammen mit der Normalapproximation Φ von (x − 100) geteilt durch die Quadratwurzel aus 200.
- Abbildung 10.4 vergleicht auf doppelt logarithmischer Skala jenseits des 90-Prozent-Quantils die Normal- und die übersetzte Gamma-Approximation mit denselben simulierten Daten. Die Gamma-Approximation arbeitet im oberen Rand besser; die Normalapproximation unterschätzt das Verlustpotenzial.
- Für das Industriemodell mit λ = 100 und Lognormal(1, 1), nach Frachot (2004), und für Pareto(4, 1), eine bei Moscadelli (2004) verwendete Klasse, wurden je n = 100 000 Summen simuliert. Die GPD-Schwellen in den Abbildungen sind u = 650 und u = 50.
- Abbildung 10.8 zeigt zehn Pfade eines homogenen Poisson-Prozesses mit λ = 100 auf [0, 1] in einem engen Band. Abbildung 10.9 zeigt zehn Pfade eines gemischten Poisson-Prozesses mit gammaverteilter Intensität Ga(100, 1), also demselben Erwartungswert 100, und deutlich größerer Streuung.
- Abbildung 10.10 ist ein simulierter Zählprozess, der zufällig zwischen den Intensitäten λ = 10 und λ = 100 wechselt.
- Für die zusammengesetzte Poisson-Verteilung mit λ = 100 und Lognormal(1, 1) wurden n = 100 000 Summen simuliert. Die Panjer-Rekursion nach einer äquidistanten Diskretisierung von etwa 0,5 schätzt das 99,9-Prozent-Quantil mit 735, sehr nahe an der GPD-Schätzung, und ist um das Quantil 0,999 sehr gut. Jenseits von 0,999 werden Rundungsfehler wichtig und der Rand driftet ab.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 248–267 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-014-p248-p267|S. 248–267]]
- Advances in Financial Machine Learning.pdf, S. 267–286 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-015-p267-p286|S. 267–286]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 210–229 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-012-p210-p229|S. 210–229]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 229–248 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-013-p229-p248|S. 229–248]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 305–324 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-017-p305-p324|S. 305–324]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 324–343 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-018-p324-p343|S. 324–343]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 419–438 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-023-p419-p438|S. 419–438]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-012-p210-p229|S. 210–229]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-013-p229-p248|S. 229–248]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-015-p267-p286|S. 267–286]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-020-p362-p381|S. 362–381]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-034-p628-p647|S. 628–647]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-035-p647-p666|S. 647–666]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-036-p666-p685|S. 666–685]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-037-p685-p704|S. 685–704]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 191–210 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-011-p191-p210|S. 191–210]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 235–239 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-017-p235-p239|S. 235–239]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 210–229 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-012-p210-p229|S. 210–229]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 799–818 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-043-p799-p818|S. 799–818]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 818–837 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-044-p818-p837|S. 818–837]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 913–932 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-049-p913-p932|S. 913–932]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 932–951 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-050-p932-p951|S. 932–951]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 58–77 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-004-p058-p077|S. 58–77]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-011-p191-p210|S. 191–210]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 210–229 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-012-p210-p229|S. 210–229]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 324–343 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-018-p324-p343|S. 324–343]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-011-p191-p210|S. 191–210]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 229–248 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-013-p229-p248|S. 229–248]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 305–324 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-017-p305-p324|S. 305–324]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-020-p362-p381|S. 362–381]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 381–400 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-021-p381-p400|S. 381–400]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 438–457 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-024-p438-p457|S. 438–457]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 457–476 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-025-p457-p476|S. 457–476]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-026-p476-p495|S. 476–495]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 495–514 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-027-p495-p514|S. 495–514]]

## Verwandte Themen

- Dynamic Financial Analysis, auch Dynamic Solvency Testing, ist ein auf großmaßstäblichen Computersimulationen beruhender Ansatz zur integrierten Finanzmodellierung von Schaden- und Rückversicherern, mit dem Risiken und Nutzen strategischer Entscheidungen beurteilt werden.
