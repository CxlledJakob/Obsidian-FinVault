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
aktualisiert: 2026-12-18
---

# Trend-Following-System


## Kurzdefinition

- Trendfolge ist der systematische Prozess, extreme Bewegungen im Markt einzufangen, mit dem Ziel, im Markt zu bleiben, solange der Markt seine Bewegung fortsetzt.

## Kernaussagen

- Zeitreihenmomentum ist die positive Korrelation vergangener und künftiger Renditen einer Preisreihe, und Futures zeigen es hauptsächlich wegen der Persistenz des Vorzeichens der Rollrenditen.
- Querschnittliches Momentum ist die positive Korrelation vergangener und künftiger relativer Renditen gegenüber den anderen Reihen eines Portfolios, und ein einfacher Rang auf den Renditen genügt oft.
- Die zwei üblichen Ausstiege sind zeitbasiert und Stop-Loss; alle bisher besprochenen Momentum-Strategien nutzen nur die Haltedauer, ein Stop kann dazukommen.
- Der Einzelverlust ist dadurch begrenzt, das Aufwärtspotenzial ist unbegrenzt, und eine willkürliche Gewinnobergrenze ist unratsam.
- Die Modelle gedeihen an Black Swans und an hoher Kurtosis, und die meisten Futures und Währungen erlauben damit Streuung über Assetklassen und Länder.
- Zusammen mit Mean-Reversion-Strategien entstehen höhere Sharpe Ratios und kleinere Drawdowns als mit jedem Typ allein.
- Profitable News-Sentiment-Strategien zeigen die langsame Nachrichtendiffusion als Ursache des Aktienmomentums, und die Ansteckung erzwungener Fondsverkäufe und -käufe trägt ebenfalls dazu bei.
- Die Kreuzung zweier gleitender Durchschnitte ist eine Formalisierung der Trendfolge.
- Zur breiteren Kategorie gehören auch Kanalausbrüche und Bänder um gleitende Durchschnitte.
- Trendfolge ist eine Kategorie neben Gegentrend- oder Mean-Reversion-Regeln, Extremwertregeln, Divergenzregeln und Diffusionsregeln.
- Teil Zwei untersucht drei Themen: Trends, Extremwerte und Übergänge sowie Divergenz; jedes Thema wird mit einer in Kapitel 8 definierten Regelform umgesetzt.
- Bei Futures-Handelsfonds mit objektiven Trendfolgemethoden scheint die schwächere Regelleistung an Änderungen der Marktvolatilität zu liegen, die nicht mit der Nutzung technischer Systeme zusammenhängen.
- Die Profitabilität technischer Trendfolgesysteme in Rohstoff-Futures lässt sich als Risikoprämie dafür erklären, dass sie kommerziellen Hedgern Risiko abnehmen.
- Die ökonomische Theorie sagt voraus, dass Futures-Märkte genug profitable Trends zeigen sollten, damit Trendfolger bereit sind, die Preisrisiken zu tragen, die Hedger abgeben wollen.
- Nach der EMH ziehen die Preise nicht allmählich von einem rationalen Niveau zum nächsten, sodass ein Trendanalyst aufspringen könnte; sie springen fast sofort und zeichnen eine Stufenfunktion.
- Die risikoadjustierten Renditen des MLM-Index legen nahe, dass die Rohstoff-Futures-Märkte systematische Preisbewegungen enthalten, die mit relativ einfachen Methoden der technischen Analyse ausnutzbar sind.
- Die Sharpe Ratio des Trendfolgers ist etwas besser als die der anderen Anlageklassen-Benchmarks. Der Index ist Evidenz, dass die Futures-Märkte eine Entschädigung in Form systematischer Preisbewegungen bieten.
- Trendfolge ist am wirksamsten in Zeiten, in denen positives Feedback dominiert, weil sie von großräumigen Preisbewegungen abhängt.
- Die Futures-Märkte brauchen Spekulanten als Trendfolger: im Aufwärtstrend, um den überschießenden Verkauf der Commercial Hedger aufzunehmen, im Abwärtstrend, um deren überschießenden Kauf durch Leerverkäufe zu bedienen. Die unsichtbare Hand erzeugt die Trends als Entschädigung.
- Die Kompensation der Rohstoff- und Währungs-Hedge-Prämie sind profitable Trends, die mit relativ einfachen Trendfolge-Strategien erfasst werden.
- Ist diese Risikotransfer-Prämie gültig, sollte Trendfolge in Aktien weniger lohnend sein, weil dort kein Risikotransfer geleistet wird. Kestner vergleicht dazu fünf Systeme vom 1. Januar 1990 bis zum 31. Dezember 2001, 29 Rohstoffe in 8 Sektoren gegen 31 Large Caps in 9 Branchen plus 3 Indizes.
- Die über fünf Trendfolge-Systeme gemittelte Sharpe Ratio beträgt 0,604 in Futures gegen 0,046 in Aktien.
- Der Vergleich von Lars Kestner umfasst den 1. Januar 1990 bis zum 31. Dezember 2001. Die Futures sind 29 Rohstoffe in 8 Sektoren, die Aktien 31 Large Caps in 9 Branchen plus 3 Aktienindizes.
- Die Ergebnisse stützen die Vorstellung, dass Futures-Trendfolger eine Risikoprämie verdienen, die Trendfolgern in Aktien nicht zur Verfügung steht.
- Der MLM-Index liefert einige Evidenz, dass die Futures-Märkte eine Entschädigung in Form systematischer Preisbewegungen bieten. Ein Trendfolger in Aktien erbringt keine Risikotransfer-Leistung, deshalb sollte Trendfolge in Aktien weniger lohnend sein, wenn die Risikotransfer-Prämie die gültige Erklärung ist.
- Der n-Perioden-Kanalausbruch identifiziert Trends und hat sich trotz extremer Einfachheit als so wirksam erwiesen wie komplexere Trendfolge-Methoden.
- Die Fallstudie testet für diesen Operator 11 Rückschauen: 3, 5, 8, 12, 18, 27, 41, 61, 91, 137 und 205 Tage. Größere Rückschauen identifizieren größere Trends und machen den Kanal breiter und unempfindlicher.
- Echte Trends sind Strähnen, die länger dauern als die Strähnen in Random Walks. In echt trendenden Prozessen enthalten frühere Beobachtungen nützliche Prognoseinformation.
- Vier Hauptursachen des Momentums sind die Persistenz der Rollrenditen, besonders ihres Vorzeichens, bei Futures; die langsame Diffusion, Analyse und Annahme neuer Information; erzwungene Käufe oder Verkäufe verschiedener Fonds; und Marktmanipulation durch Hochfrequenzhändler.
- Die Strategien dieses Kapitels halten Positionen über mehrere Tage und heißen deshalb Interday-Momentum-Strategien; viele von ihnen leiden unter einer neu entdeckten Schwäche, von der Intraday-Momentum weniger betroffen ist.
- Für TU wird bei Lookback 250 und Haltedauer 25 vom 1. Juni 2004 bis 11. Mai 2012 eine Sharpe Ratio von 1 und 1,7 Prozent annualisiert erreicht, bei einem maximalen Drawdown von 2,5 Prozent auf einem Nominalwert von etwa 200.000 Dollar.
- Ein saubereres Signal als die verzögerte Gesamtrendite ist die verzögerte Rollrendite; mit einer Schwelle von annualisiert 3 Prozent steigen APR auf 2,5 Prozent, die Sharpe Ratio auf 2,1 und der maximale Drawdown fällt auf 1,1 Prozent, vom 2. Januar 2009 bis 13. August 2012.
- Der Alexander-Filter kauft bei einem Tagesanstieg von mindestens x Prozent und geht short, wenn der Preis von einem späteren Hoch um mindestens x Prozent fällt.
- Der S&P DTI ist long, wenn der Future über seinem exponentiellen gleitenden Durchschnitt liegt, und short, wenn er darunter liegt, mit monatlichem Rebalancing über 24 Futures; seit der Finanzkrise 2008 ist die Leistung schlecht, der Drawdown seit dem 5. Dezember 2008 beträgt minus 25,9 Prozent.
- Wegen weniger Trades bei langen Haltedauern besteht Data-Snooping-Risiko; der eigentliche Test ist echtes Out-of-Sample.
- Momentum-Strategien sind nach der Erfahrung des Autors schwerer profitabel zu machen und haben dann niedrigere Sharpe Ratios als Mean-Reversion-Strategien, weil unabhängige Signale selten sind.
- Nach Daniel und Moskowitz schneiden Momentum-Strategien auf Futures oder Aktien mehrere Jahre nach einer Finanzkrise miserabel ab.
- Nach dem Crash 1929 brauchte eine repräsentative Momentum-Strategie mehr als 30 Jahre bis zum alten Equity-Hoch; Ursache ist vor allem der starke Rebound der Short-Positionen nach der Krise.
- Nach 2008 bis 2009 verschwand querschnittliches Aktienmomentum und wurde durch starke Mean Reversion ersetzt; die Dauer dieses Regimes ist unbekannt.
- Stop-Losses sind mit Momentum vereinbar, weil die Gegenposition bei einem Richtungswechsel eröffnet wird und der Ausstieg aus der verlierenden Position damit als Stop wirkt; mit Mean Reversion sind sie nicht vereinbar, weil sie dem Einstieg widersprechen.
- Die Wirkungsdauer kürzerfristigen nachrichtengetriebenen Momentums wird immer kürzer, je mehr Händler es aufgreifen; gewinnmeldungsgetriebenes Momentum hielt früher mehrere Tage und hält inzwischen kaum bis zum Börsenschluss.
- Die Haltedauer muss deshalb womöglich ständig verkürzt werden, ohne vorhersagbaren Zeitplan.
- Beispiel 1.1 erzeugt eine Renditereihe mit der Kurtosis der TU-Futures, aber ohne serielle Autokorrelationen, und trifft in 12 Prozent der Zufallsziehungen die Renditen der TU-Momentum-Strategie.
- Der kumulierte Verlust aufeinanderfolgender Verlustpositionen kann trotz begrenztem Einzelverlust ruinös sein.
- Momentum-Strategien überstehen Risiken und können in ihnen gedeihen, schnitten aber in der Folge riskanter Ereignisse schlecht ab.
- Gilt ein Trend und ist der Kurs derzeit niedrig, wird jetzt leerverkauft und später noch tiefer gekauft. Ist der Kurs hoch, wird jetzt gekauft und später höher verkauft.
- Trendende Kurse haben Momentum. Die Strategie heißt dann Momentum-Strategie.
- Ursachen sind die langsame Diffusion von Information, geänderte Gewinnerwartungen mit PEAD, die schrittweise Ausführung großer Orders und Herdenverhalten.
- Die schrittweise Großorder aus Liquiditätsbedarf oder privaten Entscheidungen erklärt wahrscheinlich die meisten Fälle von kurzfristigem Momentum.
- Wettbewerb verkürzt den Horizont, über den der Trend anhält. Nach dem Gleichgewichtspreis sind neue Einstiege unprofitabel.
- Momentum aus Liquiditätsbedarf und aus der Herde hat keinen zuverlässig schätzbaren Horizont und lässt sich darauf nicht profitabel handeln.
- Prognosen von Volatilitätsregimen mit GARCH helfen Optionshändlern und geben einem Aktien-Trendfolge-System keine Hilfe.
- Manche Hochfrequenzstrategien sind trendfolgend, andere mean-reverting. Manche sind marktneutrale Paarhändler, andere direktionale Long-only-Händler.
- Im Allgemeinen nutzen sie winzige Ineffizienzen oder stellen vorübergehend Liquidität gegen eine kleine Gebühr.
- Die feste Haltedauer ist der Standardausstieg auch für ein Momentum-Modell. Sie wird typischerweise kürzer, wenn mehr Händler die Gelegenheit aufgreifen.
- Ein Ausstieg, sobald ein jüngeres Einstiegssignal gegen die Position steht, ist bei Momentum aus der Modelllogik begründet und ersetzt einen willkürlichen Stop-Preis.
- Die Jahr-für-Jahr-Strategie nach Heston und Sadka 2007 ist eine saisonale Trendstrategie: jeden Monat die Titel kaufen, die im selben Monat des Vorjahres am besten waren, und die damals schlechtesten leerverkaufen.
- Hedger zahlen über lange Zeiträume und im Mittel erwartete Kosten, und die Gegenseite der Spekulanten hat einen positiven Erwartungswert; der Index nimmt deshalb Positionen mit positivem Erwartungswert.
- Als bekanntes Beispiel einer erfolgreichen Overlay-Strategie auf Trendfolge verweisen die Autoren auf Mulvey, Kaul und Simsek (2004); weitere Belege nennen Bodie und Rosansky (1980), Chan, Jegadeesh und Lakonishok (1996), Erb und Harvey (2006) sowie Rouwenhorst (1998).
- Der Futuresmarkt wird von professionellen CTAs beherrscht, die meist Trendfolgestrategien mit sehr großen Geldbeträgen einsetzen.
- Ein großes Trendfolgesystem zusammen mit einem sehr kurzfristigen System für Konsolidierungen soll in trendlosen Phasen Geld verdienen, die Drawdowns des Trendsystems mildern und in die Trends mit höherer Kapitalbasis laufen.
- Wer einen großen Trend erfassen will, nutzt einen recht weiten Stop, verdient nur an 30 bis 50 Prozent der Positionen und zielt auf Gewinne bis zum 20-Fachen des durchschnittlichen Risikos.
- Wer einsteigt, weil einfach ein großer Trend beginnen soll, gibt dem Markt viel Raum und einen sehr weiten Stop.

## Funktionsweise

- Die einfache Zeitreihen-Momentum-Regel nach Moskowitz, Yao und Pedersen kauft den Future bei positiver und verkauft ihn bei negativer 12-Monats-Rendite und hält einen Monat; hier wird täglich entschieden und jeden Tag nur ein Fünfundzwanzigstel des Kapitals eingesetzt.
- Für TU sind Lookback und Haltedauer 250 und 25 Tage, gewählt wegen einer Korrelation von 0,27 bei einem p-Wert von 0,02.
- Ein saubereres Signal ist die verzögerte Rollrendite: long, wenn sie über einer Schwelle liegt, short, wenn sie unter der negativen Schwelle liegt, sonst wird jede Position geschlossen.
- Weitere Einstiege sind ein neues N-Tage-Hoch, das Überschreiten des N-Tage-Durchschnitts oder des exponentiellen Durchschnitts, das Überschreiten des oberen Bollinger-Bandes und ein Übergewicht der Aufwärtstage in einem gleitenden Fenster.
- Der Alexander-Filter kauft, wenn die Tagesrendite um mindestens x Prozent steigt, und verkauft und geht short, wenn der Preis von einem folgenden Hoch um mindestens x Prozent fällt.
- Der S&P DTI ist long, wenn ein Future über seinem exponentiellen Durchschnitt liegt, und short, wenn er darunter liegt, mit monatlichem Rebalancing über 24 Futures.
- Eine Filterregel kauft, wenn der Preis um X Prozent über ein früheres Tief steigt, und hält, bis er um X Prozent unter ein früheres Hoch fällt.
- Sie setzt seriell korrelierte Preisänderungen und Preismomentum voraus: was stark gestiegen ist, steigt eher weiter, als dass es fällt.
- Kleinere Schwellen erzeugen mehr Transaktionen je Periode und höhere Transaktionskosten.
- Die Relative Stärke ist eine Variante: sie setzt jüngere Preise ins Verhältnis zum Durchschnitt über eine festgelegte Periode, etwa sechs Monate, oder zum Preis am Periodenanfang; hohe Werte gelten als gute Anlagen.
- Der Princeton University Index wendet Momentum- und Terminkurvenfaktoren auf Futures-Märkte an und erweitert die klassischen Trendfolgeregeln von Frank Vannerson bei Commodity Corp und später bei Mt. Lucas.
- Als zweiter Faktor wird das Rendite-Momentum jedes Rohstoffs über die vergangenen sechs bis zwölf Monate gemessen; ist es positiv, wird das Exposure in diesem Rohstoff erhöht, und das Portfolio wird zweimal im Monat rebalanciert.
- Dynamisches DEO nutzt die Trendeigenschaft der Zinsen und das Volatilitätsniveau der Aktienrenditen.
- Die erwartete Rendite von Rohstoff-Futures hängt davon ab, wie stark Produzenten oder Konsumenten hedgen, ablesbar an der Form der Terminkurve; scharfes Contango spricht für Konsumenten als Haupthedger, Backwardation für Produzenten.

## Voraussetzungen


## Anwendung im Trading

- Kointegriert oder korreliert ein ETF oder ein anderer Future mit Spotpreis oder Spot-Rendite eines Rohstoffs, wird dieses Instrument bei Backwardation geshortet und bei Contango gekauft, um die Rollrendite des Rohstoff-Futures zu extrahieren.
- Die fünf getesteten Trendfolge-Systeme waren Channel-Breakout, das Kreuz zweier gleitender Durchschnitte, zwei Fassungen von Momentum und MACD gegen seine Signallinie.
- Die acht getesteten Marktsektoren waren Devisen, Zinsen, Aktienindex, Metalle, Energie, Getreide, Fleisch und Softs.
- Als Branchensektoren nennt der Text Energie, Grundstoffe, zyklischen Konsum, Basiskonsum, Gesundheit, Finanzwerte und Informationstechnologie sowie Telekom, und als drei Aktienindizes den S&P 500, den NASDAQ 100 und den Russell 2000.
- Zur Planung gehört, wie das System in stark trendenden Märkten arbeitet, neben volatilen, konsolidierenden und sehr dünnen Märkten.
- In 10 bis 20 Jahren können andere Teilnehmer den Märkten einen anderen Charakter geben, auch den trendfolgenden Futuresmärkten.
- Ein Trendhandelsalgorithmus lässt sich mit einer Mean-Reversion-Strategie ergänzen, die negativ zur Trendfolge korreliert. Alternativ wird Rendite gegen weniger Risiko geopfert oder Positionen werden im Drawdown langsam geschlossen.
- Die im Kapitel gebaute Logik geht long, wenn der SMA über 9 den SMA über 21 nach oben kreuzt, und wechselt auf short oder steigt aus, wenn er nach unten kreuzt.
- Ein einfacher Indikator, der bullische, bärische oder seitwärts laufende Trends unterscheidet, kann die Strategie stützen.

## Regeln und Kriterien

- Der Mt.-Lucas-Management-Index ist die historische Aufzeichnung der Renditen einer extrem einfachen Trendfolge-Formel auf 25 Rohstoffmärkten, monatlich zurückgerechnet bis in die 1960er Jahre, ohne komplexes Prognosemodell.
- Am Monatsende wird der Nearby-Future jedes Marktes mit seinem 12-Monats-Durchschnitt verglichen. Liegt der Preis darüber, wird für den nächsten Monat long gehalten, liegt er darunter, short.
- Die meisten Trendfolge-Systeme erzeugen in 50 bis 65 Prozent der Fälle unprofitable Signale. Das geschieht, wenn die Märkte trendlos sind, und das ist die Mehrheit der Zeit.
- In Drawdowns verlieren erfolgreiche Trendfolger nicht ungewöhnlich bis zu 30 Prozent ihres Handelskapitals. Großräumige Trends bieten eine Gewinngelegenheit, keine Garantie, und sie verlangt ausreichende Kapitalisierung und richtiges Hebelmanagement.
- Ein Stop ist für ein Trendsystem in einem Trendmarkt wirksam.
- Gewinnmitnahme ist in einem Trendmarkt oder bei langfristigem Ansatz weniger wirksam als bei einer Mean-Reversion- oder Kurzfriststrategie.
- Der Screener wird auf Token gestellt, die schnell steigen, und auf Token, die auf den drei Zeitrahmen 15 Minuten, 1 Stunde und 4 Stunden zugleich schnell wachsen.
- Als technischer Händler wird bei einem solchen Spike nicht nach dem fundamentalen Katalysator gesucht; die genannten Möglichkeiten sind, den Spike zu skalpen oder ihn long zu gehen.
- Die offene Frage ist, ob die Bewegung der Gesamtmarktrichtung folgt oder ein eigener Katalysator den Preis treibt.

## Risiken und Grenzen

- Wenige Trades wegen langer Haltedauern erzeugen ein Data-Snooping-Risiko; der eigentliche Test ist echtes Out-of-Sample-Testing.
- Für C trägt die Rollrendite-Erklärung nicht, obwohl ihre Rollrendite betragsmäßig am stärksten gegen die durchschnittliche Spot-Rendite ist.
- Die Wirkungsdauer wird kürzer, je mehr Händler das Momentum aufgreifen, ohne vorhersagbaren Zeitplan für die kürzere Haltedauer; Gewinnmeldungs-Momentum hält kaum noch bis zum Schluss.
- Stop-Losses widersprechen Mean-Reversion-Einstiegen.
- Eine einzelne Mean-Reversion-Position kann einen enormen Drawdown erzeugen, und aufeinanderfolgende Momentum-Verluste können trotzdem ruinös werden.
- In Beispiel 1.1 erreicht eine Reihe mit der Kurtosis der TU-Futures, aber ohne serielle Autokorrelation, in 12 Prozent der Ziehungen dieselben Renditen wie die TU-Momentum-Strategie.
- Nur die 0,5-Prozent-Regel schlägt Buy-and-hold, und nur vor Transaktionskosten; die 12.514 Trades zehren das eingesetzte Kapital auf.
- Der Test ist alt, zeigt aber das Grundproblem häufiger kurzfristiger Systeme: Überschussrenditen vor Kosten können nach Kosten verschwinden.
- Chartisten, die kurze Preisbewegungen verfolgen, gibt es viele, beständige Gewinner darunter wenige.
- Die Ergänzung der Trendfolge um eine negativ korrelierte Mean Reversion kann selbst Overfitting sein.

## Beispiele

- TU erzielt vom 1. Juni 2004 bis zum 11. Mai 2012 eine Sharpe Ratio von 1 und 1,7 Prozent annualisiert auf etwa 200.000 Dollar Nominalwert bei etwa 400 Dollar Margin und 2,5 Prozent maximalem Drawdown.
- Tabelle 6.2: BR Lookback 100 und Haltedauer 10 mit 17,7 Prozent, Sharpe Ratio 1,09 und maximalem Drawdown minus 14,8 Prozent; HG 40 und 40 mit 18,0 Prozent, 1,05 und minus 24,0 Prozent; TU 250 und 25 mit 1,7 Prozent, 1,04 und minus 2,5 Prozent.
- Auf TU ergibt die Schwelle von 3 Prozent annualisierter Rollrendite vom 2. Januar 2009 bis zum 13. August 2012 2,5 Prozent annualisiert, eine Sharpe Ratio von 2,1 und einen maximalen Drawdown von 1,1 Prozent.
- Auf CL wird zum Schluss gekauft, wenn der Preis unter dem Stand von vor 30 Tagen und über dem von vor 40 Tagen liegt, umgekehrt für Shorts, sonst wird glattgestellt, mit 12 Prozent annualisiert und einer Sharpe Ratio von 1,1.
- Ein Mean-Reversion-Filter ergänzt IBX, KT, SXF, US, CD, NG und W und verbessert die schon enthaltenen Kontrakte.
- Der DTI hat nach Dever von Januar 1988 bis Dezember 2010 eine Sharpe Ratio von 1,3 und einen maximalen Drawdown von minus 16,6 Prozent, gegen 0,61 und minus 50,96 Prozent beim S&P 500, läuft seit 2008 schlecht und steht seit dem 5. Dezember 2008 mit minus 25,9 Prozent im Drawdown.
- RYMFX und WDTI bilden den DTI ab.
- Nach Kaufman zeigte eine Studie von Dunn & Hargitt 1970, dass ein Channel-Breakout über vier Wochen, Donchians Vier-Wochen-Regel, das beste von mehreren populären Systemen war, getestet auf 16 Jahren Daten von sieben Rohstoffmärkten.
- Im Vergleich von Kaufman an Eurodollars für 1985 bis 1994 hatte Channel-Breakout die höchste risikobereinigte Performance gegenüber exponentieller Glättung, der Steigung der linearen Regression, Swing-Breakout und Point-and-Figure.
- Tabelle 6.1, Fama und Blume (1966) sowie Jensen und Bennington (1970), nennt Strategie-Rendite, Buy-and-hold, Tradezahl und Rendite nach Kosten: 0,5 Prozent ergibt 11,5 gegen 10,4 Prozent, 12.514 Trades, nach Kosten minus 103,6 Prozent; 1 Prozent ergibt 5,5 gegen 10,3, 8.660, minus 74,9; 2 Prozent ergibt 0,2 gegen 10,3, 4.764, minus 45,2; 3 Prozent ergibt minus 1,7 gegen 10,1, 2.994, minus 30,5.
- Weiter in derselben Tabelle: 4 Prozent ergibt 0,1 gegen 10,1 Prozent, 2.013 Trades, nach Kosten minus 19,5 Prozent; 5 Prozent ergibt minus 1,9 gegen 10,0, 1.484, minus 16,6; 6 Prozent ergibt 1,3 gegen 9,7, 1.071, minus 9,4; 7 Prozent ergibt 0,8 gegen 9,6, 828, minus 7,4; 8 Prozent ergibt 1,7 gegen 9,6, 653, minus 5,0; 9 Prozent ergibt 1,9 gegen 9,6, 539, minus 3,6; 10 Prozent ergibt 3,0 gegen 9,6, 435, minus 1,4.
- Die längeren Filter derselben Tabelle: 12 Prozent ergibt 5,3 gegen 9,4 Prozent, 289 Trades, nach Kosten 2,3 Prozent; 14 Prozent ergibt 3,9 gegen 10,3, 224, 1,4; 16 Prozent ergibt 4,2 gegen 10,3, 172, 2,3; 18 Prozent ergibt 3,6 gegen 10,0, 139, 2,0; 20 Prozent ergibt 4,3 gegen 9,8, 110, 3,0.
- Vor 2002 lag ihre durchschnittliche Jahresrendite über 13 Prozent vor Transaktionskosten. Der Autor findet den Effekt danach verschwunden.
- Sein Backtest auf dem S&P-500-Bestand vom 23. November 2007, mit Survivorship Bias, ergibt minus 0,9167 durchschnittliche Jahresrendite und eine Sharpe Ratio von minus 0,1055. Die jüngsten fünf Jahre sind noch schlechter.
- Auf 100 Prozent, Juli 1999 bis Juni 2009, hat PUI eine annualisierte geometrische Rendite von 7,32 Prozent, ein Verhältnis Rendite zu Volatilität von 0,95, ein Verhältnis Rendite zu maximalem Drawdown von 0,90, einen schlechtesten Monat von −6,37 Prozent und einen besten Monat von 5,56 Prozent.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 210–229 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-012-p210-p229|S. 210–229]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 324–343 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-018-p324-p343|S. 324–343]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 362–381 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-020-p362-p381|S. 362–381]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 381–400 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-021-p381-p400|S. 381–400]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 495–514 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-027-p495-p514|S. 495–514]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 286–305 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-016-p286-p305|S. 286–305]]

## Verwandte Themen

- Für alternative Methoden der Trendanalyse und die daraus abgeleiteten Regeln verweist der Text auf die Kapitel 5 bis 8 bei Kaufman.
