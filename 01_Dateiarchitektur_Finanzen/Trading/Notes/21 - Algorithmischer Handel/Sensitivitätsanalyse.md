---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Sensitivitätsanalyse


## Kurzdefinition

- Die Sensitivitätsanalyse zeigt, wie groß die Änderung des Werts einer einzelnen unabhängigen Variable sein muss, um das prognostizierte Ergebnis erheblich zu verändern.

## Kernaussagen

- Fünf Faktoren bestimmen, wie zufällig ein Data-Mining-Vorhaben ist und damit die Größe des Data-Mining-Bias.
- Der erste Faktor ist die Zahl der auf dem Weg zur besten Regel gebacktesteten Regeln: Je mehr Regeln geprüft werden, desto größer ist der Bias.
- Der zweite ist die Zahl der Beobachtungen, aus denen die Leistungskennzahl berechnet wird: Je mehr Beobachtungen, desto kleiner der Bias.
- Der dritte ist die Korrelation der Renditehistorien der geprüften Regeln: Je weniger sie korrelieren, desto größer der Bias.
- Der vierte ist das Vorliegen sehr großer positiver Renditen in der Leistungshistorie einer Regel, zum Beispiel einer sehr großen positiven Tagesrendite: Sind sie vorhanden, tendiert der Bias dazu, größer zu sein.
- Dieser Ausreißer-Effekt wird kleiner, wenn die positiven Ausreißer im Verhältnis zur Zahl der Beobachtungen der Kennzahl wenige sind; mehr Beobachtungen verdünnen ihn.
- Der fünfte ist die Variation der wahren erwarteten Rendite unter den gebacktesteten Regeln: Je geringer diese Variation, desto größer der Bias.
- Haben die geprüften Regeln ähnliche Grade an Vorhersagekraft, ist der Data-Mining-Bias größer.
- Werden die fünf Faktoren berücksichtigt, lassen sich statistische Signifikanz oder ein Konfidenzintervall für eine durch Data Mining entdeckte Regel berechnen.
- Die Differenz zwischen niedrigem und hohem Kurs-Gewinn-Dezil am MSCI World 1980 bis 2005 steigt monoton mit dem Mittelungsfenster der Gewinne: 11, 15, 18, 22 und 25 Prozentpunkte p.a. bei einem, drei, fünf, sieben und zehn Jahren.
- Die relative Outperformance der billigen Seite steigt von 5,5 % beim einjährigen Trailing auf 10 % bei drei Jahren und 13 % bei zehn Jahren, während die teure Seite von −5,5 % auf −12 % fällt.
- Die Rendite der teuren Seite fällt über diese Fenster von 9 % auf −4 % p.a., die der billigen Seite liegt bei 20, 23, 23, 22 und 21 % p.a. Der Zusatz kommt also von beiden Seiten der Sortierung.
- Der beste Lookback über die meisten Märkte liegt allgemein bei 6 bis 12 Monaten.
- Der größte Teil der akademischen Literatur zu relativem und absolutem Momentum stimmt überein, dass ein Lookback von 12 Monaten die beste Performance liefert.
- Auch andere Lookbacks im wirksamen Bereich von 6 bis 12 Monaten liefern brauchbare Ergebnisse.
- Ein Lookback am langen Ende dieses Bereichs minimiert Portfolioumschlag und Transaktionskosten.
- Tabelle 8.5 variiert den GEM-Lookback von 3 bis 12 Monaten, und jede Variante ist dem ACWI bei Sharpe Ratio und maximalem Drawdown überlegen.
- Auch kommerzielle Momentum-Anwendungen nutzen häufig einen Lookback von 12 Monaten.
- Die Kennzahlen sind das Werkzeug der Analyse. Der Analyst stellt Was-wäre-wenn-Fragen. Eine vollständige Sensitivität verfolgt die Wirkungen durch alle Bestimmungsgründe der RNOA, also Umsatz, Margen und Asset Turnovers.
- Die Maße sind so verschachtelt, dass jede Änderung eines Margentreibers auf der untersten Ebene direkt bis zur Eigenkapitalrendite durchschlägt, wenn das Rechenschema der Abbildung folgt.
- Die Sensitivität zeigt, wie RNOA und ROCE sich ändern, wenn einzelne Treiber sich ändern, und damit die Ergebnisse unter verschiedenen Szenarien. Die Risikoanalyse besteht darin, diese Ergebnisse zu verstehen. Dieselbe Übung simuliert das Management: wie sich die Firma anders führen ließe und was dann mit Rentabilität und Treibern geschähe.
- Steht die Proforma in einem Tabellenblatt, ändert der Analyst die Treiber und sieht, wie sich der Wert verschiebt. Das ist sein Werkzeug der Sensitivitätsanalyse und zugleich ein Werkzeug der Risikoanalyse, ausgeführt in Kapitel 19.
- Die Sensitivität beantwortet, wie eine andere Umsatzwachstumsrate, eine andere Marge oder ein anderer Asset Turnover die Proforma und den Wert ändern.
- Die Szenarioanalyse ist das Gegenstück des Bewertungsrasters aus der einfachen Prognose, jetzt auf der vollen Proforma. Jede Proforma unter einer anderen Bedingung ist ein Szenario.
- Gefragt wird zum Beispiel, wie Wert und Proforma aussehen, wenn das Umsatzwachstum 4 statt 5 Prozent beträgt oder die Gewinnmarge auf 6 Prozent fällt.
- Im Tabellenblatt genügt das Ändern der Eingaben. Die Spanne der Ausgänge zeigt Aufwärts- und Abwärtspotenzial und ist ein Werkzeug für das fundamentale Risiko in Kapitel 19.
- Die Sensitivitätsanalyse der einfachen Prognose gibt ein erstes Gefühl für den Preis. Die Proforma erweitert sie um Szenarien, die neben den Abschlusszahlen auch die übrigen Informationen aufnehmen.
- Nach konservativer Cashflow-Prognose und Wahl des Diskontsatzes ist eine Sensitivitätsanalyse nötig: die Wirkung verschiedener Cashflow-Prognosen und verschiedener Diskontsätze auf den Barwert.
- Ändern schon bescheidene Annahmen den Nettobarwert erheblich, ist Vorsicht bei dieser Bewertungsmethode geboten.
- Je nach Zeitpunkt und Größe der Cashflows können schon bescheidene Unterschiede im Diskontsatz den Barwert erheblich verändern.
- Bei schnell wachsenden Unternehmen können schon kleine Unterschiede in der geschätzten jährlichen Wachstumsrate die Bewertung gewaltig treffen.
- Private-Market-Käufer prüfen die Wirkung abweichender Annahmen auf die Bewertung, nachdem sie den Free Cashflow projiziert und diskontiert haben.
- Die den exogenen Variablen in einem System von Prognosegleichungen zugewiesenen Werte sind selten mit Sicherheit bekannt. Der Analyst kann zuerst wahrscheinliche Werte einsetzen und die Ergebnisse dann prüfen, während weniger wahrscheinliche Werte verwendet werden.
- Das Prognoseergebnis einer abhängigen Variable ist nicht genauer als der für die unabhängigen Variablen angenommene Input.
- Die unabhängigen Variablen jeder Regressionsgleichung können Sensitivitätstests unterzogen werden. Die Analyse ist in mehreren Zusammenhängen einsetzbar.
- Wird der Aktienkurs direkt prognostiziert, ohne die in diesem Buch empfohlene umfangreiche Fundamentalanalyse, kann die Sensitivitätsanalyse eine nötige Ergänzung werden.
- Die Sensitivität der Risikomaße gegenüber der Schwellenwahl wird bei den AT&T-Wochenverlusten untersucht, indem ξ, der 99-Prozent-Value-at-Risk und der Expected Shortfall über Schwellen mit 20 bis 150 Überschreitungen verglichen werden.
- In diesem Vergleich bleibt ξ ungefähr bei 0,2, der 99-Prozent-Value-at-Risk ungefähr bei 12 %, und der Expected Shortfall variiert mäßig im Gleichlauf mit ξ. Verschiedene Schwellen führen nicht zu drastisch verschiedenen Schlüssen.
- Weil ξ das Gewicht des Randes und das Verhältnis von Quantil und Expected Shortfall bestimmt, wird seine Sensitivität gegenüber der Schwelle zuerst betrachtet. Das 95-Prozent-Intervall aus dem Standardfehler wird mit mehr Überschreitungen enger.
- Hill-Plots über alle möglichen Anzahlen oberer Ordnungsstatistiken können irreführen. Praktische Erfahrung spricht für relativ kleine k, etwa 10 bis 50 Ordnungsstatistiken bei einem Stichprobenumfang von 1000.
- Bei den dänischen Feuerschäden liegen die Hill-Schätzungen von α zwischen 1,5 und 2, also die von ξ zwischen 0,5 und 0,67. Die Schätzung aus der verallgemeinerten Pareto-Verteilung an derselben Reihe war ξ̂ = 0,50.
- Bei den positiven wöchentlichen AT&T-Verlusten hat der Hill-Plot keine besonders stabile Region. Die α-Schätzungen für k von 2 bis 60 liegen meist zwischen 2 und 4, also ξ zwischen 0,25 und 0,5, höher als die Pareto-Schätzungen über verschiedene Schwellen um etwa 0,2.
- Die Sensitivität der Verteilung der Ausfallzahl gegenüber der Annahme gaußscher Abhängigkeit ist von besonderem Interesse, weil industrielle Schwellenmodelle meist die Gauß-Copula nutzen.
- Bei 10 000 Firmen verändert der Freiheitsgrad das 99-Prozent-Quantil der Ausfallzahl in Gruppe A von 21 über 49 auf 118, in Gruppe B von 157 über 261 auf 589 und in Gruppe C von 2206 über 2400 auf 3067, für ν = ∞, 50 und 10.
- Die 95-Prozent-Quantile reagieren schwächer: Gruppe A 14, 23 und 24; Gruppe B 109, 153 und 239; Gruppe C 1618, 1723 und 2085.
- Bei festgehaltener Gauß-Copula und Ausfallwahrscheinlichkeit 0,50 Prozent verändert die Asset-Korrelation das 95-Prozent-Quantil von 98 über 109 auf 148 und das 99-Prozent-Quantil von 133 über 157 auf 250, wenn ρ die Werte 2,58, 3,80 und 9,21 Prozent durchläuft.
- Der Effekt der Asset-Korrelation ist beträchtlich, aber weniger drastisch und weniger überraschend als der Effekt des Copula-Wechsels. Für das 99-Prozent-Quantil ist der Copula-Effekt in der besten Gruppe am stärksten.
- Abbildung 8.3 zeigt, dass sich die Ränder von Beta, Probit-Normal, Logit-Normal und Clayton bei identischem π = 0,049 und π2 = 0,00313 erst um das 99-Prozent-Quantil deutlich trennen. Logit-Normal hat den schwersten Rand.
- Der Ansatz ist nur so gut wie die Annahmen über die Zukunft; kleine Änderungen, etwa der langfristigen Wachstumsrate der Cashflows, können die prospektiven Renditen dramatisch verändern.
- In die Hürde der verlangten Rendite geht viel Urteil ein; sie ist nach der Qualität des Geschäfts und nach den erwarteten Renditen der Alternativen zu verfeinern.
- 1974 wäre die Hürde viel höher gewesen, vielleicht 25 Prozent statt später wenigstens 15 Prozent, weil es so viele unterbewertete Aktien gab und die Zinsen höher waren.
- Die Korrelationen der Renditen zwischen den Ereignissen sind robust, also nicht empfindlich, gegen die genaue Kalibrierung des Algorithmus, der die Ereignisse erkennt. Deshalb muss man sich nicht übermäßig darum sorgen, welchen Ereignissatz man als Filter für risikokontrollierte Kandidatenpaare nimmt.
- Tabelle 2.1, Chrysler und General Motors: bei 30 Prozent 22 Ereignisse und Korrelation 0,75, bei 25 Prozent 26 Ereignisse und 0,73, bei 20 Prozent 33 Ereignisse und 0,77, gegen 0,53 auf 332 täglichen Beobachtungen. Die Unterschiede zwischen den Ereignisserien sind unbedeutend.
- In anderen Beispielen erfasst ein weniger strenges Kriterium nicht immer die vollständige Menge der Wendepunkte, die ein strengeres Kriterium gefunden hat, wenn die Fensterlänge geändert wird.
- Beim General-Motors-Chart kommen bei 25 Prozent der lokalen Volatilität vier zusätzliche lokale Extrema gegenüber 30 Prozent hinzu, bei 20 Prozent acht, jeweils ohne den Reihenendpunkt. Zwei Extremstellen Mitte 1997 fehlen bei 30 Prozent trotzdem und liefern in wenigen Tagen etwa minus 4 Prozent.
- Extreme schwanken stark, ihre Projektion ist unsicher. Daraus folgt eine erhebliche Marge von 20 Prozent. Selbst wenn historisch die größten 10 Prozent der Spread-Auslenkungen genügten, wäre es unklug, sich im Handel auf diese Marge zu verlassen, weil künftige Extreme andere sind.
- Eine ruhige Spread-Phase lässt das Geschäft arm aussehen, weil wenige Gelegenheiten erkannt werden, obwohl profitable Bewegungen da sein können. Eine volatile Phase erhöht die Schwankung der Mark-to-Market-Erlöse, nicht aber einen Rückgang von Geschäft oder Gesamtgewinn.
- Dieselbe Paarhistorie mit der Kalibrierung eines anderen Zeitraums zu handeln, ist empfindlich: die Schwellen von 2000 auf 2002 bis 2003 setzen keine Trades und versäumen Gelegenheiten, die Schwellen eines engeren Abschnitts auf den 20-Dollar-Spread setzen teure offene Verluste.
- Wie viel Stabilität der Wechsel von Extrem-Abständen zu Abständen von der Mitte wirklich bringt, ist bestreitbar, weil die Standardabweichung die Extreme durch das Quadrieren überproportional gewichtet.
- Ein Werkzeug, das Fensterlänge und Bandbreite nach dem höchsten simulierten Gewinn wählt, ist eine flache Analyse, auf die man sich nicht allein verlassen sollte.
- Die archetypische Antwortkurve eines Modellkoeffizienten zeigt über den möglichen Werten einen stetigen Renditeanstieg, dann ein Plateau und danach einen steilen Abbruch.
- Jedes Jahr ist die Antwort ähnlich, aber verschieden; für die Wahl des Betriebswerts müssen Form der Kurve und natürliches Ausmaß der Variation zusammen gelesen werden.
- Den Maximumpunkt der vergangenen Kurve zu nehmen ist riskant, weil die Kurve sich in manchen Jahren so verschiebt, dass die Performance von der Klippe fällt; die Kalibrierung soll von der Klippe zurücktreten.
- Eine Spanne des Parameterraums liefert Jahr für Jahr gute Performance, wandert aber langsam; die alte Spanne bleibt eine Weile brauchbar und wird über mehrere Jahre unattraktiver.
- Bei mehreren Parametern hängt die Wirkung einer Änderung eines Parameters von den Einstellungen der übrigen ab; die Überwachung muss diese Interaktionen ebenso aufdecken wie die direkte Antwort.
- Das Aktualisieren des lokalen Mittels nach der Steigungsänderung senkt die Empfindlichkeit des Cuscore, diese Änderung zu erkennen.
- Die Empfindlichkeit lässt sich zurückgewinnen, indem die Aktualisierung des lokalen Mittels verzögert wird.
- Eine Verzögerung des EWMA um mehr als fünf Beobachtungen soll die Wahrscheinlichkeit erhöhen, eine Katastrophenbewegung im Rauschen zu erkennen, wenn der Aufbau sanft ist; das ist zugleich Modellierkunst und Leistungscharakteristik des Detektors.
- Beim Übergang von rauschfreien Archetypen zu verrauschten Realdaten wird das Unterscheiden einer Änderung im Cuscore nahezu hoffnungslos.
- Die Steigungsschätzung aus dem EWMA über die jüngsten vier Perioden verschlechtert sich bei schon bescheidenem Rauschen erheblich als empfindliche Diagnostik.
- Die Empfindlichkeit dieser Steigungsschätzung ist größer bei längerem Fenster, wenn der zugrunde liegende Trend außer am betrachteten Punkt konstant ist.
- Der Anfangsvorteil des Cuscore mit bekannten Steigungen vor und nach der Änderung gegenüber dem Standard-Cuscore wächst mit dem Größenverhältnis der beiden Steigungen und mit der Dauer vor der Änderung.
- Welche operative Variante praktisch dominiert, der Cuscore mit lokalem Mittel oder der mit lokal geschätzter Steigung, hängt von der Dynamik der Katastrophen und der Vorperioden ab.
- Die Sensitivitätsmatrix J(b) eines Marktes ist die (m − 1) × (m − 1)-Matrix mit Einträgen ∫ (X_i − X_m)(X_j − X_m) / (b′x)^2 dF(x). J* = J(b*) am log-optimalen Portfolio, und diese Einträge sind die negativen zweiten Ableitungen von W nach den ersten m − 1 Gewichten, wobei das letzte Gewicht 1 minus deren Summe ist.
- J* ist nichtnegativ definit und positiv definit, sobald alle Aktien strikt aktiv sind.
- Für zwei Aktien ist J_n = (1/n) Σ_i (x_{i1} − x_{i2})^2 / (b*_n x_{i1} + (1 − b*_n) x_{i2})^2 gleich −W_n''(b*_n). Das ist die Krümmung von ln S_n(b) am Maximum. Sie ist höchstens 0 und strikt negativ, wenn das Maximum im offenen Intervall liegt und die beiden Aktien an mindestens einem Tag verschiedene Preisverhältnisse haben.
- Die relative Spannweite ist T_n = 2^{1/3} (max |x_ij| / min |x_ij| − 1), wobei Minimum und Maximum über alle Tage und beide Aktien laufen.
- Satz 5.1 besagt grob S_n/S* ≳ √(2π/(n J_n)). Das universelle Vermögen liegt damit innerhalb eines Faktors C n^{−1/2} des Zielvermögens. Die Schranke gilt für jedes n und jede Kursfolge. Jede zusätzliche Aktie kostet einen weiteren Faktor der Ordnung n^{−1/2}.
- Satz 5.2: Gelten entlang einer Teilfolge δ ≤ b*_n ≤ 1 − δ, T_n ≤ T < ∞ und J_n ≥ J > 0, dann bleibt √(n) S_n/S* von der Ordnung mindestens √(2π/J). Im Beweis wird die Schlupfgröße ε_n = n^{−1/4} gesetzt.
- Satz 5.3 zeigt die Schärfe dieser Ordnung. Konvergiert W_n gegen ein strikt konkaves W mit beschränkter dritter Ableitung und Maximum im offenen Intervall, liefert die Laplacesche Integrationsmethode entlang der Teilfolge die asymptotische Gleichheit mit √(2π/(n J_n)).
- Satz 6.1 überträgt das auf m Assets: unter Kursen in [a, c]^m, strikter Konkavität, beschränkten dritten partiellen Ableitungen, innerem Maximum, aktiven Aktien und vollem Rang gilt S_n/S* ∼ (2π/n)^{(m−1)/2} (m − 1)! / |J*|^{1/2}.
- Voller Rang bedeutet, dass die Kursvektoren x_1, …, x_n den R^m aufspannen. Das trifft bei beobachteten Märkten meist zu, sobald n etwas größer als m ist. Dass alle Aktien aktiv sind, scheitert dagegen oft, wenn einzelne Aktien dominiert werden.
- Die Wirkung von Eingabefehlern wird am prozentualen Cash-Equivalent-Verlust gemessen: CEL = (CE des optimalen Portfolios minus CE des suboptimalen Portfolios) geteilt durch CE des optimalen Portfolios. Der Cash Equivalent ist der sichere Geldbetrag mit demselben Nutzen wie das riskante Portfolio.
- Die Daten sind Monatsbeobachtungen von Januar 1980 bis Dezember 1989 für zehn zufällig gewählte DJIA-Titel aus CRSP. Allied-Signal wurde wegen fehlender Daten vor 1985 gestrichen. Jeder der übrigen 29 Titel hatte dieselbe Auswahlwahrscheinlichkeit.
- Historische Mittel, Varianzen und Kovarianzen werden als wahre Parameter behandelt. Das Basisportfolio wird bei Risikotoleranz 50 berechnet, entsprechend a = 0,04. Die Resultate gelten für historische Eingaben und für Eingaben aus einem Prognosemodell, solange die Eingaben Fehler haben.
- Mittelwertfehler ersetzen den wahren Mittelwert μ_i durch μ_i mal (1 + k z_i), wobei z_i standardnormal ist. k läuft von 0,05 bis 0,20 in Schritten von 0,05. Varianzen und Kovarianzen bleiben unverändert. Je k werden 100 Ziehungen neuer z-Werte gerechnet.
- Varianzfehler ersetzen σ_ii durch σ_ii mal (1 + k z_i) und lassen Mittel und Kovarianzen unverändert. Kovarianzfehler ersetzen σ_ij für i ungleich j durch σ_ij + k z_ij und lassen Mittel und Varianzen unverändert. Dieselbe Prozedur wird für die Risikotoleranzen 25 und 75 wiederholt.
- Bei Risikotoleranz 50 betragen die mittleren prozentualen Cash-Equivalent-Verluste durch Mittelwertfehler 0,66, 2,45, 5,12 und 10,16 für k gleich 0,05, 0,10, 0,15 und 0,20.
- Die mittleren prozentualen Verluste durch Varianzfehler sind bei derselben Toleranz 0,05, 0,22, 0,55 und 0,90, die durch Kovarianzfehler 0,02, 0,11, 0,27 und 0,47, jeweils für k gleich 0,05, 0,10, 0,15 und 0,20.
- Für k = 0,10 und Risikotoleranz 50 liegt der Verlust durch Mittelwertfehler im Mittel bei 2,45 Prozent, mindestens bei 0,01 und höchstens bei 15,61. Durch Varianzfehler liegt er im Mittel bei 0,22 und höchstens bei 1,39, durch Kovarianzfehler im Mittel bei 0,11 und höchstens bei 0,66.
- Die Bedeutung von Schätzfehlern in Mittelwerten, Varianzen und Kovarianzen verhält sich beim Cash-Equivalent des Endvermögens etwa wie 20 zu 2 zu 1 (Chopra und Ziemba 1993, aufbauend auf Kallberg und Ziemba 1981 und 1984).
- Bei Risikotoleranz 25 betragen die Verhältnisse der Certainty-Equivalent-Verluste 5,38 für Mittelwert- gegen Kovarianzfehler, 3,22 für Mittelwert- gegen Varianzfehler und 1,67 für Varianz- gegen Kovarianzfehler. Bei Toleranz 50 sind es 22,50, 10,98 und 2,05, bei Toleranz 75 sind es 56,84, 21,42 und 2,68.
- Die Risikotoleranz ist der Kehrwert der Arrow-Pratt-Risikoaversion. Je niedriger die Risikoaversion, desto größer die relativen Verluste aus falschen Mittelwerten. Beim Logarithmus ist die Risikoaversion 1 durch w, nahe null, daher sind die Einsätze besonders empfindlich und zur Sicherheit zu verkleinern.
- Der mittlere prozentuale Cash-Equivalent-Verlust steigt mit der Fehlergröße deutlich stärker für falsche Mittelwerte als für falsche Varianzen und Kovarianzen. Die dargestellte Fehlergröße reicht von 0 bis 0,20.
- Der durchschnittliche monatliche Portfolioumschlag reagiert stärker auf prozentuale Änderungen der Mittelwerte als auf Änderungen der Varianzen und Kovarianzen. Der Abstand ist viel kleiner als bei der Wertentwicklung (Chopra 1993). Die dargestellten Änderungen reichen bis 50 Prozent.
- Die Zeit bis zur Dominanz ist hoch empfindlich gegen die Volatilität. Dieselbe Mitteldifferenz von 10 Prozentpunkten führt bei gleichen Volatilitäten von 10 Prozent in fünf Jahren zu 95 Prozent Konfidenz und bei 20 gegen 10 Prozent Volatilität erst in 157 Jahren.
- Die Zuordnung zwischen Potenznutzen und Kelly-Anteil ist nur für lognormale Anlagen exakt. Bei Stutzer ist der Risikoaversionsparameter ein Ergebnis des Chancenprofils und nicht vorgegeben.
- Hausch und Ziemba untersuchen die Wirkung von Track Take und Breakage, dem Abrunden zum Beispiel von 2,25 und 2,18 auf 2,20 oder 2,10, also auf den nächsten Zehn-Cent-Schritt je 2-Dollar- oder 1-Dollar-Wette.
- Die Gleichungen von 1985 geben die optimalen Einsätze für variierendes Startvermögen und variierende Poolgröße an.
- Positive Gewinne setzen in Santa Anita schon bei einer erwarteten Rendite von 1,16 an, in Exhibition Park erst ab 1,20.
- Die Zehn-Cent-Rundung aus der Zielfunktion wegzulassen, erhält die Differenzierbarkeit und kostet wenig Genauigkeit; sie einzubauen verkompliziert die Lösung stark.
- Eine Korrektur der Schwanzverzerrung verschiebt die Schwelle 1,16 beispielhaft auf 1,14.
- Grauer und Hakansson variieren den Nutzenparameter über positive Potenzen und negative Potenzen bis minus 75 und vergleichen gehebelte und ungehebelte Fälle mit und ohne Small Stocks bei vierteljährlicher und jährlicher Revision.
- Berechnet wird auch, wie viele Spieler das System gleichzeitig nutzen können, bevor der Markt effizient wird.
- In Aqueduct 1981/82, 43 Tage vom 27. Dezember 1981 bis 27. März 1982, 3.470 Pferde in 380 Rennen, und bei 2.500 Dollar Startvermögen sowie Schwelle 1,14 endet das Vermögen bei Takes von 14, 15 und 17 Prozent bei 7.090, 6.292 und 5.058 Dollar.
- Der Anstieg des Takes von 14 auf 15 Prozent senkt den Gewinn um 798 Dollar oder 17,4 Prozent, der Anstieg von 15 auf 17 Prozent um 1.234 Dollar oder 32,5 Prozent; der tatsächliche Take dieser Saison war 15 Prozent, davor 14 und danach 17.
- Ohne Breakage endet Exhibition Park 1978 bei 2.500 Dollar Start mit 8.319 Dollar, mit 5-Cent-Breakage bei 7.521 Dollar und mit 10-Cent-Breakage bei 6.918 Dollar.
- 5-Cent-Breakage macht im Mittel 13,7 Prozent der Gewinne aus und 10-Cent-Breakage 24,1 Prozent.
- Wetter verlieren auf den Systemwetten im Mittel etwa 1,79 Prozent der Auszahlung an 5-Cent-Breakage und 3,14 Prozent an 10-Cent-Breakage.
- Als Anteil der Auszahlung steigt die Breakage gewöhnlich, wenn die Auszahlung kleiner wird, außer nahe am Rundungspunkt.
- Die Strategien variieren die Potenz γ von 1 über 0,75, 0,50, 0,25 und 0 bis zu minus 1, minus 2, minus 3, minus 5, minus 7, minus 10, minus 15, minus 20, minus 30, minus 50 und minus 75.
- Der Fall ohne Hebel nutzt ein Schätzfenster von 40 Quartalen, der Fall mit Hebel eines von 32 Quartalen.
- Für 1936 bis 1947 ohne Hebel hebt die Aufnahme von Small Stocks das geometrische Mittel der Potenz minus 75 nur von 1,74 auf 2,07 Prozent, das der Potenz 0 von 7,72 auf 15,48 Prozent und das der Potenz 1 von 4,78 auf 14,65 Prozent.
- Für 1948 bis 1965 ohne Hebel liegen die Potenzen 1 bis 0,25 ohne Small Stocks alle bei 15,67 Prozent geometrischem Mittel und Standardabweichung 14,54; mit Small Stocks liegen sie zwischen 14,03 und 14,83 Prozent bei Standardabweichungen um 17.
- Der Zinsabstand zwischen Kredit und Anlage reicht von 1,4 Prozent 1935 bis 5,0 Prozent 1981 und verändert damit die Kosten des Hebels über die Zeit.
- Im Leverage-Fall mit Small Stocks beträgt das geometrische Mittel 1934 bis 1983 bei Power 0 19,13 Prozent, bei Power 1 16,32 Prozent und bei Power −75 4,63 Prozent; die Standardabweichung von ln(1+r) beträgt dabei 28,44, 52,70 und 3,16.
- Das Hinzufügen von Small Stocks hebt das geometrische Mittel der logarithmischen Strategie 1934 bis 1983 von 14,99 auf 19,13 Prozent und die Standardabweichung von ln(1+r) von 23,59 auf 28,44.
- Power 1 reagiert 1934 bis 1947 extrem auf das Universum: ohne Small Stocks beträgt das geometrische Mittel −5,86 Prozent, mit Small Stocks 11,57 Prozent.
- Fehler in Mittel, Varianz und Kovarianz schlagen auf die Portfolioleistung ungefähr im Verhältnis 20 zu 2 zu 1 durch; bei logarithmischer Nutzenfunktion kann der Mittelfehler den Kovarianzfehler um das 100-Fache übersteigen.
- Die Benchmark null für das Abwärtsrisiko ist bequem und gut interpretierbar; andere Benchmarks sind möglich und in anderen Anwendungen nützlich.
- Wegen Datenglättung liegen jährliche Sharpe Ratios gewöhnlich über den vierteljährlichen und diese über den monatlichen; die Rangfolge der Fonds bleibt dabei im Wesentlichen erhalten.
- Der Wechsel von der gewöhnlichen zur symmetrischen Downside-Sharpe hebt nur Berkshire, von 0,773 auf 0,917 bei monatlichen arithmetischen Daten, während Ford, Tiger, S&P 500, Quantum und Windsor fallen.
- Die erwartete Zeit bis zum Ziel C verlängert sich, sobald f von f* abweicht, weil n(C, f) = (ln C)/g(f) nur bei f* minimal ist.
- Bei p = 0,51 hat f* = 0,02 nach 10.000 Versuchen gegenüber f = 0,01 und gegenüber f = 0,03 nur einen Vorsprung von etwa 0,5 Standardabweichungen; der Vorsprung skaliert mit der Wurzel aus n und erreicht 1, 2 und 5 Standardabweichungen bei 40.000, 160.000 und 1.000.000 Versuchen.
- Der Faktor, um den die Dominanz im unabhängigen Vergleich langsamer ist als auf derselben Sequenz, liegt in diesem Nachbarvergleich bei etwa 2,24 beziehungsweise 3,61.
- Ein Vorteil von 1,1 Prozent gegen 1,0 Prozent braucht bei Einheitswetten etwa zwei Millionen Versuche, bis die Differenz der erwarteten Gewinne eine Standardabweichung erreicht, also etwa 84 Prozent Chance, dass das bessere Spiel vorn liegt.
- Die Zielwahrscheinlichkeit reagiert auf den Bruch: bei p = 0,51, n = 10.000 und Verdopplung ist die Endwahrscheinlichkeit 0,7947 beim Bruch 0,0117 und 0,7433 beim Kelly-Bruch 0,02.
- Die Wachstumseinbuße hängt davon ab, welcher Bruch gewählt wird und ob der wahre Drift unter, bei oder über dem Schätzwert liegt. Der Bereich von halbem bis knapp vollem geschätztem Kelly-Bruch hält die Einbuße wahrscheinlich bei höchstens 25 Prozent und das Wachstum positiv.
- Ein Kreditsatz von 2 Prozentpunkten über r senkt im S&P-Beispiel f* von 2,22 auf 1,33 und das Wachstum von 0,115 auf 0,100.
- Ein Steuersatz T hebt den Bruch um 1/(1 − T); bei 45 Prozent ist der Faktor 1,82, die Wachstumsrate fällt um r T, die Standardabweichung des Wachstums bleibt unverändert, und die Zeit bis zur Signifikanzschwelle steigt leicht.
- Mit schwankendem r ist zu erwarten, dass m gegenläufig schwankt; f* und die Wachstumsrate schwanken mit, und der S&P-Anleger muss beide periodisch neu schätzen.
- Quaifes konservativer Sensitivitätstest mit Preisverwandten Berkshire (1,15, 0,20), BioTime (1,15, 1,0) und S&P 1926 bis 1995 (1,125, 0,204) ergibt die Gewichte 1,65, 0,17, 0,18 und −1,00, Wachstum 0,19 und Standardabweichung 0,30.
- Für Berkshire 1980 bis 1997 wird eine Standardabweichung von 0,24 berichtet, statt der im Hauptbeispiel angenommenen 0,15.

## Funktionsweise

- Eine längere Lookback-Periode ist weniger empfindlich für Preisänderungen als eine kürzere und braucht eine längere Phase jüngster Momentumänderung, bis sie beeinflusst wird.
- Der Vorteil der längeren Periode sind weniger falsche Umkehren aus kurzfristigen Momentumänderungen; der Nachteil ist ein möglicher Nachlauf von mehreren Bars zwischen Preisumkehr und Indikatorumkehr.
- Eine relativ kürzere Lookback-Periode erzeugt immer Momentumumkehren sehr nahe an den Preis-Schwunghochs und -tiefs.
- Die zeitnäheren Signale der kürzeren Periode haben den Preis vieler falscher Momentumumkehren, die der fortgesetzte Trend innerhalb kurzer Zeit wieder zurücknimmt.
- Eine zu kurze Lookback-Periode erzeugt zu viele Momentum-Whipsaws.
- Die primäre Einstellung jedes Indikators ist die Lookback-Periode, also die Zahl der Bars, die in die Momentumberechnung eingehen.
- Die Optimierung sollte eine Sensitivitätsanalyse enthalten: Jeder Parameter wird für sich variiert und die Performance über seinen gesamten Bereich betrachtet. Ohne sanften Gipfel, also ohne Wirksamkeit über einen Bereich von Einstellungen, ist die Strategie garantiert nicht robust.
- In der Monte-Carlo-Tabelle lässt sich durch Ändern von Trefferquote und Profit Factor die Empfindlichkeit des Erfolgs gegenüber diesen Grundparametern beurteilen.
- Sind Parameter und Merkmale optimiert und ist die Performance auf dem Testset noch vernünftig, werden diese Parameter variiert oder kleine qualitative Änderungen vorgenommen, und die Performance wird auf Trainings- und Testset neu gemessen.
- Besonders wichtig sind Vereinfachungen. Ob fünf Bedingungen für einen Trade nötig sind, wird geprüft, indem die Bedingungen einzeln entfallen. Gefragt wird, ab wann das Training inakzeptabel wird, und vor allem, ob das Testset entsprechend sinkt.
- Entfernt werden so viele Bedingungen, Nebenbedingungen und Parameter wie möglich, solange das Testset nicht wesentlich schlechter wird, auch wenn das Training schlechter wird.
- Bedingungen und Parameter werden nicht hinzugefügt und Parameterwerte nicht so geändert, dass das Testset besser wird. Sonst ist das Testset als Trainingsset benutzt, und Data-Snooping-Bias kann zurückkehren.
- Ist der Satz minimal und ändern kleine Variationen die Out-of-Sample-Performance nicht drastisch, wird das Kapital über die verschiedenen Parameterwerte und Bedingungssets verteilt. Das Mitteln soll die echte Performance nahe am Backtest halten.

## Voraussetzungen

- Für die Untersuchung zählt die Verteilung der Differenzen zwischen zugrunde liegendem Trend und dem Vorläufertrend der Katastrophe.
- Für die Untersuchung zählt die Verteilung der Größe der katastrophischen Reversionen.
- Für die Untersuchung zählt die Beziehung dieser Größe zur Dauer des Aufbaus und zur Größe der Differenz zwischen zugrunde liegendem Trend und Vorläufertrend.
- Für die Untersuchung zählt, welche Menge von Katastrophen ökonomisch wünschenswert einzufangen ist.
- Für die Untersuchung zählen die Kosten einer falschen Identifikation einer Katastrophe.

## Anwendung im Trading

- Die Einstellung wird gewählt, indem einige Lookback-Perioden an jüngsten Daten geprüft werden und diejenige genommen wird, die die Kriterien eines nützlichen Indikators am besten erfüllt.
- Dieselbe Prüfung weniger Lookback-Perioden wird über zwei oder drei verschiedene Zeitabschnitte gemacht, und danach werden die nützlichsten Einstellungen angenommen.
- In einem Live-Workshop lässt der Autor ein beliebiges Aktien-, ETF-, Futures-, Index- oder Forex-Symbol auf beliebiger Zeitebene aufschreiben und wählt die besten Einstellungen jedes Indikators innerhalb einer Minute.
- Der Autor erstellt die gesamte Analyse und Handelsstrategie für jeden Markt und jede Zeitebene innerhalb von drei Minuten.
- Das gezeigte Beispiel ist nur eines aus einem begrenzten Datensatz; Konzept und Ablauf sind auf jeden Markt, jede Zeitebene und jeden Indikator zu übertragen.

## Regeln und Kriterien

- Fällt die Performance so stark, dass jeder Parametersatz außer dem optimalen inakzeptabel ist, leidet das Modell sehr wahrscheinlich unter Data-Snooping-Bias.
- Der Eingriffs-Diskontfaktor wird bestimmt, indem historische Stufensprünge isoliert und Diskontfaktoren variiert werden, bis das Prognosemuster über die Fälle hinreicht.
- Ob drei oder vier Standardabweichungen einen Niveauwechsel anzeigen, wird an den Daten geprüft: wie oft drei Standardabweichungen vorkommen, wie viele Fehlalarme entstehen, wie viele Sprünge bei vier Standardabweichungen fehlen und was das für die Spread-Wetten kostet.
- Normalverteilungs-Wahrscheinlichkeiten taugen dafür nicht, weil drei Standardabweichungen dort 0,2 Prozent der Zeit ausmachen, Spreads aber typischerweise nicht normal sind; Histogramm gegen die an Mittel und Varianz angepasste Normaldichte, Ränder und Mitte, ist der Prüfweg.

## Risiken und Grenzen

- Selbst ergänzt um die Sensitivitätsanalyse lässt das direkte Kursprognoseverfahren der Second Philadelphia zu wünschen übrig. R², die Koeffizienten der partiellen Bestimmung und F-Tests werden nicht mitgegeben.
- Prognosegleichungen dieser Art sind mit großer Vorsicht zu nutzen. Angemessener, wenn auch schwieriger, ist es, Aktienwerte statt Preise über fundamentale Beziehungen zu projizieren.
- Gegen Änderungen der Revisionsfrequenz und der Länge des Schätzfensters sind Renditen und Zusammensetzungen nur schwach empfindlich.

## Beispiele

- Beim täglichen SPX mit DTosc und 21 Tagen roher Lookback-Periode erreichten gewöhnlich nicht beide Linien vor einer Umkehr die Overbought- und Oversold-Zonen, und der Nachlauf betrug gewöhnlich mehrere Bars, nachdem der Preis sich deutlich vom Schwunghoch oder -tief entfernt hatte; diese Periode ist für diese Daten wahrscheinlich zu lang.
- Beim 8-Tage-Lookback derselben Daten lagen die Umkehren an Hochs und Tiefs in den Overbought- und Oversold-Zonen und auf oder innerhalb von ein oder zwei Bars zum Extrem.
- Am selben 8-Tage-Chart sind drei Bereiche markiert, in denen der Indikator unruhig wurde und Momentumumkehrsignale gab, die innerhalb von ein oder zwei Bars wieder umgekehrt wurden.
- Beim 13-Tage-Lookback erreichte der Indikator bei den meisten Momentumumkehren die Overbought- oder Oversold-Zone, die Umkehren lagen innerhalb weniger Bars zu den Preishochs und -tiefs, und zwischen den Zonen gab es keine falschen Momentumumkehren.
- Von den drei Lookback-Perioden 8, 13 und 21 Tage war für diese Daten die mit 13 Tagen die beste.
- Stiege Nikes Forderungsumschlag bei gleichem Umsatz von 6,85 auf das Niveau von General Mills von 15,15, sänken die durchschnittlichen Forderungen um 1.395 Millionen auf 1.255 Millionen Dollar, der Asset Turnover von 3,21 auf 4,19 und die RNOA von 29,6 auf 40,0 Prozent. Das gilt nur, wenn kürzere Zahlungsziele Umsatz und Margen nicht ändern.
- Fällt Nikes Bruttomarge von 46,3 auf 44,9 Prozent, sinkt sie nach Steuern bei 36,3 Prozent Steuersatz um 0,89 Punkte. Die Nachsteuer-Gesamtmarge fällt von 9,54 auf 8,65 Prozent, die RNOA von 30,6 auf 27,8 Prozent.
- Erhöht General Mills die Werbung um 200 Millionen auf 1.109 Millionen Dollar und gewinnt 1.200 Millionen Umsatz bei unveränderter Bruttomarge von 39,7 Prozent, entstehen 476 Millionen zusätzliche Bruttomarge. Abzüglich der zusätzlichen Werbung bleiben 276 Millionen Vorsteuergewinn und 173 Millionen nach Steuern. Die Marge steigt auf 8,4 Prozent. Wachsen Forderungen, Lager und sonstige Nettoaktiva proportional, bleibt der ATO bei 1,27 und die RNOA wird 10,7 Prozent. Wären die Zusatzumsätze margenärmer, fiele die RNOA geringer aus.
- Der Nike-Analyst hält das Modell bereit, um Proforma und Wert zu ändern, wenn neue Information kommt. Nach dem höheren operativen Gewinn 2005 von 1.209 Millionen Dollar setzt er den Wert von 76,20 auf 82 Dollar. Zusätzlich prüft er, wie empfindlich der Wert auf andere Zukunftsszenarien reagiert, darunter steigende Zinsen, die die 8,6 Prozent Kapitalkosten heben.
- 1989 lag bei Bloomingdale’s, Sea World und Hilton Hotels die höchste Wall-Street-Schätzung bis beim Doppelten der niedrigsten.
- Bei Second Philadelphia ergibt die Basisschätzung mit einem Umsatz je Aktie von 10 Dollar einen Kurs von 22,04 Dollar. Bei 11 Dollar Umsatz je Aktie wird der Kurs 23,38 Dollar, bei 9 Dollar wird er 20,70 Dollar.
- Eine Abweichung des Umsatzes je Aktie um 10 Prozent kann den prognostizierten Kurs um 6 Prozent verändern, angesetzt als 1,34 geteilt durch 22,04.
- Liegt der Prime Rate bei 0,05 statt 0,06, steigt der Kurs um 0,26 Dollar. Liegt er bei 0,07, sinkt der Kurs um 0,26 Dollar. Diese Variable erscheint wenig sensitiv.
- Beim GLD-GDX-Spread hebt die Änderung von Einstieg 2 und Ausstieg 1 auf Einstieg 1 und Ausstieg 0,5 die Sharpe Ratio von etwa 2,3 auf etwa 2,9 im Training und von etwa 1,5 auf etwa 2,1 im Test.
- Oft senkt die Optimierung auf dem Training das Testset. Dann zählt ein auf beiden Mengen gutes, nicht das auf dem Training beste Ergebnis.
- Dieselbe Ein-Tages-Umkehr, nur mit Update zur Eröffnung statt zum Schluss, hebt die Sharpe Ratio 2006 auf dem S&P 500 von etwa 0,25 auf 4,43 vor Kosten und von etwa −3,19 auf 0,78 nach 5 Basispunkten je Trade.
- Coca-Cola zum 18-Fachen war Ende 1993 nur ein Schnäppchen, wenn die Gewinne über längere Zeit jährlich über 15 Prozent wuchsen; diese Annahme traf nicht ein, die Gewinne waren 1996 bis 2002 flach.
- Ryanair zum 16-Fachen der laufenden Gewinnschätzungen erschien durch Kostenvorteile und Wachstum gerechtfertigt; eine weitere Verdopplung des Ölpreises verdüsterte den Gewinnausblick, die Aktien fielen um 30 Prozent, und Greenberg hält den langfristigen Wert gleichwohl für ungeschmälert.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 267–286 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-015-p267-p286|S. 267–286]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 400–419 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-022-p400-p419|S. 400–419]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 533–552 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-029-p533-p552|S. 533–552]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 552–571 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-030-p552-p571|S. 552–571]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-008-p134-p153|S. 134–153]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 210–229 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-012-p210-p229|S. 210–229]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-016-p286-p305|S. 286–305]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-020-p362-p381|S. 362–381]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 438–457 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-024-p438-p457|S. 438–457]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-012-p210-p229|S. 210–229]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-015-p267-p286|S. 267–286]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 742–761 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-040-p742-p761|S. 742–761]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]

## Verwandte Themen
