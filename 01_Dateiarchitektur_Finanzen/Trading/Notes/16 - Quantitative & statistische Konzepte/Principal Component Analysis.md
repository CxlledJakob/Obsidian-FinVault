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
aktualisiert: 2026-12-18
---

# Principal Component Analysis


## Kurzdefinition

- PCA-Gewichte sind ein Allokationsvektor, dessen Risiken einer vorgegebenen Verteilung über die Hauptkomponenten der Kovarianz folgen.
- Die Hauptkomponentenanalyse erzeugt aus standardisierten Features orthogonale Merkmale und dient hier dazu, lineare Substitutionseffekte vor der Feature-Importance-Analyse abzumildern.
- Die Hauptkomponentenanalyse zerlegt hier die Kovarianzmatrix der Renditen in Eigenvektoren und Eigenwerte, V mal W gleich W mal Lambda.
- Die orthogonalen Hauptkomponenten, die einen vorgegebenen Anteil der Gesamtvarianz erklären, sind das Produkt P = Z W̃ aus der Datenmatrix Z und ausgewählten Eigenvektoren.
- Die Hauptkomponentenanalyse wird als das vermutlich gebräuchlichste statistische Verfahren der Dimensionsreduktion eingeführt. Sie ist die Grundmethode der statistischen Faktorenanalyse und kann auch die Dimension in der multivariaten Analyse senken.
- Für einen k-dimensionalen Zufallsvektor r mit Kovarianzmatrix Σr sucht die Hauptkomponentenanalyse wenige Linearkombinationen der Komponenten, die die Struktur von Σr erklären. Bei monatlichen Logrenditen von k Assets sind das die Hauptquellen der Variation. Das Stichwort ist wenige, damit die multivariate Analyse sich vereinfacht.
- Die Hauptkomponentenanalyse sucht wenige unkorrelierte Linearkombinationen, die den größten Teil der Variabilität stark korrelierter Daten erklären; sie ist keine Modellklasse, sondern eine Drehung der Daten, und dient hier vor allem dazu, Faktoren zu konstruieren.

## Kernaussagen

- Bei einer Inverse-Varianz-Allokation tragen fast alle Hauptkomponenten Risiko, auch die beiden Komponenten mit der höchsten Varianz.
- Im PCA-Portfolio trägt nur die Komponente mit der niedrigsten Varianz Risiko.
- Ein Substitutionseffekt liegt vor, wenn die geschätzte Wichtigkeit eines Features durch andere verwandte Features sinkt; das ist das ML-Analogon zur Multikollinearität.
- Ein Weg, lineare Substitutionseffekte zu behandeln, ist eine PCA auf den Rohfeatures und die anschließende Feature-Importance-Analyse auf den orthogonalen Features.
- Eine Orthogonalisierung wie die PCA verhindert nicht alle Substitutionseffekte, soll aber zumindest lineare Substitutionseffekte abmildern.
- PCA bewertet Features ohne Labelkenntnis, also ohne Overfitting im Sinne einer Klassifikation.
- Wählt MDI, MDA oder SFI dieselben Features, die PCA als prinzipiell einstuft, spricht das dagegen, dass das Muster vollständig überfittet ist.
- Die Risikoanteile summieren sich zu eins und liegen jeweils zwischen 0 und 1.
- Auf diesen Anteilen setzt Meucci (2009) die entropieinspirierte Konzentrationskennzahl auf.
- Bei den monatlichen Logrenditen von IBM, Hewlett-Packard, Intel, J.P. Morgan Chase und Bank of America, Januar 1990 bis Dezember 2008, erklären die ersten zwei Hauptkomponenten der Korrelationsmatrix etwa 74 Prozent der Gesamtvariabilität. Die erste Komponente, Eigenwert 2,608 und Eigenvektor (0,428, 0,460, 0,451, 0,479, 0,416)′, ist ungefähr gleich gewichtet und steht für die Marktbewegung.
- Die zweite Komponente hat den Eigenwert 1,072 und den Eigenvektor (0,341, 0,356, 0,385, minus 0,469, minus 0,623)′ und trennt Technologie- von Finanzdienstleistungswerten. Die Kovarianzmatrix der Renditen liefert ähnliche Deutungen.
- Die Eigenwerte der Kovarianzmatrix dieses Beispiels sind 284,17, 112,93, 57,43, 46,81 und 29,87 mit kumulierten Anteilen 0,535, 0,748, 0,856, 0,944 und 1,000. Die kumulierten Anteile der Korrelationsmatrix sind 0,522, 0,736, 0,850, 0,940 und 1,000. Die Eigenvektoren stehen in den Spalten.
- Ein informelles Kriterium für die Komponentenzahl ist der Scree-Plot der absteigend geordneten Eigenwerte. Ein Knick, nach dem die restlichen Eigenwerte klein und ungefähr gleich groß sind, zeigt die passende Zahl. In beiden Scree-Plots der fünf Aktien und der fünf Anleihenindizes genügen zwei Komponenten.
- Außer wenn alle Eigenwerte nach der i-ten Komponente null sind, nähern die ersten i Hauptkomponenten die Gesamtvarianz nur an. Eine gute Näherung mit kleinem i macht die Vereinfachung wertvoll.
- Die Hauptkomponentenmethode der Faktorenanalyse bildet die Ladungsmatrix aus den mit der Wurzel des Eigenwerts multiplizierten ersten m Eigenvektoren. Die geschätzten Ladungen ändern sich nicht, wenn die Zahl der gemeinsamen Faktoren erhöht wird.
- Der quadratische Approximationsfehler dieser Faktorlösung ist durch die Summe der Quadrate der vernachlässigten Eigenwerte nach oben beschränkt.
- Die asymptotische Hauptkomponentenanalyse von Connor und Korajczyk (1986, 1988) gilt für großes k und kleines T. Sie analysiert eine T-mal-T-Matrix der abweichungsbereinigten Renditen. Für k gegen unendlich ist sie äquivalent zur statistischen Faktorenanalyse, und die Faktorschätzer sind die ersten m Eigenvektoren.
- Die Verfeinerung startet mit diesen Eigenvektoren, schätzt je Asset per OLS die Residuenvarianz auf den Faktoren, skaliert die Renditen mit der inversen Wurzel dieser Varianzen und wiederholt die Eigenanalyse.
- Bai und Ng (2002) wählen die Faktorzahl durch Minimieren von Cp1(m) oder Cp2(m) für m zwischen 0 und einem vorgegebenen Maximum. Die beiden Kriterien können verschiedene Zahlen wählen.
- Bei 40 stark gehandelten NASDAQ- und NYSE-Aktien, Januar 2001 bis Dezember 2003, ist k gleich 40 und T gleich 36. Connor-Korajczyk wählt einen Faktor, Bai-Ng sechs, und der kleinere der beiden nicht übereinstimmenden Bai-Ng-Werte wird verwendet. Sechs Faktoren erklären etwa 89,4 Prozent der Variabilität.
- Im Scree-Plot dieser asymptotischen Analyse lauten die kumulierten Varianzanteile der ersten sieben Faktoren 0,446, 0,648, 0,779, 0,829, 0,865, 0,894 und 0,909.
- Für multivariate Volatilität wird eine PCA genutzt, um die Dimension zu senken und die Volatilität dennoch genau zu nähern: ein Volatilitätsmodell für die ausgewählten Hauptkomponenten, danach die Volatilität jeder Reihe an diese Komponenten gekoppelt.
- Die PCA der Kovarianz der Innovationen at aus dem bivariaten AR(3) der monatlichen prozentualen Logrenditen von IBM und dem S&P 500 hat die Eigenwerte 63,373 und 13,489. Die erste Komponente erklärt 82,2 Prozent der verallgemeinerten Varianz. Der gemeinsame Faktor ist xt gleich 0,797 a1t plus 0,604 a2t.
- Weil die serielle Abhängigkeit der Renditen schwach ist, liefert die PCA direkt auf rt fast dieselben Eigenwerte 63,625 und 13,513. Die erste Komponente erklärt etwa 82,5 Prozent, xt gleich 0,796 r1t plus 0,605 r2t. Der Effekt der bedingten Mittelwertgleichungen auf die PCA ist vernachlässigbar.
- Der eine Faktor erklärt nur etwa 82,5 Prozent der verallgemeinerten Varianz. Das danach gebaute Volatilitätsmodell behandelt die bedingte Heteroskedastizität vor allem bei höheren Lags nicht ausreichend.
- Jede symmetrische Matrix A besitzt die Spektralzerlegung A = ΓΛΓ′ mit fallend geordneten Eigenwerten in der Diagonalmatrix Λ und einer orthogonalen Matrix Γ aus standardisierten Eigenvektoren der Länge eins.
- Für eine Kovarianzmatrix sind alle Eigenwerte nichtnegativ. Die Transformation Y = Γ′(X − µ) zentriert und dreht X; die j-te Hauptkomponente ist Yj = γ′j(X − µ), und γj heißt j-ter Ladungsvektor.
- Es gilt E(Y) = 0 und cov(Y) = Λ, die Hauptkomponenten sind also unkorreliert, und ihre Varianzen sind die Eigenwerte, von der größten zur kleinsten geordnet.
- Die erste Hauptkomponente ist die standardisierte Linearkombination mit maximaler Varianz, var(γ′1 X) = max{var(a′X) : a′a = 1}; die j-te maximiert die Varianz unter allen standardisierten Linearkombinationen, die zu den ersten j − 1 orthogonal sind, und die letzte hat die minimale Varianz.
- Der durch die ersten k Hauptkomponenten erklärte Anteil ist die Summe der ersten k Eigenwerte geteilt durch die Summe aller Eigenwerte; diese Summe ist die Spur von Σ und gleich der Summe der einzelnen Varianzen.
- Die Stichproben-Hauptkomponenten entstehen aus der Spektralzerlegung der Stichprobenkovarianz Sx = (1/n) Summe (Xt − X̄)(Xt − X̄)′; die rotierten Vektoren sind unkorreliert und nach Stichprobenvarianz geordnet.
- Bei sehr unterschiedlichen Stichprobenvarianzen dominiert die varianzstärkste Komponente den ersten Ladungsvektor; die Daten werden dann oft varianznormiert, sodass die Analyse auf der Stichprobenkorrelationsmatrix läuft. Auch robuste Korrelations- oder Dispersionsmatrizen können zugrunde gelegt werden.
- Als Faktorkonstruktion schreibt man X = µ + Γ1 Y1 + ε mit ε = Γ2 Y2. Der Fehler hat keine diagonale Kovarianz. Üblich ist, die ersten k Hauptkomponenten als Faktoren und die zugehörigen Eigenvektoren als Ladungen zu nehmen und die Fehler zu ignorieren; Ft besteht aus γ′1 X bis γ′k X.
- Ein PC-GARCH, auch orthogonales GARCH, liegt vor, wenn eine orthogonale Matrix Γ existiert, ΓΓ' = Γ'Γ gleich der Einheitsmatrix, sodass die gedrehte Reihe Γ'Xt einem rein diagonalen GARCH folgt.
- Die gedrehte Reihe Yt = Γ'Xt erfüllt Yt = Δt Zt mit striktem weißem Rauschen der Einheitskovarianz und einer diagonalen Volatilitätsmatrix, deren Einträge univariat per GARCH aus den vergangenen Y-Komponenten fortgeschrieben werden. Weil Xt = Γ Δt Zt ist, gilt Σt = Γ Δ²_t Γ' und Σ = Γ E(Δ²_t) Γ'.
- Das ist eine Spektralzerlegung der bedingten und der unbedingten Kovarianz. Die Eigenwerte der bedingten Kovarianz, die Diagonale von Δ²_t, erhalten die GARCH-Dynamik. Die Eigenvektoren sind die Spalten von Γ und erzeugen die Hauptkomponententransformation von Xt.
- Trotz dieser einfachen Struktur ist die bedingte Korrelationsmatrix von Xt nicht konstant.
- Die Schätzung erfolgt in Stufen. Zuerst die Spektralzerlegung der Stichproben-Kovarianz, die einen Schätzer G von Γ liefert. Die gedrehten Reihen G'Xt sollen zu einem rein diagonalen Modell passen und bei keinem Lag Kreuzkorrelation zeigen. Danach passt man jeder Hauptkomponentenreihe ein univariates GARCH an; die Residuen sollen striktes weißes Rauschen mit Einheitskovarianz sein.
- Die Hauptmotivation ist Dimensionsreduktion. Eine Teilmenge der Hauptkomponenten soll den Großteil der Variabilität sowohl der bedingten als auch der unbedingten Kovarianz erklären. Die ersten k Ladungsvektoren, gesammelt in Γ1, definieren Faktoren Ft = Γ1' Xt der Dimension k kleiner als d.
- Diese Faktoren folgen selbst einem rein diagonalen Modell der Dimension k. Das PC-GARCH wird dann als Faktormodell Xt = Γ1 Ft + εt gelesen, wobei der Fehler praktisch meist ignoriert wird und Σt durch Γ1 Δ̃²_t Γ1' angenähert wird. Zu schätzen sind nur die GARCH-Modelle der ersten k Stichproben-Hauptkomponenten.
- Zuerst beschrieben wurde das Modell von Ding (1994). Alexander (2001) untersuchte es unter dem Namen orthogonales GARCH als Dimensionsreduktion für die bedingten Kovarianzen einer größeren Zahl von Assetrenditen.
- Die Hauptkomponentenanalyse ist ein Faktormodell, das nur historische Renditen braucht. Historische ökonomische oder fundamentale Faktor-Exposures für ein großes Portfolio zu kaufen ist für einen unabhängigen Händler gewöhnlich teuer und wenig praktikabel.
- Werden Faktor-Exposures und Faktorrenditen per PCA gebildet, müssen die Exposures über den Schätzzeitraum konstant sein. Das schließt Mean-Reversion- und Momentum-Faktoren aus, weil deren Exposures von der Vorperiodenrendite abhängen.
- Zusätzlich werden die Faktorrenditen als unkorreliert angenommen. Mit den Eigenvektoren der Kovarianzmatrix der Renditen als Spalten von X ist die Kovarianz der Faktorrenditen diagonal, und die Eigenwerte sind die Varianzen der Faktorrenditen.
- Sinnlos ist die Faktorenanalyse, wenn es so viele Faktoren wie Aktien gibt. Gewöhnlich nimmt man die Eigenvektoren zu den größten Eigenwerten. Die Anzahl ist ein Parameter, mit dem das Handelsmodell optimiert wird.
- Die Beispielstrategie unterstellt Momentum der Faktorrenditen: sie bleiben von der laufenden Periode zur nächsten konstant. Gekauft werden die höchsten erwarteten Renditen, leerverkauft die niedrigsten.
- Die annualisierte Durchschnittsrendite dieser Strategie ist minus 1,8099, ein sehr schlechtes Ergebnis. Die Momentum-Annahme kann ziemlich ungenau sein, oder die spezifischen Renditen sind zu groß.
- Die Hauptkomponentenanalyse ist nicht modellbasiert: sie sucht in den Daten die Richtungen im Beobachtungsraum, in denen die Variation am größten ist.
- Die Faktorenanalyse ist modellbasiert und schätzt Gewichte von Linearkombinationen so, dass die Abweichung zwischen Beobachtungen und angepassten Werten minimal wird; die Unterscheidung zur PCA bleibt bewusst unscharf.
- Die Wahl der Faktorzahl m ist hoch subjektiv und ähnelt der Wahl der Komponentenzahl; die PCA liefert oft die erste Schätzung von m, die danach durch Likelihood-Ratio-Tests und Residuenanalyse des m-Faktor-Modells verfeinert wird.
- Varimax-Rotation und Principal Factors, verwandt mit der Hauptkomponentenanalyse, wählen aus den unendlich vielen äquivalenten Faktormengen ein eindeutiges Mitglied.
- Eine Parallelverschiebung des impliziten Volatilitäts-Smiles erklärt zwischen 65 und 80 Prozent der gesamten Variation der Volatilität. Eine Kippung der Kurve erklärt weitere 5 bis 15 Prozent, die Krümmungskomponente etwa weitere 5 Prozent. Am wichtigsten ist daher die Dynamik des Gesamtniveaus, danach die Steigung der Kurve. Das Niveau ist vielfach veränderlicher und wirtschaftlich bedeutsamer. Die Dynamik des Smiles kann verführen.
- Die Hauptkomponentenanalyse ist hier das Werkzeug, um die relative Bedeutung verschiedener Bewegungsarten der Volatilitätsfläche zu bestimmen. Sie reduziert die Dimension von Datensätzen. Eine Einführung gibt Alexander (2001a).
- Derman und Kamal (1997) wandten die Hauptkomponentenanalyse auf S&P-500- und Nikkei-Optionen an. Sie untersuchten die tägliche Änderung der Volatilitätsfläche, parametrisiert durch Delta und Restlaufzeit.
- Skiadopoulos, Hodges und Clelow (2000) wandten sie auf Änderungen der impliziten Volatilitäten des S&P 500 in gegebenen Laufzeitgruppen an, mit Strike und mit Moneyness.
- Alexander (2001b) wandte sie auf die täglichen Änderungen der Abweichungen der Strike-Volatilitäten von den am Geld liegenden Volatilitäten an. Ihre Arbeit ist hier am direktesten nützlich. Von ihr stammen die Anteile 65 bis 80 Prozent, 5 bis 15 Prozent und etwa 5 Prozent.

## Funktionsweise

- Ausgangspunkt ist ein IID-multivariater Gauß-Prozess mit Mittelwertvektor und Kovarianzmatrix, etwa für Aktienrenditen, Änderungen von Anleiherenditen oder Änderungen von Optionsvolatilitäten.
- Die Spektralzerlegung sortiert die Eigenvektoren so, dass die Eigenwerte auf der Diagonalen absteigend geordnet sind.
- Das Portfoliorisiko ist das Quadrat von Sigma gleich Omega transponiert mal Kovarianz mal Omega und zugleich Beta transponiert mal Lambda mal Beta.
- Beta ist die Projektion der Allokation auf die orthogonale Basis.
- Der Risikoanteil der n-ten Komponente ist das Produkt aus dem Quadrat von Beta n und dem Eigenwert n, geteilt durch die Portfoliovarianz, und die Anteile summieren sich zu 1.
- In der orthogonalen Basis ist Beta n gleich Sigma mal der Quadratwurzel aus dem Quotienten von vorgegebenem Risikoanteil und Eigenwert.
- In der ursprünglichen Basis ist die Allokation das Produkt aus der Eigenvektormatrix und Beta.
- Ein Umskalieren der Allokation skaliert nur Sigma und lässt die Risikoverteilung unverändert.
- Ist keine Risikoverteilung vorgegeben, liegt das gesamte Risiko auf der Hauptkomponente mit dem kleinsten Eigenwert.
- Die Gewichte sind dann der letzte Eigenvektor, skaliert auf das Zielrisiko.
- Zuerst wird die standardisierte Matrix Z gebildet, indem jedes Feature um seinen Mittelwert zentriert und durch seine Standardabweichung geteilt wird.
- Danach werden Eigenwerte und Eigenvektoren so bestimmt, dass Z′ZW = WΛ gilt, wobei Λ eine absteigend sortierte Diagonalmatrix und W eine orthonormale Matrix ist.
- Die orthogonalen Features sind P = ZW, und ihre Orthogonalität folgt daraus, dass P′P = Λ ist.
- Die Diagonalisierung erfolgt auf Z statt auf X, weil die Zentrierung die erste Hauptkomponente in die Hauptrichtung der Beobachtungen ausrichtet, analog zu einem Intercept in der linearen Regression.
- Das Reskalieren lenkt die PCA auf Korrelationen statt auf Varianzen; ohne Reskalierung würden die ersten Hauptkomponenten von den Spalten mit der höchsten Varianz dominiert.
- Snippet 8.5 bestimmt die kleinste Zahl orthogonaler Features, die mindestens 95 % der Varianz von Z erklären.
- Die Faktorladungen eines Portfolios sind die transponierte Eigenvektormatrix mal den Allokationsvektor, dessen Gewichte sich zu eins summieren.
- Der Risikoanteil der i-ten Hauptkomponente ist das quadrierte Loading mal dem zugehörigen Eigenwert, normiert auf die Summe über alle Komponenten.
- Die Zerlegung lautet Z′Z W = W Λ, mit der Eigenvektormatrix W und der Eigenwertmatrix Λ.
- W̃ enthält die ersten M Spalten von W, mit M ≤ N, sodass der Anteil dieser Eigenwerte an der Summe aller Eigenwerte mindestens τ ist.
- τ liegt zwischen 0 und 1 einschließlich.
- Die Berechnung lässt sich in eine Summe von Teilprodukten Zb W̃b zerlegen, indem die Spalten in B Teilmengen geteilt werden.
- Zb enthält nur die b-te Spaltengruppe und ist ansonsten leer.
- Die Teilergebnisse werden fortlaufend addiert.
- getPCs lädt die Blöcke nacheinander, sodass bei hinreichend großem B der Arbeitsspeicher nicht erschöpft wird.
- Dieselbe Zerlegung wird parallel ausgeführt und verkürzt damit die Rechnung.
- Die Analyse gilt für die Kovarianzmatrix oder für die Korrelationsmatrix. Die Korrelationsmatrix ist die Kovarianz des standardisierten Vektors r∗ = S hoch −1 r.
- Die Linearkombination yi = w′i r ist bei einfachen Renditen die Rendite eines Portfolios mit Gewichten wij. Die Gewichte werden auf w′i wi = 1 normiert, weil ein skalarer Faktor die Anteilsverhältnisse nicht ändert. Varianz und Kovarianz sind w′i Σr wi und w′i Σr wj.
- Die erste Hauptkomponente maximiert die Varianz unter w′1 w1 = 1. Die zweite maximiert die Varianz unter Einheitsnorm und Kovarianz null mit der ersten. Die i-te ist unkorreliert mit allen vorherigen und hat Einheitsnorm.
- Weil Σr nichtnegativ definit ist, hat sie die Spektralzerlegung mit λ1 ≥ … ≥ λk ≥ 0. Nach Resultat 9.1 ist die i-te Hauptkomponente yi = e′i r, ihre Varianz ist der Eigenwert λi, und verschiedene Hauptkomponenten sind unkorreliert. Bei gleichen Eigenwerten sind die Eigenvektoren und damit die Komponenten nicht eindeutig.
- Die Summe der Komponentenvarianzen ist die Spur von Σr und gleich der Summe der Eigenwerte und gleich der Summe der Varianzen der Hauptkomponenten. Der vom i-ten Anteil erklärte Teil der Gesamtvarianz ist λi geteilt durch die Summe aller Eigenwerte. Gewählt wird ein kleines i mit großem kumuliertem Anteil. Bei der Korrelationsmatrix ist dieser Anteil λi / k, weil die Spur gleich k ist.
- Ein Eigenwert null bedeutet eine exakte lineare Beziehung. Ist λk = 0, ist die zugehörige Linearkombination konstant, und r enthält nur k−1 zufällige Größen. Deshalb dient die Hauptkomponentenanalyse der Dimensionsreduktion.
- In der Anwendung werden Kovarianz und Korrelation unter Regularitätsbedingungen konsistent durch die Stichprobenmatrizen geschätzt, wenn die Renditen schwach stationär sind. Der Teiler ist T−1. Eigenwerte und Eigenvektoren der symmetrischen Stichprobenmatrix liefern die Komponenten. In R und S-Plus heißt der Grundbefehl princomp, in FinMetrics mfactor.
- Ein Faktor-Volatilitätsmodell beginnt mit einer Hauptkomponentenanalyse der Schocks at gleich rt minus µt. Danach wird den ersten Komponenten, die einen hohen Anteil der Variabilität erklären, ein Volatilitätsmodell angepasst, und die Volatilität jeder einzelnen Reihe wird an diese Faktorvolatilitäten gekoppelt. Die Dimension sinkt, die Näherung der multivariaten Volatilität soll erhalten bleiben.
- Die Hauptkomponentenanalyse zerlegt x Reihen in x minus 1 neue Reihen, die untereinander unkorreliert sind.
- Aus neun ähnlichen Blasen werden so acht untereinander unverbundene Hauptkomponenten.
- Benutzt wird nur die erste Hauptkomponente, das gemeinsame Kernmuster der neun Blasen; Abbildung 41.6 zeigt sie als archetypische Blase.

## Voraussetzungen

- Die Kovarianzmatrix muss hermitesch sein.
- Die beschriebene PCA geht von einer Matrix stationärer Features aus, mit Beobachtungen t von 1 bis T und Variablen n von 1 bis N.

## Anwendung im Trading

- Der so bestimmte Allokationsvektor ist eine Möglichkeit, die Gewichte für den ETF-Trick zu bilden.
- Neben der Behandlung von Substitutionseffekten kann die Orthogonalisierung die Dimension von X senken, indem Merkmale zu kleinen Eigenwerten entfallen, was die Konvergenz von ML-Algorithmen meist beschleunigt.
- Die Analyse läuft dann auf Features, die dazu bestimmt sind, die Struktur der Daten zu erklären.

## Regeln und Kriterien

- Das gewichtete Kendall-Tau zwischen den Feature Importances und den zugehörigen Eigenwerten, gleichbedeutend mit dem inversen PCA-Rang, liegt näher bei 1, wenn beide Rangfolgen stärker übereinstimmen.
- Ein gewichtetes Kendall-Tau wird dem gewöhnlichen vorgezogen, weil die Rangübereinstimmung bei den wichtigsten Features Vorrang hat und die Übereinstimmung bei irrelevanten, vermutlich verrauschten Features weniger zählt.
- Weil weightedtau höhere Werte stärker gewichtet, wird die Korrelation auf dem inversen PCA-Rang berechnet.

## Risiken und Grenzen

- In realen Machine-Learning-Anwendungen enthält Z oft Milliarden Datenpunkte.
- Manche dieser Probleme lassen sich wegen des Speicherbedarfs ohne Parallelisierung nicht lösen, auch wenn man länger auf das Ergebnis warten würde.

## Beispiele

- Im Streudiagramm der Eigenwerte gegen die MDI-Werte beträgt die Pearson-Korrelation 0,8491 bei einem p-Wert unter 1E-150.
- Das hyperbolisch gewichtete Kendall-Tau zwischen Feature Importance und Eigenwerten beträgt in der Stichprobe von Abbildung 8.1 0,8206.
- Im Scipy-Beispiel mit den Importances 0,55, 0,33, 0,07 und 0,05 sowie den PCA-Rängen 1, 2, 4 und 3 ergibt das gewichtete Kendall-Tau auf dem inversen PCA-Rang 0,8133.
- Beispiel 9.1 verwendet die monatlichen Logrenditen einschließlich Dividenden von IBM, Hewlett-Packard, Intel, J.P. Morgan Chase und Bank of America von Januar 1990 bis Dezember 2008, 228 Beobachtungen, in Prozent. Renditen derselben Branche zeigen ähnliche Muster. Der Stichprobenmittelvektor ist (0,70, 0,99, 1,20, 0,82, 0,41)′.
- Auf der Stichprobenkovarianz sind die Eigenwerte 284,17, 112,93, 57,43, 46,81 und 29,87, die Varianzanteile 0,535, 0,213, 0,108, 0,088 und 0,056 und die kumulierten Anteile 0,535, 0,748, 0,856, 0,944 und 1.
- Auf der Stichprobenkorrelation sind die Eigenwerte 2,607, 1,072, 0,569, 0,451 und 0,301, die Anteile 0,522, 0,214, 0,114, 0,090 und 0,060 und die kumulierten Anteile 0,522, 0,736, 0,850, 0,940 und 1. Der Text nennt für die ersten beiden Eigenwerte 2,608 und 1,072 und einen erklärten Anteil von etwa 74 Prozent.
- Der erste Eigenvektor der Korrelationsmatrix, etwa (0,428, 0,460, 0,451, 0,479, 0,416)′, ist eine ungefähr gleich gewichtete Linearkombination und kann die allgemeine Marktbewegung darstellen. Der zweite, etwa (0,341, 0,356, 0,385, −0,469, −0,623)′, ist der Unterschied zwischen Technologie und Finanzdienstleistern und kann eine Branchenkomponente sein. Ähnliche Deutungen ergeben sich aus der Kovarianzmatrix.
- Ein informelles Verfahren zur Wahl der Komponentenzahl ist der Scree-Plot, der die Eigenwerte vom größten zum kleinsten gegen ihren Index abträgt. Gesucht wird ein Knick. Abbildung 9.5(a) zeigt diesen Plot für die fünf Aktienrenditen.
- Für die monatlichen Logrenditen von IBM und dem S&P 500 hat die Kovarianz der Innovationen die Eigenwerte 63,373 und 13,489. Der erste erklärt 82,2 Prozent der verallgemeinerten Varianz. Der zugehörige Faktor ist xt gleich 0,797 mal a1t plus 0,604 mal a2t.
- Dieselbe Zerlegung direkt auf den Renditen liefert die Eigenwerte 63,625 und 13,513, im Wesentlichen dieselben Werte. Der erste Faktor erklärt etwa 82,5 Prozent und lautet xt gleich 0,796 mal r1t plus 0,605 mal r2t. Weil die serielle Abhängigkeit der Renditen schwach ist, ist der Effekt der bedingten Mittelgleichungen auf die Hauptkomponentenanalyse vernachlässigbar. Für die weitere Modellierung wird der renditebasierte Faktor verwendet.
- Die neun Blasen mit Gipfeljahr sind South Sea 1720, UK 1840er mini 1837, UK 1840er maxi 1845, US 1929, Silber 1980, Gold 1980, Japan 1990, Thailand 1996 und Chinese Red Chips 1997.
- Die Regression des S&P 500 auf diese erste Hauptkomponente und die daraus erzeugten Prognosen stützen das frühere Blasenmodell.
- In Beispiel 3.38 erklären die ersten zwei Hauptkomponenten von zehn Dow-Jones-30-Renditen fast 50 Prozent der Variation; die kumulierten Anteile der ersten acht Komponenten sind 0,352, 0,468, 0,56, 0,637, 0,712, 0,786, 0,848 und 0,907.
- Der erste Ladungsvektor gewichtet alle zehn Titel positiv und beschreibt eine Art Indexportfolio; die Gewichte summieren sich nicht zu eins, lassen sich aber zu einem die Hauptkomponente nachbildenden Portfolio skalieren.
- Der zweite Ladungsvektor gewichtet die Konsumtitel positiv und die Technologietitel negativ und entspricht als Portfolio einem Leerverkauf von Technologie gegen Käufe der Konsumtitel.
- Diese zwei PCA-Faktoren erklären mehr Variation als der beobachtete Indexfaktor von Beispiel 3.36; Intel hat mit r² = 0,75 den höchsten Wert. Die Residuen bleiben unvollkommen und enthalten zusätzlich größere negative Korrelationen.
- Das Beispiel nutzt S&P-600-Small-Caps aus der Datei IJR vom 14. Januar 2008, ein Schätzfenster von 252 Tagen, 5 Faktoren und je 50 Titel auf der Long- und der Short-Seite der erwarteten Rendite des nächsten Tages.
- Titel mit einer nicht endlichen Rendite im Fenster fallen heraus. Vor der Kovarianz wird der Mittelwert abgezogen. smartcov ignoriert NaN und teilt durch N, nicht durch N minus 1.
- Die Faktorrenditen b stammen aus der Regression der letzten Spalte der mittelwertbereinigten Renditematrix auf X. Die erwartete Rendite ist der Mittelwert plus X mal b.
- Die Tagesrendite der Strategie multipliziert die um einen Tag verzögerten Positionen mit den Tagesrenditen. Die annualisierte Rendite ist der Mittelwert dieser Tagesrenditen mal 252.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 134–153 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-008-p134-p153|S. 134–153]]
- Advances in Financial Machine Learning.pdf, S. 286–305 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-016-p286-p305|S. 286–305]]
- Advances in Financial Machine Learning.pdf, S. 324–343 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-018-p324-p343|S. 324–343]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-030-p552-p571|S. 552–571]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-031-p571-p590|S. 571–590]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 533–552 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-029-p533-p552|S. 533–552]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 115–134 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-007-p115-p134|S. 115–134]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-011-p191-p210|S. 191–210]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]

## Verwandte Themen
