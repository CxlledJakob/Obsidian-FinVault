---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Faktor-Exposure


## Kurzdefinition

- Das Faktor-Exposure ist der Vektor der Faktorladungen aus der Eigenwertzerlegung der Kovarianzmatrix, multipliziert mit dem Allokationsvektor.
- Für Assetrenditen werden drei Arten von Faktormodellen unterschieden, nach Connor (1995) sowie Campbell, Lo und MacKinlay (1997). Makroökonomische Faktormodelle nutzen beobachtbare Größen wie BIP-Wachstum, Zinssätze, Inflationsrate und Arbeitslosenquote und werden mit linearer Regression geschätzt.
- Fundamentale Faktormodelle bilden gemeinsame Faktoren aus firmenspezifischen Merkmalen wie Unternehmensgröße, Buch- und Marktwerten und Branchenzugehörigkeit. Statistische Faktormodelle behandeln die gemeinsamen Faktoren als unbeobachtete latente Variablen, die aus den Renditereihen geschätzt werden.
- Das allgemeine Faktormodell lautet rit = αi + βi1 f1t + … + βim fmt + εit für k Assets und T Perioden. αi ist der Achsenabschnitt, βij die Ladung von Asset i auf Faktor j, εit der spezifische Faktor von Asset i.
- Der gemeinsame Faktor ft ist ein m-dimensionaler stationärer Prozess mit Erwartungswert μf und Kovarianzmatrix Σf. Der spezifische Faktor ist weißes Rauschen mit Erwartungswert null, unkorreliert mit allen gemeinsamen Faktoren und mit den spezifischen Faktoren der anderen Assets. Die gemeinsamen Faktoren müssen in manchen Modellen nicht untereinander unkorreliert sein.
- Die statistische Faktorenanalyse sucht wenige Faktoren, die den größten Teil der Variation in der Kovarianz- oder Korrelationsmatrix der Daten erklären.

## Kernaussagen

- Die Risikoanteile summieren sich zu eins, und jeder Anteil liegt zwischen 0 und 1.
- Wird die Kovarianz auf Preisänderungen statt auf Renditen gerechnet, kann statt der Gewichte ein Bestandsvektor verwendet werden.
- Als Studien Überrenditen TA-basierter Strategien zeigten, erfanden Anhänger der Effizienzmarkthypothese neue Risikofaktoren und behaupteten, die Überrenditen seien nur Ausgleich für Risiken, die gerade dieser Strategie innewohnen.
- Die Effizienzmarkthypothese behauptet nicht, Renditen über dem Markt seien unmöglich, sondern nur, dass höhere Renditen die Übernahme zusätzlichen Risikos verlangen.
- Wären die Renditen der TA-Strategie wirklich Ausgleich für höheres Risiko, bliebe die Effizienzmarkthypothese trotz einer Rendite über dem Marktindex intakt.
- Der Fehler lag darin, den Risikofaktor erst zu konstruieren, nachdem die TA-Studien vorlagen.
- Wissenschaftlich korrekt wäre gewesen, den Risikofaktor vor der Studie zu definieren und vorherzusagen, dass ein Test der TA-Methode scheinbar marktschlagende Renditen erzeugt.
- Stattdessen nahmen sich die Verteidiger die Lizenz, jederzeit einen neuen Risikofaktor zu erfinden, um widersprechende Befunde wegzuerklären, und machten die Hypothese damit unfalsifizierbar.
- Faktormodelle sollen das gemeinsame Muster in Assetrenditen beschreiben und die Portfolioanalyse vereinfachen, weil hochdimensionale Modelle für viele Assets schwer anwendbar sind. Hauptkomponentenanalyse und Faktormodelle für Assetrenditen behandeln auch Alexander (2001) sowie Zivot und Wang (2003).
- Das statistische Faktormodell lautet rt minus µ gleich β ft plus εt, mit weniger Faktoren m als Assets k. Die gemeinsamen Faktoren und die Ladungen βij sind unbeobachtbar, deshalb ist das Modell trotz ähnlicher Form keine multivariate lineare Regression.
- Ein orthogonales Faktormodell verlangt, dass die Faktoren Erwartungswert null und Kovarianz gleich der Einheitsmatrix haben, die spezifischen Fehler Erwartungswert null und diagonale Kovarianz D haben und Faktoren und Fehler unabhängig sind.
- Unter diesen Annahmen ist die Kovarianz der Renditen ββ′ plus D, und die Kovarianz zwischen Renditen und Faktoren ist gleich β.
- Die Varianz einer Renditekomponente ist die Kommunalität plus die spezifische Varianz. Die Kommunalität ist die Summe der quadrierten Ladungen auf die m gemeinsamen Faktoren, der Rest heißt Eindeutigkeit.
- Nicht jede Kovarianzmatrix hat eine orthogonale Faktordarstellung. Hat sie eine, ist diese nicht eindeutig: Jede orthogonale Matrix P erzeugt über β mal P und P′ mal ft ein weiteres orthogonales Modell.
- Diese Nichteindeutigkeit macht die Bedeutung der Ladungen beliebig und erlaubt zugleich Rotationen zu besser interpretierbaren Faktoren. Kommunalitäten und spezifische Varianzen bleiben bei einer orthogonalen Transformation unverändert.
- Das Varimax-Kriterium von Kaiser (1958) wählt die Rotation, die die Quadrate der durch die Wurzel der Kommunalität skalierten Ladungen je Faktor möglichst weit streut, sodass in jeder Spalte Gruppen großer und vernachlässigbarer Koeffizienten entstehen.
- Die traditionelle Faktorenanalyse setzt fehlende serielle Korrelation voraus. Das ist bei Finanzdaten mit wöchentlicher oder höherer Frequenz oft verletzt, bei monatlichen Aktien- oder Indexrenditen aber häufig vertretbar. Bei Verletzung wird die lineare dynamische Abhängigkeit entfernt und die Faktorenanalyse auf die Residuen angewendet.
- Die Hauptkomponentenmethode setzt die Ladungsmatrix aus den mit der Wurzel des Eigenwerts skalierten Eigenvektoren der ersten m Komponenten. Sie braucht weder Normalität noch ein vorher festgelegtes m, gilt für Kovarianz und Korrelation und ist oft nur eine Näherung. Die so geschätzten Ladungen ändern sich nicht, wenn m erhöht wird.
- Die Summe der quadrierten Elemente der Approximationsfehler-Matrix ist höchstens die Summe der Quadrate der vernachlässigten Eigenwerte.
- Die Maximum-Likelihood-Methode setzt gemeinsame Normalität von Faktoren und spezifischen Fehlern voraus, verlangt ein vorgegebenes m und schätzt unter der Nebenbedingung, dass β′ D hoch minus 1 β diagonal ist.
- Bei fünf monatlichen Logrenditen von IBM, Hewlett-Packard, Intel, J.P. Morgan Chase und Bank of America, Januar 1990 bis Dezember 2008, erklären zwei Maximum-Likelihood-Faktoren etwa 60 Prozent der Variabilität. Nach Varimax laden die drei Technologiewerte hoch auf den ersten und die beiden Finanzwerte hoch auf den zweiten rotierten Faktor. Die Rotation vertauscht hier die Reihenfolge der Faktoren. Die spezifische Varianz von IBM ist relativ groß, die Kommunalität beträgt 0,387.
- Bei monatlichen Logrenditen von US-Anleihenindizes mit Laufzeiten 30, 20, 10, 5 und 1 Jahr erklären die ersten zwei Faktoren bei beiden Schätzmethoden mehr als 90 Prozent. Alle Reihen laden ungefähr gleich auf den ersten Faktor, die allgemeinen US-Anleihenrenditen. Die Ladungen auf den zweiten Faktor steigen mit der Restlaufzeit, summieren sich ungefähr auf null und lesen sich als Kontrast zwischen Laufzeiten von 10 Jahren oder mehr und kurzen Laufzeiten.
- Für zehn monatliche Überschussrenditen, Januar 1990 bis Dezember 2003, verwirft der Likelihood-Ratio-Test das Zweifaktorenmodell mit LR(2) gleich 72,96 und einem p-Wert nahe null bei 26 Freiheitsgraden. Das Dreifaktorenmodell hat die Chi-Quadrat-Statistik 26,48 bei 18 Freiheitsgraden und p gleich 0,0892 und gilt auf dem 5-Prozent-Niveau als vertretbar. Faktor 1 steht im Wesentlichen für Finanzdienstleister, Faktor 2 für Hightech und Alcoa, Faktor 3 für Caterpillar und Alcoa als übrigen Industriesektor. Die drei Faktoren erklären zusammen 57,9 Prozent der Varianz.
- Die asymptotische Hauptkomponentenanalyse von Connor und Korajczyk (1986, 1988) ist für kleines T und großes k gedacht. Für k gegen unendlich ist die Eigenanalyse ihrer T-mal-T-Matrix äquivalent zur statistischen Faktorenanalyse, und die Faktorschätzer sind die ersten m Eigenvektoren.
- Connor und Korajczyk (1993) wählen m so, dass die Querschnittsvarianz des spezifischen Fehlers beim Schritt von m auf m plus 1 nicht signifikant sinkt. Bai und Ng (2002) minimieren eines der Informationskriterien Cp1(m) oder Cp2(m). Die beiden Kriterien können verschiedene Faktorzahlen liefern.
- Bei 40 monatlichen einfachen Aktienrenditen, Januar 2001 bis Dezember 2003, mit k gleich 40 und T gleich 36, wählt Connor-Korajczyk einen Faktor und Bai-Ng sechs Faktoren, wobei Cp1 und Cp2 nicht übereinstimmen und der kleinere Wert genommen wird. Die sechs Faktoren erklären etwa 89,4 Prozent der Variabilität.
- Value, Size und Momentum sind gut belegte Lieferanten von Überschussrenditen, können aber zu unangenehm großen Sektorwetten führen.
- Branchenrelative Faktoren mindern diese Sektorwetten und umgehen Probleme unterschiedlicher Rechnungslegungsregime und Kapitalstrukturen.
- Ein niedriges Kurs-Buchwert-Verhältnis kann wegen unterschiedlicher Kapitalanforderungen und Bilanzierungsregeln einen Geschäftstyp definieren statt eine Value-Chance.
- Der Backtest findet, dass Value und Size sektoradjustiert am besten funktionieren, Preismomentum nicht.
- Über die letzten etwa zehn Jahre, geprägt von großen Sektorrotationsschwüngen der TMT-Blase, arbeiteten absolute Bewertung, Momentum und Size im Allgemeinen besser unadjustiert; diese Phase gilt als nicht repräsentativ.
- Über 30 Jahre und in den zehn Jahren vor der Blase hat der sektorrelative Ansatz den marktweiten im Allgemeinen übertroffen.
- Viel Quant-Arbeit wählt Titel über absolute Bewertung und justiert Sektorwetten erst danach, typischerweise über eine Optimierung, obwohl die Research-Teams nach Sektoren organisiert sind.
- Die meisten Value-Strategien profitieren vom sektorrelativen Ansatz, passend zu unterschiedlichen Rechnungslegungsregimen und Kapitalstrukturen; die Ergebnisse der Dividendenrendite sind gemischter.
- Die Höhe der Dividendenrendite hängt weniger an der Branche als an der Ausschüttungsentscheidung des Managements und könnte stärker mit Sektorrotation zusammenhängen als die anderen Value-Strategien.
- Branchenrelatives Preismomentum liefert höhere statistische Signifikanz, aber niedrigere absolute Renditen; das überrascht wenig, weil der Preis selbst nicht von Branchenzusammensetzung oder Rechnungslegung abhängt.
- Für Cashflow-Kurs, Kurs-Gewinn und Kurs-Buchwert gibt es klare Vorteile der sektorrelativen Maße gegenüber den marktweiten; beim Preismomentum liegen die Ergebnisse nur knapp auf der sektorrelativen Seite, interessanter sind meist die höheren absoluten Renditen.
- Die t-Statistiken sind beim sektorrelativen Ansatz im Allgemeinen höher, und die risikobereinigten Renditen der branchenadjustierten Maße sollten besser sein; einige risikobereinigte Renditen sind dürftig und sollen ignoriert werden.
- Weltweit über 30 Jahre, annualisiert mit t-Statistik, liegen sektorrelativ gegen marktweit beim Cashflow-Kurs 10,5 (5,9) gegen 9,7 (4,7), beim Kurs-Gewinn 9,7 (4,3) gegen 9,4 (3,9), beim Kurs-Buchwert 8,8 (4,1) gegen 8,5 (3,7), bei der Dividendenrendite 8,7 (4,0) gegen 8,5 (3,5), bei Small gegen Large 8,2 (5,3) gegen 7,8 (3,9) und beim 6-Monats-Momentum 8,0 (4,3) gegen 9,3 (4,5).
- Japan ist die Ausnahme, in der die nicht adjustierten Bewertungsmaße am besten arbeiteten.
- Asness et al. (2000) und Cohen und Polk (1998) argumentieren, dass branchenrelative Faktoren bessere Renditen liefern und Maße wie das Kurs-Buchwert-Verhältnis stark von Rechnungslegungsstandards abhängen.
- Eine Notiz vom Juni 1996 fand Faktorportfolios innerhalb der Sektoren äquivalent und hoch korreliert mit marktweiten Faktorportfolios, sodass Value- und Momentum-Überschussrenditen auch bei beschränkter Sektorposition bleiben.
- Size arbeitet sektorrelativ, hat als alleinstehende Strategie aber niedrigere Renditen und müsste getimt werden; Small Size tendiert dazu, von einer niedrigen statt hohen Bewertungsbasis zu outperformen, und kann zugunsten sektorrelativer Bewertung ignoriert werden, weil billige Small Caps ohnehin auffallen.
- Im CAPM benutzen alle Anleger die Markowitz-Optimierung, und daraus folgt ein einziger unterscheidender Faktor, Beta.
- Die Faktoren der intertemporalen ICAPM sind unbestimmt, die Theorie bleibt hohl.
- Fundamentalindizes sind passiv und schlagen trotzdem kapitalisierungsgewichtete Indizes; das zeigt, wie schwer Alpha und Beta zu trennen sind.
- Hedgefonds gelten oft als Alpha-Maschinen, die Clone-Angriffe deuten sie aber großteils als Beta-Wetten: lässt sich die Performance mit einem Sechs-Faktoren-Modell nachbilden, bleibt wenig Alpha.
- Das Alpha eines Fonds ändert sich stark mit dem Benchmark. Chan et al. (2006): Large-Cap-Growth von 0,28 bis 4,03 Prozent, Large-Cap-Value von minus 0,64 bis 1,09 Prozent.
- Die Fondsgruppen werden auf Markt, SMB (small minus big), HML (hohes Buch-zu-Preis-Verhältnis minus niedriges) und UMD (up minus down) regressiert.
- Diversifizierte Stockpicker laden mit SMB −0,18, HML 1,33 und UMD 0,05, also auf Large-Cap-Value. Konzentrierte Stockpicker laden mit SMB 1,67, HML −0,23 und UMD 0,15, also auf Small Caps mit leichtem, statistisch nicht bedeutsamem Growth-Bias.
- Sektorwetten laden mit SMB 0,92, HML 0,14 und UMD 0,12. Closet Indexer laden mit SMB 0,17, HML 0,02 und UMD 0,07 und sind damit im Wesentlichen Momentum, im Einklang mit kapitalisierungsgewichteten Indizes.
- Chow et al. (2011) führen jede scheinbare Outperformance alternativer Beta-Strategien gegenüber kapitalisierungsbasierten Indizes auf das Exposure zu Value- und Small-Cap-Faktoren zurück.
- Fundamentalindexierung ist nach Amenc, Goltz und Le Sourd (2009) sowie Perold (2007) eine aktive Strategie mit Value-Neigung und der Kapitalisierungsgewichtung nicht zwingend überlegen.
- Research Affiliates räumt ein, dass die Value-Prämie einen großen Teil der Performance seiner Indizes erklärt.
- Blitz und de Groot (2004) finden für Rohstoffe wenig oder keine Rolle in einem Aktien-Anleihe-Portfolio, lassen aber einen Fall für die Risikofaktoren Momentum, Carry und Low Volatility der Rohstoffmärkte zu.
- Sauter sagt, Smart Beta füge kein Alpha hinzu, sondern liefere Faktor-Exposures auf teurere Art.
- Equal Weight verschiebt Dollar in kleinere Titel: die durchschnittliche Marktkapitalisierung fällt von etwa 58 Milliarden Dollar im S&P 500 auf rund 16 Milliarden Dollar im Equal-Weight-Index.
- Fama und French (2014) legen in A Five-Factor Asset Pricing Model dar, dass die Kombination aus Profitabilität, Gewinn geteilt durch Buchwert, und Investmentintensität, jährliches Wachstum der gesamten Aktiva, Value als Risikofaktor ersetzen kann.
- Manche Strategien, etwa Dividend Appreciation, Insider Sentiment, Spin-offs, Rückkäufe und High Quality, können mehr bieten als nur Faktorneigungen und Sektorkonzentration.
- Smart Beta ist teurer als passive Strategien und billiger als aktive, weil weniger tägliche Entscheidungen anfallen.
- Die GEM-Renditen werden mit den in Kapitel 3 beschriebenen multiplen Regressions-Faktormodellen gegen die Fama-French-Carhart-Faktoren Markt, Size, Value und Momentum aus der Datenbibliothek von Kenneth French regressiert, 1974 bis 2013.
- Weil GEM rund 30 Prozent der Zeit in Anleihen liegt, ergänzt ein Fünf-Faktoren-Modell die Überschussrendite des Barclays Aggregate Bond Index als weiteren Faktor.
- Zusätzlich wird ein einfaches Drei-Faktoren-Modell nur mit Aktienmarkt, Anleihemarkt und Momentum gezeigt.
- Unter allen drei Faktormodellen liefert GEM ökonomisch und statistisch signifikante risikobereinigte Überschussrenditen, also Alpha.
- Weil GEM long only ist, sind die Koeffizienten auf die Aktien- und die Anleihemarktfaktoren naturgemäß hoch signifikant.
- GEM hat außerdem eine hoch signifikante Ladung auf Aktienmomentum. Relative-Strength-Momentum spielt damit eine wesentliche Rolle für die starke Performance von GEM.
- Tabelle B.9 regressiert das 12-Monats-Absolute-Momentum-Parity-Portfolio 1974–2012 mit dem Einfaktor-CAPM, dem Drei-Faktor-Fama/French aus Markt, Size und Value nach der Kenneth-French-Website, einem Vier-Faktor-Modell mit zusätzlichem relativem Momentum und einem Sechs-Faktor-Modell, das zusätzlich die Überschussrendite des Barclays Capital U.S. Aggregate Bond und des S&P GSCI enthält.
- Das long-only Parity-Portfolio mit 12-Monats-Absolute-Momentum liefert in allen vier Modellen substanzielle und signifikante Alphas.
- Weil das Parity-Portfolio long only ist, sind die Ladungen auf die Aktien-, Anleihe- und GSCI-Marktfaktoren hochsignifikant.
- Absolute Momentum fängt etwas signifikantes querschnittliches Momentum-Beta ein.
- Die Betas betragen 1,08 für Momentum, 1,27 für Value und 1,26 für Size.
- Die Residualvolatilitäten betragen 7,60 für Momentum, 11,05 für Value und 11,30 für Size.
- Die jährlichen Information Ratios betragen 0,73 für Momentum, 0,26 für Value und 0,19 für Size.
- Morningstar fand das Alpha von PRF negativ, sobald ein Multifaktormodell mit Size, Value, Momentum und Quality verwendet wird.
- Jeder Strategiestil besteht aus Faktoren, die dem systematischen Modell ein Stärke- oder Schwächniveau je Stil geben; die vier Stile Value, Trend, Carry und Fundamentals summieren sich auf einem Asset zu 100 Prozent.
- Gleichgewichtung hieße je 25 Prozent; ein Backtest kann zeigen, dass das nicht optimal ist, und die Gewichte sollen Drawdowns minimieren und Sharpe Ratios maximieren.
- Bei Aktien-Value sind Basisfaktoren das Kurs-Gewinn-Verhältnis, der Kurs-Buchwert und der Kurs zum Free Cashflow; jeder Faktor hat ein Gewicht, die Summe ist die Value-Strategie.
- Für Wechselkurse sind über längere Zeit die Kaufkraftparität und auf vergleichender Basis die Terms of Trade nützliche Value-Maße.
- Buffett’s Alpha findet kein substanzielles Alpha in Size, Buch-zu-Markt und Momentum; erklärend sind Low Beta, definiert als Kauf niedrig riskanter und Short höherer Beta-Assets, und Qualität.
- Long Carry ist für diskretionäre und systematische Händler im Allgemeinen profitabel; wer höchstens etwa 50 Prozent der Zeit richtig liegt, muss bei negativem Carry zusätzlich die Carry-Kosten verdienen.
- Währungs-Carry, long hohe gegen short niedrige Renditen, ist auf lange Sicht profitabel, ähnelt aber short Volatilität und long Risikoassets, weil die Korrelation zu Risikoassets hoch ist, und erleidet in Abverkäufen große Drawdowns.
- Gemessen wird Währungs-Carry unter anderem über Dreimonats-LIBOR-Differenzen und Dreimonats-LIBOR/OIS-Spreads; LIBOR entspricht OIS plus der Differenz aus LIBOR und OIS, OIS ist effektiv risikofrei, die Differenz die Kreditkomponente.
- Bei Rohstoffen ist die Form der Futures-Kurve der Carry-Proxy: Contango bedeutet short Carry, wenn man long ist, Backwardation bedeutet long Carry; eine saisonale Überlagerung kann die Prognose verbessern.
- Ilmanen: die um Nettorückkäufe adjustierte Dividendenrendite, also Dividendenrendite plus Rückkäufe minus Emission, hat die höchste Korrelation mit den Aktienmarktrenditen des nächsten Quartals und ist das passendere Ex-ante-Carry-Maß als die Dividendenrendite allein.
- Trend und Value sind negativ korreliert; zeigen beide long oder beide short, ist das ein attraktiver Punkt, die Positionsgröße zu erhöhen.
- Fundamentalbeispiele sind bei Schwellenländer-Devisen der Aktienindex gegen die Währung, etwa Bovespa und Real über Kapitalzuflüsse, der Kreditanteil über CDS, sowie BIP-Wachstum, Industrieproduktion, Inflation und Arbeitslosigkeit.
- Risikofaktoren außerhalb der vier Stile verändern die erwartete Rendite; Ilmanen hebt die Inflation hervor: steigende Inflation schadet Festzins, fallende ist bullischer, und betroffen sind auch Aktien, energienahe Rohstoffe und Devisen.
- Liquidität ist zu modellieren, inklusive Bid-Offer; in Abverkäufen weiten sich die Spannen und das Volumen fällt, und Renditeunterschiede hochwertiger zu mittelwertiger Unternehmensanleihen können ein Frühindikator sein, weil Kapital dann in die höhere Qualität fließt.
- Bevor die vier Stile summiert werden, gehen Illiquidität, Tail Risks, Wachstum und Inflation ein; eine vom Modell große EM-Position wird gekürzt, wenn die Währung sehr weit handelt.
- Tabelle 6.1 nennt bei Devisen FX-Carry sowie relative und absolute Kaufkraftparität, bei Aktien Dividendenrendite, Book/Price, Sales/Price und FCF/Price, bei Festzins Carry und Rolldown, Real Rates RV, Leistungsbilanz zu BIP und Schulden zu BIP, bei Rohstoffen Futures-Curve-Carry, Mean Reversion und Scarcity Shocks.
- Mean Reversion bei Rohstoffen in dieser Tabelle verweist auf Asness, Moskowitz und Pedersen, Value and Momentum Everywhere, Journal of Finance 68, Nr. 3, 2013, Seiten 929 bis 985.
- Jeder neue Faktor wird erst allein und dann mit den vorhandenen Faktoren gebacktestet; eine niedrigere Sharpe als das aktuelle Modell ist schwer zu rechtfertigen.
- Diese Einzelfaktoren lassen sich nicht alle leicht von Einzelaktien auf Aktienindizes übertragen.
- Verschiedene Aktienindizes haben verschiedene Exposures. Der Bovespa wird eher von Rohstoffen getroffen als der NIFTY. Der S&P 500 hat mehr Finanzexposure als der Nasdaq, der technologielastiger ist.
- Für diese Indizes sind Beta, Korrelationskoeffizient, Volatilität und Rendite zu kennen. Sie lassen sich direktional oder als Relative-Value-Trade handeln, long ein Index und short ein anderer.
- Der S&P 500 ist nach der Marktkapitalisierung der Komponenten gewichtet. Apples starke Bewegung Anfang 2012 machte mehr als 10 Prozent der Gesamtperformance des S&P 500 aus.
- Preisgewichtete Indizes berücksichtigen nur den Kurs jeder Aktie, ignorieren die Marktkapitalisierung und können von der Bewegung einer Firma stark betroffen sein. Die Gewichtung jedes Index muss bekannt sein, um ihn richtig zu lesen.
- Der S&P 500 ist ein Korb aus 500 Aktien, der Dow Jones Industrial Average nur 30 Blue Chips. Der MSCI World umfasst über 1.600 Aktien in mehr als 20 Ländern. Der MSCI Emerging Markets, MXEF Index, bildet die Aktienperformance der Schwellenländer ab.
- Fama und French (1993, 1996) deuten Marktkapitalisierung und Markt-zu-Buchwert-Verhältnis im Drei-Faktoren-Modell als Maße fundamentaler Riskanz: Aktien kleiner Firmen oder mit niedrigem Markt-zu-Buchwert müssen höhere Durchschnittsrenditen verdienen, weil ihr Exposure auf die Size- und Markt-zu-Buchwert-Faktoren höher ist.
- In dieser Deutung verdienen große Aktien niedrigere Renditen, weil sie sicherer sind, und Growth-Aktien mit hohem Markt-zu-Buchwert niedrigere Durchschnittsrenditen, weil sie Absicherungen gegen das Markt-zu-Buchwert-Risiko darstellen.
- Hohe Markt-zu-Buchwert-Portfolios scheinen ein höheres Marktrisiko zu haben als niedrige und schneiden in extremen Abwärtsmärkten und in Rezessionen besonders schlecht ab (Lakonishok et al. 1994).
- Fama und French (1993) lesen die gemeinsame Bewegung bestimmter Papiergruppen als gemeinsames fundamentales Risiko; dieses Kapitel zeigt, dass Mitbewegung ein gemeinsames Exposure anzeigen kann, das Risiko aber nicht fundamental sein muss.
- Noise-Trader-Risiko muss systematisch sein, um im Gleichgewicht bepreist zu werden, und die betroffenen Papiere müssen korrelierte Renditen haben, selbst wenn sie fundamental unkorreliert sind und nur die Noise-Trader-Nachfrage gemeinsam wirkt.
- Die Mitbewegung von Papieren, die sich als fundamental unverbunden erweisen lassen, ist deshalb ein starker Beleg für den Einfluss von Investor Sentiment; das nächste Kapitel wendet diese Vorhersage auf Closed-End-Fonds an.
- Ist das Noise-Trader-Risiko je Asset rein idiosynkratisch, wird es nicht bepreist. Die Ross-Arbitrage (Ross 1976) vieler diversifizierter Arbitrageure, die idiosynkratische Fehlbewertung beseitigt, funktioniert nicht bei korreliertem Sentiment oder segmentierten Märkten.
- Lee et al. (1991) setzen den wertgewichteten Closed-End-Abschlag zu den fundamentalen Risikofaktoren von Chen et al. (1986) in Beziehung: Innovationen der Industrieproduktion, Risikoprämien von Anleihen, Zinsstruktur und erwartete Inflation. Änderungen der Abschläge sind damit nicht korreliert, außer schwach und nicht offensichtlich interpretierbar mit Änderungen der erwarteten Inflation, sodass diese Faktoren die Abschläge nicht erklären.
- Die These, die Mitbewegung mit kleinen Aktien sei ein fundamentaler Risikofaktor, scheitert an TRICON: der Fonds hält große Aktien, ist selbst eine Aktie des achten Größendezils und läuft dennoch mit kleineren Aktien mit. Seine Cashflows sind die einer großen, nicht einer kleinen Aktie, also müsste er nach dieser These wie eine große Aktie handeln.
- In den Monatsregressionen von Juli 1965 bis Dezember 1985, 245 Beobachtungen, haben die Größendezile Marktbetas nahe bei 1, die kleinsten nach dem Text etwa 1,3 und die größten etwa 0,93, und die Betas bleiben fast gleich, wenn die Änderung des wertgewichteten Abschlags weggelassen wird. In Tabelle 3.3 hat Dezil 1 das Marktbeta 1,238 (t-Wert 18,06) und den Koeffizienten der Abschlagsänderung −0,0067 (t-Wert −4,94) bei einem adjustierten Bestimmtheitsmaß von 58,7; Dezil 10 hat das Beta 0,919 (t-Wert 71,34) und den Koeffizienten +0,0010 (t-Wert 3,84) bei 95,4. Die Überschussrendite von Dezil 1 minus Dezil 10 hat auf die Abschlagsänderung den Koeffizienten −0,0077 (t-Wert −4,93) und auf den Markt 0,319 (t-Wert 4,05) bei einem adjustierten Bestimmtheitsmaß von 13,5.
- Die Zugehörigkeit zum Größendezil wird zu Jahresbeginn festgelegt und das Jahr über gehalten, die Renditen werden mit der Marktkapitalisierung zu Monatsbeginn gewichtet, und bei fehlender Rendite fällt die Firma im laufenden und im folgenden Monat aus dem Portfolio. Weil die Abschläge zum Freitagsschluss gelten, werden Markt- und Dezilrenditen auf genau diese Tage gerechnet. Mit vollen Monatsrenditen werden die Ergebnisse etwas schwächer, der Koeffizient der Abschlagsänderung bleibt aber in allen Dezilen zweiseitig auf dem 1-Prozent-Niveau signifikant, außer in Dezil 9 auf dem 2-Prozent-Niveau.
- Die Koeffizienten der Abschlagsänderung sind monoton in der Portfoliogröße und wechseln bei den größten Firmen das Vorzeichen.
- Dieselbe Regression mit der Abschlagsänderung von TRICON statt des wertgewichteten Index, Tabelle 3.5, Juli 1965 bis Dezember 1985, 241 Beobachtungen, bleibt im Vorzeichenmuster ähnlich, die Schätzungen liegen aber näher bei null. Dezil 1 hat den Koeffizienten −0,0026 (t-Wert −2,74) und das Marktbeta 1,263 (t-Wert 17,52), Dezil 10 den Koeffizienten +0,0005 (t-Wert 2,94) und das Beta 0,916 (t-Wert 69,80). Die Differenz Dezil 1 minus Dezil 10 hat den Koeffizienten −0,0031 (t-Wert −2,85) und das Marktbeta 0,347 (t-Wert 4,20).
- Im Arbitrage-Pricing-Modell und im Multifaktormodell ist für jeden Faktor ein eigenes Beta der Anlage zu messen. Die drei Schätzwege, historische Marktpreise, Fundamentaldaten und Bilanzdaten, lassen sich auf diese Modelle übertragen, nicht nur auf das CAPM.
- Im CAPM ist die erwartete Rendite der risikolose Satz plus das eine Beta mal die Risikoprämie. In den Mehrfaktormodellen tritt an die Stelle dieses einen Produkts die Summe der Faktorbeiträge.
- Das R² einer Einfaktorregression gegen einen Marktindex schätzt nur den Anteil des Risikos, der auf diesen einen Marktfaktor entfällt. Der Rest gilt als firmenspezifisch.
- Lambda misst die Exposure einer Firma gegenüber dem Länderrisiko getrennt vom Beta gegenüber dem übrigen Marktrisiko. Die erwartete Rendite ist der risikofreie Satz plus Beta mal die reife Aktienrisikoprämie plus Lambda mal die Länderprämie. Das ist ein Zweifaktormodell.
- Im Arbitrage-Pricing- und im Multifaktormodell ist die erwartete Rendite der langfristige Staatsanleihesatz plus die Summe von Faktorbeta mal Faktorprämie. Das Faktorbeta kommt aus historischen Daten oder aus Fundamentaldaten, die Faktorprämie aus historischen Daten.
- Dieselben drei Bestimmungsgrößen, Geschäftsart, operativer Hebel und finanzieller Hebel, lassen sich für die Faktorbetas dieser Modelle verwenden, nicht nur für das CAPM-Beta.
- Die Länderexposur hängt an fast jedem Betriebsteil: Standort der Fabriken, Kunden, Währung der Verträge und das Management des Wechselkursrisikos. Vieles davon ist intern und von außen nicht sichtbar.

## Funktionsweise

- Die Kovarianzmatrix der Renditen wird als V mal W gleich W mal Lambda zerlegt, und die Ladungen sind W transponiert mal die Gewichte.
- Die Gewichte summieren sich zu eins.
- Der Risikoanteil einer Hauptkomponente ist ihr quadriertes Loading mal ihrem Eigenwert, geteilt durch die Summe dieser Terme über alle Komponenten.
- In Matrixform ist rt = α + β ft + εt mit diagonaler Kovarianz D der spezifischen Faktoren. Daraus folgt Cov(rt) = β Σf β′ + D. Sind die Faktoren beobachtet, ist das eine Querschnittsregression; die gestapelte Form R = G ξ′ + E ist dann ein multivariates lineares Regressionsmodell, dessen Störkovarianz im allgemeinen Fall nicht diagonal sein muss.
- Sind die Faktoren beobachtet, schätzt die Kleinste-Quadrate-Methode ξ̂′ = (G′G) hoch −1 G′R. Die spezifischen Varianzen stehen auf der Diagonale von Ê′Ê / (T − m − 1). Das R² des Assets i ist 1 minus dem Verhältnis der entsprechenden Diagonalelemente von Ê′Ê und R′R.
- Diese Kleinste-Quadrate-Schätzung erzwingt nicht, dass die spezifischen Faktoren untereinander unkorreliert sind, und ist deshalb im Allgemeinen nicht effizient. Die Orthogonalität verlangt aufwendige Rechnung und wird oft weggelassen. Zur Prüfung sollen die Nebendiagonalen von Ê′Ê / (T − m − 1) nahe null liegen.
- Kann die Zahl der Assets k die Zahl der Zeitpunkte T übersteigen, verweist der Text auf ein Verfahren in Abschnitt 9.6. Üblich ist außerdem die Annahme, Faktoren und damit rt seien seriell unkorreliert; serielle Abhängigkeit der beobachteten Renditen lässt sich mit den Modellen aus Kapitel 8 entfernen.
- Beim BARRA-Ansatz von Bar Rosenberg sind die beobachteten Fundamentals die zeitkonstanten Betas, und die Faktorrealisationen ft werden zu jedem Zeitpunkt per Regression geschätzt und verändern sich über die Zeit. Bei Fama und French (1992) ist die Faktorrealisation die Rendite eines Hedgeportfolios auf dem beobachteten Fundamental, und die Betas werden danach per Zeitreihenregression geschätzt.
- Im BARRA-Modell der mittelwertbereinigten Überschussrenditen ist ft bei gegebenem β mit gewichteten kleinsten Quadraten schätzbar, Gewichte sind die Standardfehler der spezifischen Faktoren, und m muss kleiner als k sein. Praktisch wird zweistufig geschätzt: erst gewöhnliche kleinste Quadrate, dann verallgemeinerte kleinste Quadrate mit der aus den gepoolten Residuen geschätzten Diagonalmatrix. Die Kovarianz der Überschussrenditen ist β Σ̂f β′ + D̂g.
- Im Einfaktor-BARRA-Fall ist die geschätzte Faktorrealisation die Rendite des Portfolios ω, das ein Halb ω′ D ω minimiert unter der Nebenbedingung ω′β = 1. Die Lösung ist ω′ = (β′ D hoch −1 β) hoch −1 β′ D hoch −1. Summieren sich die Gewichte zu eins, heißt ω Factor-Mimicking-Portfolio. Bei mehreren Faktoren wird die Idee je Faktor angewendet.
- Harry Markowitz definierte 1952 effiziente Portfolios als jene mit der höchsten erwarteten Rendite bei gegebenem Risiko, der Volatilität, oder dem niedrigsten Risiko bei gegebener erwarteter Rendite, und nannte die Methode Mean-Variance-Optimization.
- Vor MVO gab es keinen quantitativen Weg, erwartete Rendite, Volatilität und Korrelation gleichzeitig für optimale Portfoliokombinationen zu nutzen.
- Ein Portfolio aus 1.000 Assets würde 550.000 Kovarianzen verlangen; Anfang bis Mitte der 1960er entstand deshalb das CAPM als vereinfachte Alternative, eine lineare Regression der Überschussrendite auf die Markt-Überschussrendite.
- Der einfachste Lambda-Schätzer ist der Erlösanteil der Firma in einem Land geteilt durch den Erlösanteil der durchschnittlichen Firma dieses Landes. Embraer 2008 etwa 9 Prozent aus Brasilien, durchschnittliche brasilianische Firma 60 Prozent, Lambda 0,15. Weitere riskante Schwellenmärkte im restlichen Umsatz verlangen eigene Lambdas.
- Der zweite Weg regressiert die Aktienrendite auf die Länderanleihe. Die Anleiherendite bildet die Änderung des Länderrisikos ab: die Kurse steigen, wenn das Länderrisiko sinkt, und fallen, wenn es steigt. Die Steigung misst, wie sensibel der Aktienkurs auf diese Wahrnehmung reagiert.
- Embraer gegen die dollardenominierte brasilianische Staatsanleihe 2006 bis 2008: Steigung 0,27. Die Aktienrendite bewegte sich um 0,27 Prozent je 1 Prozent Änderung der Anleiherendite. Mit diesem Lambda, Beta 0,88, Treasury 3,8 Prozent, reifer Prämie 4 Prozent und Länderprämie 3,66 Prozent folgen Dollar-Eigenkapitalkosten von 8,31 Prozent.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Lambda lohnt sich in zwei Fällen. Erstens Schwellenländerfirmen mit überproportionalen Erlösen in entwickelten Märkten, etwa Tata Consulting Services und Embraer mit weniger als 10 Prozent Inlandserlös; ihre Lambdas gegen den Heimatmarkt sollen niedrig sein. Zweitens Firmen entwickelter Märkte mit großen Erlösen aus riskanten Schwellenmärkten, etwa Nestlé und Coca-Cola in Asien und Lateinamerika. Nicht Auslandserlös an sich ist das Problem, sondern Erlös aus Märkten mit erheblichem politischem und wirtschaftlichem Risiko.
- Liegt die Erlösverteilung nahe an der der anderen Firmen im Markt, kann das Beta als Risikomaß genügen. Der Nutzen eines Lambda wird oft vom Schätzfehler überdeckt, weil Produktionsorte und Absicherung über Derivate oder klassische Versicherung meist fehlen oder unvollständig sind.

## Risiken und Grenzen

- MVO-Ergebnisse sind instabil, wenn die Kovarianzmatrix schlecht konditioniert ist, was sehr ähnliche Assets verursachen, und hochsensitiv gegenüber den Inputs, weil MVO deren Schätzfehler maximiert; kleine Inputunterschiede erzeugen große Outputunterschiede und Error-Maximizing-Portfolios.
- Nutzer passen Inputs an, schränken sie ein oder schrumpfen sie mit Vorinformation; Renditeinputs sind besonders unzuverlässig, manche ignorieren sie und nehmen ein Minimum-Varianz-Portfolio.
- DeMiguel, Garlappi und Uppal zeigten 2009, dass Gewinne aus optimaler Diversifikation durch Schätzfehler mehr als aufgezehrt wurden; MVO erzeugt extreme, über die Zeit stark schwankende Gewichte und performt out of sample schlecht, Gleichgewichtung ist praktisch meist überlegen.
- Harvey, Liu und Zhu schlossen 2014 nach einer Signifikanzdeflation für Data-Mining, viele entdeckte Faktoren seien wahrscheinlich falsche Entdeckungen und die meisten behaupteten Befunde der Finanzökonomik wahrscheinlich falsch.
- Mindestens 82 Faktoren wurden in führenden Journals veröffentlicht; Data-Snooping entsteht, wenn man sich auf anomale Daten konzentriert.
- Fama und French nannten CAPM 2004 empirically vacuous; das Scheitern in empirischen Tests macht die meisten Anwendungen ungültig.

## Beispiele

- Dieselbe nachträgliche Immunisierung war schon gegen Studien eingesetzt worden, in denen öffentliche Fundamentaldaten wie das Kurs-Buchwert-Verhältnis und das KGV Überrenditen erzeugten: Niedrige Werte beider Kennzahlen seien nur Signale für Aktien mit abnormal hohem Risiko.
- Diese Risikofaktoren waren vor den Studien nicht definiert worden; nachträglich eigens erfundene Erklärungen dieser Art heißen Ad-hoc-Hypothesen.
- Das Marktmodell ist das bekannteste makroökonomische Einfaktormodell. Für 13 Aktien und den S&P 500 von Januar 1990 bis Dezember 2003 bleiben in der Residuenkorrelation große Werte, etwa 0,45 zwischen Caterpillar und Alcoa und 0,48 zwischen General Motors und Ford. Die Annahme unkorrelierter spezifischer Faktoren ist damit verletzt.
- Chen, Roll und Ross (1986) verwenden unerwartete Änderungen makroökonomischer Variablen, also Residuen nach Entfernen der dynamischen Abhängigkeit, einfach über ein VAR. Im Beispiel sind die Faktoren die Residuen eines per BIC gewählten VAR(3) auf dem CPI-Wachstum und dem Wachstum der Zivilbeschäftigung ab 16 Jahren, eingesetzt von 1990 bis 2003. Alle 13 Überschussrenditen hängen negativ an der CPI-Überraschung, die R² sind niedrig, und die Modellkorrelationsmatrix liegt nahe an der Einheitsmatrix.
- Fama und French nennen drei Fundamentals, die hohe Anteile der Variabilität der Überschussrenditen erklären: die Marktüberschussrendite, SMB als kleine minus große Aktien bei Sortierung nach Marktkapital, und HML als Value minus Growth, wobei Value ein hohes Verhältnis von Buchkapital zu Marktkapital hat.
- Der Faktorbegriff unterscheidet sich zwischen den Modellen. Weil das Modell linear ist, lassen sich Fundamentals zu einem neuen Merkmal zusammenziehen und das Ergebnis als Einfaktormodell bezeichnen; die Faktorzahl ist dann mit Vorsicht zu lesen. In statistischen Faktormodellen ist die Faktorzahl klarer bestimmt.
- Der PowerShares FTSE RAFI US 1000 (PRF) auf die 1.000 größten fundamental gereihten Firmen und der iShares Russell Mid-Cap Value (IWS) liefen seit dem PRF-Start Ende 2005 sehr ähnlich, IWS leicht vorn.
- IWS hat eine jährliche Kostenquote von 0,25 Prozent, PRF von 0,39 Prozent.
- Andere passiv verwaltete ETFs mit Faktorneigung kosten nur 0,07 bis 0,12 Prozent im Jahr.
- Anleger in PRF zahlen eine zusätzliche Gebühr für einen Index, der einem traditionellen Mid-Cap-Value-Index sehr ähnlich ist.
- PDP, das PowerShares DWA Momentum Portfolio, nutzt relative Stärke auf Einzelaktien, und Morningstar nennt als Benchmark den Russell Midcap Growth Index.
- IWP, der iShares Russell Mid-Cap Growth, kostet 0,25 Prozent im Jahr bei 25 Prozent Umschlag, PDP kostet 0,67 Prozent bei 66 Prozent Umschlag.

## Unterschiedliche Quellenpositionen

- Mandelbrot bestritt die zwei Hauptannahmen, Preise folgten einer Normal- oder Lognormalverteilung und seien voneinander unabhängig: die Verteilung habe instabile Varianz und dickere Ränder, von ihm Cauchy genannt, auch stable Paretian, Pareto-Levy oder Levy-Mandelbrot, sodass katastrophale Einbrüche häufiger sind als unter der Normalverteilung.
- Selbst ohne Autokorrelation der Preise ist ihre Volatilität über die Zeit korreliert, große Ausschläge clustern; CAPM und verwandte Modelle unterschätzen deshalb Marktrisiko und das Kapital, das Institute halten sollten.
- Trotz der Probleme nutzen Forscher weiter lineare Drei- und Vier-Faktor-Modelle als groben Leitfaden für Stärke und Signifikanz; sie sollen in Kapitel 8 die Momentum-Ergebnisse mitbestätigen.
- Fama und French ergänzten 1992 Value und Size, Carhart 1997 querschnittliches Momentum als vierten Faktor.
- Aus der Analyse von Fama und French ist nicht ersichtlich, wie Größe oder Markt-zu-Buchwert, deren ökonomische Deutung von vornherein zweifelhaft ist, zu zuvor unbemerkten Indikatoren fundamentalen Risikos wurden, wichtiger als das Marktrisiko selbst; sie vermuten einen Stellvertreter für verschiedene Aspekte des Distress-Risikos, direkte Evidenz dafür fehlt, und selbst sie bieten keine Risikodeutung der Momentum-Evidenz.
- Fama und French (1993, 1996) deuten die höheren Durchschnittsrenditen von Aktien mit hohem Buch-zu-Markt-Verhältnis und von kleinen Aktien als höheres Risiko; Glamour-Aktien gelten darin als weniger riskant und Value-Aktien als riskanter, sodass die Mehrrendite von Value definitionsgemäß keine risikoadjustierte Überrendite ist.
- Das Risiko, für das ein hohes Buch-zu-Markt-Verhältnis stehen soll, nennen sie Distress-Risiko; direkte Evidenz für diese Vermutung lag nach dem Text noch nicht vor.
- Fama und French (1993) nehmen die gemeinsame Bewegung von Papieren ähnlicher Größe oder ähnlichen Buch-zu-Markt-Verhältnisses als Beleg für gemeinsames fundamentales Risiko.
- Aus der Verhaltenstheorie ist Noise-Trader-Risiko ebenfalls systematisch, sodass Papiere mit demselben Anlegerstimmung gemeinsam laufen; die gemeinsame Bewegung kleiner Aktien beweist deshalb den fundamentalen Risikofaktor nicht und unterscheidet die Deutungen nicht.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 286–305 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-016-p286-p305|S. 286–305]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 134–153 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-008-p134-p153|S. 134–153]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 248–267 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 400–419 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-022-p400-p419|S. 400–419]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 419–438 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-023-p419-p438|S. 419–438]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 438–457 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-024-p438-p457|S. 438–457]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 20–39 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-002-p020-p039|S. 20–39]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 58–77 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-004-p058-p077|S. 58–77]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 115–134 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-007-p115-p134|S. 115–134]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 77–96 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-005-p077-p096|S. 77–96]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 115–134 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-007-p115-p134|S. 115–134]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 191–210 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-012-p210-p229|S. 210–229]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 172–191 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-010-p172-p191|S. 172–191]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 191–210 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-011-p191-p210|S. 191–210]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 267–286 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-015-p267-p286|S. 267–286]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 286–305 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-016-p286-p305|S. 286–305]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 438–457 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-024-p438-p457|S. 438–457]]

## Verwandte Themen
