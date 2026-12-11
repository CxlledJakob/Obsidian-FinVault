---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/24 - Makroökonomie/24 - Makroökonomie|24 - Makroökonomie]]"
weitere_hauptthemen: ["[[Trading/Notes/15 - Intermarket-Analyse/15 - Intermarket-Analyse|15 - Intermarket-Analyse]]"]
unterthema: "Geldpolitik"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Zinsstrukturkurve


## Kurzdefinition

- Der Duration Spread, auch Steigung der Zinsstrukturkurve genannt, ist die Differenz der Renditen von Schuldpapieren gleicher Kreditqualität und verschiedener Duration, also verschiedener Restlaufzeit.
- Die Zinskurve ist ein Graph verschiedener Rückzahlungsrenditen von Anleihen gegen die Restlaufzeit, eine Momentaufnahme der aktuellen Marktrenditen.

## Kernaussagen

- Die Steigung der Zinsstrukturkurve ist einer der Faktoren des Arbitrage-Pricing-Modells, neben der Inflationsrate und dem Spread zwischen Anleihen niedriger und hoher Qualität.
- Ein positiver Spread, bei dem die langfristigen Sätze höher sind als die kurzfristigen, ist oft ein bullischer Indikator für künftige Änderungen der Aktienkurse, besonders bei Aktienindizes, die nicht inflationsbereinigt sind.
- Bei den Zinsreihen sind die Stichprobenmittel proportional zur Laufzeit, die Stichprobenstandardabweichungen umgekehrt proportional zur Laufzeit.
- Bei den Anleiherenditen steigen die Stichprobenstandardabweichungen mit der Laufzeit, während die Stichprobenmittel über alle Laufzeiten stabil bleiben.
- Die zehnjährigen und einjährigen Treasury-Constant-Maturity-Sätze bewegen sich im Gleichlauf, die Einjahressätze wirken aber volatiler. Der Text datiert die Monatsplots von April 1954 bis Februar 2009, Bildunterschrift und Tabelle 1.3 von April 1953 bis Februar 2009.
- Die meisten betrachteten Reihen haben positive Exzess-Kurtosis. Die Zinsen stammen von der Federal Reserve Bank of St. Louis, die monatlichen Anleiherenditen sind Fama-Bond-Portfolio-Renditen aus CRSP.
- Die Zinsstruktur ist das Beispiel, in dem die zeitliche Entwicklung der Beziehung zwischen Zinssätzen verschiedener Fälligkeit untersucht wird.
- Verwendet werden die einjährige und die dreijährige Treasury Constant Maturity Rate, 2467 Wochenwerte vom 5. Januar 1962 bis 10. April 2009, in Prozent, von der Federal Reserve Bank of St. Louis.
- Streng genommen wären die beiden Reihen gemeinsam multivariat zu modellieren; die Regression lässt die Gleichzeitigkeit aus.
- Die Niveauregression r3t gleich 0,832 plus 0,930 mal r1t plus et hat die residuale Standardabweichung 0,523, das Bestimmtheitsmaß 96,5 Prozent und die Standardfehler 0,024 und 0,004, ist aber unzureichend.
- Unter Einheitswurzeln sind die beiden Sätze nicht kointegriert, ein langfristiges Gleichgewicht wird nicht gestützt.
- Eine invertierte Zinsstrukturkurve bedeutet, dass die Zinssätze umgekehrt zu ihrer Restlaufzeit verlaufen; dieses Muster kam im Stichprobenzeitraum vor.
- Die Änderungen c1t und c3t sind die ersten Differenzen; ihre Regression lautet c3t gleich 0,792 mal c1t plus et, residuale Standardabweichung 0,0690, Bestimmtheitsmaß 82,5 Prozent, Standardfehler 0,0073.
- Mit MA(1)-Fehler gilt c3t gleich 0,794 mal c1t plus et und et gleich at plus 0,1823 mal at minus 1, residuale Standardabweichung 0,0678, Bestimmtheitsmaß 83,1 Prozent, Standardfehler 0,0075 und 0,0196.
- Daraus folgt r3t gleich r3,t minus 1 plus 0,794 mal (r1t minus r1,t minus 1) plus at plus 0,182 mal at minus 1.
- Der t-Quotient der Steigung in der Änderungsregression fällt von 107,91 auf 48,44 mit dem heteroskedastizitätskonsistenten und auf 39,92 mit dem Newey-West-Schätzer.
- Die wöchentlichen Renditen der Moody's-Aaa- und -Baa-Anleihen derselben Spanne sind Durchschnitte der Tagesrenditen und stammen ebenfalls von der Federal Reserve Bank of St. Louis.
- Wegen invertierter Zinsstrukturkurven soll der Spread der Zinssätze nichtlinear sein.
- Der Wochen-Spread s_t = r_{3t} − r_{1t} verwendet die konstanten Laufzeiten der einjährigen und der dreijährigen US-Treasury von 5. Januar 1962 bis 10. April 2009; der Text nennt s_t den Spread der Log-Zinssätze.
- Die Änderung des Spreads ist s*_t = (r_{3t} − r_{3,t−1}) − (r_{1t} − r_{1,t−1}) = s_t − s_{t−1}.
- Linearität von {s_t} und von {s*_t} ist auf dem 5-Prozent-Niveau mit Nichtlinearitätstests zu prüfen, und für beide Reihen ist ein Schwellenmodell zu bauen und zu prüfen.
- Die Reihen stammen aus w-gs1yr.txt und w-gs3yr.txt beziehungsweise von der Federal Reserve Bank of St. Louis.
- Die monatlichen Logrenditen von US-Anleihenindizes mit Laufzeiten 30, 20, 10, 5 und 1 Jahr umfassen Januar 1942 bis Dezember 1999 und 696 Beobachtungen.
- Die ersten zwei gemeinsamen Faktoren erklären mehr als 90 Prozent der Variabilität, 95,7 Prozent mit der Hauptkomponentenmethode und 90,5 Prozent mit Maximum Likelihood. Die spezifischen Varianzen der fünf Indizes sind sehr klein.
- Unrotiert laden alle fünf Laufzeiten ungefähr gleich auf den ersten Faktor, der die allgemeinen US-Anleihenrenditen darstellt. Die Ladungen auf den zweiten Faktor sind positiv mit der Restlaufzeit korreliert, in der Hauptkomponentenlösung 0,253, 0,240, 0,140, minus 0,142 und minus 0,585, und summieren sich ungefähr auf null.
- Dieser zweite Faktor ist der Laufzeiteffekt und zugleich der Kontrast zwischen langfristigen Anleihen, Laufzeit 10 Jahre oder länger, und kurzfristigen Anleihen.
- Nach der Rotation sind die Ladungen des ersten Faktors proportional zur Restlaufzeit und die des zweiten umgekehrt proportional zur Restlaufzeit.
- Ein VARMA(2,1) entfernt die serielle Abhängigkeit, verändert die gleichzeitige Korrelationsmatrix aber kaum. Die Korrelation zwischen 30- und 20-jährigem Index ist 0,98, zwischen 30- und 1-jährigem Index 0,63 vor und 0,66 nach dem VARMA. Die Faktorenanalyse wird deshalb direkt auf die Renditen angewendet.
- In den Prognosetests 1984–2003 hat die Steigung der Zinsstrukturkurve keine Vorhersagekraft für US-Aktienrenditen oder die Überrendite gegenüber Anleihen; die adjustierten R² liegen bei 0,00 oder 0,01, die t-Werte zwischen −1,03 und 0,55.
- Aktien: 1 Monat t = −0,64 und R² 0,00, 3 Monate −0,85 und 0,01, 12 Monate 0,55 und 0,00. Überrendite: −1,03 und 0,00, −0,83 und 0,01, −0,79 und 0,01.
- In den dismal years 1964–1981 erklärt dieselbe Steigung, als Proxy für die Markterwartungen von Wachstum und Inflation, etwa 15 Prozent der Einjahres-Aktienrendite, t = −3,01.
- Eine Verlängerung einzelner Variablen bis 1960 ändert den Befund fehlender Vorhersagekraft im Hauptzeitraum 1984–2003 nicht.
- Ein Anleihe-Arbitrageur kann feststellen, dass der Preis einer 30-jährigen Staatsanleihe nach einem Modell der Zinsstrukturkurve nicht zum Preis der 10-jährigen passt.
- Solche Differenzen sind gewöhnlich kurzlebig und das Feld von Daytradern.
- Die Rendite bis zur Fälligkeit ist der Satz, der die erwarteten Kupon- und Tilgungszahlungen auf den Marktpreis diskontiert. Bei effizienten Anleihepreisen gleicht sie der geforderten Rendite für das übernommene Risiko.
- Die geforderte Rendite der Schuld ist der risikofreie Satz für die Laufzeit plus eine Ausfallprämie, die mit dem Ausfallrisiko variiert.
- Technische Anleihe-Arbitrage prüft, ob der Preis einer 30-jährigen Staatsanleihe nach einem Modell der Zinsstrukturkurve zum Preis der 10-jährigen passt.
- Weicht das Verhältnis ab, ist die Differenz gewöhnlich kurzlebig und das Feld von Daytradern.
- Die Rendite bis zur Fälligkeit diskontiert die erwarteten Kupon- und Tilgungszahlungen auf den Marktpreis. Bei effizienten Preisen gleicht sie der geforderten Rendite.
- Im Formelanhang ist der Wert einer Anleihe der Barwert der erwarteten Cashflows, diskontiert mit eins plus der geforderten Rendite der Anleihe.
- Die Ausfallprämie ist der Aufschlag auf den risikofreien Satz, der das Ausfallrisiko entschädigt. Der risikofreie Satz hängt von der Laufzeit ab.
- Am kurzen Ende der US-Festzinskurve, etwa null bis zwei Jahre, werden Zentralbanken, Geldpolitik und Inflationserwartungen bepreist. Der Bauch, etwa zwei bis sieben bzw. zehn Jahre, preist die Risikoprämie, das lange Ende ab etwa zehn Jahren die Wachstumserwartungen.
- Flattener und Steepener handeln Abschnitte der Kurve DV01-neutral auf eine Sicht zum Spread. Das Beispiel sind die US-Zehnjährigen gegen die US-Zweijährigen, die 2s10s. Wer den Spread unter 185 Basispunkten erwartet, setzt einen Flattener auf, wer ihn über 185 Basispunkten erwartet, einen Steepener. Die 2s10s sind zugleich ein Indikator für die Fed.
- Ein Bear Flattener rechnet damit, dass die Sätze am kurzen Ende stärker steigen als am langen Ende. Ein Bull Flattener rechnet damit, dass die langen Sätze stärker fallen als die kurzen.
- Im Straffungszyklus 2004 verflachte die US-2s10s. In der Lockerung der Tech-Blase 2000 und in der Krise 2008 mit Bear Stearns und Lehman versteilerte sie.
- Carry ist die Zinsdifferenz der Beine, die der Anleger bei DV01-neutraler Position ausgleichen muss, weil jedes Bein einen anderen Satz hat. Rolldown heißt, den Kontrakt oder das Festzinspapier am Monats- oder Quartalsende so zu rollen, dass die Laufzeit wieder dem Profil des ursprünglichen Trades entspricht.
- Eine Inversion weiter außen auf der Kurve preist typischerweise Ausfallrisiko ein. Näher am kurzen Ende und weniger steil bedeutet sie eher bevorstehende Senkungen und dient als Rezessionsmaß. In Portugal lag die Fünfjahresrendite um mehrere Prozentpunkte höher. Weitere Inversionen zeigten Griechenland, Spanien, Italien und Belgien.
- Wegen Term Premium und positiver Steigung liegen Treasury-Futures gewöhnlich in Backwardation, der Frontkontrakt teurer als die ferneren. Das ist ungewöhnlich, weil die meisten Futures wegen Trag- und Lagerkosten über dem Underlying handeln.
- Treasury-Bond- und Note-Futures werden physisch beliefert, anders als der bar abgerechnete S&P-500-Future. Daraus folgt Cheapest-to-Deliver: je nachdem, was der Future-Preis tut, sind bei Fälligkeit bestimmte physische Treasuries vorteilhafter zu liefern. Die meisten Händler rollen, um die physische Lieferung zu vermeiden.
- Der Dirty Price enthält die aufgelaufenen Zinsen, der Clean Price, also der quotierte Preis, enthält sie nicht.
- US-Festzins-Futures haben 200.000 Dollar Nominal im Zweijährigen und 100.000 Dollar im Fünfjährigen, Zehnjährigen, im 15+ und im 25+. Tick und Tickwert: TU1 ein Viertel und 15,625 Dollar, FV1 ein Viertel und 7,8125 Dollar, TY1 ein Halb und 15,625 Dollar, US1 und WN1 jeweils 31,25 Dollar. Die Monate sind März, Juni, September und Dezember.
- Ein Forward Rate Agreement tauscht einen vorgegebenen Referenzsatz, in den USA LIBOR, gegen einen festen variablen Satz. Es ist stärker maßgeschneidert als der Eurodollar-Future, der an die vierteljährlichen IMM-Termine gebunden ist und keine Konvexität hat. Fixing ist der Handelstag, Settlement der Beginn, Maturity das Ende. Das Beispiel 3*6 über den 15., gestellt im März 2013, startet am 15. Juni 2013 und endet am 15. September 2013, ein Dreimonatssatz in drei Monaten.
- Deutsche Kontrakte im Text: der Schatz deckt etwa zwei Jahre ab (DU1), der Bobl 4,5 bis 5,5 Jahre (OE1), der Bund 8,5 bis 10,5 Jahre (RX1). Gilts und JGBs sind große Märkte, werden hier aber nicht behandelt. Jeder dieser Märkte hat eigene Kontraktgrößen.
- In den USA treiben die erwarteten künftigen LIBOR-Sätze die Swap-Kurve.
- Mit Quantitative Easing und einer Abflachung der Zinskurve zielt die Fed indirekt darauf, eine Liquiditätsfalle zu vermeiden.
- Je nach betrachtetem Kurvenabschnitt liegen die Renditen von US-Treasuries unter der erwarteten Inflation. Die Realrendite ist dann negativ, und Halter von US-Schulden verlieren Kaufkraft.
- Die Tabelle nennt Operation Twist 1 ab 21. September 2011 über 400 Milliarden Dollar, Ende 30. Juni 2012, und Operation Twist 2 ab 20. Juni 2012 über 267 Milliarden Dollar, Ende 31. Dezember 2012. Die ausgewiesene QE-Gesamtsumme bleibt bei 1,85 Billionen.
- Operation Twist begann 1961, als die Fed kürzerfristige Schuld verkaufte und längerfristige kaufte, um die Renditekurve zu glätten. Diese Politik weitet das Basisgeld nicht notwendig aus.
- Seither kündigte die Fed zweimal an, Laufzeiten von drei Jahren oder weniger zu verkaufen und Laufzeiten von 6 bis 30 Jahren zu kaufen. Die erste Ankündigung war am 21. September 2011, im Schnitt 45 Mrd. $ Wertpapiere pro Monat. Das verlängert die Duration des Rentenportfolios der Fed und glättet die Kurve.
- Der Text argumentiert, eine geglättete Kurve erschwere den Banken den Gewinn und schaffe den Bedarf nach einem größeren Credit Spread auf längerfristige Kredite.
- Die Wirkung auf die zehnjährige Treasury-Rendite ließ nach. Kumuliert an den Ankündigungstagen: QE1 −1,00, QE2 −0,14 und das Maturity Extension Program −0,08 Prozentpunkte. Die zehnjährige Rendite lag schon deutlich niedriger als 2008, und der Markt preiste weitere Programme ein.
- Die dreißigjährige MBS-Rendite änderte sich kumuliert um −0,93 Prozentpunkte bei QE1, −0,14 bei QE2 und −0,25 beim Maturity Extension Program. Quelle Michael Bauer, San Francisco Fed, 21. Mai 2012.
- Vor der LTRO-Ankündigung und nach LTRO I und II senkte die EZB die Renditen in Italien und Spanien deutlich und stellte die Kurve steiler. Abbildung 11.6 zeigt die italienische Staatskurve von 2 bis 10 Jahren Ende November 2011 gegen Anfang März 2012.
- Die Outright Monetary Transactions zielen auf Laufzeiten von einem bis drei Jahren. Die deutsche Zweijährige notierte zeitweise mit negativer Rendite.
- Maastricht misst die Dauerhaftigkeit der Konvergenz am langfristigen Zins. Er darf nicht mehr als 2 Prozentpunkte über dem Satz der drei bei der Preisstabilität besten Mitgliedstaaten liegen.
- Trotz des Hilfspakets blieb die griechische Renditekurve invers, und die Renditen stiegen weiter. Eine inverse Kurve zeigt typischerweise eine hohe Ausfallwahrscheinlichkeit an.
- Die spanische zehnjährige Rendite stieg auf 7 Prozent und ist auf diesem Niveau nicht tragbar.
- Die Outright Monetary Transactions zielen auf Laufzeiten von einem bis drei Jahren und haben keine Größengrenze.
- Ein Papier ist nur risikofrei, wenn es weder Ausfall- noch Wiederanlagerisiko hat. Für einen Fünfjahreshorizont ist der risikofreie Satz die erwartete Rendite einer ausfallfreien fünfjährigen Nullkuponanleihe des Staates. Ein sechsmonatiger Treasury Bill ist ausfallfrei, aber nicht risikofrei, weil der Satz in sechs Monaten unbekannt ist. Auch eine fünfjährige Kuponanleihe ist nicht risikofrei, weil die Kupons zu heute nicht bekannten Sätzen wieder angelegt werden.
- Die puristische Sicht verlangt für jede Laufzeit einen eigenen risikofreien Satz und damit verschiedene erwartete Renditen. Der Barwerteffekt laufzeitspezifischer Sätze ist bei gutartigen Zinsstrukturen aber klein.
- Gutartig heißt eine steigende Zinskurve, bei der die langfristigen Sätze höchstens 2 bis 3 Prozentpunkte über den kurzfristigen liegen. Bei sehr großen Abständen in die eine oder andere Richtung soll man bei den laufzeitspezifischen risikofreien Sätzen bleiben.
- Als praktischer Kompromiss wird die Duration des ausfallfreien Papiers an die Duration der Cashflows angepasst. In der Investitionsrechnung liegen diese Durationen meist zwischen 3 und 10 Jahren. In der Bewertung, bei unterstellter unendlicher Lebensdauer der Firma, liegen sie oft deutlich über 10 Jahren und steigen mit dem erwarteten Wachstum.
- In entwickelten Märkten, in denen der Staat wenigstens bei Schulden in eigener Währung als ausfallfrei gilt, ist der risikofreie Satz für lange Analysen der langfristige Staatsanleihesatz und für kurze Analysen der kurzfristige Staatssatz.
- Die historische Risikoprämie muss dasselbe Staatspapier verwenden wie der risikofreie Satz. Für langfristige US-Analysen ist das die Überschussrendite der Aktien über Treasury Bonds, nicht über Treasury Bills.
- Die US-Zinskurve war in den meisten der vergangenen sieben Jahrzehnte steigend. Die Aktienprämie fällt deshalb größer aus, wenn sie gegen kürzere Staatspapiere wie Treasury Bills gerechnet wird.
- Neben dem Niveau der T-Bond-Sätze beeinflusst die Zinsstruktur das Kurs-Gewinn-Verhältnis. In der Regression der S&P-500-Gewinnrendite 1960 bis 2010 senkt jeder zusätzliche Prozentpunkt Abstand zwischen T-Bond- und T-Bill-Satz die Gewinnrendite um 0,3655 Prozentpunkte. Die Gleichung lautet EP gleich 0,0261 plus 0,6869 mal T-Bond-Satz minus 0,3655 mal (T-Bond-Satz minus T-Bill-Satz), R² 0,478, t-Wert des Spread-Koeffizienten 1,50.
- Flachere oder negativ geneigte Zinskurven gehen mit niedrigeren Kurs-Gewinn-Verhältnissen einher, nach oben geneigte mit höheren. Das wirkt auf den ersten Blick überraschend. Die Steigung der Zinskurve war zumindest in den USA ein Frühindikator des Wirtschaftswachstums, eine stärker aufwärts geneigte Kurve ging mit höherem Wachstum.
- Im Juli 2000 betrug die Korrelation der Länder-KGVs mit dem Abstand zwischen langem und kurzem Zins plus 0,70, die mit dem Zehnjahreszins minus 0,73. Die Querschnittsregression lautet PE gleich 42,62 minus 360,9 mal Zehnjahreszins plus 846,61 mal (Zehnjahreszins minus Zweijahreszins), R² 59 Prozent.
- Die Abstände von Zehnjahres- minus Zweijahreszins im Juli 2000 betrugen unter anderem im Vereinigten Königreich minus 0,08 Prozent, in Deutschland plus 0,26 Prozent, in Frankreich plus 0,37 Prozent, in Japan plus 1,27 Prozent, in den USA minus 0,20 Prozent und in Australien minus 0,04 Prozent.
- Anfang 2011 stand der T-Bill-Satz bei 0,13 Prozent und der T-Bond-Satz bei 3,29 Prozent. Damodaran setzt in die Prognose EP gleich 0,026 plus 0,6869 mal 0,0329 minus 0,3655 mal 0,0013 gleich 0,0481, das zugehörige KGV ist 20,77, gegen ein tatsächliches S&P-500-KGV von 15.
- An den Festzinsmärkten ist eine übliche Strategie, kurzfristige Zinsinstrumente zu kaufen oder zu verkaufen und die Gegenposition in langfristigen Zinsinstrumenten einzugehen. Der Wert dieses Spreads hängt von Änderungen der Zinsstrukturkurve ab, der Beziehung zwischen kurz- und langfristigen Zinsen.
- Treasury-Preise bewegen sich gegenläufig zu den Zinsen. Steigen die Zinsen, fallen die Treasury-Preise. Fallen die Zinsen, steigen die Treasury-Preise. Die Notierung erfolgt in Punkten und 32steln des Nennwerts.
- Portfoliomanager wollen Wert schaffen, indem sie die sich ändernde Form der Zinskurve über die Zeit antizipieren. Die Performance festverzinslicher Anlagen wird von diesen Formänderungen getrieben.
- Am kurzen Ende links stehen die Kurzfristzinsen. Nach rechts steigen die Renditen, weil über längere Zeiträume mehr Risiko erwartet wird; im abgebildeten Beispiel steigt die Kurve.
- Die tatsächliche Form der Zinskurve spiegelt erwartete Änderungen der Kurzfristzinsen und die Risikoprämie für das Halten langfristiger Assets. Eine inverse Zinskurve kann anzeigen, dass eine Rezession erwartet wird.
- Die Yield to Maturity oder Gross Redemption Yield berücksichtigt das Muster der künftigen Kuponzahlungen, die Restlaufzeit und die kapitalmäßige Rückzahlung am Ende. Sie entspricht dem internen Zinsfuß der Anleihe, dem Satz, der die abgezinsten Cashflows dem aktuellen Preis gleichsetzt.
- Die Kupon-Zinskurve zeigt nur Anleihen mit demselben Kuponsatz. Die Par-Zinskurve zeigt nur Anleihen, die aktuell nahe am Nennwert notieren. Die Zero-Coupon- oder Spot-Kurve verwendet die Rendite von Nullkuponanleihen, die nur einen einzigen Cashflow bei Fälligkeit haben.
- Anleihen sind eine Reihe definierter künftiger Cashflows und deshalb relativ leicht zu bepreisen. Systematisches Risiko in Form der Duration ist im Rentenprozess zentral.
- Die sich ändernde Form der Zinsstrukturkurve lässt sich in drei Bewegungen zerlegen: Shift, Twist oder Slope, und Curvature oder Butterfly.
- Der Shift-Effekt unterstellt eine parallele Verschiebung der Renditen an allen Laufzeitpunkten. Gemessen wird sie an bestimmten Laufzeiten oder als durchschnittliche Verschiebung über die ganze Kurve.
- Twist oder Slope misst die Wirkung von Steigungsänderungen und anderen nicht parallelen Bewegungen. Die Kurve kann um einen Drehpunkt rotieren oder sich an einem Ende weniger stark bewegen als am anderen und dadurch steiler oder flacher werden.
- Curvature misst die sich ändernde Krümmung der Kurve, etwa wenn sich die Renditen in der Mitte stärker ändern als am langen oder am kurzen Ende.
- Carry ist ein zusätzlicher Renditebeitrag allein aus der Zeit. Bei sonst gleichen Bedingungen entsteht er aus der Konvergenz oder dem Rolldown, wenn die Anleihe der Fälligkeit näher kommt, und aus der Kuponrendite, wenn Zinsen auflaufen und gezahlt werden.
- Die Gesamtrendite eines Anleiheportfolios lässt sich in Carry, die Bewegung der Zinsstrukturkurve, gemessen durch Shift, Slope und Curvature, und die Änderung der Credit Spreads zerlegen.
- Portfoliomanager ziehen die Genauigkeit von Bottom-up-Modellen vor, die die Zinseffekte je Anleihe oder Instrument im Portfolio und in der Benchmark zerlegen und zu einer Attribution aggregieren, die zum Anlageentscheidungsprozess passt. Das unterscheidet sie von den Top-down-Ansätzen von van Breukelen und Campisi.
- Im detaillierten Treasury-Beispiel beträgt die Zinsänderung bei der Benchmark-Duration von 4,88 genau −1,25 Prozent. Die Parallelverschiebung kostet (3,94 − 4,88) mal 1,25 Prozent = 118 Basispunkte, die nicht parallele Bewegung weitere 74 Basispunkte, weil die langen Sätze stärker fallen als die kurzen.

## Funktionsweise

- In der Fallstudie ist der Duration Spread die Rendite der zehnjährigen Treasury Note minus die Rendite der Dreimonats-T-Bills.
- Er wurde so und nicht als Dreimonatsrendite minus Zehnjahresrendite definiert, damit ein Aufwärtstrend des Spreads voraussichtlich bullische Folgen für den Aktienmarkt, den S&P 500, hat.
- Tabelle 8.2 führt ihn als Duration Spread (10 Year minus 3 Month) mit dem Kürzel DURSPD und der Nummer 39.
- Dieselbe Fallstudie verwandelte die Dreimonats-T-Bill-Rendite und die Zehnjahres-Treasury-Rendite über den Kehrwert in preisähnliche Reihen, neben den Renditen von Moodys AAA- und BAA-Anleihen.
- Im Arbitrage-Pricing-Modell entsteht die lineare Beziehung zu diesen Faktoren, weil Arbitrageure nach risikolosen Gelegenheiten mit einem Investment von null suchen.
- Fehlt eine gehandelte lange Lokalwährungskurve, liefern Forwards und Futures über die Zinsparität einen Satz. Bei einem Kassakurs von 38,10 Baht je Dollar, einem Zehnjahres-Forward von 61,36 und einem zehnjährigen US-Treasury-Satz von 5 Prozent ergibt sich ein zehnjähriger thailändischer risikofreier Satz von 10,12 Prozent. Formel: Forward gleich Kassa mal (1 plus thailändischer Zins) hoch t geteilt durch (1 plus US-Zins) hoch t.
- Existiert nur ein Einjahres-Forward, wird der Einjahres-Lokalzins herausgerechnet, der Aufschlag über den einjährigen Treasury Bill auf die langfristige Treasury Bond gelegt. Mit Forward 39,95, einjährigem US-Satz 4 Prozent, thailändischem Einjahressatz 9,04 Prozent und Aufschlag 5,04 Prozent auf 5 Prozent zehnjährige US-Rendite folgen 10,04 Prozent auf zehn Jahre.
- Die größte Grenze dieses Weges: Forwards über ein Jahr hinaus sind in vielen Schwellenmärkten schwer zu bekommen, gerade dort, wo man sie bräuchte.
- Van Breukelen nähert die lokale Anleiherendite durch den Zins der Währung minus modifizierte Duration der Kategorie mal der Yield-Änderung dieser Kategorie. Der Zinssatz ist der lokale Zins im Sinne von Karnosky und Singer. Die implizite Yield-Änderung wird als (Rendite minus risikoloser Satz) geteilt durch die modifizierte Duration rückgerechnet.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Auch Staaten sind nicht immer nominal risikofrei. Die Annahme scheitert, wenn eine Regierung Ansprüche früherer Regime nicht anerkennt oder in fremder Währung schuldet. In vielen Schwellenländern und einigen entwickelten Märkten trauen Anleger dem Staat einen Ausfall sogar bei lokalen Schulden zu, und manche Staaten leihen sich langfristig nicht in eigener Währung.

## Beispiele

- Monatliche Treasury-Sätze, April 1953 bis Februar 2009, T = 671, in Prozent, als Mittel, Standardabweichung, Schiefe, Exzess-Kurtosis, Minimum und Maximum: 1 Jahr 5,59, 2,98, 1,02, 1,32, 0,44, 16,72; 3 Jahre 5,98, 2,85, 0,95, 0,95, 1,07, 16,22; 5 Jahre 6,19, 2,77, 0,97, 0,82, 1,52, 15,93; 10 Jahre 6,40, 2,69, 0,95, 0,61, 2,29, 15,32.
- Wöchentliche Treasury-Bill-Sätze, Ende 27. März 2009: 3 Monate ab 8. Januar 1954, n = 2882, Mittel 5,07, Standardabweichung 2,82, Schiefe 1,08, Exzess-Kurtosis 1,80, Minimum 0,02, Maximum 16,76; 6 Monate ab 12. Dezember 1958, n = 2625, Mittel 5,52, Standardabweichung 2,73, Schiefe 0,99, Exzess-Kurtosis 1,53, Minimum 0,20, Maximum 15,76.
- Monatliche Fama-Bond-Portfolio-Renditen, Januar 1952 bis Dezember 2008, T = 684, in Prozent, als Mittel, Standardabweichung, Schiefe, Exzess-Kurtosis, Minimum und Maximum: 1–12 Monate 0,45, 0,35, 2,47, 13,14, −0,40, 3,52; 12–24 Monate 0,49, 0,67, 1,88, 15,44, −2,94, 6,85; 24–36 Monate 0,52, 0,98, 1,37, 12,92, −4,90, 9,33; 48–60 Monate 0,53, 1,40, 0,60, 4,83, −5,78, 10,06; 61–120 Monate 0,55, 1,69, 0,65, 4,79, −7,35, 10,92.
- Der NOB-Spread, Notes over Bonds, ist im Beispiel ein 10-Jahres-Treasury-Note-Future zu 116 und 14/32 gegen einen 30-Jahres-Treasury-Bond-Future zu 118 und 27/32. Der Spread ist 2 und 13/32.
- Erwartet der Händler steigende Zinsen und dass die langfristigen Sätze schneller steigen als die kurzfristigen, verkauft er den 10-Jahres- gegen 30-Jahres-Spread. Wird er später zu 115 und 10/32 gegen 113 und 7/32 gehandelt, also 2 und 3/32, ist der Gewinn gegenüber 2 und 13/32 gleich 10/32.
- Im Drei-Länder-Beispiel sind die so rückgerechneten Yield-Änderungen im Portfolio 0,59 Prozent für britische Anleihen bei Duration 7,8, 0,40 Prozent für japanische bei Duration 1,0, 0,75 Prozent für US-Anleihen bei Duration 4,0 und 0,62 Prozent für das Portfolio bei Duration 5,3. In der Benchmark sind es 0,50 Prozent bei Duration 5,0, 0,20 Prozent bei Duration 2,0, 0,93 Prozent bei Duration 3,0 und 0,62 Prozent gesamt bei Duration 3,9. Die Yields fallen bei den britischen und japanischen Beständen stärker als in der Benchmark und bei den US-Anleihen schwächer.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 400–419 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-022-p400-p419|S. 400–419]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 495–514 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-003-p039-p058|S. 39–58]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-007-p115-p134|S. 115–134]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 590–609 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-032-p590-p609|S. 590–609]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 704–723 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-038-p704-p723|S. 704–723]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-039-p723-p742|S. 723–742]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-010-p172-p191|S. 172–191]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 267–286 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-015-p267-p286|S. 267–286]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 286–305 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-016-p286-p305|S. 286–305]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 305–324 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-017-p305-p324|S. 305–324]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-010-p172-p191|S. 172–191]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 495–514 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 172–191 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-010-p172-p191|S. 172–191]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 191–210 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-011-p191-p210|S. 191–210]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 96–115 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-006-p096-p115|S. 96–115]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 115–134 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-007-p115-p134|S. 115–134]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 229–248 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-013-p229-p248|S. 229–248]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 267–286 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-015-p267-p286|S. 267–286]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-003-p039-p058|S. 39–58]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 400–419 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-022-p400-p419|S. 400–419]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 419–438 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-023-p419-p438|S. 419–438]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 438–457 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-024-p438-p457|S. 438–457]]

## Verwandte Themen
