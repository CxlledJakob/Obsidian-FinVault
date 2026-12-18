---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsdynamik"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Volatility Clustering


## Kurzdefinition

- Der Volatilitätsprozess betrifft die zeitliche Entwicklung der bedingten Varianz der Rendite.
- Volatility Clustering ist die Tendenz, dass auf extreme Renditen weitere extreme Renditen folgen, nicht notwendig mit demselben Vorzeichen.

## Kernaussagen

- Die Zeitplots der monatlichen einfachen und logarithmierten Renditen von IBM und des wertgewichteten Marktindex, Januar 1926 bis Dezember 2008, zeigen, dass die Schwankungen der Renditen über die Zeit variieren und in Clustern auftreten.
- Die Grundmuster der einfachen und der logarithmierten Renditen sind in diesen Plots ähnlich.
- Die zehnjährigen und einjährigen Treasury-Constant-Maturity-Sätze bewegen sich im Gleichlauf, die Einjahressätze wirken aber volatiler.
- Der tägliche Dollar-Yen-Kurs vom 4. Januar 2000 bis 27. März 2009 zeigt im Stichprobenzeitraum gelegentlich große Änderungen.
- Eine besondere Eigenschaft der Aktienvolatilität sind Volatilitätscluster: die Volatilität kann in manchen Zeiträumen hoch und in anderen niedrig sein.
- Im ARCH-Modell folgen auf große quadrierte Schocks tendenziell wieder große Schocks, weil die bedingte Varianz von diesen Quadraten abhängt; das entspricht den beobachteten Volatilitätsclustern.
- Eine große Varianz erzwingt keine große Realisation, sie macht sie nur wahrscheinlicher.
- Bei den zehnminütigen Mark-Dollar-Änderungen vom 5. bis 19. Juni 1989 treten große Prozentänderungen nur gelegentlich auf, dazwischen liegen ruhige Phasen; die Quadrate zeigen diese Cluster.
- Die Autokorrelation der quadrierten und der absoluten monatlichen Intel-Logrenditen von 1973 bis 2008 zeigt dieselbe Abhängigkeit, während die Renditen selbst fast unkorreliert sind.
- Im GARCH(1,1) zieht ein großes a, t minus 1, quadrat oder eine große vergangene bedingte Varianz ein großes sigma t quadrat nach sich, sodass auf ein großes Quadrat tendenziell wieder ein großes Quadrat folgt; das erzeugt die Volatilitätscluster von Finanzzeitreihen.
- Bei den monatlichen S&P-500-Überschussrenditen von 1926 bis 1991 zeigt die partielle Autokorrelation der Quadrate starke lineare Abhängigkeit, auch wenn die Renditen selbst nur auf den Lags 1 und 3 korreliert sind.
- Die Summe alpha 1 plus beta 1 liegt im angepassten S&P-GARCH(1,1) nach dem Text bei 0,9772 und damit nahe bei 1, die Cluster klingen also sehr langsam ab.
- Die Autokorrelationsfunktion der quadrierten oder absoluten Renditen eines Assets fällt oft langsam, obwohl die Renditereihe keine serielle Korrelation hat (Ding, Granger und Engle, 1993).
- Die Stichproben-ACF der täglichen absoluten Logrenditen von IBM und dem S&P 500 vom 3. Juli 1962 bis 31. Dezember 2003 ist positiv, von mäßiger Größe und fällt langsam.
- Im Long-Memory-SV-Modell erzeugt (1−B)^d mit 0 < d < 0,5 ein hyperbolisches statt exponentielles Abklingen der ACF von u_t. ln(a²_t) ist dann ein gaußsches Long-Memory-Signal plus nichtgaußsches weißes Rauschen.
- Bollerslev und Jubinski (1999) sowie Ray und Tsay (2000) schätzen den Median von d für den Logarithmus quadrierter Tagesrenditen von S&P-500-Unternehmen auf etwa 0,38.
- Unternehmen derselben Branche haben tendenziell mehr gemeinsame Long-Memory-Komponenten in den täglichen Aktienvolatilitäten, etwa große US-Banken und Finanzinstitute (Ray und Tsay, 2000).
- Im SV-Modell mit m = 1 ist die Korrelation quadrierter Schocks corr(a²_t, a²_{t−i}) = [exp(σ²_h α₁^i) − 1] / [3 exp(σ²_h) − 1].
- Stochastische Volatilitätsmodelle verbessern oft die Anpassung. Ihre Beiträge zu Volatilitätsprognosen außer Stichprobe sind gemischt.
- Für die tägliche Apple-Range sind die Formparameter von WACD(1,1) und GACD(1,1) größer als 1, α̂ = 2,377 beziehungsweise α̂ = 1,622 bei κ̂ = 2,104; die Hazard-Funktion der täglichen Range steigt damit monoton.
- Eine monoton steigende Hazard-Funktion der täglichen Range passt zum Volatility Clustering: große Volatilität folgt tendenziell auf große Volatilität.
- Die Volatilität der Apple-Range scheint von 2000 bis 2001 zu steigen, nach 2002 auf ein stabiles Niveau zu fallen und am Ende der Reihe bis November 2007 wieder etwas zuzunehmen.
- Die Stichproben-ACF der täglichen Range ist hochsignifikant und klingt langsam ab.
- Die Duration-Parameter der drei ACD-Modelle für die Apple-Range sind stabil: EACD hat α1 = 0,133 und β1 = 0,849, WACD α1 = 0,131 und β1 = 0,835, GACD α1 = 0,133 und β1 = 0,843; allein das konstante Glied des EACD fällt heraus.
- RiskMetrics lässt die bedingte Varianz von der vorherigen Varianz und vom quadrierten vorigen Schock abhängen: σ zum Quadrat von t = α mal σ zum Quadrat von t minus 1 plus (1 minus α) mal r zum Quadrat von t minus 1, mit typischem α von 0,94.
- Die Verwendung von Teilperioden-Maxima übersieht das Volatility Clustering der täglichen Logrenditen; der neuere Extremwertansatz überwindet diese Schwäche.
- Ein Cluster der Überschreitungszeitpunkte zeigt eine Phase großer Marktrückgänge.
- Extremereignisse treten wegen der seriellen Abhängigkeit in Clustern auf; nach Nachrichten sieht man oft mehrere große Renditen, positive wie negative.
- Der Blockschätzer G(un)/N(un) des Extremalindex ist der Kehrwert der mittleren Clustergröße des begrenzenden zusammengesetzten Poisson-Prozesses (Hsing, Hüsler und Leadbetter 1988).
- Die geschätzten Volatilitäten der univariaten GARCH(1,1)-Modelle für Hang Seng und Nikkei 225 bestätigen, dass beide Märkte 2008 ungewöhnlich volatil waren. Die Volatilitätsgleichungen liegen wegen der Subprime-Krise nahe an IGARCH(1,1).
- Der EWMA-Ansatz erzeugt für dieselben beiden Indexrenditen glattere Volatilitätsreihen als die univariaten GARCH(1,1)-Modelle. Das Muster der Volatilität bleibt ähnlich.
- Im Beispiel Januar 1999 bis Dezember 2004 schwanken die Aktienrenditen von IBM und Dell stärker als die Wechselkursrenditen von Euro und Yen. Die Variabilität der Aktienrenditen scheint in den späteren Jahren zu sinken.
- Die Korrelation zwischen zwei Renditereihen von S&P 500, Cisco und Intel steigt, wenn die Renditen volatil sind. Das stimmt damit überein, dass die Korrelation internationaler Aktienindizes in einer Finanzkrise zunimmt.
- Das DCC-Modell reagiert auf große Innovationen schneller als eine rollierende Schätzung mit 69 Tagen. Anstieg und Abklingen der Volatilität erfolgen rascher.
- Die angepasste Volatilität der S&P-500-Tageslogrendite ist von 1991 bis 1999 in den späteren Jahren gestiegen. Die Volatilität der Cisco-Rendite zeigt diesen Anstieg nicht. Die Indexvolatilität bleibt deutlich kleiner als die der beiden Einzelaktien.
- Das univariate stochastische Volatilitätsmodell setzt at = sqrt(ht) εt und ln ht = α0 + α1 ln ht−1 + vt, mit |α1| < 1.
- Die Logtransformation hält ht positiv; εt und vt sind unabhängig, εt mit Varianz 1 und vt mit Varianz σ²v.
- Erklärende Variablen xit stehen zur Zeit t − 1 bereit und dürfen verzögerte Renditen rt−i sein; für ln ht kann ein AR(p) höherer Ordnung nötig sein.
- GARCH, BEKK und das bivariate stochastische Volatilitätsmodell zeigen für die monatlichen IBM-Logrenditen 1962 bis 2009 Volatility Clustering und einen steigenden Volatilitätstrend.
- Die Posterior-Mittel von ht des univariaten SV-Modells und die angepassten GARCH(1,1)-Volatilitäten des S&P 500 zeigen ein ähnliches Muster.
- Der Koeffizient α1 mit Posteriormittel 0,837 und der GARCH-Koeffizient 0,837 von ht−1 quantifizieren diese Persistenz der Monatsvolatilität.
- Der zusätzliche Gipfel des bivariaten GARCH um 1993 beim S&P 500 erscheint im SV-Modell nicht.
- Mandelbrot argumentierte, dass selbst ohne Autokorrelation der Preise ihre Volatilität über die Zeit korreliert: große Kursausschläge clustern, und eine überdurchschnittliche Bewegung wird wahrscheinlich, auch wenn die Richtung unbekannt bleibt.
- Weil diese Annahme und die Normalverteilung falsch sind, unterschätzen Modelle wie das CAPM das Marktrisiko und das Kapital, das Finanzinstitute halten sollten.
- Shiller zeigte 1981, dass Aktien historisch volatiler waren, als spätere Dividendenänderungen bei strikt rationalen Investoren rechtfertigen.
- Volatilität kann über längere Abschnitte in eine Richtung laufen und darin kürzere Gegenläufe zeigen.
- Volatilitätscharts zeigen darin Züge von Preischarts. Grundsätze der technischen Analyse lassen sich übertragen, müssen aber an die Volatilität angepasst werden.
- Preisänderung und Volatilität hängen zusammen und sind doch nicht dasselbe. Dieselben technischen Regeln können gegenstandslos sein oder geändert werden müssen.
- GARCH ergänzt eine Schätzung wie das EWMA um eine Komponente für die Korrelation der Größe aufeinanderfolgender Renditen.
- Risikofaktoränderungen haben geringe serielle Korrelation, aber wechselnde Volatilität, die mit einem iid-Modell unvereinbar ist. Deshalb braucht es dynamische Modelle aus der GARCH-Familie, und die Wurzel-der-Zeit-Regel, die iid voraussetzt, ist empirisch nicht gedeckt.
- Im Backtest erzeugen die unbedingten Verfahren in den volatilen Jahren 1997, 1998 und 2002 zu viele VaR-Verletzungen. 2002 senkt das bedingte HS-GARCH-t, das den Volatilitätsänderungen folgt, die Verletzungen des 95-Prozent-VaR von 26 auf 19 und die des 99-Prozent-VaR von 7 auf 4.
- Die 2608 täglichen DAX-Logrenditen vom 2. Januar 1985 bis zum 30. Dezember 1994 zeigen solche Cluster, darunter der Börsenkrach vom Oktober 1987 und die politische Unsicherheit von Ende 1989 bis zur deutschen Wiedervereinigung 1990, jeweils mit großen Bewegungen beider Vorzeichen.
- Iid-Simulationen aus einer per Maximum Likelihood an diese DAX-Daten angepassten Normalverteilung und aus einer t-Verteilung mit geschätzten 3,8 Freiheitsgraden zeigen dieses Clustering nicht; die t-Verteilung kann vergleichbare Extremwerte erzeugen, die Normalverteilung nicht dieselbe Spanne extremer Werte.
- Zu den stilisierten Fakten täglicher Risikofaktoränderungen gehört, dass die Volatilität über die Zeit zu variieren scheint und dass extreme Renditen in Clustern auftreten.
- Diese Fakten gelten für die Mehrheit täglicher Logrenditen von Aktien, Indizes, Wechselkursen und Rohstoffpreisen und oft auch für wöchentliche, monatliche und untertägige Renditen.
- Die Korrelogramme der DAX-Logrenditen 1985 bis 1994 zeigen in den Rohdaten kaum serielle Korrelation, in den Beträgen dagegen serielle Abhängigkeit mit mehr als 5 Prozent der Schätzungen außerhalb der 95-Prozent-Bänder; dasselbe gilt für quadrierte Renditen und bestätigt die Volatilitätscluster. Die simulierten iid-Reihen zeigen das nicht.
- Die p-Werte der Ljung-Box-Tests auf den Beträgen der Tagesrenditen sind für alle 30 Dow-Jones-Titel 1993 bis 2000 gleich 0,00; der Text wertet das, besonders bei den Beträgen, als starke Evidenz gegen die iid-Hypothese.
- Beim Übergang zu wöchentlichen, monatlichen, vierteljährlichen und jährlichen Renditen wird das Volatility Clustering schwächer, und die Renditen wirken stärker iid.
- Bei nicht überlappenden Monatsrenditen wird die iid-Null für 20 der 30 Dow-Jones-Titel auf 5 Prozent weder bei Rohdaten noch bei Beträgen verworfen.
- Die 100 größten täglichen DAX-Verluste clustern zeitlich, die 100 größten Verluste der simulierten t-Reihe nicht; die Wartezeiten der DAX-Extreme haben zu viele kurze Abstände für eine Exponentialverteilung.
- Phasen hoher oder niedriger Volatilität betreffen in der Regel mehrere Aktien zugleich, sodass große absolute Renditen eines Titels von großen absoluten Renditen dieses und anderer Titel gefolgt werden.
- Das ARCH-Modell erzeugt Volatilitätscluster, weil ein besonders großer vergangener Betrag die bedingte Varianz hebt und der nächste Wert dann selbst groß ausfallen kann.
- Im GARCH(1, 1) bleiben Phasen hoher Volatilität tendenziell bestehen, solange entweder der vorige Betrag oder die vorige bedingte Volatilität groß ist; niedrigere Ordnungen erreichen das sparsamer als ein ARCH hoher Ordnung.
- Ein simuliertes GARCH(1, 1) mit α0 = 0,5, α1 = 0,1, β = 0,85 und gaußschen Innovationen hält hohe Volatilität länger, bevor sie auf niedrigere Niveaus fällt, als ein ARCH(1) mit α0 = α1 = 0,5.
- Die absoluten Microsoft-Logrenditen 1997 bis 2000 sind seriell korreliert und scheitern am Ljung-Box-Test auf den ersten zehn Korrelationen zum 5-Prozent-Niveau, während die Rohrenditen keine serielle Korrelation zeigen.
- Die standardisierten Residuen des angepassten GARCH(1, 1) mit Hebelterm zeigen dieses Muster der Beträge nicht mehr: Rohresiduen und Beträge bestehen die Ljung-Box-Tests.
- Das Standard-Peaks-over-Threshold-Modell wird von finanziellen Renditereihen typischerweise verletzt, weil die serielle Abhängigkeit aus Volatilitätsclustern Extremwerte bündelt.
- Überschreitungen einer hohen Schwelle bei täglichen Renditen folgen nicht notwendig einem homogenen Poisson-Prozess. Sie bilden Cluster in Phasen hoher Volatilität. Bei simulierten iid-t-Daten verhalten sich die Wartezeiten wie iid exponentiale Abstände.
- Für stochastische Prozesse mit Extremalindex kleiner als 1, etwa GARCH, sollen die Extremalcluster selbst einem homogenen Poisson-Prozess in der Zeit folgen und die einzelnen Überschreitungen einem Poisson-Cluster-Prozess.
- Declustering identifiziert Cluster von Überschreitungen und wendet das Peaks-over-Threshold-Modell nur auf die Clustermaxima an. In der Runs-Methode ist eine Run-Länge r fest: zwei aufeinanderfolgende Überschreitungen gehören zu verschiedenen Clustern, wenn mindestens r Werte unter der Schwelle dazwischen liegen.
- Bei den täglichen negativen DAX-Renditen reduziert die Runs-Methode mit einer Run-Länge von 10 Handelstagen 100 Schwellenüberschreitungen auf 42 Clustermaxima. Deren Abstände passen besser zu einem Poisson-Modell.
- Declustering schätzt die Rate der Extremcluster, etwas über die mittlere Clustergröße und eine verallgemeinerte Pareto-Verteilung für die Exzesse der Clustermaxima. Weil die Clusterbildung nicht modelliert wird, gibt es keine dynamische Aussage über die Intensität von Überschreitungen zu einem bestimmten Zeitpunkt.
- Es ist meist nicht klar, wo ein Cluster endet und der nächste beginnt. Das Declustering bleibt deshalb ad hoc.
- In einem selbstanregenden Punktprozess erhöht eine Serie jüngerer Schwellenüberschreitungen die momentane bedingte Intensität einer neuen Überschreitung. Die bedingte Intensität ist selbst stochastisch und hängt von der Geschichte der Überschreitungen bis unmittelbar vor dem Zeitpunkt ab.
- Die bedingte Intensität ist τ plus ψ mal der Summe einer positiven Funktion der verstrichenen Zeit und der Exzesshöhe über alle früheren Überschreitungen, mit τ > 0 und ψ ≥ 0. Zwei parametrische Formen sind die Exponentialfunktion von δ mal Exzess minus γ mal Zeit und die Exponentialfunktion von δ mal Exzess mal (Zeit plus γ) hoch −(ρ + 1), mit jeweils positiven Parametern.
- Bei den täglichen prozentualen S&P-Verlusten von 1996 bis 2003, 2078 Werte, zeigen die 200 größten Verluste über der Schwelle 1,50 % sichtbare Cluster. Die Zwischenzeiten sind nicht exponential.
- Die Anpassung der Exponentialform an diese S&P-Überschreitungen ergibt τ̂ = 0,032 mit Standardfehler 0,011, ψ̂ = 0,016 mit Standardfehler 0,0069, γ̂ = 0,026 mit Standardfehler 0,011 und δ̂ = 0,13 mit Standardfehler 0,27. Alle Parameter außer δ wirken signifikant.
- Die Log-Likelihood dieses selbstanregenden Modells ist −648,2, die eines homogenen Poisson-Modells −668,2. Der Poisson-Spezialfall wird verworfen. Die geschätzte Intensität bildet das Muster der Überschreitungen ab.
- Eine Verfeinerung lässt sowohl extrem negative als auch extrem positive Renditen zur bedingten Intensität beitragen, mit einer oberen und einer unteren Schwelle.
- Bei den wöchentlichen AT&T-Verlusten von 1991 bis 2000 sehen die Zeiten zwischen den 102 Überschreitungen von 2,75 % grob exponential aus. Die Überschreitungen werden über die Zeit häufiger, was gegen einen homogenen Poisson-Prozess und gegen eine stationäre Reihe spricht.
- Volatilitätscluster werden hier als Schübe höher als normaler Volatilität gefasst.
- Passt man ein GARCH-Modell an solche Daten an, erhalten die variabeleren Beobachtungen bei der Schätzung des Strukturteils weniger Gewicht als die ruhigeren, weil ein großer Prognosefehler das Modell auf hohe kommende Volatilität stellt.
- ARCH-Modelle von Engle 1982 wurden eingeführt, um die Clusterung von Varianzen in makroökonomischen Daten zu erfassen; in Ökonometrie und Finanzwirtschaft dienen ARCH und GARCH den oft bemerkten Volatilitätsschüben.
- Die meisten Schübe sind erhöhte Volatilität aus einem gewöhnlichen Niveau und typischerweise mit schlechten Unternehmensnachrichten verbunden; Schübe niedriger Volatilität waren historisch seltener.
- Seit Anfang 2003 fällt die Volatilität von Aktien an den US-Börsen, und die Spread-Volatilität erreichte 2003 und 2004 zuvor ungesehene Tiefs.
- In einem Schub werden die Varianzen nicht jeden Tag unabhängig gezogen, sondern sind seriell korreliert.
- Die 75-Prozent-Regel gilt innerhalb eines Schubs wie bei näherungsweise konstanter Varianz und insgesamt exakt, weil die Übergangstage das Ergebnis nicht ändern.
- Modellierer haben für diese nichtkonstante Varianz Ansätze von GARCH und seinen Varianten bis zu Mandelbrots Fraktalen verwendet.
- Die DEO-Strategie unterstellt, dass auf einen schlechten Tag ein Bündel weiterer schlechter Tage folgt, und nutzt die eigene jüngere Performance als Signal.
- Risikoprämie, Volatilität und Korrelation treten in Schüben hoher Turbulenz auf, wie 2008 und in früheren Episoden, statt einem stationären Prozess zu folgen.
- Die Zeitreihen der Volatilität zeigen neben dem Clustern Mean Reversion und Saisonalität und eine anhaltende Korrelation mit den Renditen und dem Volumen des Basiswerts.
- Mandelbrot hielt 1963 fest, dass auf große Änderungen tendenziell große Änderungen folgen und auf kleine Änderungen kleine Änderungen.
- Für den S&P 500 von 1950 bis 2011 ist die Autokorrelation der quadrierten Renditen und der absoluten Renditen über die gezeigten Lags deutlich, Abbildungen 3.2 und 3.3, während die Autokorrelation der Renditen selbst praktisch bei null liegt, Abbildung 3.4.
- Absolute Renditen sind im Allgemeinen stärker korreliert als quadrierte Renditen, und der langsame Abfall der Autokorrelation heißt auch Long Memory.
- Clustering hängt nicht vom Basisprodukt ab; es ist in Indizes, Aktien, Rohstoffen und Währungen beobachtet worden (Taylor 1986).
- Das Clustering ist in entwickelten Märkten tendenziell größer als in Schwellenländern.
- In Bärenmärkten ist es ausgeprägter als in Rallyes, die Autokorrelationen klingen dort aber schneller ab, und in Crashs oder großen Paniken klingen sie am schnellsten ab.
- Große Renditen treten relativ häufig auf, und diese großen Bewegungen haben nachfolgende Nachbeben.
- Das Zusammenspiel aus Clustering und Mean Reversion dominiert die Volatilitätsdynamik.
- Um Volatilität handeln zu können, muss besonders das Zusammenspiel von Clustering und Mean Reversion verstanden werden.
- Der größte Teil der Vorhersagbarkeit der Volatilität geht auf Clustering oder Mean Reversion zurück.

## Funktionsweise

- Im GARCH(1,1) geht die ℓ-Schritt-Volatilitätsprognose mit dem Faktor φ = α1 plus β1 in die vorherige Prognose ein; die geschlossene k-Perioden-Formel setzt φ < 1 voraus.
- Das qualitative Volatilitätsmaß x3t zählt, an wie vielen der Tage von t minus 1 bis t minus 5 einschließlich der Betrag der mittelwertbereinigten Logrendite mindestens 2,5 Prozent war.
- Der Runs-Schätzer des Extremalindex zählt Überschreitungen, auf die ein Lauf von k Beobachtungen unter der Schwelle folgt, und teilt diese Zahl durch die Gesamtzahl der Überschreitungen.

## Voraussetzungen


## Anwendung im Trading

- In der Anwendung spielt Volatilität eine wichtige Rolle bei der Optionsbewertung und im Risikomanagement.

## Regeln und Kriterien

- Clustering bedeutet, dass eine gute Schätzung der künftigen Volatilität die aktuelle Volatilität ist; die Faustregel der Optionshändler setzt die Volatilität von morgen gleich der von heute.
- Der Basispreis hat diese Eigenschaft nicht; das ist der erste Grund, warum Volatilität relativ prognostizierbar ist.

## Risiken und Grenzen


## Beispiele

- Das an die IBM-Tageslogrenditen angepasste IGARCH(1,1) ohne Drift wird von Q(10) = 56,19 der quadrierten standardisierten Residuen verworfen.
- Das homogene Poisson-Modell für die negativen IBM-Renditen bei Schwelle 2,5 Prozent lässt in den Prüfgrößen der Dauern und der Exzesse signifikante serielle Korrelationen zurück und besteht die Unabhängigkeitsprüfung nicht.
- Für die negativen täglichen IBM-Logrenditen von 1962 bis 1998 wird wegen schwacher serieller Abhängigkeit die Blockgröße k gleich 10 gewählt; bei Schwelle 0,025 ist der Extremalindex-Schätzer 0,823.
- Die Goldvolatilität fiel von Anfang 2004 bis Mitte 2005 anhaltend, stieg von Mitte 2005 bis Mitte 2006 deutlich und nahm von Anfang 2007 durch den größten Teil von 2008 stufenweise bis über 40 Prozent zu.
- Innerhalb dieser großen Läufe stieg und fiel die Volatilität über kurze Abschnitte.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-003-p039-p058|S. 39–58]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-008-p134-p153|S. 134–153]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-009-p153-p172|S. 153–172]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-020-p362-p381|S. 362–381]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-021-p381-p400|S. 381–400]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-022-p400-p419|S. 400–419]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-029-p533-p552|S. 533–552]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-030-p552-p571|S. 552–571]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-035-p647-p666|S. 647–666]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-036-p666-p685|S. 666–685]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 20–39 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-002-p020-p039|S. 20–39]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 115–134 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-007-p115-p134|S. 115–134]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 134–153 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-008-p134-p153|S. 134–153]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 153–172 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-009-p153-p172|S. 153–172]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 305–324 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-017-p305-p324|S. 305–324]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 1–19 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-001-p001-p019|S. 1–19]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 53–65 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-005-p053-p065|S. 53–65]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 259–262 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-043-p259-p262|S. 259–262]]

## Verwandte Themen
