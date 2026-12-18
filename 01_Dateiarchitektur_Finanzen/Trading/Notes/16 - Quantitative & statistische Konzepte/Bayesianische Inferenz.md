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

# Bayesianische Inferenz


## Kurzdefinition

- Der probabilistisch korrekte Weg, die Klasse eines Ereignisses oder Objekts zu schätzen, ist das Bayes-Theorem, abgeleitet aus den Axiomen der Wahrscheinlichkeitstheorie.
- Eine Überzeugung auf probabilistisch korrekte Weise zu aktualisieren heißt, dass neue Information eine Vorüberzeugung gemäß dem Satz von Bayes verändert.
- Die Vorüberzeugung wird dabei entsprechend dem prognostischen Wert der neuen Information geändert.
- Bayesianische Inferenz verbindet eine Vorverteilung P(θ) mit den Daten zur Posteriorverteilung f(θ|X), auf der die statistische Inferenz beruht.

## Kernaussagen

- Jeder konkurrierende nichtlineare Modelltyp kann als Zustand einer Markov-Kette dargestellt werden. Diese Modellwahl verallgemeinert das in der bayesianischen Analyse übliche Odds-Ratio (Chen, McCulloch und Tsay, 1997).
- Die Schätzungen des Markov-Switching-Modells für die Wachstumsrate des realen US-GNP sind Posterior-Mittel und Posterior-Standardabweichungen eines Gibbs-Samplers mit 5000 Iterationen (McCulloch und Tsay, 1994).
- Die berichteten Schätzungen und Standardabweichungen des PCD-Modells für die IBM-Geschäfte vom 21. November 1990 sind Posterior-Mittel und Posterior-Standardabweichungen aus MCMC-Ziehungen mit 9500 Iterationen.
- McCulloch und Tsay (2000) erweitern das PCD-Modell zu einem hierarchischen Rahmen für alle 63 Handelstage vom 1. November 1990 bis 31. Januar 1991 mit mehr als 19.000 Beobachtungen; viele Parameterschätzungen werden in dieser Stichprobe signifikant.
- In der erweiterten Stichprobe liegt der Koeffizient von ln(Δti−1) im Modell für die Zeitdauer insgesamt zwischen 0,04 und 0,1, klein, aber signifikant.
- Es gibt zwei Ansätze: die klassische Schätzung durch Maximieren der Likelihood und die bayesianische Verbindung von Vorwissen und Daten.
- Nach der Definition der bedingten Wahrscheinlichkeit ist f(θ|X) = f(X|θ)P(θ) / f(X), wobei f(X) das Integral von f(X|θ)P(θ) über θ ist.
- Allgemein gilt f(θ|X) proportional zu f(X|θ)P(θ); Inferenz allein aus der Likelihood entspricht damit einem Bayes-Ansatz mit konstanter Priorverteilung.
- Eine konjugierte Priorverteilung gehört derselben Familie an wie die Posteriorverteilung und liefert für MCMC eine geschlossene bedingte Posterior.
- Die bedingten Verteilungen im Gibbs-Sampler heißen bedingte Posteriorverteilungen, weil sie die Parameter gegeben Daten, übrige Parameterwerte und das Modell beschreiben.
- Bayes-Lösungen existieren für alle zuvor behandelten Probleme; MCMC macht sie praktikabler, und in den meisten Fällen ähneln sie der klassischen Lösung.
- Result 12.1: Bei normaler Stichprobe mit unbekanntem Mittel µ und bekannter Varianz σ² und normalem Prior von µ mit Mittel µo und Varianz σ²o ist die Posterior normal mit µ* = (σ² µo + n σ²o x̄) / (σ² + n σ²o) und σ²* = σ² σ²o / (σ² + n σ²o).
- Mit der Präzision η = 1/σ² gilt η* = ηo + nη und µ* = (ηo/η*) µo + (nη/η*) x̄: die Posteriorpräzision ist die Summe der Präzisionen von Prior und Daten, der Posteriormittelwert ein präzisionsgewichtetes Mittel aus Prior- und Stichprobenmittel.
- Der Beitrag der Priorverteilung nimmt mit wachsendem Stichprobenumfang n ab; die Information über µ steckt im suffizienten Stichprobenmittel x̄ mit Präzision nη.
- Result 12.1a: Bei multivariater Normalstichprobe mit bekanntem Σ und normalem Prior (µo, Σo) ist die Posterior multivariat normal mit Σ* hoch −1 = Σo hoch −1 + n Σ hoch −1 und µ* = Σ*(Σo hoch −1 µo + n Σ hoch −1 x̄); n Σ hoch −1 ist die Präzisionsmatrix von x̄.
- Result 12.2: Normale Stichprobe mit gegebenem Mittel und unbekannter Präzision η, Gamma-Prior mit positiven α und β, ergibt eine Gamma-Posterior mit Parametern α + n/2 und β + Summe (xi − µ)²/2.
- Result 12.3: Bernoulli-Stichprobe mit Parameter θ und Beta-Prior (α, β) ergibt eine Beta-Posterior mit Parametern α + Summe xi und β + n − Summe xi.
- Result 12.4: Poisson-Stichprobe mit Parameter λ und Gamma-Prior (α, β) ergibt eine Gamma-Posterior mit Parametern α + Summe xi und β + n.
- Eine multivariate Fassung von Result 12.1 ist für MCMC bei linearen Regressionsmodellen besonders nützlich (Box und Tiao, 1973).
- Result 12.6: Stichprobe aus der negativen Binomialverteilung mit festem m und Beta-Prior (α, β) für λ ergibt eine Beta-Posterior mit Parametern α + m n und β + Summe xi.
- Result 12.7 zerlegt die zweidimensionale Prior als P(µ, η) = P(µ|η)P(η): bedingt auf η = ηo ist µ normal mit Mittel µo und Präzision τo ηo, und η ist marginal gamma mit α und β.
- Die bedingte Posterior von µ gegeben η = ηo ist normal mit µ* = (τo µo + n x̄)/(τo + n) und Präzision η* = (τo + n) ηo.
- Die marginale Posterior von η ist gamma mit α + n/2 und β* = β + (1/2) Summe (xi − x̄)² + τo n (x̄ − µo)² / (2(τo + n)).
- Result 12.8: Bei normaler Stichprobe mit Mittel null und unbekannter Varianz σ² und invertierter Chi-Quadrat-Prior mit v Freiheitsgraden, also (vλ)/σ² ∼ χ²v, ist die Posterior ebenfalls invertiert chi-quadrat mit v + n Freiheitsgraden, (vλ + Summe a²i)/σ² ∼ χ² von v+n.
- Bekannte Größen der Prior wie βo, Σo, λ, v, φo und σ²o heißen Hyperparameter; typisch setzt man βo = 0, φo = 0 und Σo diagonal mit großen Diagonalelementen, und die Priors der Teilparameter sind unabhängig.
- Für die Regression mit AR(1)-Fehlern lauten die konjugierten Priors β ∼ N(βo, Σo), φ ∼ N(φo, σ²o) und (vλ)/σ² ∼ χ²v.
- Die bedingte Posterior von β gegeben φ und σ² ist multivariat normal mit Σ* hoch −1 = (Summe xo,t xo,t′) / σ² + Σo hoch −1 und β* = Σ* mal [(Summe xo,t xo,t′ / σ²) β̂ + Σo hoch −1 βo], wobei yo,t = yt − φ yt−1 und xo,t = xt − φ xt−1.
- Die bedingte Posterior von φ ist normal; ihre Präzision ist (Summe z²t−1)/σ² + 1/σ²o, und der Mittelwert gewichtet die Kleinste-Quadrate-Schätzung φ̂ mit der Prior.
- Die bedingte Posterior von σ² ist invertiert chi-quadrat: (vλ + Summe a²t)/σ² ∼ χ² mit v + (n − 1) Freiheitsgraden, at = zt − φ zt−1.
- Im Zinsbeispiel sind die Priors β ∼ N(0, 4), φ ∼ N[0, diag(0,25, 0,16)] und (10 × 0,05)/σ² ∼ χ² mit 10 Freiheitsgraden.
- Für die Ausreißererkennung sind die Priors φ ∼ N(φo, Σo), (vλ)/σ² ∼ χ²v, ϵ ∼ Beta(γ1, γ2) und βt ∼ N(0, ξ²).
- Im AR(3)-Beispiel sind φ ∼ N(0, 0,25 I3), (5 × 0,00256)/σ² ∼ χ² mit 5 Freiheitsgraden, γ1 = 5, γ2 = 95 und ξ² = 0,1; 0,00256 liegt bei σ̂²/5 und ξ² bei 9 σ̂², die erwartete Ausreißerquote ist 5 Prozent.
- Für das stochastische Volatilitätsmodell wird die Prior als p(β, ω) = p(β)p(ω) zerlegt, also unabhängig für Mittel- und Volatilitätsgleichung.
- Beim Markov-Switching-Modell haben MCMC-Verfahren gegenüber der traditionellen Likelihood viele Vorteile, weil die Likelihood eine Mischung über alle Zustandskonfigurationen ist; Gibbs-Sampling braucht nur die bedingten Posterior-Verteilungen.
- Als konjugierte Priors werden βi ~ N(βio, σ²io) und ei ~ Beta(γi1, γi2) verwendet; der Prior von αij ist gleichverteilt über ein festgelegtes Intervall, und weil αij nichtlinear in der Likelihood ist, wird er mit Griddy Gibbs gezogen.
- Die bedingte Posterior-Verteilung von βi hängt nur von den Daten im Zustand i ab und ist normal: mit rit = rt/√ht bei st = i und sonst 0, ni Beobachtungen und Mittel r̄i gilt 1/σ²i* = ni + 1/σ²io und β*i = σ²i* (ni r̄i + βio/σ²io).
- Die Posterior-Verteilung von ei ist Beta(γi1 + ℓi, γi2 + ni − ℓi); ℓ1 zählt die Wechsel von Zustand 1 nach 2, ℓ2 die umgekehrten Wechsel, und ni ist die Zahl der Beobachtungen in Zustand i.
- Prognosen unter MCMC entstehen, indem das angepasste Modell in jeder Gibbs-Iteration Realisationen für den Prognosezeitraum erzeugt; Punktprognosen sind die Stichprobenmittel, und die Stichproben-Standardabweichungen dienen als Varianzen der Prognosefehler.
- MCMC berücksichtigt in der Prognose die Parameterunsicherheit, während das GARCH-Modell die Parameter als fest gegeben behandelt, und liefert eine prädiktive Verteilung der Volatilität, die informativer ist als eine Punktprognose und die Quantile für Value at Risk liefern kann.
- Die Recheneffizienz der Volatilitätsprognose lässt sich mit Importance Sampling erhöhen, siehe Gelman, Carlin, Stern und Rubin (2003).
- Ward Edwards (1968): Menschen sind konservative Verarbeiter fehlbarer Information. Experimente vergleichen ihr Verhalten mit dem Satz von Bayes, der formal optimalen Regel, wie Meinungen auf neue Information hin zu revidieren sind.
- Die Meinungsänderung ist sehr geordnet und gewöhnlich proportional zu den aus dem Satz von Bayes errechneten Zahlen, aber dem Betrag nach zu klein.
- Eine brauchbare erste Näherung lautet, dass zwei bis fünf Beobachtungen nötig sind, um die Arbeit einer einzigen Beobachtung zu leisten, wenn ein Mensch seine Meinung ändern soll.
- Ein echter Bayesianer hätte nach einem falschen Ausgang die zugewiesene Wahrscheinlichkeit stark gesenkt. Tetlocks Experten taten das nicht; ihre beurteilten Wahrscheinlichkeiten vor und nach dem widerlegten Ereignis blieben fast gleich.
- Bei ungenauen Prognosen lagen beurteilte Prior, beurteilte Posterior und bayesianisch vorhergesagte Posterior bei: Sowjetunion 0,74, 0,70 und 0,49; Südafrika 0,72, 0,69 und 0,42; EWU 0,66, 0,68 und 0,45; Kanada 0,65, 0,67 und 0,39.
- Bei zutreffenden Prognosen lagen dieselben drei Werte bei: Sowjetunion 0,69, 0,83 und 0,80; Südafrika 0,70, 0,77 und 0,82; EWU 0,71, 0,78 und 0,85; Kanada 0,68, 0,81 und 0,79.
- Ward Edwards (1968) vergleicht menschliches Verhalten mit dem Satz von Bayes, der formal optimalen Regel, wie Meinungen anhand neuer Information zu revidieren sind.
- Die Meinungsänderung ist sehr geordnet und gewöhnlich proportional zu den aus dem Satz von Bayes berechneten Zahlen, aber im Ausmaß unzureichend.
- Eine brauchbare erste Näherung an die Daten: Es braucht irgendwo zwischen zwei und fünf Beobachtungen, um die Wirkung einer einzigen Beobachtung auf die Meinungsänderung zu leisten.
- Die Anleger in Arbitragefonds sind Bayesianer. Sie haben Prior-Überzeugungen über die erwartete Rendite jedes Arbitrageurs und bilden die Posterior-Überzeugung über seine künftigen Renditen allein aus diesem Prior und den beobachteten Arbitragerenditen.
- Sie erschließen das strukturelle Preismodell nicht aus vergangenen Renditen, weil es hinreichend nichtstationär und hochdimensional ist. Sie kennen die Strategie nicht, die Arbitrageure halten ihr Wissen geheim, und selbst bei mehr Information wäre schwer zu prüfen, ob das Gehörte stimmt; deshalb nutzen sie einfache Aktualisierungsregeln auf Basis der vergangenen Performance.
- Wie stark die verwalteten Mittel auf vergangene Performance reagieren, ist die Lösung eines Signal-Extraction-Problems mit drei Ursachen schlechter Performance: ein Zufallsfehler, eine Vertiefung der Noise-Trader-Stimmung, also Pech, oder geringere Fähigkeit.
- Hohe Streuung der Fähigkeit im Querschnitt erhöht die Reaktion der angelegten Mittel auf vergangene Performance. Hohe Varianz der Noise-Trader-Stimmung im Verhältnis zur Streuung der unbeobachteten Fähigkeit senkt diese Reaktion.
- Ist die Fähigkeit bekannt oder variiert sie nicht zwischen den Arbitrageuren, lässt sich schlechte Performance nur einer Vertiefung des Noise-Trader-Schocks oder einem reinen Störterm zuschreiben, und die geschätzte künftige Rendite des Arbitrageurs steigt. Geld gerade dann abzuziehen, wenn die erwartete Rendite am höchsten ist, ist die rationale gemeinsame Inferenz von unbeobachteter Fähigkeit und künftigen Gelegenheiten aus vergangenen Renditen.
- Edwards (1968) beschreibt Konservatismus: Personen ändern ihre Überzeugungen angesichts neuer Evidenz in die richtige Richtung, aber dem Betrag nach zu wenig gegenüber einem rationalen Bayesianer, und das umso stärker, je objektiv nützlicher die neue Evidenz ist.
- Die Meinungsänderung ist nach Edwards gewöhnlich proportional zu den aus dem Bayes-Theorem berechneten Größen, aber im Ausmaß unzureichend; als erste Näherung brauchen zwei bis fünf Beobachtungen so viel wie eine Beobachtung, um die Meinung zu verschieben (Edwards 1968, S. 359).
- Auf Gewinnmeldungen angewendet heißt das: die Anleger aggregieren die neue Gewinnzahl nicht richtig mit ihrer Vorinformation zur Posterior-Schätzung und untergewichten nützliche statistische Evidenz gegenüber der weniger nützlichen Evidenz, aus der die Vorüberzeugung entstand.
- Sie halten die Gewinnzahl womöglich für stark vorübergehend und bleiben teilweise bei der alten Gewinnschätzung, sodass der Kurs nur teilweise reagiert.
- Im Münzbeispiel ist die Münze unfair und zeigt in Wahrheit in 70 Prozent der Fälle Kopf. Der Beobachter weiß das nicht und startet mit gleicher Wahrscheinlichkeit für eine 70-Prozent-Kopf- und eine 70-Prozent-Zahl-Münze.
- Nach n mal Kopf hintereinander hebt der rationale Bayesianer die Wahrscheinlichkeit der Kopf-Münze entlang der Bayes-Regel; eine Versuchsperson unterreagiert zuerst und springt nach einigen Köpfen zu dem Schluss, die Münze sei noch sicherer eine 70-Prozent-Kopf-Münze, als sie es ist, weil die Serie repräsentativ wirkt.
- Im Sentiment-Modell aktualisiert der Anleger die Wahrscheinlichkeit q_t, dass Modell 1 den aktuellen Gewinnschock erzeugt, bayesianisch, obwohl sein Gewinnmodell falsch ist: q_t = Pr(S_t = 1 | Y_t, Y_{t−1}, q_{t−1}).
- Zwei aufeinanderfolgende Schocks desselben Vorzeichens senken q, das Gewicht von Modell 2 steigt; ein Schock mit entgegengesetztem Vorzeichen erhöht q, das Gewicht des mean-reverting Modells 1 steigt.
- Anders als in einem üblichen Lernmodell wechselt er nie das Prognosemodell. Selbst nach einer sehr langen Gewinnreihe geht er nicht zu einem Random Walk über; er lernt nur, welches der beiden Regime gerade erzeugt.
- Mathematisch würde er den wahren Random Walk irgendwann lernen, wenn dieser im Träger seiner Vorverteilung läge; psychologisch lernen Menschen langsam und lösen Konservatismus und Repräsentativität schwer ab.
- Für verallgemeinerte lineare gemischte Modelle des Kreditrisikos ist eine bayesianische Inferenz mit Markov-Chain-Monte-Carlo attraktiv, weil sie komplexere Modelle zulässt als der Likelihood-Rahmen, etwa seriell abhängige zufällige Effekte.
- Der bayesianische Zugang passt zur erheblichen Parameterunsicherheit im Portfolio-Kreditrisiko, besonders bei höher gerateten Gegenparteien mit spärlichen Ausfalldaten.
- A-priori-Verteilungen drücken Meinungen über die Parameter vor der Datenanalyse aus. Mit den Daten und dem Satz von Bayes entsteht die Posterior-Verteilung. So lässt sich Parameterinformation aus nichtstatistischen Industriemodellen mit der Evidenz historischer Daten verbinden.
- McNeil und Wendin (2003) passen das Ausfallmodell bayesianisch mit Markov-Chain-Monte-Carlo an und können Modelle schätzen, in denen die zufälligen Effekte eine autoregressive Zeitreihenstruktur haben.
- Wendin und McNeil (2004) zeigen, wie zufällige Effekte in geordnete Probit-Modelle für Rating-Migrationen eingehen, und diskutieren die bayesianische Inferenz dafür.
- Das Dirichlet-gewichtete universelle Portfolio verwendet auf dem Portfolio-Simplex die Vorverteilung Dirichlet(1/2, …, 1/2). Das bis zur Zeit n erreichte Vermögen ist das Integral von S_n(b, x^n) nach diesem Maß.
- Larson (1986) beschränkt die Tagesrenditen auf eine endliche Menge und erreicht mit einem Compound-Bayes-Ansatz für jedes noch so kleine δ > 0 ein Vermögensverhältnis zum besten konstant rebalancierten Portfolio von mindestens e hoch minus δ n.
- Die Informationsfiltration beruht auf einem bayesianischen Modell der Assetpreise; ein empirischer Bayes-Schätzer der aktuellen Preisdynamik wird aus der Preishistorie gebildet.
- Der Bayes-Schätzer der Renditerate α(t) ist die bedingte Erwartung gegeben die Preise bis t und damit die Prognose mit minimalem mittlerem quadratischem Fehler.
- Die Posteriorverteilung ist normal: der Posterior-Mittelwert zieht den Prior-Mittelwert um einen Term nach, der die Abweichung der durchschnittlichen Logpreisänderung vom Prior mit der Matrix I minus idiosynkratische Varianz mal inverser Gesamtkovarianz gewichtet.
- Beim nächsten Rebalancing wird dieser Posterior zum nächsten Prior und mit den neuen Preisen Y(t+τ) per Bayes aktualisiert.
- Im empirischen Bayes gelten die Priorparameter nur für den letzten Rebalancing-Zyklus und werden nur aus den Daten dieses Intervalls geschätzt; Kontrollgrenzen machen die jüngsten Daten informativ für einen Wechsel der Dynamik.
- Proposition 1: Der empirische Bayes-Schätzer aus den Inkrementen der Logpreise konvergiert mit feiner werdender Zeitpartition gegen den Bayes-Schätzer.
- Ist das Preismodell korrekt, hat der empirische Bayes-Schätzer einen kleineren mittleren quadratischen Fehler als der Maximum-Likelihood- und der James-Stein-Schätzer.
- Ist das Modell korrekt, die Zahl der latenten Faktoren aber unbekannt, bleibt der zusätzliche Schätzfehler nach vergleichbaren Modellen klein (MacLean und Weldon 1996).
- Die Logrendite-Inkremente haben einen Bayesschen Rahmen. Der zufällige erwartete Renditevektor ist normal mit Mittel μ und Kovarianz Γ, die idiosyncratischen Inkremente sind normal und unabhängig davon. Die Assetpreise hängen von diesen Hyperparametern ab.
- Aus dem Satz von Bayes ist die Posteriorverteilung des erwarteten Renditevektors gegeben die Logpreise am Horizont wieder normal. Der Posterior-Mittelwert ist eine Schrumpfung der Beobachtung zum großen Mittel.
- Über aufeinanderfolgende Planfenster kann der Mittelwert statt mit dem großen Mittel mit dem vorherigen Posterior-Mittel gemischt werden. Das glättet die Schätzung über die volle Historie.
- Die Entscheidung im einzelnen Planzyklus ist bei gegebener Verteilung pfadunabhängig. Die Historie wirkt nur dadurch, dass sie am Start des nächsten Zyklus die Verteilung aktualisiert.
- Eine bayesianische Fassung von Ockhams Rasiermesser nach Jefferys und Berger (1992) soll zeigen, dass zusätzliche justierbare und nicht direkt beobachtbare Parameter die wissenschaftliche Prüfbarkeit eines Entscheidungskriteriums verschlechtern.
- Wer einfacheren Hypothesen eine höhere A-priori-Wahrscheinlichkeit gibt, kann das Urteil ausdrücken, dass die einfachere Hypothese eher richtig ist; eine Hypothese mit weniger justierbaren Parametern erhält zudem automatisch eine höhere A-posteriori-Wahrscheinlichkeit, weil ihre Prognosen scharf sind.
- Die Posterior-Odds von H0 gegen HA sind der Bayes-Faktor mal den Prior-Odds; der Bayes-Faktor ist das Verhältnis der Likelihoods der tatsächlich beobachteten Entscheidung.
- Hat H0 weniger justierbare Parameter, kann die Likelihood einer großen Menge möglicher Beobachtungen unter H0 kleiner sein als unter HA; auf der komplementären Menge ist sie dann höher, und liegt die beobachtete Entscheidung dort, begünstigt der Bayes-Faktor H0.
- Ohne einen Grund, der stärker parametrisierten Alternative eine höhere Prior-Wahrscheinlichkeit zu geben, begünstigen die Posterior-Odds deshalb die schärfere Hypothese.
- Das Decay-Rate-Kriterium macht eine schärfere Prognose als der übliche CRRA-Potenznutzen ohne Benchmark, wenn sich der Benchmark des Agenten genauer bestimmen lässt als der unterstellte exogene Krümmungsparameter; der Fragebogen von Barsky und anderen (1997) gilt dafür als problematisch.
- Bei Fondsmanagern und ihren Anlegern ist der Benchmark ein beobachtbares Portfolio, im Beispiel der S&P 500; eine Anzeige von Standard and Poor's nennt unabhängig erhobene 3,5 Billionen Dollar, die professionell mit dem Ziel angelegt sind, diesen Index zu schlagen.
- In diesem Fall hat das Kriterium keinen justierbaren Parameter und macht die schärfsten überhaupt möglichen Prognosen.
- Die Likelihoods müssen berechnet werden, bevor die Entscheidung beobachtet wird: Parameter nachträglich so zu setzen, dass sie die Beobachtung exakt erklären, und die Likelihood dann auf 1 zu setzen, macht eine hinreichend flexible Hypothese nach Popper (1977) unwiderlegbar und damit unwissenschaftlich.
- Der Schlüssel des volatilitätsbasierten Ansatzes ist eine Art bayesianisches Schließen, das die Schätzungen von Volumen und Volatilität mit jedem frischen Satz von Marktbeobachtungen aktualisiert.
- Half-Kelly entspricht dem Mittel aus der eigenen Edge-Schätzung und der Alternative mit Edge null, dass der Markt künftige Werte perfekt vorhersagt. Das ist ein behelfsmäßiger Bayes-Schritt angesichts der Schwierigkeit, Märkte zu schlagen.
- Nach w Gewinnen in N Versuchen ist die Posterior-Dichte der wahren Gewinnwahrscheinlichkeit proportional zum Prior mal der binomialen Likelihood, Gleichung 8.21. Die Likelihood hat Mittel p mal N, Gleichung 8.22.
- Maximale Unwissenheit setzt den Prior gleich der Gleichverteilung von 0 bis 1. Ein Prior nur bis 0,75 kann die Schätzung vorsichtig nach unten ziehen.
- Mit der Gleichverteilung ist die Posterior gleich (N plus 1) Fakultät durch w Fakultät durch (N minus w) Fakultät, mal p hoch w mal (1 minus p) hoch (N minus w), Gleichung 8.23.
- Der Posterior-Mittelwert ist (w plus 1) durch (N plus 2), Gleichung 8.24. Sechs Gewinne aus zehn legen naiv 0,6 nahe und überschätzen immer. Der Prior nimmt den Beobachtungen Gewicht.
- Bei sechs Gewinnen aus zehn liegen etwa 27 Prozent der Posterior-Masse unter 0,5, der Trade kann eine negative Erwartung haben, Abbildung 8.9. Die Varianz von p steht in Gleichung 8.25, die Standardabweichung in diesem Beispiel ist 0,137.
- Kann die Gewinnwahrscheinlichkeit nur zwei Werte annehmen, ist die Kelly-Quote 2 mal die mittlere Gewinnwahrscheinlichkeit minus 1, Gleichungen 8.27 und 8.28. Zusammen mit dem Posterior-Mittel wird f gleich (2w minus N) durch (N plus 2), Gleichung 8.29.
- Gegenüber der naiven Quote mit p gleich w durch N ist dieses f immer um den Faktor N durch (N plus 2) kleiner, Gleichung 8.30. Die naive Schätzung setzt zu hoch. Nach 100 Versuchen beträgt der Abstand nur noch 2 Prozent und verschwindet für großes N.
- Die Delta-Methode setzt die Varianz von f gleich dem Quadrat der Ableitung von f nach p mal der Varianz von p, Gleichung 8.31. Daraus ist die Varianz von f das Vierfache der Varianz von p, Gleichung 8.32. Bei sechs aus zehn ist die Standardabweichung von f etwa 0,274, bei 60 aus 100 nur 0,097.
- Für eine theoretische Gewinnwahrscheinlichkeit von 0,6 fällt die Standardabweichung der Kelly-Quote mit der Stichprobengröße, Abbildung 8.10.

## Funktionsweise

- Es setzt drei Größen ein: den Basisanteil der gesuchten Klasse, den Basisanteil der Personen oder Fälle mit dem beobachteten Merkmalsmuster und die bedingte Wahrscheinlichkeit dieses Musters, gegeben die Zugehörigkeit zur Klasse.
- Daraus folgt die bedingte Wahrscheinlichkeit, dass der Fall zur Klasse gehört, gegeben das beobachtete Merkmalsmuster.
- Die Indikatoren It ∈ {1, …, 7} haben die Priorwahrscheinlichkeiten pi aus Tabelle 12.3; die Posterior ist pit = pi qit / Summe pj qjt, mit qit = Φ[(yt − zt − µi)/ϖi].
- Ist die Ziehung It = j, setzt man ct = µj und Ht = ϖ²j und zieht die Logvolatilität gemeinsam aus dem angenäherten linearen Gauß-Zustandsraummodell.
- Die bedingte Posterior-Dichte von αij ist keine bekannte Verteilung; für st = i ist sie proportional zu −1/2 [ln ht + (rt − βi√ht)²/ht], wobei ht den Parameter αij enthält, und wird auf einem Gitter ausgewertet, zum Beispiel 0 ≤ α11 < 1 − α12.
- Die Zustände sj werden einzeln gezogen: P(sj = 1) ist die mit der Likelihood gewichtete Übergangswahrscheinlichkeit P(sj = 1 | sj−1, sj+1) L(sj = 1), geteilt durch die Summe derselben Größen für beide Zustände, und die Ziehung nutzt eine Gleichverteilung auf [0, 1].
- Dabei ist L(sj = i) proportional zu exp(fji), und fji ist die Summe von t = j bis n von −1/2 [ln ht + a²t/ht], mit at = rt − β1√ht in Zustand 1 und at = rt − β2√ht sonst.
- Sind e1 und e2 klein, sind aufeinanderfolgende Zustände stark korreliert, und es ist effizienter, mehrere sj gemeinsam zu ziehen; der Aufwand, alle Zustandskonfigurationen aufzuzählen, wächst mit dieser Zahl schnell.
- Die Anfangsvolatilität h1 wird gleich der Stichprobenvarianz von rt gesetzt; sie als weiteren Parameter zu schätzen ist möglich, der Effekt des Festlegens wird aber in den meisten Anwendungen, besonders bei großer Stichprobe, als vernachlässigbar erwartet.

## Voraussetzungen

- Prior der Renditeraten ist multivariat normal, die Logpreise sind bedingt und marginal normal; die marginale Kovarianz ist t zum Quadrat mal Prior-Kovarianz plus t mal idiosynkratische Varianz.
- Die Prior-Kovarianz zerlegt sich in latente Faktoren, deren Zahl strikt kleiner ist als die Zahl der riskanten Assets; eine Maximum-Likelihood-Faktoranalyse trennt dann Ladungen und diagonale spezifische Varianz (Lawley und Maxwell 1971).
- Ein gemeinsamer Prior-Mittelwert aller Titel entspricht einer langfristigen Rendite; alternativ kann jede Titelklasse einen eigenen Mittelwert haben.
- Die Verteilung der zufälligen Raten gilt nur bis zum nächsten Rebalancing und kann sich dort ändern; dazwischen ist sie eine Näherung.

## Anwendung im Trading

- Ohne diese fortlaufende Anpassung an die wechselnde Marktteilnahme bleiben Gewinne liegen, wenn der Handel anzieht, und in langsameren Märkten werden Gewinne nicht mitgenommen.
- Das kann Frustration erzeugen und den folgenden Handel stören.

## Regeln und Kriterien


## Risiken und Grenzen

- Weil Intuition nach Ähnlichkeit zum Stereotyp urteilt und nicht nach dem Bayes-Gesetz, unterläuft der Basisratenfehlschluss, also das Übergehen der Basisraten der Lage.
- Terroristen sind sehr selten und haben damit eine sehr niedrige Basisrate; unter allen Personen mit denselben auffälligen Merkmalen wie die Attentäter des 11. September 2001 ist der Anteil tatsächlicher Terroristen extrem klein, vielleicht nur eine Person von einer Million.
- Diese Basisrate ist für die Wahrscheinlichkeit entscheidend und wird vernachlässigt, weil die intuitive Beurteilung an den aufmerksamkeitsstarken Merkmalen hängt.
- Fehler bei der Schätzung des Mittelwerts haben bei weitem den größten Einfluss auf die Portfolioentscheidung (Chopra und Ziemba 1993); die Volatilitäten sind in diesem Modell nicht stochastisch, die mittleren Raten schon.
- Fehler aus einem falschen Modell können sich mit dem Schätzfehler vermischen.
- Das Modell verallgemeinert die Zufallskoeffizienten von Browne und Whitt (1996) auf mehrere Assets; beobachtbare Zustandsvariablen wären eine Alternative (Xia 2001, Brennan 1998).

## Beispiele

- Für das univariate SV-Modell der monatlichen S&P-500-Logrenditen sind die Priors µ ∼ N(0, 4), α ∼ N[(0, 0,6)′, diag(0,25, 0,04)] und (10 × 0,1)/σ²v ∼ χ² mit 10 Freiheitsgraden.
- Die Priors sind relativ nichtinformativ; die Posterioren in Abbildung 12.5, gestrichelt die Prior und durchgezogen die Posterior aus 2000 Gibbs-Iterationen, sind besonders für µ und σ²v konzentriert.
- Die Posteriormittel und Standardfehler sind µ 0,409 (0,157), α0 0,454 (0,068), α1 0,837 (0,025) und σ²v 0,086 (0,007).
- Andere Startwerte, Priors und Iterationszahlen lassen die Ergebnisse stabil; Effizienz und Ergebnis des Griddy Gibbs hängen von der Spanne für ht ab.
- Im bivariaten Modell sind die Priors βi0 ∼ N(0, 4), αi ∼ N[(0, 0,7)′, diag(0,25, 0,04)], γ0 ∼ N(0, 1), (10 × 0,1)/σ²iv ∼ χ²10 und (5 × 0,2)/σ²u ∼ χ²5, ebenfalls relativ nichtinformativ.
- Für die Kovarianz von (εt, ηt) wird ω = σ²η(1 − ρ²) als inverse Gamma mit Hyperparametern (γ0/2, γ1/2) und ϕ|ω ∼ N(0, ω/2) angesetzt; die gemeinsame Posterior zerfällt in eine Normalverteilung für ϕ und eine inverse Gamma für ω.
- Es gilt ϕ ∼ N(ϕ̃, ω / (2 + e′e)) mit ϕ̃ = e′η / (2 + e′e), und ω ∼ IG von (n + 1 + γ0)/2 und (1/2)[γ1 + η′η − (e′η)² / (2 + e′e)].
- Daraus folgen σ²η = ω + ϕ² und ρ = ϕ/ση; die Dichte einer IG(α, β) ist β^α / Γ(α) mal ω hoch −(α+1) mal exp(−β/ω) für ω > 0, mit α > 2 und β > 0.
- Für die monatlichen S&P-500-Logrenditen von Januar 1962 bis November 2004, 515 Beobachtungen, läuft Gibbs-Sampling mit FFBS über 2000 plus 8000 Iterationen, davon die ersten 2000 als Burn-in; mit Leverage ist das Posterior-Mittel von ρ gleich −0,3892 bei Standardfehler 0,0292, etwa −0,39 und nahe dem in der Literatur üblichen Wert.
- Dieselbe Schätzung mit Leverage liefert die Posterior-Mittel μ = 0,0081, σo = 0,0764, α = −0,0616 und ση = 2,5639 mit Standardfehlern 0,0274, 0,0255, 0,1186 und 0,3924; ohne Leverage μ = 0,0080, σo = 0,0775, α = −0,0613 und ση = 2,5827 mit Standardfehlern 0,0279, 0,0266, 0,1164 und 0,3783.
- Für General Electric von Januar 1926 bis Dezember 1999 sind die Priors β1 ~ N(0,3, 0,09), β2 ~ N(1,3, 0,09) und ei ~ Beta(5, 95); Griddy Gibbs nutzt 400 gleichabständige Punkte auf αi0 in [0, 6,0], αi1 in [0, 1] und αi2 in [0, 0,5] mit der Nebenbedingung αi1 + αi2 < 1.
- Der GE-Sampler läuft 5000 plus 2000 Iterationen, und nur die letzten 2000 gehen in die Inferenz ein; die Startwerte sind ei = 0,1, s1 als Bernoulli-Ziehung mit gleichen Wahrscheinlichkeiten sowie α1 = (1,0, 0,6, 0,2)' und α2 = (2, 0,7, 0,1)'.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 77–96 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-005-p077-p096|S. 77–96]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 495–514 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-012-p210-p229|S. 210–229]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-034-p628-p647|S. 628–647]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-035-p647-p666|S. 647–666]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-036-p666-p685|S. 666–685]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-037-p685-p704|S. 685–704]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 96–115 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-006-p096-p115|S. 96–115]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 134–153 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-008-p134-p153|S. 134–153]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 533–552 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-029-p533-p552|S. 533–552]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 96–115 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-006-p096-p115|S. 96–115]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 134–153 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-008-p134-p153|S. 134–153]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 381–400 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-016-p286-p305|S. 286–305]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 59–78 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-004-p059-p078|S. 59–78]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-012-p144-p163|S. 144–163]]

## Verwandte Themen
