---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Modelle"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Logistische Regression


## Kurzdefinition

- Die logistische Regression setzt hier ln[p / (1−p)] = x β, also p = exp(x β) / [1 + exp(x β)], und hält damit eine Wahrscheinlichkeit im Einheitsintervall.

## Kernaussagen

- Neben der multiplen Diskriminanzanalyse ist die Logit-Analyse ein übliches Verfahren, die Gewichte eines Kredit-Scores zu bestimmen.
- Die Logit-Analyse beruht auf anderen statistischen Annahmen als die Diskriminanzanalyse und liefert einen Score zwischen null und eins, der die Ausfallwahrscheinlichkeit angibt.
- Ohlson, Journal of Accounting Research, Frühjahr 1980, gibt ein frühes Logit-Modell der Insolvenz. Die Größe ist der natürliche Logarithmus des Gesamtvermögens geteilt durch den impliziten BSP-Preisdeflator mit Basis 100 im Jahr 1978.
- Der Working-Capital-Flow ist der Cashflow aus der Geschäftstätigkeit plus Änderungen der übrigen Working-Capital-Posten.
- Der Score y wird mit e ungefähr 2,718282 in eine Insolvenzwahrscheinlichkeit transformiert.
- Die im Text abgedruckten Koeffizienten sind 1,32, 0,407 auf die Größe, 6,03 auf Gesamtverbindlichkeiten zu Gesamtvermögen, 1,43 auf Working Capital zu Gesamtvermögen, 0,0757 auf kurzfristige zu gesamten Umlaufgrößen, 2,37 auf den Nettogewinn zu Gesamtvermögen, 1,83 auf den Working-Capital-Flow zu den Gesamtverbindlichkeiten, 0,285 auf negativen Gewinn in den letzten zwei Jahren, 1,72 darauf, dass die Verbindlichkeiten das Vermögen übersteigen, und 0,521 auf die Gewinnänderung relativ zur Summe der Absolutbeträge des aktuellen und des vorigen Gewinns.
- Ein Cutoff von 0,038 minimierte bei Ohlson die Gesamtzahl der Fehler vom Typ I und Typ II, unter der Annahme gleich teurer Fehler.
- Die Schätzungen sind alt und neu zu schätzen. Nicht-Accounting-Information kann eingehen. Konditionale Modelle können sich zwischen Rezession und Boom unterscheiden.
- Logit-Scores und Z-Scores ergänzen das Urteil des Analysten. Kombinierte Scores sind typischerweise ein Rang von eins bis sieben oder eins bis neun.
- Die Logit-Normal-Mischung setzt Q = F(µ + σΨ) für standardnormales Ψ, mit der Verteilungsfunktion der logistischen Verteilung F(x) = (1 + exp(−x))⁻¹.
- Als Link in Einfaktor-Bernoulli-Mischungen mit Kovariaten dient neben der Normalverteilung die logistische Funktion, in pi(Ψ) = h(µ + β′xi + σΨ).
- Das Logit-Normal-Mischungsmodell ist als Einfaktor-Version von CreditPortfolioView von Wilson (1997a,b) zu lesen. Einzelheiten stehen in Abschnitt 5 von Crouhy, Galai und Mark (2000).
- Werden zwei der Größen π, π2 und ρY festgehalten, liegen µ und σ fest, und die gemeinsamen Ausfallwahrscheinlichkeiten höherer Ordnung folgen automatisch. Die Integrale für die Verteilung von M und für πk sind numerisch auszuwerten.
- In Abbildung 8.3 hat bei π = 0,049 und π2 = 0,00313 die Logit-Normal-Mischung den schwersten Rand der vier verglichenen Mischungen. Die Ränder trennen sich erst um das 99-Prozent-Quantil, in der Abbildung bei der Linie 10⁻².
- Tabelle 8.6 gibt für die Logit-Normal-Mischung bei gleichen π und π2 wie die übrigen Modelle für CCC µ = −1,56 und σ = 0,553, für B µ = −3,1 und σ = 0,556 und für BB µ = −4,71 und σ = 0,691.

## Funktionsweise

- Für die Wahrscheinlichkeit p_i einer Preisänderung genügt wegen der binären Variablen A_i der Logit auf Elementen der Informationsmenge des vorherigen Trades.
- Gegeben A_i = 1 ist auch die Richtung binär, und δ_i = P(D_i = 1 | A_i = 1) folgt einem eigenen Logit ln[δ_i / (1−δ_i)] = z_i γ.
- Die Parameter λ der geometrischen Verteilung für die Größe der Preisänderung werden ebenfalls logit-transformiert, getrennt für Anstieg und Rückgang, damit λ_{j,i} in [0, 1] liegt.
- Die Zerlegung erzwingt eine natürliche Reihenfolge: D_i ist nur bei A_i = 1 definiert, und die Größe S_i ist nur sinnvoll, wenn A_i = 1 und die Richtung gegeben sind.
- Weil sich Ni bei 0 häuft, wird die bedingte Wahrscheinlichkeit p(Ni = 0 | Δti, Fi−1) als Logit-Modell logit[α0 + α1 ln(Δti)] angesetzt, mit logit(x) = exp(x)/[1 + exp(x)].
- Für Ni > 0 gilt Ni ∼ 1 + g(λi), wobei g(λ) eine geometrische Verteilung mit Parameter λ in (0, 1) ist und λi = exp[γ0 + γ1 ln(Δti)] / (1 + exp[γ0 + γ1 ln(Δti)]).
- McCulloch und Tsay (2000) verwenden verallgemeinerte lineare Modelle für die diskreten Variablen und ein Zeitreihenmodell für die stetige Variable ln(Δti).
- Logistische Modelle, angepasst an Orderflow- und Ausführungsdaten, erzeugten rasch die erste Generation der Prognosemodelle.
- Eine bequeme Form für die Kurve des kumulierten prozentualen Tagesvolumens ist die logistische Funktion, weil Verteilungsfunktionen die nötige S-Form liefern.
- Die erste Generation beantwortet, wie viel zu zahlen ist, um x Tausend Aktien XYZ in der nächsten halben Stunde zu kaufen.
- Sie beantwortet auch, wie viel zu zahlen ist, wenn der Rest des Handelstags abgewartet wird.
- Sie beantwortet, wie viel von XYZ sich in einer Stunde verkaufen lässt, wenn der Impact auf k Cent begrenzt bleibt.
- Die Fähigkeit, mit messbarer Wirksamkeit zu prognostizieren, wie viel vom aktuellen Kurs aufzugeben ist, um eine bestimmte Stückzahl in fester Frist zu kaufen oder zu verkaufen, war für Händler verblüffend.
- Eigene Versuche der Hedgefonds mit ärmeren Daten als den Broker-Archiven erreichten diesen Erfolg wahrscheinlich nicht, und ein Edge wurde beseitigt.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Für IBM vom 1. November 1990 bis 31. Januar 1991, 63 Handelstage und nach Verwendung von Lag-1-Variablen 59.775 Beobachtungen, lautet der Logit der Preisänderung β0 + β1 A_{i−1} mit Schätzwerten −1,057 und 0,962.
- Daraus folgen P(A_i = 1 | A_{i−1} = 0) = 0,258 und P(A_i = 1 | A_{i−1} = 1) = 0,476: Preisänderungen treten gehäuft auf, und die meisten Transaktionen bleiben ohne Preisänderung.
- Der Logit der Richtung ist γ0 + γ1 D_{i−1} mit Schätzwerten −0,067 und −2,307; die Wahrscheinlichkeit eines Anstiegs beträgt 0,483 nach unveränderter Vornotiz, 0,085 nach einem Anstieg und 0,904 nach einem Rückgang.
- Die Logits der Tick-Größe lauten 2,235 − 0,670 S_{i−1} für Anstiege und 2,085 − 0,509 S_{i−1} für Rückgänge.
- In der R-Demonstration der binomischen logistischen Regression sind die Steigungen hoch signifikant, mit z = 52,62 für die vorherige Preisänderung und z = −64,17 für die vorherige Richtung.
- Für IBM am 21. November 1990 gilt Pr(Ni > 0 | Δti, Fi−1) = logit[−0,637 + 1,740 ln(Δti)], Standardabweichungen 0,238 und 0,248; die Zahl der Geschäfte ohne Preisänderung hängt positiv von der Länge des Intervalls ab.
- Ist Ni positiv, gilt λi = exp[0,178 − 0,910 ln(Δti)] / (1 + exp[0,178 − 0,910 ln(Δti)]), Standardabweichungen 0,246 und 0,138; ein großes ln(Δti) ergibt ein kleines λi und damit höhere Wahrscheinlichkeiten für große Ni.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-015-p267-p286|S. 267–286]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 704–723 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-038-p704-p723|S. 704–723]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-020-p362-p381|S. 362–381]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]

## Verwandte Themen
