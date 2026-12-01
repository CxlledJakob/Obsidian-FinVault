---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Risikomessung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Modellrisiko


## Kurzdefinition


## Kernaussagen

- Die Annahme, die künftige Verteilung der Marktrenditen gleiche der vergangenen, ist meist falsch; quantitative Modelle können es nicht besser.
- Viele Risikotechniken unterstellen zusätzlich, dass die Verteilung der Strategierenditen dieselbe bleibt, am restriktivsten als Gauß-Verteilung.
- Selbst bei gültiger Gauß-Annahme bleiben Schätzfehler für Mittelwert und Varianz, und künftige Momente müssen nicht den historischen entsprechen.
- Ein dadurch überschätzter Hebel kann zum Ruin führen, und nichtgaußische Renditen können den Kelly-Hebel schon im Backtest auf einen maximalen Drawdown von minus 1 bringen.
- In der Finanzwelt ist, was für eine Preisreihe galt, künftig nicht zwingend wahr; eine Mean-Reversion-Reihe kann dauerhaft zum Trend werden.
- Gute Strategien können durch Regimewechsel scheitern, selbst wenn die Fallstricke aus Kapitel 1 entfernt sind.
- Live-Abweichungen vom Backtest entstehen oft durch einen Regime Shift der Marktstruktur infolge von Regulierung oder Makroökonomie, nicht durch Backtest-Fallstricke.
- Auch bei einer algorithmischen Strategie bleiben Entscheidungen nötig, ob die Modelle noch gültig sind.
- Wissenschaft kommt eigentlich nur mit stationären Statistiken zurecht, während die Verteilung der Preise nicht über die Zeit unverändert bleibt.
- Der traditionelle Ansatz nimmt an, die Stichprobenverteilung sei normal und damit glockenförmig. Trifft das nicht zu, werden die Schlüsse ungenau. Deshalb schätzt der Autor die Stichprobenverteilung des Mittelwerts mit einer Computersimulation.
- Je zahlreicher die Annahmen, Bedingungen und Nebenbedingungen einer Erklärung sind, desto eher passt sie eine Menge von Beobachtungen zufällig. Einfachere Erklärungen treffen die wahren Muster eher.
- Bei einer Kleinste-Quadrate-Regression ist ein perfekter Fit garantiert, wenn die Funktion so viele Freiheitsgrade wie Datenpunkte hat. Eine Kurve mit dieser Flexibilität beschreibt dann höchstwahrscheinlich neben der eigentlichen Beziehung die Zufallsschwankungen der Daten.
- Unter sonst gleichen Bedingungen ist die einfachere Erklärung eher richtig. Gibt es genug Daten und stammen sie aus einem komplexen Prozess, kann ein aufwendiges Modell sehr wohl gerechtfertigt sein.
- Dass manchmal geurteilt werden muss, macht quantitative Regeln nicht nutzlos und algorithmische Händler nicht weniger leistungsfähig als diskretionäre: Kahneman schreibt, Experten seien Algorithmen in jedem Bereich mit erheblicher Unsicherheit einheitlich unterlegen, von Fußballsiegern bis zur Lebenserwartung von Krebspatienten, und der Finanzmarkt sei hoffentlich keine Ausnahme.
- Hat das Modell frühere Stressphasen im Backtest überstanden, wird der Hebel vor einer kommenden Krise nicht gesenkt; konservativer wird schon in guten Zeiten gehebelt, weil die unbekannten Unbekannten schaden und das Modell davor nicht abgeschaltet werden kann.
- Underperformance gegenüber dem Backtest soll auf einen fundamentalen Grund zurückgeführt und quantitativ geprüft werden, wie beim Paar GLD gegen GDX, das 2008 die Kointegration verlor und nach Aufnahme des Rohölpreises wieder funktionierte.
- Kelly auf jede Strategie einzeln ist nach der Erfahrung praktischer als die mathematisch optimale Gesamtallokation, sobald ein schwerer Drawdown die Annahme unveränderter erwarteter Renditen und Volatilitäten infrage stellt.
- Der VaR ist eine Punktschätzung des möglichen Verlusts, enthält Unsicherheit und neigt dazu, den tatsächlichen Verlust zu unterschätzen, wenn ein Extremereignis eintritt.
- Die meisten VaR-Verfahren ignorieren die Parameterunsicherheit, weil die prädiktive Verteilung schwer zu erhalten ist, obwohl sie die Parameterunsicherheit eines korrekt spezifizierten Modells berücksichtigen würde.
- Zwei Anlagen können denselben VaR haben und dennoch unterschiedliche Verluste erleiden, sobald der VaR überschritten wird.
- Die Wurzel-der-Zeit-Regel von RiskMetrics wird ungültig, wenn die Annahme eines Mittelwerts null oder das spezielle IGARCH(1,1) ohne Drift nicht gilt.
- Schwere Ränder der Renditen führen dazu, dass die Normalannahme den VaR oft unterschätzt.
- Die VaR-Verfahren liefern für dieselbe IBM-Position deutlich verschiedene Beträge, weil die Schätzung des Schwanzes einer Verteilung erhebliche Unsicherheit enthält. Einen wahren VaR zum Genauigkeitsvergleich gibt es nicht; der Text empfiehlt, mehrere Verfahren zu rechnen, um die Spanne zu sehen.
- Der klassische Extremwert-VaR hängt von der Blocklänge n ab. Ein großes n stützt die Grenzverteilung, lässt bei festem Stichprobenumfang aber weniger Blöcke für die Schätzung von Skala, Lage und Form. Die Stabilität des resultierenden VaR soll geprüft werden.
- Für die täglichen IBM-Logrenditen unterschätzt die klassische Extremwerttheorie den VaR gegenüber dem empirischen Quantil bei 5 und 1 Prozent. Bei 9190 Beobachtungen können diese empirischen Quantile als vorsichtige Untergrenzen gelten; bei 0,1 Prozent ist das empirische Quantil dafür nicht mehr verlässlich.
- Die Schwelle im Peaks-over-Thresholds-Ansatz ist auch eine finanzielle Entscheidung: Institute mit verschiedener Risikotoleranz können für dieselbe Position verschiedene Schwellen wählen.
- Das homogene zweidimensionale Poisson-Modell für die IBM-Überschreitungen bei 2,5 Prozent besteht die Modellprüfung nicht und braucht eine Verfeinerung.
- Der eine gemeinsame Faktor der IBM- und S&P-500-Monatsrenditen erklärt nur etwa 82,5 Prozent der verallgemeinerten Varianz. Das Volatilitätsmodell (10.39) erfasst die bedingte Heteroskedastizität vor allem bei höheren Lags nicht ausreichend.
- Die zweistufige Schätzung, die die Volatilität des Faktors zuerst schätzt und danach als gegeben behandelt, ist einfach, aber nicht notwendig effizient.
- Multivariate gaußsche Innovationen können die Kurtosis der Asset-Renditen verfehlen.
- Allein aus den beobachteten yt ist die Wahl zwischen einem ARIMA-Modell und einem linearen Zustandsraummodell nicht entscheidend.
- Für dieselbe Cisco-Intel-Position liegen die drei 5-Prozent-VaR etwa 1.100 Dollar auseinander: das univariate Modell am niedrigsten, das Modell mit konstanter Korrelation am höchsten.
- Die Branche nimmt Theorie als Fakt, im Widerspruch zu einem wissenschaftlichen Vorgehen, das Modelle an der Empirie prüft; das CAPM ist das Beispiel.
- Die meisten CAPM-Annahmen sind offenkundig abwegig. Die Schlüsselannahmen sind Handel in jeder Größe ohne Preiseinfluss und die universelle Nutzung der Markowitz-Optimierung.
- Die Annahmen im Einzelnen: keine Transaktionskosten, beliebige Position ohne Preiseinfluss, keine Steuern und damit Indifferenz zwischen Dividende und Kursgewinn, Risikoaversion, gemeinsamer Zeithorizont, Aktien nur im Mittelwert-Varianz-Raum, Risikosteuerung durch Diversifikation, alle Assets inklusive Humankapital frei handelbar, Leihen und Verleihen zum risikofreien Satz.
- Einige rationale Marktteilnehmer können den Markt nicht zur CAPM-Lösung schieben; strikt wahr sein muss, dass alle die Markowitz-Optimierung benutzen.
- Selbst Markowitz allokiert nicht nach dem Optimierer, sondern 50 zu 50 in Anleihen und Aktien, um künftiges Bedauern zu minimieren.
- Die Verteidigung, das CAPM lasse sich nicht wirklich testen, oder der Verweis auf eine ICAPM mit unbestimmten Faktoren, ist für Praktiker hohl.
- Analysten rechnen Beta routinemäßig in die Kapitalkosten, obwohl die Evidenz Beta als sehr schlechtes Risikomaß ausweist; Fama und French (2004) sagen, die empirische Bilanz sei schlecht genug, die Anwendung zu entwerten.
- Modigliani und Miller nahmen Mitte der 1950er effiziente Märkte an, bevor die Effizienzmarkthypothese formuliert war, und schlossen auf die Irrelevanz von Dividende und Kapitalstruktur.
- Zu viele Risikomodelle schreiben die jüngeren Marktbedingungen fort. In Turbulenz sind historische Volatilität und Korrelation voraussichtlich schlechte Führer.
- Der zentrale Fehler der meisten Risikomodelle ist die Annahme, Risiko sei exogen wie beim Roulette. In überfüllten Trades ist Risiko endogen wie beim Poker, die Handlungen der anderen sind entscheidend.
- Strategisches Denken, also zu antizipieren, was die anderen tun, ist außergewöhnlich schwierig. Das zeigt Keynes' Schönheitswettbewerb, Global Equity Strategy vom 17. Februar 2004.
- Einfache Rechnungen legen eine Unterschätzung des wahren Risikos durch VaR um 20 bis 30 Prozent allein wegen unpassender Korrelationen nahe. Mit der asymmetrischen Korrelation 1970 bis 2004 wird daraus ein Faktor 1,35 oder 35 Prozent, ab 1995 etwa 21 Prozent, bevor eine Verdopplung oder Verdreifachung der Volatilität hinzukommt.
- Weil Finanzmärkte nichtstationäre Varianz und autokorrelierte, voneinander abhängige Renditeverteilungen haben können, vergleicht man sie besser mit robusten oder nichtparametrischen Methoden.
- Stochastische Dominanz zweiter Ordnung liegt vor, wenn eine Ergebnismenge vorhersehbarer und damit weniger riskant ist und mindestens eine ebenso hohe mittlere Rendite hat (Hader und Russell 1969).
- Die Sharpe Ratio beruht auf der Annahme normalverteilter Portfoliorenditen oder einer quadratischen Nutzenfunktion.
- Quadratischer Nutzen impliziert unrealistisch steigende absolute Risikoaversion: Man wird risikoaverser, wenn das Vermögen steigt.
- Eine Lognormalverteilung hat dickere Ränder als eine Normalverteilung und passt besser zu Aktienkursen, die einen dicken linken Rand und negative Schiefe haben.
- DeMiguel, Garlappi und Uppal (2009) finden bei 14 Out-of-Sample-Allokationsmodellen auf sieben Datensätzen keines mit höherer Sharpe Ratio oder höherem Certainty Equivalent als die Gleichgewichtung.
- Data-Snooping-basierte Portfoliokonstrukte beruhen auf nichtstationären und schätzfehleranfälligen Korrelationen und Kovarianzen.
- Asset-Pricing-Modelle verlangen zweifelhafte Schätzungen. Die Marktrisikoprämie im CAPM ist besonders schwer zu berechnen. Eine geforderte Rendite in ein Bewertungsmodell einzusetzen heißt, der Bewertung Spekulation hinzuzufügen. Penman sucht Wege, das Problem zu umgehen, und hält den Risikoabschlag trotzdem für einen wichtigen Teil der Bewertung.
- Die geforderte Rendite des CAPM beruht auf zwei Erwartungen, der erwarteten Sensitivität zum Markt und der erwarteten Marktrisikoprämie. Erwartungen sind schwer zu schätzen. Das ist die Herausforderung der Beta-Technologie.
- Multifaktormodelle erweitern die Aufgabe um die Identifikation der relevanten Risikofaktoren, ihrer erwarteten Prämien und der Faktor-Betas. Penman nennt das, soweit es überhaupt möglich ist, hochgradig spekulativ und bleibt gegenüber der Standard-Beta-Technologie skeptisch.
- Die Arbitrage-Pricing-Theorie lässt die Renditen von mehreren gesamtwirtschaftlichen Einflüssen abhängen, die sich nicht wegdiversifizieren lassen, und schweigt dazu, welche das sind und wie viele Faktoren es gibt.
- Die Bewertung einer Going-Concern-Firma ist von Natur aus schwieriger als die einer endlichen Anlage wie einer Anleihe oder eines einzelnen Projekts. Payoffs sind über einen sehr langen Horizont zu prognostizieren, und das Merkmal, das die Wertschöpfung erfasst, ist weniger offensichtlich.
- Ein praktisches Modell scheitert, wenn es eine Prognose bis unendlich verlangt, wenn das Prognostizierte sich nachträglich nicht in Abschlüssen prüfen lässt, oder wenn es viele Informationen braucht. Je ferner die Prognose, desto unsicherer wird sie. Vage Ziele wie ökonomischer Gewinn oder Wettbewerbsvorteil genügen dem Prüfkriterium nicht.
- Für Oracle gibt ein Risikoanalyst ein CAPM-Eigenkapital-Beta von 1,20 bei 4,0 Prozent risikofreiem Satz an, und die im Text durchgespielten Marktrisikoprämien sind 4,5, 6,0, 7,5 und 9,0 Prozent. Andere Analysten schätzen dasselbe Beta zwischen 0,90 und 1,40.
- Der Anhang des Kapitels gibt einen kurzen Überblick über Asset-Pricing-Modelle und Vorbehalte dagegen, die geforderte Rendite mit diesen Modellen zu messen. Die Techniken heißen Beta-Technologien. Kapitel 19 kommt darauf zurück, wie die Fundamentalanalyse bei der Einschätzung der geforderten Rendite hilft.
- Schätzungen der Marktrisikoprämie reichen von 3 bis 9,2 Prozent. Für Nike, Beta etwa 0,9 und risikofreier Satz 3,5 Prozent, liegt die geforderte Rendite bei 6,2 Prozent bei 3 Prozent Prämie, bei 8,0 Prozent bei 5 Prozent und bei 10,7 Prozent bei 8 Prozent. Penman: bei einer Spanne der Kapitalkosten von 6,2 bis 10,7 Prozent je nach gewählter Zahl kann man der Schätzung nicht trauen.
- Anfang 2011 lag der Umfragedurchschnitt der von Akademikern und Praktikern verwendeten Marktrisikoprämie bei 5,5 Prozent.
- Niemand kennt das wahre Beta. Betas werden mit Fehler gemessen. Kommerzielle Dienste verkaufen Betas und behaupten jeweils bessere als die Konkurrenz. Selbst ein gutes Beta lässt die schwerere Frage der Marktrisikoprämie offen. Penman nennt die Beta-Technologie ein Spiel mit Spiegeln.
- Trotz großen Aufwands, ein empirisch gültiges Asset-Pricing-Modell zu bauen, hat die Finanzforschung keine verlässliche Technologie geliefert. Die Kapitalkosten der meisten Firmen sind unbekannt.
- Zusatzfaktoren, Schocks der Industrieaktivität, Inflation, Zinsstruktur-Spread und Kredit-Spread, sowie Firmengröße und Buch-zu-Markt als Exposure-Merkmale, sind Vermutungen. Chen, Roll und Ross 1986 und Fama und French 1992 werden als Belege genannt, nicht als gesicherte Faktorliste.
- Die Prognose der Payoffs hat Vorrang vor der Messung der Kapitalkosten, weil sie die Unsicherheit über den Wert zuerst senkt. Penman will die Fundamentalanalyse auf die Schätzung der Kapitalkosten anwenden und das Messproblem umgehen. Die Kapitel 7 und 19 skizzieren den Ansatz und sein Verhältnis zur Beta-Technologie.
- Die Discounted-Cashflow-Bewertung lädt zur Spekulation ein. Wer General Electric 1999 oder Starbucks mit negativen Free Cashflows bis zum Horizont bewertet, muss über Cashflows vieler Jahre später spekulieren. Der Continuing Value kann mehr als 100 Prozent der Bewertung tragen. Das Verfahren verträgt beliebige eingesetzte Zahlen.
- Die Annahme einer ewig konstanten Dividende oder eines ewig konstanten Wachstums ist eine kühne Schätzung. Sie trägt nicht bei langer Nullausschüttung, bei nicht haltbar hoher Ausschüttung und bei Ausschüttung über Rückkäufe.
- Cashflows sind objektiv, Accruals hängen an Bilanzregeln, und diese Regeln können schlecht sein. Ob die Abschreibung den aufgegebenen Wert dem gewonnenen Wert gegenüberstellt, hängt von ihrer Messung ab. Firmen können zwischen Abschreibungsmethoden wählen. Dasselbe Messproblem gilt für alle Accruals. Es gibt keine Garantie, dass US-GAAP oder IFRS das Ideal treffen.
- Eine Bewertung, die auf Spekulation über die lange Frist reitet, über die man wenig weiß, ist eine spekulative, unsichere Bewertung. Penman zieht Verfahren vor, die auf das Beobachtbare der Gegenwart und auf die nahe Prognose gewichten. Analyse heißt, Unsicherheit zu verringern.
- Bewertungen sind unsicher, und die Unsicherheit steigt, je weiter der nötige Prognosehorizont reicht; bei sonst gleichen Bedingungen ist der kürzere Horizont vorzuziehen.
- Die Bewertung ist gegen die Bilanzierungsmethode nur unempfindlich, wenn der stationäre Zustand prognostiziert wird; davor liefern die Methoden verschiedene Werte.
- Verschiedene Methoden münden in verschiedene stationäre Fälle, Fall 1, 2 oder 3, und ergeben denselben Wert erst, wenn dieser dauerhafte Unterschied der Rentabilität anerkannt ist.
- Baut die Rechnungslegung Spekulation in die kurzfristigen Maße ein, geht der Anker verloren, weil Bekanntes mit Unbekanntem vermischt wird.
- Die Aktivierung spekulativer Forschung macht den Buchwert spekulativ; unsichere Abschreibungssätze machen zusätzlich das Ergebnis spekulativ.
- Konservative Aufwandserfassung der Forschung schließt diese Spekulation aus und zwingt den Analysten, über einen längeren Horizont selbst zu spekulieren.
- Wahres ökonomisches Ergebnis ist nicht beobachtbar; Maße, die sich Economic Profit oder Economic Value Added nennen, bleiben unvollkommene Rechnungen.
- Fair-Value-Bilanzierung erfasst den Wert künftiger Verkäufe sofort und legt erhebliches Risiko in die Bilanz, wie die Halter von Mortgage-backed Securities zu angeblichen Fair Values in der Finanzkrise erfahren haben.
- Asset-Pricing-Modelle aus Betas und Risikoprämien scheinen nicht auf Fundamentaldaten zu verweisen. Betas und Prämien werden typisch aus vergangenen Aktienrenditen gemessen. Die Modelle bleiben spekulativ.
- Das CAPM unterstellt, dass die Renditen normalverteilt sind, ersatzweise dass die Anleger quadratischen Nutzen haben. Die Standardabweichung untergewichtet dann die Wahrscheinlichkeit extremer Renditen.
- Selbst wenn das CAPM wahr wäre, ist es in der Anwendung ungenau. Ein Beta von 1,3 kann zwischen 1,0 und 1,6 liegen, und ein Fehler von 0,1 erzeugt bei 5 Prozent Marktprämie einen Fehler von 0,5 Prozent in der geforderten Rendite.
- Die Marktprämie ist eine große Schätzung, in Forschung und Lehrbüchern zwischen 3,0 und 9,2 Prozent. Bei einem Beta von 1,3 macht das 8,06 Prozent Unterschied in der geforderten Rendite. Niemand kennt die Marktprämie.
- Multifaktormodelle fügen weitere Prämien und Betas hinzu und verstärken das Schätzproblem.
- Ein Beta aus Marktpreisen verwechselt Fehlbewertung mit Risiko, wenn der Kursrückgang stärker als der Markt aus einer Fehlbewertung stammt und nicht aus höherem Geschäftsrisiko.
- Ein präziser Kapitalkostensatz lässt sich nicht liefern. Risiko lässt sich nicht verlässlich auf eine Zahl wie ein Beta reduzieren.
- Die meisten Tests der Markteffizienz hängen von einem Modell des Zusammenhangs von Risiko und erwarteter Rendite ab; Shleifer nennt das Famas (1970) tiefste Einsicht.
- Ein positiver Cashflow aus einer Strategie auf veralteter Information ist für sich genommen kein Beleg für Ineffizienz, weil der Anleger Risiko tragen kann und der Gewinn nur die faire Kompensation dafür sein kann.
- Das Risiko einer Strategie zu messen ist schwierig und umstritten und verlangt ein Modell der fairen Beziehung von Risiko und Rendite; ein weithin akzeptiertes Modell ist das Capital Asset Pricing Model von Sharpe (1964), aber nicht das einzige.
- Wann immer Forscher eine Gewinnchance aus dem Handel mit veralteter Information fanden, schlugen Kritiker ein Risikomodell vor, überzeugend oder nicht, das diese Gewinne auf eine faire Risikokompensation reduziert.
- Shiller (1981) zeigte, dass Aktienkurse weit volatiler sind, als ein einfaches Modell rechtfertigt, in dem die Preise der erwartete Nettobarwert künftiger Dividenden sind; er rechnete mit konstantem Diskontsatz und bestimmten Annahmen über den Dividendenprozess und wurde mit dem Einwand angegriffen, er habe den Fundamentalwert fehlspezifiziert (Merton 1987b).
- Summers (1986): viele Effizienztests haben geringe Trennschärfe gegen plausible Ineffizienz und können einen Random Walk oft nicht von einem mean-reverting Prozess aus einer anhaltenden Mode unterscheiden.
- Die neueren Befunde wurden mit Data-Snooping, Handelskosten, Stichprobenverzerrung und vor allem unzureichender Risikoadjustierung angegriffen.
- Fama und French (1993, 1996) deuten Größe und Markt-zu-Buchwert als fundamentale Riskanz in einem Drei-Faktoren-Modell, eine radikale Fassung der Kritik, die Überschussrenditen zur Risikokompensation macht; wie diese Größen wichtiger als das Marktrisiko selbst sein sollen, ist nicht ersichtlich, und für die Vermutung eines Distress-Risikos fehlt direkte Evidenz.
- Die Bewertungsmodelle sind quantitativ, die Inputs lassen viel Raum für subjektive Urteile. Der erhaltene Wert ist von der Verzerrung gefärbt, die man in den Prozess mitbringt. In vielen Bewertungen wird der Preis zuerst gesetzt und die Bewertung folgt.
- Der Wert aus jedem Modell hängt von firmenspezifischer und von marktweiter Information ab und ändert sich, wenn neue Information kommt. Bei ständigem Informationsfluss altert eine Bewertung schnell und ist auf die aktuelle Information zu aktualisieren. Die Information kann die Firma, eine ganze Branche oder die Erwartungen für alle Firmen betreffen.
- Ein Gewinnbericht enthält Nachrichten über die jüngste Periode und, wichtiger, über das Geschäftsmodell. Der Wertverfall vieler New-Economy-Aktien von 1999 bis 2001 ging zumindest teils darauf zurück, dass diese Geschäftsmodelle Kunden bringen konnten, aber selbst langfristig keine Gewinne.
- Finanzdienstleister, die Anfang 2008 hoch bewertet waren unter der Annahme, das hohe Wachstum und die hohen Renditen der Vorjahre würden anhalten, waren Anfang 2009 viel weniger wert, nachdem die Bankenkrise 2008 Schwächen und versteckte Risiken offengelegt hatte.
- Konjunktur und Zinsniveau treffen alle Bewertungen einer Volkswirtschaft. Eine Abschwächung kann die Wachstumsraten breit neu einschätzen lassen, die Wirkung auf die Gewinne ist bei zyklischen Firmen am größten. Ein Zinsanstieg trifft alle Anlagen, in unterschiedlichem Maß.
- Keynes, kritisiert wegen eines Positionswechsels: Wenn die Fakten sich ändern, ändere ich meine Meinung. Das ist die Antwort auf den Vorwurf, dass Bewertungen sich über die Zeit ändern.
- Selbst am Ende der sorgfältigsten Bewertung bleibt Unsicherheit, gefärbt von Annahmen über die Zukunft der Firma und der Wirtschaft. Absolute Sicherheit zu verlangen ist unrealistisch, weil Cashflows und Diskontsätze geschätzt werden. Empfehlungen aus Bewertungen brauchen eine vernünftige Fehlermarge.
- Die Präzision schwankt stark. Eine große reife Firma mit langer Finanzhistorie lässt sich gewöhnlich viel genauer bewerten als eine junge Firma in einer Branche im Aufruhr. Liegt diese zusätzlich in einem Schwellenmarkt, mit zusätzlichem Streit über die Zukunft des Marktes, wird die Unsicherheit verstärkt.
- Die Schwierigkeiten hängen davon ab, wo die Firma im Lebenszyklus steht. Reife Firmen sind leichter zu bewerten als Wachstumsfirmen, junge Start-ups schwieriger als Firmen mit etablierten Produkten und Märkten. Das Problem liegt an den Schätzungen für die Zukunft, nicht an den Modellen. Der Ertrag der Bewertung ist bei genau diesen unsicheren Firmen am größten.
- Komplexere Modelle brauchen mehr Inputs und bringen mehr Potenzial für Inputfehler. Werden sie zur Black Box, in die Zahlen hineingehen und aus der Bewertungen herauskommen, wird bei einem Fehlschlag das Modell statt der Analyst beschuldigt.
- Drei Gegenmittel: Parsimonie, also nicht mehr Inputs, als zur Bewertung unbedingt nötig sind; die Abwägung zwischen dem zusätzlichen Nutzen von mehr Detail und den Schätzkosten und Schätzfehlern; und die Einsicht, dass Modelle keine Firmen bewerten, sondern der Analyst. Oft ist das Problem zu viel Information, nicht zu wenig, und das Trennende ist fast so wichtig wie das Modell.
- Cashflows an das Eigenkapital mit den Kapitalkosten zu diskontieren hebt den Eigenkapitalwert im Beispiel von 1.073 auf 1.248 Dollar. Cashflows an die Firma mit den Eigenkapitalkosten senken den Firmenwert um 260 Dollar auf 1.613 Dollar.
- Für Firmen, deren Scheitern erwartet wird, funktioniert der Discounted Cashflow schlecht, weil er eine Fortführung mit positiven Cashflows bewertet. Historische Daten einer Firma in der Umstrukturierung können ein irreführendes Bild des Werts geben.
- Bei privaten Firmen scheitert die Risikomessung oft daran, dass die Risiko-Rendite-Modelle historische Preise des Assets und Anlegerprofile verlangen, die auf private Geschäfte nicht passen.
- Selbst die beste Bewertung bleibt eine Schätzung mit erheblicher Wahrscheinlichkeit, dass die Einschätzung falsch ist.
- Ein Risiko-Rendite-Modell setzt Schranken, die Umfragen nicht haben: im CAPM und im Arbitrage-Pricing-Modell liegt die erwartete Rendite eines riskanten Vermögenswerts über der eines risikolosen.
- Im CAPM hängt die erwartete Rendite am Beta, das an der Zyklik des Geschäfts und am finanziellen Hebel hängt, sodass ein Analyst das Beta anpassen kann, wenn sich der Hebel über die Zeit ändert; der Umfrageansatz hat keinen solchen Mechanismus.
- Ist der letzte Investor zum Analysezeitpunkt unbekannt, wie bei Immobilien, die verbrieft werden sollen, liefert ein Risiko-Rendite-Modell den Diskontsatz für einen hypothetischen marginalen Anleger.
- Der Text benutzt Black-Scholes für Realoptionen, weil das Modell kompakter ist und nach seiner Einschätzung in den meisten Fällen eine Untergrenze des Werts liefert. Zum Vergleich werden die Binomialwerte genannt.
- Der Optionsansatz soll kleine Firmen mit ein oder zwei Patenten und wenig vorhandenen Assets bewerten. Für etablierte Firmen mit erheblichen Assets und Dutzenden Patenten ist der Discounted Cashflow pragmatischer.
- Die Inputs eines Discounted Cashflow lassen sich so schätzen, dass das Management das gewünschte Vergütungsergebnis erhält. Auch bei effizienten Märkten sind Aktienkurse noisy und schwanken um den wahren Wert. Märkte irren. Ein steigender Kurs kann Vergütung auslösen, während Wert vernichtet wird.
- EVA und Discounted Cashflow stimmen nur, wenn Gewinn, Wachstum als Reinvestition mal Rendite, Fortschreibung des Kapitals und Endwertannahmen konsistent sind. Ein exogenes Wachstum, das die Beziehung aus Reinvestitionsquote und Kapitalrendite bricht, erzeugt verschiedene Werte.
- Drei Spiele heben das gemessene EVA und können den Firmenwert senken: das eingesetzte Kapital kosmetisch kürzen, künftiges Wachstum gegen heutiges EVA tauschen, und in riskantere Projekte schichten, wenn die gemessenen Kapitalkosten das höhere Risiko nicht oder verspätet abbilden.
- Historische Betas hinken Risikoänderungen hinterher. Bei einem Schätzfenster von fünf Jahren kann die Verzögerung drei Jahre betragen, die volle Wirkung erscheint erst fünf Jahre nach der Änderung.
- Bei Technologie-Firmen wiegen die Messprobleme des eingesetzten Kapitals im EVA schwerer als im Discounted Cashflow. Stammten 80 bis 90 Prozent des Werts aus künftigem Wachstum, ist der Wachstumstausch vergrößert. Der ständige Wandel macht den Risikotausch wahrscheinlicher, bei dem der höhere Diskontsatz den höheren EVA-Betrag mehr als aufhebt.
- Der CFROI unterstellt konstante reale Cashflows und rekonstruiert das Projekt auch aus bereits angefallenen Cashflows. Die interne Rendite betrachtet nur künftige Cashflows. Drei Jahre nach Start kann der CFROI bei 11,71 Prozent bleiben, während die interne Rendite auf einen Marktwert von 2,5 Milliarden nur 6,80 Prozent beträgt. Den CFROI über den Kapitalkosten dann als Zeichen guter Nutzung zu lesen, ist falsch.
- Discounted Cashflow und relative Bewertung kapseln das Risiko in einer Zahl und verlangen oft unrealistische Annahmen über die Natur des Risikos. Szenarioanalyse, Entscheidungsbäume für sequenzielles Risiko und Monte-Carlo-Simulationen beurteilen das Risiko über einzelne Ausgänge und über das Spektrum.
- Die Einfachheit von EVA und CFROI kostet unsichtbare Annahmen. Nutzer unterstellen oft, dass der Anstieg des Maßes nicht zulasten des Wachstums oder durch mehr Risiko entsteht. Eine Erhöhung des CFROI oder des EVA zeigt für sich nicht, dass der Firmenwert gestiegen ist.
- Simulationen ergeben keine besseren Erwartungswerte als das konventionelle Modell, das jeden Input mit seinem Erwartungswert einsetzt. Der simulative Erwartungswert liegt nahe an diesem Wert.
- Ein vollständigeres Bild der Unsicherheit führt nicht von selbst zu besseren Entscheidungen. Der Nutzen kann durch Missbrauch des Risikomaßes mehr als aufgezehrt werden. Häufig wird Risiko doppelt gezählt oder die falsche Art von Risiko verwendet.
- Es gibt kein bestes Bewertungsmodell. Ein Asset in ein vorgegebenes Modell zu zwängen, verschwendet Zeit und Ressourcen.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Bei einem großen bevorstehenden Ereignis ist zu entscheiden, ob dem Backtest getraut, der Hebel gesenkt oder das Modell vorübergehend abgeschaltet wird.
- Kelly über das Gesamtportfolio ist nur optimal, wenn erwartete Renditen und Volatilitäten unverändert bleiben; nach schwerem Drawdown ist das zweifelhaft.
- Der Autor senkt den Hebel vor einer kommenden Krise nicht, wenn das Modell frühere Stressperioden im Backtest überstanden hat; besser ist von vornherein ein konservativerer Hebel.
- Unknown Unknowns schaden, nicht die Known Unknowns, und die Modelle lassen sich nicht abschalten, bevor Erstere eintreten.
- Praktischer findet er Kelly je Strategie, damit eine underperformende Strategie schnell ausläuft, auch wenn die Mathematik die Allokation über das Gesamtportfolio als optimal ausweist.
- Die Optimalität der gemeinsamen Kelly-Allokation setzt unveränderte erwartete Renditen und Volatilitäten voraus; ein schwerer Drawdown stellt das infrage.

## Regeln und Kriterien

- Sieht eine Aktie offensichtlich unter- oder überbewertet aus, ist das wahrscheinlich nicht wahr. Weicht der Wert aus der Analyse deutlich vom Marktpreis ab, beginnt man mit der Vermutung, der Markt habe recht, und muss sich vom Gegenteil überzeugen.
- Manager, die ein schwaches Projekt oder einen Übernahmeaufschlag mit Realoptionen begründen, sollen diese Optionen bewerten und zeigen, dass der ökonomische Nutzen die Kosten übersteigt.
- Nicht jede Investition enthält Optionen, und nicht jede Option hat bedeutenden Wert. Drei Tests: Ist die erste Investition Voraussetzung der späteren, hat die Firma ein exklusives Recht oder wesentliche Vorteile, und sind die Vorteile nachhaltig? Nur bei Ja auf alle drei kann die Expansionsoption wertvoll sein.

## Risiken und Grenzen

- Das Pearson-System erfasst nicht alle höheren Momente; die empirische Verteilung kann weitere oder, wie bei Pareto-Levy, unendliche höhere Momente haben.
- Alle höheren Momente zu schätzen lädt wegen knapper Daten zu Data-Snooping ein.
- Der an einer historischen Realisierung optimierte Hebel ist für eine künftige Realisierung im Allgemeinen nicht optimal.
- Simulierte Renditen verfehlen serielle Korrelationen, die fortbestehen und den Drawdown verändern können.
- Der simulierte Maximal-Drawdown kann so selten sein, dass er in einer Million Jahren kaum einmal eintritt.
- Subjektives Urteil bleibt nötig, weil die statistischen Eigenschaften finanzieller Zeitreihen nicht stationär sind; stationär heißt hier, dass die Verteilung der Preise über die Zeit unverändert bleibt, abweichend vom Zeitreihenbegriff in Kapitel 2.
- Wissenschaft kann eigentlich nur mit stationären Statistiken umgehen.
- Unknown Unknowns lassen sich nicht dadurch vermeiden, dass die Modelle vorher abgeschaltet werden.
- Urteil bleibt nötig, macht quantitative Regeln aber nicht nutzlos; Kahneman zufolge sind Experten Algorithmen überall dort unterlegen, wo erhebliche Unsicherheit besteht, und der Finanzmarkt ist hoffentlich keine Ausnahme.
- Die Wissenschaft hat ein berechtigtes Interesse, den Bestand des Wissens vor Verfälschungen und abwegigen Überzeugungen zu schützen. Die Beweislast für neues Wissen liegt bei dem, der es behauptet, analog zur Unschuldsvermutung, bei der der Staat die Schuld über jeden vernünftigen Zweifel hinaus beweisen muss.
- Wird der Extremalindex einer stationären Renditereihe übersehen, besteht die Gefahr, den VaR zu unterschätzen.
- Das homogene Poisson-Modell aus Beispiel 7.8 scheint den VaR der IBM-Long-Position zu unterschätzen, verglichen mit dem inhomogenen Modell, dessen Parameter sich mit den Marktbedingungen ändern.
- Der Blockschätzer des Extremalindex kann empfindlich auf die Wahl der Schwelle und der Blockgröße k reagieren.
- Die Kleinste-Quadrate-Schätzung makroökonomischer Faktormodelle erzwingt nicht, dass die spezifischen Faktoren unkorreliert sind, und ist deshalb im Allgemeinen nicht effizient. Ob die Nebendiagonalen der residualen Kovarianz nahe null liegen, prüft die Angemessenheit.
- Im Marktmodell der 13 Aktien bleiben residuale Kreuzkorrelationen von 0,45 zwischen Caterpillar und Alcoa und von 0,48 zwischen General Motors und Ford. Die Annahme unkorrelierter spezifischer Faktoren trifft nicht zu.
- Das Zwei-Faktor-Modell mit Überraschungen von CPI-Wachstum und Beschäftigung ab 16 Jahren hat durchgängig niedrige R² und eine Korrelationsmatrix nahe der Einheitsmatrix. Die beiden makroökonomischen Variablen erklären die Überschussrenditen der 13 Aktien nur schwach, und die Residuenkorrelation bleibt nahe an der Korrelation der ursprünglichen Überschussrenditen.
- Im BARRA-Branchenmodell überzeichnet die modellbasierte Korrelation den Stichprobenzusammenhang innerhalb der Branche: Caterpillar gegen Procter & Gamble hat in der Stichprobe 0,1 und im Modell 0,6.
- Die Zahl der Faktoren ist in fundamentalen Modellen missverständlich, weil sich mehrere Fundamentals zu einem neuen Merkmal verbinden lassen und das lineare Modell dann als Einfaktormodell erscheinen kann. In statistischen Faktormodellen ist die Faktorzahl klarer bestimmt.
- Die Gewichte des globalen Minimum-Varianz-Portfolios aus der faktormodellimplizierten Kovarianz und aus der Stichprobenkovarianz weichen beim Chicago Tribune deutlich ab, 0,1400 gegen 0,0168.
- Interne VaR-Modelle nach dem Basle-Abkommen nutzen 10 Handelstage oder zwei Kalenderwochen, 99 Prozent Konfidenz und mindestens ein Jahr Historie mit Aktualisierung mindestens einmal je Quartal. Das Fortschreiben dieser Historie erzeugt positives Feedback.
- Beta als Maß relativer Preisvolatilität ist empirisch zweifelhaft und funktioniert nach Montier nicht. Sorgen Anleger sich um negative Renditen, ist auch die Standardabweichung als Risikomaß falsch; zu verwenden ist Abwärtsrisiko.
- Die Lehren wirksamen Risikomanagements scheinen nicht gelernt. Dynamisches Hedging und VaR verstärken Markttrends, statt sie zu bremsen.
- Ohne CAPM misst die beta-adjustierte Rendite nichts und kann das Performancebild erheblich verzerren.
- Die Annahmen der Mean-Variance-Optimization passen schlecht zur Wirklichkeit: die Ergebnisse sind instabil bei schlecht konditionierter Kovarianzmatrix aus sehr ähnlichen Assets und maximieren die Schätzfehler der Inputs, sodass kleine Inputunterschiede große Outputunterschiede und Error-Maximizing-Portfolios erzeugen.
- DeMiguel, Garlappi und Uppal zeigten 2009, dass Gewinne optimaler Diversifikation durch Schätzfehler mehr als aufgezehrt werden; MVO erzeugt extreme, stark schwankende Gewichte und performt out of sample schlecht.
- Harvey, Liu und Zhu schlossen 2014 nach Signifikanzdeflation für Data-Mining-Bias, viele Faktoren seien wahrscheinlich falsche Entdeckungen und die meisten behaupteten Forschungsbefunde der Finanzökonomik wahrscheinlich falsch.
- Data-Snooping-Verzerrungen entstehen, wenn man sich auf anomale Daten konzentriert.
- Mandelbrot zeigte, dass Preise keiner Normalverteilung folgen, sondern einer mit instabiler Varianz und dickeren Rändern, Cauchy beziehungsweise stable Paretian, Pareto-Levy oder Levy-Mandelbrot, sodass katastrophale Einbrüche häufiger sind; die unbeschränkte, nicht endliche Varianz war schwer handhabbar.
- Die zweite Hauptannahme, Preise seien unabhängig, scheitert, weil die Volatilität auch ohne Autokorrelation der Preise über die Zeit korreliert und große Ausschläge clustern; CAPM unterschätzt deshalb Marktrisiko und nötiges Kapital.
- Fama und French nannten CAPM 2004 empirically vacuous und hielten die meisten Anwendungen wegen des empirischen Scheiterns für ungültig.
- Fischer Black sagte, eine Theorie werde akzeptiert, nicht weil konventionelle Tests sie bestätigen, sondern weil Forscher einander überzeugen, sie sei richtig und relevant.
- Die übliche Risk-Parity-Konstruktion gewichtet jede Position mit dem Kehrwert ihrer Volatilität. Dafür müssen Lookback und Frequenz der Volatilitätsmessung gewählt werden, und diese Wahl führt Data-Snooping-Bias ein.
- Volatilität und Korrelation sind instabil und nichtstationär. Ihre Verwendung erzeugt zusätzliches Schätzrisiko und mögliche Instabilität des Portfolios.
- Die einfachere Konstruktion verzichtet auf diese Schätzung: MSCI US, lange Treasuries, REITs, Credit Bonds und Gold werden je Assetklasse gleich gewichtet. Anleihen sind zweimal vertreten und stellen 40 Prozent, Gold wegen der höchsten Volatilität 20 Prozent, die Aktienexposure liegt dazwischen.
- Dieser Aufbau balanciert Festzins, Aktien und reale Assets nichtparametrisch und ohne das zusätzliche Schätzrisiko. Absolutes Momentum senkt und egalisiert die Risikoexposition danach über alle Klassen.
- Enthält die Bewertung viel Wachstum, ist eine höhere geforderte Rendite zu verlangen, weil Wachstum riskant ist; das schützt davor, für Wachstum zu viel zu zahlen.
- Bei neutraler Bilanzierung der wertneutralen Wachstumsfirma ist der stationäre Zustand ein Jahr voraus, bei konservativer Bilanzierung zwei Jahre; bei der Pharmaforschung liegt er erst um Jahr 26, und GAAP-Aufwandserfassung deckt die Rentabilität am langsamsten auf.
- Rendite-Reihen aus geglätteten Gutachten können die wahre Marktvolatilität unterzeichnen, und sie sind nur jährlich oder vierteljährlich verfügbar.
- Ein Aktienindex als Marktportfolio unterschätzt das Risiko von Immobilien, weil Immobilien und andere Anlagen außerhalb des Index einen erheblichen Marktwert haben.
- REIT-Indizes können den direkten Immobilienmarkt verfehlen, weil die gehaltenen Objekte nicht repräsentativ sein müssen und die Verbriefung die Renditen von direkten Immobilien und REITs auseinanderlaufen lässt.
- NCREIF misst Renditen mit Gutachtenwerten, weil Transaktionen einzelner Objekte selten sind; die hohe positive serielle Korrelation vieler Immobilienreihen, besonders der gutachtenbasierten, wird auf diese Glättung zurückgeführt.
- Umfragen liefern für dieselbe Objektklasse verschiedene gewünschte Renditen und beantworten nicht, wer der marginale Anleger ist; Anleger am oberen Ende werden aus dem Markt gepreist, Anleger am unteren Ende finden viele unterbewertete Objekte.
- Der Umfrageansatz wird fragwürdig, wenn die Befragten nur durchleiten, ihre Immobilien verbriefen und weiterverkaufen; dann bestimmen die gewünschten Renditen des letzten Käufers den Wert, nicht die des Zwischeninvestors.
- Der Umfrageansatz arbeitet leidlich, solange wenige und ziemlich homogene Investoren im Markt sind, und wird schwächer, wenn neue institutionelle Investoren eintreten und die Anlegerschaft heterogener wird.
- Das Underlying der Warteoption, das Projekt, wird nicht gehandelt. Wert und Varianz sind schwer zu schätzen. Der Wert kommt aus erwarteten Cashflows und dem Diskontsatz, mit Fehler. Die Varianz des Projektwerts über die Zeit ist noch schwerer zu schätzen.
- Der Preispfad muss nicht dem der Optionsmodelle entsprechen. Dass der Wert einem Diffusionsprozess folgt und die Varianz unverändert bleibt, ist bei Projekten schwer zu rechtfertigen. Ein plötzlicher technologischer Wandel kann den Projektwert stark heben oder senken.
- Anders als bei einem Patent sind Exklusivität und Frist oft unklar. Die erwartete Optionsfrist ist nur eine Schätzung. Wettbewerber können früher eintreten, oder die Barrieren halten länger als erwartet.
- Unsicherheit über die erwartete Optionsfrist kann die Varianz des Barwerts erhöhen und darüber den erwarteten Wert der Rechte steigern.
- Black-Scholes setzt restriktivere Annahmen zu Preisprozess und vorzeitiger Ausübung. Realoptionen werden, wenn sie im Geld sind, eher früh ausgeübt. Black-Scholes lässt sich dafür anpassen, das Binomialmodell ist flexibler.
- Black-Scholes unterstellt stetige und lognormal verteilte Preise. Wenn der Barwert der Cashflows als Preis gilt, sind Nichtnormalität und Stetigkeit schwer haltbar. Das Binomialmodell lässt eine breitere Klasse von Preisprozessen zu.
- Das größte Problem des Binomialmodells ist, dass der Preis an jedem Knoten geschätzt werden muss. Das wird mit mehr Perioden immer schwerer. Die Sprunggrößen lassen sich aus der Black-Scholes-Varianz ableiten.
- Die größte Grenze des patentweisen Optionsansatzes ist der Informationsbedarf. Nötig ist firmeneigene Information, die meist nur dem Management vorliegt. Die erwartete Varianz kennt oft auch das Management nicht und muss je Patent geschätzt werden.
- Expansionsoptionen haben meist keinen festen Zeithorizont. Sie sind offen oder haben allenfalls willkürliche Laufzeiten. Selbst wenn eine Frist schätzbar ist, können Größe und potenzieller Markt unbekannt sein.
- Bei Ambev wurden fünf Jahre angesetzt, obwohl dieser Rahmen bei der ersten Investition nicht festliegen muss. Kosten und Barwert der Expansion wurden als bekannt unterstellt. Vor dem ersten Geschäft hat die Firma oft keine guten Schätzungen, weil sie den zugrunde liegenden Markt kaum kennt.
- Gegen die Pflicht, Realoptionen zu beziffern, wird eingewandt, die Inputs seien schwer zu beschaffen und verrauscht und ließen sich leicht so drehen, dass jedes gewünschte Ergebnis herauskommt. Beides hat eine Grundlage. Eine Schätzung ist trotzdem besser als keine, und das Schätzen ist der erste Schritt, die Werttreiber zu verstehen.
- Die Gefahr ist, dass das Expansionsargument schlechte Investitionen rechtfertigt. Übernehmer begründen hohe Aufschläge seit langem mit Synergien und Strategie.
- Sind die Verteilungen, die in eine Simulation eingehen, zufällig, ist das Ergebnis bedeutungslos, auch wenn es auf dem Papier eindrucksvoll wirkt.
- Die für Optionsmodelle gebrauchte Standardabweichung oder Varianz ist eine Varianz des Werts über die Zeit, nicht zu einem Zeitpunkt. Ein Markttest liefert die Verteilung des heutigen Marktpotenzials und spiegelt Schätzunsicherheit. Der Markt selbst entwickelt sich, und diese künftige Varianz bestimmt den Optionswert. Der Markt kann heute fast sicher sein und in einem oder drei Jahren unsicher.
- Zu schätzen ist die Standardabweichung des Projektwerts, also der Summe der Barwerte der Cashflows, nicht die Standardabweichung des Jahresgewinns oder der Jahres-Cashflows.
- Eine Compound-Option ist eine Option auf eine Option, etwa ein Call auf eine kleine Firma, deren einziges Asset ein Patent und damit selbst eine Option ist. Bei sequenziellen Optionen hängt jede Stufe davon ab, ob die vorigen ausgeübt werden. Als einfache Optionen bewertet, ist der Wert nur eine Näherung. Black-Scholes und das Binomialmodell lassen sich anpassen. Diese angepassten Modelle behandelt das Buch nicht.
- Szenarien müssen realistisch sein und das Spektrum der Möglichkeiten abdecken, und unter jedem Szenario sind die Cashflows zu schätzen. Schlechte Szenarien erzeugen schlechte Werte.
- Die Szenarioanalyse passt zu diskreten Ausgängen. Kann das Ergebnis sehr viele Werte annehmen oder ist das Risiko stetig, werden Szenarien schwer zu setzen.
- Eine Anlage abzulehnen, die im Erwartungswert unterbewertet ist, weil sie in einem Szenario deutlich überbewertet wirkt, zählt Risiko doppelt. Der Erwartungswert ist bereits risikoadjustiert.
- Der Erwartungswert eines Entscheidungsbaums hängt daran, dass man an den Entscheidungsknoten diszipliniert bleibt. Lautet die optimale Entscheidung auf Aufgeben nach gescheitertem Testmarkt und wird trotzdem voll eingeführt, fällt der gerechnete Erwartungswert auseinander.
- Historische Erfolgshäufigkeiten und Kosten der Zulassungsphasen stützen die Schätzungen im Medikamentenbaum. Zwischen Phase-1-Wirkstoffen gibt es große Unterschiede, manche sind deutlich unsicherer, und daraus entstehen Fehler im Baum.
- Umsatzwachstum kann nicht wirklich normalverteilt sein, weil der niedrigste Wert minus 100 Prozent ist. Man nimmt eine Verteilung, die nahe genug an der wahren liegt, dass die Fehler den Schluss nicht zerstören.
- Die Parameter der gewählten Verteilung sind weiterhin zu schätzen. Strukturverschiebungen können historische Daten unbrauchbar machen, und Firmen der Vergleichsgruppe sind nicht immer wirklich vergleichbar.
- Auch zufällige Inputs erzeugen gut aussehenden Simulationsoutput. Entscheider können dadurch ein bedeutungsloses Bild des Risikos erhalten. Wer Normalverteilung und Gleichverteilung nicht unterscheiden kann, soll keine Simulationen rechnen.
- Reale Daten erfüllen die strengen Anforderungen statistischer Verteilungen selten. Eine Verteilung, die der wahren Verteilung eines Inputs kaum ähnelt, führt in die Irre.
- Verteilungen sind nicht stationär. Verschiebungen der Marktstruktur ändern die Form oder die Parameter. Mittelwert und Varianz aus der Historie einer normalverteilten Größe müssen für die nächste Periode nicht gelten. Gebraucht würden vorausschauende Verteilungen, die sich selten bestimmen lassen.
- Wer bei Firmen mit langfristigen operativen, strategischen oder finanziellen Problemen den laufenden Gewinn durch einen normalisierten Gewinn ersetzt, überbewertet sie.
- Eine Anlage mit risikoadjustiertem Diskontsatz zu bewerten und sie danach abzulehnen, weil die Standardabweichung der simulierten Werte höher ist, bestraft das Risiko zweimal. Im Beispiel haben Asset A und Asset B denselben Erwartungswert von 100. A wird mit 12 Prozent abgezinst bei 15 Prozent Standardabweichung, B mit 15 Prozent bei 21 Prozent Standardabweichung.

## Beispiele

- In Beispiel 6.8 steigt der europäische Call bei hinzugefügten Sprüngen und sonst festen Parametern von 3,49 auf 3,92 Dollar, und der zugehörige Put liegt bei 3,31 Dollar, ebenfalls höher als ohne Sprünge; in der Anwendung führt der Sprungprozess oft zu einer anderen Schätzung der Volatilität σ.
- Für die negativen täglichen IBM-Logrenditen steigt das 1-Prozent-VaR bei n gleich 63 und θ-Dach gleich 0,823 auf 3,2714, gegenüber 3,0497 in Beispiel 7.6 ohne Extremalindex.
- Ein früher derivativer Hedgefonds des Autors scheiterte aus denselben Gründen wie später LTCM, Überhebelung gekoppelt mit höchst ungewöhnlichen Ereignissen, ohne die Limits of Arbitrage zu erreichen oder einen Eingriff der Federal Reserve zu brauchen.
- Ein Portfolio aus 1.000 Assets würde unter MVO 550.000 Kovarianzen verlangen.

## Unterschiedliche Quellenpositionen

- Robert Haugen schrieb 2010, man könne mit radikal neuen Theorien vorankommen für das, was die Daten zeigen, oder die Daten so lange biegen, bis sie den Vorurteilen entsprechen.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 206–225 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-015-p206-p225|S. 206–225]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 210–229 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-012-p210-p229|S. 210–229]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-021-p381-p400|S. 381–400]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-022-p400-p419|S. 400–419]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-031-p571-p590|S. 571–590]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 438–457 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-024-p438-p457|S. 438–457]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 20–39 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-002-p020-p039|S. 20–39]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-007-p115-p134|S. 115–134]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 134–153 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-008-p134-p153|S. 134–153]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 590–609 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-032-p590-p609|S. 590–609]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 1–20 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-001-p001-p020|S. 1–20]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 20–39 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-002-p020-p039|S. 20–39]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 761–780 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-041-p761-p780|S. 761–780]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 799–818 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-043-p799-p818|S. 799–818]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 818–837 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-044-p818-p837|S. 818–837]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 894–913 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-048-p894-p913|S. 894–913]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 913–932 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-049-p913-p932|S. 913–932]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 932–951 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-050-p932-p951|S. 932–951]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 58–77 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-004-p058-p077|S. 58–77]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 77–96 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-005-p077-p096|S. 77–96]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-007-p115-p134|S. 115–134]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
