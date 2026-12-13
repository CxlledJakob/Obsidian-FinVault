---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Sensitivitätsanalyse


## Kurzdefinition

- Die Sensitivitätsanalyse zeigt, wie groß die Änderung des Werts einer einzelnen unabhängigen Variable sein muss, um das prognostizierte Ergebnis erheblich zu verändern.

## Kernaussagen

- Fünf Faktoren bestimmen, wie zufällig ein Data-Mining-Vorhaben ist und damit die Größe des Data-Mining-Bias.
- Der erste Faktor ist die Zahl der auf dem Weg zur besten Regel gebacktesteten Regeln: Je mehr Regeln geprüft werden, desto größer ist der Bias.
- Der zweite ist die Zahl der Beobachtungen, aus denen die Leistungskennzahl berechnet wird: Je mehr Beobachtungen, desto kleiner der Bias.
- Der dritte ist die Korrelation der Renditehistorien der geprüften Regeln: Je weniger sie korrelieren, desto größer der Bias.
- Der vierte ist das Vorliegen sehr großer positiver Renditen in der Leistungshistorie einer Regel, zum Beispiel einer sehr großen positiven Tagesrendite: Sind sie vorhanden, tendiert der Bias dazu, größer zu sein.
- Dieser Ausreißer-Effekt wird kleiner, wenn die positiven Ausreißer im Verhältnis zur Zahl der Beobachtungen der Kennzahl wenige sind; mehr Beobachtungen verdünnen ihn.
- Der fünfte ist die Variation der wahren erwarteten Rendite unter den gebacktesteten Regeln: Je geringer diese Variation, desto größer der Bias.
- Haben die geprüften Regeln ähnliche Grade an Vorhersagekraft, ist der Data-Mining-Bias größer.
- Werden die fünf Faktoren berücksichtigt, lassen sich statistische Signifikanz oder ein Konfidenzintervall für eine durch Data Mining entdeckte Regel berechnen.
- Die Differenz zwischen niedrigem und hohem Kurs-Gewinn-Dezil am MSCI World 1980 bis 2005 steigt monoton mit dem Mittelungsfenster der Gewinne: 11, 15, 18, 22 und 25 Prozentpunkte p.a. bei einem, drei, fünf, sieben und zehn Jahren.
- Die relative Outperformance der billigen Seite steigt von 5,5 % beim einjährigen Trailing auf 10 % bei drei Jahren und 13 % bei zehn Jahren, während die teure Seite von −5,5 % auf −12 % fällt.
- Die Rendite der teuren Seite fällt über diese Fenster von 9 % auf −4 % p.a., die der billigen Seite liegt bei 20, 23, 23, 22 und 21 % p.a. Der Zusatz kommt also von beiden Seiten der Sortierung.
- Der beste Lookback über die meisten Märkte liegt allgemein bei 6 bis 12 Monaten.
- Der größte Teil der akademischen Literatur zu relativem und absolutem Momentum stimmt überein, dass ein Lookback von 12 Monaten die beste Performance liefert.
- Auch andere Lookbacks im wirksamen Bereich von 6 bis 12 Monaten liefern brauchbare Ergebnisse.
- Ein Lookback am langen Ende dieses Bereichs minimiert Portfolioumschlag und Transaktionskosten.
- Tabelle 8.5 variiert den GEM-Lookback von 3 bis 12 Monaten, und jede Variante ist dem ACWI bei Sharpe Ratio und maximalem Drawdown überlegen.
- Auch kommerzielle Momentum-Anwendungen nutzen häufig einen Lookback von 12 Monaten.
- Die Kennzahlen sind das Werkzeug der Analyse. Der Analyst stellt Was-wäre-wenn-Fragen. Eine vollständige Sensitivität verfolgt die Wirkungen durch alle Bestimmungsgründe der RNOA, also Umsatz, Margen und Asset Turnovers.
- Die Maße sind so verschachtelt, dass jede Änderung eines Margentreibers auf der untersten Ebene direkt bis zur Eigenkapitalrendite durchschlägt, wenn das Rechenschema der Abbildung folgt.
- Die Sensitivität zeigt, wie RNOA und ROCE sich ändern, wenn einzelne Treiber sich ändern, und damit die Ergebnisse unter verschiedenen Szenarien. Die Risikoanalyse besteht darin, diese Ergebnisse zu verstehen. Dieselbe Übung simuliert das Management: wie sich die Firma anders führen ließe und was dann mit Rentabilität und Treibern geschähe.
- Steht die Proforma in einem Tabellenblatt, ändert der Analyst die Treiber und sieht, wie sich der Wert verschiebt. Das ist sein Werkzeug der Sensitivitätsanalyse und zugleich ein Werkzeug der Risikoanalyse, ausgeführt in Kapitel 19.
- Die Sensitivität beantwortet, wie eine andere Umsatzwachstumsrate, eine andere Marge oder ein anderer Asset Turnover die Proforma und den Wert ändern.
- Die Szenarioanalyse ist das Gegenstück des Bewertungsrasters aus der einfachen Prognose, jetzt auf der vollen Proforma. Jede Proforma unter einer anderen Bedingung ist ein Szenario.
- Gefragt wird zum Beispiel, wie Wert und Proforma aussehen, wenn das Umsatzwachstum 4 statt 5 Prozent beträgt oder die Gewinnmarge auf 6 Prozent fällt.
- Im Tabellenblatt genügt das Ändern der Eingaben. Die Spanne der Ausgänge zeigt Aufwärts- und Abwärtspotenzial und ist ein Werkzeug für das fundamentale Risiko in Kapitel 19.
- Die Sensitivitätsanalyse der einfachen Prognose gibt ein erstes Gefühl für den Preis. Die Proforma erweitert sie um Szenarien, die neben den Abschlusszahlen auch die übrigen Informationen aufnehmen.
- Nach konservativer Cashflow-Prognose und Wahl des Diskontsatzes ist eine Sensitivitätsanalyse nötig: die Wirkung verschiedener Cashflow-Prognosen und verschiedener Diskontsätze auf den Barwert.
- Ändern schon bescheidene Annahmen den Nettobarwert erheblich, ist Vorsicht bei dieser Bewertungsmethode geboten.
- Je nach Zeitpunkt und Größe der Cashflows können schon bescheidene Unterschiede im Diskontsatz den Barwert erheblich verändern.
- Bei schnell wachsenden Unternehmen können schon kleine Unterschiede in der geschätzten jährlichen Wachstumsrate die Bewertung gewaltig treffen.
- Private-Market-Käufer prüfen die Wirkung abweichender Annahmen auf die Bewertung, nachdem sie den Free Cashflow projiziert und diskontiert haben.
- Die den exogenen Variablen in einem System von Prognosegleichungen zugewiesenen Werte sind selten mit Sicherheit bekannt. Der Analyst kann zuerst wahrscheinliche Werte einsetzen und die Ergebnisse dann prüfen, während weniger wahrscheinliche Werte verwendet werden.
- Das Prognoseergebnis einer abhängigen Variable ist nicht genauer als der für die unabhängigen Variablen angenommene Input.
- Die unabhängigen Variablen jeder Regressionsgleichung können Sensitivitätstests unterzogen werden. Die Analyse ist in mehreren Zusammenhängen einsetzbar.
- Wird der Aktienkurs direkt prognostiziert, ohne die in diesem Buch empfohlene umfangreiche Fundamentalanalyse, kann die Sensitivitätsanalyse eine nötige Ergänzung werden.
- Die Sensitivität der Risikomaße gegenüber der Schwellenwahl wird bei den AT&T-Wochenverlusten untersucht, indem ξ, der 99-Prozent-Value-at-Risk und der Expected Shortfall über Schwellen mit 20 bis 150 Überschreitungen verglichen werden.
- In diesem Vergleich bleibt ξ ungefähr bei 0,2, der 99-Prozent-Value-at-Risk ungefähr bei 12 %, und der Expected Shortfall variiert mäßig im Gleichlauf mit ξ. Verschiedene Schwellen führen nicht zu drastisch verschiedenen Schlüssen.
- Weil ξ das Gewicht des Randes und das Verhältnis von Quantil und Expected Shortfall bestimmt, wird seine Sensitivität gegenüber der Schwelle zuerst betrachtet. Das 95-Prozent-Intervall aus dem Standardfehler wird mit mehr Überschreitungen enger.
- Hill-Plots über alle möglichen Anzahlen oberer Ordnungsstatistiken können irreführen. Praktische Erfahrung spricht für relativ kleine k, etwa 10 bis 50 Ordnungsstatistiken bei einem Stichprobenumfang von 1000.
- Bei den dänischen Feuerschäden liegen die Hill-Schätzungen von α zwischen 1,5 und 2, also die von ξ zwischen 0,5 und 0,67. Die Schätzung aus der verallgemeinerten Pareto-Verteilung an derselben Reihe war ξ̂ = 0,50.
- Bei den positiven wöchentlichen AT&T-Verlusten hat der Hill-Plot keine besonders stabile Region. Die α-Schätzungen für k von 2 bis 60 liegen meist zwischen 2 und 4, also ξ zwischen 0,25 und 0,5, höher als die Pareto-Schätzungen über verschiedene Schwellen um etwa 0,2.
- Die Sensitivität der Verteilung der Ausfallzahl gegenüber der Annahme gaußscher Abhängigkeit ist von besonderem Interesse, weil industrielle Schwellenmodelle meist die Gauß-Copula nutzen.
- Bei 10 000 Firmen verändert der Freiheitsgrad das 99-Prozent-Quantil der Ausfallzahl in Gruppe A von 21 über 49 auf 118, in Gruppe B von 157 über 261 auf 589 und in Gruppe C von 2206 über 2400 auf 3067, für ν = ∞, 50 und 10.
- Die 95-Prozent-Quantile reagieren schwächer: Gruppe A 14, 23 und 24; Gruppe B 109, 153 und 239; Gruppe C 1618, 1723 und 2085.
- Bei festgehaltener Gauß-Copula und Ausfallwahrscheinlichkeit 0,50 Prozent verändert die Asset-Korrelation das 95-Prozent-Quantil von 98 über 109 auf 148 und das 99-Prozent-Quantil von 133 über 157 auf 250, wenn ρ die Werte 2,58, 3,80 und 9,21 Prozent durchläuft.
- Der Effekt der Asset-Korrelation ist beträchtlich, aber weniger drastisch und weniger überraschend als der Effekt des Copula-Wechsels. Für das 99-Prozent-Quantil ist der Copula-Effekt in der besten Gruppe am stärksten.
- Abbildung 8.3 zeigt, dass sich die Ränder von Beta, Probit-Normal, Logit-Normal und Clayton bei identischem π = 0,049 und π2 = 0,00313 erst um das 99-Prozent-Quantil deutlich trennen. Logit-Normal hat den schwersten Rand.
- Der Ansatz ist nur so gut wie die Annahmen über die Zukunft; kleine Änderungen, etwa der langfristigen Wachstumsrate der Cashflows, können die prospektiven Renditen dramatisch verändern.
- In die Hürde der verlangten Rendite geht viel Urteil ein; sie ist nach der Qualität des Geschäfts und nach den erwarteten Renditen der Alternativen zu verfeinern.
- 1974 wäre die Hürde viel höher gewesen, vielleicht 25 Prozent statt später wenigstens 15 Prozent, weil es so viele unterbewertete Aktien gab und die Zinsen höher waren.
- Die Korrelationen der Renditen zwischen den Ereignissen sind robust, also nicht empfindlich, gegen die genaue Kalibrierung des Algorithmus, der die Ereignisse erkennt. Deshalb muss man sich nicht übermäßig darum sorgen, welchen Ereignissatz man als Filter für risikokontrollierte Kandidatenpaare nimmt.
- Tabelle 2.1, Chrysler und General Motors: bei 30 Prozent 22 Ereignisse und Korrelation 0,75, bei 25 Prozent 26 Ereignisse und 0,73, bei 20 Prozent 33 Ereignisse und 0,77, gegen 0,53 auf 332 täglichen Beobachtungen. Die Unterschiede zwischen den Ereignisserien sind unbedeutend.
- In anderen Beispielen erfasst ein weniger strenges Kriterium nicht immer die vollständige Menge der Wendepunkte, die ein strengeres Kriterium gefunden hat, wenn die Fensterlänge geändert wird.
- Beim General-Motors-Chart kommen bei 25 Prozent der lokalen Volatilität vier zusätzliche lokale Extrema gegenüber 30 Prozent hinzu, bei 20 Prozent acht, jeweils ohne den Reihenendpunkt. Zwei Extremstellen Mitte 1997 fehlen bei 30 Prozent trotzdem und liefern in wenigen Tagen etwa minus 4 Prozent.
- Extreme schwanken stark, ihre Projektion ist unsicher. Daraus folgt eine erhebliche Marge von 20 Prozent. Selbst wenn historisch die größten 10 Prozent der Spread-Auslenkungen genügten, wäre es unklug, sich im Handel auf diese Marge zu verlassen, weil künftige Extreme andere sind.
- Eine ruhige Spread-Phase lässt das Geschäft arm aussehen, weil wenige Gelegenheiten erkannt werden, obwohl profitable Bewegungen da sein können. Eine volatile Phase erhöht die Schwankung der Mark-to-Market-Erlöse, nicht aber einen Rückgang von Geschäft oder Gesamtgewinn.
- Dieselbe Paarhistorie mit der Kalibrierung eines anderen Zeitraums zu handeln, ist empfindlich: die Schwellen von 2000 auf 2002 bis 2003 setzen keine Trades und versäumen Gelegenheiten, die Schwellen eines engeren Abschnitts auf den 20-Dollar-Spread setzen teure offene Verluste.
- Wie viel Stabilität der Wechsel von Extrem-Abständen zu Abständen von der Mitte wirklich bringt, ist bestreitbar, weil die Standardabweichung die Extreme durch das Quadrieren überproportional gewichtet.
- Ein Werkzeug, das Fensterlänge und Bandbreite nach dem höchsten simulierten Gewinn wählt, ist eine flache Analyse, auf die man sich nicht allein verlassen sollte.
- Die archetypische Antwortkurve eines Modellkoeffizienten zeigt über den möglichen Werten einen stetigen Renditeanstieg, dann ein Plateau und danach einen steilen Abbruch.
- Jedes Jahr ist die Antwort ähnlich, aber verschieden; für die Wahl des Betriebswerts müssen Form der Kurve und natürliches Ausmaß der Variation zusammen gelesen werden.
- Den Maximumpunkt der vergangenen Kurve zu nehmen ist riskant, weil die Kurve sich in manchen Jahren so verschiebt, dass die Performance von der Klippe fällt; die Kalibrierung soll von der Klippe zurücktreten.
- Eine Spanne des Parameterraums liefert Jahr für Jahr gute Performance, wandert aber langsam; die alte Spanne bleibt eine Weile brauchbar und wird über mehrere Jahre unattraktiver.
- Bei mehreren Parametern hängt die Wirkung einer Änderung eines Parameters von den Einstellungen der übrigen ab; die Überwachung muss diese Interaktionen ebenso aufdecken wie die direkte Antwort.
- Das Aktualisieren des lokalen Mittels nach der Steigungsänderung senkt die Empfindlichkeit des Cuscore, diese Änderung zu erkennen.
- Die Empfindlichkeit lässt sich zurückgewinnen, indem die Aktualisierung des lokalen Mittels verzögert wird.
- Eine Verzögerung des EWMA um mehr als fünf Beobachtungen soll die Wahrscheinlichkeit erhöhen, eine Katastrophenbewegung im Rauschen zu erkennen, wenn der Aufbau sanft ist; das ist zugleich Modellierkunst und Leistungscharakteristik des Detektors.
- Beim Übergang von rauschfreien Archetypen zu verrauschten Realdaten wird das Unterscheiden einer Änderung im Cuscore nahezu hoffnungslos.
- Die Steigungsschätzung aus dem EWMA über die jüngsten vier Perioden verschlechtert sich bei schon bescheidenem Rauschen erheblich als empfindliche Diagnostik.
- Die Empfindlichkeit dieser Steigungsschätzung ist größer bei längerem Fenster, wenn der zugrunde liegende Trend außer am betrachteten Punkt konstant ist.
- Der Anfangsvorteil des Cuscore mit bekannten Steigungen vor und nach der Änderung gegenüber dem Standard-Cuscore wächst mit dem Größenverhältnis der beiden Steigungen und mit der Dauer vor der Änderung.
- Welche operative Variante praktisch dominiert, der Cuscore mit lokalem Mittel oder der mit lokal geschätzter Steigung, hängt von der Dynamik der Katastrophen und der Vorperioden ab.

## Funktionsweise

- Eine längere Lookback-Periode ist weniger empfindlich für Preisänderungen als eine kürzere und braucht eine längere Phase jüngster Momentumänderung, bis sie beeinflusst wird.
- Der Vorteil der längeren Periode sind weniger falsche Umkehren aus kurzfristigen Momentumänderungen; der Nachteil ist ein möglicher Nachlauf von mehreren Bars zwischen Preisumkehr und Indikatorumkehr.
- Eine relativ kürzere Lookback-Periode erzeugt immer Momentumumkehren sehr nahe an den Preis-Schwunghochs und -tiefs.
- Die zeitnäheren Signale der kürzeren Periode haben den Preis vieler falscher Momentumumkehren, die der fortgesetzte Trend innerhalb kurzer Zeit wieder zurücknimmt.
- Eine zu kurze Lookback-Periode erzeugt zu viele Momentum-Whipsaws.
- Die primäre Einstellung jedes Indikators ist die Lookback-Periode, also die Zahl der Bars, die in die Momentumberechnung eingehen.
- Die Optimierung sollte eine Sensitivitätsanalyse enthalten: Jeder Parameter wird für sich variiert und die Performance über seinen gesamten Bereich betrachtet. Ohne sanften Gipfel, also ohne Wirksamkeit über einen Bereich von Einstellungen, ist die Strategie garantiert nicht robust.
- In der Monte-Carlo-Tabelle lässt sich durch Ändern von Trefferquote und Profit Factor die Empfindlichkeit des Erfolgs gegenüber diesen Grundparametern beurteilen.
- Sind Parameter und Merkmale optimiert und ist die Performance auf dem Testset noch vernünftig, werden diese Parameter variiert oder kleine qualitative Änderungen vorgenommen, und die Performance wird auf Trainings- und Testset neu gemessen.
- Besonders wichtig sind Vereinfachungen. Ob fünf Bedingungen für einen Trade nötig sind, wird geprüft, indem die Bedingungen einzeln entfallen. Gefragt wird, ab wann das Training inakzeptabel wird, und vor allem, ob das Testset entsprechend sinkt.
- Entfernt werden so viele Bedingungen, Nebenbedingungen und Parameter wie möglich, solange das Testset nicht wesentlich schlechter wird, auch wenn das Training schlechter wird.
- Bedingungen und Parameter werden nicht hinzugefügt und Parameterwerte nicht so geändert, dass das Testset besser wird. Sonst ist das Testset als Trainingsset benutzt, und Data-Snooping-Bias kann zurückkehren.
- Ist der Satz minimal und ändern kleine Variationen die Out-of-Sample-Performance nicht drastisch, wird das Kapital über die verschiedenen Parameterwerte und Bedingungssets verteilt. Das Mitteln soll die echte Performance nahe am Backtest halten.

## Voraussetzungen

- Für die Untersuchung zählt die Verteilung der Differenzen zwischen zugrunde liegendem Trend und dem Vorläufertrend der Katastrophe.
- Für die Untersuchung zählt die Verteilung der Größe der katastrophischen Reversionen.
- Für die Untersuchung zählt die Beziehung dieser Größe zur Dauer des Aufbaus und zur Größe der Differenz zwischen zugrunde liegendem Trend und Vorläufertrend.
- Für die Untersuchung zählt, welche Menge von Katastrophen ökonomisch wünschenswert einzufangen ist.
- Für die Untersuchung zählen die Kosten einer falschen Identifikation einer Katastrophe.

## Anwendung im Trading

- Die Einstellung wird gewählt, indem einige Lookback-Perioden an jüngsten Daten geprüft werden und diejenige genommen wird, die die Kriterien eines nützlichen Indikators am besten erfüllt.
- Dieselbe Prüfung weniger Lookback-Perioden wird über zwei oder drei verschiedene Zeitabschnitte gemacht, und danach werden die nützlichsten Einstellungen angenommen.
- In einem Live-Workshop lässt der Autor ein beliebiges Aktien-, ETF-, Futures-, Index- oder Forex-Symbol auf beliebiger Zeitebene aufschreiben und wählt die besten Einstellungen jedes Indikators innerhalb einer Minute.
- Der Autor erstellt die gesamte Analyse und Handelsstrategie für jeden Markt und jede Zeitebene innerhalb von drei Minuten.
- Das gezeigte Beispiel ist nur eines aus einem begrenzten Datensatz; Konzept und Ablauf sind auf jeden Markt, jede Zeitebene und jeden Indikator zu übertragen.

## Regeln und Kriterien

- Fällt die Performance so stark, dass jeder Parametersatz außer dem optimalen inakzeptabel ist, leidet das Modell sehr wahrscheinlich unter Data-Snooping-Bias.
- Der Eingriffs-Diskontfaktor wird bestimmt, indem historische Stufensprünge isoliert und Diskontfaktoren variiert werden, bis das Prognosemuster über die Fälle hinreicht.
- Ob drei oder vier Standardabweichungen einen Niveauwechsel anzeigen, wird an den Daten geprüft: wie oft drei Standardabweichungen vorkommen, wie viele Fehlalarme entstehen, wie viele Sprünge bei vier Standardabweichungen fehlen und was das für die Spread-Wetten kostet.
- Normalverteilungs-Wahrscheinlichkeiten taugen dafür nicht, weil drei Standardabweichungen dort 0,2 Prozent der Zeit ausmachen, Spreads aber typischerweise nicht normal sind; Histogramm gegen die an Mittel und Varianz angepasste Normaldichte, Ränder und Mitte, ist der Prüfweg.

## Risiken und Grenzen

- Selbst ergänzt um die Sensitivitätsanalyse lässt das direkte Kursprognoseverfahren der Second Philadelphia zu wünschen übrig. R², die Koeffizienten der partiellen Bestimmung und F-Tests werden nicht mitgegeben.
- Prognosegleichungen dieser Art sind mit großer Vorsicht zu nutzen. Angemessener, wenn auch schwieriger, ist es, Aktienwerte statt Preise über fundamentale Beziehungen zu projizieren.

## Beispiele

- Beim täglichen SPX mit DTosc und 21 Tagen roher Lookback-Periode erreichten gewöhnlich nicht beide Linien vor einer Umkehr die Overbought- und Oversold-Zonen, und der Nachlauf betrug gewöhnlich mehrere Bars, nachdem der Preis sich deutlich vom Schwunghoch oder -tief entfernt hatte; diese Periode ist für diese Daten wahrscheinlich zu lang.
- Beim 8-Tage-Lookback derselben Daten lagen die Umkehren an Hochs und Tiefs in den Overbought- und Oversold-Zonen und auf oder innerhalb von ein oder zwei Bars zum Extrem.
- Am selben 8-Tage-Chart sind drei Bereiche markiert, in denen der Indikator unruhig wurde und Momentumumkehrsignale gab, die innerhalb von ein oder zwei Bars wieder umgekehrt wurden.
- Beim 13-Tage-Lookback erreichte der Indikator bei den meisten Momentumumkehren die Overbought- oder Oversold-Zone, die Umkehren lagen innerhalb weniger Bars zu den Preishochs und -tiefs, und zwischen den Zonen gab es keine falschen Momentumumkehren.
- Von den drei Lookback-Perioden 8, 13 und 21 Tage war für diese Daten die mit 13 Tagen die beste.
- Stiege Nikes Forderungsumschlag bei gleichem Umsatz von 6,85 auf das Niveau von General Mills von 15,15, sänken die durchschnittlichen Forderungen um 1.395 Millionen auf 1.255 Millionen Dollar, der Asset Turnover von 3,21 auf 4,19 und die RNOA von 29,6 auf 40,0 Prozent. Das gilt nur, wenn kürzere Zahlungsziele Umsatz und Margen nicht ändern.
- Fällt Nikes Bruttomarge von 46,3 auf 44,9 Prozent, sinkt sie nach Steuern bei 36,3 Prozent Steuersatz um 0,89 Punkte. Die Nachsteuer-Gesamtmarge fällt von 9,54 auf 8,65 Prozent, die RNOA von 30,6 auf 27,8 Prozent.
- Erhöht General Mills die Werbung um 200 Millionen auf 1.109 Millionen Dollar und gewinnt 1.200 Millionen Umsatz bei unveränderter Bruttomarge von 39,7 Prozent, entstehen 476 Millionen zusätzliche Bruttomarge. Abzüglich der zusätzlichen Werbung bleiben 276 Millionen Vorsteuergewinn und 173 Millionen nach Steuern. Die Marge steigt auf 8,4 Prozent. Wachsen Forderungen, Lager und sonstige Nettoaktiva proportional, bleibt der ATO bei 1,27 und die RNOA wird 10,7 Prozent. Wären die Zusatzumsätze margenärmer, fiele die RNOA geringer aus.
- Der Nike-Analyst hält das Modell bereit, um Proforma und Wert zu ändern, wenn neue Information kommt. Nach dem höheren operativen Gewinn 2005 von 1.209 Millionen Dollar setzt er den Wert von 76,20 auf 82 Dollar. Zusätzlich prüft er, wie empfindlich der Wert auf andere Zukunftsszenarien reagiert, darunter steigende Zinsen, die die 8,6 Prozent Kapitalkosten heben.
- 1989 lag bei Bloomingdale’s, Sea World und Hilton Hotels die höchste Wall-Street-Schätzung bis beim Doppelten der niedrigsten.
- Bei Second Philadelphia ergibt die Basisschätzung mit einem Umsatz je Aktie von 10 Dollar einen Kurs von 22,04 Dollar. Bei 11 Dollar Umsatz je Aktie wird der Kurs 23,38 Dollar, bei 9 Dollar wird er 20,70 Dollar.
- Eine Abweichung des Umsatzes je Aktie um 10 Prozent kann den prognostizierten Kurs um 6 Prozent verändern, angesetzt als 1,34 geteilt durch 22,04.
- Liegt der Prime Rate bei 0,05 statt 0,06, steigt der Kurs um 0,26 Dollar. Liegt er bei 0,07, sinkt der Kurs um 0,26 Dollar. Diese Variable erscheint wenig sensitiv.
- Beim GLD-GDX-Spread hebt die Änderung von Einstieg 2 und Ausstieg 1 auf Einstieg 1 und Ausstieg 0,5 die Sharpe Ratio von etwa 2,3 auf etwa 2,9 im Training und von etwa 1,5 auf etwa 2,1 im Test.
- Oft senkt die Optimierung auf dem Training das Testset. Dann zählt ein auf beiden Mengen gutes, nicht das auf dem Training beste Ergebnis.
- Dieselbe Ein-Tages-Umkehr, nur mit Update zur Eröffnung statt zum Schluss, hebt die Sharpe Ratio 2006 auf dem S&P 500 von etwa 0,25 auf 4,43 vor Kosten und von etwa −3,19 auf 0,78 nach 5 Basispunkten je Trade.
- Coca-Cola zum 18-Fachen war Ende 1993 nur ein Schnäppchen, wenn die Gewinne über längere Zeit jährlich über 15 Prozent wuchsen; diese Annahme traf nicht ein, die Gewinne waren 1996 bis 2002 flach.
- Ryanair zum 16-Fachen der laufenden Gewinnschätzungen erschien durch Kostenvorteile und Wachstum gerechtfertigt; eine weitere Verdopplung des Ölpreises verdüsterte den Gewinnausblick, die Aktien fielen um 30 Prozent, und Greenberg hält den langfristigen Wert gleichwohl für ungeschmälert.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 267–286 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-015-p267-p286|S. 267–286]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 400–419 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-022-p400-p419|S. 400–419]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 533–552 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-029-p533-p552|S. 533–552]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 552–571 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-030-p552-p571|S. 552–571]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-008-p134-p153|S. 134–153]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 210–229 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-012-p210-p229|S. 210–229]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-016-p286-p305|S. 286–305]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-020-p362-p381|S. 362–381]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 438–457 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-024-p438-p457|S. 438–457]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-012-p210-p229|S. 210–229]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-015-p267-p286|S. 267–286]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 742–761 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-040-p742-p761|S. 742–761]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]

## Verwandte Themen
