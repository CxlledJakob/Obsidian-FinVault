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

# Beta-Exposure


## Kurzdefinition

- Alpha ist im Capital-Asset-Pricing-Modell der Achsenabschnitt, den man erhält, wenn die Renditen einer Anlagestrategie auf die Renditen eines Marktindex regressiert werden.
- Alpha ist der Teil der Rendite, der nicht der Volatilität der Strategie, also ihrem Beta, zuzurechnen ist.
- Im allgemeinen Faktormodell ist βij die Faktorladung des Assets i auf den Faktor j, und αi ist der Achsenabschnitt. Im Marktmodell von Sharpe (1970) ist rit = αi + βi rmt + εit die Überschussrendite des Assets auf die Überschussrendite des Marktes, und βi ist das Beta der Aktienrendite.
- Beta ist die Sensitivität eines Portfolios gegenüber Bewegungen des Gesamtmarkts und kann deshalb weder smart noch dumm sein.
- Morningstar hat Smart Beta in Strategic Beta umbenannt.
- Beta misst das Risiko aus dem Exposure gegenüber allgemeinen Marktbewegungen, also das Risiko, das sich nicht wegdiversifizieren lässt.
- Alpha ist das risikobereinigte Performancemaß: die Überschussrendite relativ zur Überschussrendite einer Benchmark.
- Im CAPM ist die Rendite jedes Wertpapiers proportional zu seinem Risiko, gemessen am Markt-Beta; das Modell beschreibt den Zusammenhang von Risiko und erwarteter Rendite für die Preisbildung von Wertpapieren.
- Beta-Risiko ist das Risikomaß, das passive Anleger vom Analysten verlangen. Quantitative Analysten liefern es mit dem Capital Asset Pricing Model und seinen Varianten. Diese Verfahren heißen Beta-Technologien.

## Kernaussagen

- Verdienstliche Anlagestrategien haben Alphas, die in statistisch signifikantem Grad positiv sind.
- Das CAPM mit zeitvariablem Achsenabschnitt und zeitvariabler Steigung lautet rt gleich αt plus βt mal rM,t plus et, et normal mit Varianz σ²e. rt ist die Überschussrendite der Anlage, rM,t die Überschussrendite des Marktes.
- Alpha und Beta folgen Random Walks: αt plus 1 gleich αt plus ηt mit Varianz σ²η, und βt plus 1 gleich βt plus εt mit Varianz σ²ε. Die Innovationen et, ηt und εt sind gegenseitig unabhängig.
- Im Zustandsraum ist der Zustand (αt, βt)′, die Übergangs- und die Auswahlmatrix sind die 2-mal-2-Einheitsmatrix, die Beobachtungszeile ist (1, rM,t), die Messfehlervarianz ist σ²e und die Zustandsinnovationskovarianz ist diagonal mit σ²η und σ²ε.
- Für die monatlichen einfachen Überschussrenditen von General Motors, Januar 1990 bis Dezember 2003, ist der Markt die Überschussrendite des S&P-500-Composite. Zur Spezifikation werden (ση, σε, σe) gleich (0,02, 0,04, 0,1) angesetzt. Die Datenmatrix hat 168 Zeilen.
- Bei diffuser Initialisierung steht in der Startmatrix minus 1 auf den beiden Diagonalen der Zustände.
- Das einfache Marktmodell rt gleich β0 plus β1 mal rM,t plus et, t von 1 bis 168, wird als Zustandsraumregression geschrieben. rM,t ist zum Beispiel die Rendite des S&P-500-Composite.
- Der Zustand ist der feste Koeffizientenvektor. Die Übergangsmatrix ist die Einheitsmatrix, die Zustandsinnovationskovarianz ist null, und es wird diffus initialisiert.
- Lässt man die Koeffizienten wandern, βt plus 1 gleich βt plus Rt ηt mit ηt standardnormal und Rt gleich dem Vektor der σi, dann ist ein einzelner Beta- oder Alpha-Koeffizient zeitlich konstant, sobald sein σi gleich 0 ist.
- Das feste Marktmodell der monatlichen einfachen Überschussrenditen, in Prozent, lautet rt = α + β rM,t + et mit et ∼ N(0, σ²e), hier für t = 1 bis 168.
- Graham: Beta ist ein mehr oder weniger nützliches Maß vergangener Preisschwankungen von Stammaktien.
- Was Graham stört, ist, dass Autoritäten die Beta-Idee mit dem Begriff Risiko gleichsetzen.
- Graham trennt: Preisvariabilität ja, Risiko nein.
- Echtes Anlagerisiko misst sich nach Graham nicht an dem Prozent, um den eine Aktie in einer gegebenen Periode relativ zum Gesamtmarkt im Preis fallen kann, sondern an der Gefahr, Qualität und Ertragskraft durch wirtschaftliche Änderungen oder eine Verschlechterung des Managements zu verlieren.
- Chan et al. (2006) finden von 1989 bis 2001 ein durchschnittliches Alpha von 2,6 Prozent p.a. für US-Wachstumsmanager und 1,2 Prozent p.a. für Value-Manager.
- Houge und Loughran (2006) teilen US-Fondsmanager nach der Faktorladung auf die Value-Prämie: das Quartil mit der höchsten Ladung sind Value-Investoren, das mit der niedrigsten Growth.
- Von 1965 bis 2002 rentierte das Value-Universum mit 16 Prozent p.a. und Value-Manager nach Gebühren mit 11 Prozent; das Growth-Universum rentierte mit 10 Prozent und Growth-Manager nach Gebühren mit 9,9 Prozent.
- Eine Struktur, die long im Value-Beta ist und das Alpha eines momentum-nutzenden Growth-Managers transportiert, gilt als attraktiv, weil Growth-Manager relativ zu ihrem Universum leichter abnormale Renditen erzeugen.
- Jede Nennung von Alpha und Beta ruft das CAPM auf, weil die Trennung von Alpha und Beta aus dem Modell stammt; ohne CAPM haben Alpha und Beta keine Bedeutung.
- Das CAPM ist empirisch haltlos: Beta ist keine gute Beschreibung von Risiko, und über die lange Frist besteht im Wesentlichen kein Zusammenhang zwischen Beta und Rendite.
- Das CAPM unterschätzt die Renditen von Niedrig-Beta-Aktien massiv und überschätzt die Renditen von Hoch-Beta-Aktien.
- Fama und French (2004) schätzen jeden Dezember 1923 bis 2003 für jede Aktie an NYSE, AMEX und NASDAQ ein Beta aus zwei bis fünf Jahren früherer Monatsrenditen, bilden zehn Portfolios und verfolgen die Rendite über die nächsten zwölf Monate; die CAPM-Gerade wird klar verletzt.
- Fisher Black schlug 1993 eine strategische Neigung zu niedrigem Beta und gegen hohes Beta vor.
- Vuolteenaho (2006), Jensen-Alpha 1927 bis 2004: innerhalb von Growth, niedriges Buch-zu-Preis, liegt die Differenz aus long niedrigem Beta und short hohem Beta im Schnitt bei 5 Prozent; innerhalb von Value, hohes Buch-zu-Preis, bei 8,3 Prozent p.a. Die Beta-Arbitrage ist kein bloßer Value-Proxy.
- Grantham (2006): unter den 600 größten US-Aktien seit 1963 haben die niedrigsten Betas die höchste Rendite und die höchsten Betas die niedrigste, das Gegenteil der CAPM-Vorhersage; die Abbildung der relativen Renditen läuft 1963 bis 2006.
- In Europa hat niedriges Beta im Schnitt hohes Beta geschlagen, Abbildung 1986 bis 2006.
- Das CAPM sagt vorher, der kapitalisierungsgewichtete Index sei mittelwert-varianz-effizient, weil alle Anleger dasselbe, das wertgewichtete Marktportfolio, halten. Clarke et al. (2006) zeigen ein Minimum-Varianz-Portfolio mit höherer Rendite und niedrigerem Risiko als der Marktindex.
- Fundamentalindizes auf Gewinn und Dividenden, passiv und regelbasiert, schlugen die kapitalisierungsgewichteten MSCI-Pendants 1984 bis 2004 im Schnitt um 278 Basispunkte p.a. bei im Schnitt 53 Basispunkten niedrigerer Volatilität; die Grenze zwischen Alpha und Beta ist damit verwischt.
- Das CAPM scheitert an Annahmen, die der Realität widersprechen. Zwei kritische: jede Position, long oder short, in jeder Größe ohne Preiseinfluss, und alle Anleger benutzen die Markowitz-Optimierung. Selbst Harry Markowitz benutzt sie nicht.
- Markowitz (2005): fällt die Annahme unbegrenzter Kreditaufnahme, ändern sich die Schlüsse drastisch, der kapitalisierungsgewichtete Markt ist nicht mehr optimal und Beta ist nicht mehr linear mit der Rendite verbunden.
- Für Anleger, die auf Tracking Error starren, ist der risikofreie Bezug nicht ein Zinssatz, sondern der Marktindex. Niedriges und hohes Beta haben keine Bedeutung, wenn das Universum im Tracking Error aufgespannt ist; aktives Management ist zu Benchmark-Beta geworden.
- Die Fixierung auf Alpha und Beta lenkt von der Aufgabe ab, Renditen zu erzeugen, und eine ganze Industrie für Portable Alpha setzt ein gültiges CAPM voraus.
- Portable Alpha eines Managers mit Universum Russell 1000, auf das Beta des S&P 500 gesetzt, kann dieselben Aktien long und short halten, weil beide Large-Cap-Inlandsindizes sich stark überlappen; die Kosten des Short sind dann verschwendet.
- Portable Alpha ergibt nur Sinn, wenn das Alpha mit allen Elementen des bestehenden Portfolios unkorreliert ist. Japanisches Alpha auf ein S&P-500-Beta scheitert, wenn das Portfolio japanische Aktien schon hält.
- Alpha hängt stark vom Benchmark ab. Chan et al. (2006): die Alphas großer Growth-Fonds reichten je nach Benchmark von 0,28 bis 4,03 Prozent, bei Large-Cap-Value von minus 0,64 bis 1,09 Prozent.
- Fama und French (2004): die empirische Bilanz des CAPM ist schlecht genug, um die Art zu entwerten, wie es in Anwendungen benutzt wird. Die ICAPM lässt ihre Faktoren unbestimmt und bleibt hohl; die Ausrede, das CAPM lasse sich nicht wirklich testen, nützt Praktikern nicht.
- Ben Graham: Beta ist ein mehr oder weniger nützliches Maß vergangener Kursschwankungen. Preisvariabilität ja, Risiko nein. Echtes Risiko ist der Verlust von Qualität und Ertragskraft durch wirtschaftliche Änderung oder Verschlechterung des Managements.
- Im CAPM der frühen 1960er von Sharpe, Litner und Treynor folgt aus der Annahme, alle nutzten die Markowitz-Optimierung, ein einziger Faktor, Beta.
- Fundamentalindizes schlagen nach Rob Arnott kapitalisierungsgewichtete Indizes und sind dennoch passiv; daran zeigt sich, wie schwer Alpha und Beta zu trennen sind.
- Portable Alpha ergibt nur Sinn, wenn das Alpha mit allen Bestandteilen des bestehenden Portfolios unkorreliert ist.
- Das Alpha eines Fonds ändert sich stark mit der Benchmark. Chan et al. (2006) finden bei Large-Cap-Growth-Fonds Alphas von 0,28 Prozent bis 4,03 Prozent je nach Benchmark, bei Large-Cap-Value-Managern von minus 0,64 Prozent bis 1,09 Prozent.
- Alpha und Beta sind bequeme Kürzel für den Mehrwert von Fondsmanagern und für Marktvolatilität, können aber die eigentliche Aufgabe behindern, Gesamtrendite zu erzeugen.
- Viele Hedgefonds wirken als Beta-Wetten. Schließt man die Dedicated-Short-Fonds aus, die negativ zu Wetten auf steigende Märkte korrelieren sollten, steigt die mediane Strategiekorrelation von 0,56 auf 0,65.
- Die einzig genannte plausible Erklärung für diese Korrelation über Emerging-Market-Debt, Equity Long/Short und Global Macro ist, dass die Fonds dasselbe tun: Beta oder Momentum mitreiten oder Volatilität verkaufen.
- Jedes Mal, wenn der Aktienmarkt fällt oder die Volatilität steigt, scheinen alle Hedgefonds-Stile Geld zu verlieren.
- Für Pensionsfonds ergibt es wenig Sinn, hohe Gebühren zu zahlen, wenn Strategien wie der Verkauf von Volatilität die eigentlichen Treiber der Hedgefonds-Performance sind.
- Cremers und Petajisto (2006) regressieren die Fonds auf ein Vier-Faktoren-Modell nach Fama und French: Markt, Größe SMB, Stil HML und Momentum UMD. Fett gedruckte Ladungen sind statistisch signifikant.
- Die Faktorbetas lauten: diversifizierte Stockpicker SMB −0,18, HML 1,33, UMD 0,05; konzentrierte Stockpicker SMB 1,67, HML −0,23, UMD 0,15; Sektorwetten SMB 0,92, HML 0,14, UMD 0,12; Closet Indexer SMB 0,17, HML 0,02, UMD 0,07.
- Diversifizierte Stockpicker sind danach Large-Cap-Value. Konzentrierte Stockpicker liegen bei Small Caps mit leichtem Growth-Bias, der nicht statistisch bedeutsam ist. Closet Indexer sind im Wesentlichen Momentum-Spieler, weil kapitalisierungsgewichtete Indizes das so vorgeben.
- Diversifizierte und konzentrierte Stockpicker haben echtes Alpha, brutto und netto. Die diversifizierten führen beim Bruttoalpha und behalten den Vorsprung netto; die konzentrierten haben etwas höhere Gebühren. Sektorwetten haben negatives Bruttoalpha und netto fast −2 Prozent pro Jahr. Closet Indexer vernichten auf Nettoalpha-Ebene Wert.
- Von je 100 Dollar in aktiv verwalteten, also nicht passiven, US-Aktienfonds gehen mindestens 68 Dollar an Manager mit negativem Nettoalpha. Dieselbe Größenordnung gilt für je 100 Dollar in inländischen US-Publikumsfonds.
- Alpha zu erzeugen ist definitionsgemäß ein Nullsummenspiel: Die Gewinne des einen sind unmittelbar die Verluste eines anderen.
- Eine Benchmark bleibt für die Leistungsmessung sinnvoll, um Können von bloßem Laden auf Marktrisiko zu trennen.
- Asness et al. (2001), Hedgefonds 1994 bis 2000: Viel zu viele Fonds haben negatives Alpha und haben nur Betarisiko geladen. Sie sind effektiv Momentum-Spieler.
- Annualisiertes Alpha und die Summe aller Betas: aggregierter Hedgefondsindex −4,45 Prozent und 0,84; Convertible Arbitrage −0,98 und 0,43; Event Driven −2,12 und 0,61; Equity Market Neutral 3,36 und 0,2; Fixed Income Arbitrage −3,78 und 0,36; Long/Short Equity −2,83 und 0,99; Emerging Markets −16,2 und 1,25; Global Macro −6,64 und 0,98; Managed Futures 1,72 und −0,19; Dedicated Short Bias 11,59 und −1,27.
- Positives Alpha haben in dieser Tabelle nur Equity Market Neutral, Managed Futures und Dedicated Short Bias. Emerging Markets verbinden das schlechteste Alpha mit einem Beta über eins.
- Viele Fonds halten schwer zu bewertende OTC-Titel oder illiquide Assets. Asness et al. summieren deshalb das Beta über die laufende und die verzögerten Monatsmarktrenditen, statt nur die gleichzeitige Marktrendite zu nutzen.
- Sauber gebaute Hedgefonds sollten das Alpha erzeugen können, nach dem die Kundenfrage sucht. Vor den bestehenden Fonds ist zu warnen, weil zu viele gehebelte Long-Fonds sind.
- Smart Beta ist ein Sammelbegriff für regelbasierte Strategien, die nicht die üblichen Kapitalisierungsgewichte eines Aktienindex verwenden.
- Nach Russell Investments umfasst Smart Beta transparente, regelbasierte Strategien, die Exposure zu Marktsegmenten, Faktoren oder Konzepten liefern sollen.
- Smart Beta sucht ein besseres Verhältnis von Rendite und Risiko über alternative Gewichtungen, etwa nach Volatilität, Dividenden und Marktrisikofaktoren.
- Zu den bekanntesten Alternativen gehören die 2005 von Research Affiliates entwickelten Fundamentalindizes, die Aktien nach Umsatz, Gewinn, Buchwert und Cashflow reihen.
- Dimensional Fund Advisors brachte gleichzeitig ähnliche Core-Equity-Strategien auf Basis fundamentaler Gewichtungsfaktoren heraus.
- Smart Beta umfasst auch gleichgewichtete Fonds anstelle kapitalisierungsgewichteter Fonds.
- Chow et al. (2011) zeigen, dass jede scheinbare Outperformance alternativer Beta-Strategien gegenüber kapitalisierungsbasierten Indizes auf das Exposure zu Value- und Small-Cap-Faktoren zurückgeht.
- Amenc, Goltz und Le Sourd (2009) sowie Perold (2007) zeigen, dass Fundamentalindexierung eine aktive Strategie mit Value-Neigung ist und der Kapitalisierungsgewichtung nicht zwingend überlegen.
- William Sharpe und Eugene Fama haben Smart Beta beziehungsweise Fundamentalindexierung ein Marketingmittel genannt.
- George Sauter, früherer Chief Investment Officer der Vanguard Group, sagt, sogenannte Smart Betas fügten definitionsgemäß kein Alpha hinzu, sondern lieferten Faktor-Exposures nur auf teurere Weise.
- Low-Volatility- und Low-Beta-Strategien zeigen in akademischen Tests einiges an Potenzial, doch Umschlag und Tracking Error können einen großen Teil des Vorteils aufzehren.
- Kapitalisierungsgewichtete Indizes sind nicht vollständig effizient und nicht optimal, weil Preise noisy sind und nicht alle verfügbare Information voll widerspiegeln.
- West und Larson (2014) von Research Affiliates schreiben, Smart Beta verdiene rund 2 Prozent mehr als kapitalisierungsgewichtete Indizes, und nicht die Gewichtungsmethode, sondern das Rebalancing erzeuge den größten Teil dieser Mehrrendite.
- Im CAPM ist die Rendite eines Wertpapiers proportional zu seinem Risiko, gemessen am Markt-Beta.
- Die Betas betragen 1,08 für Momentum, 1,27 für Value und 1,26 für Size.
- Die Residualvolatilitäten betragen 7,60 für Momentum, 11,05 für Value und 11,30 für Size.
- Die jährlichen Information Ratios betragen 0,73 für Momentum, 0,26 für Value und 0,19 für Size.
- Das long-only Parity-Portfolio zeigt hochsignifikante Ladungen auf die Aktien-, Anleihe- und GSCI-Marktfaktoren.
- Absolute Momentum fängt etwas signifikantes querschnittliches Momentum-Beta ein.
- Systematisches Risiko ist das dem Gesamtmarkt innewohnende Risiko und heißt auch nicht diversifizierbares Risiko.
- Idiosynkratische Volatilität ist diversifizierbares Risiko aus den besonderen Merkmalen eines einzelnen Wertpapiers und hat wenig oder keine Korrelation mit dem Marktrisiko.
- Passive Anleger sehen das Risiko darin, dass das Geschäft weniger Wert liefert als erwartet, und vertrauen darauf, dass dieses fundamentale Risiko im Markt effizient bepreist ist. Risiko, das sich durch Diversifikation beseitigen lässt, wird vom Markt nicht entlohnt. Einmal diversifiziert, glauben sie, preisgeschützt zu sein, weil höheres Risiko so bepreist ist, dass es höhere erwartete Renditen bringt.
- Passive Anleger kaufen Betas. Fundamentalanleger sehen zusätzlich das Preisrisiko, zu viel zu zahlen oder zu billig zu verkaufen, also dass Titel nicht effizient bepreist sind. Ihre Verfahren heißen Alpha-Technologien, zur Abgrenzung von den Beta-Technologien.
- Abnormale Renditen, höhere erwartete Renditen, als das Beta-Risiko impliziert, heißen Alphas. Alpha-Technologien sollen diese Alphas vorhersagen.
- Indexanlage ist die extreme Form passiven Investierens. Man kauft das Marktportfolio oder ein Portfolio wie den S&P 500, das dem Markt nahekommt. Das ist die ultimative Diversifikation, sodass der Anleger das Beta nicht kennen muss. Die Transaktionskosten sind niedrig. Die Gefahr bleibt, zu viel zu zahlen.
- Im CAPM ist die geforderte Rendite einer Anlage der risikofreie Satz plus das Produkt aus ihrem Beta und der Marktrisikoprämie. Die Marktrisikoprämie ist die erwartete Rendite des Marktportfolios aller riskanten Assets über dem risikofreien Satz.
- Das Beta ist die Kovarianz der Anlagenrendite mit der Marktrendite, geteilt durch die Varianz der Marktrendite. Die Normierung setzt das Beta des Marktes auf 1,0. Ein Beta über 1 heißt, der Preis steigt bei steigendem Markt stärker und fällt bei fallendem Markt stärker.
- Das Marktportfolio umfasst Aktien, Anleihen, Immobilien, Humankapital und vieles Weitere. Belohnt wird nur das Risiko, das sich durch Halten dieses Portfolios nicht wegdiversifizieren lässt, also das Risiko des Marktes als Ganzes.
- Anfang 2011 lag der risikofreie Satz zehnjähriger US-Treasuries bei 3,5 Prozent, und kommerzielle Dienste gaben Nike ein Beta von etwa 0,9. Bei 5 Prozent Marktrisikoprämie ist die geforderte Rendite 8,0 Prozent: 3,5 Prozent plus 0,9 mal 5,0 Prozent. Die Risikoprämie von 4,5 Prozent ist die Marktrisikoprämie von 5,0 Prozent abzüglich 0,5 Prozent, weil das Beta unter 1 liegt.
- Der risikofreie Satz ist die Rendite einer US-Staatsanleihe, deren Laufzeit die Dauer der Anlage deckt. Im Kapitel ist der übliche Maßstab die Rendite der zehnjährigen US-Treasury.
- Asset-Pricing-Modelle liefern die geforderte Rendite, also die Kapitalkosten, und nicht den Wert der Anlage. Penman nennt sie Beta-Technologie. Den Wert liefert das Bewertungsmodell, eine Alpha-Technologie, das die geforderte Rendite in der Diskontierung einsetzt.
- Multifaktormodelle setzen die geforderte Rendite als risikofreien Satz plus die Summe aus Faktorsensitivität mal Faktor-Risikoprämie über k Faktoren an. Der Markt ist gewöhnlich Faktor 1.
- Hinter den Multifaktormodellen steht die Arbitrage-Pricing-Theorie. Sie lässt die Renditen von mehreren gesamtwirtschaftlichen Einflüssen abhängen, die sich nicht wegdiversifizieren lassen, und schweigt dazu, welche das sind und wie viele.
- Die geforderte Rendite im CAPM beruht auf zwei Erwartungen, der Sensitivität zum Markt und der Marktrisikoprämie. Beide sind schwer zu schätzen. Das ist die Herausforderung der Beta-Technologie.
- Geforderte Rendite gleich risikofreier Satz plus Risikoprämie. Im Text: 4,5 Prozent Rendite der zehnjährigen US-Note plus 5 Prozent verlangter Zuschlag ergeben 9,5 Prozent, als Ausgleich für den Zeitwert des Geldes und für das Risiko.
- Ein Risikofaktor wirkt auf die Renditen aller Anlagen gemeinsam und erzeugt dadurch Risiko, das sich nicht wegdiversifizieren lässt. Im CAPM ist der Markt der einzige solche Faktor, weil Risiko aus anderen Faktoren dort als wegdiversifizierbar gilt.
- Penman bleibt gegenüber den Zahlen aus Asset-Pricing-Modellen vorsichtig, weil sie zweifelhafte Schätzungen verlangen, und sucht Wege, das Problem zu umgehen, ohne den Risikoabschlag als Bestandteil der Bewertung aufzugeben.
- Schätzungen der Marktrisikoprämie reichen in Lehrtexten und Forschungsarbeiten von 3 bis 9,2 Prozent. Für Nike, Beta etwa 0,9 und risikofreier Satz 3,5 Prozent auf zehnjährige Treasuries, liegt die geforderte Rendite bei 6,2 Prozent, wenn die Prämie 3 Prozent beträgt, bei 8,0 Prozent bei 5 Prozent und bei 10,7 Prozent bei 8 Prozent.
- Anfang 2011, zum Zeitpunkt der Niederschrift, lag der Durchschnitt der Marktrisikoprämie, den Akademiker und Praktiker in Umfragen angaben, bei 5,5 Prozent.
- Als weitere Faktoren neben dem Markt werden Schocks aus Änderungen der Industrieaktivität, die Inflationsrate, der Spread zwischen kurzen und langen Zinsen und der Spread zwischen Unternehmensanleihen niedrigen und hohen Risikos genannt. Firmengröße und das Buch-zu-Markt-Verhältnis gelten als Merkmale des Faktor-Exposure. Penman nennt das Vermutungen und verweist auf Chen, Roll und Ross, Journal of Business, Juli 1986, sowie Fama und French, Journal of Finance, Juni 1992.
- Penman hält die Messung von Betas und Risikoprämien für so unsicher, dass die Beta-Technologie einem Spiel mit Spiegeln gleiche, und will die Fundamentalanalyse auf die Schätzung der Kapitalkosten anwenden. Den Ansatz dazu legt er in die Kapitel 7 und 19, als Alternative zur Standard-Beta-Technologie.
- Standard-Beta-Modelle wie das CAPM versuchen, das Risiko zu messen, die erwartete Aktienrendite nicht zu erhalten. Das Risiko der Rendite wird vom Risiko des zugrunde liegenden Geschäfts bestimmt.
- Im CAPM ist die Risikoprämie einer Anlage die Prämie für das systematische Risiko des Marktportfolios mal dem Beta der Anlage. Betas sind über erwartete Korrelationen von Anlagerendite und Marktrendite definiert und werden typisch aus vergangenen Aktienrenditen gemessen.
- Ein auf 1,3 geschätztes Beta kann mit erheblicher Wahrscheinlichkeit zwischen 1,0 und 1,6 liegen. Bei 5,0 Prozent Marktprämie erzeugt ein Beta-Fehler von 0,1 einen Fehler von 0,5 Prozent in der geforderten Rendite.
- Schätzungen der Marktprämie liegen zwischen 3,0 und 9,2 Prozent. Bei einem Beta von 1,3 beträgt der Unterschied in der geforderten Rendite 8,06 Prozent. Kommentatoren setzten die Prämie am Ende der 1990er auf 2 Prozent, um den hohen Markt zu rationalisieren.
- Das CAPM unterstellt eine Normalverteilung der Renditen, ersatzweise quadratischen Nutzen. Die Standardabweichung untergewichtet die Wahrscheinlichkeit extremer Renditen, und gerade die extremen Verluste schaden.
- Buffett nennt das CAPM verführerisch präzise. Multifaktormodelle vermehren die zu schätzenden Prämien und Betas. Niemand kennt die Marktprämie.
- Fällt der Kurs stärker als der Markt, weist das CAPM ein hohes Beta aus. Stammt der Rückgang aus einer Fehlbewertung gegenüber anderen Aktien, ist die Chance auf eine Überrendite gestiegen. Je weiter die Aktie von den Fundamentaldaten abweicht, desto wahrscheinlicher die Rückkehr und desto geringer das Risiko der Anlage.
- Die Quelle der Buffett-Kommentare ist L. A. Cunningham, Herausgeber, The Essays of Warren Buffett: Lessons for Corporate America, Cardozo Law Review, 1997.
- Quants haben nach Cliff Asness große Vorteile gegenüber diskretionären Ansätzen bei Produktdesign und Risikokontrolle, darunter Marktneutralität und die Trennung von Alpha und Beta.
- Risikoprämien sind die Vergütung für Risiken jenseits des Markt-Beta-Risikos.
- Im Papier Buffett’s Alpha von Frazzini, Kabiller und Pedersen 2012 ist der Beta-Faktor Betting against Beta: niedrig riskante Assets kaufen und riskantere Assets mit höherem Beta shorten.
- Die t-Statistiken der übrigen getesteten Faktoren lieferten kein substanzielles Alpha; Low-Beta-Aktien und Qualitätsaktien waren die zwei Einzelfaktoren hinter Buffetts Erfolg.
- Getestet und ohne substanzielles Alpha blieben unter anderem Small minus Big, Long hohe Buch-zu-Markt-Werte gegen Short niedrige Buch-zu-Markt-Werte und Long gestiegene gegen Short relativ gefallene Aktien.
- Im klassischen Risk Parity bekommen Aktien etwa 60 Prozent Gewicht, das entspricht grob 90 Prozent des Portfoliorisikos.
- Obwohl der Rest etwa 40 Prozent Festzins ist, stecken fast 90 Prozent des Risikos eines solchen Portfolios in Aktien.
- Das traditionelle Portfolio aus 60 Prozent S&P 500 und 40 Prozent Barclays U.S. Aggregate hat deshalb eine Überallokation des Risikos in Aktien und ist zudem statisch.
- Nach Partridge und Croce, 1958 bis 2011, korrelieren Aktienrenditen mit Rohstoffrenditen zu 0,13 und mit Treasury-Renditen zu 0,16, Rohstoff- mit Treasury-Renditen zu minus 0,11.

## Funktionsweise

- Das frühe CAPM regressierte die Überschussrendite eines Assets oder Portfolios linear auf die Überschussrendite des Marktindex; Beta misst die Sensitivität dieser Überschussrendite gegenüber Schwankungen der Markt-Überschussrendite.
- CAPM sagt, die erwartete Rendite eines Wertpapiers sei proportional zu seinem über Beta gemessenen Risiko.
- Alpha ist der Achsenabschnitt nach Entfernen von Beta und steht für abnormale Gewinne über die Belohnung für Marktrisiko; ein jährliches Alpha von 1 Prozent heißt 1 Prozent risikoadjustierte Überschussrendite im Jahr.
- Zwei Wege zu positiver erwarteter Rendite sind, bekannte Risikofaktoren zu übernehmen, Beta, oder alle anderen zu überlisten, Alpha.
- Bei Streuung über Aktien verschiedener Branchen lässt sich die gewünschte erwartete Rendite und Volatilität über das durchschnittliche Beta ansteuern; CAPM diente auch der Kapitalkostenbestimmung und der risikoadjustierten Performancemessung über t-Statistiken.

## Voraussetzungen


## Anwendung im Trading

- Zeitvariable Korrelationen lassen sich verwenden, um das zeitvariable Beta des Marktmodells für eine Renditereihe zu schätzen.
- Für gute langfristige Performance wird geraten, niedrig-Beta-Aktien zu kaufen. Die Schildkröte schlägt den Hasen am Ende; verwiesen wird auf Clarke, de Silva und Thorley 2006.

## Regeln und Kriterien


## Risiken und Grenzen

- Wird das Alpha eines Managers mit Universum Russell 1000 auf das Beta des S&P 500 aufgepfropft, können sich zwei Large-Cap-Inlandindizes stark überlappen. Der Anleger ist potenziell gleichzeitig long und short derselben Aktie, und die Kosten des Short sind verschwendet.
- Auch ein japanisches Aktien-Alpha auf einem S&P-500-Beta scheitert, wenn das Gesamtportfolio bereits japanische Aktien und damit japanisches Beta enthält: wieder long und short dasselbe.
- Hedgefonds gelten oft als Alpha-Maschinen. Der sogenannte Angriff der Klone deutet darauf, dass sie großteils besseres Beta sind. Lässt sich die Performance wie von den Klon-Anbietern behauptet mit einem Sechs-Faktoren-Modell nachbilden, bleibt wenig Alpha.
- In einer Welt ohne CAPM gibt es keine beta-adjustierte Rendite. Als übliches Maß der Risikoadjustierung misst sie nichts und kann das Bild der Performance erheblich verzerren.
- Empirisch waren die Renditen von High-Beta-Portfolios zu niedrig und die von Low-Beta-Portfolios zu hoch; ein Großteil der Variation der erwarteten Rendite hing nicht am Beta des Portfolios.
- Finanzmarktrenditen verletzen die Standardannahme der linearen Regression, aus unabhängigen und identisch verteilten Verteilungen zu ziehen; CAPM ignorierte zu viele Risiken.
- High-Beta- und High-Volatility-Aktien lieferten nicht den Renditevorteil, den das Drei- oder Vier-Faktor-CAPM vorsah.
- Fama und French nannten CAPM 2004 empirically vacuous: ob die Probleme in der Theorie oder in der empirischen Umsetzung liegen, das Scheitern in Tests macht die meisten Anwendungen ungültig.

## Beispiele

- Geschätzt werden monatliche Überschussrenditen von 13 Aktien auf den S&P 500 von Januar 1990 bis Dezember 2003, also k = 13 und T = 168. Der risikolose Zins ist der 3-Monats-Treasury-Bill des Sekundärmarkts, die Renditen sind in Prozent.
- Die geschätzten Betas, dahinter die Residualstandardabweichung und das R², lauten: Alcoa 1,292, 7,694, 0,347; A.G. Edwards 1,514, 7,808, 0,415; Caterpillar 0,941, 7,725, 0,219; Ford 1,219, 8,241, 0,292; FedEx 0,805, 8,854, 0,135; General Motors 1,046, 8,130, 0,238; Hewlett-Packard 1,628, 9,469, 0,358.
- Weitere Betas derselben Schätzung: Kimberly-Clark 0,550, 6,070, 0,134; Mellon Financial 1,123, 6,120, 0,388; New York Times 0,771, 6,590, 0,205; Procter & Gamble 0,469, 6,459, 0,090; Chicago Tribune 0,718, 7,215, 0,157; Texas Instruments 1,796, 11,474, 0,316.
- Im Zwei-Faktor-Modell mit Überraschungen des CPI-Wachstums und der Beschäftigung sind alle 13 Überschussrenditen negativ mit der unerwarteten Änderung des CPI-Wachstums verbunden. Die R² bleiben niedrig.
- Im BARRA-Branchenmodell sind die Betas Indikatoren der drei Sektoren Finanzen, Hochtechnologie und Übrige. IBM hat den Betavektor (0, 1, 0)′, Alcoa (0, 0, 1)′. Bei Fama und French werden die Betas nach beobachteten Faktorrealisationen mit einer Zeitreihenregression geschätzt.
- Für General Motors von Januar 1990 bis Dezember 2003 gegen die einfachen Überschussrenditen des S&P 500 beträgt das OLS-Beta 1,0457 bei Standardfehler 0,1453, t-Wert 7,1962 und p-Wert 0,0000.
- Das angepasste Modell ist rt = 0,20 + 1,0457 rM,t + et mit σ̂e = 8,13; der Residualstandardfehler ist 8,13 bei 166 Freiheitsgraden.
- R² beträgt 0,2378 und das adjustierte R² 0,2332.
- Der Achsenabschnitt beträgt 0,1982 bei Standardfehler 0,6302, t-Wert 0,3145 und p-Wert 0,7535.
- Dieselbe Schätzung als Zustandsraummodell in SsfPack liefert die Zustände 0,1982025 und 1,045702 mit Standardabweichungen 0,6302091 und 0,1453139 sowie σ̂e = 8,130114, in voller Übereinstimmung mit OLS.
- Im zeitvariablen CAPM betragen die Schätzungen von ση und σε 4,91 × 10 hoch −5 und 1,22 × 10 hoch −2, nahe null, sodass αt und βt der GM-Renditen im Wesentlichen konstant sind.
- Die drei Innovations-Standardabweichungen des zeitvariablen CAPM sind 4,907845 × 10 hoch −5, 1,219885 × 10 hoch −2 und 8,125213.
- Abbildung 11.5 zeigt für das geglättete βt eine enge Spanne etwa von 1,02 bis 1,06 und bestätigt damit das feste Marktmodell; die geglätteten erwarteten Renditen sind rt|T mit T = 168.
- Das gleich gewichtete Long/Short-Portfolio auf das Graham-und-Dodd-Kurs-Gewinn-Verhältnis mit zehnjährigem Gewinndurchschnitt hat 1980 bis 2005 ein Beta von 0,1 gegen den Markt und von 0,1 gegen den Value-Index, bei einem Alpha von jeweils 24,3 und t-Statistiken von 4,9 und 4,7.
- Dass das Beta nahe null liegt, wird aus der gleich langen und gleich großen Long/Short-Konstruktion erwartet.
- Das Long-only-Portfolio derselben Zehnjahres-Kennzahl hat ein Beta von 1,0 gegen den Markt und von 1,1 gegen den MSCI World Value Index, bei einem Alpha von 12,6 beziehungsweise 10,8 und t-Statistiken von 2,9 und 2,5.
- Im US-Top-Dezil 1993 bis 2005 betragen die Betas 0,6 für Earnings Yield plus Kapitalrendite, 0,3 für EBIT/EV, 0,4 für die Kapitalrendite, 0,7 für Trailing-Earnings-Yield plus Rendite auf die Aktiva, 0,8 für die Trailing-Earnings-Yield und 1,2 für die Rendite auf die Aktiva, beim Markt 1,0.
- In Europa ohne Großbritannien lauten die Top-Dezil-Betas 0,9, 0,8, 0,7, 0,8, 1,1 und 1,1 für Earnings Yield plus Kapitalrendite, EBIT/EV, Kapitalrendite, Trailing-Earnings-Yield plus Rendite auf die Aktiva, Trailing-Earnings-Yield und Rendite auf die Aktiva, beim Markt 1,0.
- In Großbritannien lauten dieselben Top-Dezil-Betas 0,8, 0,5, 0,6, 0,8, 0,8 und 1,2, beim Markt 1,0.
- In Japan lauten sie 0,6, 0,6, 0,3, 0,4, 0,6 und 0,7, beim Markt 1,0.
- Bei Bali, Demirtas und Hovakimian hat Beta das falsche Vorzeichen: das Portfolio der Value-Rückkäufe hat das niedrigste Beta und die höchste Rendite, das Portfolio der Growth-Emittenten das höchste Beta und die niedrigste Rendite.
- Im Länderkorb der Dividendenrendite 1975 bis 2003 beträgt das Long-only-Alpha 1,38 bei einer t-Statistik von 5,6 und das Beta 0,11 bei t 1,9; das Long-Short-Alpha beträgt 0,69 bei t 4,0 und das Beta minus 0,1 bei t minus 1,7.
- Im Länderkorb des Kurs-Buchwerts beträgt das Long-only-Alpha 1,35 bei t 5,5 und das Beta 0,10 bei t 1,7; das Long-Short-Alpha beträgt 0,64 bei t 3,4 und das Beta minus 0,1 bei t minus 1,9.
- Die Long-Short-Betas dieser Value-Länderstrategien liegen bei minus 0,1.
- Innerhalb von Sektoren gebaute Faktorportfolios erzeugten weniger attraktives Alpha als die marktweite Umsetzung, weil aus Liquiditätsgründen Tritiles statt Dezile oder Quintile nötig waren und der Faktorabstand schrumpfte.
- Nach State Street zogen Smart-Beta-ETFs 2013 46 Milliarden Dollar an und in den drei Jahren davor über 80 Milliarden Dollar.
- Bloomberg meldete per Februar 2014 156 Milliarden Dollar in Smart-Beta-Produkten.
- Smart Beta war 2013 das am schnellsten wachsende ETF-Segment und wuchs um 43 Prozent, gemessen am gemeinsamen Vermögen der sechs größten Anbieter.
- Vier von zehn US-Aktien-ETFs, ohne aktiv verwaltete, gehebelte und inverse Fonds, sind Smart-Beta-Fonds.
- Institutionelle Anleger legten 2013 dreimal so viel Vermögen in Smart-Beta-Strategien an wie im Jahr davor.
- Eine Cogent-Studie vom Januar 2014 findet, dass ein Viertel der institutionellen Anleger Smart-Beta-ETFs nutzt und fast die Hälfte der übrigen voraussichtlich innerhalb von drei Jahren einsteigen will.
- Die durchschnittliche Marktkapitalisierung des S&P 500 liegt bei etwa 58 Milliarden Dollar, die des S&P 500 Equal Weight nur bei rund 16 Milliarden Dollar.
- Wegen der gleichen Dollar-Gewichtung steckt ein viel größerer Teil des Equal-Weight-Portfolios in den zahlreicheren kleineren Titeln.
- Der Guggenheim S&P 500 Equal Weight (RSP) bleibt seit 1999 hinter dem iShares Russell 2000 (IWM) zurück, möglicherweise wegen 0,40 Prozent Kosten und 37 Prozent Umschlag gegen 0,20 Prozent und 19 Prozent bei IWM.
- Im Rendite-Risiko-Bild 1990 bis 2012 liegt der S&P 500 Equal Weight zwischen Mid Cap und Small Cap und bietet eine Belohnung, die zu seinem Risiko passt.
- Hsu, Kaleshik und Li (2012) replizieren mit Daten von 1967 bis 2000 jährliche Umschlagraten von 6,7 Prozent für den S&P 500, 14 Prozent für Fundamentalindexierung, 22,9 Prozent für Equal Weight und 49,2 Prozent für Minimum Variance.
- Der S&P 500 Low Volatility Index hält die 100 Aktien des S&P 500 mit der niedrigsten Volatilität der vorangegangenen 12 Monate und beschränkt die Sektorgesichte nicht.

## Unterschiedliche Quellenpositionen

- Nach den Anhängern effizienter Märkte fasst ein einziges Maß das Risiko einer Aktie zusammen, ihr Beta gegen den Markt.
- Die Betas bei Bali, Demirtas und Hovakimian laufen dieser Risikothese entgegen: die Growth-Emittenten haben das höchste Beta und die niedrigste Rendite, die Value-Rückkäufe das niedrigste Beta und die höchste Rendite.
- Die klassische Finanztheorie setzt Risiko mit relativer Preisvolatilität, also Beta, gleich. Montier hält das für empirisch zweifelhaft und für ungeeignet, weil es nicht trifft, wie Menschen Risiko sehen; Beta funktioniert in dieser Darstellung nicht.
- Kein Long-only-Fondsmanager, den Montier kennt, sorgt sich um Aufwärtsrisiko; es wird der Rendite zugeschlagen und gefeiert. Sorge gilt dem Abwärtsrisiko, dem dauerhaften Kapitalverlust im Sinne Ben Grahams.
- Graham misst echtes Anlagerisiko nicht am prozentualen Kursrückgang einer Aktie relativ zum Gesamtmarkt in einer Periode, sondern an der Gefahr, Qualität und Ertragskraft durch wirtschaftliche Änderungen oder eine Verschlechterung des Managements zu verlieren.
- Frank Martins Dreifaltigkeit aus Geschäftsrisiko, Finanzrisiko und Bewertungsrisiko ist für Montier ein besserer Leitfaden als die relative Preisvolatilität der klassischen Finanztheorie.
- Mankiw führt an, Vanguards S&P-500-Fonds habe über zehn Jahre 74 Prozent der vergleichbaren Fonds vor Steuern und 86 Prozent nach Steuern geschlagen, der steuermanagte Capital-Appreciation-Fonds 90 Prozent nach Steuern, und schließt, die Effizienzmarkthypothese sei nicht streng wahr, aber wahr genug, dass die meisten Anleger besser daran täten, sie zu glauben. Montier nennt das die Verwechslung von fehlender Evidenz mit der Evidenz des Fehlens nach Taleb (2005): Underperformance kann aus institutionellen Zwängen oder Verhaltensverzerrungen stammen und beweist keine effizienten Märkte.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 457–476 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-032-p590-p609|S. 590–609]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-033-p609-p628|S. 609–628]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-034-p628-p647|S. 628–647]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 248–267 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 267–286 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-015-p267-p286|S. 267–286]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 305–324 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-017-p305-p324|S. 305–324]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 362–381 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-020-p362-p381|S. 362–381]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 381–400 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-021-p381-p400|S. 381–400]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 400–419 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-022-p400-p419|S. 400–419]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 419–438 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-023-p419-p438|S. 419–438]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 438–457 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-024-p438-p457|S. 438–457]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 609–628 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-033-p609-p628|S. 609–628]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 20–39 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-002-p020-p039|S. 20–39]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 58–77 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-004-p058-p077|S. 58–77]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 20–39 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-002-p020-p039|S. 20–39]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-007-p115-p134|S. 115–134]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 134–153 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-008-p134-p153|S. 134–153]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-010-p172-p191|S. 172–191]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 191–210 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-012-p210-p229|S. 210–229]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 761–780 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-041-p761-p780|S. 761–780]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 780–799 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-042-p780-p799|S. 780–799]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 875–894 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-047-p875-p894|S. 875–894]]

## Verwandte Themen

- Fama und French erweiterten 1992 das CAPM vom einen Marktfaktor um Value- und Size-Faktoren, weil künftige Renditen von Aktien mit niedrigem KGV, niedrigem Book-to-Market und kleiner Kapitalisierung höher erschienen, als ihre Betas vorhersagten.
- Carhart fügte 1997 einen vierten Faktor für querschnittliches Momentum hinzu.
