---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Statistik"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Kovarianz


## Kurzdefinition

- Eine nicht singuläre Kovarianzmatrix der Größe N braucht mindestens halb so viele unabhängige und identisch verteilte Beobachtungen, wie das Produkt aus N und N plus 1.
- Die Kovarianzmatrix eines Zufallsvektors X ist Cov(X) = E[(X − µx)(X − µx)′], sofern die beteiligten Erwartungen existieren.
- Die Lag-ℓ-Autokovarianz einer Rendite ist γℓ = Cov(rt, rt−ℓ). Es gilt γ0 = Var(rt) und γ−ℓ = γℓ.
- Die Lag-l-Autokovarianz einer Renditereihe ist γl gleich Cov(rt, rt−l); für die lineare Reihe gilt γl gleich σa zum Quadrat mal der Summe von j gleich 0 bis unendlich von ψj mal ψ(j plus l).
- Eine k-dimensionale Reihe rt ist schwach stationär, wenn die ersten und zweiten Momente zeitlich unveränderlich sind; Mittelwertvektor und Kovarianzmatrix sind dann konstant.
- Der Mittelwert ist μ gleich E(rt), die gleichzeitige Kovarianzmatrix Γ0 gleich E[(rt minus μ)(rt minus μ)′]. Das i-te Diagonalelement ist die Varianz von rit, das Element (i, j) die Kovarianz zwischen rit und rjt.
- Im VAR(1) ist {at} eine Folge seriell unkorrelierter Zufallsvektoren mit Mittel 0 und Kovarianzmatrix Σ. Σ muss positiv definit sein, sonst lässt sich die Dimension von rt reduzieren. Oft wird at als multivariat normal angenommen.
- Die Kovarianz misst die Neigung von Portfolio- und Benchmarkrenditen, sich gemeinsam zu bewegen: Summe von (rPi minus r quer P) mal (bi minus b quer), geteilt durch n.

## Kernaussagen

- Quadratische Programmierung verlangt die Inverse einer positiv definiten Kovarianzmatrix, also lauter positive Eigenwerte.
- Die Inversion ist fehleranfällig, wenn die Matrix numerisch schlecht konditioniert ist.
- Für eine invertierbare Matrix der Größe 50 braucht man mindestens fünf Jahre täglicher IID-Daten.
- Eine größere Matrix verschärft das Problem, weil jeder Kovarianzkoeffizient mit weniger Freiheitsgraden geschätzt wird.
- Hierarchical Risk Parity nutzt die Kovarianzmatrix, ohne Invertierbarkeit oder positive Definitheit zu verlangen, und rechnet auch auf einer singulären Matrix.
- Eine Matrix der Größe N entspricht einem vollständigen Graphen mit halb so vielen Kanten, wie das Produkt aus N und N minus 1.
- Eine Kovarianzmatrix von 50 mal 50 hat 50 Knoten und 1225 Kanten.
- Die Wurzel der Instabilität quadratischer Optimierer ist die verlangte Inversion der Kovarianzmatrix.
- Q(t) ist die Varianz des Prognosefehlers der beobachtbaren Variable, gebildet als x transponiert mal R mal x plus Ve, und ist von der Kovarianz der verborgenen Variable zu unterscheiden.
- R(t|t minus 1) ist die Kovarianz des Fehlers der verborgenen Variable, cov(β(t) minus β-Dach(t|t minus 1)), und eine 2-mal-2-Matrix, weil β aus Mittel des Spreads und Hedge Ratio besteht. R(t|t) ist die Kovarianz nach dem Update.
- Vω, die Kovarianz des Zustandsrauschens, wird als δ/(1 minus δ) mal der Einheitsmatrix gesetzt. Ve, die Varianz des Messrauschens, ist im Beispiel 0,001. Die Zustandskovarianz-Prognose addiert Vω.
- Im Modell mit einem einzelnen Mittelpreis ist R die Varianz des Fehlers dieses Mittels. Q(t) ist Var(m(t)) plus Ve, und das Varianz-Update lautet R(t|t) = (1 minus K(t)) mal R(t|t minus 1), mit K(t) = R(t|t minus 1) / (R(t|t minus 1) + Ve).
- Die Kelly-Formel für mehrere Portfolios setzt den Hebelvektor F gleich der Inversen der Kovarianzmatrix C der Portfoliorenditen mal dem Vektor M der mittleren Excess Returns.
- Bei risikofreiem Zins null ist die annualisierte zusammengesetzte Wachstumsrate bei diesen optimalen Hebeln g gleich F transponiert mal C mal F geteilt durch 2.
- Im Beispiel ist die Korrelation der beiden Strategierenditen null, und daraus folgen Kelly-Hebel von 4,4 und 4,9 bei annualisierten Überschussrenditen von 30 und 60 Prozent und Volatilitäten von 26 und 35 Prozent.
- In der Finanzliteratur wird für den Vektor der Logrenditen rt oft die multivariate Normalverteilung verwendet.
- Wie die bedingte Kovarianzmatrix von rt sich über die Zeit entwickelt, ist zusammen mit dem bedingten Erwartungswert der Hauptgegenstand der Kapitel 8 und 10.
- Unter schwacher Stationarität ist die Varianz von rt gleich der Varianz von rt−l, deshalb ist die Lag-l-Autokorrelation die Autokovarianz geteilt durch γ0.
- Für ein schwach stationäres AR(1) gilt γ0 gleich σa zum Quadrat geteilt durch (1 minus phi1 zum Quadrat) und γl gleich phi1 mal γ(l−1) für l größer als 0, sofern phi1 zum Quadrat kleiner als 1 ist.
- Die Momentengleichung eines stationären AR(2) lautet γl gleich phi1 mal γ(l−1) plus phi2 mal γ(l−2) für l größer als 0.
- Beim AR(1) ist die Kovarianz zwischen rt−1 und dem Schock at gleich null, weil rt−1 vor t liegt und at von keiner vergangenen Information abhängt; ebenso ist der Erwartungswert von (rt minus µ) mal a(t plus 1) gleich null.
- Für ein MA(1) mit Konstante null gilt die Lag-1-Autokovarianz γ1 gleich minus θ1 mal σa zum Quadrat, und γl gleich 0 für jedes l größer als 1; at und a(t−1) sind unkorreliert.
- Für ein ARMA(1,1) mit Konstante null gilt γ1 minus phi1 mal γ0 gleich minus θ1 mal σa zum Quadrat, anders als beim reinen AR(1), wo diese Differenz null ist.
- Für jedes l größer als 1 gilt beim ARMA(1,1) γl minus phi1 mal γ(l−1) gleich 0, identisch zum AR(1).
- Multipliziert man das ARMA(1,1) mit at und bildet den Erwartungswert, ist E(rt mal at) gleich σa zum Quadrat.
- In der Varianzherleitung des ARMA(1,1) sind rt−1 und at unkorreliert.
- Für das multiplikative saisonale Modell wt gleich (1 minus θ B) mal (1 minus Θ B hoch s) mal at, mit wt als regulär und saisonal differenzierter Reihe, ist der Erwartungswert null und die Varianz (1 plus θ zum Quadrat) mal (1 plus Θ zum Quadrat) mal σa zum Quadrat.
- Die Kovarianz von wt und wt−1 ist minus θ mal (1 plus Θ zum Quadrat) mal σa zum Quadrat, die von wt und wt−(s−1) sowie von wt und wt−(s+1) ist θ mal Θ mal σa zum Quadrat, und die von wt und wt−s ist minus Θ mal (1 plus θ zum Quadrat) mal σa zum Quadrat.
- Für alle anderen positiven Lags außer 0, 1, s minus 1, s und s plus 1 ist die Kovarianz null.
- Daraus folgen ρ1 gleich minus θ geteilt durch (1 plus θ zum Quadrat), ρs gleich minus Θ geteilt durch (1 plus Θ zum Quadrat) und die Autokorrelation an s minus 1 und s plus 1 gleich dem Produkt dieser beiden Werte.
- Der Kleinste-Quadrate-Schätzer der Kovarianz von beta Dach ist sigma e quadrat mal der Inversen von Summe xt xt Strich und wird inkonsistent, sobald die Fehler seriell korreliert oder bedingt heteroskedastisch sind.
- Der White-Schätzer ist die Sandwich-Form aus der Inversen von Summe xt xt Strich, der Mitte Summe e Dach t quadrat mal xt xt Strich und noch einmal derselben Inversen.
- Der Newey-West-Schätzer ergänzt diese Mitte um gewichtete Kreuzprodukte der Lags bis zu einer Trunkierung ell; die Bartlett-Gewichte sind wj gleich 1 minus j durch (ell plus 1).
- Newey und West schlagen für ell den ganzzahligen Teil von 4 mal (T durch 100) hoch 2/9 vor; der Schätzer ist eine nichtparametrische Schätzung der Kovarianzmatrix von Summe e Dach t mal xt.
- Bei der Regression der wöchentlichen Dreijahres- auf die Einjahresänderung bleibt der Koeffizient 0,7919, sein Standardfehler steigt von 0,0073 auf 0,0163 mit White und auf 0,0198 mit Newey-West, der t-Quotient fällt von 107,91 auf 48,44 und 39,92.
- Ist die Zahl der Regressoren größer als 1, lässt sich die White-Varianz eines einzelnen Koeffizienten über eine Hilfsregression dieses Regressors auf die übrigen gewinnen: Zähler ist die Summe aus residualem Fehlerquadrat mal quadriertem Hilfsresiduum, Nenner das Quadrat der Summe der quadrierten Hilfsresiduen.
- Die Hilfsregression erzeugt Orthogonalität zwischen ihrem Residuum und den übrigen Regressoren, damit sich die White-Formel vereinfacht.
- Die bedingte Varianz der Monats-Logrendite ist, sofern die Momente existieren, die Summe der bedingten Tagesvarianzen plus das Zweifache aller bedingten Kovarianzen zwischen den Tagen des Monats.
- Im CHARMA-Modell ist Ω die symmetrische, nichtnegativ definite Kovarianzmatrix der zufälligen Koeffizienten. Für das Element gilt ω_{ij} = ω_{ji}. Die bedingte Varianz enthält die Kreuzprodukte a_{t−i}a_{t−j}.
- Für die monatlichen S&P-500-Überschussrenditen lautet die geschätzte 2×2-Matrix, Standardfehler in Klammern, ω_{11} = 0,1417 (0,0333), ω_{12} = ω_{21} = −0,0594 (0,0365) und ω_{22} = 0,3081 (0,0340).
- Im CHARMA mit drei Lags, wobei δ_{3t} mit den ersten beiden Koeffizienten unkorreliert ist, sind die Diagonalelemente 0,1212 (0,0355), 0,1913 (0,0254) und 0,2988 (0,0420), das Kreuzglied der ersten beiden Lags ist −0,0622 (0,0283).
- Sind die Tagesrenditen weißes Rauschen, fallen die Kovarianzen in der Monatsvarianz weg. Folgen sie einem MA(1), bleibt der Term 2(n−1) Cov(r_{t,1}, r_{t,2}).
- Bei nichtsynchronem Handel mit Nicht-Handels-Wahrscheinlichkeit π gilt Var(r^o_t) = σ² + 2π μ² / (1−π), also eine größere Varianz als die der wahren iid-Rendite, sobald π > 0 und μ ungleich null ist.
- Die Autokovarianz der beobachteten Rendite ist Cov(r^o_t, r^o_{t−1}) = −π μ² und Cov(r^o_t, r^o_{t−j}) = −μ² π^j für j ≥ 1.
- Im Roll-Modell ohne Änderung des fundamentalen Preises ist Var(ΔP_t) = S²/2, Cov(ΔP_t, ΔP_{t−1}) = −S²/4 und Cov(ΔP_t, ΔP_{t−j}) = 0 für j > 1.
- Folgt der fundamentale Preis einem Random Walk mit Varianz σ², wird Var(ΔP_t) = σ² + S²/2, während die Autokovarianzen dieselben bleiben.
- Der Auftragsindikator erfüllt Var(I_t) = 1 und E(I_t) = 0.
- Die VaR-Formel für mehrere Positionen folgt aus der Annahme einer gemeinsamen multivariaten Normalverteilung der Logrenditen mit Mittelwert null und Kovarianzmatrix Σ t+1.
- Unter dieser Annahme ist die Logrendite des Portfolios normalverteilt mit Mittelwert null und endlicher Varianz.
- Die Lag-ℓ-Kreuzkovarianz ist Γℓ gleich E[(rt minus μ)(rt minus ℓ minus μ)′]; das Element (i, j) ist die Kovarianz zwischen rit und rj,t minus ℓ. Bei schwacher Stationarität hängt Γℓ von ℓ ab und nicht vom Zeitpunkt t.
- Es gilt Γij(ℓ) gleich Γji(minus ℓ) und damit Γℓ gleich der Transponierten von Γ mit Index minus ℓ.
- Cov(at, rt minus ℓ) ist für alle ℓ größer als 0 gleich 0, und Cov(rt, at) gleich Σ.
- Die Kovarianzmatrix eines stationären VAR(1) ist die unendliche Summe von Φ hoch i mal Σ mal (Φ hoch i)′, mit Φ hoch 0 gleich der Einheitsmatrix.
- Die Lag-ℓ-Kreuzkovarianz eines VAR(1) erfüllt Γℓ gleich Φ mal Γ mit Index ℓ minus 1 für ℓ größer als 0, und damit Γℓ gleich Φ hoch ℓ mal Γ0.
- Für ein VAR(p) lauten die Momentengleichungen, die multivariate Yule-Walker-Gleichung: Γℓ gleich Φ1 Γ mit Index ℓ minus 1 plus bis plus Φp Γ mit Index ℓ minus p, für ℓ größer als 0. Außerdem ist Cov(rt, at) gleich Σ und Cov(rt minus ℓ, at) gleich 0 für ℓ größer als 0.
- Für einen VMA(q) ist Cov(rt, at) gleich Σ. Die gleichzeitige Kovarianz ist Σ plus Θ1 Σ Θ1′ plus bis plus Θq Σ Θq′. Für ℓ größer als q ist Γℓ gleich 0. Für 1 ≤ ℓ ≤ q ist Γℓ die Summe von j gleich ℓ bis q von Θj Σ Θ′ mit Index j minus ℓ, wobei Θ0 gleich minus I gesetzt wird.
- Ein VMA(q) ist schwach stationär, sobald die Kovarianzmatrix Σ von at existiert.
- Die Cholesky-Zerlegung schreibt Σ gleich L G L′ mit G diagonal und Einsen auf der Diagonale von L. Für bt gleich L hoch minus 1 mal at ist Cov(bt) gleich G, die Komponenten sind also unkorreliert. Die orthogonalen Innovationen lassen sich zusätzlich auf Varianz 1 normieren.
- Ein k-dimensionaler Vektor folgt einer multivariaten Normalverteilung Nk(μ, Σ), wenn Σ positiv definit ist und die Dichte den Faktor |Σ| hoch −1/2 sowie die quadratische Form (x − μ)′ Σ hoch −1 (x − μ) enthält.
- Jede von null verschiedene Linearkombination c′x ist univariat normal mit Varianz c′Σc. Die Randverteilung eines Teilvektors xi ist normal mit Kovarianzblock Σii. Der Kreuzblock Σ12 ist genau dann null, wenn die beiden Teilvektoren unabhängig sind.
- Die bedingte Kovarianz von x1 gegeben x2 = b ist Σ11 − Σ12 Σ22 hoch −1 Σ21.
- Eine symmetrische positiv definite Matrix A besitzt eine Cholesky-Zerlegung A = L G L′ mit unterer Dreiecksmatrix L, Einsen auf der Diagonale, und positiver Diagonalmatrix G. Damit gilt L hoch −1 A (L hoch −1)′ = G.
- Für eine symmetrische k×k-Matrix stapelt vech die Elemente auf und unter der Hauptdiagonalen; die Dimension von vech(A) ist k(k + 1)/2.
- Im Faktormodell ist die Kovarianz der Renditen Cov(rt) = β Σf β′ + D, mit der Faktorkovarianz Σf und der diagonalen Matrix D der spezifischen Varianzen.
- Unter dem BARRA-Ansatz ist die Kovarianz der Überschussrenditen β Σ̂f β′ + D̂g. Σ̂f ist die Stichprobenkovarianz der verallgemeinert geschätzten Faktorrealisationen mit Teiler T−1.
- Für eine Kovarianzmatrix Σ ist das globale Minimum-Varianz-Portfolio das ω, das ω′Σω unter ω′1 = 1 minimiert. Die Lösung ist ω = Σ hoch −1 1, geteilt durch 1′ Σ hoch −1 1.
- Die Stichprobenkovarianz bei schwacher Stationarität ist die Summe von (rt − Mittel)(rt − Mittel)′ über t = 1 bis T, geteilt durch T−1. Die Stichprobenkorrelation entsteht durch Standardisierung mit der Diagonale der Stichprobenstandardabweichungen. Unter Regularitätsbedingungen sind beide Schätzer konsistent.
- Weil die Kovarianzmatrix nichtnegativ definit ist, besitzt sie eine Spektralzerlegung mit Eigenwerten λ1 ≥ … ≥ λk ≥ 0. Die Varianz der i-ten Hauptkomponente ist λi, und die Summe der Komponentenvarianzen gleich der Spur gleich der Summe der Eigenwerte.
- Im orthogonalen Faktormodell ist die Kovarianzmatrix der Renditen gleich ββ′ plus der diagonalen Matrix D der spezifischen Varianzen.
- Nicht jede Kovarianzmatrix besitzt eine orthogonale Faktordarstellung.
- Der Approximationsfehler der Hauptkomponenten-Faktorlösung, gemessen als Summe der quadrierten Elemente von geschätzter Kovarianz minus (β̂β̂′ plus D̂), ist höchstens die Summe der Quadrate der weggelassenen Eigenwerte.
- Die bedingte Kovarianzmatrix einer k-dimensionalen Renditereihe enthält k mal (k plus 1) durch 2 Größen. Bei fünf Assets sind das 15 bedingte Varianzen und Kovarianzen.
- Die asymptotische Hauptkomponentenanalyse untersucht die T-mal-T-Matrix (1 durch k) mal (R minus Einsvektor mal Mittelvektor′) mal deren Transponierte, statt die übliche Asset-Kovarianzmatrix zu invertieren.
- Die verfeinerte Schätzung bildet aus den OLS-Residuenvarianzen der einzelnen Assets eine Diagonalmatrix, skaliert die Renditen mit deren inverser Wurzel und wiederholt die Eigenanalyse der daraus gebildeten T-mal-T-Kovarianz.
- Am Prognoseursprung 888 ist die Ein-Schritt-Prognose der bedingten Kovarianz von IBM und S&P 500 im konstanten Modell die Matrix mit Diagonale 71,09 und 17,79 und Nebeneintrag 21,83. Im logistischen Modell lautet sie 75,15 und 24,70 auf der Diagonale und 23,48 daneben. Im Cholesky-Modell lautet sie 73,45 und 17,87 auf der Diagonale und 7,34 daneben. Die Varianzprognosen bleiben ähnlich, die Kovarianz des Cholesky-Modells ist deutlich kleiner.
- Engle modelliert nicht die Korrelation direkt, sondern die positiv definite Matrix Qt gleich (1 minus θ1 minus θ2) mal der unbedingten Kovarianz der standardisierten Innovationen plus θ1 mal ihrem vorherigen äußeren Produkt plus θ2 mal der vorherigen Qt, und normiert danach zur Korrelationsmatrix.
- Die Hauptkomponentenanalyse der Kovarianz der Innovationen von IBM und S&P 500 liefert die Eigenwerte 63,373 und 13,489. Der erste erklärt 82,2 Prozent der verallgemeinerten Varianz. Direkt auf den Renditen sind die Eigenwerte 63,625 und 13,513, und der erste erklärt etwa 82,5 Prozent. Der Effekt der bedingten Mittelgleichungen auf diese Zerlegung ist vernachlässigbar.
- Im dreidimensionalen Cholesky-Modell hängt die bedingte Varianz des S&P 500 nicht von den vergangenen Varianzen von Cisco oder Intel ab. Die bedingten Varianzen von Cisco und Intel hängen über die inverse Cholesky-Transformation von der vergangenen Marktvarianz ab.
- Die rollierende Kovarianzschätzung der vier Tagesrenditen von Euro, Yen, IBM und Dell verwendet ein Fenster von 69 Handelstagen.
- Im lokalen Trendmodell ist die bedingte Kovarianz von Zustand μt und Ein-Schritt-Fehler vt gegeben Ft minus 1 gleich der Zustandsprognosevarianz Σt|t minus 1.
- Bedingt auf Ft minus 1 ist das Paar (μt, vt) normal mit Kovarianzmatrix, deren erste Zeile und erste Spalte jeweils Σt|t minus 1 enthalten und deren rechtes unteres Element Vt ist.
- Für die erste Differenz wt gleich (1 minus B) yt ist Cov(wt, wt minus 1) gleich minus σ²e, und Cov(wt, wt minus j) ist 0 für jedes j größer 1.
- Der Kreuzterm im Gesamt-VaR zweier Positionen ist 2 ρ mal VaR1 mal VaR2. Für Cisco und Intel beträgt die verwendete Korrelation je nach Modell 0,473, 0,475 oder prognostiziert 0,345.
- Die PCA des Faktor-Volatilitätsmodells läuft auf der Kovarianzmatrix der Innovationen beziehungsweise der Renditen. Die Eigenwerte der Innovationen sind 63,373 und 13,489, die der Renditen 63,625 und 13,513.
- Der Kalman-Filter liefert eine Cholesky-Zerlegung der Kovarianzmatrix von y: K mal Cov(y) mal K′ ist die Diagonalmatrix der Varianzen V1 bis VT.
- Für den Zustandsfehler xt gilt Cov(xt, vt) gleich Σt|t minus 1, Cov(xt, vt plus 1) gleich Σt|t minus 1 mal Lt, und Cov(xt, vT) gleich Σt|t minus 1 mal dem Produkt der Lj von j gleich t bis T minus 1.
- Im allgemeinen Modell sind Qt und Ht positiv definite Kovarianzmatrizen der Zustandsinnovation und des Messfehlers. Die Kovarianz von ut ist blockdiagonal aus Rt Qt Rt′ und Ht.
- Im zeitvariablen CAPM ist die Kovarianz der Zustandsinnovation diagonal mit den Einträgen σ²η und σ²ε, und die Kovarianz des dreidimensionalen Störvektors (ηt, εt, et) ist diagonal mit σ²η, σ²ε und σ²e.
- Die Kovarianz des Ein-Schritt-Prognosefehlers ist Vt gleich Zt mal Σt|t minus 1 mal Zt′ plus Ht. Sie wird als invertierbar vorausgesetzt, weil Ht invertierbar ist.
- Die geglättete Zustandskovarianz ist Σt|T gleich Σt|t minus 1 minus Σt|t minus 1 mal Mt minus 1 mal Σt|t minus 1.
- Die Kovarianz des j-Schritt-Prognosefehlers ist Zt plus j mal Σt plus j gegeben t mal Zt plus j′ plus Ht plus j.
- Die geglättete Messfehlerkovarianz ist Ht minus Ht mal (Vt hoch minus 1 plus Kt′ Mt Kt) mal Ht, die der geglätteten Zustandsinnovation Qt minus Qt Rt′ Mt Rt Qt.
- Die Zyklusinnovationen des strukturellen Modells sind gemeinsam normal mit Kovarianz σ²ε mal (1 minus δ²) mal der 2-mal-2-Einheitsmatrix. Die Startwerte des Zyklus und seiner Hilfskomponente sind unkorreliert.
- Die Kovarianz des Ein-Schritt-Prognosefehlers ist Var[et(1)] = Zt+1 Σt+1|t Z′t+1 + Ht+1 und gleich Vt+1 des Kalman-Filters.
- Für den j-Schritt-Fehler gilt Var[et(j)] = Zt+j Σt+j|t Z′t+j + Ht+j.
- Die vorhergesagte Zustandskovarianz erfüllt Σt+j+1|t = Tt+j Σt+j|t T′t+j + Rt+j Qt+j R′t+j.
- st+j|t und Σt+j|t sind bedingter Mittelwert und bedingte Kovarianzmatrix von st+j gegeben Ft.
- Im Komponentenmodell ist die Kovarianzmatrix von (ηt, ωt)′ gleich diag{σ²η, σ²ω}.
- Result 12.1a setzt eine bekannte Kovarianzmatrix Σ der multivariaten Normalverteilung voraus; die Posterior-Kovarianz erfüllt Σ* hoch −1 = Σo hoch −1 + n Σ hoch −1, und x̄ hat die Kovarianz Σ/n.
- Der Kleinste-Quadrate-Schätzer β̂ der transformierten Regression ist multivariat normal mit Kovarianz σ² mal der Inversen von Summe xo,t xo,t′.
- Die bedingte Posterior-Kovarianz von β erfüllt Σ* hoch −1 = (Summe xo,t xo,t′)/σ² + Σo hoch −1.
- φ̂ ist normal mit Varianz σ² (Summe z²t−1) hoch −1; die Posteriorpräzision von φ addiert dazu 1/σ²o.
- Der Kleinste-Quadrate-Schätzer der AR-Koeffizienten φ̂ ist normal mit Kovarianz σ² mal der Inversen von Summe xt−1 xt−1′.
- Für einen fehlenden Wert im AR(p) ist die Varianz des Kleinste-Quadrate-Schätzers σ² / Summe von j = 0 bis p von φj², mit φ0 = 1.
- Die bedingte Posteriorvarianz dieses fehlenden Werts ist σ²* = σ² σ²o / (σ² + σ²o Summe φj²).
- Bei einem Ausreißer ist β̂h normal mit Varianz σ² / Summe ψ², und die Posteriorvarianz ist σ² ξ² / (σ² + ξ² Summe ψ²).
- Die bedingte Kovarianzmatrix von at faktorisiert nach Cholesky als das Produkt aus der unteren Dreiecksmatrix mit q21,t, der Diagonalmatrix aus g11,t und g22,t und der oberen Dreiecksmatrix mit q21,t.
- Damit sind die interessierenden Größen g11,t, g22,t und q21,t, mit gii,t = Var(bit | Ft−1).
- Die Kovarianz von (εt, ηt)′ ist die Matrix mit 1, ρ ση, ρ ση und σ²η; umparametrisiert mit ϕ und ω = σ²η(1 − ρ²) hat sie die Determinante ω.
- Die Inverse ist (1/ω) S plus die Matrix, die nur an der (1,1)-Stelle Eins ist; R = Summe btb′t ist die 2×2-Kreuzproduktmatrix der Innovationen.
- Die bedingte Posterior von q21,t ist normal; ihre Präzision ist a1t² / g22,t + (1 + γ1²) / σ²u, und der Mittelwert mischt µt mit a2t/a1t.
- Der erste Faktor dieser Posterior ist normal mit Mittel a2t/a1t und Varianz g22,t / a1t², der zweite normal mit Mittel µt und Varianz σ² = σ²u / (1 + γ1²).
- Im CAPM ist das Beta einer Anlage die Kovarianz ihrer Rendite mit der Marktrendite, geteilt durch die Varianz der Marktrendite. Die Kovarianz misst die Sensitivität, die Division durch die Marktvarianz normiert sie so, dass der Markt als Ganzes ein Beta von 1,0 hat.
- Die Portfoliovarianz hängt teils an den Varianzen der einzelnen Anlagen und teils daran, wie sie sich gemeinsam bewegen. Das Gemeinsame misst die Kovarianz oder der Korrelationskoeffizient. Der Kovarianzterm erklärt, warum und wie stark Diversifikation das Risiko senkt.
- Im CAPM ist das Risiko, das eine einzelne Anlage hinzufügt, ihre Kovarianz mit dem Marktportfolio. In der Varianz nach der Aufnahme verschwindet der Term mit der eigenen Varianz, weil das Marktgewicht einer einzelnen Anlage klein ist. Übrig bleibt die Kovarianz als Maß des hinzugefügten Risikos.
- Beta ist die Kovarianz der Anlage mit dem Marktportfolio geteilt durch die Varianz des Marktportfolios. Die Kovarianz des Marktes mit sich selbst ist seine Varianz, deshalb hat das Marktportfolio und die durchschnittliche Anlage Beta 1. Die risikolose Anlage hat Beta 0. Beta über 1 heißt riskanter als der Durchschnitt, Beta unter 1 sicherer.
- Eine Kovarianz von 55 Prozent, im Beispiel Boeing mit dem Markt, sagt allein nicht, ob die Anlage riskanter oder sicherer ist als der Durchschnitt. Deshalb wird durch die Marktvarianz standardisiert.
- Das Beta aus der Regression der Aktienrendite auf die Marktrendite ist die Steigung, und diese Steigung ist die Kovarianz der beiden Renditen geteilt durch die Varianz der Marktrendite.
- Der Nontrading-Bias drückt die Kovarianz und damit das Beta: Renditen in Zeiten ohne Handel werden null gesetzt, obwohl der Markt sich bewegt hat, und die Korrelation der Aktienrendite mit dem Markt sinkt.
- Für die Bewertung optimaler Portfolios werden zwei Parameter gebraucht: die erwartete Rendite aus dem Halten eines Papiers und die Kovarianzen der Renditen aller Papiere im Portfolio.
- Die Varianz muss vorliegen, bevor die Kovarianzen geschätzt werden können.
- Die Standardabweichung eines Portfolios ist die Wurzel aus der Doppelsumme über i und j von αi mal αj mal Cij, wobei Cij die Kovarianz der Renditen von Titel i und j ist.
- Neben der erwarteten Rendite und der Standardabweichung jedes Titels ist die Kovarianz jedes Titels mit jedem anderen zu schätzen. Das sind (n zum Quadrat minus n) geteilt durch 2 Kovarianzen, bei n gleich 1000 also 499.500.
- Die Rechenverfahren verlangen in der Regel, die Kovarianzmatrix für jedes zu analysierende Portfolio zu invertieren. Die Inversion einer 1000-mal-1000-Matrix ist selbst mit Computer extrem zeitaufwendig.
- Das Minimum-Risiko-Portfolio bei vorgegebener erwarteter Rendite µ* und voller Anlage minimiert die Doppelsumme αi αj Cij plus λ1 mal (Summe αi µi minus µ*) plus λ2 mal (Summe αi minus 1). Die λ sind Lagrange-Multiplikatoren und konzeptionell ein Dual der Programmierung oder ein Schattenpreis.
- Die Varianz eines Drei-Titel-Portfolios ist α1 zum Quadrat mal σ1 zum Quadrat plus α2 zum Quadrat mal σ2 zum Quadrat plus α3 zum Quadrat mal σ3 zum Quadrat plus 2 α1 α2 C12 plus 2 α1 α3 C13 plus 2 α2 α3 C23. Nach Einsetzen der Gewichtssumme eins ist das die Gleichung einer Ellipse. Alle Portfolios mit derselben Varianz liegen auf einer solchen Isovarianzkurve; größere gleiche Varianzen bilden größere Ellipsen mit demselben Zentrum, und dieses Zentrum ist das Minimum-Varianz-Portfolio.
- Quadratische Programmierung kann Ungleichungen als Nebenbedingungen verarbeiten, aber keine negativen Variablen wie Hebel oder Leerverkäufe. Die Verfahren über Ableitungen verhalten sich in beiden Punkten umgekehrt. Künstliche Variablen oder zusätzliche Lagrange-Nebenbedingungen heben diese Grenzen auf. Die Inputs µi, σi und Cij sind in allen Fällen dieselben.
- Das Sharpe-Diagonalmodell nimmt an, dass Titel nur über einen Index korreliert sind, und reduziert damit die von null verschiedenen Elemente der Kovarianzmatrix auf die Diagonale.
- Der nicht diversifizierbare Teil des Risikos eines einzelnen Wertpapiers ist die Kovarianz seiner Renditen mit dem Markt insgesamt: CiM gleich σi mal σM mal riM.
- Sharpe (1964) bestimmt den Preis eines Wertpapiers nicht nach seinem Gesamtrisiko, weil es mit anderen kombiniert wird und ein Teil des Einzelrisikos durch Diversifikation entfällt, sofern nicht alle vollkommen positiv korreliert sind.
- Die Security Market Line setzt die Rendite einzelner Wertpapiere zu ihrer Kovarianz mit dem Markt in Beziehung. Im Gleichgewicht und unter den Annahmen des Kapitels liegen die Parameter jedes Wertpapiers auf dieser Linie.
- Das Risiko eines Portfolios ist die gewichtete Summe des nicht diversifizierbaren Risikos seiner Bestandteile, deshalb liegen im Gleichgewicht auch alle Portfolios auf der Security Market Line.
- Ist CiM kleiner als die Varianz der Marktrendite σ²M, sind die marktbedingten Renditeänderungen des Wertpapiers kleiner als die Marktänderungen selbst, und das Wertpapier gilt als defensiv.
- Mehrere Autoren unterscheiden defensive und aggressive Wertpapiere danach, ob die Kovarianz mit dem Markt kleiner oder größer ist als die Varianz der Marktrendite.
- Im CAPM müssen neben den erwarteten Renditen, den Varianzen und dem risikofreien Zins die Kovarianzen aller Wertpapiere untereinander bestimmt werden.
- Das relevante Risikomaß ist die erwartete Rendite eines Wertpapiers im Verhältnis zu seiner Kovarianz mit dem Marktportfolio. Die Beziehung zwischen Marktkovarianz und erwarteter Rendite heißt Securities Market Line.
- Beta setzt diese Kovarianz der Wertpapierrenditen mit dem Marktportfolio ins Verhältnis zur Varianz des Marktportfolios.
- Die Kovarianz zweier Zufallsvariablen ist Cov(X, Y) = E[(X − µX)(Y − µY)] und nach dem Ausmultiplizieren E(XY) − µX µY. Sie zeigt, wie die beiden Größen sich gemeinsam verändern.
- Es gilt Cov(X, Y) = ρxy σx σy.
- Die Varianz der Summe ist V(Y) + V(X) + 2 Cov(X, Y). Bei Renditeanteilen α wird die Kovarianz mit 2 αy αx gewichtet: V = αy² V(Y) + αx² V(X) + 2 αy αx Cov(Y, X).
- Die Stichprobenkovarianz ist SXY = 1/(n−1) mal Summe (Xi − X quer)(Yi − Y quer). Vereinfacht gilt (n−1)SXY = Summe Xi Yi minus n mal X quer mal Y quer.
- Bei einer elliptischen Darstellung sind Dispersionsmatrix und charakteristischer Generator nur bis auf eine positive Konstante bestimmt. Sind die zweiten Momente endlich, ist die Kovarianzmatrix proportional zur Dispersionsmatrix, und es gibt eine Darstellung, in der Σ die Kovarianz ist.
- Stichprobenmittel und Stichprobenkovarianz sind bei iid oder unkorrelierten Vektorbeobachtungen unverzerrt für Mittelwert und Kovarianz und unter schwachen Annahmen konsistent. Bei schweren Rändern und kontaminierten Daten sind sie nicht notwendig die besten Schätzer von Lage und Dispersion.
- Maronnas M-Schätzer von Lage und Dispersion gewichten Beobachtungen mit großem Mahalanobis-Abstand herab. Der Dispersionschätzer ist im Allgemeinen verzerrt für die wahre Kovarianz.
- Der Algorithmus startet mit Stichprobenmittel und Stichprobenkovarianz, erneuert die Lage als gewichtetes Mittel mit w1(Di) und die Dispersion als Mittel der mit w2(D²_i) gewichteten äußeren Produkte, und wiederholt das bis zur Konvergenz.
- Die Gewichte w1(x) = (d + ν)/(x² + ν) und w2(x²) = w1(x) entsprechen genau der EM-Schätzung einer multivariaten td(ν, μ, Σ) mit bekanntem ν.
- Eine andere Wahl gibt dem Zentrum volles Gewicht und senkt nur Ausreißer: w1(x) = 1 für x ≤ a, w1(x) = a/x für x > a, und w2(x²) = (w1(x))².
- Aus einer bivariaten Korrelationsschätzung und dem Verhältnis der Standardabweichungen λ = (σ22/σ11)^{1/2} wird eine Dispersionsmatrix mit 1 und λ² auf der Diagonale und λρ daneben. λ kann aus gestutzten Stichprobenstandardabweichungen kommen, bei denen in beiden Reihen gleich viele Ausreißer entfallen.
- Werden t- oder NIG-Modelle angepasst, liefern das beste Modell einen Mittelwertschätzer und die impliziten Schätzungen von Kovarianz- und Korrelationsmatrix.
- Die Faltung unabhängiger elliptischer Vektoren bleibt elliptisch, wenn beide dieselbe Dispersionsmatrix haben. Unterscheiden sich die Dispersionsmatrizen um mehr als einen konstanten Faktor, bleibt die Faltung nicht notwendig elliptisch, selbst bei identischen Generatoren.
- Das lineare Faktormodell erzwingt die Kovarianzstruktur Σ = BΩB′ + Υ mit Faktor-Kovarianz Ω und diagonaler Fehlerkovarianz Υ; nach Orthogonalisierung der Faktoren gilt Σ = B*(B*)′ + Υ.
- Die theoretischen Hauptkomponenten sind unkorreliert mit Kovarianzmatrix Λ, also Varianz λj in der j-ten Komponente, und die Summe der Eigenwerte ist die Spur von Σ.
- Die Stichprobenkovarianz wird als Sx = (1/n) Summe (Xt − X̄)(Xt − X̄)′ gebildet; die rotierten Daten haben die diagonale Stichprobenkovarianz aus den geordneten Eigenwerten von Sx.
- Werden die ersten k Hauptkomponenten als Faktoren verwendet, hat der verbleibende Term Γ2 Y2 keine diagonale Kovarianz; seine Einträge sind nur klein gegenüber der Kovarianz von Γ1 Y1.
- M-Schätzer von Dispersionsmatrizen sind lokal robust gegen kleine Datenstörungen, haben in hohen Dimensionen aber relativ niedrige Bruchpunkte und können bei größerer Kontamination schlecht werden.
- Im Äquikorrelationsmodell mit standardisierten Rändern ist Σ = ρ Jd + (1 − ρ) Id, wobei Jd die Matrix aus Einsen und Id die Einheitsmatrix ist.
- Die Autokovarianzfunktion ist γ(t, s) = E((Xt − µ(t))(Xs − µ(s))); es gilt γ(t, s) = γ(s, t) und γ(t, t) = var(Xt).
- Kovarianzstationarität verlangt existierende erste und zweite Momente, einen konstanten Mittelwert µ(t) = µ und γ(t, s) = γ(t + k, s + k); die Kovarianz hängt dann nur vom Lag ab, und man schreibt γ(h) = γ(h, 0).
- Eine streng stationäre Reihe mit endlicher Varianz ist kovarianzstationär; Prozesse mit unendlicher Varianz, darunter gewisse ARCH- und GARCH-Prozesse, können streng stationär und zugleich nicht kovarianzstationär sein.
- Für einen kausalen linearen Prozess ist γ(h) = σε² mal der Summe ψi ψi+|h|.
- Für den kausalen AR(1) ist γ(h) = φ hoch |h| mal σε² geteilt durch (1 − φ²).
- Eine Martingaldifferenzenfolge mit endlicher Varianz hat Autokovarianzen null.
- Systematische Änderungen des Mittels, der Varianz oder der Kovarianzen gleich abständiger Beobachtungen sind mit Stationarität unvereinbar.
- Die Stichprobenautokovarianz zum Lag h ist (1/n) mal der Summe (Xt+h − X̄)(Xt − X̄) von t = 1 bis n − h.
- Überlappende Wochenrenditen aus täglichem weißem Rauschen mit Varianz σ² haben im Abstand l die Kovarianz (5 − l)σ² für l = 0, 1, 2, 3, 4 und die Kovarianz 0 für l mindestens 5.
- Die Kovarianzmatrixfunktion einer multivariaten Zeitreihe ist Γ(t, s) = E((Xt − µ(t))(Xs − µ(s))'), sofern die Momente existieren, und Γ(t, t) = cov(Xt). Die Elemente erfüllen γij(t, s) = γji(s, t), also Γ(t, s) = Γ(s, t)'.
- Kovarianzstationarität verlangt existierende erste und zweite Momente, einen konstanten Mittelwert und Γ(t, s) = Γ(t+k, s+k). Die Kovarianz zwischen Xt und Xs hängt dann nur vom Lag ab; anders als univariat ist das Vorzeichen des Lags bedeutsam. Man schreibt Γ(h) = Γ(h, 0), und Γ(0) = cov(Xt).
- Die Stichproben-Kovarianzmatrixfunktion ist Γ̂(h) = (1/n) mal der Summe von t = 1 bis n−h von (Xt+h − X̄)(Xt − X̄)' für 0 ≤ h < n; X̄ ist das Stichprobenmittel und schätzt µ.
- Ein kausaler VARMA-Prozess hat die Darstellung Xt = Summe von i = 0 bis unendlich von Ψi εt−i mit absolut summierbaren Matrixeinträgen. Für h ≥ 0 ist Γ(h) = Summe von i = 0 bis unendlich von Ψ_{i+h} Σε Ψi'.
- Ein VAR(1), Xt = Φ Xt−1 + εt, besitzt genau dann eine kausale Lösung, wenn alle Eigenwerte von Φ betragsmäßig kleiner als eins sind. Die eindeutige Lösung ist das VMA(∞) Xt = Summe Φ^i εt−i, und Γ(h) = Φ^h Γ(0) für h = 0, 1, 2, ….
- Volle VARMA-Modelle sind seltener als die Unterfamilien VAR und VMA, unter anderem wegen Identifizierbarkeit: ein VARMA(1,1) kann mit völlig anderen Parametermatrizen dieselbe Gleichung erfüllen. VAR-Modelle lassen sich leichter schätzen, von multivariaten Kleinste-Quadrate-Schätzungen ohne starke Verteilungsannahme bis zur vollen Maximum Likelihood; VAR mit multivariatem GARCH schätzt man bedingt per Maximum Likelihood.
- Im multivariaten GARCH ist die bedingte Kovarianz cov(Xt | Ft−1) = Σt, und die unbedingte Kovarianz eines kovarianzstationären Prozesses ist Σ = E(Σt).
- Im CCC-GARCH ist Σt fast sicher positiv definit, sobald Pc positiv definit ist und die Einzelvolatilitäten strikt positiv sind. Kovarianzstationarität gilt genau dann, wenn jede Komponentenpersistenz kleiner als 1 ist; die Cauchy-Schwarz-Ungleichung sichert dann endliche unbedingte Kovarianzen σij = ρij E(σt,i σt,j).
- Das VEC-Modell spezifiziert die Dynamik nur für vech(Σt), einen Vektor der Länge d(d+1)/2. In der allgemeinen Form hat es (1 + (p+q) d(d+1)/2) d(d+1)/2 Parameter; ein trivariates Modell hat bereits 78. Die übliche Vereinfachung macht die Parametermatrizen diagonal und ergibt das DVEC-Modell.
- Das DVEC mit Hadamard-Produkt verlangt symmetrische Parametermatrizen. Hinreichend für eine fast sicher positiv definite bedingte Kovarianz ist ein positiv definites A0 zusammen mit positiv semidefiniten Ai und Bj. Eine Cholesky-Parametrisierung, eine Rang-1-Form ai ai' oder ein positives Vielfaches der Einheitsmatrix erzwingt das.
- Im bivariaten DVEC(1,1) lauten die drei Gleichungen: die bedingte Varianz der ersten Reihe hängt von ihrem eigenen Quadrat und ihrer eigenen vergangenen Varianz ab, die bedingte Kovarianz vom Produkt der beiden verzögerten Werte und von der vergangenen Kovarianz, und die zweite Varianz analog nur von der zweiten Reihe.
- Das BEKK sichert die positive Definitheit der bedingten Kovarianz konstruktiv. Für die Ordnung 1 und v ungleich 0 ist v'Σt v gleich v'A0 v plus einem Quadrat plus einer quadratischen Form in Σt−1, also strikt positiv, sobald A0 positiv definit ist.
- Für den linearisierten Verlust −(ct + b't x) ist die bedingte Kovarianz b't Σt+1 bt.
- Im PC-GARCH haben bedingte und unbedingte Kovarianz die Spektralform Σt = Γ Δ²_t Γ' und Σ = Γ E(Δ²_t) Γ' mit orthogonalem Γ. Beide Matrizen sind symmetrisch und positiv definit.
- Die multivariate EWMA aktualisiert die ganze bedingte Kovarianzmatrix als Σ̂_{t+1} = α Xt Xt' + (1−α) Σ̂_t mit α etwa 0,04, gleich einer exponentiell gewichteten Summe der vergangenen Xt Xt'.
- Die Parameterzahl des VEC ist d(d+1) (1 + (p+q) d(d+1)/2) / 2. Bei p = q = 1 sind das 21, 465 und 6105 Parameter in den Dimensionen 2, 5 und 10. BEKK hat dann 11, 65 und 255, das Cholesky-DVEC 9, 45 und 165.
- Im idealen GARCH-Faktormodell ist die Kovarianz der idiosynkratischen Fehler diagonal. Ob das zutrifft, prüft man an der Korrelationsmatrix der GARCH-Residuen und ihrer Nähe zur Einheitsmatrix.
- Höffdings Formel: sind die Varianzen endlich, ist cov(X1, X2) das Doppelintegral über die ganze Ebene von F(x1, x2) − F1(x1) F2(x2).
- Der Beweis setzt 2 cov(X1, X2) = E((X1 − X̃1)(X2 − X̃2)) mit einer unabhängigen Kopie und schreibt die Differenz a − b als Integral der Differenz der Indikatoren I{b ≤ x} − I{a ≤ x}.
- Bei festen Rändern wird der Integrand von Höffding punktweise maximiert, wenn die gemeinsame Verteilung die obere Fréchet-Schranke hat, und minimiert bei der unteren Schranke. Die extremen Korrelationen liegen damit genau bei Komonotonie und Kontramonotonie.
- Kovarianz und Korrelation hängen nicht nur von der Copula ab, sondern auch an den Randverteilungen. Deshalb können die erreichbaren Korrelationen ein echtes Teilintervall von [−1, 1] bilden, sobald die Varianzen endlich und positiv sind.
- Für die lognormalen Grenzen mit ln X1 standardnormal und ln X2 normal mit Mittel 0 und Varianz σ² gilt bei Komonotonie (X1, X2) verteilt wie (e^Z, e^{σ Z}) und bei der minimalen Korrelation wie (e^Z, e^{−σ Z}), Z standardnormal. Daraus folgen ρmax = ρ(e^Z, e^{σ Z}) und ρmin = ρ(e^Z, e^{−σ Z}).
- Die analytischen Grenzen sind ρmin = (e^{−σ} − 1) / Quadratwurzel aus (e − 1)(e^{σ²} − 1) und ρmax = (e^σ − 1) / Quadratwurzel aus (e − 1)(e^{σ²} − 1). Abbildung 5.8 zeigt, wie beide Grenzen mit wachsendem σ rasch gegen null rücken.
- Spearmans Rho nutzt die Kovarianz der wahrscheinlichkeits-transformierten Variablen. Weil jede davon uniform mit Varianz 1/12 ist, gilt ρS = 12 cov(F1(X1), F2(X2)), und Höffdings Formel auf diese uniformen Ränder liefert die Integraldarstellung über die Copula.
- In höherer Dimension ist die Matrix von Kendalls Tau eine Kovarianzmatrix, nämlich die Kovarianz der komponentenweisen Vorzeichen von X − X̃, und deshalb positiv semidefinit. Die Matrix von Spearmans Rho ist eine Korrelationsmatrix transformierter Variablen und ebenfalls positiv semidefinit.
- Das Kovarianzprinzip der Kapitalallokation: Ist das Risikomaß die Standardabweichung des Portfoliverlusts und Σ die Kovarianzmatrix der Einzelverluste, dann ist das auf eine Einheit von Li im Portfolio λ entfallende Kapital die i-te Komponente von Σλ, geteilt durch die Standardabweichung von L(λ), also cov(Li, L(λ)) geteilt durch die Wurzel aus der Varianz von L(λ).
- Für das Ausgangsportfolio λ = 1 ist das der Anlage i zugeteilte Kapital cov(Li, L) geteilt durch die Wurzel aus der Varianz von L, mit L = L(1).
- Korollar 6.27: Bei elliptischen, um null zentrierten Verlusten L ~ Ed(0, Σ, ψ) ist das Verhältnis der Euler-Kapitalien von i und j gleich dem Verhältnis der Zeilensummen von Σ, für jedes positiv homogene, nur verteilungsabhängige Risikomaß. Die Kovarianzmatrix legt die relativen Anteile fest, das Risikomaß nur das zu verteilende Gesamtkapital.
- In der Kelly-Allokation ist C die Kovarianzmatrix der Strategie-Renditen. Das Element Cij ist die Kovarianz der Renditen der i-ten und der j-ten Strategie.
- Die optimale Allokation ist F* = C hoch −1 mal M, mit M als Vektor der mittleren einperiodigen ungehebelten Überschussrenditen.
- Sind die Strategien statistisch unabhängig, ist C diagonal, und auf der Diagonale stehen die Varianzen der einzelnen Strategien. Dann gilt fi = mi / si hoch 2.
- Die maximale zusammengesetzte Wachstumsrate ist g(F*) = r + F* transponiert C F* / 2, und die Sharpe Ratio ist die Wurzel aus F* transponiert C F*.
- Kelly teilt das Kapital zwischen Strategien anhand der Kovarianz ihrer Renditen auf.
- Konstruiert die Hauptkomponentenanalyse Faktor-Exposures und Faktorrenditen, werden die Faktorrenditen als unkorreliert angenommen, ihre Kovarianzmatrix aus b mal b transponiert ist also diagonal.
- Nimmt man die Eigenvektoren der Kovarianzmatrix der Renditen als Spalten von X in R = Xb + u, ist diese Kovarianz der Faktorrenditen diagonal, und die Eigenwerte der Renditekovarianz sind die Varianzen der Faktorrenditen b.
- Im Beispiel wird vor der Kovarianz der Mittelwert der Tagesrenditen über das Fenster abgezogen.
- Die Funktion smartcov schätzt die Kovarianz aus Tagesrenditevektoren vieler Aktien, ignoriert Tage ohne Rendite, also NaN, und normiert mit N statt mit N minus 1. Die eingebaute MATLAB-Funktion cov tut das nicht.
- Unter den Annahmen des Faktormodells, unabhängige Faktoren mit Varianz eins und von ihnen und untereinander unabhängige Fehler mit Spezifität σ²j, ist die Kovarianz von rj und rk für j ungleich k die Summe der Produkte der zugehörigen Faktorladungen.
- Die Varianz von rj ist die Summe der quadrierten Ladungen plus σ²j.
- In Matrixform ist die Kovarianz Γ = LL′ plus Ψ, wobei Ψ die Diagonalmatrix der Spezifitäten σ²1 bis σ²p ist.
- Die generalisierte Kleinste-Quadrate-Schätzung der Faktorscores gewichtet mit der Inversen dieser Spezifitätsmatrix.
- Der alternative Schätzer von Press lässt die Fehlerkovarianzen weg und setzt die Faktorscores als Linearkombination der gleichzeitigen Aktienrenditen.
- Für korrelierte aufeinanderfolgende Spreads mit Kovarianz c wird die Korrelation r als Kovarianz geteilt durch die Varianz von Pt−1 benutzt, um eine Linearkombination Zt zu bilden, die mit Pt−1 unkorreliert ist.
- Der Skalenfaktor a gleich (1 minus r zum Quadrat) hoch minus 1/2 setzt die Varianz von Zt gleich der Varianz von Pt.
- Die Grenze der gleichwahrscheinlichen Regionen ist dann Pt gleich (Wurzel aus (1 minus r zum Quadrat) plus r) mal Pt−1; ihr Maximum Wurzel 2 liegt bei r gleich der Wurzel aus 1/2.
- Geht die Korrelation gegen 1, wird die Kovarianzstruktur singulär, die zwei Beobachtungen kollabieren zu einem Freiheitsgrad, und der 75-Prozent-Satz gilt nicht mehr.

## Funktionsweise

- Die Quasi-Diagonalisierung ordnet Zeilen und Spalten so, dass die größten Werte auf der Diagonale liegen, ohne einen Basiswechsel.
- Ähnliche Anlagen stehen danach beieinander und unähnliche weit auseinander.
- Die Varianz einer Teilmenge wird als quadratische Form einer Inverse-Varianz-Gewichtung definiert.
- Ist die Kovarianzmatrix diagonal, ist das Minimum-Varianz-Gewicht proportional zum Kehrwert der eigenen Varianz.
- Bei zwei Teilmengen ist der Anteil der ersten Hälfte eins minus der Bruch aus ihrer Varianz und der Summe beider Varianzen.
- Die Rauschterme des Kalman-Filters werden bei Mittelwert null durch eine sich entwickelnde Kovarianzmatrix beschrieben.
- R(t gegeben t−1) ist die Kovarianz des Fehlers der verborgenen Variable, nicht eine Varianz, weil β aus Achsenabschnitt und Steigung besteht, und R ist deshalb eine 2-mal-2-Matrix.
- Die Zustandsprognose erhöht diese Kovarianz um Vw, und das Update zieht Gain mal x mal R wieder ab.
- Vw wird als (δ geteilt durch 1 minus δ) mal der Einheitsmatrix angesetzt.
- In der Mehrportfolio-Kelly-Formel ist C die Kovarianzmatrix der Portfoliorenditen, und der Hebelvektor ist C hoch minus 1 mal dem Vektor der mittleren Excess Returns.
- Bei risikofreiem Zins null und optimalen Hebeln ist die annualisierte zusammengesetzte Wachstumsrate F transponiert mal C mal F, geteilt durch 2.
- Diese Wachstumsformel gilt nur bei den optimalen Hebeln.
- Die Stichprobenkovarianzmatrix ist 1/(T − 1) mal der Summe (xt − µ̂x)(xt − µ̂x)′. Stichprobenmittel und Stichprobenkovarianz sind konsistent für ihre theoretischen Gegenstücke, sofern die Kovarianzmatrix von X existiert.
- Der Stichprobenschätzer für ℓ ≥ 0 ist Γ-Dach mit Index ℓ gleich (1/T) mal der Summe von t gleich ℓ plus 1 bis T von (rt minus r-quer)(rt minus ℓ minus r-quer)′, wobei r-quer der Vektor der Stichprobenmittel ist.
- Weil Σ positiv definit ist, gibt es eine Cholesky-Zerlegung Σ gleich L G L′ mit L unterer Dreiecksmatrix und Einsen auf der Diagonale sowie G diagonal. Für bt gleich L hoch minus 1 mal at sind die Komponenten unkorreliert und Cov(bt) gleich G.
- Die Kovarianzmatrix des 1-Schritt-Prognosefehlers eines VAR(p) ist Σ. Die des 2-Schritt-Fehlers ah plus 2 plus Φ1 mal ah plus 1 ist Σ plus Φ1 Σ Φ1′. Bei schwacher Stationarität konvergiert die Kovarianz des ℓ-Schritt-Fehlers gegen die Kovarianzmatrix von rt.
- Der Maximum-Likelihood-Schätzer von Σ im VAR(i) ist (1/T) mal der Summe der äußeren Produkte der Residuen. Der OLS-Residualschätzer teilt dieselbe Summe durch T minus 2i minus 1. Die Punktschätzer von φ0 und Φj stimmen bei AR-Modellen überein, die Schätzer von Σ nicht.
- Ist eine Startschätzung von Σ vorhanden, werden die Gleichungen für a0 in der exakten VMA-Likelihood mit Σ hoch minus 1/2 vormultipliziert. Das Ergebnis ist eine multiple lineare Regression, aus der a0 per Kleinste Quadrate geschätzt wird.
- Die EWMA-Kovarianz ist das gewichtete Mittel der äußeren Produkte vergangener Innovationen. Die Gewichte sind (1 minus lambda) mal lambda hoch (j minus 1), geteilt durch (1 minus lambda hoch t minus 1), und summieren sich zu eins. Für großes t gilt die Rekursion: neue Kovarianz gleich (1 minus lambda) mal jüngstem äußeren Produkt plus lambda mal vorheriger Kovarianz.
- Im bivariaten DVEC(1,1) hängt jede bedingte Varianz und die bedingte Kovarianz nur vom eigenen Vergangenheitswert und vom passenden Produkt der vorherigen Schocks ab. Eine positiv definite Matrix ist nicht gesichert.
- BEKK sichert die positive Definitheit fast sicher, wenn das Produkt der unteren Dreiecksmatrix A mit ihrer Transponierten positiv definit ist. Die Parameterzahl ist k zum Quadrat mal (m plus s) plus k mal (k plus 1) durch 2.
- In der bivariaten Cholesky-Zerlegung ist σ11,t gleich g11,t, σ21,t gleich q21,t mal g11,t und σ22,t gleich g22,t plus q21,t zum Quadrat mal g11,t. Allgemein ist die bedingte Varianz der i-ten Komponente die Summe von qiv,t zum Quadrat mal gvv,t über v gleich 1 bis i, und die Kovarianz der Komponenten i und j, j kleiner als i, ist die Summe von qiv,t mal qjv,t mal gvv,t über v gleich 1 bis j. Die Diagonaleinträge qvv,t sind eins.
- Die Kovarianz der Cholesky-transformierten Schocks bt ist die Diagonalmatrix Gt. Die Determinante der bedingten Kovarianz ist das Produkt der positiven Diagonaleinträge gii,t.
- Im schwach stationären Constant-Correlation-Modell, alle Eigenwerte von alpha1 plus beta1 positiv und kleiner als 1, sind die unbedingten Varianzen (I minus alpha1 minus beta1) hoch minus 1 mal phi0, und die unbedingte Kovarianz ist die konstante Korrelation mal dem Produkt der unbedingten Standardabweichungen.
- Die ℓ-Schritt-Prognose der Kovarianz zweier Schocks im Constant-Correlation-Modell ist die geschätzte Korrelation mal der Wurzel aus dem Produkt der beiden prognostizierten bedingten Varianzen.
- Je Periode wird die Portfoliorendite über dem Portfoliomittel mit der Benchmarkrendite über dem Benchmarkmittel multipliziert. Gleiches Vorzeichen liefert einen positiven Beitrag, ungleiches Vorzeichen einen negativen.
- Positive Kovarianz heißt, die Renditen gehören zusammen und bewegen sich gemeinsam. Negative Kovarianz heißt, sie laufen gegenläufig. Eine niedrige oder fast null betragende Kovarianz heißt, zwischen Portfolio und Benchmark besteht kein Zusammenhang.
- Für sich genommen ist die Kovarianz schwer zu deuten; die Korrelation standardisiert sie.
- Sharpes Beta bei gegebenem µI ist die Kovarianz des Wertpapiers mit dem Index, CiI, geteilt durch die Varianz des Index σ²I. Stellt der Index den Markt gültig dar, ist bi gleich CiM geteilt durch σ²M.
- Die Gleichgewichts-Risikoprämie ist (µi minus reiner Zins) gleich [(µM minus reiner Zins) geteilt durch σ²M] mal CiM, gleich (µI minus reiner Zins) mal bi.
- Die Abszisse eines Punkts auf der Security Market Line in Einheiten von bi ist das 1/σ²M-fache der Abszisse desselben Punkts in Einheiten von CiM.
- Ist die Kovarianz CiM größer als die Varianz der Marktrendite, reagiert das Wertpapier überproportional auf Marktänderungen und gilt als aggressiv. Ist sie kleiner, gilt es als defensiv.
- Defensive Wertpapiere haben ein bi kleiner als eins, aggressive ein bi größer als eins.
- Ein Markowitz-Ansatz für alternative Anlagen müsste die Kovarianz der Renditen zwischen jedem Bestand und jedem anderen Bestand schätzen. Dafür ist ein Indexansatz nötig.
- Der Sharpe-Einzelindex ist für gemischte Assetportfolios wahrscheinlich zu grob, weil kein einzelner Index wie das Bruttoinlandsprodukt oder der Prime Rate alle Assets treffen könnte, ohne viel Rauschen einzuschließen.
- Die erste Form des Mehrfachindexmodells bezieht die Renditen jeder Assetklasse auf ihren passenden Index und verknüpft die Indizes mit einem Markowitz-Kovarianzansatz. Die zweite stapelt ein Indexmodell auf ein anderes, oft mit dem Bruttoinlandsprodukt als oberem Index.
- Im Einperioden-Revisionsmodell ist Cij die Kovarianz der Rendite zwischen Wertpapier i und j. Maximiert wird Z gleich der Summe von (1 plus µi) mal γi minus λ mal der Doppelsumme γi mal γj mal Cij.
- Leerverkäufe und Kreditaufnahme sind in diesem Revisionsmodell ausgeschlossen: αi, βi und γi sind für alle i von 0 bis n größer oder gleich null.
- Sind Mittelvektor µ und Kovarianzmatrix Σ der Risikofaktoränderungen bekannt, sind die ersten beiden Momente des linearisierten Aktienportfolio-Verlusts sofort berechenbar: der Erwartungswert ist minus Portfoliowert mal w′µ, die Varianz ist das Quadrat des Portfoliowerts mal w′Σw.
- Dieselbe Rechnung mit dem bedingten Mittelvektor und der bedingten Kovarianzmatrix liefert die ersten beiden Momente der bedingten Verlustverteilung, mit den unbedingten Größen die der unbedingten Verlustverteilung.
- Im Varianz-Kovarianz-Ansatz, auch Delta-Normal-Ansatz genannt, wird bei linearisierten Verlusten und multivariat normalverteilten Risikofaktoränderungen die resultierende Verlustverteilung normal, und der VaR ist µ plus σ mal dem α-Quantil der Standardnormalverteilung.
- In der Varianz-Kovarianz-Methode sind die Risikofaktoränderungen, unbedingt oder bedingt, multivariat normal Nd(μ, Σ) mit Mittelwertvektor μ und Kovarianzmatrix Σ.
- Der linearisierte Verlustoperator hat die Form −(ct + b′t x). Eine lineare Funktion multivariat normaler Risikofaktoränderungen ist univariat normal, mit Mittel −ct − b′t μ und Varianz b′t Σ bt.
- VaR dieser Verlustverteilung folgt aus der Normalformel, der Expected Shortfall aus ESα = μ + σ φ(Φ^{−1}(α)) / (1 − α).
- Stichprobenmittel und Stichprobenkovarianz der historischen Risikofaktoränderungen ergeben die unbedingte Analyse und unterstellen stillschweigend einen stationären Prozess.
- Die bedingte Fassung setzt Xt+1 gegeben Ft als Nd(μ_{t+1}, Σ_{t+1}) und ersetzt diese Momente durch Prognosen, etwa aus einem multivariaten GARCH oder aus EWMA.
- Dieselbe geschlossene Rechnung trägt auf andere multivariate Familien, die unter linearen Operationen abgeschlossen sind, darunter multivariate t-Verteilungen und multivariate verallgemeinerte hyperbolische Verteilungen.
- Für Xt+1 ~ td(ν, μ, Σ) ist der linearisierte Verlust t-verteilt mit demselben ν, Lage −ct − b′t μ und Dispersion b′t Σ̃ bt. VaR und Expected Shortfall folgen dann aus den t-Formeln.
- Die Varianz der Spread-Rendite S gleich A minus B ist V[A] plus V[B] minus 2 V[A, B]. Die Kovarianz V[A, B] entscheidet, ob die Spread-Volatilität unter, über oder auf der Volatilität einer der beiden Aktien liegt.
- Sind A und B dieselbe Aktie, ist die Kovarianz gleich der Varianz und die Spread-Varianz null.
- Bei unverbundenen Aktien ist die Kovarianz null, und die Spread-Varianz reduziert sich auf V[A] plus V[B].
- Negative Kovarianz vergrößert die Spread-Varianz über beide Einzelvarianzen hinaus.
- Bei A gleich minus B wird aus minus 2 V[A, minus A] ein Zuschlag von 2 V[A, A], sodass die Spread-Varianz 4 V[A] ist.

## Voraussetzungen

- Schwache Stationarität verlangt, dass Cov(rt, rt−ℓ) = γℓ nur von ℓ abhängt, und setzt damit endliche erste und zweite Momente voraus.
- Sofern nicht ausdrücklich etwas anderes gesagt wird, werden die Renditereihen finanzieller Assets als schwach stationär angenommen.

## Anwendung im Trading

- Prognostizierte Renditen, Ledoit-Wolf-Shrinkage und Black-Litterman-Sichten lassen sich in den hierarchischen Ansatz einbauen.
- Dieselbe Idee, Matrixinversionen zu vermeiden, kann instabile Verfahren wie VAR oder VECM ersetzen.
- Weitere Einsätze bei fast singulärer Kovarianzmatrix sind die Kapitalallokation auf Manager, algorithmische Strategien, Bagging, Boosting und Random-Forest-Prognosen.
- Die Aufgabe des Analysten ist die Schätzung der Wertpapierrendite, des Risikos und der Kovarianz mit den Renditen der anderen Wertpapiere.

## Regeln und Kriterien

- Sind die Risikofaktoränderungen iid Nd(0, Σ), ist die Summe über h Perioden Nd(0, hΣ), und der linearisierte h-Perioden-Verlust ist normal mit Varianz h b′t Σ bt. Varianz skaliert also linear mit h.
- Das Element σij der Kovarianzmatrix ist E(Xi Xj) − E(Xi)E(Xj). Die Diagonale enthält die Varianzen der Komponenten.
- Unter linearen Abbildungen gilt cov(BX + b) = B cov(X) B′. Deshalb ist jede Kovarianzmatrix positiv semidefinit: a′Σa = var(a′X) ≥ 0 für jedes a. Sie ist positiv definit und invertierbar, wenn a′Σa > 0 für alle a ≠ 0.
- Eine positiv definite Kovarianzmatrix hat eine Cholesky-Zerlegung Σ = AA′ mit unterer Dreiecksmatrix A und positiven Diagonalelementen. A wird mit Σ^{1/2} bezeichnet, die Inverse mit Σ^{−1/2}. Andere Wurzeln, etwa die symmetrische Zerlegung, werden hier nicht so bezeichnet.
- Die Stichprobenkovarianz S = (1/n) Summe (Xi − X̄)(Xi − X̄)′ ist verzerrt. Die unverzerrte Fassung ist Su = nS/(n − 1). Bei iid oder unkorrelierten identisch verteilten Vektoren gilt cov(X̄) = Σ/n und n E(S) = nΣ − Σ.
- Bei iid multivariater Normalität sind Stichprobenmittel und Stichprobenkovarianz die Maximum-Likelihood-Schätzer. Für finanzielle Risikofaktorrenditen über kurze Fristen, oft auch über längere, ist die Normalverteilung kein gutes Modell, und andere Schätzer von μ und Σ können effizienter und robuster sein.
- Effizienter heißt ein kleinerer erwarteter Schätzfehler. Robuster heißt, dass Ausreißer die Güte weniger beeinträchtigen.
- Bei einer normalen Varianzmischung mit endlichem E(W) ist cov(X) = E(W) Σ. Die Dispersionsmatrix Σ ist nur dann die Kovarianz von X, wenn E(W) = 1. μ und Σ heißen allgemein Lagevektor und Dispersionsmatrix.
- Bei der multivariaten t-Verteilung ist cov(X) = (ν/(ν − 2)) Σ, definiert nur für ν > 2, weil E(W) = ν/(ν − 2).
- Bei der Mean-Variance-Mischung mit m(W) = μ + Wγ und endlicher Varianz von W ist cov(X) = E(W) Σ + var(W) γγ′. Nur für γ = 0 reduzieren sich die Momentformeln auf die der Varianzmischung.

## Risiken und Grenzen

- Mit so vielen Kanten dürfen Gewichte völlig frei umschichten, und kleine Schätzfehler führen zu völlig anderen Lösungen.
- Nebenbedingungen, Black-Litterman-Priors oder eine stabilere Inverse nach Ledoit und Wolf bleiben in Geometrie, linearer Algebra und Analysis und beheben die fehlende Hierarchie nicht.
- Die Annahme einer diagonalen Kovarianzmatrix bringt dem Inverse-Varianz-Portfolio etwas Stabilität, seine Varianz liegt aber weiter über der von Hierarchical Risk Parity.
- Simulierte Renditen verfehlen serielle Korrelationen, die in historischen Strategierenditen stecken können, in die Zukunft fortbestehen und den maximalen Drawdown in der realen Welt senken können.
- Historische Strategierenditen erfassen diese Korrelationen vollständig.
- Die zweite Indexform ist leichter zu lösen, weil das Sharpe-Modell zweimal läuft, zuerst auf den Assets und dann auf den Indizes. Das zweistufige Schätzen erzeugt viel Rauschen.
- Über die Zeit ändern sich die Kovarianz der Aktie mit anderen Wertpapieren, die Erwartungen an Ertragskraft und Dividende, das Risiko, der Kurs und das Zinsniveau. Jeder dieser Faktoren kann das Portfolio suboptimal machen und eine Revision erfordern.
- Die Bequemlichkeit kostet zwei grobe Annahmen. Die Linearisierung trifft die Beziehung zwischen wahrem Verlust und Risikofaktoränderungen nicht immer, und Normalität ist für Tagesdaten unrealistisch, wahrscheinlich auch für Wochen- und Monatsdaten.
- Sind die Risikofaktorrenditen leptokurtisch und schwerer schwänzig als die Gauß-Verteilung, unterschätzt die Normalannahme den Rand der Verlustverteilung und damit VaR und Expected Shortfall. Das gilt auch für die bedingte Fassung, weil die Innovationen meist schwerer schwänzig sind als normal.

## Beispiele

- Die Konditionszahl der Kovarianzmatrix im Zahlenbeispiel beträgt 150,9324.
- Außer Stichprobe betragen die Portfoliovarianzen 0,1157 für CLA, 0,0928 für das Inverse-Varianz-Portfolio und 0,0671 für Hierarchical Risk Parity.
- Im Beispiel ist die Korrelation der beiden Strategien null, und die Renditen sind gaußisch.
- Im Beispiel 8.3 ist Σ gleich [[2, 1], [1, 1]]. Die Cholesky-Matrix L hoch minus 1 ist [[1, 0], [minus 0,5, 1]], und die Kovarianz der transformierten Schocks ist diag(2; 0,5). Nach Umsortierung der Komponenten wird L hoch minus 1 zu [[1, 0], [minus 1, 1]] und G zur Einheitsmatrix.
- Die Innovations-Kovarianz des VAR(5) für IBM und S&P 500 hat die Diagonale 48 und 30 und die Nebendiagonale 24, im vollen wie im vereinfachten Modell.
- Die Stichproben-Standardabweichungen der fünf Anleiherenditen, als Maß der zweiten Momente, sind 10 hoch minus 2 mal (2,53; 2,43; 1,97; 1,39; 0,53) für 30, 20, 10, 5 und 1 Jahr.
- Die bedingte Likelihood des vereinfachten VAR(5) liefert die Fehler-Kovarianzmatrix mit 48,328570, 24,361464 und 30,027406.
- Im VARMA(2,1) der Zinssätze ist die Schock-Kovarianz, angegeben als Σ mal 10 hoch 3, gleich [[3,58, 2,50], [2,50, 2,19]].
- Im Simulationsbeispiel (8.31) ist die Kovarianzmatrix der Schocks die Einheitsmatrix und positiv definit.
- Für das Marktmodell und die Stichprobenkovarianz der 13 Überschussrenditen unterscheiden sich die globalen Minimum-Varianz-Gewichte von Chicago Tribune deutlich: 0,1400 im Modell gegen 0,0168 in den Daten. Beide Portfolios geben Kimberly-Clark, New York Times und Procter & Gamble die größeren Gewichte. Die Modellgewichte lauten außerdem Alcoa 0,0117, A.G. Edwards −0,0306, Caterpillar 0,0792, Ford 0,0225, FedEx 0,0802, General Motors 0,0533, Hewlett-Packard −0,0354, Kimberly-Clark 0,2503, Mellon 0,0703, New York Times 0,1539, Procter & Gamble 0,2434 und Texas Instruments −0,0388.
- Die Datengewichte des globalen Minimum-Varianz-Portfolios lauten Alcoa −0,0073, A.G. Edwards −0,0085, Caterpillar 0,0866, Ford −0,0232, FedEx 0,0943, General Motors 0,0916, Hewlett-Packard 0,0345, Kimberly-Clark 0,2296, Mellon 0,0495, New York Times 0,1790, Procter & Gamble 0,2651, Chicago Tribune 0,0168 und Texas Instruments −0,0080.
- Die Hauptkomponentenanalyse der Stichprobenkovarianz der fünf Monats-Logrenditen von IBM, Hewlett-Packard, Intel, J.P. Morgan Chase und Bank of America hat die Eigenwerte 284,17, 112,93, 57,43, 46,81 und 29,87, die Anteile 0,535, 0,213, 0,108, 0,088 und 0,056 sowie die kumulierten Anteile 0,535, 0,748, 0,856, 0,944 und 1.
- Für Hang Seng und Nikkei 225 beträgt der EWMA-Parameter lambda etwa 0,9305.
- Im Beispiel ist die Kovarianz 338,44 geteilt durch 24 gleich 14,1. Das Regressions-Beta ist diese Kovarianzbeziehung geteilt durch die Benchmark-Abweichungsquadratsumme, 338,44 geteilt durch 338,83 gleich 1,0.
- Für die Aktien X und Y ist E(XY) = (4.000)(1.000)(0,5) + (−2.000)(0)(0,5) = 2.000.000, das Produkt der Mittel (1.000)(500) = 500.000 und die Kovarianz 1.500.000.
- Die Portfoliovarianz ist 9.000.000 + 250.000 + 2 mal 1.500.000 = 12.250.000.
- Für die Tagesüberschussrenditen von OIH, RKH und RTH, abzüglich 0,04/252, ist die annualisierte Kovarianz 252 mal die Stichprobenkovarianz. Die Matrix lautet zeilenweise 0,1109, 0,0200, 0,0183; 0,0200, 0,0372, 0,0269; 0,0183, 0,0269, 0,0420.
- Die negative kurzfristige Kovarianz der Elsevier-Aktien ENL und RUK erklärt, warum ihre Spread-Volatilität in den ersten sechs Monaten 1999 über beiden Einzelvolatilitäten liegt.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 248–267 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-014-p248-p267|S. 248–267]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-003-p039-p058|S. 39–58]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-004-p058-p077|S. 58–77]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-005-p077-p096|S. 77–96]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-006-p096-p115|S. 96–115]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-007-p115-p134|S. 115–134]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-022-p400-p419|S. 400–419]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-023-p419-p438|S. 419–438]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 438–457 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-024-p438-p457|S. 438–457]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-029-p533-p552|S. 533–552]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-030-p552-p571|S. 552–571]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-031-p571-p590|S. 571–590]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-032-p590-p609|S. 590–609]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-033-p609-p628|S. 609–628]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-034-p628-p647|S. 628–647]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-035-p647-p666|S. 647–666]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-036-p666-p685|S. 666–685]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-007-p115-p134|S. 115–134]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 134–153 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-008-p134-p153|S. 134–153]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 77–96 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-005-p077-p096|S. 77–96]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 191–210 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-011-p191-p210|S. 191–210]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 77–96 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-005-p077-p096|S. 77–96]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 305–324 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-017-p305-p324|S. 305–324]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 438–457 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-024-p438-p457|S. 438–457]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 457–476 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-025-p457-p476|S. 457–476]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-026-p476-p495|S. 476–495]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 495–514 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-027-p495-p514|S. 495–514]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 514–533 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-028-p514-p533|S. 514–533]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 552–571 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-030-p552-p571|S. 552–571]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-003-p039-p058|S. 39–58]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 77–96 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-005-p077-p096|S. 77–96]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 96–115 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-006-p096-p115|S. 96–115]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 115–134 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-007-p115-p134|S. 115–134]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 134–153 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-008-p134-p153|S. 134–153]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 172–191 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-010-p172-p191|S. 172–191]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-011-p191-p210|S. 191–210]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 210–229 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-012-p210-p229|S. 210–229]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 267–286 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-015-p267-p286|S. 267–286]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-006-p096-p115|S. 96–115]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-007-p115-p134|S. 115–134]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-002-p020-p039|S. 20–39]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-009-p153-p172|S. 153–172]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-015-p267-p286|S. 267–286]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-016-p286-p305|S. 286–305]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-022-p400-p419|S. 400–419]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-023-p419-p438|S. 419–438]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 780–799 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-042-p780-p799|S. 780–799]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]

## Verwandte Themen
