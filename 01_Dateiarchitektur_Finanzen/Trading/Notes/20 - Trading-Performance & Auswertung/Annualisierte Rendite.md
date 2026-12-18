---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Renditekennzahlen"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Annualisierte Rendite


## Kurzdefinition

- Die annualisierte Rendite ist der zeitgewichtete durchschnittliche Jahresertrag einschließlich Dividenden, Kupons und Kosten.
- Ist das Zeitintervall einer Rendite nicht angegeben, wird bei Diskussion und Vergleich implizit ein Jahr angenommen.
- Wurde das Asset k Jahre gehalten, ist die annualisierte Durchschnittsrendite das geometrische Mittel der k Einperioden-Bruttorenditen minus eins: das Produkt von (1 + Rt−j) für j von 0 bis k−1, erhoben zu 1/k, minus 1.
- Dieselbe annualisierte Rendite ist exp[(1/k) mal der Summe von ln(1 + Rt−j) über j von 0 bis k−1] minus 1.
- Die geometrische Durchschnittsrendite oder annualisierte Rendite ist der konstante Satz, der mit sich selbst über die kumulierte Periode aufgezinst genau die kumulierte Rendite ergibt.

## Kernaussagen

- Das Performancemaß dieses Buches ist die annualisierte durchschnittliche Tagesrendite auf trendbereinigten, um null zentrierten Marktdaten.
- Die Leistung einer Regel lässt sich auf viele Arten definieren. Verbreitet sind die durchschnittliche Rendite, die Sharpe Ratio und der Profit Factor.
- Die Performancehistorie einer künstlichen Handelsregel wird mit der Statistik mittlere Monatsrendite, annualisiert, zusammengefasst.
- Eine künstliche Regel mit Gewinnwahrscheinlichkeit 1,0 hat eine erwartete Monatsrendite von +3,97 Prozent, entsprechend einer nicht aufgezinsten annualisierten Rendite von 47,6 Prozent.
- Eine Gewinnwahrscheinlichkeit von null ergibt −3,97 Prozent pro Monat oder −47,6 Prozent pro Jahr.
- Die in den Experimenten aufgetragenen Data-Mining-Verzerrungen sind annualisierte prozentuale Renditen; die Kurve gegen die Regelzahl gilt für eine 24-Monats-Historie, die Kurve gegen die Regelkorrelation für 100 Monatsbeobachtungen.
- In den früheren Abbildungen ist die senkrechte Achse der Data-Mining-Bias in annualisierter prozentualer Rendite pro Jahr.
- In Abbildung 6.43 ist die senkrechte Achse dagegen die wahre Güte, also die erwartete Rendite der Regel mit der höchsten beobachteten Performance.
- Wird die beste aus 256 Regeln mit 1.000 Monaten Historie gewählt, beträgt ihre erwartete Rendite +10 Prozent im Jahr, weit über dem Universumsmittel von +1,4 Prozent pro Jahr.
- Bei nur zwei Monaten überzeichnet die beobachtete Performance der besten von 256 ihre erwartete Rendite um über 200 Prozent pro Jahr; bei 100 Monaten beträgt der Bias etwa 18 Prozent und bei 1.000 Monaten weniger als 3 Prozent.
- In den Abbildungen zur beobachteten und erwarteten Performance ist die senkrechte Achse die annualisierte Rendite; der senkrechte Abstand ist der Data-Mining-Bias, im Beispiel der besten von 10 bei 400 Monatsbeobachtungen.
- Der Populationsparameter der Fallstudie ist die erwartete durchschnittliche annualisierte Rendite einer Regel in der unmittelbaren praktischen Zukunft.
- Die Stichprobenstatistik ist die durchschnittliche annualisierte Rendite, die eine Regel auf den trendbereinigten Kursen des S&P 500 vom 1. November 1980 bis zum 1. Juli 2005 erzielt.
- Die Performancestatistik, mit der jede Regel bewertet wird, ist ihre durchschnittliche Rendite über 1980 bis 2005 im Backtest auf trendbereinigten S&P-500-Daten.
- Praktische Signifikanz hängt von den Zielen des Händlers ab. Einer kann mit einer erwarteten Rendite von 5 Prozent zufrieden sein, ein anderer lehnt jede Regel ab, deren erwartete Rendite unter 20 Prozent liegt.
- In Michael Coopers Walk-forward-Simulation auf 300 Large-Cap-Aktien von 1978 bis 1993 erzielten die Long-Short-Portfolios eine annualisierte Rendite von 44,95 Prozent gegen 17,91 Prozent für Buy-and-hold.
- Die beste Regel E-12-28-10-30 erzeugte auf trendbereinigten Marktdaten eine mittlere annualisierte Rendite von 10,25 Prozent.
- Die Stichprobenverteilungen von White’s Reality Check und der Monte-Carlo-Permutation zentrieren beide bei etwa 11 Prozent mittlerer Rendite.
- Die erwartete Rendite der besten von 6.402 konkurrierenden Regeln ohne Vorhersagekraft beträgt unter den konkreten Bedingungen der Fallstudie etwa 11 Prozent und nicht 0 Prozent.
- Dieser Wert von etwa 11 Prozent folgt aus dem Satz von 6.402 Regeln, ihren Renditekorrelationen, der Zahl der Beobachtungen für die Mittelwerte und dem verwendeten S&P-Datensatz.
- Die annualisierte Rendite von 10,25 Prozent liegt unter dem Zentrum der Stichprobenverteilung von 11 Prozent und damit im Bereich gewöhnlicher Stichprobenschwankung.
- Die Stichprobenverteilung der mittleren Rendite der besten von N Regeln, zum Beispiel N gleich 6.402, ist nicht bei null zentriert, sondern bei einem positiveren Wert, der die Verteilung des Maximums von N Mitteln abbildet.
- Annualisierte Renditen über 15 Prozent wären beim Signifikanzniveau 0,05 signifikant gewesen.
- Annualisierte Renditen über 17 Prozent wären hochsignifikant gewesen, mit einem p-Wert unter 0,001.
- In einem gewöhnlichen Signifikanztest, der den Data-Mining-Bias ignoriert, wäre die mittlere Rendite der besten Regel mit einem p-Wert von 0,0005 hochsignifikant erschienen; diese Einzelregel-Verteilung ist bei null zentriert.
- Tabelle 9.1 listet die mittlere Rendite auf trendbereinigten S&P-Daten; die erste und höchste ausgewiesene Rendite ist 0,102501 für die Regel E-12-28-10-30.
- Die zweite in Tabelle 9.1 genannte Rendite ist 0,102395 für die Regel D-8-4-10-60.
- Die ersten in Tabelle 9.1 genannten Grenzen des 80-Prozent-Konfidenzintervalls sind −0,02932 und 0,23527, neben der Rendite 0,102501 der Regel E-12-28-10-30.
- Die lineare Mean-Reversion auf dem stationären Portfolio aus EWA, EWC und IGE erreicht eine APR von 12,6 Prozent. Die Kurve der kumulierten Renditen ist Abbildung 2.7.
- Eine kurze Zeitskala erhöht die Zahl der Trades pro Jahr und übersetzt sich letztlich in eine höhere zusammengesetzte Rendite der Strategie.
- Die lineare Mean-Reversion-Strategie auf dem 12-Monats-Kalenderspread von CL erzielt vom 2. Januar 2008 bis zum 13. August 2012 eine ungehebelte annualisierte Rendite von 8,3 Prozent bei einer Sharpe Ratio von 1,3.
- Die lineare Mean-Reversion-Strategie auf dem VX-Kalenderspread mit dem Verhältnis Back zu Front und 15 Tagen Lookback erzielt vom 27. Oktober 2008 bis zum 23. April 2012 eine annualisierte Rendite von 17,7 Prozent bei einer Sharpe Ratio von 1,5.
- Dieselbe VX-Kalenderspread-Strategie schnitt vor Oktober 2008 deutlich schlechter ab.
- Die Bollinger-Band-ähnliche Mean-Reversion-Strategie auf dem Portfolio aus ES und VX erzielt auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 eine annualisierte Rendite von 12,3 Prozent bei einer Sharpe Ratio von 1,4.
- Die TU-Momentum-Strategie erzielt vom 1. Juni 2004 bis zum 11. Mai 2012 eine annualisierte Rendite von 1,7 Prozent bei einer Sharpe Ratio von 1, gerechnet auf den Nominalwert von etwa 200.000 Dollar; die Margin beträgt nur etwa 400 Dollar.
- Die auf die verzögerte Rollrendite umgestellte TU-Strategie mit einer Schwelle von annualisiert 3 Prozent erzielt vom 2. Januar 2009 bis zum 13. August 2012 eine annualisierte Rendite von 2,5 Prozent bei einer Sharpe Ratio von 2,1.
- Tabelle 6.2: BR mit Lookback 100 und Haltedauer 10 erzielt 17,7 Prozent annualisiert bei einer Sharpe Ratio von 1,09; HG mit 40 und 40 erzielt 18,0 Prozent bei 1,05; TU mit 250 und 25 erzielt 1,7 Prozent bei 1,04.
- Die Kombination aus Mean Reversion und Momentum auf CL erzielt 12 Prozent annualisiert bei einer Sharpe Ratio von 1,1.
- Long GLD und short GC erzielen vom 3. August 2007 bis zum 2. August 2010 1,9 Prozent annualisiert; die Finanzierungskosten von GLD liegen nahe bei diesen 1,9 Prozent, die Überschussrendite ist daher nahe null.
- Die Rollrendite der Gold-Futures beträgt von Dezember 1982 bis Mai 2004 minus 4,9 Prozent annualisiert.
- Die Arbitrage short USO und long XLE in Contango, und umgekehrt in Backwardation, erzielt vom 26. April 2006 bis zum 9. April 2012 16 Prozent annualisiert bei einer Sharpe Ratio von etwa 1.
- Die VX-ES-Rollrendite-Strategie erzielt vom 29. Juli 2010 bis zum 7. Mai 2012 6,9 Prozent annualisiert bei einer Sharpe Ratio von 1; dieser Zeitraum wurde nicht zur Bestimmung der Hedge Ratio verwendet.
- Die querschnittliche Futures-Momentum-Strategie erzielt vom 1. Juni 2005 bis zum 31. Dezember 2007 18 Prozent annualisiert bei einer Sharpe Ratio von 1,37 und vom 2. Januar 2008 bis zum 31. Dezember 2009 minus 33 Prozent.
- Beispiel 6.2 auf US-Aktien erzielt vom 15. Mai 2007 bis zum 31. Dezember 2007 37 Prozent annualisiert bei einer Sharpe Ratio von 4,1 und vom 2. Januar 2008 bis zum 31. Dezember 2009 minus 30 Prozent.
- Daniel und Moskowitz finden für dieselbe Aktienstrategie von 1947 bis 2007 eine annualisierte Durchschnittsrendite von 16,7 Prozent und eine Sharpe Ratio von 0,83.
- Hafez und Xie erzielen mit Portfolios nach RavenPack-Sentimentänderung vor Transaktionskosten 52 bis 156 Prozent annualisiert und Sharpe Ratios von 3,9 bis 5,3, je nach Zahl der Aktien.
- Das PRESSURE-Portfolio erzielt vor Kosten etwa 17 Prozent annualisiert, das Front-Running der Fonds weitere 17 Prozent, die anschließende Mean Reversion weitere 7 Prozent, und alle drei zusammen etwa 41 Prozent vor Kosten.
- Der S&P Diversified Trends Indicator hat von Januar 1988 bis Dezember 2010 eine Sharpe Ratio von 1,3; der S&P 500 hat im selben Zeitraum nach dem Autor eine Sharpe Ratio von 0,61.
- Die Rollrendite von ES beträgt etwa 1 Prozent annualisiert und ist unbedeutend; die Rollrendite von VX kann bis minus 50 Prozent annualisiert betragen.
- Das lineare Mean-Reversion-Modell für S&P-500-Aktien in Kapitel 4 hat bei einer Haltedauer von weniger als einem Tag eine Sharpe Ratio von 4,7.
- Könnte man die Firmen mit dem höchsten Gewinnwachstum der nächsten zwölf Monate wählen, hätte man den Markt seit 1975 um rund 7,5 Prozent pro Jahr geschlagen; der verteilungsgewichtete Perfect-Foresight-Wert im Text liegt bei 7,6 Prozent pro Jahr, der gleich gewichtete bei 11,3 Prozent pro Jahr.
- Der gleich gewichtete Kauf der niedrigsten 20 Prozent der KGV im MSCI World lieferte im Schnitt 9,7 Prozent pro Jahr Outperformance; absolut gab es Verluste nur in 5 der 30 Jahre der Stichprobe 1975 bis 2004.
- Gewichtet mit der tatsächlichen Verteilung lag die durchschnittliche Rohrendite dieser Low-PE-Strategie bei 20 Prozent pro Jahr und die Outperformance bei fast 6 Prozent pro Jahr.
- Der Kauf der obersten 20 Prozent des MSCI World nach einfachem trailing PE hätte seit 1975 fast 6 Prozent pro Jahr Underperformance geliefert.
- Eine Value-Strategie, definiert als Kauf der 20 Prozent des Marktes mit den niedrigsten KGV, hätte global 6 Prozent pro Jahr Outperformance geliefert.
- Gleich gewichtet underperformte von 1988 bis 2004 der Kauf der 20 Prozent mit der höchsten prognostizierten Gewinnwachstumsrate um 2,5 Prozent pro Jahr, während die 20 Prozent mit den niedrigsten Wachstumserwartungen um 4 Prozent pro Jahr outperformten.
- Die Aktien mit den niedrigsten Erwartungen und dem höchsten Ergebnis outperformten um fast 11 Prozent pro Jahr; die mit den höchsten Erwartungen und dem niedrigsten Ergebnis underperformten um fast 12 Prozent pro Jahr.
- Hohes KGV und niedrigstes geliefertes Gewinnwachstum underperformten im Schnitt um 11,9 Prozent pro Jahr.
- Seit 1988 hat das US-Value-Portfolio eine CAGR von 13,7 Prozent und das Portfolio mit hohem prognostiziertem Wachstum eine CAGR von 14,0 Prozent.
- Global erzielt das Portfolio mit hohem prognostiziertem Gewinnwachstum 10,2 Prozent CAGR pro Jahr und das Low-PE-Portfolio 15,4 Prozent CAGR pro Jahr.
- Mit der Treffverteilung der Analysten gewichtet liegt die Outperformance des Portfolios hoher Wachstumsprognosen bei 0,9 Prozent und die der niedrigen Prognosen ebenfalls bei 0,9 Prozent, statistisch nicht verschieden.
- Die erwartete Rendite ist die Dividendenrendite plus das Dividendenwachstum plus jede Änderung der Bewertung.
- Beim Kauf von US-Aktien im obersten Bewertungsquartil ist die mediane nominale Zehnjahresrendite historisch 5,7 Prozent pro Jahr, im untersten KGV-Quartil 15 Prozent pro Jahr.
- Real beträgt die mediane Zehnjahresrendite im höchsten Bewertungsquartil 0,1 Prozent pro Jahr; die Chance auf mehr als 5 Prozent real liegt dann bei etwa eins zu drei.
- Weil Dividenden die langfristige Rendite dominiert haben und die laufende Dividendenrendite sehr niedrig ist, ist die reale Preisänderung der passendere Maßstab; bei früher überbewerteten Märkten besteht nur eine Chance von 50 Prozent auf eine positive langfristige Preissteigerung.
- Tabelle 46.2, einfache KGV-Spannen und geometrische nominale Zehnjahresrenditen 1926–1992 in Prozent, Mittel, Median, beste und schlechteste: 32,0–20,0 ergibt 6,3, 5,7, 18,8 und −4,9; 20,0–16,0 ergibt 10,9, 10,5, 19,5 und −2,9; 16,0–13,5 ergibt 14,0, 14,8, 20,1 und 0,8; 13,5–4,0 ergibt 13,7, 15,2, 21,4 und 1,5.
- Seit 1975 wuchs die US-Marktkapitalisierung mit 13 Prozent CAGR und der Preisindex mit 10 Prozent CAGR.
- Tabelle 46.3, reale Zehnjahresrenditen nach einfachem KGV 1926–1992 in Prozent, Mittel, Median, beste und schlechteste: 32,0–20,0 ergibt 2,3, 0,1, 15,5 und −4,3; 20,0–16,0 ergibt 7,3, 7,3, 16,3 und −2,0; 16,0–13,5 ergibt 10,4, 10,8, 17,9 und 1,6; 13,5–4,0 ergibt 9,7, 10,0, 19,0 und 1,9.
- In Abbildung 46.1, nur für Märkte im obersten einfachen KGV-Quartil, liegt die Chance, über zehn Jahre 3 Prozent reale Jahresrendite zu erreichen, bei 50 Prozent.
- Langfristig kamen über 50 Prozent der Gesamtrendite von US-Aktien aus der Dividendenrendite; sie liegt aktuell bei nur 1,7 Prozent, sodass die Gesamtrenditegrafik die erwartbaren Renditen überzeichnen kann.
- Bei historisch überbewerteten Märkten besteht nur eine 30-Prozent-Chance auf 2,5 Prozent oder mehr reale Preissteigerung pro Jahr über zehn Jahre.
- Dieselbe Rechnung mit Graham-und-Dodd-KGVs statt des einfachen KGV ändert die Ergebnisse nicht.
- Langfristrenditen zerlegen sich in Dividendenrendite, reales Dividendenwachstum und die Bewertungsänderung über die Haltedauer. Die Dividendenrendite ist das Verhältnis D/P, der Kaufpunkt bestimmt die Gesamtrendite: Eine hohe Anfangsrendite erwarten lässt eine hohe Rendite, eine niedrige eine niedrige.
- Die reale Gesamtrendite, die ein rationaler Anleger vom US-Markt erwarten kann, beträgt nur 3 Prozent: Dividendenrendite 1,7 Prozent plus langfristiges reales Dividendenwachstum 1,5 Prozent. Weitere Multiple-Ausweitung ist langfristig unrealistisch.
- USA, reale Zehnjahresrendite nach dem Trailing-KGV der letzten zwölf Monate, as reported, in Prozent pro Jahr: KGV 32 bis 20 Mittel 2,3, Median 0,1, Standardabweichung 5,4; KGV 20 bis 16 Mittel und Median 7,3, Standardabweichung 5,0; KGV 16 bis 13,5 Mittel 10,4, Median 10,8, Standardabweichung 4,0; KGV 13,5 bis 4 Mittel 9,7, Median 10,0, Standardabweichung 3,0.
- Das Trailing-KGV des S&P 500, zwölf Monate, as reported, liegt bei 30 und damit im obersten Quartil. Daraus folgen, wenn die Historie trägt, minimale Renditen über die nächsten zehn Jahre.
- In den dismal years 1964 bis 1982 brachte Buy-and-hold kaum 1 Prozent pro Jahr reale Gesamtrendite. Das taktische Allokationsmodell brachte 4,5 Prozent real pro Jahr bei deutlich geringerer Volatilität als der Aktienmarkt.
- Die sechs dividendenstärksten Länder im MSCI schlugen den MSCI World um 6 Prozent pro Jahr und die sechs dividendenärmsten Länder um 7 Prozent pro Jahr, jeweils 1975 bis 2003.
- Der säkulare US-Bärenmarkt hat fünf Rallyes von über 20 Prozent hervorgebracht. Bei 3 Prozent Langfristrendite entspricht ein solcher Anstieg mehr als sechseinhalb Jahresrenditen.
- Bei 3 Prozent realer Aktienrendite und 2 Prozent Inflation sind 50 Basispunkte Indexgebühr 10 Prozent der voraussichtlichen Gesamtrendite. In den späten 1990ern lieferten Aktien 20 Prozent pro Jahr, sodass diese Gebühr leicht vergessen wurde.
- Diese jährliche interne Rendite ist kapitalgewichtet, in den USA häufiger dollar-weighted genannt: jeder angelegte Betrag erzielt unabhängig vom Anlagezeitpunkt denselben Effektivsatz. Das Gewicht des jeweils angelegten Geldes bestimmt das Ergebnis, deshalb kommt es darauf an, dann gut abzuschneiden, wenn am meisten Geld investiert ist.
- Arithmetische Mittel sind positiv verzerrt: sind die Renditen nicht konstant, liegt die annualisierte Rendite immer unter dem arithmetischen Mittel.
- Mit sich selbst über die ganze Periode aufgezinst trifft die annualisierte Rendite die ursprüngliche kumulierte Rendite, das arithmetische Mittel nicht. Sie zeigt das Vermögen am Periodenende besser an. Performanceanalysten sollen annualisierte Renditen verwenden, nicht durchschnittliche.
- Anlagerenditen zinsen sich auf. Für die historische Performance ist der konstante Satz nötig, der auf denselben Wert aufzinst wie die historische Reihe.
- Überschussrenditen sollen wie Portfoliorenditen und Benchmarkrenditen annualisiert werden. Geometrische Überschussrenditen fügen sich in die Aufzinsung mehrperiodiger Renditen; arithmetische Überschussrenditen tun das nicht.
- Für eine jährliche arithmetische Überschussrendite nennt Bacon drei Verfahren und hält die ersten beiden für falsch. Muss eine annualisierte arithmetische Überschussrendite berechnet werden, ist die arithmetische Differenz der annualisierten Jahresrenditen zu verwenden.
- Im Beispiel von Exhibit 8.14 über 1999 bis 2003 betragen die kumulierten Renditen 18,2 Prozent für das Portfolio und 15,70 Prozent für die Benchmark, die kumulierte arithmetische Überschussrendite 2,5 Prozent und die geometrische 2,15 Prozent. Die Durchschnitte sind 4,3 Prozent und 3,70 Prozent, die annualisierten Renditen 3,4 Prozent und 2,96 Prozent.
- Die drei arithmetischen Verfahren liefern im Beispiel verschiedene Werte: der Durchschnitt der kumulierten arithmetischen Überschussrendite 2,5 Prozent geteilt durch 5 gleich 0,5 Prozent; die Differenz der durchschnittlichen Jahresrenditen 4,3 Prozent minus 3,7 Prozent gleich 0,6 Prozent; die Differenz der annualisierten Renditen 3,4 Prozent minus 2,96 Prozent gleich 0,44 Prozent.
- Geometrisch ergeben alle drei Verfahren im Beispiel 0,43 Prozent: das geometrische Mittel der kumulierten geometrischen Überschussrendite (1,0216)^(1/5) − 1; das geometrische Mittel der einzelnen geometrischen Überschussrenditen; die geometrische Differenz der annualisierten Renditen 1,034 / 1,0296 − 1. Das ist ein weiterer Grund, geometrische Überschussrenditen zu verwenden.
- Die annualisierten Beiträge von Stock Selection, Asset Allocation und Währung zinsen sich zur annualisierten geometrischen Überschussrendite auf. In Exhibit 8.15 sind die annualisierten Wachstumsfaktoren 0,9976, 1,0072 und 0,9995, ihr Zusammenwirken ergibt 0,43 Prozent; kumuliert lauten die Faktoren 0,988, 1,0363 und 0,9976 und ergeben 2,15 Prozent.
- Geometrische Überschussrenditen sind in sich konsistent und lassen sich über mehrere Perioden annualisieren. Je länger der Untersuchungszeitraum, desto weniger überzeugt die systematische Residuenverteilung nach Carino und Menchero und desto überzeugender wird die geometrische Aufzinsung.
- Nach GIPS 5.A.3 dürfen Renditen von Portfolios und Composites für Zeiträume von weniger als einem Jahr nicht annualisiert werden.
- GIPS 5.B.1 empfiehlt, annualisierte Composite- und Benchmark-Renditen für Perioden von mehr als 12 Monaten auszuweisen.
- Die Private-Equity-Vorschriften gelten für andere Anlagen als Open-End- oder Evergreen-Fonds; diese müssen den allgemeinen GIPS-Vorschriften folgen. Firmen müssen den annualisierten Since-Inception Internal Rate of Return (SI-IRR) berechnen (7.A.2).
- Der annualisierte SI-IRR muss entweder mit täglichen oder mit monatlichen Cashflows und mit der Bewertung der noch nicht liquidierten Restbestände am Periodenende berechnet werden. Aktienausschüttungen müssen zum Zeitpunkt der Ausschüttung bewertet werden (7.A.3).
- Firmen müssen für jedes Jahr seit Auflage sowohl den Net-of-Fees- als auch den Gross-of-Fees-annualisierten SI-IRR des Composites ausweisen (7.A.20).
- Wird ein Benchmark gezeigt, muss der kumulierte annualisierte SI-IRR eines Benchmarks derselben Strategie und desselben Vintage Year für dieselben Perioden ausgewiesen werden wie das Composite. Fehlt ein Benchmark, muss begründet werden, warum keiner offengelegt wird (7.A.23).
- Firmen müssen offenlegen, ob die SI-IRR-Berechnung tägliche oder monatliche Cashflows verwendet (7.A.18). Wird kein Kalenderjahresende benutzt, muss das verwendete Periodenende offengelegt werden (7.A.19).
- Für Immobilien empfiehlt 6.B.7, wenn der Manager den Zeitpunkt der Capital-Call-Tranchen in der anfänglichen Erwerbsphase steuern kann, brutto und netto Gebühren einschließlich Incentive Allocations die annualisierte Since-Inception Time-Weighted Rate of Return und die Internal Rate of Return bis zum letzten ausgewiesenen Jahr. Die eine Variante setzt den Terminal Value als Ending Market Value der Nettoaktiva des Composites an. Die andere beruht nur auf realisierten Cashflows und schließt unrealisierte Gewinne aus.
- Im Sample 3 beruht der Terminal Value der annualisierten zeitgewichteten Rendite seit Auflage auf dem Ending Market Value der Nettoaktiva des Composites. Der Since-Inception-IRR verwendet Einlagen und Ausschüttungen seit dem 1. Januar 1995 und einen Terminal Value gleich dem Ending Market Value der Nettoaktiva zum 31. Dezember 2004 und wird mit monatlichen Cashflows gerechnet. Ausgewiesen werden annualisierte Since-Inception-Time-Weighted-Returns von 7,7 Prozent, 0,5 Prozent und 8,0 Prozent sowie ein annualisierter Since-Inception-IRR von 7,8 Prozent.
- Im Sample-4-Buy-out-Composite, Vintage Year 1995, lauten die annualisierten SI-IRR brutto, netto und Benchmark in Prozent: 1995 minus 7,5 / minus 11,07 / minus 9,42; 1996 6,2 / 4,53 / 2,83; 1997 13,8 / 10,10 / 14,94; 1998 13,1 / 9,28 / 14,22; 1999 53,2 / 44,53 / 37,43; 2000 40,6 / 26,47 / 32,97; 2001 29,9 / 21,86 / 27,42; 2002 25,3 / 17,55 / 25,24. Die Berechnung verwendet monatliche Cashflows. Der Benchmark GP-BO ist der QRS-Index plus 500 Basispunkte und wird ebenfalls mit monatlichen Cashflows berechnet.
- Anzeigen, die Compliance mit den GIPS Advertising Guidelines beanspruchen und Performance zeigen, müssen die Period-to-Date-Composite-Rendite und dazu entweder die kumulierten annualisierten Composite-Renditen über ein, drei und fünf Jahre mit klar genanntem Periodenende ausweisen oder, wenn die Auflage mehr als ein Jahr und weniger als fünf Jahre zurückliegt, die annualisierte Rendite seit Auflage. Zeiträume unter einem Jahr dürfen nicht annualisiert werden. Die annualisierten Renditen müssen über denselben Zeitraum berechnet sein wie in der zugehörigen GIPS-konformen Präsentation.
- Alternativ dürfen solche Anzeigen die jährlichen Composite-Renditen mit klar genanntem Periodenende ausweisen oder, liegt die Auflage weniger als fünf Jahre zurück, die Renditen seit Auflage, ebenfalls über denselben Zeitraum wie die konforme Präsentation.
- Die Beispielanzeige Global Equity Growth, Ergebnisse in US-Dollar vor Gebühren, mit den Stichtagen 31. März 2004 und 31. Dezember 2003, zeigt minus 3,84 Prozent Period-to-Date über drei Monate, minus 19,05 Prozent über ein Jahr, minus 14,98 Prozent per annum über drei Jahre und 0,42 Prozent per annum über fünf Jahre. Der MSCI World steht bei minus 4,94 Prozent, minus 19,54 Prozent, minus 16,37 Prozent und minus 1,76 Prozent.
- Die GIPS Advertising Guidelines ersetzen die GIPS-Standards nicht. Sie gelten verpflichtend nur für Firmen, die in der Anzeige einen Compliance-Anspruch nach diesen Guidelines aufnehmen, und nur für Firmen, die die Standards bereits firmenweit erfüllen. Perioden unter einem Jahr bleiben auch in der Anzeige von der Annualisierung ausgenommen.
- Das geometrische Mittel der Bruttorenditen ist höchstens so groß wie ihr arithmetisches Mittel, und die Compound Average Growth Rate liegt damit höchstens beim Durchschnitt der prozentualen Periodenrenditen.
- Stets gilt, dass der terminale Bruttorenditefaktor höchstens so groß ist wie das arithmetische Mittel der Bruttorenditen, erhoben zur Zahl der Perioden. Dieses Mittel stellt den Endwert nicht wieder her.
- Die CAGR wird manchmal interner Zinsfuß genannt. Der Text bevorzugt CAGR, weil der interne Zinsfuß zu dieser einfachen Analyse nicht vollkommen passt.
- Um Über- oder Unterrenditen gegenüber dem Markt festzustellen, braucht man ein Maß der durchschnittlichen Aktienperformance. Einen vollkommenen Indikator gibt es nicht. Am weitesten verbreitet ist der DJIA, vor allem ein Blue-Chip-Maß, obwohl viele Anleger ihn für die gesamte Marktaktivität nutzen. Die S&P-Indizes haben eine breitere Basis als die Dow-Durchschnitte und sind der Dow-Rechnung statistisch überlegen.
- Bei stetiger Aufzinsung und konstanten Sätzen mit g kleiner als i ist der Kurs einer Wachstumsaktie P0 gleich D geteilt durch (i minus g), und die Rendite zerfällt in die Dividendenrendite D/P0 plus das Wachstum der erwarteten Dividenden.
- Die einfachste Rendite i gleich D/P0 gilt nur, wenn die Dividende über sehr lange Zeit hinreichend konstant bleibt, was bei manchen Income-Aktien und bestimmten Versorgern nicht völlig unrealistisch ist.
- Ein Käufer von CEA zum Kurs von 138 Dollar am Ende von 2014 erwartet eine zusammengesetzte Jahresrendite von 12 Prozent, wenn die Dividende 2014 schon gezahlt ist und die Dividenden 2015 bis 2019 sowie der Endkurs von 199,40 Dollar mit 12 Prozent auf 138,03 Dollar barwertig werden.
- Die durchschnittliche annualisierte Rendite ist das von Anlegern am häufigsten genannte Maß. Dieses Kapitel zählt sie nicht zu den zwei wichtigsten Backtest-Maßen, weil dazu der Nenner der Rendite angegeben werden muss.
- Bei einer Long-Short-Strategie ist anzugeben, ob nur eine Kapitalseite oder beide Seiten im Nenner stehen.
- Anzugeben ist, ob die Rendite gehebelt ist, der Nenner also das Kontokapital, oder ungehebelt, der Nenner also der Marktwert des Portfolios.
- Ändern sich Eigenkapital oder Marktwert täglich, ist anzugeben, ob der Nenner ein gleitender Durchschnitt ist oder der Wert am Ende jedes Tages oder jedes Monats.
- Die meisten dieser Vergleichsprobleme lassen sich vermeiden, indem Sharpe Ratio und Drawdown als Standardmaße genannt werden.

## Funktionsweise

- Die Gesamtrendite einer Messperiode umfasst realisierte und nicht realisierte Gewinne und Verluste sowie aufgelaufene Zinsen, gezahlte Kupons und Dividenden.
- Nach den GIPS-Regeln wird die zeitgewichtete Rendite um externe Mittelzuflüsse und Mittelabflüsse bereinigt.
- Die Renditen der Teilperioden werden geometrisch verknüpft.
- Für Perioden seit Beginn des Jahres 2005 schreiben die GIPS-Regeln eine Bereinigung um täglich gewichtete externe Cashflows vor.
- Die Rendite einer Teilperiode ist der Mark-to-Market-Gewinn geteilt durch das in dieser Teilperiode gebundene Vermögen.
- Im Zähler stehen die Preisänderung und der aufgelaufene Ertrag auf den Anfangsbestand sowie das Ergebnis der Bestandsänderung.
- Im Nenner der Teilperiodenrendite steht der Marktwert des verwalteten Vermögens, und zusätzliche Käufe erhöhen diese Basis, damit ein Aufstocken finanziert ist.
- Zuflüsse werden am Tagesbeginn angesetzt und Abflüsse am Tagesende.
- Das Produkt aus eins plus Teilperiodenrendite ist der Endwert eines über die ganze Laufzeit investierten Dollars.
- Die annualisierte Rendite rechnet diesen Wachstumsfaktor auf die Jahre zwischen der ersten und der letzten Teilperiode um.
- Die k-Perioden-Bruttorendite 1 + Rt[k] = Pt/Pt−k ist das Produkt der k Einperioden-Bruttorenditen und heißt Compound Return; die k-Perioden-Nettorendite ist (Pt − Pt−k)/Pt−k.
- Die stetig verzinste Mehrperiodenrendite ist die Summe der stetig verzinsten Einperiodenrenditen: rt[k] = rt + rt−1 + … + rt−k+1.
- Weil das arithmetische Mittel leichter zu rechnen ist und Einperiodenrenditen klein sind, nähert eine Taylor-Entwicklung erster Ordnung die annualisierte Rendite durch (1/k) mal der Summe der Rt−j an; die Genauigkeit dieser Näherung reicht in manchen Anwendungen nicht.
- Die jährliche interne Rendite ist der Satz r, der statt der kumulierten internen Rendite über die ganze Messperiode die Gleichung VE = VS mal (1+r) hoch Y plus der Summe der externen Cashflows Ct mal (1+r) hoch W^y_t erfüllt. Y ist die Länge der Messperiode in Jahren.
- Der Faktor W^y_t ist die nach dem Cashflow noch verfügbare Anlagezeit: W^y_t = Y minus Yt. Yt ist die Zahl der Jahre seit Beginn der Messperiode.
- Liegt der Cashflow am 236. Tag des dritten Jahres und dauert die Messperiode fünf Jahre, ist W^y_t = 5 minus (2 plus 236/365) = 2 plus 129/365.
- Bacon rechnet sie als r_G = Produkt von i = 1 bis n von (1+r_i), erhoben zu f/n, minus 1. n ist die Zahl der Perioden, f die Zahl der Perioden im Jahr, monatlich 12 und vierteljährlich 4.
- Das arithmetische Mittel ist die Summe der Periodenrenditen geteilt durch n. Arithmetisch steht für additive Beziehungen, geometrisch für multiplikative oder aufzinsende Beziehungen.
- Die 72er-Regel setzt die ungefähre Zahl der Jahre bis zur Verdopplung als 72 geteilt durch den Zinssatz an. Sie gibt nur eine grobe Vorstellung der Aufzinsung und führt zu Endwerten, die durchweg unanschaulich sind.
- Der Grenzwert der unterjährigen Aufzinsung ist die stetige: (1 + r/m) hoch (m t) geht gegen e hoch (r t), der Endwert ist Anfangswert mal e hoch (r t).
- Bei 12 Prozent wachsen 1.000 Dollar in einem Jahr jährlich auf 1.120, halbjährlich auf 1.123,60, vierteljährlich auf 1.125,51, täglich bei 360 Tagen auf 1.127,47 und stetig auf 1.127,50 Dollar. Der Schritt von 360 Tagen zur stetigen Aufzinsung ist klein.
- Der stetige Faktor über 20 Jahre bei 12 Prozent ist e hoch (0,12 mal 20) = 11,0231. Denselben Endwert erreicht ein Satz von 5 Prozent erst nach 48 Jahren.
- In den meisten praktischen Anwendungen genügt eine Aufzinsung im Halbquartal, im Quartal oder monatlich. Stetige Aufzinsung dient vor allem der Näherung und der Mathematik und ist im Financial Engineering weit verbreitet.
- Bei Festzinsanlagen sind 360 und 365 Kalendertage die gebräuchlichsten Jahreskonventionen; welche gilt, sagt der Zusammenhang oder der Branchenstandard. Handelstage sind etwa 252 im Jahr. Die tatsächliche Jahreslänge 365,25 wird fast nie verwendet.
- Treasury Bills werden auf Diskontbasis quotiert. Bei 3 Prozent und 300 Tagen ist der Diskont 3 Prozent mal 300/360 = 2,5 Prozent, der Preis 975 Dollar je 1.000 Dollar Nennwert. Die genäherte wahre Rendite ist (25/975) mal (365/300) = 3,12 Prozent. Die Näherung unterstellt jährliche Aufzinsung. Die äquivalente Anleiherendite rechnet die Regierung aufwendiger mit halbjährlicher Aufzinsung.
- Wer Monatsrenditen benutzt, erhält die durchschnittliche Jahresrendite als das Zwölffache der durchschnittlichen Monatsrendite.

## Voraussetzungen

- Externe Cashflows sind Vermögen, das dem Portfolio zufließt oder es verlässt.
- Dividenden und Zinszahlungen gelten nicht als externe Cashflows.
- Die Annualisierungsformel wird zunächst für ein Asset ohne Dividende angesetzt. Zahlt das Asset zwischen t−1 und t die Dividende Dt, die nicht in Pt enthalten ist, lauten die einfache Nettorendite Rt = (Pt + Dt)/Pt−1 − 1 und die stetig verzinste Rendite rt = ln(Pt + Dt) − ln(Pt−1).

## Anwendung im Trading

- Die lineare Mean-Reversion-Strategie auf dem CL-12-Monats-Kalenderspread erzielt vom 2. Januar 2008 bis zum 13. August 2012 eine ungehebelte annualisierte Rendite von 8,3 Prozent bei einer Sharpe Ratio von 1,3.
- Die übliche lineare Mean-Reversion-Strategie auf dem VX-Kalenderspread, mit dem Ratio als Signal und einem Lookback von 15 Tagen für gleitenden Durchschnitt und Standardabweichungen, erzielt vom 27. Oktober 2008 bis zum 23. April 2012 eine annualisierte Rendite von 17,7 Prozent bei einer Sharpe Ratio von 1,5.
- Dieselbe VX-Kalenderspread-Strategie schnitt vor Oktober 2008 deutlich schlechter ab.
- Die Bollinger-Band-ähnliche Mean-Reversion-Strategie auf dem stationären Portfolio aus ES und VX erzielt auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 eine annualisierte Rendite von 12,3 Prozent bei einer Sharpe Ratio von 1,4.
- Der Populationsparameter einer technischen Regel ist ihre erwartete Leistung über die unmittelbare praktische Zukunft. Gemessen wird sie in diesem Buch als annualisierte durchschnittliche Tagesrendite auf trendbereinigten, um null zentrierten Daten.

## Regeln und Kriterien

- Eine erwartete APR von 10 Prozent, die auf 1 Prozent statistisch signifikant ist, bedeutet hier: Unter 10.000 simulierten Preisreihen gleicher Länge und mit denselben ersten drei Momenten wie die historische Preisreihe erreichen nur 100 Reihen eine APR von mindestens 10 Prozent.
- Dieselbe Aussage bedeutet alternativ: Bei randomisierten Einstiegstagen erreicht nur eine von 100 Zufallspermutationen eine APR von mindestens 10 Prozent.
- Ein Buy-and-Hold in einem Marktindex ist für einen Timing-Dienst, der Long- und Short-Positionen eingeht, möglicherweise kein geeigneter Vergleichsmaßstab.
- Ein Maßstab, der die Nullhypothese für den Signifikanztest der Renditen von Long-Short-Signalen darstellt, ist ein Zufallssignal mit demselben Anteil von Long- und Short-Positionen.
- Renditen für Zeiträume unter einem Jahr zu annualisieren ist schlechte Performancepraxis. Anzunehmen, die im Jahr bisher erzielte Rendite halte für den Rest des Jahres an, ist unangebracht.
- Jede Lücke in der Performancehistorie, wie kurz auch immer, macht es unmöglich, die Lücke zu überbrücken und die Renditen zu kumulierten und damit annualisierten Renditen zu verketten. Einen Index für die Lücke einzusetzen ist nicht Best Practice.
- Die 72er-Regel gibt Paciolis Zusammenfassung von 1494 grob so wieder: Wer wissen will, in wie vielen Jahren ein Kapital bei gegebenem Jahresprozentsatz sich verdoppelt, wenn der Zins dem Kapital zugeschlagen wird, behält 72 im Sinn, teilt sie durch den Zins, und in so vielen Jahren ist das Kapital verdoppelt.

## Risiken und Grenzen

- Die interne Rendite, deren jährliche Form diese Gleichung löst, unterstellt eine einzige konstante Renditekraft über die ganze Messperiode. Die Annahme trifft selten zu, weil Anlagerenditen kaum konstant sind, und sie verhindert die Zerlegung der internen Rendite in Anlagekategorien.
- Log-Renditen sind mathematisch nützlich, in der Finanzpraxis aber weniger verbreitet als Prozentzahlen. Der Text hält prozentuale Renditen von 10.500 Prozent für kognitiv bedeutungslos und verlangt eine andere Skala. Die Näherung des Logarithmus gilt nur für Beträge der prozentualen Rendite unter 1, und in vielen Jahren verlieren Hunderte von Aktien 50 Prozent oder mehr, während Dutzende über 100 Prozent gewinnen.

## Beispiele

- Eine Strategie mit 30 Prozent annualisierter Backtest-Rendite, einer Sharpe Ratio von 0,3 und einer maximalen Drawdown-Dauer von zwei Jahren ist nicht konsistent. Die hohe Durchschnittsrendite kann ein Zufall sein und wiederholt sich live wahrscheinlich nicht.
- Eine Long-only-Strategie auf Rohöl-Futures rendierte 2007 mit 20 Prozent bei einer Sharpe Ratio von 1,5. Das Halten des Front-Month-Kontrakts brachte im selben Jahr 47 Prozent bei einer Sharpe Ratio von 1,7.
- Eine Strategie, die zu Jahresbeginn die zehn am niedrigsten bepreisten Aktien kauft und ein Jahr hält, zeigt für 2001 eine Backtest-Rendite von 388 Prozent.
- Eine Hochfrequenzstrategie auf den E-mini S&P 500 hat im Backtest 200 Prozent jährliche Durchschnittsrendite, eine Sharpe Ratio von 6 und eine durchschnittliche Haltedauer von 50 Sekunden.
- Die lineare Mean-Reversion-Strategie auf dem stationären Portfolio aus EWA, EWC und IGE erreicht eine annualisierte Rendite APR von 12,6 Prozent bei einer Sharpe Ratio von 1,4.
- Die Rendite einer Periode ist die P&L geteilt durch den Bruttomarktwert des Portfolios, also durch die Summe der absoluten Positionsmarktwerte.
- Der Paarhandel AUD.USD gegen CAD.USD mit Johansen-Eigenvektor hat, nach Ausschluss der ersten 250 Trainingstage, vom 18. Dezember 2009 bis 26. April 2012 eine APR von 11 Prozent.
- Dieselbe lineare Mean-Reversion auf dem fertigen Paar AUD.CAD mit Rollover-Zinsen hat eine APR von 6,2 Prozent; ohne Berücksichtigung der Rollover-Zinsen steigt die APR nur leicht auf 6,7 Prozent, obwohl der annualisierte durchschnittliche Rollover-Zins fast 5 Prozent ausmacht.
- Die lineare Mean-Reversion auf dem 12-Monats-Log-Kalender-Spread von CL hat vom 2. Januar 2008 bis 13. August 2012 eine ungehebelte APR von 8,3 Prozent.
- Die aufgeführten annualisierten Durchschnitte von Spot-Rendite α und Roll-Rendite γ sind für BR minus 2,7 und plus 10,8 Prozent, für Mais plus 2,8 und minus 12,8 Prozent, für CL plus 7,3 und minus 7,1 Prozent, für Kupfer plus 5,0 und plus 7,7 Prozent und für die zweijährige Treasury Note minus 0,0 und plus 3,2 Prozent.
- Bei BR, Mais und TU ist der Betrag der Roll-Rendite viel größer als der der Spot-Rendite; die annualisierte Roll-Rendite von Mais ist minus 12,8 Prozent gegenüber einer Spot-Rendite von 2,8 Prozent.
- Die durchschnittliche Roll-Rendite des VX-Future ist annualisiert sehr negativ, minus 50 Prozent (Simon und Campasano, 2012).
- Erb und Harvey berechnen für Heizöl eine annualisierte Roll-Rendite von 4,6 Prozent gegenüber einer Spot-Rendite von 0,93 Prozent, von Dezember 1982 bis Mai 2004.
- Die TU-Zeitreihen-Momentum-Strategie mit Lookback 250 und Haltedauer 25 erzielt vom 1. Juni 2004 bis zum 11. Mai 2012 eine annualisierte Rendite von 1,7 Prozent bei einer Sharpe Ratio von 1, gerechnet auf den Nominalwert von etwa 200.000 Dollar bei einer Margin von nur etwa 400 Dollar, mit einem maximalen Drawdown von 2,5 Prozent.
- In Tabelle 6.2 hat BR an der CME bei Lookback 100 und Haltedauer 10 eine annualisierte Rendite von 17,7 Prozent, eine Sharpe Ratio von 1,09 und einen maximalen Drawdown von minus 14,8 Prozent.
- Das überarbeitete TU-Signal auf der verzögerten Rollrendite mit einer Schwelle von 3 Prozent annualisierter Rollrendite erzielt vom 2. Januar 2009 bis zum 13. August 2012 eine annualisierte Rendite von 2,5 Prozent bei einer Sharpe Ratio von 2,1 und einem maximalen Drawdown von 1,1 Prozent.
- Die Kombination aus Mean-Reversion- und Momentum-Regel auf CL erzielt eine annualisierte Rendite von 12 Prozent bei einer Sharpe Ratio von 1,1.
- Long GLD und short GC erzielt vom 3. August 2007 bis zum 2. August 2010 eine annualisierte Rendite von 1,9 Prozent bei einem maximalen Drawdown von 0,8 Prozent; die Finanzierungskosten von GLD liegen nicht weit von 1,9 Prozent, sodass die Überschussrendite nahe null liegt.
- Die Rollrendite der Gold-Futures beträgt von Dezember 1982 bis Mai 2004 minus 4,9 Prozent annualisiert.
- Die Arbitrage short USO und long XLE bei Contango sowie long USO und short XLE bei Backwardation erzielt vom 26. April 2006 bis zum 9. April 2012 eine annualisierte Rendite von 16 Prozent bei einer Sharpe Ratio von etwa 1.
- Die VX-ES-Rollrendite-Strategie erzielt vom 29. Juli 2010 bis zum 7. Mai 2012 eine annualisierte Rendite von 6,9 Prozent bei einer Sharpe Ratio von 1; dieser Zeitraum wurde nicht zur Bestimmung der Hedge Ratio verwendet.
- Die vereinfachte querschnittliche Futures-Strategie erzielt vom 1. Juni 2005 bis zum 31. Dezember 2007 eine annualisierte Rendite von 18 Prozent bei einer Sharpe Ratio von 1,37 und vom 2. Januar 2008 bis zum 31. Dezember 2009 eine annualisierte Rendite von minus 33 Prozent.
- Beispiel 6.2 auf S&P-500-Aktien erzielt vom 15. Mai 2007 bis zum 31. Dezember 2007 eine annualisierte Rendite von 37 Prozent bei einer Sharpe Ratio von 4,1 und vom 2. Januar 2008 bis zum 31. Dezember 2009 eine annualisierte Rendite von minus 30 Prozent.
- Daniel und Moskowitz finden für dieselbe Aktienstrategie von 1947 bis 2007 eine annualisierte Durchschnittsrendite von 16,7 Prozent bei einer Sharpe Ratio von 0,83.
- Hafez und Xie erzielen mit RavenPack-Sentiment, je nach Zahl der Aktien, vor Transaktionskosten annualisierte Renditen von 52 bis 156 Prozent bei Sharpe Ratios von 3,9 bis 5,3.
- Das marktneutrale PRESSURE-Portfolio von Coval und Stafford erzielt vor Kosten etwa 17 Prozent annualisiert, das Front-Running der Fonds weitere 17 Prozent und die anschließende Mean Reversion weitere 7 Prozent, zusammen etwa 41 Prozent vor Transaktionskosten.
- Die Rollrendite von VX kann bis minus 50 Prozent annualisiert betragen, die von ES ist mit etwa 1 Prozent annualisiert unbedeutend.
- Die Regel TT-4-91 erzielte von November 1980 bis Juni 2005 auf trendbereinigten S&P-500-Daten eine annualisierte Rendite von 4,84 Prozent.
- Die erwartete Jahresrendite einer Regel ohne Vorhersagekraft ist auf trendbereinigten Daten null.
- Die mittlere Tagesrendite dieser Regel, die bei der Nullzentrierung von jedem Tagesertrag abgezogen wird, beträgt ungefähr 0,0192 Prozent.
- Im Beispiel einer traditionellen Signifikanzprüfung beträgt die Rendite der Regel plus 10 Prozent annualisiert.
- Die beste von 50 gebacktesteten Regeln erzielte eine annualisierte Rendite von plus 37 Prozent.
- Eine Leistungskennzahl, auf die ein Backtest verdichtet wird, ist die annualisierte Durchschnittsrendite.
- Nach den Langfristratings von Hulbert's Financial Digest vom Juli 2005 erzielte The Elliott Wave Financial Forecast mit Long- und Short-Signalen annualisierte Renditen von +1,1 Prozent über 5 Jahre, −28,2 Prozent über 10 Jahre, −25,9 Prozent über 15 Jahre und −18,2 Prozent über die Lebensdauer des Dienstes seit dem 31.12.1984.
- Für dieselben Zeiträume gibt Hulbert für den Dow Jones Wilshire 5000 mit reinvestierten Dividenden −1,3 Prozent über 5 Jahre, +10 Prozent über 10 Jahre und +10,7 Prozent über 15 Jahre an.
- Der adaptive Preisspread von USO gegen GLD, Lookback 20 Handelstage, erreicht mit linearer Mean-Reversion etwa 10,9 Prozent APR, obwohl GLD und USO nicht kointegriert sind.
- Dieselbe Strategie auf dem Logpreisspread erreicht 9 Prozent APR, noch vor den zusätzlichen Transaktionskosten des täglichen Rebalancings.
- Die Ratio USO/GLD als Signal der linearen Strategie hat eine negative APR.
- Bollinger-Bänder auf dem GLD-USO-Preisspread mit entryZscore 1 und exitZscore 0 erreichen 17,8 Prozent APR.
- Der Kalman-Filter auf EWA und EWC erreicht 26,2 Prozent APR.
- Die Backtests dieser Prototypstrategien enthalten keine Transaktionskosten.
- Buy-on-Gap auf Aktien des S&P 500 erzielt vom 11. Mai 2006 bis 24. April 2012 eine annualisierte Rendite von 8,7 Prozent bei einer Sharpe Ratio von 1,5.
- Das Short-Spiegelbild, Aktien die um eine Standardabweichung nach oben gappen und unter dem 20-Tage-Durchschnitt liegen, erzielt über denselben Zeitraum 46 Prozent annualisierte Rendite bei einer Sharpe Ratio von 1,27, mit steilerem Drawdown.
- Die Arbitrage eines Teilportfolios der SPY-Bestandteile gegen SPY erzielt vom 2. Januar 2008 bis 9. April 2012 eine annualisierte Rendite von 4,5 Prozent bei einer Sharpe Ratio von 1,3.
- Das lineare Long-Short-Modell auf dem S&P 500 erzielt vom 2. Januar 2007 bis 30. Dezember 2011 eine annualisierte Rendite von 13,7 Prozent bei einer Sharpe Ratio von 1,3. Auf einem Universum kleinerer Kapitalisierung sind die Renditen gewöhnlich höher.
- Dieselbe Strategie erreichte 2008, im Jahr der Lehman-Pleite, eine annualisierte Rendite von 30 Prozent und 2011, im Jahr der Herabstufung der USA und der griechischen Zahlungsausfälle, 11 Prozent.
- Die Intraday-Variante, Gewichte aus der Rendite vom vorigen Schluss zur Eröffnung und Glattstellung zum Schluss, erzielt über denselben Zeitraum 73 Prozent annualisierte Rendite bei einer Sharpe Ratio von 4,7. Transaktionskosten sind darin nicht enthalten.
- Das Paar AUD.USD gegen CAD.USD mit Johansen-Hedge-Ratio erzielt nach Ausschluss der ersten 250 Trainingstage vom 18. Dezember 2009 bis 26. April 2012 eine annualisierte Rendite von 11 Prozent bei einer Sharpe Ratio von 1,6.
- Dieselbe lineare Mean Reversion auf dem fertigen Paar AUD.CAD einschließlich Übernacht-Rollover erzielt 6,2 Prozent bei einer Sharpe Ratio von 0,54. Ohne Rollover steigen die Werte nur auf 6,7 Prozent und 0,58, obwohl der annualisierte durchschnittliche Rollover fast 5 Prozent ausmacht.
- Die lineare Mean Reversion auf dem 12-Monats-Kalenderspread von CL erzielt ungehebelt vom 2. Januar 2008 bis 13. August 2012 eine annualisierte Rendite von 8,3 Prozent bei einer Sharpe Ratio von 1,3.
- Im konstanten Renditemodell betragen die annualisierten Durchschnitte von Spot-Rendite und Rollrendite: brasilianischer Real −2,7 und 10,8 Prozent, Mais 2,8 und −12,8 Prozent, WTI-Rohöl 7,3 und −7,1 Prozent, Kupfer 5,0 und 7,7 Prozent, zweijährige US-Note −0,0 und 3,2 Prozent.
- Bei Real, Mais und der zweijährigen Note ist der Betrag der Rollrendite viel größer als der der Spot-Rendite. Die Rollrendite von CL in dieser Schätzung läuft vom 22. November 2004 bis 13. August 2012.
- Erb und Harvey berechnen für Heizöl von Dezember 1982 bis Mai 2004 eine annualisierte Rollrendite von 4,6 Prozent gegen eine Spot-Rendite von 0,93 Prozent.
- Die durchschnittliche Rollrendite des VX-Futures ist annualisiert −50 Prozent, und etwa drei Viertel der Zeit lag Contango vor (Simon und Campasano, 2012).
- Ist die monatliche Logrendite 4,46 Prozent, beträgt die zugehörige monatliche einfache Rendite 100[exp(4,46/100) − 1] = 4,56 Prozent. Die monatlichen Logrenditen 4,46 Prozent, −7,34 Prozent und 10,77 Prozent ergeben die Quartalslogrendite (4,46 − 7,34 + 10,77) Prozent = 7,89 Prozent.
- Die durchschnittliche jährliche einfache Bruttorendite des CRSP-Value-Weighted-Index ist das Produkt der 996 monatlichen Bruttofaktoren (1 plus Rt) von 1926 bis 2008, potenziert mit 12/996, minus 1, ungefähr 0,093, also etwa 9,3 Prozent pro Jahr.
- Das Produkt der monatlichen Bruttofaktoren beträgt 1592,953, und 1592,953 hoch (12/996) minus 1 ergibt 0,0929.
- Ein Dollar zu Beginn von 1926 wäre Ende 2008 etwa 1593 Dollar wert.
- Im Beispiel der Jahresrenditen 2003 10,5 Prozent, 2002 minus 5,6 Prozent, 2001 23,4 Prozent, 2000 minus 15,7 Prozent und 1999 8,9 Prozent ist die kumulierte Rendite (1,105 mal 0,944 mal 1,234 mal 0,843 mal 1,089) minus 1 = 18,2 Prozent.
- Das arithmetische Mittel dieser fünf Jahre ist 4,3 Prozent. Fünfmal mit sich selbst aufgezinst ergibt es 23,4 Prozent und liegt damit über der kumulierten Rendite von 18,2 Prozent.
- Die annualisierte Rendite desselben Beispiels ist 3,4 Prozent. Fünfmal aufgezinst bleibt die kumulierte Rendite bei 18,2 Prozent.
- Bei plus 20 Prozent und danach minus 20 Prozent wird aus 100 Pfund zuerst 120 Pfund und dann 96 Pfund. Das arithmetische Mittel ist 0 Prozent. Die annualisierte Rendite ist (1,2 mal 0,8) hoch 1/2 minus 1 = minus 2,02 Prozent und trifft aufgezinst den Endwert von 96 Pfund.
- Bei den Bruttorenditen 1,10, 1,05, 0,95 und 1,20 ist der terminale Faktor 1,3167. Das arithmetische Mittel 1,075 ergibt zur vierten Potenz 1,3355. Das geometrische Mittel ist 1,07123, die CAGR 0,07123, und diese vierte Potenz trifft 1,3167. Der Durchschnitt der prozentualen Renditen ist 0,075.
- Seit 1926 warf der durchschnittliche 30-Tage-Bill etwa 3 Prozent ab. Nach dem Kollaps 2007 hielt die Fed die Sätze extrem niedrig. 30-Tage-Bills warfen regelmäßig nur wenige Basispunkte ab, und an einigen Tagen wurden die Renditen negativ. Ein Basispunkt ist ein Hundertstel eines Prozents.
- 2012 lag eine Bill-Rendite bei nur etwa 20 Basispunkten. Auf 100.000 Dollar sind das 200 Dollar im Jahr, nach 36 Prozent Bundeseinkommensteuer 128 Dollar oder 0,128 Prozent.
- Elmira Gas zahlt seit 30 Jahren konstant 1 Dollar Dividende und soll das fortsetzen. Bei einem Kurs von 10 Dollar ist die Rendite 10 Prozent, und bei einer geforderten Rendite von 10 Prozent ist der Kurs 10 Dollar.
- Fällt die von den Anlegern geforderte Rendite auf Elmira auf 9 Prozent, steigt der Kurs auf 11,11 Dollar. Der Käufer zu 10 Dollar erhält die Dividende von 1 Dollar und einen Kursgewinn von 1,11 Dollar, der allein aus der Änderung des allgemeinen Zinsniveaus stammt und ebenso auf Elmira-Anleihen hätte entstehen können.
- Mrs. Ima Widow hält Grand Union Power fünf Jahre. Die Dividende ist 2 Dollar, der Kurs 23,375 Dollar, und bei einer erwarteten Rendite von 8 Prozent in fünf Jahren ist der Kurs dann 25 Dollar. Mit 12 Prozent kommt der Barwert auf 23,39 Dollar, die erwartete Rendite also auf etwa 12 Prozent.
- Hat Grand Union die Dividende gerade gezahlt, liegt der Kurs um 2 Dollar niedriger bei 21,375 Dollar, und der Barwert bei 12 Prozent ist 21,39 Dollar, die Rendite bleibt also etwa 12 Prozent.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 172–191 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-010-p172-p191|S. 172–191]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 229–248 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-013-p229-p248|S. 229–248]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 267–286 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-015-p267-p286|S. 267–286]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 305–324 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-017-p305-p324|S. 305–324]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 419–438 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-023-p419-p438|S. 419–438]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 476–495 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-026-p476-p495|S. 476–495]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-002-p020-p039|S. 20–39]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-004-p058-p077|S. 58–77]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-005-p077-p096|S. 77–96]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 248–267 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 324–343 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-018-p324-p343|S. 324–343]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 571–590 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-031-p571-p590|S. 571–590]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 590–609 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-032-p590-p609|S. 590–609]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 20–39 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-002-p020-p039|S. 20–39]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-003-p039-p058|S. 39–58]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 210–229 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-012-p210-p229|S. 210–229]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 305–324 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-017-p305-p324|S. 305–324]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 324–343 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-018-p324-p343|S. 324–343]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-004-p058-p077|S. 58–77]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 77–96 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-005-p077-p096|S. 77–96]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-016-p286-p305|S. 286–305]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 53–72 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-005-p053-p072|S. 53–72]]

## Verwandte Themen

- Einfache Renditen sind positiv verzerrt, stetig verzinste Renditen nicht. Der stetige Satz ist der natürliche Logarithmus der Wealth Ratio, r̃ = ln(1+r), und 1+r = e hoch r̃. Für 12 Prozent effektiv ist der stetige Satz ln(1,12) = 11,33 Prozent.
- Stetig verzinste Renditen sind additiv: ln(1+r) ist die Summe der ln(1+r_i). In der statistischen Analyse sollen sie verwendet werden, weil sie anders als einfache Renditen nicht positiv verzerrt sind.
- Für 12 Prozent effektiv genügt je Halbjahr 5,83 Prozent, denn 1,0583 mal 1,0583 = 1,12. Der nominale Halbjahressatz ist 5,83 Prozent mal 2 = 11,66 Prozent. Der nominale Monatssatz für 12 Prozent effektiv ist 11,39 Prozent. Über n Perioden ist die Effektivrendite (1 + r̃/n) hoch n minus 1, mit r̃ als Nominalrendite.
