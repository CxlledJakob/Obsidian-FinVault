---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Strategien und Ausführung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Pairs Trading


## Kurzdefinition

- Pairs Trading ist die übliche Kointegration zweier Preisreihen: ein Asset long und das andere gleichzeitig short, mit passender Kapitalzuteilung.
- Der Begriff der Kointegration lässt sich leicht auf drei oder mehr Assets erweitern.
- Aktien-Pair-Trading ist die erste algorithmische Mean-Reversion-Strategie, die institutionelle Händler erfanden, nach dem Bericht von Gerry Bamberger bei Morgan Stanley (Patterson, 2010).
- Pairs Trading wird hier als marktneutrale Strategie behandelt, und zwar in der Form der statistischen Arbitrage, die Kointegration und Fehlerkorrektur nutzt. Weiterführend genannt werden Vidyamurthy (2004) und Pole (2007).

## Kernaussagen

- Ein Einheitsportfolio mit nur einer Long- und einer Short-Position in zwei Instrumenten heißt gewöhnlich Spread.
- Hinter einem Paar steht oft eine fundamentale Geschichte, und wenn die Kointegration aufhört, ist der Grund häufig noch verständlich.
- Früher war Pair-Trading profitabler, weil der Markt ineffizienter war und die Gewinne der mean-reverting Paare die Verluste der anderen deckten; für bekannte Strategien ist dieser Renditeverfall besonders scharf.
- Dass Aktienpaare in den effizienten US-Märkten wenig profitabel sind, sagt nicht, dass sie in anderen Ländern unprofitabel sind; für die USA ist das profitablere Ausweichmittel der Handel von ETF-Paaren.
- ETF-Paare fallen nach gefundener Kointegration out of sample seltener auseinander; gesucht werden ETFs mit gemeinsamen ökonomischen Faktoren, etwa Länder-ETFs wie EWA und EWC oder Sektor-ETFs wie RTH und XLP.
- Die Mechanik des ETF-Paarhandels ist dieselbe wie bei Aktien; die alte Uptick-Regel nahm ETFs aus, die neue alternative Uptick-Regel gilt für alle an US-Börsen gehandelten Wertpapiere, und die NBBO-Größen sind größer, an einem typischen Tag bei EWC etwa 5.000 Stück.
- Ein weiteres Paar ist ein Commodity-ETF gegen den ETF der Produzenten dieser Ware, etwa GLD gegen GDX, solange der Commodity-Fonds die Ware selbst hält und nicht Futures.
- Ein stationäres Währungsportfolio folgt derselben Idee wie Länder-ETF-Paare: Länder mit ähnlichen Fundamentaldaten, etwa AUD mit CAD wegen EWA und EWC, oder AUD mit ZAR wegen der Mineneinnahmen.
- Gegenüber den ETF-Paaren sind Währungen gewöhnlich liquider, besonders in den Bid-Ask-Größen, erlauben viel höheren Hebel, haben keine Short-Sale-Beschränkung und sind von Sonntag 17:00 Uhr ET bis Freitag 17:00 Uhr ET durchgehend handelbar.
- Beim Cross AUD.ZAR ist AUD die Basiswährung und ZAR die Quotierungswährung; die Merkregel ist B vor Q im Alphabet, also B.Q.
- Eine Quote von 9,58 bedeutet, dass 9,58 Rand einen australischen Dollar kaufen; der Kauf von 100.000 AUD.ZAR bedeutet den Kauf von 100.000 australischen Dollar und den Verkauf des Gegenstücks, 958.000 Rand zur genannten Quote.
- Futures-Intermarket-Spreads sind Paare von Futures verschiedener Basiswerte, und mean-reverting Exemplare sind schwer zu finden.
- Der nächstliegende Kandidat für Futures-Pair-Trading sind Intermarket-Spreads eng verwandter Märkte, im Energiekomplex WTI-Rohöl CL, Brent-Rohöl BZ, bleifreies Benzin RB und Heizöl HO, alle an der NYMEX.
- CL und BZ im Verhältnis 1:1 wirken als Kandidat naheliegend, weil beide Basiswerte Rohöle sind, ein ADF-Test zeigt den Spread aber weit von stationär entfernt.
- BZ hat CL anhaltend geschlagen; als wahrscheinliche Ursachen nennt der Text die steigende US-Ölproduktion nach Friedman 2012, den Pipeline-Engpass in Cushing nach Philips 2012 und das Iran-Embargo 2012, das Europa und damit BZ stärker traf als die USA.
- Eine typische Anwendung der Kointegrationsanalyse ist Pairs Trading.
- Sind die Aktien von Ford und GM als kointegrierte Zeitreihen bestimmt und ist Ford relativ zu GM zu hoch gelaufen, wird eine Short-Position in Ford gegen eine Long-Position in GM gestellt.
- Der Paartrade erzielt einen Gewinn, egal wie die Divergenz korrigiert wird: Ford fällt, GM steigt, oder eine Kombination aus beidem tritt ein.
- In dieser üblichen Anwendung sagt das Error-Correction-Modell das Verhalten des Spreads zwischen den kointegrierten Reihen vorher.
- Fosback wich davon ab und nutzte das aus dem Error-Correction-Modell abgeleitete Maß als Indikator für eine dritte Variable, den S&P 500, statt für den Spread selbst.
- Fundamentale Überlegungen können erklären, warum ein zuvor sehr profitables ETF-Paar vorübergehend aus der Kointegration gerät, und dieselben Überlegungen können eine verbesserte Fassung der Strategie liefern.
- CADF prüft nur ein Paar, Johansen beliebig viele Reihen. ETFs sind ein ergiebiges Feld für solche Paare.
- EWA und EWC werden geprüft, weil Kanada und Australien rohstoffbasierte Volkswirtschaften sind. Mit EWC als abhängiger und EWA als unabhängiger Variable verwirft CADF die Null auf 95 Prozent, t-Statistik etwa minus 3,64 gegen minus 3,359. Das Residuum sieht stationär aus, das Streudiagramm liegt auf einer Geraden.
- Die CADF-Hedge-Ratio hängt davon ab, welche Reihe die unabhängige ist, und ist nicht der Kehrwert der Gegenrichtung. Oft ist nur eine Richtung stationär. Bei EWA und EWC findet Johansen zwei unabhängige Beziehungen und ist dabei reihenfolgeunabhängig.
- IGE, ein ETF aus Rohstoffaktien, ergibt mit EWA und EWC nach dem Text drei kointegrierende Beziehungen auf 95 Prozent. Der stärkste Eigenvektor hat die Halbwertszeit 23 Tage.
- GDX kointegriert mit GLD, weil der Wert der Goldbergbauunternehmen stark vom Goldwert abhängt. Anfang 2008 lief das Paar auseinander, weil hohe Energiepreise die Goldförderung ungewöhnlich teuer machten; der Grund blieb verständlich.
- EWA kointegriert mit EWC, weil die kanadische und die australische Wirtschaft von Rohstoffen dominiert werden.
- Diese fundamentale Geschichte unterscheidet Paare von vielen Momentum-Strategien, die nur darauf setzen, dass andere Anleger langsamer auf Nachrichten reagieren. Holen diese auf, kann die Strategie ohne Erklärung aufhören.
- Der Preis eines Einheitsportfolios ist sein Marktwert. Mit nur einer Long- und einer Short-Position heißt es Spread; die mathematische Form steht in Kapitel 3.
- Der Portfoliopreis ist die gewichtete Summe der Bestandteilspreise, und die Gewichte sind die Stückzahlen. Für zwei Aktien ist der übliche Spread y1 minus h y2, mit positivem h.
- Logpreisspreads sind gerechtfertigt, wenn die Logpreise kointegrieren, verlangen aber ständiges Rebalancing, weil die Gewichte dann Kapitalgewichte sind. Preisspreads sind einfacher. Beide sind vertretbar, wenn Preis und Logpreis kointegrieren.
- Die Ratio y1/y2 ist nur stationär, wenn die Hedge Ratios gleichen Betrag haben. Für nicht wirklich kointegrierte Paare kann sie eine dynamische Hedge Ratio ersetzen. Bei GLD und USO ist der adaptive Preisspread dennoch klar besser: etwa 10,9 Prozent APR und Sharpe Ratio 0,59 gegen eine negative APR der Ratio. Der Logpreisspread liegt bei 9 Prozent und 0,5, vor Rebalancing-Kosten.
- GLD und USO sind nicht kointegriert. Manche Händler erwarten trotzdem, dass Öl über die Inflation Gold mitzieht.
- EUR.GBP ist die Ratio EUR.USD/GBP.USD. Für MXN.NOK kann die Ratio USD.NOK/USD.MXN wirksamer sein als der Spread, obwohl die beiden Dollarpaare gehandelt werden und der P&L dann in zwei Währungen anfällt.
- EWA gegen EWC mit Kalman-Filter erreicht eine Sharpe Ratio von 2,4 und eine APR von 26,2 Prozent.
- Mean-revertierende Paare von Futures verschiedener Basiswerte sind schwer zu finden.
- Der naheliegende Kandidat ist der Energiekomplex CL, Brent BZ, Benzin RB und Heizöl HO, alle an der NYMEX.
- Der fertige Crack Spread long drei CL, short zwei RB und short ein HO ist vom 20. Mai 2002 bis zum 4. Mai 2012 im ADF-Test nicht mean-reverting.
- CL gegen BZ im Verhältnis 1:1 ist trotz ähnlicher Basiswerte weit von stationär entfernt.
- Ein Paar, das sich stationär machen lässt, ist long 0,3906 Front-Kontrakte VX und long ein Front-Kontrakt ES.
- Rohstoffwährungen als Gruppe bieten viele Gelegenheiten zur Kointegration.
- Bei zwei Währungs-Cross-Rates hängen die Renditeformeln davon ab, ob die Kurse dieselbe Notierungswährung, dieselbe Basiswährung oder keine von beiden haben.
- Das ETF-Paar GLD gegen GDX hörte 2008 auf zu kointegrieren.
- Die Hypothese dazu war der hohe Rohölpreis; nachdem der Ölpreis als Eingabevariable ergänzt wurde, funktionierte das Kointegrationsmodell wieder.
- Ist das gemeinsame Merkmal das durch ein Value-at-Risk-Profil bestimmte Risiko, hebt der Händler seine Exposition im Wesentlichen auf. Trifft das Risiko die Long-Position, schützt eine kompensierende Rendite der Short-Position.
- Firmen derselben Risikoklasse: long jene mit hoher impliziter erwarteter Rendite oder überlegenem Growth-Return-Profil, short jene mit niedriger erwarteter Rendite oder unterlegenem Profil.
- Sind die Risiken tatsächlich gleich, haben Long und Short dieselbe geforderte Rendite. Investiert wird auf Basis der relativ beurteilten Fehlbewertung, und das gemeinsame Risiko wird gehedgt.
- Der Anleger muss die geforderte Rendite nicht messen. Das Messproblem wird umgangen.
- Firmen werden anhand ähnlicher Value-at-Risk-Profile Risikoklassen zugeordnet. Innerhalb der Klasse werden Growth-Return-Profile verglichen, darunter die Rendite ohne Wachstum und die Renditen auf der Ober- und Unterseite.
- Wie bei Aktien kann der Anleihefundamentalist relativ investieren oder Pairs Trading betreiben, indem er die relativen Anleihepreise von Firmen mit demselben eingeschätzten Ausfallrisiko vergleicht und fragt, ob sie aus dem Lot sind.
- Debt Arbitrage sucht Überrenditen durch Long- und Short-Engagements in Schuldtiteln.
- Technische Arbitrage erkennt relative Fehlbewertung zwischen Instrumenten, die nach einer Preisformel effizient zueinander stehen sollten. Die Differenzen sind gewöhnlich kurzlebig und das Feld von Daytradern.
- Fundamentale Arbitrage prüft, ob der Anleihepreis durch die Fundamentaldaten gerechtfertigt ist.
- Die im Marktpreis implizite erwartete Rendite einer Anleihe ist die Rendite bis zur Fälligkeit, der interne Zinsfuß, der die Cashflows auf den Marktpreis diskontiert. Der Fundamentalist fragt, ob diese Rendite das von ihm gesehene Kreditrisiko entschädigt.
- Debt Arbitrage sucht Überrenditen durch Long- und Short-Engagements in Schuldtiteln. Die technische Variante nutzt Preisformeln und ist wegen kurzlebiger Differenzen das Feld von Daytradern.
- Die fundamentale Variante fragt, ob die Rendite bis zur Fälligkeit das in der Kreditanalyse gesehene Ausfallrisiko entschädigt. Diese Rendite ist der interne Zinsfuß, der die Anleihe-Cashflows auf den Marktpreis diskontiert.
- Der gleichzeitige Kauf eines unterbewerteten Closed-End-Fonds und der Leerverkauf seines Portfolios ist kein risikoloses Paar, sobald in endlicher Zeit liquidiert werden muss: weitet sich der Abschlag seit Aufbau der Position, entsteht ein Verlust.
- Erhielten die Arbitrageure den vollen Leerverkaufserlös, wäre die Anfangsinvestition negativ und eine Liquidation unnötig. Zusätzlich begrenzen die schwierige exakte Replikation des Portfolios und die Zinsen auf geliehene Wertpapiere das Paar; Pontiff (1996) findet höhere solche Kosten bei stärker fehlbewerteten Fonds.
- Ein Spread besteht aus gegenläufigen Positionen in verschiedenen, aber verwandten Instrumenten. Er ist nur dann profitabel angelegt, wenn sich die Werte unterschiedlich schnell ändern. Ändern sie sich gleich schnell, ändert sich der Spreadwert nicht.
- Ein Intermarket-Spread kauft in einem Markt und verkauft in einem anderen, sobald der Preisspread eine erkennbare Beziehung verletzt.
- Viele Spreads sind Arbitragebeziehungen, Kauf und Verkauf desselben oder eng verwandter Instrumente in verschiedenen Märkten. Cash-and-Carry an Rohstoffmärkten ist dieses Muster.
- Für Pair-Trading-Strategien wie Beispiel 3.6 eignet sich der Spread Trader von REDIPlus, weil er Orders zu jeder Tageszeit aufgeben kann und nicht nur zum Schluss.
- Vor der Eröffnung holt MATLAB die Daten, rechnet den Pair-Trading-Algorithmus und schreibt Limitpreise für alle Paare. Diese Limits gelten für den Spread, nicht für die einzelnen Aktien.
- Lägen die Limits auf den Einzelaktien, genügten gewöhnliche Limit Orders, und der Spread Trader wäre überflüssig.
- Der Spread Trader enthält die zuvor festgelegten Paare. Die Limitpreise werden aus dem MATLAB-Output nachgezogen. Derselbe Schritt lässt sich automatisieren, indem MATLAB die Spread-Orders in eine Excel-Datei schreibt und diese hochgeladen wird.
- Ein weiterer Tastendruck startet die automatische Preisüberwachung und die Orderaufgabe über den Handelstag.
- Der Spread Trader von Interactive Brokers ist auf Futures-Kalenderspreads beschränkt. Aktienspreads werden einzeln über Generic Combo angelegt. Die fortlaufende Prüfung der Einstiegsbedingung gilt für Futures und Aktien.
- Long ein Wertpapier und short ein anderes aus derselben Branchengruppe in der richtigen Stückzahl macht den Spread manchmal stationär. Die Reihen heißen dann kointegriert, weil eine Linearkombination I(0) ist.
- Gekauft wird das Paarportfolio bei niedrigem Spread und verkauft oder leerverkauft bei hohem Spread.
- Dieselbe Branche genügt nicht. KO und PEP bestehen den Kointegrationstest mit unter 90 Prozent Wahrscheinlichkeit nicht.
- Korrelation der Tagesrenditen ersetzt die Kointegration nicht. KO und PEP haben eine signifikante Tagesrendite-Korrelation von 0,4849 bei P-Wert 0 und kointegrieren trotzdem nicht.
- Bleibt die Stationarität des Paares bestehen, ist die Mean-Reversion-Strategie garantiert profitabel. Viele kurzfristige Umkehrungen gibt es auch ohne stationäre Reihe.
- Neben Aktienpaaren sind der CAD/AUD-Cross, Futures-Kalenderspreads und Anleihen desselben Emittenten mit verschiedenen Laufzeiten kointegrierende Paare.

## Funktionsweise

- Die Hedge Ratio kommt aus einer linearen Regression; das Residuum abhängige Reihe minus Hedge Ratio mal unabhängige Reihe wird dann auf Stationarität geprüft.
- Weil der CADF-Test reihenfolgeabhängig ist und die Hedge Ratio beim Tausch der Variablen nicht der Kehrwert ist, wird jede Reihe einmal als unabhängige Variable probiert und die Ordnung mit der negativsten t-Statistik genommen.
- Der Johansen-Test liefert alle unabhängigen Hedge Ratios in einem Lauf und ist von der Reihenfolge unabhängig.
- Für zwei Aktien ist der Spread y1 minus h mal y2, mit positivem h, wenn eine Seite long und die andere short ist; h kommt aus der Regression oder aus dem Johansen-Eigenvektor.
- Kointegrieren die Logpreise, sind die Gewichte Kapitalgewichte, und das Paar enthält implizit Kasse.
- Das Verhältnis der beiden Preise ist nur stationär, wenn die Hedge Ratios betragsgleich sind.
- Für nicht wirklich kointegrierte Paare wird die Hedge Ratio dynamisch neu geschätzt, oder das Verhältnis ersetzt sie als Signal.
- Beim Verhältnis wird verlangt, dass Long- und Short-Seite dasselbe Dollarkapital haben.
- Wenige Broker bieten AUD.ZAR als Cross; üblich ist, X Einheiten B.ZAR zu kaufen und X Einheiten B.AUD zu verkaufen, mit einer liquiden Basis wie USD oder EUR, und das synthetische Paar als USD.ZAR geteilt durch USD.AUD zu schreiben, weil die Quote von AUD.ZAR genau diesem Verhältnis entspricht.
- Der realisierte Live-Gewinn eines synthetischen Paars lautet auf beide Währungen, ZAR und AUD; der Backtest unterstellt die Heimatwährung, für US-Anleger USD, die weder Basis noch Quote sein muss.
- Damit der reale Gewinn zum Backtest passt, werden Basis und Quote regelmäßig in die Heimatwährung getauscht; nach X Einheiten AUD und Y Einheiten ZAR werden im Text X Einheiten ZAR.USD und Y Einheiten ZAR.AUD gekauft, sonst kann ein großer angesammelter Saldo deutlich abweichen.
- Selbst wenn AUD.CAD fertig handelbar ist, kann es vorteilhaft sein, die Währungen ungleich zu gewichten und AUD.USD gegen USD.CAD getrennt zu handeln.
- Der Johansen-Test läuft auf AUD.USD und CAD.USD, damit der Eigenvektor Kapitalgewichte sind; live wird Kauf 1 CAD.USD zu Verkauf 1/y USD.CAD, mit y als aktueller USD.CAD-Quote.
- Die Rendite einer Einheit Bi.USD ist die Änderung der Quote geteilt durch die alte Quote, weil eine Einheit Bi.USD genau yi,U Dollar wert ist; eine Einheit USD.Qi ist genau einen Dollar wert.
- Für zwei völlig verschiedene Crosses B1.Q1 gegen B2.Q2 ist die Rendite jedes Cross die Differenz der Log-Quotes, und dieselben Formeln gelten, wenn statt USD eine andere Heimatwährung wie EUR verwendet wird.
- Gelegentlich gibt es profitable Gelegenheiten, zwei völlig verschiedene Crosses gegeneinander zu handeln.
- Der Crack Spread ist long drei CL, short zwei RB und short ein HO, weil drei Barrel CL ungefähr zwei Barrel Benzin und ein Barrel Heizöl ergeben, was nicht für jede Raffinerie gilt.
- Ein Portfolio long 0,3906 VX und long ein ES soll stationär sein; die Hedge Ratio stammt aus ES mal 50 gleich minus 0,3906 mal VX mal 1.000 plus 77.150 Dollar.
- Als die Strategie den Backtest unterschritt, wurde ein fundamentaler Grund gesucht und quantitativ geprüft, statt blind weitere Regeln und Indikatoren zu ergänzen.
- Beim Kreuzkurs AUD.ZAR ist AUD die Basiswährung und ZAR die Kurswährung. Ein Kurs von 9,58 bedeutet, dass 9,58 Rand einen Australischen Dollar kaufen. Der Kauf von 100.000 AUD.ZAR kauft 100.000 AUD und verkauft zum Beispielkurs 958.000 ZAR.
- Kaum ein Broker stellt AUD.ZAR. Synthetisch kauft man X Einheiten einer liquiden Basis gegen ZAR und verkauft X Einheiten derselben Basis gegen AUD, etwa mit USD oder EUR. Der Kreuzkurs ist exakt das Verhältnis dieser beiden Quotes.
- Der live realisierte Gewinn fällt in beiden Währungen an. Ohne regelmäßigen Umtausch in die Heimatwährung weicht ein großer aufgelaufener Bestand spürbar vom Backtest ab, der in dieser Heimatwährung rechnet.
- Manchmal ist es besser, die Währungen ungleich zu gewichten und AUD.USD gegen CAD.USD getrennt zu handeln statt den fertigen AUD.CAD. Die Johansen-Hedge-Ratio ist dann nicht eins.
- Damit der Eigenvektor Kapitalgewichte sind, brauchen beide Reihen dieselbe Kurswährung. Eine Einheit einer Währung gegen USD ist so viele Dollar wert wie der Kurs, ihre Rendite ist die einfache Kursänderung geteilt durch den Kurs.
- Eine Einheit USD gegen eine Kurswährung ist exakt einen Dollar wert. Für einen echten Kreuzkurs ist die verwendete Rendite die Differenz der Log-Kurse. Dieselben Formeln gelten, wenn die Heimatwährung EUR statt USD ist.
- Zwei völlig verschiedene Kreuzkurse lassen sich gegeneinander handeln. Die Tagesrendite in der Heimatwährung folgt derselben Portfoliogleichung, mit der Log-Rendite jedes Kreuzkurses.
- Der Leitgedanke ist, unterbewertete Aktien zu kaufen und überbewertete zu verkaufen. Weil der wahre Preis schwer zu bestimmen ist, setzt Pairs Trading auf relative Preise: Nach der Arbitrage-Pricing-Theorie müssen zwei Aktien mit ähnlichen Eigenschaften ungefähr denselben Preis haben. Weichen die beobachteten Preise ab, ist voraussichtlich eine Aktie zu teuer und die andere zu billig; verkauft wird die teurere, gekauft die billigere, in der Erwartung, dass die Fehlbewertung sich korrigiert. Entscheidend ist die Gleichheit der beobachteten Preise, nicht ihr Niveau.
- Die geeignet skalierte Lücke zwischen den beiden beobachteten Preisen heißt Spread. Je größer der Spread, desto größer die Fehlbewertung und das Gewinnpotenzial.
- Mit pit = ln(Pit) wird angenommen, dass der Logpreis einem Random Walk pit = pi,t−1 + rit mit unkorrelierten Renditeinnovationen folgt. Ähnliche Risikofaktoren erzeugen nach der Arbitrage-Pricing-Theorie ähnliche Renditen, eine gemeinsame Komponente und Kointegration: wt = p1t − γ p2t ist Unit-Root-stationär und mean-reverting und heißt Spread der beiden Logpreise.
- Die Fehlerkorrektur setzt die Logrenditen gleich α mal (wt−1 − μw) plus Innovation. wt−1 − μw ist die Abweichung vom langfristigen Gleichgewicht. α1 und α2 sollen entgegengesetzte Vorzeichen haben. γ, μw, α1 und α2 werden per Maximum Likelihood oder kleinste Quadrate geschätzt.
- Ein Portfolio long eine Aktie 1 und short γ Aktien 2 hat über das Intervall i die Rendite rp,t+i = wt+i − wt. Diese Rendite hängt nicht vom Mittelwert von wt ab.
- Ein einfacher Weg zu prüfen, ob zwei Aktien für Pairs Trading taugen, ist die Kointegration ihrer Logpreise über die Regression p1t = β0 + β1 p2t + wt und die anschließende Stationaritätsprüfung der Residuen.
- Paare sollen ähnliche Risikofaktoren haben. Die Auswahl soll sich von der Finanzierungstheorie leiten lassen.
- Er schloss Gewinne, indem er eine Aktie verkaufte und gleichzeitig eine andere kaufte oder Aktien gegen die Wandelanleihen desselben Emittenten handelte.

## Voraussetzungen

- Ein Anbieter von Intraday-Historien für Kalenderspreads, Quotes und Trades, ist cqgdatafactory.com.

## Anwendung im Trading


## Regeln und Kriterien

- Beim Intermarket-Pair-Trading von Futures müssen die Schlusskurse beider Märkte zur selben Zeit entstehen.
- Settlement-Preise zweier Futures mit demselben Underlying und damit derselben Schlusszeit sind gleichzeitig. Letzte Handelspreise können zu sehr verschiedenen Zeiten entstehen und den Spread falsch machen.
- Für einen Intraday-Spread braucht es historische Bid- und Ask-Preise beider Kontrakte oder die Intraday-Daten des Spreads selbst, wenn er an der Börse nativ ist. Ein Anbieter historischer Intraday-Kalender-Spreads mit Quote- und Trade-Preisen ist cqgdatafactory.com.
- Kontrakte an verschiedenen Börsen haben oft verschiedene Schlusszeiten. Einen Intermarket-Spread aus ihren Schlusskursen zu bilden ist falsch, ebenso ein Spread aus dem Schluss eines Futures und eines ETF.
- Die Abhilfe sind Intraday-Bid-Ask-Daten, damit die Gleichzeitigkeit gesichert ist. Die andere Möglichkeit ist, einen ETF zu handeln, der den Future hält. Statt des Gold-Futures GC, dessen Settlement um 13:30 Uhr ET gesetzt wird, gegen den Minen-ETF GDX wird der Gold-Trust GLD gegen GDX gehandelt. Beide laufen an Arca, und ihre Schlusskurse werden um dieselbe Zeit, 16:00 Uhr ET, gesetzt.
- Entstehen die Signale aus der Preisdifferenz zweier Kontrakte, ist die Preisrückanpassung nötig, sonst kann die Differenz falsch sein und ein Fehlsignal erzeugen. Entstehen sie aus dem Preisverhältnis, ist die Renditerückanpassung nötig.
- Bei Kalenderspreads, gleiches Underlying und verschiedene Fälligkeit, wiegt das schwerer. Der Spread ist klein gegen den Preis eines Beins, daher ist ein Fehler durch den Rollover ein erheblicher Prozentsatz des Spreads und löst sehr wahrscheinlich ein Fehlsignal aus, im Backtest und live.
- EUR.GBP wird als Verhältnis gehandelt, weil es EUR.USD geteilt durch GBP.USD ist.
- Für ein Kreuz ohne fertigen Cross-Kurs wie MXN.NOK kann das Verhältnis USD.NOK zu USD.MXN wirksamer sein als der Spread, weil MXN.NOK nicht wirklich stationär ist.
- Der Handel der beiden USD-Paare erzeugt Gewinn und Verlust in NOK und in MXN, der direkte Handel von MXN.NOK nur in NOK.
- Bei Währungspaaren ist oft das Ratio statt des Spreads ein guter Indikator.
- Intermarket-Spreads dürfen nur mit synchronen Preisen getestet werden.
- Ein Schlusskurs-Backtest von BZ gegen CL vor dem 5. September 2001 wäre falsch, weil BZ bis dahin in London an der Intercontinental Petroleum Exchange und CL an der NYMEX mit anderer Schlusszeit gehandelt wurde.
- Futures-Preise sind oft mit einem Faktor von Punkten in US-Dollar umzurechnen, bei VX mal 1.000 und bei ES mal 50.
- Der Crack Spread muss auf preisadjustierten und nicht auf renditeadjustierten fortlaufenden Kontrakten getestet werden, sonst springt der Preisspread an den Rolls.
- Beim Backtest eines Intermarket-Pair-Trades in Futures müssen die Schlusskurse beider Märkte gleichzeitig entstehen.
- Settlement-Preise garantieren bei gleichem Underlying gleichzeitige Preise für den Futures-Spread; letzte Trades können zeitlich auseinanderliegen, einen unrealistisch großen Spread und im Backtest überhöhte Gewinne erzeugen, wenn der Spread später auf den kleineren richtigen Wert zurückkehrt.
- Ein Intraday-Spread illiquider Futures darf nicht aus den Last-Preisen der Beine eines Bars gebildet werden; nötig sind Bid und Ask beider Kontrakte oder die börsen-native Spreadsreihe, sonst ist die Rendite aufgebläht.
- Kontrakte an verschiedenen Börsen und ein Future gegen einen ETF haben oft verschiedene Schlusszeiten, deshalb ist der Spread aus den Schlusskursen falsch; statt GC mit Settlement um 13:30 Uhr ET gegen GDX lassen sich GLD und GDX handeln, beide mit Schluss um 16:00 Uhr ET auf Arca.
- Signale aus der Preisdifferenz zweier Kontrakte verlangen die Preis-Rückanpassung der fortlaufenden Reihe, Signale aus dem Preisverhältnis die Rendite-Rückanpassung.
- Bei Kalenderspreads ist die Rückanpassung besonders wichtig, weil der Spread klein gegen ein Bein ist und ein Rollover-Fehler leicht ein falsches Signal auslöst, im Backtest und live.
- Für Währungspaare ist das Verhältnis oft ein besserer Indikator als der Spread.
- Wer ein Paar Basis gegen Kurs über Nacht hält, also bis oder über 17:00 Uhr ET, erhält oder zahlt die Zinsdifferenz aus Basiszins minus Kurswährungszins. Ist der Zins der Kurswährung höher, ist das ein Sollzins.
- Wegen der Abwicklung an T+2 wird dieser Rollover mit eins plus der Zahl geschlossener Tage multipliziert, wenn T+3 für eine der Währungen Wochenende oder Feiertag ist. Haltung über Mittwoch 17:00 Uhr ET verdreifacht den Tagessatz.
- Bei USD.CAD und USD.MXN gilt T+1. Die Verdreifachung trifft dann die Haltung über Donnerstag 17:00 Uhr ET.
- In der Überschussrendite wird der Rollover als log(1 + Basiszins) minus log(1 + Kurswährungszins) zur Log-Preisänderung addiert. Die einfachen Formeln ohne diesen Term sind bei kurzen Strategien meist eine kleine Auslassung.
- Gehandelt werden die Schwankungen des Spreads um μw. Die nötige Abweichung hängt von Handelskosten, Grenzzinssätzen und den Bid-Ask-Spreads ab. Ist η die Kostengröße und die Zielabweichung so groß, dass ihr Doppeltes η übersteigt, wird bei Spread gleich Mittel minus Zielabweichung eine Aktie 1 gekauft und γ Aktien 2 geshortet und bei Spread gleich Mittel plus Zielabweichung aufgelöst.
- Der Einstieg ist identifizierbar, solange die Zielabweichung gegenüber der Standardabweichung von wt nicht zu groß ist. Der Ausstieg tritt wegen der Mean Reversion ein. Der Portfoliologreturn ist dann das Doppelte der Zielabweichung, der Nettogewinn dieses Doppelte minus η.
- Eine Alternative löst auf, sobald der Spread auf μw zurück ist, sofern die Zielabweichung größer als η ist. Der Nettogewinn ist die Zielabweichung minus η, bei mehr Transaktionen, höheren Kosten und kürzerer Haltedauer. Ist die Zielabweichung negativ, wird Aktie 1 geshortet und γ Aktien 2 gekauft; der Nettogewinn ist minus das Doppelte der Zielabweichung minus η. η ist die Handelsschwelle.
- Oft senkt die Optimierung der Schwellen auf dem Training die Performance auf dem Test. Dann wird ein Satz gewählt, der auf beiden Mengen gut abschneidet, nicht unbedingt der beste auf dem Training.
- Die P&L eines Tages ist die Summe aus der Position des Vortags mal der Tagesrendite der beiden Beine.

## Risiken und Grenzen

- Ein Spread aus zeitlich versetzten letzten Preisen erzeugt im Backtest Fehltrades wegen eines unrealistisch großen Spreads. Diese Trades wirken unrealistisch profitabel, wenn der Spread später auf den korrekten kleineren Wert zurückgeht, etwa sobald nahezu gleichzeitige Geschäfte stattfinden.
- Viele Futures sind wenig liquide. Die letzten Preise der Kontrakte A und B im selben Bar können Geschäfte meinen, die zeitlich weit auseinanderliegen. Ein Spread aus solchen asynchronen letzten Preisen war zu diesen Preisen nicht kauf- oder verkaufbar. Backtests, die den letzten Preis jedes Beins statt den letzten Preis des Spreads selbst verwenden, blähen die Renditen auf.
- Anders als bei diesem fundamental begründeten Auseinanderfallen kann eine Momentum-Strategie eines Tages ohne Erklärung aufhören, sobald die langsameren Anleger aufgeholt haben.
- Ob ein Verhältnis grundsätzlich besser ist als ein Spread mit adaptiver Hedge Ratio, beantwortet der Text nicht allgemein; im GLD-USO-Beispiel ist der adaptive Preis-Spread deutlich besser.
- Der Unterschied zwischen Spotöl und den Öl-Futures, aus denen USO besteht, wird hier übergangen und in Kapitel 5 wieder aufgenommen.
- Fehlerhafte Live-Bid-Ask-Quotes sind beim Handel von Paaren und anderen Arbitragestrategien besonders gefährlich, weil die Signale oft von Quote-Differenzen abhängen und diese Differenz meist viel kleiner ist als die Quotes selbst.
- Jeder Quote-Fehler erzeugt dadurch einen viel größeren prozentualen Fehler im Spread.
- Steigt der angezeigte Ask von Y von 105 auf 106 Dollar bei einem wahren Bid von X bei 100 Dollar, wächst der Spread von 5 auf 6 Dollar, also um 20 Prozent, und kann eine fehlerhafte Order zum Kauf von X und Verkauf von Y auslösen.
- Der Autor sah das an einem Broker-Datenfeed einer Aktienpaar-Strategie: regelmäßig unerklärliche Verlusttrades, die nach dem Wechsel auf Yahoo-Echtzeitquotes aufhörten; auch Bloombergs Live-Feed löste diese schlechten Trades nicht aus.
- Selbst sinnvolle Paare wie Exxon gegen Chevron oder Citibank gegen Bank of America kointegrieren selten out of sample, weil Management und Wettbewerb die Lage einer Firma schnell ändern; AAPL gegen BBRY zeigt, dass dieselbe Branche kein gemeinsames Schicksal garantiert.
- Ohne fundamentales Verständnis beider Firmen und ohne Ausstieg, bevor schlechte Nachrichten öffentlich werden, ist ein einzelnes Aktienpaar schwer konsistent profitabel.
- Viele Paare retten das Portfolio nur, wenn die erwartete Out-of-Sample-Rendite je Paar positiv ist; die kleinen Gewinne guter Paare wurden von den großen Verlusten schlechter Paare überwogen.
- Die Short-Sale-Beschränkung ist besonders gefährlich, wenn ein schwer zu leiender Titel leerverkauft wird: die Position kann zum ungünstigsten Zeitpunkt zwangsliquidiert werden.
- Springt der geshortete Titel wegen unerwarteter guter Nachrichten, wollen viele Verleiher verkaufen, die geliehene Aktie kann zurückgerufen werden, und man muss mit großem Verlust decken und das Long-Bein verkaufen; das ist der Short Squeeze.
- Die alternative Uptick-Regel seit 2010 verbietet nach ausgelöstem Circuit Breaker im Wesentlichen Short-Market-Orders und erzeugt Unsicherheit in Backtest und Live-Ausführung.
- Intraday sind die NBBO-Größen sehr klein geworden, bei AAPL nicht ungewöhnlich nur 100 Stück, durch Dark Pools, nicht angezeigte Iceberg-Orders, das Zerlegen großer Orders in kleine Child Orders, häufig stornierte Kleinorders von Hochfrequenzhändlern und die Zurückhaltung der Market Maker, große Größen zu zeigen.
- Market Orders auf beiden Seiten nach einem NBBO-Signal können erheblichen Slippage erzeugen; man ist gezwungen, auf einer Seite Limit Orders zu schicken oder beide Seiten in kleinen Bruchteilen mit zeitweise kleinen ungehedgten Positionen und Stornierungen sowie Neueinstellungen aktiv zu führen.
- Die Dezimalisierung der US-Aktienpreise verengte die Bid-Ask-Spreads drastisch, sodass Pair-Trader, die wie Market Maker auftreten, geringere Market-Making-Gewinne haben (Serge, 2008).
- Die Gleichungen ohne Rollover-Zinsen sind nicht streng korrekt; bei der kurzfristigen Strategie ist die Wirkung meist klein.
- Der ADF-Test auf dem Crack Spread vom 20. Mai 2002 bis zum 4. Mai 2012 zeigt keine Mean Reversion, und die lineare Mean-Reversion-Strategie darauf hat negative Renditen.
- Die Suche nach mean-reverting Intermarket-Futures-Spreads bleibt bis zum VX-ES-Spread ohne Erfolg.
- Fehlerhafte Live-Quotes sind beim Paar- und beim sonstigen Arbitragehandel besonders gefährlich, weil die Signale auf Differenzen von Quotes beruhen.
- Die Differenz zweier Quotes ist gewöhnlich viel kleiner als die Quotes selbst, deshalb erzeugt ein kleiner Quotefehler einen viel größeren prozentualen Fehler im Spread.
- Hat X einen wahren Bid von 100 Dollar und Y einen wahren Ask von 105 Dollar, ist der Spread von 5 Dollar zu klein für eine Market Order, die X kauft und Y verkauft. Zeigt Y fälschlich einen Ask von 106 Dollar, wird der Spread 6 Dollar, 20 Prozent mehr, und kann die Order fälschlich auslösen.
- Strategien auf Spreads sind gegen kleine Datenfehler besonders empfindlich, im Backtest wie im Live-Handel.
- Einzelne Aktien sind auf Tagesschlüssen fast nie stationär. Selbst Exxon gegen Chevron oder Citibank gegen Bank of America kointegrieren out of sample selten, und dieselbe Branche garantiert nichts, Beispiel AAPL gegen BBRY.
- Ein einzelnes Paar bleibt nur profitabel, wenn man die Firmen fundamental versteht und aussteigt, bevor schlechte Nachrichten einer Seite öffentlich werden.
- Viele Paare retten das Ergebnis nicht, solange die erwartete Out-of-Sample-Rendite eines einzelnen Paares nicht positiv ist. Die kleinen Gewinne der guten Paare wurden von den großen Verlusten der schlechten aufgezehrt.
- Besonders gefährlich ist der Short einer schwer leihbaren Aktie. Springt der Kurs auf unerwartete gute Nachrichten und rufen die Verleiher die Stücke zurück, muss die Position zum schlechtesten Zeitpunkt mit großem Verlust eingedeckt und das Long-Bein verkauft werden. Das ist der Short Squeeze.
- Weil die Margen sanken, müssen Paare intraday eröffnet und geschlossen werden. Die NBBO-Größen sind dabei sehr klein geworden, durch Dark Pools, Iceberg-Orders, Child-Orders, häufig ersetzte Hochfrequenzorders und zurückhaltende Market Maker.
- Bei AAPL ist eine NBBO-Größe von nur 100 Aktien nicht ungewöhnlich. Ein Backtest auf Trades oder Quotes ist dann unrealistisch, außer bei nur 100 Stück oder mit erheblichen Transaktionskosten.
- Market Orders auf beiden Seiten nach einem NBBO-Signal können erheblichen Slippage erleiden. Nötig sind Limit Orders auf einer oder beiden Seiten, vorübergehend kleine ungedeckte Positionen und die aktive Verwaltung von Stornos und Neueinstellungen.
- Eine realistischere Demonstration würde den Handel außerhalb der Stichprobe umsetzen. Das Beispiel zeigt nur, dass Pairs Trading durchführbar ist.
- Der Verkauf einer in den S&P 500 aufgenommenen Aktie gegen ein Ersatzportfolio ist kein risikoloser Paar-Trade, weil weitere Indexkäufe die Aktie relativ heben können und das Ersatzportfolio fundamental unvollkommen sein kann; historisch teilen Substitute schwer mehr als 25 Prozent der Varianz.

## Beispiele

- EWA und EWC werden geprüft, weil die australische und die kanadische Wirtschaft rohstoffbasiert sind; die Preispunkte liegen im Streudiagramm auf einer Geraden, und das Regressionsresiduum sieht sehr stationär aus.
- Mit EWA als unabhängiger Variable ist die CADF-Statistik etwa minus 3,64 gegen den 95-Prozent-Wert minus 3,359, das Paar kointegriert also mit 95 Prozent Sicherheit.
- Für EWA gegen EWC gilt die Warnung nicht, dass nur eine der beiden Ordnungen stationär sei; Trace- und Eigen-Test finden zwei kointegrierende Beziehungen.
- Mit IGE, einem ETF aus Rohstoffaktien, verwirft der Trace-Test die drei Ranghypothesen auf 95 Prozent, während die Eigen-Statistik für r ≤ 0 unter ihrem 90-Prozent-Wert bleibt; der stärkste Eigenvektor hat 23 Tage Halbwertszeit.
- EWA und EWC passen zusammen, weil Kanada und Australien rohstoffdominierte Volkswirtschaften sind.
- GDX und GLD passen zusammen, weil der Wert der Goldbergbauunternehmen stark vom Goldwert abhängt.
- GDX und GLD fielen Anfang 2008 auseinander, weil hohe Energiepreise den Goldbergbau ungewöhnlich teuer machten; die Ausführung steht in Kapitel 4.
- GLD und USO werden trotz der Geschichte, Öl treibe über die Inflation das Gold, vom Kointegrationstest nicht als Paar bestätigt.
- Der Preis-Spread USO minus Hedge Ratio mal GLD, täglich über 20 Tage neu geschätzt, sieht sehr stationär aus und erreicht etwa 10,9 Prozent APR und eine Sharpe Ratio von etwa 0,59.
- Der Log-Preis-Spread erreicht 9 Prozent APR und eine Sharpe Ratio von 0,5, vor den Kosten des täglichen Rebalancings, und das Verhältnis USO zu GLD sieht nicht stationär aus und hat eine negative APR.
- Die Bollinger-Fassung desselben Spreads mit Einstieg bei einer Standardabweichung und Ausstieg am Mittel erreicht 17,8 Prozent APR und eine Sharpe Ratio von 0,96.
- EWA und EWC mit Kalman-Filter erreichen 26,2 Prozent APR und eine Sharpe Ratio von 2,4; die Steigung schwankt um 1.
- Steigen die Preise eines Paares von 10 und 5 auf 100 und 50, bleibt das Verhältnis 2, der Spread steigt von 5 auf 50.
- AUD.USD gegen CAD.USD mit ungleicher Hedge Ratio: APR 11 Prozent und Sharpe Ratio 1,6 vom 18. Dezember 2009 bis 26. April 2012.
- Das fertige Paar AUD.CAD mit Rollover und Hedge Ratio eins ist deutlich schwächer: APR 6,2 Prozent und Sharpe Ratio 0,54.
- Das ETF-Paar GLD gegen GDX hörte 2008 auf zu kointegrieren.
- Die Hypothese schrieb das dem hohen Rohölpreis zu.
- Mit dem Ölpreis als zusätzlicher Inputvariable funktionierte das Kointegrationsmodell wieder.
- Beispiele für mean-revertierende Strategien umfassen ETF-Paare und -Tripletts sowie ETFs gegen ihre Bestandteilaktien.
- GLD gegen GDX kointegrierte vom 23. Mai 2006 bis 14. Juli 2008 mit 99 Prozent und verlor die Kointegration vom 15. Juli 2008 bis 9. April 2012. Am 14. Juli 2008 stand WTI bei etwa 145 Dollar je Barrel, und teures Öl verteuert die Goldförderung.
- Das Triplett aus GLD, GDX und USO kointegriert über 2006 bis 2012 mit 99 Prozent für eine Beziehung. Wer das Triplett scheut, sollte GLD gegen GDX aussetzen, sobald der Ölpreis eine Schwelle überschreitet.
- USO hält Oil-Futures und nicht das Öl selbst. XLE kann mit dem Spot kointegrieren und mit USO dennoch nicht. Das trifft jeden Rohstoff-Futures-Fonds gegen einen Produzentenfonds.
- EWA gegen EWC kointegrierte im November 2012 noch. Mit der Verbreitung von ETFs auf nahezu denselben Sektor nehmen die Paar-Gelegenheiten stetig zu.
- An einem typischen Tag liegen die NBBO-Größen von EWC um 5.000 Aktien.
- Die Dezimalisierung verengte die Spreads drastisch und senkte die Market-Making-Gewinne der Paarhändler (Serge, 2008).
- AUD.USD gegen CAD.USD mit ungleicher Hedge Ratio erzielt 11 Prozent annualisierte Rendite und eine Sharpe Ratio von 1,6. Der fertige AUD.CAD mit Rollover nur 6,2 Prozent und 0,54, ohne Rollover 6,7 Prozent und 0,58, bei fast 5 Prozent annualisiertem durchschnittlichem Rollover.
- Die Rollrendite kann verhindern, dass eine Produzenten-ETF mit dem Future kointegriert, obwohl sie mit dem Spot kointegriert.
- Das Beispiel nimmt BHP Billiton, Australien, Naturressourcen mit Geschäft in Australien, Amerika und dem südlichen Afrika, und Vale S.A., Brasilien, Metalle und Bergbau, Tickers BHP und VALE, beide an der New York Stock Exchange. Beide gehören zur Naturressourcenbranche und haben ähnliche Risikofaktoren. Verwendet werden adjustierte Tagesschlusskurse von Yahoo Finance vom 1. Juli 2002 bis zum 31. März 2006.
- Die Kleinste-Quadrate-Regression der Logpreise lautet p1t = 1,823 + 0,717 p2t + ŵt mit σw = 0,044, wobei p1t der Logpreis von BHP und p2t der von VALE ist.
- BHP Billiton und Vale, adjustierte Tagesschlusskurse vom 1. Juli 2002 bis zum 31. März 2006, gehören beide zu Naturressourcen und teilen ähnliche Risikofaktoren. Die Logpreise zeigen ein gemeinsames Bewegungsmuster.
- Die Kleinste-Quadrate-Schätzung lautet Intercept 1,822648 und Steigung 0,716664, Residualstandardfehler 0,04421 bei 944 Freiheitsgraden, R² 0,9899. Die Residuen haben Mittel null, bleiben in einer festen Spanne, ihre Autokorrelation fällt exponentiell, und ein AR(2) ist stationär. Der Augmented-Dickey-Fuller-Test ergibt −6,04 bei einem p-Wert von 0,01.
- Der Johansen-Test mit restricted constant bestätigt einen Kointegrationsvektor: Trace 47,7400 und Maximum-Eigenvalue 39,965 für Rang 0, beide über den 1-Prozent-Werten 24,600 und 20,200; für Rang 1 liegt die Trace-Statistik 7,7748 unter 9,240.
- Die Maximum-Likelihood-Fehlerkorrektur liefert γ̂ = 0,718, Spreadmittel 1,81 und Ladungen −0,067 sowie 0,026. α1 ist negativ, α2 positiv. Die Innovationsstandardfehler sind 0,0193 und 0,0224. Das Ergebnis liegt nahe an den Kleinste-Quadrate-Werten 1,823 und 0,717.
- Als Zielabweichung wird 0,045 gewählt, knapp über einem Standardfehler von 0,044. Unter Normalität ist die Wahrscheinlichkeit einer solchen Abweichung etwa 30 Prozent. Der Spread kreuzt die Grenzen Mittel plus und minus 0,045 mehrfach, sodass viele Gelegenheiten entstehen. Der Logreturn je Geschäft ist 0,09.
- In einer Umfrage von 1985 reihten Analysten das Risiko von 25 Aktien auf einer Skala von 1 bis 9, unter der Annahme, die Aktie werde einem gut diversifizierten Portfolio beigefügt, also als systematisches Risiko. Die Korrelationen des wahrgenommenen Risikos mit der Asset-Größe, dem finanziellen Leverage und der Gewinnvariabilität betrugen minus 0,46, 0,52 und 0,48. Quelle: Farrelly, Ferris und Reichenstein, Accounting Review, April 1985.
- Royal Dutch und Shell sind seit 1907 im Verhältnis 60:40 verbunden und bleiben getrennte Gesellschaften; die Cashflows werden, bereinigt um Steuer und Kontrollrechte, so geteilt. Royal Dutch müsste das 1,5-Fache von Shell wert sein, die Marktkapitalisierung wich von September 1980 bis September 1995 aber um minus 35 bis plus 10 Prozent von dieser Parität ab (Froot und Dabora 1998, Rosenthal und Young 1990).
- Wer Ford gegenüber General Motors und Chrysler für teuer hält, shortet Ford und kauft die beiden anderen, gibt das Branchenrisiko ab und behält das idiosynkratische Restrisiko; bei unvollkommenen Substituten heißt das Risk Arbitrage, weil nur die statistische Wahrscheinlichkeit der relativen Konvergenz gehandelt wird.
- Royal Dutch müsste das 1,5-Fache von Shell wert sein; von September 1980 bis September 1995 lag die Abweichung zwischen 35 Prozent Unterbewertung und 10 Prozent Überbewertung, und mal notierte das eine, mal das andere mit Abschlag, ohne strukturelle Erklärung (Froot und Dabora 1998).
- Ein Kauf der billigen und ein Leerverkauf derselben Zahl der teuren Aktien würde die Lücke bei unendlichem Horizont und ohne Kosten schließen; die optimale Stückzahl ist nicht offensichtlich gleich, Rashes (1998b) leitet sie her und wendet sie auf Royal Dutch gegen Shell an.
- Mitte 1983 weitete sich ein Trade bei 10 Prozent Abschlag in sechs Monaten auf fast 25 Prozent aus. Die 30-Prozent-Lücke vom September 1980 brauchte etwa vier Jahre und warf ex post etwa 7 Prozent pro Jahr ab.
- Royal Dutch läuft mit dem niederländischen Markt, Shell mit dem britischen, sodass der Paararbitrageur beiden Märkten ausgesetzt ist.
- American Depositary Receipts notieren in den USA zu anderen Preisen als die identischen Aktien am Heimatmarkt, und ähnliche Fehlbewertungen sind am Anleihemarkt häufig.
- Gilt Ware B gleich 3 mal Ware A und stehen die Preise bei 120 und 390, also beim 3,25-Fachen, werden drei Kontrakte A gekauft und ein Kontrakt B verkauft. Der Gewinn von 30 ist unabhängig von den absoluten Preisen, solange das Verhältnis 3 zu 1 wieder gilt. Ungleiche Kontraktzahlen heißen Ratio-Strategie.
- Gold gegen Silber, Mais gegen Sojabohnen und der S&P 500 gegen den Dow Jones Industrial Average sind solche Spreads. Ihre Beziehung ist beobachtet und weniger scharf bestimmt als Kasse gegen Future oder verschiedene Future-Monate und trägt deshalb größere Unsicherheit und größeres Risiko.
- Ein Spread kann viele Beine haben, solange eine Preisbeziehung erkennbar ist. Der Crack Spread stellt Rohöl-Futures gegen Benzin und Heizöl. Der Crush Spread stellt Soja-Futures gegen Sojaöl und Sojaschrot.
- GLD gegen GDX ist ein Paar, weil GLD den Gold-Spot abbildet und GDX ein Korb von Goldminenaktien ist. Ihre Preise sollten sich im Gleichschritt bewegen.
- Die Hedge Ratio kommt aus der Regression von GLD auf GDX, nur auf den ersten 252 gemeinsamen Tagen. Der Spread ist GLD minus Hedge-Ratio mal GDX. Die Kointegration, nach der long GLD und short GDX mean-reverting sind, steht in Kapitel 7.
- Der Z-Score nutzt Mittel und Standardabweichung des Spreads nur aus dem Trainingsset. Der Spread wird gekauft bei einem Z-Score von −2 oder darunter, geshortet bei +2 oder darüber und geschlossen, wenn der Betrag höchstens 1 ist.
- Mit diesen Schwellen beträgt die Sharpe Ratio etwa 2,3 auf dem Trainingsset und etwa 1,5 auf dem Testset. Der Autor hält die Strategie damit für frei von Data-Snooping-Bias.
- Einstieg bei 1 und Ausstieg bei 0,5 Standardabweichungen heben die Sharpe Ratio auf etwa 2,9 im Training und etwa 2,1 im Test.
- Transaktionskosten sind nicht eingerechnet. Weil das Paar nicht sehr häufig handelt, verändern sie die Sharpe Ratio nicht stark.
- Der Spread verhält sich stark mean-reverting, deshalb funktioniert wiederholtes Kaufen tief und Verkaufen hoch. Ein Look-ahead-Check mit Schnitt der letzten 60 Tage lässt die Positionsdateien identisch. Die Warnung auf Look-forward-Bias erscheint nicht.
- Aktien-Pairs sind ein Beispiel bekannter Strategien, die noch etwas profitabel sind, deren Renditen aber schwinden, weil zu viele Händler die Arbitragemarge weghandeln. Kleine Varianten der Grundstrategie sind weniger bekannt und weniger ausgebeutet.
- Long 1 GLD und short 1,6766 GDX sind stationär. Die Hedge Ratio 1,6766 stammt aus der OLS-Regression, GLD = 1,6766 mal GDX plus z. Die CADF-t-Statistik −3,35698533 liegt zwischen −3,819 und −3,343, also über 95 Prozent Wahrscheinlichkeit der Kointegration, bei einem Lag und AR(1) −0,060892.
- Für KO gegen PEP ist die CADF-t-Statistik −2,14, der 10-Prozent-Kritikwert −3,038. Die Regression führt auf long 1 KO und short 1,01 PEP, und der Spread ist nicht stationär.
- Ein künstliches Paar A und B ist kointegriert und unkorreliert. Der Preisspread kehrt auf etwa 1 Dollar zurück.
- Graham kaufte in den frühen 1920ern DuPont und leerverkaufte die hedge-passende Zahl General-Motors-Aktien, weil der Markt DuPont allein nach der GM-Beteiligung bewertete und das übrige Chemiegeschäft implizit auf null setzte.
- Bei Guggenheim Exploration ging er die Mutter long und die Gesellschaften short, an denen Guggenheim eine Minderheitsbeteiligung hielt; der Gewinn fiel genau wie berechnet an.

## Unterschiedliche Quellenpositionen

- Penman definiert Pairs Trading, auch Relative-Value-Investing genannt, als das Aufheben von Long- und Short-Positionen in Aktien mit ähnlichen Eigenschaften, zum Beispiel demselben Risiko.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 206–225 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-015-p206-p225|S. 206–225]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 419–438 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-023-p419-p438|S. 419–438]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 685–704 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-037-p685-p704|S. 685–704]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 704–723 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-038-p704-p723|S. 704–723]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-039-p723-p742|S. 723–742]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 58–77 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-004-p058-p077|S. 58–77]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 58–77 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 1–20 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-001-p001-p020|S. 1–20]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-002-p020-p039|S. 20–39]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-006-p096-p115|S. 96–115]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-007-p115-p134|S. 115–134]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-008-p134-p153|S. 134–153]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-009-p153-p172|S. 153–172]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]

## Verwandte Themen
