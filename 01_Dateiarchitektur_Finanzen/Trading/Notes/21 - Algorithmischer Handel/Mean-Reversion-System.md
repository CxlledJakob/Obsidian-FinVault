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

# Mean-Reversion-System


## Kurzdefinition

- Die einfache lineare Handelsstrategie ist wirklich parameterfrei: die Stückzahl ist negativ proportional zur normalisierten Abweichung des Preises vom gleitenden Durchschnitt, und der Lookback wird gleich der Halbwertszeit gesetzt.
- Der seit Anfang 2004 beobachtete neue Spread-Prozess heißt Katastrophenprozess und unterscheidet sich vom klassischen Popcorn-Prozess.

## Kernaussagen

- Weil es keine zu optimierenden Parameter gibt und der Lookback die Halbwertszeit der Reihe ist, lässt sich Gewinn ohne Data-Snooping-Bias zeigen.
- Fortlaufendes Ein- und Aussteigen hat voraussichtlich mehr statistische Signifikanz als selektive Ein- und Ausstiegsregeln.
- Solche Strategien lassen sich aus einer großen Vielfalt kointegrierender Aktien und ETFs bauen, auch aus Instrumenten, die einzeln nicht stationär sind.
- Sie reichen von Market Making auf Sekundenskala bis zum mehrjährigen Warten auf den fairen Wert.
- Die lineare Strategie hält eine Stückzahl, die negativ proportional zur normalisierten Abweichung vom gleitenden Durchschnitt ist. Der Lookback von Durchschnitt und Standardabweichung wird gleich der Halbwertszeit gesetzt, im USD.CAD-Beispiel auf die gerundeten 115 Tage.
- Bei einer Halbwertszeit von 20 Tagen wäre ein Lookback von 5 Tagen für Durchschnitt und Standardabweichung zu kurz. Ein kleines Vielfaches der Halbwertszeit ist oft nahe optimal und vermeidet die Optimierung eines freien Parameters an der Strategieperformance.
- Der USD.CAD-Backtest ist positiv trotz langer Halbwertszeit, aber mit großem Drawdown. Transaktionskosten fehlen, der Lookback stammt aus der Stichprobe, und ohne Obergrenze des Marktwerts kann unbegrenztes Kapital nötig sein. Der Autor empfiehlt das Beispiel nicht praktisch und verweist auf Kapitel 5.
- Das Portfolio aus EWA, EWC und IGE zum ersten Johansen-Eigenvektor hat eine Halbwertszeit von 23 Tagen und soll sich deshalb besser handeln lassen als USD.CAD.
- Gleitender Durchschnitt und gleitende Standardabweichung passen sich einem langsam wandernden Mittel und einer mit der Zeit steigenden Varianz an und nehmen Gewinn schneller mit.
- In der einfachsten Form ist die lineare Strategie unpraktisch: das maximale Kapital ist vorher unbekannt, und infinitesimale Stückzahlen bei infinitesimalen Preisänderungen sind nicht handelbar.
- Die Strategie auf dem Einheitsportfolio aus EWA, EWC und IGE erreicht eine APR von 12,6 Prozent und eine Sharpe Ratio von 1,4. Die Rendite ist der P&L geteilt durch den Bruttomarktwert der verzögerten Positionen.
- Die Dollarposition je ETF ist das Vielfache des Einheitsportfolios mal Eigenvektor-Stückzahl mal Preis. Das Vielfache ist der negative Z-Score des Einheitsportfolio-Preises, mit Lookback gleich der Halbwertszeit.
- Jährlich neu aufgelegte, nur geringfügig andere ETFs vergrößern die Menge baubarer stationärer Portfolios.
- Übliche Stop-Losses lassen sich bei Mean-Reversion-Strategien logisch nicht einsetzen. Kapitel 8 behandelt, warum das so ist, und welche Risikotechniken passen.
- Praktischer als die lineare Strategie sind Bollinger-Bänder, weil jederzeit null oder eine Einheit gehalten wird und die Kapitalbindung damit nach oben begrenzt ist. Einstieg jenseits von entryZscore Standardabweichungen, Ausstieg bei einem kleineren exitZscore.
- Auf GLD-USO steigen APR und Sharpe Ratio von etwa 10,9 Prozent und 0,59 beim linearen adaptiven Preisspread auf 17,8 Prozent und 0,96 bei Bollinger mit entryZscore 1 und exitZscore 0.
- Der Logpreisspread liegt bei 9 Prozent APR und Sharpe Ratio 0,5. Die Ratio USO/GLD hat eine negative APR; Long und Short haben dort dasselbe Dollarkapital.
- Der Kalman-Handel von EWA-EWC, Einstieg bei einer Prognoseabweichung jenseits der Wurzel von Q, erreicht 26,2 Prozent APR und eine Sharpe Ratio von 2,4.
- Mehrere Bollinger-Niveaus setzen Scaling-in um. Nach Schoenberg und Corwin ist ein einzelner Ein- und Ausstieg im Backtest immer mindestens so gut; bei nicht konstanter Volatilität kann Scaling-in out of sample die realisierte Sharpe Ratio trotzdem verbessern.
- Schrittweises Aussteigen realisiert kleine Gewinne auch dann, wenn die Reihe den Mittelwert nie erreicht.
- Auf VX-Kalenderspreads ist das Signal das Verhältnis Back zu Front, mit 15 Tagen Lookback für Durchschnitt und Standardabweichung; vom 27. Oktober 2008 bis zum 23. April 2012 ergeben sich 17,7 Prozent annualisierte Rendite und eine Sharpe Ratio von 1,5.
- Vor Oktober 2008 schnitt diese VX-Strategie deutlich schlechter ab.
- Dieselbe lineare Strategie auf dem 12-Monats-Kalenderspread von CL erzielt vom 2. Januar 2008 bis zum 13. August 2012 ungehebelte 8,3 Prozent annualisiert und eine Sharpe Ratio von 1,3; die kumulierten Renditen zeigt Abbildung 5.7.
- Die Bollinger-Band-ähnliche Variante shortet das Portfolio aus 0,3906 VX und einem ES, wenn der Wert um eine Standardabweichung der Residuen aus den ersten 500 Tagen nach August 2008 abweicht.
- Auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 beträgt die annualisierte Rendite dieser ES-VX-Strategie 12,3 Prozent bei einer Sharpe Ratio von 1,4.
- Auf dem Crack Spread hat die lineare Strategie in der Phase des Anstiegs bis zum 3. Juli 2008 und des anschließenden Falls negative Renditen.
- Bei CL kauft die kombinierte Regel zum Schluss, wenn der Preis unter dem von vor 30 Tagen und über dem von vor 40 Tagen liegt, geht umgekehrt short und stellt glatt, wenn keine Bedingung erfüllt ist; die annualisierte Rendite ist 12 Prozent bei einer Sharpe Ratio von 1,1.
- Ein Mean-Reversion-Filter auf der Zeitreihen-Momentum-Regel von Beispiel 6.1 verbessert die Renditen und Sharpe Ratios der Kontrakte in Tabelle 6.2 und nimmt zusätzlich IBX, KT, SXF, US, CD, NG und W auf.
- Die Strategie, Aktien mit dem stärksten Verkaufsdruck der Quartale t minus 4 bis t minus 1 zu kaufen und umgekehrt zu shorten, erzielt weitere 7 Prozent annualisiert.
- Das lineare Mean-Reversion-Modell auf S&P-500-Aktien in Kapitel 4 nutzt die kurzfristige querschnittliche Mean Reversion, hält weniger als einen Tag und hat eine Sharpe Ratio von 4,7.
- Stop-Losses sind mit Mean-Reversion-Strategien nicht vereinbar, weil sie dem Einstiegssignal widersprechen.
- Die Gewinnobergrenze ist der Mean, zu dem die Preise zurückkehren; der Verlust einer einzelnen Position ist nicht ebenso gedeckelt und kann einen enormen Drawdown erzeugen.
- Über Jahre gemessene Renditen sind negativ korreliert, die Märkte kehren sich also über sehr lange Perioden um.
- Verliererportfolios aus den 35 stärksten Jahresverlierern schlagen Gewinnerportfolios aus den 35 stärksten Jahresgewinnern in den 60 Monaten nach der Bildung, im Einklang mit Überreaktion und Korrektur; gebildet wurde jedes Jahr von 1933 bis 1978.
- Khandani und Lo 2007 beschreiben ein sehr einfaches kurzfristiges Mean-Reversal-Modell, das über viele Jahre vor Transaktionskosten profitabel ist. Nach Kosten muss die Mean Reversion stark und stetig genug sein. Diese Umstände sucht der Händler.
- Fehlerhafte Quotes in historischen Datenbanken heben die Backtest-Performance: das System kauft ein fiktives Quote weit unter dem gleitenden Durchschnitt und verkauft das nächste korrekte Quote. Vor dem Vertrauen in den Test sind solche Quotes zu entfernen.
- Survivorship Bias lässt das System im Test die Verlierer aus: es würde die später übernommenen Hochläufer shorten und die später konkursreifen Titel kaufen, verliert in beiden Fällen, und diese Titel fehlen in der verzerrten Datenbank. Tabelle 3.1 weist die betroffenen Datenbanken aus.
- Wettbewerb löscht die Arbitragegelegenheiten allmählich. Gehen die Renditen gegen null, sind immer mehr Signale fundamentale Bewertungsänderungen und revertieren nicht.
- Das klassische Paarsystem kauft bei niedrigem Spread und verkauft oder leerverkauft bei hohem Spread. Typisch ist dieselbe Branche, aber dieselbe Branche genügt nicht.
- Ist das Portfolio stationär und bleibt es das, ist das System garantiert profitabel. Eine nichtstationäre Reihe kann trotzdem kurzfristige Umkehrungen handeln.
- Der CAD/AUD-Cross ist recht stationär, beide sind Rohstoffwährungen, und eignet sich damit als Mean-Reversion-System. Kalenderspreads auf denselben Future und Anleihen desselben Emittenten mit verschiedener Laufzeit ebenso.
- Die modifizierte Cuscore-Statistik lautet Q als Summe der Terme (yt minus β̂t mal t) mal t, wobei β̂t der geschätzte aktuelle Steigungskoeffizient ist.
- Eine Trendschätzung bei möglichen Katastrophen nutzt eine Periode von mehreren Vielfachen der Katastrophendauer aus der empirischen Verteilung der Katastrophenbewegungen handelbarer Spreads.
- Die andere Trendschätzung nutzt den Steigungskoeffizienten aus dem EWMA, der für die untersuchte Reihe gewöhnlich als sinnvoll gilt.
- Weil Katastrophenbewegungen fünf Zeitschritte nach Beginn identifiziert werden, schließt die Trendschätzung mindestens die fünf jüngsten Beobachtungen aus.
- Die zweite modifizierte Cuscore-Statistik schätzt den Trend vom geschätzten Beginn der Katastrophe bis eine oder zwei Perioden vor der jüngsten Beobachtung und sucht einen Spike entgegen dem Aufbau.
- Die bislang beste Ausstiegsregel kombiniert die Dauer und die Größe der katastrophischen Bewegung.
- Vor einer Wette muss die Hurdle-Mindestrendite erfüllt sein, damit keine Sammlung von Wetten entsteht, die in der Summe probabilistisch sichere Verlierer sind.
- Beim Pop des Spreads ist die erwartete Rendite ein Bruchteil der Abweichung zwischen Spread und Prognosewert, und die Basisprognose des Popcorn-Prozesses ist eine als EWMA berechnete Konstante.
- Für n korrelierte Ornstein-Uhlenbeck-Assets ist die optimale Log-Nutzen-Strategie selbstfinanzierend, und der Anteilsvektor ist die inverse Rendite-Kovarianz mal den Überschussdriften.
- Bei einem Titel ist der Anteil (a minus b mal Logpreis plus ein halb Sigma zum Quadrat minus Zins) durch Sigma zum Quadrat.
- Der Markt wird auf einem endlichen Intervall als vollständig und friktionslos angenommen; Lemma 2 bestätigt die Vollständigkeit des Mean-Reversion-Marktes.
- Kargin behandelt die entsprechende Mean-Reversion-Strategie unter Liquiditäts- und Kreditgrenzen.
- Transaktionskosten, Bid-Offer-Spreads und Liquiditätsgrenzen beschränken die Anpassungshäufigkeit; Korrekturterme zur Kürzung der Anteile stehen in Lv, Meister und Peters (2008).

## Funktionsweise

- Die einfachsten Techniken und Strategien für mean-revertierende Portfolios sind lineare Modelle, Bollinger-Bänder und der Kalman-Filter.
- Als Eingaben für diese Tests und Strategien kommen Rohpreise, Log-Preise oder Verhältnisse infrage, und es wird gezeigt, welche Wahl am sinnvollsten ist.
- Der Kalman-Filter ist für Trader auf mehrere Arten und in mehreren Strategien nützlich.
- Der Z-Score ist Preis minus gleitender Durchschnitt, geteilt durch die gleitende Standardabweichung; die gehaltene Stückzahl ist der negative Z-Score.
- Bei einem Währungspaar USD.X ist der Marktwert einer Einheit gleich dem Kurs, deshalb setzt die lineare Mean Reversion den Portfoliomarktwert auf den negativen Z-Score von USD.CAD.
- Die tägliche P&L ist der um einen Tag verzögerte Marktwert mal der einfachen Rendite des Kurses.
- Für ein Portfolio werden Einheiten proportional zum negativen Z-Score des Preises des Einheitsportfolios aufgebaut; die Stücke des Einheitsportfolios bestimmt der Johansen-Eigenvektor.
- Die lineare Strategie hält Vielfache des Einheitsportfolios gleich dem negativen Z-Score seines Nettomarktwerts, mit Lookback gleich der gerundeten Halbwertszeit.
- Die Dollarposition je ETF ist dieses Vielfache mal den Eigenvektor-Stücken mal dem Kurs.
- Linear heißt nur, dass die Stückzahl proportional zum Z-Score ist, nicht der Marktwert der Anlage.
- Ein Einheitsportfolio aus genau einer Long- und einer Short-Position heißt Spread.
- Die lineare Fassung setzt die Stückzahl des Einheitsportfolios proportional zur Abweichung seines Marktwerts vom gleitenden Mittel und ist praktisch parameterfrei.
- Die Bollinger-Fassung hält null oder eine Einheit und schaltet bei entryZscore ein und bei exitZscore aus.
- Scaling-in staffelt mehrere Bollinger-Einstiege bei 1, 2, 3 bis N Standardabweichungen und die Ausstiege bei 0, 1, 2 bis N minus 1.
- Der Kalman-Filter ersetzt gleitende Hedge Ratio, gleitenden Durchschnitt und gleitende Standardabweichung durch Steigung, Achsenabschnitt und Prognosefehler-Standardabweichung.
- Für den Log-Preis-Spread sind die Gewichte Kapitalgewichte, und das System muss ständig rebalancieren; der Preis-Spread rechnet mit Stückzahlen.
- Der Überschussreturn eines über Nacht gehaltenen Cross enthält die Log-Preisänderung plus log(1 plus i der Basiswährung) minus log(1 plus i der Quotierungswährung).
- Die übliche lineare Mean-Reversion-Strategie auf VX benutzt das Ratio Back zu Front als Signal und einen Lookback von 15 Tagen für den gleitenden Durchschnitt und die Standardabweichungen.
- Die Bollinger-Band-ähnliche Strategie auf ES und VX shortet das Portfolio, sobald dessen Wert um eine Standardabweichung der Residuen aus dem Trainingsset abweicht.
- Das Trainingsset für diese Regression sind die ersten 500 Tage nach August 2008, und die Standardabweichung der Residuen beträgt 2.047 Dollar.
- Das Pairs-System handelt die Oszillation des stationären Spreads wt um seinen Mittelwert μw: Einstieg bei einer hinreichend großen Abweichung, Auflösung, wenn das Gleichgewicht wiederhergestellt ist.
- Die Parameter γ, μw, α1 und α2 der Fehlerkorrektur lassen sich per Maximum Likelihood oder kleinste Quadrate schätzen. Die Rendite des Portfolios aus einer Aktie long und γ Aktien short ist der Zuwachs des Spreads und unabhängig von μw.
- Eine einfache Mean-Reversion auf dem ES geht short, wenn der Preis plus zwei gleitende Standardabweichungen seines gleitenden Durchschnitts überschreitet, und kauft, wenn er minus zwei unterschreitet.
- Geschlossen wird, wenn der Preis wieder innerhalb einer gleitenden Standardabweichung um den gleitenden Durchschnitt liegt.
- Das System von Amir Khandani und Andrew Lo kauft die Aktien mit der schlechtesten Rendite des Vortags und shortet die mit der besten. Das Papier liegt unter web.mit.edu/alo/www/Papers/august07.pdf.
- Das Gewicht einer Aktie ist der negative Abstand ihrer Tagesrendite von der gleich gewichteten Marktindexrendite, geteilt durch die Zahl der Titel mit endlichem Schluss dieses Tages. Titel ohne gültigen Preis oder ohne gültige Tagesrendite erhalten Gewicht 0. Die tägliche P&L ist die Summe aus dem Gewicht des Vortags mal der Tagesrendite.
- Ohne Transaktionskosten schneidet die Strategie seit 1995 stark ab. Die Autoren nennen für 2006 eine Sharpe Ratio von 4,47.
- Die optimale Haltedauer einer Mean-Reversion-Position kann die Halbwertszeit des Ornstein-Uhlenbeck-Prozesses sein, ln(2)/θ, geschätzt aus der Regression der täglichen Spreadänderung auf den Spread.
- Die Schätzung nutzt die gesamte Spreadreihe, nicht nur die Tage, an denen ein Trade ausgelöst wurde, und ist damit robuster als die Haltedauer direkt aus dem Handelsmodell.
- Für den Spread aus GLD und GDX liefert das Programm eine Halbwertszeit von 10,0037 Tagen. Ungefähr so lange soll man diesen Spread halten, bis er profitabel wird.
- Der Zielpreis ist µ, der historische Mittelwert. Ausgestiegen wird, wenn entweder der Zielpreis oder die Halbwertszeit erreicht ist.
- Ein Reversal-Einstieg empfiehlt nie einen Stop. Sinnvoller ist der Ausstieg über Haltedauer oder Gewinnobergrenze. Eine Gewinnobergrenze kann gesetzt werden, wenn die Umkehr die gegenüberliegende Einstiegsschwelle trifft.
- Die einzige genannte Ausnahme für einen Stop ist ein plötzlicher Wechsel in ein Momentum-Regime wegen jüngster Nachrichten.
- Evolutionary Operation überwacht neben dem gehandelten Modell weitere Frequenzen, also andere Kalibrierungen, um anhaltende Änderungen der Reversion von lokalem Rauschen zu trennen.
- Eine Frequenz dominiert die benachbarten Frequenzen nie Monat für Monat in tatsächlicher und simulierter Performance; das normale Ausmaß dieses Rauschens muss bekannt sein, damit eine kurze Unterperformance nicht als nötiger Modellwechsel gelesen wird.
- Über mehrere Jahre heben sich Trends in der Reversionsantwort von der lokalen Variation ab; ist ein solcher Trend erkannt, wird die Kalibrierung des gehandelten Modells angepasst.
- Prognosefehler-Muster erlauben reichere Reaktionen auf Verluste als ein pauschaler Stop in Form eines einfachen Prozentverlusts.
- Nach einem großen Prognosefehler wird überwacht: wandert der Spread in die alte Spanne zurück, ist kein Eingriff nötig; bleibt er auf dem neuen Niveau, wird dieses Wissen ins Modell gegeben, beim EWMA durch einen einmalig erhöhten Diskontfaktor.
- Das Paarportfolio setzt Wetten auf Paare, die nach Branche, Kapitalisierung und Kurs-Gewinn-Verhältnis gematcht sind.
- Der Spread ist das logarithmische Kursverhältnis; das Prognosemodell ist ein Dynamic Linear Model erster Ordnung mit näherungsweise GARCH-artiger Varianz.
- Der Einstieg erfolgt bei einer annualisierten Abweichung von der Prognose um 15 Prozent oder mehr; alle Signale werden genommen, gehalten bis zum Ausstiegssignal, ohne Rebalancing und ohne Stop-Loss.
- Das Faktormodell ist wie in Kapitel 3 gebaut, die Optimierung zielt auf annualisierte 15 Prozent, und die Positionen werden täglich nach Prognosen und Faktorexposures neu gewichtet.
- Simulationsstudien ohne Managerbeimischung zeigen Faktormodelle widerstandsfähiger als reine Spread-Modelle und eine schnellere Rückkehr zu positiven Renditen.
- Die Beurteilung wird dadurch verkompliziert, dass Manager bei anhaltenden und kumulativ großen Verlusten handeln; die Mischung aus Modell und Manager lässt sich nicht identifizieren.
- Stochastische Resonanz ersetzt den Ausstieg bei der Prognose 0 durch ein Intervall um 0: Eingang bei a, Ausgang bei b und nicht bei c.
- Bessere Modelle sind von sich aus adaptiv: eine anhaltende Änderung, etwa der Kursvolatilität, wird automatisch erkannt und das Modell neu kalibriert.
- Wirksame adaptive Modelle brauchen das Anhalten des neuen Zustands.
- Folgen Änderungen erst in die eine und dann in die andere Richtung, kann ein adaptives Modell scheitern; dann ist Starrheit die bessere Wette.
- Die Wahl der Kalibrierung, bei der starr zu bleiben ist, und der Zeitpunkt, Starrheit anzulegen oder abzulegen, sind eine Kunst; einige Modellierer sind darin außerordentlich begabt, die meisten hoffnungslos.
- Die Versuchung zu basteln, wenn es schlecht läuft, ist für viele unwiderstehlich, besonders ohne festes Verständnis des ausgebeuteten Prozesses und der Wirkung verletzter Annahmen.
- Ein Monitor fragt wiederholt, ob die Daten die Modellannahmen verletzen und welche Annahmen nicht erfüllt sind.
- Passt sich ein Modell häufig an, hin und her, wiederholt in eine Richtung oder kumulativ zu stark, ist ein Eingriff des Modellierers erwünscht.
- Steigt die Kursvolatilität um eine hinreichende Marge, kalibriert das Feedback das Modell neu; wiederholte Anpassungen außerhalb des Bereichs, in dem das Modell bekanntermaßen ausreicht, sind ein Warnzeichen.
- Feed-forward steht Managern typischerweise nicht zur Verfügung, weil sich die Umgebungsbedingungen nicht so ändern lassen, dass ein gewünschtes Kursmuster erzwungen wird.
- Die Cuscore-Statistik nach Box und Luceño 1987 zur Erkennung einer Trendänderung ist Q gleich der Summe von (yt minus β mal t) mal t, wobei β die reguläre Steigung und t der Zeitindex ist.
- Im Beispiel steigt die Steigung von 1,0 auf 1,3 ab Zeitpunkt 10, ein Anstieg von 30 Prozent; ohne die gestrichelte Fortsetzung wäre der Knick kaum zu sehen, während der Cuscore von einem konstanten zu einem exponentiellen Anstieg wechselt.
- Mit addiertem Rauschen aus einer Student-t-Verteilung mit fünf Freiheitsgraden, schwereren Rändern als die Normalverteilung, signalisiert der Cuscore bis Zeitpunkt 15 eine hohe Wahrscheinlichkeit einer Trendzunahme und ein oder zwei Perioden später praktische Sicherheit.
- In den Beispielen war β auf den bekannten Wert 1,0 gesetzt; Finanzreihen liefern die Änderungsrate nicht mit, man muss mit den rohen Beobachtungen arbeiten.
- Ein exponentiell gewichteter lokaler Durchschnitt des Trends vor der Katastrophe wird verunreinigt; das ist ein Henne-Ei-Problem.
- Die Anwendung des Popcorn-Modells auf den Katastrophenprozess liefert eine Rendite von null.
- Vor 2002 gilt der Popcorn-Prozess, nach Mitte 2004 der Katastrophenprozess, und die 18 Monate dazwischen sind von Störungen beherrscht.
- Vor 2003 war die Spread-Volatilität fast doppelt so hoch wie Ende 2004.
- Ein ähnlicher vom Modell erfasster Bruchteil bei geschrumpfter Varianz senkt die Rendite; kürzere Dauer und höhere Frequenz erhöhen die Wettenzahl und wirken teilweise entgegen, die Transaktionskosten wirken zurück.
- Im rauschfreien Archetyp hat das erste Segment die Steigung 0,5 und das zweite die Steigung 1,5; ohne Steigungsänderung ist der Cuscore identisch null.
- Qbtrue ist von t gleich 1 bis t gleich 20 identisch null, wechselt bei t gleich 21 von β gleich 0,5 auf β gleich 1,5 und wächst danach linear, weil die Abweichungen zur neuen Basis konstant sind, während der Standard-Cuscore schneller als linear wächst.
- Die lokale Steigung aus dem EWMA ist β̂t gleich 0,25 mal (EWMA zum Zeitpunkt t minus EWMA zum Zeitpunkt t minus 4).
- Das lineare Wachstumsmodell in Pole, West und Harrison 1994 parametrisiert lokales Mittel und Trend, aktualisiert Schätzungen und Prognosen dynamisch und diagnostiziert eine Änderung der Steigung formal.
- Der Mean-Reversion-Simulator handelt einen mean-revertierenden Prozess nach den Regeln aus Kapitel 6.
- Der Tab „Normal Noise simple“ verwendet eine abgeänderte Einstiegsregel für einen Basiswert, der einem Ornstein-Uhlenbeck-Prozess mit normalverteilten Innovationen der Standardabweichung eins folgt.
- Der Tab „normal noise exact“ skaliert den Einstieg nach der optimalen Regel aus Gleichung 6.28.
- Die Fat-tailed-Tabs simulieren denselben Trade mit t-verteiltem Rauschen und führen damit Exzess-Kurtosis ein.

## Voraussetzungen

- Voraussetzung für den profitablen Handel ist, dass die Reihe mean-reverting ist und die Halbwertszeit kurz genug für den eigenen Zeithorizont.
- Lookback gleich der gerundeten Halbwertszeit vermeidet die Brute-Force-Optimierung eines freien Parameters anhand der Strategieperformance.

## Anwendung im Trading

- Beispiele werden aus Interday- und Intraday-Aktienmodellen, ETF-Paaren und -Triplets, ETFs gegen ihre Komponentenaktien, Währungspaaren sowie Futures-Kalender- und Intermarket-Spreads gezogen.
- Fundamentale Überlegungen können erklären, warum ein bisher sehr profitables ETF-Paar sich vorübergehend löst, und daraus eine verbesserte Strategie bauen.
- Bei Währungen wird erklärt, warum schon die Renditeberechnung einem Aktienhändler fremd sein kann und wann Rollover-Zinsen wichtig sein können.
- Mehrere Futures-Strategien lassen sich aus einem einfachen mathematischen Modell der Futures-Preise ableiten. Backwardation und Contango werden grafisch und mathematisch gezeigt, und Spot-Renditen werden den Roll-Renditen gegenübergestellt.
- Der Volatility-Future VX kann die Grundlage einiger recht lukrativer Strategien sein.
- Auf dem CL-12-Monats-Kalenderspread ergibt die lineare Mean-Reversion-Strategie vom 2. Januar 2008 bis zum 13. August 2012 eine ungehebelte annualisierte Rendite von 8,3 Prozent bei einer Sharpe Ratio von 1,3.
- Auf dem VX-Kalenderspread ergibt sie vom 27. Oktober 2008 bis zum 23. April 2012 eine annualisierte Rendite von 17,7 Prozent bei einer Sharpe Ratio von 1,5.
- Auf dem Testset vom 29. Juli 2010 bis zum 8. Mai 2012 ergibt die ES-VX-Strategie eine annualisierte Rendite von 12,3 Prozent bei einer Sharpe Ratio von 1,4.
- Auf dem Crack Spread zeigt die lineare Mean-Reversion-Strategie negative Renditen über den beschriebenen Anstieg vom 9. März 2007 bis zum 3. Juli 2008 und den scharfen Fall danach.
- Ein Portfolio aus Mean-Reversion-Systemen erreicht zusammen mit Momentum-Strategien höhere Sharpe Ratios und kleinere Drawdowns als jedes der beiden Systeme allein.
- Eine negative und statistisch signifikante serielle Korrelation legt eine Strategie nahe, nach Perioden mit negativen Renditen zu kaufen und nach Perioden mit positiven Renditen zu verkaufen.
- Die Korrelation muss groß genug sein, damit die Gewinne die Transaktionskosten dieser Strategie decken.
- Die zwei Wetten und die Spread-Rendite verallgemeinern sich vom Paar auf allgemeinere statistische Arbitragen.
- Der erwartete Reversionsbetrag steuert den Gesamtgewinn einer Richtungswette. Das Verhältnis von Gewinn- zu Verlustbewegungen steuert einen Teil der Gewinnvolatilität. Bei gleicher unbedingter Preisverteilung senkt ein höheres Gewinner-Verlierer-Verhältnis die Gewinnvarianz.
- Stop-Loss-Regeln und die Einsatzgröße verändern die Ergebnisse so stark, dass allgemeinere Absolutaussagen unklug sind.
- Ohne aktienspezifische Ereignisse sollte höhere Spread-Volatilität aus einem gut kalibrierten Modell höhere Renditen erzeugen. 2000 lag über 2001 in Spread-Volatilität und Statistical-Arbitrage-Rendite.
- Ein Trendhandelsalgorithmus lässt sich mit einer Mean-Reversion-Strategie ergänzen, die negativ zur Trendfolge korreliert.
- Dieselbe Ergänzung, das Opfern von Rendite zur Risikosenkung oder das langsame Schließen von Positionen im Drawdown kann Overfitting sein.

## Regeln und Kriterien

- entryZscore und N werden auf einem Trainingsset optimiert, der Lookback kann optimiert oder gleich der Halbwertszeit gesetzt werden.
- Beim Verhältnis werden Long- und Short-Seite mit demselben Dollarkapital gefahren.
- Beim Kalman-Beispiel ist der Einstieg jenseits einer Prognose-Standardabweichung und der Ausstieg, sobald der Fehler dieses Band wieder nach innen kreuzt.
- Feste Stückzahl je Bestandteil über die Trade-Dauer: Hedge Ratios aus der Preisreihe; feste Marktwerte je Bestandteil: Hedge Ratios aus der Log-Preisreihe.
- Bei Währungspaaren wird oft das Ratio statt des Spreads als Indikator verwendet.
- Können Hedge Ratio, Mittel und Standardabweichung eines Spreads künftig variieren, werden ein gleitender Look-back oder der Kalman-Filter eingesetzt.
- Eine praktische lineare Umsetzung sind Bollinger-Bänder mit Scaling-in.
- Der erwartete Preis wird aus dem letzten Trade, Preis und Größe, mit dem Kalman-Filter aktualisiert.
- Buy-on-Gap: Aktien nahe der Eröffnung, deren Rendite vom Vortagestief zum Open kleiner als minus eine Standardabweichung der Close-to-Close-Renditen der letzten 90 Tage ist, deren Open über dem 20-Tage-Schlussdurchschnitt liegt, davon die 10 mit der niedrigsten Rendite seit dem Vortagestief, sonst die ganze kürzere Liste, und Liquidation aller Positionen zum Marktschluss.
- Die Begründung ist Panikverkauf zum Open an Tagen, an denen die Aktienindex-Futures vor der Eröffnung unten sind; danach soll die Aktie über den Tag allmählich steigen, und Regel 2 ist ein Momentum-Filter.
- Die Short-Spiegelung shortet Aktien, die um eine Standardabweichung nach oben gappen und noch unter dem 20-Tage-Durchschnitt liegen.
- Genannte Varianten handeln Long- und Short-Seite zugleich, sind long Aktien und short Index-Futures, kaufen mehr Titel bei Sektorbegrenzung, verlängern das Kaufzeitfenster über die Eröffnung hinaus oder setzen Intraday-Gewinnobergrenzen.
- Die SPY-Arbitrage nimmt im Training 2007 alle Aktien, die im Johansen-Test mit mindestens 90 Prozent mit SPY kointegrieren, bildet ein gleichgewichtetes Long-only-Portfolio, prüft dessen Kointegration auf Logpreisen erneut und handelt dann die lineare Mean-Reversion-Strategie mit Look-back 5.
- Das lineare Long-Short investiert jeden Tag das Bruttokapital von 1 Dollar nach wi gleich minus (ri minus Durchschnitt) geteilt durch die Summe der absoluten Abweichungen, nahe dem Schluss; die Intraday-Fassung bestimmt die Gewichte aus der Rendite vom vorigen Schluss zum Open und liquidiert zum Schluss.
- Neben der relativen Rendite kann das Kurs-Gewinn-Verhältnis zum Rangieren dienen, mit Gewinnen des letzten Quartals oder mit projizierten Gewinnen von Analysten oder Unternehmen.
- Das Währungssystem ist eine lineare Mean-Reversion-Strategie: Johansen auf einem rollierenden Trainingsfenster von 250 Tagen für die Hedge Ratio, Look-back 20 für Mittel und Standardabweichung, Zahl der Einheiten minus dem Z-Score des Portfolio-Marktwerts.
- Gehandelt werden AUD.USD und CAD.USD, nicht das Cross mit Hedge Ratio eins; gekauft werden soll CAD, wenn CAD.USD deutlich unter AUD.USD liegt.
- Die einfachere Fassung handelt das fertige Paar AUD.CAD, Look-back 20, und addiert die Overnight-Rollover-Zinsen; mittwochs wird der AUD-Zins verdreifacht, donnerstags der CAD-Zins.
- Der CL-Kalender-Spread nutzt das hoffentlich mean-reverting γ als Signal, mit Look-back gleich der gerundeten Halbwertszeit von etwa 36 Tagen.
- Je Tag wird ein Far- und ein Near-Kontrakt gewählt: Haltedauer 3 Monate oder 61 Handelstage, Rollen 10 Tage vor Verfall des Near-Kontrakts, Verfälle ein Jahr auseinander; zunächst long Far und short Near, und bei positivem Z-Score werden die Positionen umgekehrt.
- Die ungehebelte Tagesrendite ist der P&L geteilt durch 2, weil zwei Kontrakte im Spread sind.
- Mean-Reversion-Regeln geben das Konzept vor, dass eine Datenreihe zu ihrem Mittelwert zurückkehrt, sobald sie gegenüber den jüngeren Werten extrem hoch oder extrem tief liegt.
- Soll das Portfolio während des Trades eine feste Stückzahl halten, werden die Hedge Ratios aus den Preisreihen bestimmt. Sollen die Marktwerte der Bestandteile fest bleiben, aus den Log-Preisreihen.
- Für Währungspaare ist das Verhältnis oft ein besserer Indikator als der Spread.
- Können Hedge Ratio, Mittel und Standardabweichung eines Spreads künftig variieren, helfen ein gleitender Lookback oder der Kalman-Filter.
- Scaling-in ist im Backtest oft nicht optimal, im Live-Handel aber häufig nützlich, weil Volatilitäten und Wahrscheinlichkeiten sich ändern.
- Den erwarteten Preis aus dem letzten Trade, also aus Preis und Größe, führt der Kalman-Filter dynamisch nach.
- Buy-on-Gap wählt nahe der Eröffnung Aktien, deren Rendite vom Tief des Vortags bis zur heutigen Eröffnung unter minus einer Standardabweichung liegt. Die Standardabweichung kommt aus den Close-to-Close-Renditen der letzten 90 Tage. Das sind die nach unten gegappten Aktien.
- Zusätzlich muss der Eröffnungskurs über dem 20-Tage-Durchschnitt der Schlusskurse liegen.
- Gekauft werden die zehn Titel dieser Liste mit der niedrigsten Rendite seit dem Tief des Vortags. Sind es weniger als zehn, wird die ganze Liste gekauft. Alle Positionen werden zum Marktschluss glattgestellt.
- Vom 11. Mai 2006 bis 24. April 2012 beträgt die annualisierte Rendite 8,7 Prozent und die Sharpe Ratio 1,5.
- Die Begründung: sind die Aktienindex-Futures vor der Eröffnung unten, leiden manche Aktien überproportional unter Panikverkäufen zur Eröffnung und erholen sich im Tagesverlauf.
- Die Durchschnitts-Regel ist ein Momentum-Filter. Nur wenig gefallene Aktien kehren eher um, weil stark gefallene oft negative Nachrichten wie schlechte Gewinnmeldungen haben, und nachrichtengetriebene Einbrüche seltener umkehren.
- Ein Kurs über einem langfristigen Durchschnitt zieht Verkaufsdruck länger orientierter Long-only-Fonds an. Der Liquiditätsbedarf zur Eröffnung überzeichnet den Abwärtsdruck, und solche Bewegungen kehren eher um als fundamentale.
- Eine Fassung ohne diese Durchschnitts-Regel litt ab 2009 unter abnehmenden Renditen. Die reine Long-Ausrichtung erschwert das Risikomanagement, und die kleine Zahl gehandelter Aktien begrenzt die Kapazität.
- Das Spiegelbild shortet Aktien, die um eine Standardabweichung nach oben gappen und dennoch unter ihrem 20-Tage-Durchschnitt liegen: 46 Prozent annualisierte Rendite und Sharpe Ratio 1,27 über denselben Zeitraum, bei steilerem Drawdown und Leerverkaufsbeschränkung.
- Varianten handeln Long und Short zugleich, hedgen Long-Aktien mit Short-Index-Futures, begrenzen die Titel je Sektor, verlängern das Kaufzeitfenster über die Eröffnung hinaus oder setzen Intraday-Gewinnobergrenzen.
- Das SPY-System sucht im Trainingsjahr 2007 alle Aktien, die im Johansen-Test mit mindestens 90 Prozent mit SPY kointegrieren, bildet daraus ein gleichgewichtiges Long-only-Portfolio und prüft die Kointegration mit SPY auf Log-Preisen erneut, weil täglich auf konstantes Kapital je Aktie rebalanciert wird.
- Auf dem Testzeitraum 2. Januar 2008 bis 9. April 2012 läuft die lineare Mean Reversion mit einem im Rückblick auf 5 fixierten Lookback. Die annualisierte Rendite ist 4,5 Prozent, die Sharpe Ratio 1,3, und die Performance fällt, solange Bestandteile und Hedge Ratios nicht nachtrainiert werden.
- Das lineare Long-Short-Modell von Khandani und Lo setzt nahe dem Schluss für jede Aktie eines Index wie S&P 500, S&P 1500 oder Russell 2000 ein Kapital proportional zur negativen Abweichung ihrer Tagesrendite vom Durchschnitt, normiert auf 1 Dollar Brutto.
- Auf dem S&P 500 vom 2. Januar 2007 bis 30. Dezember 2011 sind annualisierte Rendite 13,7 Prozent und Sharpe Ratio 1,3. Die Strategie ist parameterfrei und nahezu dollarneutral. Ab Anfang 2008 ist der Test echt out of sample, weil sie 2007 veröffentlicht wurde.
- Die Intraday-Variante bestimmt die Gewichte aus der Rendite vom vorigen Schluss zur heutigen Eröffnung und stellt zum Schluss glatt: 73 Prozent annualisierte Rendite und Sharpe Ratio 4,7, bei verdoppelten, im Backtest fehlenden Transaktionskosten und Signalrauschen an der Eröffnung.
- Beispiel 5.1 handelt AUD.USD gegen CAD.USD mit einer Hedge Ratio ungleich eins, also nicht als Kreuzkurs AUD.CAD. Der Johansen-Test läuft auf den Log-Preisen der vorangehenden 250 Tage, genommen wird die erste Spalte des Eigenvektors.
- Mittel und Standardabweichung nutzen 20 Tage. Die Stückzahl des Einheitsportfolios ist der negative Z-Score, die Marktwerte in USD sind Stückzahl mal Hedge Ratio mal Preis.
- Die Tagesrendite ist der Gewinn geteilt durch den gesamten Bruttomarktwert am Ende des Vortags. Nach Ausschluss der ersten 250 Tage sind annualisierte Rendite 11 Prozent und Sharpe Ratio 1,6, vom 18. Dezember 2009 bis 26. April 2012.
- Gekauft wird CAD, wenn CAD.USD deutlich unter AUD.USD liegt. Live entspricht der Kauf einer Einheit CAD.USD dem Verkauf von 1/y Einheiten USD.CAD.
- Beispiel 5.2 handelt den fertigen Kreuzkurs AUD.CAD und hält über 17:00 Uhr ET, deshalb mit Rollover. Die Position ist das negative Vorzeichen von Schluss minus 20-Tage-Durchschnitt.
- Die Überschussrendite addiert log(1 + Zinssatz AUD) minus log(1 + Zinssatz CAD) zur Log-Preisänderung. Der AUD-Rollover wird mittwochs verdreifacht, der CAD-Rollover donnerstags.
- Diese Fassung erzielt 6,2 Prozent annualisierte Rendite bei einer Sharpe Ratio von 0,54, ohne Rollover 6,7 Prozent und 0,58, und bleibt damit deutlich schwächer als die ungleiche Hedge Ratio. Der annualisierte durchschnittliche Rollover beträgt fast 5 Prozent.
- Der Log-Marktwert eines Kalenderspreads, long der ferne und short der nahe Kontrakt, ist die Rollrendite mal (T1 − T2). Weil die Fälligkeiten fest sind, erzeugt die Rollrendite die Signale.
- Die Halbwertszeit der CL-Rollrendite ist etwa 36 Tage, aus minus log(2) geteilt durch die Steigung der Regression der Änderung auf den verzögerten Wert. Lookback von Mittel und Standardabweichung ist diese gerundete Halbwertszeit.
- Gehalten wird ein Paar 61 Handelstage, gerollt wird zehn Tage vor Verfall des nahen Kontrakts, und die Fälligkeiten liegen ein Jahr auseinander. Bei positivem Z-Score drehen die Vorzeichen von long fern und short nah.
- Die ungehebelt Tagesrendite teilt den Gewinn durch 2, weil zwei Kontrakte gehalten werden. Vom 2. Januar 2008 bis 13. August 2012 sind annualisierte Rendite 8,3 Prozent und Sharpe Ratio 1,3.
- Dieselbe lineare Regel auf VX-Kalenderspreads lässt sich mit der Gleichung für gehandelte Basiswerte nicht begründen: VIX wird nicht gehandelt, die Log-Preise gegen die Restlaufzeit liegen nicht auf einer Geraden, und die Formeln von Dupoyet, Daigler und Chen (2011) erklären die Mean Reversion nicht.
- Sei η die Kosten eines Pairs-Geschäfts und die Zielabweichung so gewählt, dass ihr Doppeltes größer als η ist. Dann wird eine Aktie 1 gekauft und γ Aktien 2 geshortet, wenn wt gleich μw minus der Zielabweichung ist, und aufgelöst, wenn wt gleich μw plus der Zielabweichung ist. Der Nettogewinn ist das Doppelte der Zielabweichung minus η.
- Alternativ wird bei Rückkehr auf μw aufgelöst, sofern die Zielabweichung größer als η ist. Der Nettogewinn ist dann die Zielabweichung minus η, bei mehr Transaktionen und kürzerer Haltedauer.
- Für BHP und VALE wird die Zielabweichung auf 0,045 gesetzt, etwas größer als ein Standardfehler des Spreads von 0,044. Unter Normalität liegt die Wahrscheinlichkeit einer solchen Abweichung vom Mittel bei etwa 30 Prozent.
- Der Logreturn jedes so definierten Pairs-Geschäfts ist das Doppelte von 0,045, also 0,09. Die Handelsgrenzen sind der Mittelwert 1,81 sowie 1,81 plus und minus 0,045; γ̂ beträgt 0,718.
- Die ersten Paarregeln sind schlichte mathematische Ausdrücke des sichtbaren Spread-Bildes, keine Modelle eines erklärenden Prozesses, und sie waren mehrere Jahre lang außerordentlich profitabel.
- Für den CAL-AMR-Spread von minus 2 bis 6 Dollar lautet Regel 1: bei 4 Dollar eingehen und bei 0 Dollar auflösen. In den Kalenderjahren 2002 und 2003 gibt es damit einen einzigen Trade, die Entdeckung von 1985 im Großen über Tausende Paare.
- Regel 2, eine Turtle-Variante, ersetzt das Auflösen bei 0 Dollar durch die Umkehr von Long und Short. Stets wird eine Position gehalten, und es entstehen mehr Trades und größere Gewinne ohne zusätzliche Arbeit.
- Regel 3 fügt einen zweiten Einstieg hinzu: eine weitere Wette auf die Schrumpfung, wenn der Spread 6 Dollar erreicht. Im ersten Quartal 2002 läuft CAL-AMR von 7 Dollar auf 1 Dollar.
- Die verdoppelten Schrumpfungswetten steigern den Gewinn in den Jahren 2002 und 2003 um 150 Prozent. Gegen Regel 2 ist der Zuwachs 2002 kleiner, weil die Umkehrwette gleich bleibt; 2003 lief die Position ohne Umkehr ins Jahr 2004.
- 1985 variierten Spreads routinemäßig noch weiter als in den Beispielen des Kapitels.
- Die Ansätze reichen vom alten einfachen Paarschema bis zu dynamischen nichtlinearen Modellen mit neuronalen Netzen, Wavelets und Fraktalen; Musterverfahren aus Statistik, Physik und Mathematik wurden erprobt und in vielen Fällen wieder aufgegeben.
- Spätere Entwicklungen verbanden Handelserfahrung, weitere Beobachtung, Experiment und Theorie aus Ingenieurwesen und Physik, von der Hochenergiephysik bis zur Strömungslehre, mit Wahrscheinlichkeitstheorie bis zu Differenzial- und Differenzengleichungen.
- Sobald man über ein Paar oder eine kurze Historie hinausgeht, ist die Kalibrierung der Regeln das unmittelbare Problem.
- Die Kalibrierung des ersten Beispiels versagt am CAL-AMR-Spread 2000, der über 20 Dollar läuft, das Dreifache von Abbildung 2.1. Regel 3 ginge im Januar bei 4 und 6 Dollar ein, der Spread stünde bis Juli über 20 Dollar, die Verluste am Jahresende noch offen. Die Grundform der Regeln trägt, wenn neu kalibriert wird.
- Automatisch mit 20 Prozent Marge: Spanne minus 2 bis 7 Dollar ergibt für Regel 1 Einstieg 5 Dollar und Ausstieg 0 Dollar. Spanne 3 bis 22 Dollar ergibt 18 und 7 Dollar und einen profitablen Trade im Jahr 2000. Die fremde Kalibrierung 4 und 6 Dollar gegen 0 erzeugt großen Mark-to-Market-Verlust.
- Über drei Monate ist die Short-Grenze das Maximum minus 20 Prozent der Spanne und die Kaufgrenze das Minimum plus 20 Prozent, ein Fünftel der jüngsten Spanne. Am Spread 2000 bis 2003 sind das Out-of-Sample-Grenzen aus öffentlich verfügbarer Historie und damit handelbar, zeitweise schlechter als Augengrenzen, aber für die Erkennung brauchbar.
- Regel 2 auf diesen Grenzen: 19 Trades ohne das erste Quartal 2000, weil die Daten für die Grenzen nicht reichen, davon 4 Verlierer und 15 Gewinner. Beide Seiten zeigen erhebliche Mark-to-Market-Verluste, bevor am Ende Gewinne kommen. Die Spread-Volatilität ist von 2000 bis 2003 deutlich gesunken.
- Die Kalibrierung von 2000 auf 2002 bis 2003 anzuwenden, erzeugt keine Trades und versäumt Gelegenheiten; veraltete Historie kann auch sehr teure Wetten setzen. Wie viel Historie zu nutzen ist, bleibt fortlaufend kritisch. Die Beispiele nahmen zwei Jahre und ein Jahr.
- Extreme schwanken stark, deshalb die Marge von 20 Prozent. Selbst wenn historisch schon die größten 10 Prozent der Spread-Auslenkungen ein Geschäft trügen, wäre diese Marge unklug, weil künftige Extreme andere sind. In einer ruhigen Phase werden wenige Gelegenheiten erkannt, obwohl profitable Bewegungen da sein können. Eine volatile Phase erhöht die Mark-to-Market-Schwankung, nicht aber einen Rückgang von Geschäft oder Gesamtgewinn. Lieber konservativ eine größere Marge.
- Die meisten Umsetzungen setzen Long- und Short-Grenzen als Abstände von der Mitte. Bollinger-Bänder sind das klassische Beispiel. Die quadrierte Standardabweichung gibt Extremen extra Gewicht. Robust heißt: extremste Werte vor Mittel und Standardabweichung ausschließen oder heruntergewichten.
- Das zwanzigste und das achtzigste Perzentil wären ähnlich robust, werden aber selten gesehen und sind in diesen einfachen Regeln operativ ohne praktische Bedeutung. Bedeutung gewinnen sie, wo Modelle anspruchsvoller sind und Asymmetrie merkantile Folgen hat.
- Es gibt keine eindeutige Beziehung zwischen Standardabweichung und Spannweite. Viele lesen Mittel plus oder minus eine Standardabweichung als zwei Drittel und plus oder minus zwei als 95 Prozent und setzen damit Normalität voraus. Finanzdaten sind asymmetrisch und schwerschwänzig gegenüber der Normalverteilung; normale Schwanzwahrscheinlichkeiten unterschätzen gewöhnlich das Risiko. Die empirische Verteilung vermeidet die meisten dieser Fehler. Standardabweichungen werden benutzt, weil sie analytisch leichter sind als Extreme und bei angenommener Normalität definierend.
- In den späten 1980er- und frühen 1990er-Jahren war der praktische Wert dieser Feinheiten gering: Reversion war so breit, dass gute Renditen nur durch absichtlich schlechte Praxis ausblieben. Dieses Umfeld ist seit mehreren Jahren weg. Sanken Branchenvolatilitäten, Versorger nach Gatev und anderen, wurden rohe Standardabweichungsregeln unbrauchbar, weil die erwartete Traderendite unter die Transaktionskosten fiel. Eine Untergrenze der Mindestrendite je Trade behob das und wurde später ein Risikowerkzeug.
- Der frühe theoretische Archetyp war die Sinuswelle. Der Popcorn-Prozess, yt gleich It mal sin(t) mit It gleich 1 oder minus 1, erlaubt aufeinanderfolgende ferne Gipfel oder ferne Täler ohne gegenüberliegendes fernes Extrem. Regel 4 steigt bei k Standardabweichungen ein und löst am Mittel auf. Im Bild: Turtle ein Trade mit 2 Dollar, Popcorn vier Trades mit 4 Dollar und Zeiten ohne Kapital. Stochastische Resonanz ändert diesen Ausstieg. Ausgearbeitete Modelle folgen eher dem Popcorn-Prozess als dem Turtle Trade.
- AMR ist um die Sabre-Abspaltung vom 16. März 2000 bereinigt; unbereinigt fiele der Schluss über Nacht von 60 auf 30 Dollar. Die Bereinigung läuft rückwärts, die jüngeren Preise bleiben, im Januar 2000 lag das handelbare Niveau bei etwa 60 Dollar. Die Richtung ist Geschmack, die Konsistenz Pflicht. Renditereihen aus bereinigten Preisen sind eindeutig, die meiste Analyse läuft deshalb in Renditen. Die Bereinigung von Unternehmenereignissen, einschließlich Dividenden und Splits, ist entscheidend für die richtige Gewinnrechnung.
- Früh war jedes Paar innerhalb grober Branchengruppen ein Kandidat, das Risikomanagement rudimentär mit Barra und Ausgleich der Faktorexposures außerhalb des Paarbuchs. Ein Korrelationsfilter auf zum Beispiel zwei Jahren Tagesdaten behielt nur Paare über einem Minimum. Das beste Reversionsmuster erzeugt gerade niedrige oder negative Korrelation; sie auszuschließen kann kurzfristig Gewinn kosten und verbessert langfristig das Risiko.
- Das Reversionsmodell wird auf lokale Daten angewendet: Interaktien-Volatilitäten werden mit einem Gewichtungsschema geschätzt, das ältere Daten diskontiert.
- In den früher geprüften Regeln wurde ein festes Fenster von 60 Tagen gewählt; die Handelsgrenzen des Spreads folgen entweder direkt aus der Spreadspanne oder aus der empirischen Standardabweichung der Spreadverteilung.
- Täglich nachgeführte Schätzungen verschieben Ein- und Ausstieg; täglich nachgeführte Liquiditätsschätzungen ändern die Handelsgröße und die Portfoliokonzentration, auch wenn das Modell selbst unverändert bleibt.
- Zum Vergleich wurden die Grenzen auch als Maximum minus 20 Prozent und Minimum plus 20 Prozent der Spanne über ein 60-Tage-Fenster gesetzt; die Standardabweichungsbänder des CAL–AMR-Spreads sind Mittel plus oder minus eine Standardabweichung über 60 Tage.
- Die Mittel-plus-minus-Standardabweichung-Regeln stammen nicht aus formaler Modellschätzung, sondern aus Augenschein, bilden aber ein Modell mit der genannten Prognosefunktion.
- Eine klassische Pair-Strategie mit dynamischem linearen Modell erster Ordnung auf Large-Cap-Aktien hat eine Haltedauer von etwa zwei Wochen.
- Ist der heutige Spread größer als der erwartete mittlere Spread, wird auf einen morgen kleineren Spread gesetzt, andernfalls auf einen größeren; die Wette wird gesetzt, sobald der Schluss den heutigen Spread feststellt.
- Bedingt sind drei Viertel dieser Wetten Gewinner, und weil jede Seite des Medians die Hälfte der Zeit eintritt, sind über alle gesetzten Wetten drei Viertel Gewinner, sofern die Stetigkeits- und Unabhängigkeitsbedingungen gelten.
- Der Ausstieg bei Prognose null wird ersetzt durch einen Ausstieg ein wenig jenseits der Null, auf der anderen Seite des Einstiegs, kalibriert an der jüngeren Schwankung um das Mittel; Volatilitätsmodelle können dieses Wenig setzen.
- Prognosen kleiner als die Handelskosten werden verworfen; im Durchschnitt liegt die erwartete Rendite der behaltenen Trades über den Kosten.
- Bei einer Trefferquote von (50 plus ε) Prozent müssen die 2ε Prozent Nettogewinner die Kosten aller Wetten decken, nicht die durchschnittlichen Kosten einer Wette.
- Regel 3 verdoppelt die Spread-Wette, wenn der Spread hinreichend groß wird; die typische Bahn der Ursprungswette ist eine J-Kurve aus anfänglichem Verlust, Aufholung und Gewinn in der Verdopplungsphase.
- Bei defaktorisierten Renditen soll die Strategie gewinnen, wenn viele Wetten gesetzt werden und das Prognosemodell, etwa EWMA oder Autoregression, etwas Kraft hat; die Größe der Prognose steuert, ob gesetzt wird, und die Portfolios werden auf Risiko optimiert.
- Die grundlegende Reversionsstrategie setzt je eine Kauf- und eine Verkaufswette, sobald der Spread eine Schwelle über- oder unterschreitet und danach Reversion erwartet wird.
- Die Rendite der Spread-Wette ist die Kauf-Rendite minus die Verkaufs-Rendite, bei gleichen Dollar-Einsätzen, gemessen nur auf die Long-Seite.
- In Kapitel 2 wurden die Handelsregeln kalibriert, indem die Standardabweichung des Spreads selbst direkt berechnet wurde. Hier zählt die technische Volatilität einer passenden Renditereihe.
- Bei einfachem Trend und gelockerter Unabhängigkeit stellt eine geschätzte Trendkomponente in der Prognosefunktion die Genauigkeit der Binomialwahrscheinlichkeit wieder her.
- Ob das Chancenresultat handelbar ist, wird an künstlichen Daten des stationären Prozesses und an Aktiendaten mit lokal definierten Momenten geprüft, die eine bedingte Stationarität nähern.
- Reversion lässt sich als Anteil der geforderten Richtungsbewegungen kennzeichnen, eine verteilungsfreie Größe, oder als erwartete Preisbewegung, die eine Integration über eine angenommene Preisverteilung braucht und nicht verteilungsfrei ist. Beide Kennzeichnungen zählen für das System.
- Reversion zum Zentrum und Reversion nur in Richtung des Zentrums, mit erlaubtem Überschießen, sind zwei verschiedene operative Definitionen. Die zweite behält die genannten Chancen bei.
- Für den Schluss von durchschnittlichen Spread-Volatilitätsniveaus auf die Reversionschance ist das kürzere, lokalere Fenster zu verwenden. Ein 60-Punkte-Fenster spiegelt die Amplitude, ein 20-Punkte-Fenster nur einen Teil der langsamen Variation.
- Die operative Standardisierung zieht eine lokale Lage ab und teilt durch eine lokale Standardabweichung. Beides ist ein exponentiell gewichteter Durchschnitt der jüngeren Vergangenheit und ahmt ein Online-Verfahren nach. Im AA-Beispiel sind das effektiv 10 Börsentage, und die Lage ist der Median.
- Als Median der bereinigten Reihe wird 0 verwendet. Das hält das Verfahren operativ, und konstruktionsbedingt liegt der Median nahe null.
- Die Signale können aus der bereinigten Reihe kommen, das Handelsergebnis bestimmen die Marktpreise.
- Zur Initialisierung von lokalem Median und dessen Standardabweichung entfallen am Anfang 2 mal k gleich 20 Tage. An 28 Tagen ist der lokal medianbereinigte Preis von AA gleich 0.
- Transaktionskosten müssen die Strategie berücksichtigen und fehlen in der Analyse der Konditionierung auf andere Perzentile als den Median.
- Eine anhaltend verlierende Position muss nicht gehalten werden. Sie kann nach Ermessen des Managers glattgestellt werden. Wiederaufnahme, wenn die gemeinsame Struktur bleibt und der Spread um ein neues oder das alte Niveau schwingt. Sonst fallen die Aktien aus den Auswahlkriterien.
- Das achtzigste Perzentil der Verteilung der Trenddauern vor der katastrophischen Rücknahme ist eine gute Betriebsregel für den Einstieg k Perioden nach Trendbeginn.
- Wer Punkt C in Abbildung 11.5, die Klippenkante, verpasst, verpasst im Wesentlichen die ganze Gelegenheit; ein später Einstieg in eine Popcorn-Bewegung senkt die Rendite nur marginal.
- Der Handel der Katastrophenbewegungen muss eine höhere Alarmbereitschaft haben, weil die schnelle Reversion den Verlust aus später Erkennung viel größer macht als bei Popcorn-Bewegungen.
- Näherungen auf Basis von Dauermaßen sind etabliert; den Sprung kurz vor Beginn und das Ende kurz danach zu erkennen, hat sich bisher nicht als leicht erwiesen.
- Bei erwarteter steigender Volatilität ist das Warten auf größere Pops sinnvoll, weil die Pops dann größer erwartet werden.
- Ein Volatilitätsanstieg von ausreichender Größe in kurzem Intervall liegt außerhalb der automatischen Modellanpassung, und diese Erwartung teilt der Modellierer mit, weil sie aus der Datenanalyse nicht zugänglich ist.
- Zu den Detektorfragen gehören die Verteilung der Differenzen zwischen zugrunde liegendem Trend und Vorläufertrend, die Verteilung der Größe katastrophischer Reversionen, deren Beziehung zu Aufbau-Dauer und Trenddifferenz, die Menge ökonomisch wünschenswerter Katastrophen und die Kosten einer Falschidentifikation.
- Je länger die Dauer vor der Steigungsänderung, desto größer ist der Anfangsvorteil des Cuscore mit den bekannten Steigungen vor und nach der Änderung gegenüber dem Standard-Cuscore und desto früher die wahrscheinliche Identifikation.
- Ob der Cuscore mit lokalem Mittel oder der mit lokal geschätzter Steigung in der Praxis dominiert, hängt von der Dynamik der Katastrophen und der Vorperioden ab.
- Nach der Händlerdefinition ist eine Reihe mean-reverting, wenn sie sich profitabel handeln lässt unter der Annahme, dass Bewegungen sich umkehren statt fortsetzen. Das lässt viele Prozesse zu und ist weiter als negative Autokorrelation. Klassische technische Indikatoren können die Grundlage eines solchen Systems sein. Über die allgemeine Wirksamkeit der technischen Analyse wird dabei nichts behauptet.
- Das System auf dem VIX: zwei Standardabweichungen über einem EWMA verkaufen oder zwei Standardabweichungen darunter kaufen und am Schluss des nächsten Tages aussteigen.
- Seit Januar 1990: 62,2 Prozent Gewinntrades, durchschnittlicher Gewinner 1,05 Punkte, durchschnittlicher Verlierer 0,93 Punkte. Kauf- und Verkaufsniveau ließen sich getrennt setzen, um die Asymmetrie zu berücksichtigen. Ziel ist kein handelbares System, sondern der Nachweis, dass der VIX tut, was ein Händler von einer mean-reverting Reihe erwartet.
- In der Praxis ist das System unbrauchbar, weil der Kassa-VIX nicht gehandelt wird. Was sich leicht bepreisen lässt, ist gewöhnlich schwer zu handeln.
- Der zentrale Gedanke des sehr einfachen Systems ist wichtig: Große Bewegungen der impliziten Volatilität kehren sich oft um und sind beim Eingehen von Optionspositionen zu beachten.
- Das Einstiegsniveau steht in Zelle J3.
- Der Wert 2 bedeutet den Einstieg bei einer Abweichung von zwei Standardabweichungen vom fairen Wert.
- Beim Einstieg wird die Hälfte des verfügbaren Vermögens eingesetzt.
- Die Position bleibt bestehen, bis der Basiswert zum fairen Wert zurückkehrt.
- Die Gewinn- und Verlustkurve im Tab „fat-tailed noise exact“ zeigt, dass das Skalierungsgesetz aus Gleichung 6.28 für diese Situation zu aggressiv ist.
- Im Tab „fat-tailed noise simple“ lassen sich durch Anpassen der Zelle Z3 einfache Regeln finden, die profitabel sind.
- Ein Stop-Loss kann für ein Mean-Reversion-System ungeeignet sein, während er für ein Trendsystem in einem Trendmarkt wirksam ist.
- Gewinnmitnahme ist für eine Mean-Reversion- oder Kurzfriststrategie nützlich.
- Dieselbe Einschränkung des Stops gilt für einen nicht trendenden Markt.

## Risiken und Grenzen

- Die Vor- und Nachteile des Scaling-in werden erörtert.
- Datenfehler sind bei Mean-Reversion-Strategien besonders gefährlich, wenn sie Spreads betreffen.
- Dark Pools und Hochfrequenzhandel machen manche dieser Strategien in den letzten Jahren herausfordernd.
- Die Beispielstrategien sind Prototypen. In den Backtest-Codes fehlen Transaktionskosten, und In-Sample-Daten dienen oft zugleich der Parameteroptimierung und der Leistungsmessung, was die Ergebnisse aufbläht. Sie sind nicht zum unveränderten Handel gedacht.
- Das USD.CAD-Beispiel enthält keine Transaktionskosten, Look-ahead Bias durch den In-Sample-Lookback und keine Obergrenze des Marktwerts, sodass unbegrenzt Kapital nötig sein kann.
- Der Autor empfiehlt es nicht als praktische Strategie; eine praktischere Fassung steht in Kapitel 5.
- Unbekanntes Höchstkapital und die Unmöglichkeit, infinitesimal zu handeln, machen die einfachste Fassung unpraktisch.
- Hohe Stetigkeit verführt zu Überkonfidenz und zu viel Leverage, und der Bruch beim maximalen Leverage kann katastrophal sein (Dever, 2011).
- Übliche Stop-Losses lassen sich logisch nicht einsetzen; geeignete Verfahren stehen in Kapitel 8.
- Eine kurze Zeitskala erhöht die Zahl der Trades, die statistische Sicherheit, die Sharpe Ratio und die zusammengesetzte Rendite.
- Die lineare Fassung verlangt unbegrenzt Kaufkraft und fortlaufendes infinitesimales Rebalancing und ist deshalb unpraktisch.
- Schoenberg und Corwin zeigen, dass mehrere Bollinger-Ein- oder Ausstiege im Backtest nie optimal sind, solange die Wahrscheinlichkeit eines tieferen Einbruchs konstant ist.
- Die vorgestellten Backtests enthalten keine Transaktionskosten und teilweise Look-ahead Bias durch auf denselben Daten optimierte Parameter.
- Scaling-in muss im Backtest nicht optimal sein, ist live aber oft nützlich, weil Volatilitäten und Wahrscheinlichkeiten sich ändern.
- Datenfehler können die Backtest-Ergebnisse von Mean-Reversion-Strategien aufblähen, die von Momentum-Strategien aber nicht.
- Spread-Strategien sind gegen kleine Datenfehler besonders empfindlich, im Backtest und im Live-Handel.
- Das Modell ist vollständig linear, parameterfrei und fast vollkommen dollarneutral.
- Die Open-to-Close-Fassung verdoppelt die nicht im Backtest enthaltenen Transaktionskosten und unterliegt dem Signalrauschen der Open-Preise.
- Eine positive Änderung der Gewinnschätzungen spricht für eine positive Rendite; liegt diese Rendite im Einklang mit der prozentualen Änderung der Schätzungen, ist keine Mean Reversion zu erwarten, und ein Rang nach dem Kurs-Gewinn-Verhältnis vermeidet, eine solche Aktie zu shorten.
- Ein Stop-Loss widerspricht den Einstiegssignalen eines Mean-Reversion-Systems und ist deshalb damit nicht verträglich.
- Eine einzige Position kann einen enormen Drawdown erzeugen.
- Das Aufwärtspotenzial ist auf das Mittel gedeckelt, zu dem die Preise zurückkehren, das Abwärtspotenzial kann unbegrenzt sein.
- Der Aufstieg von Dark Pools und Hochfrequenzhandel hat den Handel mancher Mean-Reversion-Strategien in den letzten Jahren erheblich erschwert.
- Datenfehler blähen die Backtests von Mean-Reversion-Strategien auf, die von Momentum-Strategien dagegen nicht.
- Ob die Abweichung groß genug für einen Gewinn ist, hängt von Handelskosten, Grenzzinssätzen und den Bid-Ask-Spreads der beiden Aktien ab. Die Schwelle η hängt voraussichtlich von Gebühren und Bid-Ask-Spreads ab.
- Eine realistischere Prüfung würde den Handel außerhalb der Schätzstichprobe ausführen. Das Beispiel zeigt innerhalb der Stichprobe nur, dass Pairs Trading durchführbar ist.
- Weil auf teure Daten ohne Survivorship Bias verzichtet wurde, sind die Performanceschätzungen Obergrenzen der tatsächlichen Performance.
- Die Zusammensetzung des S&P 500 wechselt ständig. Die hier verwendete Mitgliederliste ist die vom 21. November 2007. Eine heute geladene Liste weicht davon ab.
- Eine Preisdifferenz, die über und unter null pendelt, darf nicht als Preis behandelt werden, weil sie leicht unendliche Renditen zeigt.
- Darf man nur die Bewegung über die ganzen k Tage betrachten und nicht jeden Tag einzeln, bleibt die Gewinnchance wie im Eintagesfall.
- Selbst unter den besten Umständen liegt die beobachtete Tageswahrscheinlichkeit einer Reversion unter den theoretischen 0,75, weil Annahmen des Theorems verletzt sind.
- Echte Daten mit einem Popcorn-Prozess zeigen einen Anteil der Gewinn-Tage bis auf 52 Prozent, obwohl 75 Prozent der Wetten gewinnen und die Sharpe Ratio über 2 liegt.
- 1999 widerlegt die ceteris-paribus-Regel: die Spread-Volatilität war ebenso hoch wie in den starken Jahren, die Rendite aber das schlechteste Jahr eines Jahrzehnts, weil gewinnbezogene Einzelereignisse einheitlich belasteten.
- Reale Spread-Reihen sind nichtstationär und verrauscht. Archetypische rauschfreie Sinusreihen und echte Historien verlangen, dass die Ausnutzungsstrategie direkt analysiert werden, bevor Erwartungen sinnvoll sind.
- Große Ausreißer würden in einem echten System von der Risikokontrolle maskiert. Ausreißerentfernung wäre für die Untersuchung eines solchen Systems einschlägig.
- Autopilot ohne Eingriff unterstellt, dass das Prognosemodell unverändert durchläuft. Monitore und ein früher Ausstieg, Stop-Loss, würden die Verluste dämpfen, die Grundaussage aber nicht ändern.
- Der Ausstieg bei erwarteter Rendite null ist relativ zum Einstieg schlecht, wenn das lokale Mittel schneller wandert, als das Modell folgt. Gleichzeitige Ein- und Ausstiege hätten das richtige Verhältnis. Das Problem ist die Änderung über die Zeit.
- Überschätzt das Modell die lokale Volatilität, sind die Einstiege konservativ: weniger Trades, jeder mit höherer erwarteter Rendite, und das mindert die Verluste, wenn der Trend gegen das Modell weiterläuft. Unterschätzte steigende Volatilität wirkt umgekehrt.
- Verlusttrades im Moment einer geänderten Spread-Beziehung abzuschneiden wäre ideal, verlangt aber eine Prognose der Änderung. Typischerweise lässt sich der Wechsel erst kurz danach erkennen und kurz darauf charakterisieren. Das bleibt schwierig, siehe Pole et al. 1994.
- Bei doppelter Freitagsvarianz und Unabhängigkeit gelten die Resultate für die Reihe ohne Freitage. Serielle Korrelation vereitelt das. Der Freitagshandel muss deshalb nicht aufgegeben werden, wenn eine allgemeinere Lösung erarbeitet wird.
- Logisch unmögliche negative Abwärtsbewegungen von über dem Median entstehen, wenn Signal und Preisbewegung aus verschiedenen Reihen stammen.
- Hochfrequente Reversionsstrategien setzen viele Wetten auf kleine relative Bewegungen; Rückgaben von Long-only-Fonds bewegen die Kurse kumulativ viel stärker und erzeugen die Bedingungen für ein Blutbad der Statistical Arbitrage.
- Sich verengende Spreads werden mit Gewinn geschlossen, sich weitende laufen weiter und verlieren mehr; anhaltende Rückgänge erzeugen neue Positionen, die bei fortgesetztem Verkauf ebenfalls verlieren.
- Nach dem Verkauf eröffnen sich bei der Erholung neue Spread-Positionen in der Gegenrichtung, und die verlierende Wette wird erneut gesetzt.
- Ab Mitte 2000 waren die Renditen der Hochfrequenz-Strategien 2000 und 2001 schlecht bis negativ; Haltedauern über Wochen oder Monate blieben von der Dezimalisierung weitgehend unberührt und erklären die Performance-Spaltung 2000 bis 2002.
- Größere Fonds sollen Scheintrades einsetzen: echte Orders, die anderen etwa einen Kauf von IBM als gewünschten Zug zeigen, dann warten, bis andere folgen und den Kurs treiben, und den ursprünglichen Bestand zu günstigeren Preisen verkaufen; Manager geben solche Aktivitäten nicht zu.
- Ab März 2003 zeigten Zustandsmodelle gleichzeitig eine Verschiebung von negativem zu positivem Bias und einen fortgesetzten negativen Bias, einzigartig in mehr als einem Jahrzehnt.
- Diese gespaltenen Indikatoren zeigten eine Marktstruktur, die durcheinander, ungefestigt und im Übergang ist.
- Modelle, die ein identifiziertes Preismuster ausbeuten, funktionieren während eines Marktstrukturwechsels oft schlicht nicht; große abrupte und wiederholte Verschiebungen sind immens schwer zu beherrschen.
- Die Performance sank auf wenig mehr als Geldmarktrenditen, obwohl die Reversion nicht verschwand.
- Verluste während des Strukturwechsels zu vermeiden und die Modelle zugleich auf die neuen Strukturen umzubauen, heißt, es gut gemacht zu haben; Fleiß kann bei solchen Wechseln mit Glück nicht konkurrieren.
- Für Verzerrungen der relativen Aktienbewertung und ihre Wirkung auf die Reversionsmechanik gibt es keine zugrunde liegende Theorie, anders als bei einem Pendel oder einem chemischen Prozess.
- Ohne rechtzeitige Identifikation gibt es keine ökonomisch wünschenswerte reale Gelegenheit.
- Eine erhebliche Gefahr der Ausstiegsregel ist, zu lange zu warten und in eine folgende Katastrophe zu geraten, die die Gewinne der ersten aufhebt.
- Die üblichen Verteilungsannahmen des dynamischen linearen Modells passen wegen deutlicher Nichtnormalität normalisierter Preis- und Renditeverteilungen streng nicht zu Aktienkursen; brauchbar bleiben Mittelschätzungen, Standardabweichungen als Unsicherheitsmaß und der Verzicht auf jede Normalitätsannahme, sogenannte Linear-Bayes-Methoden.

## Beispiele

- Auf USD.CAD ist die kumulierte P&L trotz etwa 115 Tagen Halbwertszeit positiv, mit großem Drawdown.
- Das Einheitsportfolio aus dem stärksten Eigenvektor von EWA, EWC und IGE hat 23 Tage Halbwertszeit, kürzer als die 115 Tage von USD.CAD.
- Auf EWA, EWC und IGE beträgt die Halbwertszeit 23 Tage, die APR 12,6 Prozent und die Sharpe Ratio 1,4.
- EWA mit EWC folgt aus zwei rohstoffdominierten Volkswirtschaften, GDX mit GLD aus der Abhängigkeit der Goldbergbauer vom Goldpreis.
- GLD gegen USO: Preis-Spread etwa 10,9 Prozent APR und Sharpe Ratio etwa 0,59, Log-Spread 9 Prozent und 0,5, Verhältnis negative APR, Bollinger-Band 17,8 Prozent und 0,96.
- EWA gegen EWC mit Kalman-Filter: 26,2 Prozent APR und Sharpe Ratio 2,4, bei δ gleich 0,0001 und Ve gleich 0,001.
- Buy-on-Gap auf dem S&P 500 mit Survivorship Bias: APR 8,7 Prozent und Sharpe Ratio 1,5 vom 11. Mai 2006 bis 24. April 2012; die Autorenfassung ohne Regel 2 war profitabel, litt aber ab 2009 unter nachlassenden Renditen und hat geringe Kapazität.
- Short-on-Gap: APR 46 Prozent und Sharpe Ratio 1,27 über denselben Zeitraum, mit steilerem Drawdown.
- SPY gegen die 98 Komponenten: APR 4,5 Prozent und Sharpe Ratio 1,3 vom 2. Januar 2008 bis 9. April 2012.
- Lineares Long-Short auf dem SPX: APR 13,7 Prozent und Sharpe Ratio 1,3 vom 2. Januar 2007 bis 30. Dezember 2011, davon APR 30 Prozent 2008 und 11 Prozent 2011; die Open-to-Close-Variante hat APR 73 Prozent und Sharpe Ratio 4,7.
- AUD.USD gegen CAD.USD: APR 11 Prozent und Sharpe Ratio 1,6 vom 18. Dezember 2009 bis 26. April 2012, ohne die ersten 250 Trainingstage.
- AUD.CAD mit Rollover: APR 6,2 Prozent und Sharpe Ratio 0,54, deutlich schwächer als die Fassung mit Hedge Ratio ungleich eins; ohne Rollover wären es 6,7 Prozent und 0,58.
- CL-12-Monats-Spread: ungehebelte APR 8,3 Prozent und Sharpe Ratio 1,3 vom 2. Januar 2008 bis 13. August 2012.
- Bei Ein- und Ausstieg alle fünf Minuten liegt die Sharpe Ratio ohne Transaktionskosten bei etwa 3.
- Nach Abzug von 1 Basispunkt Transaktionskosten fällt die Sharpe Ratio auf minus 3.
- Auf dem S&P 500, dem liquidesten üblichen Startuniversum, beträgt die Sharpe Ratio 2006 nur etwa 0,25. Die Lücke zu 4,47 kommt daher, dass der Großteil der Rendite aus Small- und Microcaps stammt.
- Bei 5 Basispunkten Kosten je Trade, definiert als Kauf oder Leerverkauf und nicht als Roundtrip, und nur wenn sich die Gewichte ändern, fällt die Sharpe Ratio auf etwa −3,19. Die Strategie ist dann sehr unprofitabel.
- Werden die Positionen zur Markteröffnung statt zum Schluss aktualisiert, steigt die Sharpe Ratio vor Kosten auf 4,43 und nach Kosten auf 0,78.
- Als Übung wird genannt, die Sharpe Ratio weiter zu prüfen, indem die Strategie auf dem S&P 400 Mid Cap und dem S&P 600 Small Cap getestet wird.
- Long 1 GLD und short 1,6766 GDX sind stationär. Die CADF-t-Statistik −3,36 liegt zwischen den kritischen Werten −3,819 bei 1 Prozent und −3,343 bei 5 Prozent, Wahrscheinlichkeit der Kointegration über 95 Prozent. Ein Lag, AR(1) −0,060892.
- KO gegen PEP bestehen denselben Test nicht. Die t-Statistik −2,14 liegt über dem 10-Prozent-Kritikwert −3,038, Wahrscheinlichkeit unter 90 Prozent. Long 1 KO und short 1,01 PEP ergeben keine stationäre Reihe.
- Der Code setzt theta auf den Koeffizienten der Regression von dz auf die mittelwertbereinigte Vorperiode und die Halbwertszeit auf minus log(2) geteilt durch theta. Der im Code kommentierte Ansatz lautet dz = theta mal (z minus Mittel von z) mal dt plus Fehler.
- Im März 2000 wurde ein seit 1996 laufender Trend zu niedrigerer Frequenz als Signal gelesen, nachdem 1996 die Änderung noch in der lokalen Variation lag, 1997 die Bewegung gering war und 1998 Kreditausfälle und der LTCM-Zusammenbruch jede Inferenz unzuverlässig machten; die Strukturparameter wurden zum ersten Mal in fünf Jahren neu kalibriert, mit erwarteten zwei bis drei zusätzlichen Renditepunkten über die nächsten Jahre, und die Simulation 2000 bis 2002 übertraf das, weil höherfrequente Strategien gegenüber niederfrequenten nachließen.
- Die Long-Wette auf den CAL–AMR-Sprung vom 7. September schloss unter dem Popcorn-Prozess am 11. Oktober mit 11 Dollar Verlust; nach dem Eingriff am EWMA endete sie am 21. September, und die danach erkannten Wetten vom 27. September bis 2. Oktober und vom 8. bis 10. Oktober gewannen zusammen 3,64 Dollar.
- Eine Strategie, die 80 Prozent der Fälle verliert, aber nie mehr als 0,1 Prozent je Verlust und stets 1 Prozent je Gewinn aufweist, ist stabil und profitabel. Das Gewinn-Verlust-Verhältnis allein informiert nicht über Stabilität.
- Die Wette auf AA relativ zum lokalen Durchschnitt ist in keiner Richtung im Durchschnitt profitabel: minus 31,95 Dollar auf 962 Trades der Aktie im Bereich 15 bis 30 Dollar.
- Weniger als ein Achtel der iid-Reversion ist aus der lokal lagebereinigten AA-Reihe rückholbar: 70,17 Dollar gegen 597,79 Dollar in der Verteilungsrechnung.
- An der stationären Normalstichprobe sinkt die offenbarte Reversion der Rohbeträge auf 733, von 794 in der unbereinigten Reihe, wenn die Signale aus der über 10 Punkte medianbereinigten Reihe stammen. Die reine Reversion ist dann 906, noch unter 952.
- Für FRE gegen SAI, Popcorn-Prozess mit beschränktem Trend und exponentiell gewichtetem Durchschnitt, hielten Einstiege von Ende Februar bis Ende April und von Anfang Juni bis Anfang Juli, beide mit erheblichen Verlusten. Ende Juli gab es einen schnellen profitablen Trade.
- Von Mitte 1998 bis Ende 1999 lag die Rendite fast bei null, faktorbasierte Modelle besser als andere, und die folgenden zwei Jahre brachten Rekordrenditen.
- Die kombinierten Einzeiler zum Renditeverfall haben wahrscheinlich nicht mehr als 30 Prozent der historischen Rendite ausgemacht.
- Anfang 2000 kollabierten die Renditen vieler Manager auf null oder schlechter nach fast zwei Jahrzehnten; manche blieben bis Anfang 2002 gut, die Wasserscheide 2002 galt vielen als Tod der Statistical Arbitrage als Absolute-Return-Quelle.
- Ende 2005 war Statistical Arbitrage als Anlageprodukt unverkäuflich; 2006 kam die Performance zurück, und zum Zeitpunkt des Textes läuft diese Erneuerung seit fast zwei Jahren.
- Die europäischen Märkte sind seit Jahrzehnten dezimalisiert und die Hochfrequenz-Statistical-Arbitrage entwickelte sich dort erfolgreich, doch 2003 bis 2004 blieb die Rendite an NYSE, NASDAQ und in Europa aus.
- Die öffentliche Kurshistorie legt nahe, dass die Gelegenheit übergroßer Renditen aus Intraday-Hochfrequenz riesig ist und andere Modelle braucht als die traditionelle Mean Reversion.
- Einige Praktiker mit langer herausragender Historie lieferten weiter vernünftige bis gute Renditen, während die meisten scheiterten; das stützt sowohl eine unvollständige Zerstörung der traditionellen Gelegenheiten als auch die Entstehung neuer, und nur proprietäre Information könnte den Anteil jeder der beiden Behauptungen zeigen.
- Abbildung 1 zeigt Preis, optimalen Anteil und Vermögen für a = 0,5, b = 0,2, Sigma = 0,1, Zins 0,03, Startpreis 10 und Startvermögen 10.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 476–495 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-026-p476-p495|S. 476–495]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-002-p020-p039|S. 20–39]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-007-p115-p134|S. 115–134]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-008-p134-p153|S. 134–153]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-009-p153-p172|S. 153–172]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-017-p305-p324|S. 305–324]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 285 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-049-p285-p285|S. 285]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 286 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-050-p286-p286|S. 286]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 286–305 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-016-p286-p305|S. 286–305]]

## Verwandte Themen
