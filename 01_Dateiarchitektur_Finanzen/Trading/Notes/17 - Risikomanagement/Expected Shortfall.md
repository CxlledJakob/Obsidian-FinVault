---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Risikomessung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Expected Shortfall


## Kurzdefinition

- Die dritte Auflage nimmt den Expected Shortfall, auch Conditional Value at Risk, zur Messung des finanziellen Risikos in das neu gefasste Kapitel 7 auf.
- Der Expected Shortfall ist der Erwartungswert der Verlustfunktion, gegeben dass der Value at Risk überschritten wird.
- Der Expected Shortfall heißt auch Conditional Value at Risk.
- Der Expected Shortfall zu einem gegebenen VaR ist der erwartete Verlust gegeben, dass der VaR überschritten wird.
- Der Conditional VaR heißt auch Expected Shortfall, Mean Expected Loss, Tail VaR und Tail Loss und berücksichtigt die Form des Randes.
- Für einen Verlust L mit E(|L|) endlich ist der Expected Shortfall zum Konfidenzniveau α in (0, 1) das Integral der Quantilfunktion von α bis 1, geteilt durch 1 − α, also der Mittelwert von VaR_u über alle u ≥ α. Es gilt ESα ≥ VaRα, und das Maß hängt nur von der Verteilung von L ab.

## Kernaussagen

- Kapitel 7 gibt einen einheitlichen Zugang zum Value at Risk über eine Verlustfunktion und behandelt den Expected Shortfall, gleichbedeutend mit dem Conditional Value at Risk.
- Kapitel 7 behandelt Methoden zur Berechnung des Value at Risk und des Expected Shortfall einer Finanzposition, zusammen mit Extreme-Value-Theorie und Verteilungen mit schweren Rändern im Risikomanagement.
- Der tatsächliche Verlust kann größer als der VaR sein; der Expected Shortfall bewertet den Verlust gerade für den Fall, dass der VaR überschritten wird.
- Unter RiskMetrics ist die Verlustfunktion normalverteilt, sodass die bedingte Verteilung gegeben einer VaR-Überschreitung eine von unten gestutzte Normalverteilung ist.
- Für die Standardnormalverteilung X und die obere Schwanzwahrscheinlichkeit p ist E(X gegeben X > VaRq) = f(VaRq) / p, mit q = 1 minus p und f als Dichte von X.
- Für eine Logrendite mit bedingter Verteilung N(0, σ zum Quadrat von t) ist der Expected Shortfall ESq = [f(VaRq) / p] mal σt.
- Bei p = 0,05 ist VaR0,95 ungefähr 1,645 und f(VaRq) / p = 2,0627, also beträgt ES0,95 = 2,0627 σt.
- Bei p = 0,01 beträgt ES0,99 = 2,6652 σt.
- Conditional Value at Risk, auch Expected Shortfall, nutzt die tatsächliche Renditeverteilung, um den erwarteten Verlust eines Portfolios für den Fall zu bestimmen, dass ein Verlust eintritt.
- Expected Shortfall ist schwer zu berechnen, und die Ergebnisse sind nicht intuitiv eingängig.
- Der Autor kann mit den CVaR-Werten wenig anfangen und bevorzugt ein Boxplot, das auf einem Vergleichschart Medianrenditen, Interquartilsabstände und erwartete Extremwerte zeigt.
- Der VaR sagt nichts über die Form des Randes und nichts über die erwartete Verlustgröße jenseits des Konfidenzniveaus. In diesem Sinn ist er ein unbefriedigendes Risikomaß; interessanter ist der Conditional VaR.
- Historische Simulation, die keine Normalverteilungsannahme trifft, eignet sich besonders zur Berechnung des Conditional VaR.
- Die Conditional Sharpe Ratio ersetzt im Nenner der Reward-to-VaR-Ratio den VaR durch den Conditional VaR: (rP minus rF) geteilt durch CVaR. Ist der Expected Shortfall das Hauptanliegen, ist sie der Reward-to-VaR-Ratio vorzuziehen.
- Viele Risikomanager in der Praxis ziehen den Expected Shortfall dem VaR vor. Er überwindet konzeptionelle Mängel des VaR, die mit der Subadditivität zusammenhängen.
- Für stetige Verlustverteilungen ist ESα der bedingte Erwartungswert E(L | L ≥ VaRα). Für unstetige Verteilungen gilt das nicht für jedes α; dort tritt der Zusatzterm q_α(1 − α − P(L ≥ q_α)) hinzu.
- Weil der Expected Shortfall ein Mittel über alle Verluste mindestens in Höhe von VaRα ist, reagiert er auf die Schwere der Verluste jenseits des VaR.
- Für eine Normalverteilung mit Mittel μ und Varianz σ² gilt ESα = μ + σ φ(Φ^{−1}(α)) / (1 − α), wobei φ die Dichte der Standardnormalverteilung ist.
- Ist (L − μ)/σ standard-t-verteilt mit ν > 1 Freiheitsgraden, gilt ESα = μ + σ ESα der standardisierten Größe, und dieser standardisierte Expected Shortfall ist g_ν(t_ν^{−1}(α)) / (1 − α) mal (ν + (t_ν^{−1}(α))²) / (ν − 1).
- Für α gegen 1 geht das Verhältnis ESα / VaRα bei der Normalverteilung gegen 1 und bei der t-Verteilung mit ν > 1 gegen ν/(ν − 1) > 1. Bei schweren Rändern ist der Abstand zwischen Expected Shortfall und VaR also ausgeprägter.
- Für iid Verluste ist der Expected Shortfall zum Niveau α fast sicher der Grenzwert des Mittels der [n(1 − α)] größten Ordnungsstatistiken. Daraus wird ein Schätzer, wenn diese Zahl groß ist, was praktisch vor allem bei Monte-Carlo-Schätzungen zutrifft.
- Tail Conditional Expectation, Worst Conditional Expectation und Conditional VaR sind Varianten des Expected Shortfall und fallen für stetige Verlustverteilungen zusammen. Acerbi und Tasche (2002) klären die Beziehungen. Artzner und Koautoren (1997, 1999) haben den Expected Shortfall verbreitet.
- Unter Annahme 4.28 folgt der Verlust Lt = µt + σt Zt mit Ft−1-messbaren µt und σt und Innovationen aus striktem weißem Rauschen mit Mittel 0 und Varianz 1. Dann ist ES^t_α = µt+1 + σt+1 ES_α(Z).
- Bei gaußschen Innovationen ist das Quantil q_α(Z) = Φ^{−1}(α) und der Expected Shortfall der Innovation ES_α(Z) = φ(Φ^{−1}(α)) / (1−α).
- Bei skalierten t-Innovationen müssen Quantil und Expected Shortfall der Standard-t-Verteilung mit dem Faktor Quadratwurzel aus (ν−2)/ν skaliert werden, damit die Innovationsverteilung Varianz eins hat.
- Drei Schätzstrategien, abnehmend in der Raffinesse: erstens ARMA–GARCH mit passender Innovationsverteilung per Maximum-Likelihood und Prognose von µt+1 und σt+1, wobei weitere Innovationsparameter mitgeschätzt werden; zweitens ARMA–GARCH per Quasi-Maximum-Likelihood und danach die Innovationsverteilung aus den Residuen; drittens EWMA für σt+1 bei µt+1 = 0.
- Die dritte Strategie mit gaußschen Innovationen ist im Wesentlichen die RiskMetrics-Methode. Statt der Gauß-Annahme kann man die Verluste durch die EWMA-Volatilitätsschätzungen teilen und die Innovationsverteilung aus diesen Residuen schätzen.
- Für eine einzelne Aktie, einen Index oder eine Währung mit Positionswert Vt und Logrendite Xt+1 ist der linearisierte Verlust des nächsten Tages Lt+1 = −Vt Xt+1. Mit Vt = 1 für alle t ist Lt = −Xt der Prozess der negativen Logrenditen.
- Die bedingte Verteilungsfunktion des Verlusts ist F(l) = G((l − µt+1) / σt+1), mit G als Verteilungsfunktion der Innovationen. Die Risikomaße der bedingten Einperioden-Verlustverteilung reduzieren sich damit auf Quantil und Expected Shortfall von G.
- Für das Backtesting des Expected Shortfall der stetigen bedingten Verlustverteilung ist St+1 = (Lt+1 − ES^t_α) It+1 eine Martingaldifferenz mit bedingtem Erwartungswert null. Unter Annahme 4.28 ist St+1 = σt+1 (Zt+1 − ES_α(Z)) I{Zt+1 > q_α(Z)}.
- Die aus geschätztem Expected Shortfall, Verletzungsindikator und geschätzter Volatilität gebildeten Verletzungsresiduen sollen Mittel null haben und ein Wahrscheinlichkeitsatom der Größe α bei null tragen. Den Mittelwerttest der nichtverschwindenden Residuen liefert ein verteilungsfreier Bootstrap.
- Im DVEC erster Ordnung mit konstantem Mittel und multivariaten Student-t-Innovationen ist der Expected Shortfall des linearisierten Verlusts ES^t_α = −Vt w't µ + Vt mal der Quadratwurzel aus w't Σt+1 wt mal (ν−2)/ν, mal g_ν(t_ν^{−1}(α)) / (1−α), mal (ν + (t_ν^{−1}(α))²) / (ν−1). Die Notation ist die von Beispiel 2.19.
- Schätzungen von VaR und Expected Shortfall entstehen, indem µ, ν und Σt+1 durch Schätzungen ersetzt werden. Σt+1 berechnet man iterativ aus der DVEC-Rekursion mit Schätzungen von A0, A1 und B und einem Startwert Σ0.
- Unter skalierten t-Innovationen ist der linearisierte bedingte Verlust univariat t-verteilt, unter gaußschen Innovationen univariat normal. VaR und Expected Shortfall folgen dann aus den Rechnungen in den Beispielen 2.14, 2.18 und 2.19.
- Dieselbe bedingte Verlustverteilung lässt sich statt über die Momentformeln per Monte Carlo gewinnen, indem man den nächsten Risikofaktorwert viele Male mit den Schätzungen von µt+1 und Σt+1 simuliert.
- Proposition 6.9: Der Expected Shortfall ist ein kohärentes Risikomaß. Translationsinvarianz, positive Homogenität und Monotonie folgen aus der Darstellung ESα = 1/(1 − α) mal dem Integral der VaR-Quantile von α bis 1. Die Subadditivität folgt über die Darstellung als Grenzwert der Mittel oberer Ordnungsstatistiken.
- Für den Expected Shortfall wird der Wert der Summe zweier Verluste bei komonotonen Verlusten maximal. Er ist komonoton additiv, und wegen der Kohärenz liegt das Maß der Summe höchstens bei der Summe der Maße, also ist Komonotonie der schlimmste Fall. Dieselbe Eigenschaft hat die Klasse der spektralen Risikomaße.
- Bei elliptischen Risikofaktoren ist auch der VaR kohärent, und Komonotonie ist dann ebenfalls der schlimmste Fall. Für stetige Verlustverteilungen fällt E(L gegeben L > qα(L)) mit dem Expected Shortfall zusammen; Landsman und Valdez (2003) rechnen diese bedingte Erwartung für elliptische Portfolios explizit aus.
- Expected Shortfall wurde unabhängig von Rockafellar und Uryasev (2000, 2002) unter dem Namen Conditional Value-at-Risk untersucht. Diese Arbeiten zeigen, dass er sich als Wert eines konvexen Optimierungsproblems ergibt. Unterschiedliche bestehende Begriffe von Expected Shortfall erörtern Acerbi und Tasche (2002).
- Der Euler-Beitrag des Expected Shortfall ist ACi = E(Li gegeben L ≥ VaRα(L)). Er heißt Expected-Shortfall-Beitrag der Anlage oder Geschäftslinie i und gilt in der Praxis gegenüber dem Kovarianzprinzip und den VaR-Beiträgen als vorzugswürdig.
- Die Herleitung schreibt den Expected Shortfall als Integral der VaR-Quantile von α bis 1, geteilt durch 1 − α, leitet unter dem Integral ab und nutzt, dass die Dichte streng positiv und die Quantilfunktion damit differenzierbar ist. Die partielle Ableitung nach dem Gewicht ist 1/(1 − α) mal E(Li mal der Indikator, dass L(λ) mindestens das α-Quantil ist).
- Für den Expected Shortfall ist Komonotonie der schlimmste Fall der Summe, weil er komonoton additiv und kohärent ist. Dieselbe Eigenschaft haben die spektralen Risikomaße. Trugschluss 3, der schlimmste aggregierte VaR liege bei maximaler Korrelation, entfällt für diese Maße.
- Bei elliptischen, um null zentrierten Verlusten liefert eine Euler-Allokation auf Basis des Expected Shortfall dieselben relativen Kapitalanteile wie Standardabweichung oder VaR: das Verhältnis ist das Verhältnis der Zeilensummen der Kovarianzmatrix.
- Für Kreditrisikomanagement und die Bepreisung von Krediten sind Expected Shortfall und seine Beiträge oft eine vernünftige Wahl. Kalkbrener, Lotter und Overbeck (2004) sowie Merino und Nyfeler (2003) argumentieren stark dafür.
- Pfeifer (2004) zeigt an Beispielen der Nichtleben-Versicherung, dass Expected Shortfall als Maß und die Expected-Shortfall-Beiträge als Allokation ernsthafte Mängel haben können. Seltene Extremereignisse können zu absurden Kapitalallokationen führen.
- Ist die Exzessverteilung über einer hohen Schwelle u eine verallgemeinerte Pareto-Verteilung und ist ξ < 1, dann ist der Expected Shortfall ESα = VaRα / (1 − ξ) + (β − ξu) / (1 − ξ).
- Derselbe Expected Shortfall ergibt sich als ESα = VaRα + e(VaRα): die Exzesse über VaRα sind verallgemeinert Pareto mit demselben ξ und der Skala β + ξ(VaRα − u), und e(VaRα) ist deren mittlere Exzesshöhe.
- Für α gegen 1 gilt der Grenzwert von ESα / VaRα gleich 1 / (1 − ξ), wenn ξ ≥ 0, und gleich 1, wenn ξ < 0. Der Formparameter ξ legt das Verhältnis der beiden Risikomaße weit im Rand fest.
- In der Schätzung werden ξ und β durch die angepasste verallgemeinerte Pareto-Verteilung ersetzt und die Schwanzwahrscheinlichkeit über u durch Nu / n. Die Formeln für den Expected Shortfall gelten für α ≥ 1 − Nu / n.
- Konfidenzintervalle für diese Schätzung berücksichtigen die Unsicherheit in den Schätzern von ξ und β und vernachlässigen die Unsicherheit von Nu / n als Schätzer der Schwanzwahrscheinlichkeit über u.
- Für die wöchentlichen prozentualen AT&T-Verluste, Schwelle u = 2,75 %, sind Punktschätzung und 95-Prozent-Konfidenzintervall des 99-Prozent-Expected-Shortfall 17,0 % und (12,7; 33,6).
- Das Verhältnis der AT&T-Punktschätzungen 17 / 11,7 ist ungefähr 1,45 und damit größer als das asymptotische Verhältnis (1 − ξ̂) hoch −1 = 1,29. Der zweite Term der Expected-Shortfall-Formel ist auf endlichem Niveau eine nicht vernachlässigbare positive Größe.
- Bei den AT&T-Wochenverlusten zeigt der 99-Prozent-Expected-Shortfall über Schwellen mit 20 bis 150 Überschreitungen eine mäßige Variabilität, die im Wesentlichen der Variabilität der ξ-Schätzung folgt.
- Im bedingten Extremwertansatz für eine streng stationäre Verlustreihe Lt = μt + σt Zt, mit Ft−1-messbaren μt und σt und iid Innovationen Zt, ist der bedingte Expected Shortfall zum Niveau α gleich μ von t+1 plus σ von t+1 mal dem Expected Shortfall der Innovation zum Niveau α.
- Der Expected Shortfall der Innovation wird geschätzt, indem die Pareto-Formeln für Value at Risk und Expected Shortfall auf die Residuen einer zuvor angepassten Volatilitätsgleichung angewendet werden, weil die Innovationen selbst nicht beobachtet werden.
- McNeil und Frey (2000) zeigen, dass dieser bedingte Ansatz sehr gute Schätzungen des bedingten Expected Shortfall liefert. Im zugehörigen Beispiel ist der Stichprobenumfang n = 1000, und die Schwelle wird stets so gelegt, dass 100 Überschreitungen vorliegen.
- Aus dem Hill-Ansatz für regulär variierende Ränder lässt sich ebenfalls ein Schätzer des Expected Shortfall bilden.
- Selbstanregende Peaks-over-Threshold-Modelle liefern einen bedingten Expected Shortfall. Die bedingte Verteilung der Exzesse über dem bedingten Value at Risk, gegeben die Information bis t, ist eine verallgemeinerte Pareto-Verteilung mit Formparameter ξ und Skala β + α v*(t+) + ξ mal (dieses Value-at-Risk-Niveau minus u).
- Im Modell mit vorhersagbaren Marken ist der bedingte Value at Risk, sofern τ + ψ v*(t+) größer als 1 − α ist und das Niveau mindestens u beträgt, gleich u plus (β + α v*(t+)) / ξ mal (((1 − α) / (τ + ψ v*(t+))) hoch −ξ minus 1). Der bedingte Expected Shortfall folgt aus der Pareto-Verteilung der Exzesse über diesem Niveau.
- Der bedingte Erwartungswert der Exzessverteilung über der Schwelle ist (β + α v*(t)) / (1 − ξ). Er ist wie die bedingte Überschreitungsintensität eine affine Funktion der Selbstanregungsfunktion v*(t).
- Für die 200 täglichen S&P-Verluste über 1,5 % verbessert ein Modell mit vorhersagbaren Marken die Log-Likelihood von −783,4 auf −779,3 bei einem zusätzlichen Parameter α. Der Likelihood-Ratio-Test hat den p-Wert 0,004.
- Für ein Kreditportfolio mit Verlust L = Σ Li und bedingt auf den Faktorvektor unabhängigen Einzelverlusten sind der Expected Shortfall und die Expected-Shortfall-Beiträge zum Niveau α die bedingten Erwartungen E(L | L ≥ qα(L)) und E(Li | L ≥ qα(L)).
- Bei α = 0,99 führen nur 1 Prozent der gewöhnlichen Monte-Carlo-Züge zu einem Verlust über dem 99-Prozent-Quantil. Der Schätzer, der nur über diese Züge mittelt, ist instabil und stark variabel, sofern die Zahl der Simulationen nicht sehr groß ist.
- Eine Importance-Sampling-Verteilung, die für die Überschreitungswahrscheinlichkeit P(L ≥ c) mit c nahe am Quantil gut ist, liefert auch eine erhebliche Varianzreduktion für den Expected Shortfall und die Beiträge der Einzelpositionen.
- Im Integral des Importance Sampling entspricht die Expected-Shortfall-Rechnung einer Funktion der Form h(x) = x mal dem Indikator, dass x mindestens c ist.
- Als Alternative zur Simulation gibt es analytische Näherungen der Verlustverteilungen. Sattelpunkt-Näherungen behandeln Martin, Thompson und Browne (2001) sowie Gordy (2002).
- Das ökonomische Kapital des gesamten Kreditportfolios wird üblicherweise bestimmt, indem ein Risikomaß wie der Value at Risk oder der Expected Shortfall auf den Unexpected Loss angewendet wird, also auf den Verlust minus seinem Erwartungswert.
- Der erwartete Verlust selbst wird dem Kreditnehmer nach der versicherungsmathematischen Preisformel direkt berechnet und nicht über das ökonomische Kapital gepuffert.
- Die Zuteilung des gesamten ökonomischen Kapitals auf die einzelnen Kredite erfolgt mit einem Allokationsprinzip wie den Beiträgen der Standardabweichung oder den Expected-Shortfall-Beiträgen.
- Der Expected Shortfall ist das Standardrisikomaß unter den Solvency-2-Leitlinien.
- Risikomaße wie der Expected Shortfall, Definition 2.15, wurden in der Versicherungsliteratur systematisch untersucht.
- Im fortgeschrittenen Messansatz für operationelles Risiko sind erwartete und unerwartete Verluste zu berücksichtigen; die Schätzung des Risikomaßes darf nicht durch Abzug eines erwarteten Verlustbetrags verringert werden.
- Das Regulierungskapital ist das Risikomaß des Jahresverlusts Lt zum Niveau α. Als Risikomaß werden Value at Risk oder Expected Shortfall genannt; α liegt typischerweise im von der lokalen Aufsicht vorgegebenen Bereich 0,99 bis 0,999.
- Für jedes kohärente Risikomaß ist die Summe der Risikomaße über die acht Geschäftsfelder eine obere Schranke für das Gesamtrisiko des Jahresverlusts.
- Maße auf unteren partiellen Momenten wie CVaR (Rockafellar und Uryasev 2000) und konvexe Risikomaße auf Zielverletzungen (Carino und Ziemba 1998; Rockafellar und Ziemba 2000) sollen die Unempfindlichkeit des VaR gegen sehr große Verluste mit kleiner Wahrscheinlichkeit beheben.
- Die Sensitivität von Erwartungswertmaßen, darunter der Mittelwert und CVaR, gegenüber Fehlern in der geschätzten Renditeverteilung ist viel größer als die von Quantilmaßen wie Median und VaR.
- Bei geometrischer Brownscher Bewegung in stetiger Zeit ist Fractional Kelly optimal für Conditional Value at Risk, wenn die Renditen in den VaR-Rändern linear bestraft werden, ebenso wie für VaR.
- MacLean, Zhao und Ziemba (2009) ergänzen die Pfadnebenbedingung um eine konvexe Strafe für die Unterschreitung.
- Das incomplete mean zum Horizont T und zum Perzentil α ist der partielle Erwartungswert im unteren α-Perzentil der Vermögensverteilung, wobei die Wahrscheinlichkeit, dass das Endvermögen unter der zugehörigen Schwelle liegt, gleich α ist.
- Es hat dieselbe inakzeptable Menge wie das VaR und misst den erwarteten Verlust auf dieser Menge. Damit ist es ein strengeres Risikomaß als das VaR.
- VaR und periodenweiser Drawdown sind unempfindlich gegen große Verluste kleiner Wahrscheinlichkeit. Deren Kontrolle verlangt die Bedingung der Verletzungen des unteren partiellen Mittels oder ein konvexes Risikomaß, das größere Verletzungen progressiv bestraft.

## Funktionsweise

- Ist die Logrendite bedingt N(μt, σ zum Quadrat von t), gilt ESq = μt plus [f(xq) / p] mal σt, wobei q = 1 minus p und xq das q-Quantil der Standardnormalverteilung ist.
- Für p = 0,01 wird daraus μt plus 2,6652 σt.
- Der empirische Expected Shortfall ist der Mittelwert aller Stichprobenwerte, die über dem empirischen Quantil x Dach q liegen.
- Für die verallgemeinerte Pareto-Verteilung mit 0 < ξ < 1 ist ESq = VaRq / (1 minus ξ) plus [ψ(η) minus ξ η] / (1 minus ξ).
- Der bedingte Exzess über den VaR ist [ψ(η) plus ξ mal (VaRq minus η)] geteilt durch (1 minus ξ).

## Voraussetzungen


## Anwendung im Trading

- In der Definition des Zielkapitals unter Solvency 2 wird der Expected Shortfall über eine Haltedauer als Risikomaß verwendet und nicht der Value at Risk; das spiegelt die Erfahrung der Aktuare mit schiefen und schwerschwänzigen Auszahlungsfunktionen.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Für die negativen täglichen IBM-Logrenditen, in Prozent gerechnet, ist bei p = 0,01 das empirische Quantil 3,630 und der Expected Shortfall 5,097.
- Für die negativen IBM-Tageslogrenditen bei Schwelle 2,5 Prozent liefert riskmeasures der GPD die Expected Shortfalls 0,03162619, 0,05075390 und 0,09699565 zu den Wahrscheinlichkeiten 0,95, 0,99 und 0,999.
- Auf eine Position von 10 Millionen Dollar sind das 316.272 Dollar bei Schwanzwahrscheinlichkeit 0,05 und 507.576 Dollar bei 0,01.
- Dieselben Shortfalls aus dem pot-Befehl lauten 0,03162728, 0,05075740 und 0,09699513 zu denselben drei Wahrscheinlichkeiten.
- In der einfachen Abbildung ist der 95-Prozent-Expected-Shortfall 4,9 mindestens doppelt so groß wie der 95-Prozent-VaR von 2,2.
- Bei einer Aktienposition vom Wert 10 000, Tagesrenditen mit Mittel null und Standardabweichung 0,2/√250, also 20 Prozent Jahresvolatilität, und einer auf dieselbe Standardabweichung skalierten t-Verteilung mit 4 Freiheitsgraden sieht das Normalmodell beim VaR zu 95 und 97,5 Prozent mindestens so riskant aus wie das t-Modell. Erst oberhalb von 99 Prozent zeigt sich das höhere Randrisiko der t-Verteilung im VaR. Der Expected Shortfall zeigt es schon bei niedrigerem α.
- Ein bloßes Ausweichen auf 99 Prozent beim VaR behebt diesen Mangel nicht, weil es andere Beispiele gibt, in denen das höhere Risiko erst jenseits von 99 Prozent sichtbar wird.
- Dieselben Verluste ergeben bei α gleich 0,90, 0,95, 0,975, 0,99 und 0,995 die VaR-Werte 162,1, 208,1, 247,9, 294,3 und 325,8 im Normalmodell sowie 137,1, 190,7, 248,3, 335,1 und 411,8 im t-Modell. Die Expected-Shortfall-Werte sind 222,0, 260,9, 295,7, 337,2 und 365,8 beziehungsweise 223,4, 286,3, 356,7, 465,8 und 563,5.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 1–20 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-001-p001-p020|S. 1–20]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-002-p020-p039|S. 20–39]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-020-p362-p381|S. 362–381]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-021-p381-p400|S. 381–400]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 20–39 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-002-p020-p039|S. 20–39]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 172–191 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-010-p172-p191|S. 172–191]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-011-p191-p210|S. 191–210]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 248–267 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-014-p248-p267|S. 248–267]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 267–286 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-015-p267-p286|S. 267–286]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-016-p286-p305|S. 286–305]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 305–324 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-017-p305-p324|S. 305–324]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 324–343 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-018-p324-p343|S. 324–343]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 381–400 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-021-p381-p400|S. 381–400]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 419–438 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-023-p419-p438|S. 419–438]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-016-p286-p305|S. 286–305]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]

## Verwandte Themen

- Das kohärente Prämienprinzip von Fischer (2003) auf dem Raum Lp, p > 1, setzt für α in [0, 1) das Maß gleich E(L) plus α mal der Lp-Norm des positiven Teils von L − E(L). Der Zuschlag ist α mal (Integral ab E(L) von (l − E(L)) hoch p dF(l)) hoch 1/p. Höhere α und p machen das Maß konservativer. Die Subadditivität folgt aus (X + Y)+ ≤ X+ + Y+ und der Minkowski-Ungleichung.
