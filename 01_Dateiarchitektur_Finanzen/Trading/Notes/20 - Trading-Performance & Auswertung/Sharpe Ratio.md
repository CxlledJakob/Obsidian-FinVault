---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Risikoadjustierte Kennzahlen"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Sharpe Ratio


## Kurzdefinition

- Die Sharpe Ratio einer Handelsregel ist der erwartete Gewinn dieser Regel geteilt durch die Standardabweichung des Gewinns.
- Sind die Überschussrenditen über den risikofreien Satz unabhängig, identisch verteilt und gaußsch, ist die Sharpe Ratio ihr Mittelwert geteilt durch ihre Standardabweichung.
- Die Sharpe Ratio einer Handelstrajektorie ist die über die Horizonte summierte erwartete Überschussrendite nach Transaktionskosten, geteilt durch die Wurzel der summierten quadratischen Formen ω′h Vh ωh.
- Die Sharpe Ratio ist die annualisierte durchschnittliche Rendite über dem risikofreien Satz, zum Beispiel 90-Tage-Schatzwechseln, geteilt durch die Standardabweichung der Renditen auf annualisierter Basis.
- Die Sharpe Ratio ist die Überschussrendite geteilt durch die Standardabweichung dieser Rendite, also die Belohnung je Risikoeinheit: (Rendite minus risikofreie Rendite) geteilt durch die Standardabweichung der Rendite.
- Den Tausch von Rendite und Volatilität drückt die Sharpe Ratio aus, die William Sharpe 1966 vorschlug: durchschnittliche Rendite geteilt durch die Standardabweichung der Renditen. Je größer die Ratio, desto günstiger der Tausch von Risiko, gemessen als Volatilität, und Ertrag.
- Bacon nennt die Sharpe Ratio Reward to Variability, die Belohnung im Verhältnis zur Variabilität.
- Die Sharpe Ratio ist der Sonderfall der Information Ratio für dollarneutrale Strategien, mit dem risikofreien Satz als Benchmark.
- Die meisten Trader nutzen die Sharpe Ratio auch bei direktionalen Strategien, weil der risikofreie Satz festliegt und der Vergleich leichter fällt als bei Information Ratios mit jeweils eigenem Marktindex.

## Kernaussagen

- Ein Backtest garantiert nicht einmal, dass dieselbe Sharpe Ratio erreicht würde, könnte man mit einem rückgerüsteten DeLorean in der Zeit zurückreisen, nach Bailey und López de Prado 2012.
- Die Sharpe Ratio des schließlich gewählten Ergebnisses ist um die Zahl der durchgeführten Versuche zu deflationieren, nach Bailey und López de Prado 2014b.
- Wird in der combinatorially symmetric cross-validation die Sharpe Ratio als Auswahlmetrik verwendet, wird angenommen, dass die Annahme unabhängig identisch normalverteilter Werte auf verschiedenen Schnitten der berichteten Performance hält.
- Die kombinatorische purged Cross-Validation berechnet je Pfad eine Sharpe Ratio und daraus eine empirische Verteilung.
- Auf einem Martingal ist die wahre Sharpe Ratio null.
- Der erwartete höchste Schätzwert über viele Versuche liegt trotzdem über null und wächst mit der Streuung der Schätzungen.
- Für eine große Versuchszahl ist der erwartete Höchstwert standardnormaler Größen höchstens die Quadratwurzel des Produkts aus zwei und dem natürlichen Logarithmus der Versuchszahl.
- Der erwartete beste Sharpe-Wert ist der erwartete Höchstwert einer standardnormalen Stichprobe mal der Standardabweichung der geschätzten Sharpe Ratios.
- Die Heatmaps zeigen die Sharpe Ratios vor einer Annualisierung.
- Die Positionsgröße ändert die Sharpe Ratio nicht, weil sie den Gewinn nur umskaliert.
- Nach der Vermutung gibt es zu einem diskreten Ornstein-Uhlenbeck-Preis genau eine Kombination aus Gewinnziel und Stop, die die Sharpe Ratio der Regel maximiert.
- Unter den gewünschten Eigenschaften der Wettrenditen steht eine hohe Sharpe Ratio.
- Ihr Zweck ist, die Fähigkeit einer Strategie oder eines Investors zu beurteilen.
- Weil Mittelwert und Standardabweichung meist unbekannt sind, bleibt die wahre Sharpe Ratio unsicher.
- Sharpe-Ratio-Berechnungen können deshalb erhebliche Schätzfehler enthalten.
- Die annualisierte Sharpe Ratio multipliziert den Wert mit der Quadratwurzel der mittleren Anzahl Renditen pro Jahr.
- Bei symmetrischer Auszahlung kürzt sich die Höhe von Gewinn und Verlust aus der Sharpe Ratio heraus.
- Bei symmetrischer Auszahlung ist die annualisierte Sharpe Ratio die Wurzel aus der Zahl der Wetten mal die t-Statistik der Trefferwahrscheinlichkeit unter der Nullhypothese, dass diese Wahrscheinlichkeit 0,5 beträgt.
- Schon eine Trefferwahrscheinlichkeit knapp über 0,5 kann bei genügend vielen Wetten eine hohe Sharpe Ratio erzeugen.
- Im Hochfrequenzhandel liegt die Trefferwahrscheinlichkeit nur knapp über 0,5, und der wirtschaftliche Hebel ist eine hohe Zahl von Wetten.
- Bei der symmetrischen Auszahlung ist die Sharpe Ratio eine Funktion der Precision.
- Das Auslassen einer Gelegenheit wird weder direkt belohnt noch direkt bestraft.
- Viele ausgelassene Gelegenheiten verkleinern die Zahl der Wetten und ziehen die Sharpe Ratio gegen null.
- SR[r] = (∑_{h=1}^{H} μ′h ωh − τh[ω]) / √(∑_{h=1}^{H} ω′h Vh ωh), wobei Vh die prognostizierte Kovarianzmatrix des Horizonts ist.
- Gesucht wird die Trajektorie, die diese Sharpe Ratio maximiert.
- Die Nebenbedingung verlangt, dass die absoluten Gewichte in jedem Horizont auf 1 summieren.
- Diese Nebenbedingung beschreibt eine volle Investition ohne Leverage.
- Die Aufgabe sucht ein globales dynamisches Optimum und unterscheidet sich damit vom statischen Optimum der Mean-Variance-Optimierung.
- Die Halbwertszeit der Mean Reversion ist ein guter Prädiktor für die Profitabilität oder die Sharpe Ratio einer Mean-Reversion-Strategie auf dieser Preisreihe.
- Eine kurze Zeitskala erhöht die Zahl der Trades pro Jahr und damit die statistische Sicherheit und die Sharpe Ratio in Backtest und Live-Handel.
- Ist die Wahrscheinlichkeit eines tieferen Einbruchs nicht konstant, liefert Scaling-in voraussichtlich eine bessere realisierte Sharpe Ratio, auch wenn es den erwarteten Gewinn nicht erhöht.
- Die lineare Strategie dient dazu zu prüfen, ob erwartete Rendite oder Sharpe Ratio der Mean-Reversion-Strategie gut genug sind, und ist dafür fast frei von Data-Snooping-Bias.
- Aus Handelssicht sind möglichst kurze Haltedauern vorzuziehen, weil sie die besten Sharpe Ratios erzeugen.
- Weniger unabhängige Handelssignale führen zu einer niedrigeren Sharpe Ratio, und tägliches Rebalancing macht lange Momentum-Signale nicht unabhängiger.
- Profitable Momentum-Strategien haben tendenziell niedrigere Sharpe Ratios als Mean-Reversal-Strategien.
- Momentum-Strategien zu einem Portfolio aus Mean-Reversion-Strategien hinzuzufügen ergibt höhere Sharpe Ratios und kleinere Drawdowns als jeder Strategietyp allein.
- Die Sharpe Ratio ist ein mögliches Performancemaß neben dem Profit Factor und der mittleren Rendite geteilt durch den Ulcer Index. Ihre Stichprobenverteilung unterscheidet sich von der Stichprobenverteilung des Mittelwerts.
- Die Sharpe Ratio ist eine Verhältniszahl und kann einen lang gezogenen rechten Schwanz haben. Die Verfahren dieses Buches für die Stichprobenverteilung des Mittelwerts können dafür nur begrenzt taugen.
- Der Logarithmus des Verhältnisses verkürzt den rechten Schwanz und mildert diese Grenze.
- Unter den Bedingungen der Regelbewertung tendiert die Stichprobenverteilung des Mittelwerts zur Normalform. Andere Stichprobenstatistiken wie Verhältnisse können ausgeprägt nichtnormal sein.
- Die risikoadjustierte Überschussrendite oder Sharpe Ratio des MLM-Index und der anderen Anlageklassen ist in Abbildung 7.14 gezeigt.
- Der Trendfolger verdient eine Risikoprämie, die etwas besser ist als die der Benchmarks der anderen Anlageklassen.
- Lars Kestner vergleicht die Performance von Trendfolge-Systemen für ein Futures-Portfolio und ein Aktienportfolio. Die Futures sind 29 Rohstoffe in 8 verschiedenen Sektoren, die Aktien 31 Large Caps in 9 Branchen plus 3 Aktienindizes.
- Die risikoadjustierte Performance, die Sharpe Ratio, wird für 5 verschiedene Trendfolge-Systeme über den Zeitraum vom 1. Januar 1990 bis zum 31. Dezember 2001 berechnet.
- Der Vergleich prüft die These, Futures-Trendfolger verdienten eine Risikoprämie, die Trendfolgern in Aktien nicht offensteht, weil diese keinen Risikotransfer leisten.
- Die über die fünf Trendfolge-Systeme gemittelte Sharpe Ratio in Futures betrug 0,604 gegen 0,046 in Aktien.
- Die Futures umfassen 29 Rohstoffe in 8 verschiedenen Sektoren. Die Aktien sind 31 Large-Cap-Aktien in 9 verschiedenen Branchen plus 3 Aktienindizes.
- Abbildung 7.15 zeigt die risikoadjustierten Renditen der Trendfolge in Futures gegen Aktien.
- Diese Ergebnisse stützen die Vorstellung, dass Futures-Trendfolger eine Risikoprämie verdienen, die Trendfolgern in Aktien nicht zur Verfügung steht.
- Der MLM-Index liefert einige Evidenz, dass die Futures-Märkte eine Entschädigung in Form systematischer Preisbewegungen bieten. Wäre eine Risikotransfer-Prämie die gültige Erklärung, sollte Trendfolge in Aktien nicht so lohnend sein wie an den Rohstoff-Futures, weil ein Aktien-Trendfolger keine Risikotransfer-Leistung erbringt.
- Ob die erwartete Rendite oder die Sharpe Ratio einer Mean-Reversion-Strategie ausreicht, ist das Ziel der Vorprüfung. Halbwertszeit und Stationaritätstests haben dafür gewöhnlich höhere statistische Signifikanz als der direkte Backtest, weil sie jeden Bar nutzen und nicht nur die wenigen Roundtrips.
- Eine kurze Zeitskala erhöht die Zahl der Trades pro Jahr und damit die Sharpe Ratio von Backtest und Live-Handel sowie die zusammengesetzte Rendite.
- Die lineare Strategie auf EWA, EWC und IGE hat eine Sharpe Ratio von 1,4 bei einer APR von 12,6 Prozent.
- Ist die Wahrscheinlichkeit einer weiteren Abweichung nicht konstant, kann Scaling-in eine bessere realisierte Sharpe Ratio erreichen als all-in, auch wenn der erwartete Gewinn im Modell mit konstantem p niedriger ist.
- Die lineare Mean Reversion auf dem 12-Monats-Kalenderspread von CL hat vom 2. Januar 2008 bis zum 13. August 2012 eine Sharpe Ratio von 1,3 bei ungehebelter annualisierter Rendite von 8,3 Prozent.
- Die lineare Ratio-Strategie auf dem VX-Kalenderspread hat vom 27. Oktober 2008 bis zum 23. April 2012 eine Sharpe Ratio von 1,5 bei 17,7 Prozent annualisierter Rendite.
- Die Bollinger-ähnliche ES-VX-Strategie hat auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 eine Sharpe Ratio von 1,4 bei 12,3 Prozent annualisierter Rendite.
- Profitable Momentum-Strategien haben in der Erfahrung des Autors tendenziell niedrigere Sharpe Ratios als Mean-Reversion-Strategien, und profitable Momentum-Strategien sind schwerer zu bauen.
- Lange Lookbacks und Haltedauern erzeugen wenige unabhängige Signale und damit eine niedrigere Sharpe Ratio; tägliches Rebalancing macht diese Signale nicht unabhängiger.
- Das lineare Mean-Reversion-Modell für S&P-500-Aktien hält weniger als einen Tag und hat eine Sharpe Ratio von 4,7; die entgegengesetzte querschnittliche Momentum-Strategie hält 25 Tage und brach in der Finanzkrise ein.
- Kurze Haltedauern erzeugen tendenziell die besten Sharpe Ratios.
- TU vom 1. Juni 2004 bis 11. Mai 2012: der Text nennt eine Sharpe Ratio von 1, Tabelle 6.2 weist 1,04 aus, bei 1,7 Prozent annualisierter Rendite.
- Die Rollrendite-Variante auf TU hat vom 2. Januar 2009 bis 13. August 2012 eine Sharpe Ratio von 2,1 bei 2,5 Prozent annualisierter Rendite.
- Tabelle 6.2: BR hat eine Sharpe Ratio von 1,09 bei 17,7 Prozent annualisiert, HG 1,05 bei 18,0 Prozent.
- Die CL-Kombination aus Mean Reversion und Momentum hat eine Sharpe Ratio von 1,1 bei 12 Prozent annualisiert.
- XLE gegen USO hat eine Sharpe Ratio von etwa 1 bei 16 Prozent annualisiert; die VX-ES-Rollrendite-Strategie hat eine Sharpe Ratio von 1 bei 6,9 Prozent.
- Das querschnittliche Futures-Ranking hat bis Ende 2007 eine Sharpe Ratio von 1,37; Beispiel 6.2 auf Aktien hat bis Ende 2007 eine Sharpe Ratio von 4,1, Daniel und Moskowitz über 1947 bis 2007 eine von 0,83.
- Hafez und Xie berichten vor Kosten Sharpe Ratios von 3,9 bis 5,3.
- Der S&P DTI hat von Januar 1988 bis Dezember 2010 eine Sharpe Ratio von 1,3, der S&P 500 im selben Zeitraum 0,61.
- Momentum-Strategien zusätzlich zu einem Portfolio aus Mean-Reversion-Strategien erzeugen höhere Sharpe Ratios und kleinere Drawdowns als jeder Typ für sich.
- Lange Haltedauern bei Interday-Momentum erzeugen niedrigere Sharpe Ratios, weil unabhängige Handelssignale selten sind.
- Die Opening-Gap-Strategie auf FSTX hat vom 16. Juli 2004 bis 17. Mai 2012 eine Sharpe Ratio von 1,4 bei 13 Prozent APR.
- Dieselbe Strategie auf GBPUSD hat vom 23. Juli 2007 bis 20. Februar 2012 eine Sharpe Ratio von 1,3 bei 7,2 Prozent APR.
- Die PEAD-Strategie auf S&P-500-Aktien hat vom 3. Januar 2011 bis 24. April 2012 eine Sharpe Ratio von 1,5 bei 6,7 Prozent APR.
- Die DRN-Strategie hat vom 12. Oktober 2011 bis 25. Oktober 2012 eine Sharpe Ratio von 1,8 bei 15 Prozent APR.
- In den dismal years betrug die Sharpe Ratio 0,20 für Value und Momentum, 0,14 für nur Value, 0,69 für nur Momentum und −0,01 für Buy-and-hold.
- Die zugehörigen Standardabweichungen lagen bei 12,6, 12,8, 5,5 und 14,7. Reines Momentum verband die höchste Sharpe Ratio mit der niedrigsten Streuung.
- Eine höhere Sharpe Ratio zeigt eine bessere risikobereinigte Rendite, und ein Wert von 1,0 oder mehr ist sehr gut.
- Ilmanen (2011) nennt eine typische Sharpe Ratio von 0 bis 0,5 für ein einzelnes Asset mit einer Trendfolgestrategie und von 0,5 bis 1,0 für ein Portfolio von Assets.
- Die Sharpe Ratio ist eng mit der t-Statistik verwandt, mit der die statistische Signifikanz von Renditedifferenzen gemessen wird.
- Rangfolgen nach Sharpe Ratios können irreführen, wenn sie nicht um serielle Korrelation bereinigt sind.
- Unterschiede von Sharpe Ratios zu vergleichen ist wegen der additiven Natur des Varianzfehlers weniger genau, als die Sharpe Ratios von Differenzen zu vergleichen.
- Die Sharpe Ratio bestraft Abwärtsrisiko und Aufwärtspotenzial gleich.
- Die Sortino Ratio, die nur die Volatilität unter dem Mittel nutzt, verwirft die Information des rechten Tails.
- Intern wird eine schiefeadjustierte Sharpe Ratio bevorzugt; im Buch wird die Standard-Sharpe-Ratio verwendet, weil sie vertrauter ist.
- Über alle Märkte lag die annualisierte Sharpe Ratio des absoluten Momentums nach Moskowitz et al. über 1, rund das 2,5-Fache der Sharpe Ratio derselben Märkte ohne Momentum.
- Nach Kosten und einer Gebühr von 2 und 20 erreichte absolutes Momentum bei Hurst, Ooi und Pedersen eine Sharpe Ratio von 1.
- Über 86 Jahre lag die Sharpe Ratio der Long-only-Momentum-Überschussrendite bei 0,62, die von Value bei 0,47 und die von Small Size bei 0,44.
- GEM hat über 1974 bis 2013 eine Sharpe Ratio von 0,87.
- Gegenüber dem ACWI vervierfacht sich die Sharpe Ratio.
- In jeder der vier Dekaden lag die Sharpe Ratio von GEM über der des ACWI.
- Absolutes Momentum ist gegenüber relativem Momentum auf risikobereinigter Basis überlegen, unter anderem wegen der höheren Sharpe Ratio.
- Alle GEM-Lookbacks von 3 bis 12 Monaten sind dem ACWI bei der Sharpe Ratio überlegen.
- Im Rendite-Volatilitäts-Bild hat GEM das beste Chance-Risiko-Profil von GEM, absolutem Momentum, relativem Momentum und dem ACWI.
- Global Balanced Momentum hat gegenüber dem traditionellen 60/40-Aktien-Anleihe-Portfolio die doppelte Sharpe Ratio, bei nur halb so großem Maximum Drawdown, Vergleich 1974 bis 2013.
- Tabelle B.1 zeigt Sharpe Ratios für Formationsperioden von 2 bis 18 Monaten. Die besten Ergebnisse clustern bei 12 Monaten. Die Reihe läuft von Juli 1974 bis Dezember 2012, High Yield erst ab Juli 1983.
- Zur Kontrolle werden die Daten in Teilproben zerlegt und je Asset und Jahrzehnt von 1974 bis 2012 die Formationsperiode mit der höchsten Sharpe Ratio gesucht, einschließlich der Längen, die bis auf zwei Prozentpunkte heranreichen.
- Jedes geprüfte Asset hat von 1974 bis 2012 mit zwölfmonatigem absolutem Momentum eine höhere Sharpe Ratio als ohne dieses Overlay, zugleich einen niedrigeren Maximum Drawdown und einen höheren Anteil profitabler Monate.
- Abbildung B.2 stellt die Sharpe Ratios und den Anteil profitabler Monate dieser Assets mit und ohne zwölfmonatiges absolutes Momentum gegenüber.
- Die Sharpe Ratio beruht auf denselben Annahmen wie die übliche Portfoliotheorie: normalverteilte Portfoliorenditen oder eine quadratische Nutzenfunktion.
- Quadratischer Nutzen impliziert unrealistisch steigende absolute Risikoaversion, also mehr Risikoaversion bei steigendem Vermögen.
- Nimmt man den MSCI World ex-U.S. statt des ACWI ex-U.S., beträgt die Sharpe Ratio 0,84, bei einer durchschnittlichen Jahresrendite von 17,0, einer Standardabweichung von 12,54 und einem maximalen Drawdown von −22,72.
- DeMiguel, Garlappi und Uppal (2009) finden bei 14 Out-of-Sample-Allokationsmodellen auf sieben Datensätzen keines mit höherer Sharpe Ratio oder höherem Certainty Equivalent als die Gleichgewichtung.
- Der Barclays Global Macro Index erreichte von 2002 bis 2012 annualisiert 10 Prozent, der S&P 500 im selben Zeitraum 2 Prozent.
- Der Barclays Global Macro Index hatte über 2002 bis 2012 eine niedrigere annualisierte Volatilität als der S&P 500.
- Global Macro hat dadurch eine höhere Sharpe Ratio als andere Hedgefonds-Strategien, mit höheren Renditen und niedrigerer Volatilität.
- Abbildung 1.1 zeigt die Outperformance des Dow Jones Credit Suisse Global Macro Hedge Fund Index gegenüber dem S&P 500.
- Neben der absoluten Rendite ist die Sharpe Ratio das meistgenutzte Renditemaß.
- Sie passt alle Renditen um die Volatilität von Auf- und von Abwärtstagen an. Bei gleichen Renditen ist niedrigere Volatilität und damit eine höhere Sharpe Ratio vorzuziehen.
- Das größte Problem der Sharpe Ratio ist, dass sie eine Normalverteilung annimmt.
- Die Backtests systematischer Modelle zielen darauf, die Sharpe Ratio zu maximieren und die Drawdowns zu minimieren.
- Die Gewichte von Value, Trend, Carry und Fundamentals werden so gesucht, dass die maximalen Drawdowns sinken und die Sharpe Ratios steigen.
- Die Faktoren sollen ex ante die höchste mögliche Sharpe und den niedrigsten Drawdown liefern.
- Ein neuer Faktor, dessen Sharpe unter der des aktuellen Modells liegt, ist schwer hinzuzufügen.
- Erb und Harvey messen von Dezember 1982 bis Mai 2004 eine Sharpe Ratio von 0,55 für Long der vier besten und Short der vier schlechtesten Rohstoffe des Vorjahres; Diversifikation der Trendfolge erhöhte die Sharpe.
- Risikoprämien liefern zusätzliche Überschussrendite mit positiver erwarteter Sharpe, neben liquiden und skalierbaren Strategien und leicht identifizierbaren Risiken.
- Die Diversifikation der Efficient Frontier kann das Risiko senken und die Sharpe Ratio erhöhen.
- Risk Parity hat über die Zeit bessere Renditen gegenüber einer Assetklasse gezeigt als Standardallokationen.
- Backtests einer Ausweitung über Aktien und Festzins hinaus, mit dynamischer Positionsverschiebung und fester Volatilität, können die Sharpe Ratios maximieren.
- Das Ziel beim Aufbau der systematischen Strategie ist die höchste Sharpe Ratio bei kontrolliertem Drawdown.
- Die Renditen für die Sharpe Ratio werden manchmal als Überschuss über eine Benchmark ausgedrückt, etwa ein risikofreies Treasury-Papier.
- Portfoliomanager 1 hat die Jahresrenditen plus 19, minus 14, plus 27, minus 9 und plus 22 Prozent. Durchschnitt plus 9 Prozent, Fünfjahresergebnis plus 44,29 Prozent, Standardabweichung plus 17,01 Prozent, Sharpe Ratio 0,5291.
- Portfoliomanager 4 erzielt in jedem der fünf Jahre genau plus 8 Prozent. Er hat den niedrigsten Durchschnitt und mit plus 46,93 Prozent das höchste Fünfjahresergebnis, bei einer Standardabweichung von 0. Die Tabelle weist für ihn keine Sharpe Ratio aus.
- Manager 3 hat die höchste Durchschnittsrendite und das schwächste Fünfjahresergebnis. Manager 1 liegt mit plus 44,29 Prozent um 11 Prozent über den plus 33,20 Prozent von Manager 3. Die höhere Volatilität drückte die Gesamtrendite.
- Anleger gelten als risikoavers: bei gleicher Rendite ziehen sie das Portfolio mit dem geringeren Risiko vor und übernehmen zusätzliches Risiko nur gegen höhere Rendite. Die Sharpe Ratio vergleicht Portfolios, deren Rendite und deren Risiko sich zugleich unterscheiden.
- Hedgefonds-Stile sind überwiegend auf asymmetrische Renditen angelegt: Variabilität auf der Oberseite, nicht auf der Unterseite. Daraus entsteht eine erweiterte Familie risikobereinigter Maße für Anleger, die absolute und nicht relative Renditen suchen.
- Die Adjusted Sharpe Ratio von Pézier und White (2006) ist die Sharpe Ratio mal [1 plus (S geteilt durch 6) mal SR minus ((K minus 3) geteilt durch 24) mal SR zum Quadrat] und bestraft negative Schiefe und Exzess-Kurtosis.
- Die Conditional Sharpe Ratio ist (rP minus rF) geteilt durch den Conditional VaR. Ist der Expected Shortfall das Hauptanliegen, ist sie der Reward-to-VaR-Ratio vorzuziehen.
- Die Modified Sharpe Ratio ist (rP minus rF) geteilt durch den modifizierten VaR, der für Schiefe und Kurtosis angepasst ist.
- Die Omega-Sharpe-Ratio ist Omega minus 1 und erzeugt dieselbe Rangfolge wie die Omega Ratio.
- Die Sharpe-Omega-Ratio ist der Spezialfall Kappa K1 nach Kaplan und Knowles (2004).
- Die Reward-to-VaR-Ratio ist eine Sharpe-artige Kennzahl, in der die VaR-Ratio die Standardabweichung als Risikomaß im Nenner ersetzt.
- Im Merton-Modell ist der Korrekturterm (μ − r)/σ die Sharpe Ratio des Firmenwerts V und ein gängiges Maß der Risikoprämie, die die Firma verdient.
- Die physische Ausfallwahrscheinlichkeit über [0, T] ist Φ von (ln F − ln V0 − (μ − ½σ²)T) geteilt durch σ√T; die risikoneutrale ersetzt die Drift μ durch den ausfallfreien Kurzfristzins r.
- Daraus folgt die Übergangsformel q̄ = Φ(Φ hoch −1 von p̄ plus (μ − r)/σ mal √T).
- Beim Übergang vom physischen zum risikoneutralen Maß wird in Firmenwertmodellen wie dem Merton-Modell die Drift des Asset-Wert-Prozesses von einem beliebigen μ auf den ausfallfreien Kurzfristzins r geändert.
- Eine höhere Sharpe Ratio erlaubt höheren Hebel; am Ende zählt die gehebelte Rendite, nicht die nominale Rendite.
- Die Ansicht, eine höhere nominale Rendite sei einer hohen Sharpe Ratio vorzuziehen, ist falsch.
- Maximales langfristiges Wachstum liefert die Strategie mit der maximalen Sharpe Ratio, sofern genug Hebel zugänglich ist.
- Dafür ist eine sehr kurze Haltedauer mit kleiner Jahresrendite und sehr hoher Sharpe Ratio einer langen Haltedauer mit hoher Jahresrendite und niedrigerer Sharpe Ratio vorzuziehen; Schranken sind Steuern und die Margin-Aufnahme.
- Sharpe Ratio und Drawdown sind hier die zwei wichtigsten Vergleichsmaße. Sie vermeiden die meisten Probleme der Rendite, die vom Nenner abhängen: eine oder beide Kapitalseiten, Kontokapital oder Marktwert, und bei täglich wechselndem Kapital ein gleitender Durchschnitt oder der Wert am Tages- oder Monatsende.
- Bei optimalem Kelly-Hebel ist die maximale zusammengesetzte Wachstumsrate g = r + S hoch 2 / 2. S ist die Sharpe Ratio des Portfolios. Ein höheres S hebt das maximale Wachstum des Eigenkapitals, sofern dieser Hebel genutzt wird.
- Für ein Portfolio aus mehreren Strategien ist S die Wurzel aus F* transponiert C F*, und g(F*) = r + F* transponiert C F* / 2.
- Die Sharpe Ratio hängt von der Zeitskala ab. Der Kelly-Hebel f ist von der Zeitskala unabhängig, sodass Annualisieren von Rendite und Standardabweichung f nicht ändert.
- Ist eine hohe Sharpe Ratio das Ziel, und das soll sie nach Kapitel 6 sein, dann soll man mit hoher Frequenz handeln statt Aktien über Nacht zu halten.
- Nach dem Gesetz der großen Zahlen ist die prozentuale Abweichung von der mittleren Rendite umso kleiner, je mehr Wetten man platziert. Im Hochfrequenzhandel sind Hunderte, wenn nicht Tausende Wetten an einem Tag möglich.
- Ist die Strategie tragfähig und hat sie eine positive mittlere Rendite, ist die Abweichung von Tag zu Tag von dieser Rendite dann minimal.
- Mit dieser hohen Sharpe Ratio lässt sich der Hebel viel höher setzen als bei längerfristigen Strategien, und die Eigenkapitalrendite steigt oft auf extreme Niveaus.
- Das Gesetz der großen Zahlen erklärt nicht, warum eine bestimmte Hochfrequenzstrategie überhaupt eine positive mittlere Rendite hat. So viele solcher Strategien wie Fondsmanager gibt es, mean-reverting und trendfolgend, Paarhandel und direktional.
- Der Backtest der Jahr-für-Jahr-Saisonstrategie gibt eine Sharpe Ratio von minus 0,1055 bei einer durchschnittlichen Jahresrendite von minus 0,9167 aus.
- Bei Kelly-Hebel ist die langfristige zusammengesetzte Wachstumsrate proportional zum Quadrat der Sharpe Ratio und nicht zur durchschnittlichen Rendite.
- Bei gleicher Durchschnittsrendite ist das Portfolio mit kleinerem Risiko vorzuziehen. Niedrig-Beta-Portfolios haben empirisch im Allgemeinen geringeres Risiko und damit eine höhere Sharpe Ratio.
- Hochfrequenzstrategien stützen ihre hohen Sharpe Ratios auf das Gesetz der großen Zahlen.
- Wegen dieser hohen Sharpe Ratios erzeugen sie typischerweise das höchste langfristige zusammengesetzte Wachstum.
- Qian will mit 23 zu 77 und einem Hebel von 1,8 eine höhere Sharpe Ratio erreichen und dabei das Risiko einer 60-zu-40-Aufteilung auf Aktien und Anleihen halten.
- Eine hohe Sharpe Ratio mit einem Konto von 100.000 Dollar zu erzielen ist weit leichter als mit einem Konto von 100 Millionen Dollar.
- Das ist der Schlüssel zu der Frage, wie ein unabhängiger Händler mit unbedeutendem Eigenkapital und minimaler Infrastruktur eine hohe Sharpe Ratio handelt, während Firmen mit Star-Teams spektakulär scheitern.
- Kapazität ist der Eigenkapitalbetrag, auf dem eine Strategie noch gute Renditen erzeugt. Viele einfache profitable Strategien funktionieren nur bei niedriger Kapazität und wären für Hedgefonds ungeeignet.
- Jeder institutionelle Zwang senkt tendenziell die Rendite einer Strategie, wenn nicht auch ihre Sharpe Ratio.
- Strategien mit längerer Haltedauer haben typischerweise niedrigere Sharpe Ratios, vergrößern die Kapazität aber enorm.
- Viele unabhängige Händler, die der Autor kennt, machen kleine, stetige, wachsende Gewinne und haben die Phasen, in denen große Fonds Milliarden verloren, nicht nur überlebt, sondern darin floriert.

## Funktionsweise

- K Kapitaleinheiten werden auf N Assets verteilt, wobei K größer als N angenommen wird.
- Die Zahl der nichtnegativen ganzzahligen Lösungen von x1 + … + xN = K ist der Binomialkoeffizient (K + N − 1) über (N − 1).
- Bei sechs Kapitaleinheiten und drei Assets gelten (1, 2, 3) und (3, 2, 1) als verschiedene Allokationen.
- Zu jedem Vektor absoluter Gewichte werden 2^N vorzeichenbehaftete Gewichtungsvektoren gebildet.
- Die Menge der Trajektorien ist das kartesische Produkt dieser Gewichtungsvektoren über H Horizonte.
- Für jede Trajektorie werden zuerst die Transaktionskosten und danach die Sharpe Ratio berechnet.
- Behalten wird die Trajektorie mit der höchsten Sharpe Ratio.
- Das Verfahren bestimmt die global optimale Trajektorie, ohne konvexe Optimierung zu verwenden.
- Eine Lösung wird auch gefunden, wenn die Kovarianzmatrizen schlecht konditioniert sind.
- Für jede Strategie wird die Überschussrendite gebraucht, weil die Sharpe Ratio der Durchschnitt der Überschussrenditen geteilt durch deren Standardabweichung ist, geeignet annualisiert.
- Die Überschussrendite ist die Rendite der gehaltenen Positionen minus die Finanzierungskosten dieser Positionen.
- Bei reinen Intraday-Positionen sind die Finanzierungskosten null.
- Bei einem long-short-dollarneutralen Aktienportfolio können die Finanzierungskosten nahe null gesetzt werden, auch wenn der Habenzins gewöhnlich etwas kleiner ist als der Betrag des Sollzinses.
- Bei Futures sind die Finanzierungskosten null, weil Futures Kontrakte sind und keine Assets, die Cash zur Finanzierung brauchen; die Margin-Kasse wird nicht gezählt, weil dieses Cash auf dem Konto Zinsen erwirtschaftet.
- Bei Währungs-Crosses können die Finanzierungskosten ebenfalls null gesetzt werden, wenn der Rollover-Zins zur prozentualen Änderung des Cross addiert wird.
- Im gaußschen Hypothesentest ist die Teststatistik die tägliche Sharpe Ratio mal der Wurzel der Zahl der Tage, also Mittelwert der Tagesrenditen geteilt durch ihre Standardabweichung mal dieser Wurzel.
- Kritische Werte dieser Größe sind 1,282 bei p gleich 0,10, 1,645 bei 0,05, 2,326 bei 0,01 und 3,091 bei 0,001.
- Eine hohe Sharpe Ratio macht es leicht, die Null einer wahren Durchschnittsrendite von null zu verwerfen.
- Die Sharpe Ratio ist der Durchschnitt der Überschussrendite geteilt durch die Standardabweichung der Überschussrenditen, passend annualisiert. Die Überschussrendite ist die Rendite der gehaltenen Positionen minus ihre Finanzierungskosten.
- Bei reinen Intraday-Positionen sind die Finanzierungskosten null. Bei einem dollarneutralen Long-Short-Aktienportfolio liegen sie nahe null, auch wenn der Habenzins meist etwas unter dem Betrag des Sollzinses liegt.
- Bei Futures sind die Finanzierungskosten null, weil es Kontrakte und keine zu finanzierenden Assets sind. Die Margin wird nicht abgezogen, weil das Cash auf dem Konto Zinsen trägt.
- Bei Kreuzkursen sind sie null, sobald der Rollover in die Rendite eingeht, als log(1 + Zins der Basis) minus log(1 + Zins der Kurswährung) zusätzlich zur Log-Preisänderung.
- Das Fünfjahresergebnis ist das Produkt der Jahresfaktoren. Bei Manager 1 ist 1,19 mal 0,86 mal 1,27 mal 0,91 mal 1,22 gleich 1,4429. Bei Manager 2 ist 1,25 mal 0,80 mal 0,77 mal 1,44 mal 1,24 gleich 1,3749. Bei Manager 3 ist 1,35 mal 1,15 mal 0,65 mal 1,65 mal 0,80 gleich 1,3320.
- In der Grafik ist die Rendite die senkrechte und das Risiko die waagerechte Achse. Eine Gerade läuft vom risikofreien Satz auf der senkrechten Achse zum Punkt aus annualisierter Rendite und annualisierter Variabilität des Portfolios. Die Steigung dieser Geraden ist die Sharpe Ratio.
- Je steiler die Steigung, desto weiter liegt das Portfolio im linken oberen Quadranten aus hoher Rendite und niedrigem Risiko.
- Im Rendite-Risiko-Diagramm ist die Sharpe Ratio die Steigung der Geraden vom risikofreien Satz durch das Portfolio. Je steiler die Gerade, desto weiter liegt das Portfolio im Quadranten hoher Rendite und niedrigen Risikos.
- Für den Vergleich aller Portfolios ist derselbe risikofreie Satz zu verwenden. Diese Rendite ist ohne Variabilität erreichbar.
- M² ist die Rendite eines Portfolios mit derselben Sharpe Ratio, aber beim Risiko der Benchmark: rP plus Sharpe Ratio mal (σM minus σP). Gleichwertig ist (rP minus rF) mal σM geteilt durch σP plus rF.
- M² trägt den Namen, weil Leah Modigliani (1997) und ihr Großvater Franco Modigliani das Maß vorgeschlagen haben.
- Die arithmetische M²-Überschussrendite ist M² minus Benchmarkrendite. Bacon bevorzugt die geometrische Form (1 plus M²) geteilt durch (1 plus b) minus 1.
- Die Differential Return passt die Benchmarkrendite an das Risiko des Portfolios an: rP minus [rF plus (b minus rF) mal σP geteilt durch σM].
- M²-Überschussrendite und Differential Return desselben Portfolios weichen voneinander ab, weil die Sharpe-Geraden von Portfolio und Benchmark auseinanderlaufen.
- GH1 von Graham und Harvey (1997) entspricht der Differential Return auf einer Effizienzgrenze aus Benchmark und risikofreiem Satz. Die Variabilität des risikofreien Satzes ist dabei nicht notwendig null.
- GH2 entspricht M²: steigende Gewichte der tatsächlichen Portfoliorendite werden mit sinkenden Gewichten des risikofreien Satzes kombiniert und beim Risiko der Benchmark gemessen.
- Sharpe (1966) schlägt eine Reward-to-Variability-Ratio vor, verwandt mit der Steigung der Capital Market Line: (µi minus reiner Zins) geteilt durch σi.
- Sharpe berechnet die Steigung der Borrowing-Lending-Linie durch das gegebene Portfolio. Eine größere Steigung ist wünschenswerter.
- Über die Portfolios J und K lässt sich a priori nichts sagen, bevor die Borrowing-Lending-Linien ergänzt sind. Danach dominiert eine Kombination aus dem Portfolio J mit größerer Rendite je Variabilität und risikolosen Anlagen jede Kombination aus K und Anlagen.
- Die Ratio wird regelmäßig benutzt, um Portfoliorenditen um das Risiko zu bereinigen und diese risikobereinigten Renditen mit Marktdurchschnitten wie S&P 500 und DJIA zu vergleichen.
- Sharpe- und Treynor-Ratio messen beide die Überschussrendite je Risikoeinheit. Die Sharpe Ratio liefert sie je Einheit Gesamtrisiko, gemessen als Standardabweichung, die Treynor Ratio je Einheit systematischen Risikos.

## Voraussetzungen

- Die übliche Annualisierung mit der Wurzel der Beobachtungen pro Jahr setzt unabhängig und identisch verteilte Renditen voraus.
- Die geschlossenen Formeln für symmetrische und asymmetrische Auszahlungen setzen unabhängig und identisch verteilte Wetten voraus.
- Die Renditen sind in jedem Horizont multivariat normal und über die Zeit unabhängig, aber nicht identisch verteilt.
- Der prognostizierte Mittelwert μh ist bereits um den risikofreien Zinssatz bereinigt.
- Eine Handelstrajektorie ω ist eine N×H-Matrix der Kapitalanteile für N Assets über H Horizonte.

## Anwendung im Trading

- Nach dem Markowitz-Tobin-Separationstheorem sollen Anleger das eine Portfolio der Assets mit der höchsten Sharpe Ratio halten. Wer weniger Risiko will, kombiniert es mit einem risikofreien oder risikoarmen Asset. Aggressive Anleger leihen sich Geld und hebeln es.
- Risikoaverse Anleger haben auf der Kapitalmarktlinie, der Tangente vom risikofreien Satz an die Effizienzgrenze, ein besseres Rendite-Risiko-Verhältnis als auf der Effizienzgrenze selbst.
- Bei Baltas und Kosowski (2012) waren die Sharpe Ratios der Zwölfmonats-Richtung und der Trendlinien-t-Statistik vor Transaktionskosten praktisch gleich. Nach Kosten lagen Rohstoff- und Festzinskontrakte bei der alternativen Methode vorn.
- Sharpe Ratio und Maximum Drawdown des AQR Momentum Index und des Russell 1000 sind von 1980 bis 2013 vergleichbar. Die zusätzlichen 0,7 Prozent Transaktionskosten pro Jahr stellen den AQR-Index risikobereinigt schlechter als den Russell 1000.
- Die Sharpe Ratio des Russell 1000 mit absolutem Momentum ist deutlich höher als die des AQR Momentum Index und die des Russell 1000.
- Value kombiniert mit Momentum ergibt eine etwas höhere Sharpe Ratio als Value oder Momentum allein.
- Beim Bewerten von Backtests ist es meist wirksamer, die Sharpe Ratios der Strategien zu testen als die Renditen selbst.
- Das gilt besonders im systematischen Macro, wenn zusätzliche Faktoren in ein Modell kommen. Dort werden alle Renditen risikobereinigt, weil sie durch Backtests vorhersagbarer sind als im diskretionären Macro.
- Die Sharpe Ratios nach Strategie zeigen, wohin mehr Risiko gehört. Im Beispiel sind die Rohstoff-Sharpes die attraktivsten, obwohl die Devisenrendite hoch war.
- Dann wird mehr Risiko in Rohstoffe gelegt und anderswo gesenkt. Halten Performance und Sharpe, ist das die bessere Strategie. Leiden sie, wird in Produkte und Haltedauern gewechselt, in denen es besser läuft.
- Trader mit Festzins-Hintergrund meiden Festzins nicht. Sie verkleinern die Position stark, bis sie kaum noch auf den Gewinn und Verlust wirkt, und warten, bis Performance und Sharpe sich bessern.
- Bei größeren Query-Stichproben lassen sich aus den historischen Event-Renditen Sharpe Ratios je Trade rechnen. Sechs Beobachtungen, wie bei der BoE-QE-Query, sind dafür klein.
- Als Performancemaße eines realistischen Backtests nennt die Zusammenfassung die annualisierte Sharpe Ratio und den Maximum Drawdown.

## Regeln und Kriterien

- Zu einer Ziel-Sharpe-Ratio lässt sich die nötige Trefferwahrscheinlichkeit aus Frequenz und Schwellen bestimmen.
- Umgekehrt lässt sich die nötige Wettfrequenz aus Trefferwahrscheinlichkeit und Schwellen bestimmen.
- Für ein Gewinnziel von 0,1 und eine Ziel-Sharpe-Ratio von 1,5 steigt die nötige Wettfrequenz, wenn die Verlustauszahlung negativer wird oder die Trefferwahrscheinlichkeit sinkt.
- Modelle mit hoher Sharpe Ratio und kurzer maximaler Drawdown-Dauer bestehen die Cross-Validation fast automatisch, weil sie nur in den seltenen Drawdown-Perioden durchfallen.
- Strategien mit hoher Sharpe Ratio sind nach diesem Hypothesentest statistisch signifikanter.
- Die Teststatistik der Gauß-Null ist der Mittelwert geteilt durch die Standardabweichung, multipliziert mit der Wurzel der Zahl der Datenpunkte. Für die tägliche Sharpe Ratio mal der Wurzel der Tage n gelten die kritischen Werte 1,282 bei p 0,10, 1,645 bei 0,05, 2,326 bei 0,01 und 3,091 bei 0,001.
- Liegt dieses Produkt mindestens bei 2,326, ist der p-Wert höchstens 0,01.
- Im TU-Beispiel beträgt die Teststatistik 2,93. Die Null wird mit besser als 99 Prozent Wahrscheinlichkeit verworfen.
- Die meisten Trader wären zufrieden, wenn der Live-Handel eine Sharpe Ratio besser als die Hälfte des Backtest-Wertes erzeugt.
- Strategien mit hoher Rendite und niedriger Sharpe Ratio lohnen den Backtest nicht.
- Hohe Sharpe Ratios gehören mit Out-of-Sample-Tests und Cross-Validation zu den guten Praktiken gegen Data-Snooping-Bias. Maßgeblicher bleibt der Walk-Forward-Test.
- Der Vergleichsmaßstab einer Long-only-Strategie ist die Information Ratio, nicht die Sharpe Ratio.
- Hohe Sharpe Ratios mindern Data-Snooping-Bias, sind aber weniger endgültig als ein Walk-Forward-Test.
- Strategien mit hoher Rendite und niedriger Sharpe Ratio, im Beispiel 30 Prozent bei 0,3, lohnen den Backtest nicht; die hohe Durchschnittsrendite kann ein Zufall sein und wiederholt sich live wahrscheinlich nicht.
- Sharpe Ratios sollte man mit durchschnittlichen Monatsrenditen und monatlichen Standardabweichungen berechnen, nicht mit annualisierten Größen.
- Wer bei der Sharpe Ratio die zusammengesetzte Jahreswachstumsrate statt der Durchschnittsrendite verwendet, zählt den Effekt der Volatilität doppelt.
- Für alle verglichenen Portfolios muss derselbe risikofreie Satz verwendet werden. Er ist die Rendite einer risikolosen Anlage, zum Beispiel Zinsen auf Kasse oder Treasury Bills, und ist ohne Variabilität erreichbar.
- Zum Vergleich mehrerer Portfolios ist M² der Sharpe Ratio und der Differential Return überlegen, weil die angepasste Benchmarkrendite für alle Portfolios dieselbe bleibt. Die Differential Return verlangt je Portfolio eine eigene risikoangepasste Benchmarkrendite.
- Anleger sollen hohe Durchschnittsrenditen, niedrigere Varianz oder Standardabweichung, positive Schiefe und niedrigere Kurtosis bevorzugen.
- Lintner (1965) setzt die Überschussrendite Xi gleich µi minus reiner Zins. Für das Zwei-Asset-Portfolio mit risikolosem zweiten Asset folgt µ gleich reiner Zins plus θ mal σ, mit θ gleich (µ1 minus reiner Zins) geteilt durch σ1. Wer θ maximiert, maximiert µ für gegebenes σ und gegebenen reinen Zins.
- Das optimale Portfolio nach dem Excess-Return-Kriterium ist der Tangentialpunkt eines Strahls aus dem reinen Zins mit der Effizienzgrenze. Wird Roys Katastrophenniveau D gleich dem reinen Zins gesetzt, wählen Roy und Lintner dasselbe Portfolio.
- Das Excess-Return-Kriterium ist für Risikoaverse nur universell anwendbar, wenn das Separationstheorem gilt, das unter anderem annimmt, das Portfolio könne zum selben Satz, dem reinen Zins, Kredit aufnehmen und vergeben.
- Als Faustregel ist eine Sharpe Ratio unter 1 als alleinstehende Strategie ungeeignet.
- Eine Strategie, die fast jeden Monat Gewinn macht, hat typischerweise eine annualisierte Sharpe Ratio über 2.
- Eine Strategie, die fast jeden Tag Gewinn macht, hat gewöhnlich eine Sharpe Ratio über 3.
- Ein Drawdown von mehr als 10 Prozent oder von vier Monaten und länger macht eine hohe Sharpe Ratio unwahrscheinlich.
- Handelt eine Strategie nur wenige Male im Jahr, wird die Sharpe Ratio kaum hoch sein; sie kann Teil eines Mehrstrategien-Geschäfts sein und scheidet als Hauptgewinnzentrum aus.
- Die Rechnung, einschließlich Abzug des risikofreien Satzes und Annualisierung, folgt im nächsten Kapitel für eine dollarneutrale und eine Long-only-Strategie in den Beispielen 3.4, 3.6 und 3.7.
- Bei einem dollarneutralen Portfolio wird der risikofreie Satz in der Sharpe Ratio nicht abgezogen. Das Portfolio finanziert sich selbst, weil der Leerverkaufserlös die Long-Seite bezahlt. Die Finanzierungskosten aus der Spanne zwischen Soll- und Habenzins sind klein und für viele Backtests vernachlässigbar. Der Marginsaldo verdient einen Habenzins nahe dem risikofreien Satz rF. Ist R die Strategierendite ohne den Beitrag dieses Habenzinses, ist die Überschussrendite R + rF − rF = R.
- Bei einer reinen Long-Strategie, die nur untertägig handelt und über Nacht nichts hält, wird der risikofreie Satz ebenfalls nicht abgezogen, weil keine Finanzierungskosten anfallen.
- Allgemein wird der risikofreie Satz von der Strategierendite nur abgezogen, wenn die Strategie Finanzierungskosten verursacht.
- Die meisten Händler annualisieren die Sharpe Ratio, damit Strategien vergleichbar werden.
- Sind die Monatsrenditen seriell unkorreliert, nach Sharpe 1994, ist die jährliche Standardabweichung das Wurzel-12-Fache der monatlichen. Die annualisierte Sharpe Ratio ist dann das Wurzel-12-Fache der aus Monatsrenditen berechneten Sharpe Ratio. Die durchschnittliche Jahresrendite ist daneben das Zwölffache der durchschnittlichen Monatsrendite.
- Werden Mittel und Standardabweichung über eine Periode T berechnet und ist NT die Zahl solcher Perioden in einem Jahr, ist die annualisierte Sharpe Ratio die Wurzel aus NT mal die auf T bezogene Sharpe Ratio.
- Hält die Strategie nur in den NYSE-Stunden von 9:30 bis 16:00 Eastern Time, ist bei Stundenrenditen NT gleich 252 Handelstage mal 6,5 Stunden, also 1.638. Die annualisierte Sharpe Ratio ist die Wurzel aus 1.638 mal die mittlere Stundenrendite geteilt durch die Standardabweichung der Stundenrenditen. Ein verbreiteter Fehler setzt NT gleich 252 mal 24, also 6.048.

## Risiken und Grenzen

- Walk-Forward-Schätzungen haben eine hohe Varianz, weil wenige Beobachtungen die Sharpe Ratio stark beeinflussen.
- Eine Aufwärmphase verkürzt den Walk-Forward-Backtest und kann die Varianz der Sharpe-Schätzung weiter erhöhen.
- Andere Eingabewerte als die simulierten Kombinationen würden andere Sharpe Ratios liefern.
- Wegen der vielen Wetten genügt eine kleine Änderung der Trefferwahrscheinlichkeit, um die Sharpe Ratio stark zu verschieben, deshalb ist die Strategie dagegen anfällig.
- Die Auflösung der Gleichung nach der nötigen Wettfrequenz kann eine Scheinlösung erzeugen und ist zu prüfen.
- Die Maximierung ist kein konvexes quadratisches Programm, weil die Renditen nicht identisch verteilt sind, die Transaktionskosten unstetig sind und sich mit dem Horizont ändern, und weil SR[r] selbst nicht konvex ist.
- Alle Trajektorien zu bewerten ist extrem rechenintensiv und ähnelt dem Problem des Handlungsreisenden.
- Digitale Rechner bewerten die zulässigen Lösungen nacheinander.
- Für diese NP-vollständigen oder NP-harten Aufgaben sind digitale Rechner ungeeignet.
- Quantenrechner können durch lineare Superposition viele Lösungen zugleich bewerten.
- Dieses Kapitel legt die Grundlage für die Quantenlösung der optimalen Handelstrajektorie bei Rosenberg et al. (2016).
- Rosenberg et al. (2016) haben das Problem der optimalen Handelstrajektorie mit einem Quantum Annealer gelöst.
- Die Standardabweichung, das Risikomaß der Sharpe Ratio, berücksichtigt die Abfolge von Gewinn- und Verlustperioden nicht.
- Der Ulcer Index ist ein alternatives und möglicherweise überlegenes Risikomaß, das die Größe der Equity-Rücksetzer betrachtet, die von der Sharpe Ratio nicht direkt berücksichtigt werden.
- Eine Sharpe Ratio von 6 bei einem neuronalen Netz mit etwa 100 Knoten belegt keine Prognosekraft, weil die Parameterzahl proportional zur Knotenzahl ist und jede Reihe so angepasst werden kann.
- Eine Hochfrequenzstrategie auf den E-mini S&P 500 mit 200 Prozent durchschnittlicher Jahresrendite, Sharpe Ratio 6 und 50 Sekunden mittlerer Haltedauer ist als Backtest skeptisch zu sehen, weil Ordertypen, Ausführung und Mikrostruktur die Leistung bestimmen.
- Negative Renditen erzeugen negative Sharpe Ratios, die weiterhin Bedeutung haben. Bei negativen Renditen ist mehr Variabilität günstiger als weniger, deshalb sind negative Sharpe Ratios schwer zu lesen, wenn höhere Variabilität stets als unerwünscht gilt.
- Die Sharpe Ratio wird manchmal als risikobereinigte Rendite bezeichnet; sie ist eine Ratio. Sie ordnet Portfolios, die Größe der relativen Performance bleibt aber schwer zu beurteilen.
- Sharpe-, Treynor- und Jensen-Maß sind gegen Portfolios mit hohem Risiko verzerrt, weil sie die Ungleichheit von Aufnahme- und Anlagezins und die resultierende Nichtlinearität von Security Market Line und Capital Market Line nicht anerkennen.
- Ex-post-Renditen nützen für eine heutige Anlage nur, wenn vergangene überdurchschnittliche Fähigkeit etwas über künftige Fähigkeit sagt. Die angeführte Empirie stützt das kaum.
- Die Autoren betonen return variability statt Risiko, weil die Ergebnisse vergangener Ereignisse heute mit Sicherheit bekannt sind. Die Verwendung der Renditevariabilität als Risiko ist hier ein anderer Risikobegriff.
- Für operative Entscheidungen muss man annehmen, dass das vergangene Risiko-Rendite-Verhalten von Managern oder Portfolios künftig erhalten bleibt. Manager sollen nicht allein nach der Rendite beurteilt werden, sondern nach der um das Risiko bereinigten Rendite.
- Anleger schneiden im Durchschnitt gleich gut oder besser ab, wenn sie Wertpapiere zufällig wählen, als mit dem durchschnittlichen Investmentfonds. Die neuere Arbeit verlangt, dass Fonds in riskanteren Papieren höhere Renditen aufweisen.
- Eine Strategie mit hoher Sharpe Ratio vor Transaktionskosten kann nach Kosten sehr unprofitabel werden.
- Professionelle Hochfrequenzfirmen schreiben ihre Strategien in C statt in bequemeren Sprachen und stellen Server neben die Börse oder an ein großes Internet-Rückgrat, um Mikrosekunden zu sparen.
- Sharpe Ratio und Renditen sind verlockend, wirklich hochfrequenter Handel ist für einen unabhängigen Händler am Anfang aber keineswegs leicht. Man kann sich dem Ziel mit wachsender Erfahrung und wachsenden Mitteln nähern.
- Backtesting ist dabei nur ein kleiner Teil. Die schnelle Ausführung kann einen großen Teil der tatsächlichen Gewinne oder Verluste ausmachen.
- Hochfrequenzstrategien sind sehr schwer zu backtesten und in der Ausführung stark technikabhängig.
- Professionelle Firmen schreiben die Strategien in C und stellen die Server neben die Börse oder an ein großes Internet-Rückgrat, um Mikrosekunden Verzögerung zu vermeiden.
- Die Sharpe Ratio ist verlockend und die Renditen extrem, wirklich hochfrequenter Handel ist für einen unabhängigen Händler am Anfang aber keineswegs leicht.

## Beispiele

- Die x-Achse von Abbildung 11.1 ist die In-Sample-Sharpe-Ratio der besten ausgewählten Strategie, die y-Achse die Out-of-Sample-Sharpe-Ratio derselben Strategie.
- Die Abbildung zeigt einen starken und anhaltenden Leistungsabfall durch Backtest-Overfitting, und die Wahrscheinlichkeit einer negativen Out-of-Sample-Sharpe-Ratio beträgt 0,74.
- Die eingetragene Anpassung lautet: die Out-of-Sample-Sharpe-Ratio ist 0,87 minus 0,75 mal die In-Sample-Sharpe-Ratio plus einen Fehler, bei einem adjustierten R² von 0,17.
- Bei Prognose 0, Halbwertszeit 5 und Sigma 1 liegen die besten Sharpe Ratios um 3,2.
- Bei Prognose 5 und Halbwertszeit 5 liegen die Sharpe Ratios um 12.
- Bei Prognose 5 und Halbwertszeit 10 liegen die Sharpe Ratios um 9.
- Bei Prognose 5 und Halbwertszeit 25 betragen die Sharpe Ratios 2,7.
- Bei Prognose 5 und Halbwertszeit 50 fallen sie auf etwa 0,8.
- Bei Prognose 5 und Halbwertszeit 100 beträgt das Maximum 0,32.
- Bei Prognose 5 und Halbwertszeit 50 fällt die Sharpe Ratio auf etwa 0,8.
- Bei Prognose minus 5 und Halbwertszeit 5 liegen die schlechtesten Sharpe Ratios um minus 12.
- Bei Prognose minus 5 und Halbwertszeit 10 liegen die Sharpe Ratios etwa bei minus 9.
- Bei einer Trefferwahrscheinlichkeit von 0,55 beträgt der t-Wert unter der Null einer Trefferwahrscheinlichkeit von 0,5 den Wert 0,1005, und eine annualisierte Sharpe Ratio von 2 erfordert 396 Wetten pro Jahr.
- Bei 52 Wetten pro Jahr ist für eine annualisierte Sharpe Ratio von 2 eine Trefferwahrscheinlichkeit von 0,6336 erforderlich.
- Bei 260 Wetten, einer Verlustauszahlung von minus 0,01, einer Gewinnauszahlung von 0,005 und einer Trefferwahrscheinlichkeit von 0,7 beträgt die annualisierte Sharpe Ratio 1,173.
- Bei 260 Wetten, Verlustauszahlung minus 0,01 und Gewinnauszahlung 0,005 hebt eine Trefferwahrscheinlichkeit von 0,72 die annualisierte Sharpe Ratio von 1,173 auf 2.
- Das Zahlenbeispiel verwendet drei Assets und zwei Horizonte.
- Die statische Vergleichslösung bildet je Horizont ein lokales Optimum und skaliert die absoluten Gewichte auf die Summe 1.
- Im Zahlenbeispiel bewertet ein Digitalrechner die Sharpe Ratio der statischen und der dynamischen Lösung nacheinander.
- Ein Quantenrechner würde alle Trajektorien auf einmal bewerten.
- Eine annualisierte Rendite von 30 Prozent bei einer Sharpe Ratio von 0,3 und zwei Jahren maximaler Drawdown-Dauer zeigt eine nicht konsistente Strategie. Die hohe Rendite kann ein Zufall sein.
- Die Long-only-Rohöl-Strategie von 2007 hatte eine Sharpe Ratio von 1,5 bei 20 Prozent Rendite. Buy-and-hold des Front Month hatte 1,7 bei 47 Prozent.
- Ein neuronales Netz mit etwa 100 Knoten kann eine Backtest-Sharpe-Ratio von 6 erzeugen und dennoch vorwärts kaum Vorhersagekraft haben.
- Die Hochfrequenzstrategie auf den E-mini S&P 500 hat im Backtest eine Sharpe Ratio von 6 bei 200 Prozent jährlicher Durchschnittsrendite und 50 Sekunden durchschnittlicher Haltedauer.
- Die lineare Strategie auf EWA, EWC und IGE hat eine Sharpe Ratio von 1,4 bei 12,6 Prozent APR.
- Der Preis-Spread von GLD und USO mit dynamischer Hedge Ratio hat eine Sharpe Ratio von etwa 0,59 bei etwa 10,9 Prozent APR.
- Der Log-Preis-Spread hat eine Sharpe Ratio von 0,5 bei 9 Prozent APR, vor den zusätzlichen Rebalancing-Kosten.
- Die Bollinger-Strategie auf demselben Spread hat eine Sharpe Ratio von 0,96 bei 17,8 Prozent APR.
- Die Kalman-Strategie auf EWA und EWC hat eine Sharpe Ratio von 2,4 bei 26,2 Prozent APR.
- Die lineare Strategie auf dem Verhältnis USO zu GLD hat eine negative APR; eine Sharpe Ratio wird dafür nicht genannt.
- Buy-on-Gap hat vom 11. Mai 2006 bis 24. April 2012 eine Sharpe Ratio von 1,5 bei einer APR von 8,7 Prozent.
- Short-on-Gap hat über denselben Zeitraum eine Sharpe Ratio von 1,27 bei einer APR von 46 Prozent und einen steileren Drawdown.
- Die Arbitrage zwischen SPY und den ausgewählten Komponenten hat eine Sharpe Ratio von 1,3 bei einer APR von 4,5 Prozent.
- Das lineare Long-Short auf dem SPX hat eine Sharpe Ratio von 1,3 bei einer APR von 13,7 Prozent; die Open-to-Close-Variante hat eine Sharpe Ratio von 4,7 bei einer APR von 73 Prozent.
- AUD.USD gegen CAD.USD hat eine Sharpe Ratio von 1,6 bei einer APR von 11 Prozent.
- AUD.CAD mit Rollover hat eine Sharpe Ratio von 0,54 bei einer APR von 6,2 Prozent; ohne Rollover wären es 0,58 und 6,7 Prozent.
- Der CL-Kalender-Spread hat eine Sharpe Ratio von 1,3 bei einer ungehebelten APR von 8,3 Prozent.
- Die lineare Mean-Reversion-Strategie auf dem CL-12-Monats-Kalenderspread hat vom 2. Januar 2008 bis zum 13. August 2012 eine Sharpe Ratio von 1,3 bei einer ungehebelten annualisierten Rendite von 8,3 Prozent.
- Die lineare Mean-Reversion-Strategie auf dem VX-Kalenderspread hat vom 27. Oktober 2008 bis zum 23. April 2012 eine Sharpe Ratio von 1,5 bei einer annualisierten Rendite von 17,7 Prozent.
- Die Bollinger-Band-ähnliche ES-VX-Mean-Reversion-Strategie hat auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 eine Sharpe Ratio von 1,4 bei einer annualisierten Rendite von 12,3 Prozent.
- Die TU-Strategie mit Lookback 250 und Haltedauer 25 hat vom 1. Juni 2004 bis zum 11. Mai 2012 eine Sharpe Ratio von 1 bei 1,7 Prozent annualisierter Rendite.
- Tabelle 6.2 nennt Sharpe Ratios von 1,09 für BR, 1,05 für HG und 1,04 für TU.
- Das TU-Rollrendite-Signal mit Schwelle 3 Prozent hat vom 2. Januar 2009 bis zum 13. August 2012 eine Sharpe Ratio von 2,1 bei 2,5 Prozent annualisierter Rendite.
- Die kombinierte CL-Regel hat eine Sharpe Ratio von 1,1 bei 12 Prozent annualisierter Rendite.
- Der S&P DTI hat nach Dever von Januar 1988 bis Dezember 2010 eine Sharpe Ratio von 1,3, der S&P 500 im selben Zeitraum 0,61.
- XLE gegen USO hat eine Sharpe Ratio von etwa 1 bei 16 Prozent annualisierter Rendite vom 26. April 2006 bis zum 9. April 2012.
- Die VX-ES-Rollrendite-Strategie hat eine Sharpe Ratio von 1 bei 6,9 Prozent annualisierter Rendite vom 29. Juli 2010 bis zum 7. Mai 2012.
- Die querschnittliche Rohstoffstrategie hat vom 1. Juni 2005 bis zum 31. Dezember 2007 eine Sharpe Ratio von 1,37.
- Beispiel 6.2 hat vom 15. Mai 2007 bis zum 31. Dezember 2007 eine Sharpe Ratio von 4,1; Daniel und Moskowitz finden von 1947 bis 2007 eine Sharpe Ratio von 0,83.
- Hafez und Xie erreichen vor Kosten Sharpe Ratios von 3,9 bis 5,3.
- Das lineare Mean-Reversion-Modell für S&P-500-Aktien hat eine Sharpe Ratio von 4,7 bei einer Haltedauer von weniger als einem Tag.
- Für die TU-Momentum-Strategie beträgt die Teststatistik 2,93, die Null wird mit besser als 99 Prozent verworfen.
- Linearer adaptiver Preisspread GLD-USO: Sharpe Ratio etwa 0,59 bei rund 10,9 Prozent APR. Logpreisspread: 0,5 bei 9 Prozent APR. Bollinger mit entryZscore 1 und exitZscore 0: 0,96 bei 17,8 Prozent APR. Kalman-Filter auf EWA-EWC: 2,4 bei 26,2 Prozent APR.
- Transaktionskosten sind in diesen Sharpe Ratios nicht enthalten. Die Logpreis-Strategie liegt zusätzlich vor den Kosten des täglichen Rebalancings.
- Die Arbitrage der SPY-Bestandteile gegen SPY hat vom 2. Januar 2008 bis 9. April 2012 eine Sharpe Ratio von 1,3 bei 4,5 Prozent annualisierter Rendite.
- Das lineare Long-Short-Modell auf dem S&P 500 hat vom 2. Januar 2007 bis 30. Dezember 2011 eine Sharpe Ratio von 1,3 bei 13,7 Prozent annualisierter Rendite.
- Die Intraday-Variante dieses Modells hat über denselben Zeitraum eine Sharpe Ratio von 4,7 bei 73 Prozent annualisierter Rendite. Transaktionskosten sind nicht enthalten.
- AUD.USD gegen CAD.USD hat eine Sharpe Ratio von 1,6 bei 11 Prozent annualisierter Rendite, vom 18. Dezember 2009 bis 26. April 2012.
- Der ungehebelt CL-Kalenderspread hat eine Sharpe Ratio von 1,3 bei 8,3 Prozent annualisierter Rendite, vom 2. Januar 2008 bis 13. August 2012.
- Die Differenz der Rendite je Risikoeinheit zwischen hohem und niedrigem Ländertritle beträgt long-short und long-only 0,13 und 0,10 bei der Dividendenrendite, 0,14 und 0,09 beim Kurs-Buchwert, 0,12 und 0,07 beim Kurs-Gewinn und 0,26 und 0,12 bei Momentum; alle Differenzen sind positiv.
- Dividendenrendite monatlich, Rendite je Risiko: hohes Tritile 0,33, mittleres 0,23, niedriges 0,20, Markt 0,24.
- Die risikobereinigten Faktor-Renditen über 30 Jahre liegen weltweit sektorrelativ gegen marktweit bei 1,05 gegen 0,83 für den Cashflow-Kurs, 0,76 gegen 0,70 für das PE, 0,73 gegen 0,66 für den Buchwert, 0,70 gegen 0,63 für die Dividendenrendite, 0,94 gegen 0,70 für Small gegen Large und 0,78 gegen 0,81 für 6-Monats-Momentum.
- Momentum-Länder, Rendite je Risiko: hohes Tritile 0,34, mittleres 0,27, niedriges 0,08, Markt 0,23.
- Kurs-Gewinn-Länder, Rendite je Risiko: teures Tritile 0,19, mittleres 0,24, billiges 0,33, Markt 0,24.
- Die Fundamentalindizes haben eine höhere Rendite je Risiko als die kapitalisierungsgewichteten MSCI-Indizes, gezeigt für Welt, Australien, Frankreich, Deutschland, Hongkong, Italien, Japan, UK und USA, 1984 bis 2004.
- Abbildung 1.1 vergleicht den Dow Jones Credit Suisse Global Macro Hedge Fund Index mit dem S&P 500 von Januar 1995 bis September 2013. Quelle sind Dow Jones, Credit Suisse und Bloomberg.
- Tabelle 2.2 nennt für 2013 bei Rohstoffen eine Sharpe Ratio von 1,78 kurzfristig, 2,29 mittelfristig und 1,83 langfristig, bei Devisen 1,62, 1,80 und 1,00.
- Bei risikofreiem Satz 2 Prozent hat Portfolio A 7,9 Prozent Rendite, 5,5 Prozent Risiko und Sharpe Ratio 1,07, Portfolio B 6,9 Prozent, 3,2 Prozent und 1,53, die Benchmark 7,5 Prozent, 4,5 Prozent und 1,22. B ist risikoadjustiert besser als A und die Benchmark.
- M² beträgt 6,83 Prozent für A und 8,74 Prozent für B. Die arithmetische M²-Überschussrendite ist 6,8 minus 7,5 gleich minus 0,7 Prozent für A und 8,7 minus 7,5 gleich 1,2 Prozent für B.
- Die Differential Return ist für A etwa minus 0,8 Prozent, aus 7,9 minus [2 plus (7,5 minus 2) mal 5,5 geteilt durch 4,5], und für B etwa 1,0 Prozent.
- Die Bollinger-Mean-Reversion auf dem ES im Fünf-Minuten-Takt hat ohne Transaktionskosten eine Sharpe Ratio von etwa 3 und nach Abzug von 1 Basispunkt eine von minus 3.
- Im Buy-and-Hold von IGE vom Schluss des 26. November 2001 bis zum Schluss des 14. November 2007, bei 4 Prozent risikofreiem Satz per annum und 252 Handelstagen, ist die tägliche Überschussrendite die Tagesrendite minus 0,04/252. Die Sharpe Ratio aus Wurzel 252 mal Mittel durch Standardabweichung dieser Überschussrenditen beträgt 0,789317538.
- Wird gleichzeitig ein gleich großer Dollarbetrag SPY leerverkauft und werden beide Positionen im November 2007 geschlossen, ist die Nettorendite die Differenz der Tagesrenditen von IGE und SPY geteilt durch 2, weil das doppelte Kapital gebunden ist. Die Sharpe Ratio dieser gehegten Strategie beträgt 0,783681.
- Im GLD-GDX-Paar, Einstieg bei 2 und Ausstieg bei 1 Standardabweichung des Trainings-Spreads, beträgt die annualisierte Sharpe Ratio etwa 2,3 auf dem Trainingsset und etwa 1,5 auf dem Testset. Gerechnet wird die Wurzel aus 252 mal das Mittel der Tages-P&L durch deren Standardabweichung. Die P&L nutzt die Position des Vortags.
- Einstieg bei 1 und Ausstieg bei 0,5 Standardabweichungen heben diese Sharpe Ratio auf etwa 2,9 im Training und etwa 2,1 im Test.
- Transaktionskosten fehlen in dieser Paar-Rechnung. Weil selten gehandelt wird, verändern sie die Sharpe Ratio nicht stark.
- Die Ein-Tages-Umkehr von Khandani und Lo hat nach den Autoren 2006 ohne Kosten eine Sharpe Ratio von 4,47. Die Nachrechnung auf dem S&P 500 ergibt etwa 0,25 ohne Kosten und etwa −3,19 mit 5 Basispunkten je Einweg-Trade.
- Dieselbe Strategie mit Positionsupdate zur Eröffnung statt zum Schluss erreicht 4,43 vor Kosten und 0,78 nach Kosten.
- SPY hat bei 7,231 Prozent mittlerer Jahresüberschussrendite und 16,91 Prozent annualisierter Standardabweichung eine Sharpe Ratio von 0,4275. Mit Kelly-Hebel 2,528 beträgt das gehebelte zusammengesetzte Wachstum 13,14 Prozent.
- Das Kelly-Portfolio aus OIH, RKH und RTH hat die Sharpe Ratio 0,4751 und eine maximale zusammengesetzte Wachstumsrate von 15,29 Prozent.

## Unterschiedliche Quellenpositionen

- Sorgen negative Renditen die Anleger, ist die Sharpe Ratio das falsche Performancemaß, weil sie die gewöhnliche Standardabweichung nutzt und Aufwärtsschwankung bestraft. Die Sortino Ratio teilt die Überschussrendite durch die Standardabweichung nur der negativen Überschussrenditen und bestraft Aufwärtsvolatilität nicht.
- Für den US-Markt seit 1953 liegt die Sharpe Ratio bei etwa 0,34 und die Sortino Ratio bei 0,46. Die Chance eines absoluten Verlusts gegenüber Cash ist damit kleiner, als die Sharpe Ratio nahelegt.
- Die rollierenden Fünfjahreswerte für den US-Aktienmarkt zeigen zu verschiedenen Zeiten eine höhere Sortino Ratio als Sharpe Ratio für alle, denen Underperformance gegenüber Cash wichtig ist.
- Sharpe bevorzugte die Treynor Ratio, weil er den Mehrwert unvollständiger Diversifikation für vorübergehend hielt.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Advances in Financial Machine Learning.pdf, S. 343–362 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-019-p343-p362|S. 343–362]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 191–210 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-011-p191-p210|S. 191–210]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 362–381 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-020-p362-p381|S. 362–381]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 476–495 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-026-p476-p495|S. 476–495]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 248–267 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 419–438 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-023-p419-p438|S. 419–438]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 438–457 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-024-p438-p457|S. 438–457]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 115–134 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-007-p115-p134|S. 115–134]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 134–153 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-008-p134-p153|S. 134–153]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 1–20 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-001-p001-p020|S. 1–20]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 343–362 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-019-p343-p362|S. 343–362]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 58–77 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-004-p058-p077|S. 58–77]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 77–96 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-005-p077-p096|S. 77–96]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-026-p476-p495|S. 476–495]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 400–419 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-022-p400-p419|S. 400–419]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 50–52 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-004-p050-p052|S. 50–52]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 53–72 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-005-p053-p072|S. 53–72]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 175–178 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-012-p175-p178|S. 175–178]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 179–198 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-013-p179-p198|S. 179–198]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 780–799 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-042-p780-p799|S. 780–799]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]

## Verwandte Themen

- Weitere Rendite-Risiko-Maße sind unter anderem die Omega Ratio, die Kappa-3-Ratio und die Rachev Ratio.
- Die Reward-to-Variability Ratio verweist im Glossar auf die Sharpe Ratio.
- Risikobereinigte Rendite ist die um das eingegangene Risiko bereinigte Profitabilität; Beispiele sind die Sharpe Ratio, die Information Ratio und Alpha.
- Die Information Ratio ist die Differenz zwischen der Rendite eines Assets oder Portfolios und einer gewählten Benchmark, geteilt durch den Tracking Error.
