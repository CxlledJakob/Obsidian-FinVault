---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Trade-Auswertung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Holding Period


## Kurzdefinition

- Jede Wette hat eine Haltedauer vom Zeitpunkt ihrer Entstehung bis zu dem Zeitpunkt t1, an dem die erste Barriere berührt wird.
- Die durchschnittliche Haltedauer ist die mittlere Zahl der Tage, über die eine Wette gehalten wird.
- Die Dauer eines Trades ist die beabsichtigte Haltedauer. Kurzfristig sind 0 bis 2 Monate, mittelfristig 2 bis 6 Monate und langfristig 6 Monate oder mehr.

## Kernaussagen

- Hochfrequente Strategien können eine Position nur Bruchteile von Sekunden halten, niederfrequente Strategien über Monate oder Jahre.
- Kurze Haltedauern können die Kapazität der Strategie begrenzen.
- Die Haltedauer hängt mit der Wettfrequenz zusammen und ist von ihr verschieden.
- Eine Strategie kann einmal im Monat wetten, etwa zur Veröffentlichung der Nonfarm Payrolls, und jede Wette nur wenige Minuten halten.
- Die Strategien dieses Kapitels halten Positionen über mehrere Tage und heißen deshalb Interday-Momentum-Strategien; die Intraday-Strategien höherer Frequenz folgen im nächsten Kapitel.
- Viele Interday-Momentum-Strategien leiden unter einer neu entdeckten Schwäche, von der Intraday-Momentum-Strategien weniger betroffen sind.
- Als Lookback und Haltedauer wird das Paar aus vergangener und künftiger Periode gewählt, das die höchste positive Korrelation liefert.
- Aus Handelssicht ist eine möglichst kurze Haltedauer vorzuziehen, weil kurze Haltedauern die besten Sharpe Ratios erzeugen.
- Die Vorlage von Moskowitz, Yao und Pedersen 2012 kauft bei positiver und verkauft bei negativer 12-Monats-Rendite und hält die Position einen Monat; hier wird statt monatlich täglich entschieden, und jeden Tag wird nur ein Fünfundzwanzigstel des Kapitals eingesetzt.
- Für TU werden Lookback 250 und Haltedauer 25 gewählt, weil dieses Renditepaar einen Korrelationskoeffizienten von 0,27 bei einem p-Wert von 0,02 hat.
- Tägliches Rebalancing macht die Handelssignale einer Momentum-Strategie nicht unabhängiger, wenn Lookback und Haltedauer lang sind.
- Die Dauer, über die Momentum in Kraft bleibt, wird immer kürzer, je mehr Händler es aufgreifen; das betrifft vor allem das kürzerfristige nachrichtengetriebene Momentum des nächsten Kapitels.
- Von Gewinnmeldungen getriebenes Preismomentum dauerte früher mehrere Tage und hält inzwischen kaum bis zum Börsenschluss.
- Wird Preismomentum als langsame Diffusion von Information verstanden, enden Diffusion und Momentum früher, sobald mehr Händler die Information schneller und früher lernen.
- Der Momentum-Händler muss die Haltedauer deshalb womöglich ständig verkürzen, und es gibt dafür keinen vorhersagbaren Zeitplan.
- Der zeitbasierte Ausstieg legt eine Haltedauer fest und schließt die Position, wenn diese Haltedauer erreicht ist.
- Alle bisher besprochenen Momentum-Strategien verwenden nur solche zeitbasierten Ausstiege.
- Die Schulter-Kopf-Schulter-Signale auf den echten Aktienkursen verlieren im Schnitt etwa 0,25 Prozent über eine Haltedauer von 10 Tagen.
- Dieselbe Haltedauer von 10 Tagen ergibt bei den Mustern in den Pseudo-Aktiendaten einen durchschnittlichen Verlust von 0,03 Prozent.
- Für nicht überlappende Renditepaare verlangt der Text, bei längerem Lookback um die Haltedauer vorzurücken und bei längerer Haltedauer um den Lookback.
- Der abgedruckte Code schreitet dagegen um den Lookback vor, wenn der Lookback mindestens so groß wie die Haltedauer ist, und sonst um die Haltedauer.
- Die besten Kompromisspaare für TU sind (60, 10), (60, 25), (250, 10), (250, 25), (250, 60) und (250, 120); aus Handelssicht wird darunter die kürzestmögliche Haltedauer bevorzugt, weil sie die besten Sharpe Ratios erzeugt.
- Beim Vorzeichentest sind die besten Paare (60, 10), (250, 10) und (250, 25).
- Die Arbitrage, die die Rollrendite über den Basiswert extrahiert, hat voraussichtlich kürzere Haltedauer und geringeres Risiko als Buy-and-Hold, weil der verrauschte Spot nicht über lange Zeit ausgemittelt werden muss.
- Die VX-ES-Rollrendite-Strategie von Simon und Campasano hält die Position einen Tag.
- Tägliches Rebalancing macht die Signale eines Momentum-Portfolios nicht unabhängiger, wenn Lookback und Haltedauer lang sind; wenige unabhängige Signale senken die Sharpe Ratio.
- Die querschnittliche Momentum-Strategie auf dem S&P-500-Universum hält 25 Tage, das lineare Mean-Reversion-Modell auf demselben Universum weniger als einen Tag.
- Faktoren außer möglicherweise der Hauptkomponente ändern sich langsam, deshalb werden die Haltedauern so lang wie bei den querschnittlichen Modellen dieses Abschnitts.
- Die Dauer, über die kürzerfristiges nachrichtengetriebenes Momentum wirkt, wird immer kürzer, je mehr Händler es aufgreifen.
- Wird Momentum als langsame Diffusion von Information verstanden, endet es früher, wenn mehr Händler die Information schneller und früher lernen.
- Die Haltedauer muss deshalb womöglich ständig verkürzt werden, und es gibt dafür keinen vorhersagbaren Zeitplan.
- Die Auflösung des Pairs-Geschäfts schon bei Rückkehr des Spreads auf den Mittelwert verkürzt die Haltedauer des Portfolios und kann zugleich mehr Transaktionen und höhere Handelskosten erzeugen.
- Die durchschnittliche Haltedauer einer Aktie an der New York Stock Exchange beträgt 11 Monate.
- Über diese 11 Monate ist die Rendite nur eine Funktion von Preisänderungen und hat mit innerem Wert oder diskontiertem Cashflow nichts zu tun; Montier nennt das Spekulation.
- Weil viele Anleger Rauschen mit Nachrichten verwechseln und einander überlisten wollen, enden sie bei sehr kurzen Zeithorizonten und handeln infolgedessen zu viel.
- Analysten verwenden in der Bewertung meist nur ein oder zwei Jahre als Input, obwohl eine Aktie theoretisch ein langfristiger Anspruch auf Assets ist.
- Diese Kurzfristigkeit passt zur Schrumpfung der Haltedauern; die Analysten bedienen damit die Nachfrage ihrer Kunden.
- Wer mit Dividenden-Diskontmodell oder Total Return bewertet, nutzt eher fünf Jahre und mehr. Das beliebteste Maß, das KGV auf künftigen Gewinnen, bleibt bei ein bis zwei Jahren.
- Die durchschnittliche Aktienhaltedauer der untersuchten Value-Fonds liegt über 5 Jahren, das Maximum bei 17 Jahren und das kürzeste bei 3 Jahren.
- Nach Morningstar hält die Mutual-Fund-Branche eine Aktie im Schnitt nur ein Jahr; bei diesem Horizont wird Investieren nach Montier zur Spekulation.
- In den 1950er und 1960er Jahren lag die durchschnittliche Haltedauer an der NYSE bei 7 bis 8 Jahren; heute sind es 11 Monate.
- Die durchschnittliche Umschlagrate der zehn Fonds in Tabelle 23.2 beträgt 17,6 Prozent.
- Die niedrigste Umschlagrate in der Tabelle hat Tweedy Browne Global Value mit 6 Prozent, die höchste Mutual Beacon mit 35 Prozent.
- Munger und Buffett: Ist der Kauf einer Stammaktie richtig gemacht, ist die Zeit zum Verkauf fast nie.
- Long-only-Manager sind nach den Morningstar-Daten und den Daten von John Bogle am Schrumpfen der Haltedauer ebenso beteiligt wie Hedgefonds.
- Die untersuchten Value-Investoren hatten eine durchschnittliche Haltedauer von 5 Jahren, die durchschnittliche Haltedauer einer Aktie an der New York Stock Exchange beträgt nur 11 Monate.
- Keynes: Moderne Anleger konzentrieren sich zu sehr auf jährliche, vierteljährliche oder sogar monatliche Bewertungen dessen, was sie halten, und auf Kursgewinne und zu wenig auf die laufende Rendite und den inneren Wert.
- Keynes hielt es für ein nützliches Heilmittel, den Kauf einer Anlage dauerhaft zu machen wie eine Ehe, außer aus Tod oder einem anderen schweren Grund, damit nur die langfristigen Aussichten zählen.
- Graham: Unterbewertungen aus Vernachlässigung oder Vorurteil können unangenehm lange bestehen, und dasselbe gilt für überhöhte Preise.
- Je häufiger ein Portfolio geprüft wird, desto wahrscheinlicher wird ein Verlust gesehen.
- In einem konstruierten Universum, in dem alle Manager 3 Prozent Alpha und 6 Prozent Tracking Error haben und 50 Jahre laufen, zeigten rund 70 Prozent drei oder mehr Jahre Underperformance in Folge.
- Goyal und Wahal (2005): Eingestellte Manager hatten in den drei Jahren vor der Einstellung fast 14 Prozent Outperformance und danach insignifikante Renditen; wegen Performance Entlassene hatten davor rund 6 Prozent underperformed und in den drei Jahren danach fast 5 Prozent outperformt.
- Montier nennt das eine Lektion, die Zeithorizonte zu verlängern und die Risiken des Investierens dem Endkunden besser zu erklären.
- Die durchschnittliche Haltedauer einer Aktie an der NYSE lag in den 1950ern und 1960ern bei 7 bis 8 Jahren und liegt heute bei 9 Monaten. Die Abbildung zeigt Bogle-Daten und NYSE-Daten.
- Die durchschnittliche Haltedauer eines Publikumsfonds fiel von 16 Jahren in den 1950ern auf 4 Jahre.
- Eine Gruppe vorbildlicher Value-Investoren hielt im Schnitt 5 Jahre, der durchschnittliche US-Publikumsfonds nur 1 Jahr.
- Die billigsten 20 % des MSCI Europe haben seit 1991 im ersten Jahr rund 3 % Outperformance erzeugt; bei weiterem Halten steigt sie im Schnitt auf 32 % über fünf Jahre.
- Bei den teuersten 20 % nach dem Kurs-Gewinn-Verhältnis fällt der Anteil der Titel mit Outperformance von 38 % im ersten Jahr auf 34 % nach fünf Jahren, und die Renditen werden mit der Zeit schlechter.
- Im Value-Portfolio liefert nur etwa die Hälfte der Titel die Outperformance im ersten Jahr, nach fünf Jahren fast 60 %.
- Die Haltedauer sinkt seit Jahrzehnten. Leichtere Information und immer kürzere Performancemessung werden als Gründe genannt; der Hedgefonds-Boom ist jünger und wird als Erklärung oft überschätzt, kann am Rand aber weitere Kurzfristspieler erzeugen und Long-only-Manager in denselben Wettbewerb ziehen.
- Performancemessung innerhalb des Tages, die nicht an der normalen Varianz der gehaltenen Aktien skaliert ist, misst Rauschen.
- Die Portfolios werden jeden Monat gebildet und dann über verschiedene Zeithorizonte laufen gelassen; überlappende Stichproben ändern die Ergebnisse nicht wesentlich.
- Langfristig outperformanceende Value-Manager hielten im Schnitt fünf Jahre, Aktien an der NYSE elf Monate und der durchschnittliche US-Publikumsfonds etwas über ein Jahr.
- Die Value-Überschussrendite der billigsten 20 Prozent des MSCI Europe nach trailing PE liegt nach zwölf Monaten bei rund 3 Prozent, nach zwei Jahren kumuliert bei 5,7 Prozent und in den Jahren 3 bis 5 bei 8 bis 10 Prozent p.a.
- Die Value-Trefferquote steigt von 50 Prozent auf Einjahressicht auf 57 Prozent bei fünf Jahren, aber nicht massiv.
- Im Growth-Portfolio sinkt der Anteil der Titel mit Marktrendite über dem Index, je länger der Horizont wird, weil das Risiko eines Earnings-Torpedos zunimmt.
- Die Sektor-Tests sortieren jährlich in Tritiles und verfolgen das höchste und das niedrigste Tritile ein Jahr, dann wird der Vorgang wiederholt.
- John Bogle (2005) stellt fest, dass die durchschnittliche Haltedauer von Anlegern in US-Publikumsfonds von mehr als 10 Jahren in den 1950ern auf rund 4 Jahre gefallen ist.
- Die durchschnittliche Haltedauer einer Aktie an der NYSE lag Mitte der 1950er bei 7 bis 8 Jahren und liegt heute bei nur 11 Monaten.
- Der Rückgang ist nicht bloß die Folge des Aufstiegs der Hedgefonds. Bogles Reihe zur Haltedauer professioneller Anleger aus einer ganz anderen Quelle folgt eng dem Verlauf der NYSE-Reihe.
- So kurze Haltedauern haben nichts mit Investment zu tun. Sie sind reine Spekulation.
- Keynes hält es für ein mögliches Heilmittel der Übel moderner Anlagemärkte, den Kauf dauerhaft und unauflöslich zu machen, wie eine Ehe, außer bei Tod oder einem anderen schwerwiegenden Grund, weil der Anleger dann nur noch die langfristigen Aussichten bedenken müsste.
- Die Information Ratio hat eine Darstellung in der Zeit: Aus der Volatilität der Überschussrenditen folgt, wie lange gehalten werden muss, bis eine Strategie mit hoher Wahrscheinlichkeit die Überschussrendite zeigt.
- US-Aktien gegenüber Cash haben eine Information Ratio von 0,37. Das entspricht 14 Jahren Haltedauer, bis Kunden zu 90 Prozent sicher eine Überschussrendite über Cash sehen.
- Die Cheap-Country-Strategie braucht auf Basis der Ex-ante-Information-Ratio eine Haltedauer von sechs Jahren. Das taktische Allokationsmodell braucht sieben Jahre, um zu 90 Prozent sicher die Benchmark zu schlagen.
- Die Langfristrendite enthält die Bewertungsänderung während der Haltedauer, neben Dividendenrendite und realem Dividendenwachstum. Die bewertungsabhängigen Realrenditen sind über zehn Jahre gemessen.
- Quartalsweise Leistungsmessung bleibt bei diesen Horizonten Unsinn.
- Bei Dasgupta et al. (2006) beträgt der Renditeunterschied zwischen den am stärksten verkauften und den am stärksten gekauften institutionellen Aktien über zwei Jahre 17 Prozent und über ein Jahr rund 9 Prozent.
- Die sentimentabhängigen Überschussrenditen gegenüber Cash sind auf die nächsten zwölf Monate gerechnet: rund 13 Prozent bei sehr niedrigem Sentiment und 1,7 Prozent bei sehr hohem.
- Baker und Wurgler (2006) sortieren die Renditen der nächsten zwölf Monate nach Sentiment und nach Merkmalen wie Größe, Alter, Renditevarianz, Profitabilität und Dividende.
- Die Information Ratio übersetzt Strategie-Risiko in eine Haltedauer: US-Aktien gegenüber Cash brauchen 14 Jahre für 90 Prozent Sicherheit, billige Länder sechs Jahre und das taktische Modell sieben Jahre, jeweils auf Ex-ante-Basis für die beiden letzten.
- Die Haltedauer der Anleger ist vom Anlagehorizont des Marktes verschieden. Den Horizont liest man an den Aktienkursen, nicht an den Haltedauern.
- Anleger machen kurzfristige Wetten auf langfristige Ergebnisse. Auch wer eine Aktie nur Monate oder Tage hält, kann damit auf die langfristigen Aussichten der Firma setzen.
- Kommentatoren führen relativ kurze Haltedauern als Beleg an, der Markt sei kurzfristig orientiert.
- Die meisten Firmen brauchen über zehn Jahre wertschaffender Cashflows, um ihren Aktienkurs zu rechtfertigen.
- Nur etwa 10 bis 15 Prozent des Preises der Aktien im Dow Jones Industrial Average stammen aus den Dividenden der nächsten fünf Jahre.
- Hochfrequenzhandel und quantitative Fonds sind heute prominenter als in früheren Generationen. Der vermögensgewichtete Umschlag von Publikumsfonds ist seit dem Dotcom-Hoch im Jahr 2000 gesunken.
- Neben Rendite und Sicherheit der Anleihe ist die gewünschte Haltedauer zu beurteilen; neben dem Geschäfts- und Finanzrisiko des Emittenten besteht ein Marktrisiko, weil das Zinsniveau mit den Wirtschaftsbedingungen schwankt und die Kurse sich gegenläufig zum Marktzins bewegen.
- Ein jäher Kursrückgang durch höhere Zinsen kann den Halter zwingen, die Anleihe bis zur Endfälligkeit zu behalten, den sogenannten Lock-in-Effekt, um realisierte Kapitalverluste zu vermeiden; ein Opportunitätsverlust entsteht, ob er realisiert wird oder nicht.
- Erfordert Planung oder Notwendigkeit einen Verkauf vor Fälligkeit, erzeugt der dann geltende Zins einen Kapitalverlust oder -gewinn; dieses zusätzliche Risiko aus Lock-in oder Kapitalverlust ist beim Kauf zu berücksichtigen.
- Die gewünschte Haltedauer kann außerhalb der Kontrolle des Anlegers liegen: Losziehung im Tilgungsfonds kann sie verkürzen, und die meisten Unternehmensanleihen sind kündbar, sodass eine Kündigung die erwartete Haltedauer verkürzt.
- Viele Vertragsurkunden enthalten einen aufgeschobenen Kündigungsschutz, gewöhnlich fünf bis zehn Jahre. Zur Refinanzierung wird nur gekündigt, wenn der Emittent zu einem Satz unter dem laufenden Kupon refinanzieren kann.
- Der beste Kündigungsschutz in Hochzinsphasen sind früher zu niedrigeren Kupons begebene Anleihen; sie notieren mit großem Abschlag und müssten stark steigen, bevor der Kurs den Kündigungspreis erreicht.
- Anleihen sind typischerweise bis nahe zur Endfälligkeit etwas über pari kündbar; ein starker Zinsrückgang kann den Emittenten auch gegen eine Prämie zur Kündigung bewegen und die tatsächliche Laufzeit verkürzen. Die Kündigungsmöglichkeit kann verhindern, dass der Kurs bei fallenden Zinsen eine erhebliche Prämie erreicht.
- Zwei ähnliche Anleihen, eine mit großem Abschlag und eine mit hohem Kupon, können wegen dieses impliziten Unterschieds im Kündigungsschutz zu verschiedenen Renditen bis zur Endfälligkeit notieren.
- Erwartet der Analyst fallende Zinsen, soll er sich auf Anleihen mit stärkerem Kündigungsschutz konzentrieren, zum Beispiel tief im Abschlag, die nicht notwendig gekündigt werden; die passende Rendite ist dann die bis zur Endfälligkeit. Erwartet er steigende Zinsen, ist schon der Kauf langfristiger Anleihen infrage zu stellen.
- Die Renditeabstände von Anleihen mit verschiedenen Kündigungsmerkmalen, also angebotenen Prämien und Aufschubfristen, weiten sich in Hochzinsphasen und gehen zurück, wenn die Zinsen niedrig sind.
- Die Kündigungsklausel hat insgesamt die realisierten Renditen von Unternehmensanleihen gesenkt, die bei hohen Zinsen begeben wurden.
- Auch die Kurse der bestbewerteten Anleihen fallen, wenn das allgemeine Zinsniveau steigt; die Kurse risikoarmer Anleihen reagieren stärker auf Zinsänderungen als die hochriskanter Titel, weil der reine Zinsanteil an ihrer Rendite höher und der Risikoanteil kleiner ist.
- Käufer von 2,5-Prozent-AAA-Anleihen Anfang der 1950er Jahre, die keinen Kursrückgang für möglich hielten, sahen in den 1960er Jahren Abschläge von 30 und 40 Punkten unter pari; bei dem durch die Fed-Politik mit QE-1, QE-2 und weiteren Programmen erzeugten Niedrigzinsumfeld kann sich die Geschichte wiederholen.
- Langfristige US-Staatsanleihen tragen Kursschwankungsrisiko, weil alle Anleihekurse sich mit den Zinsen ändern; selbst hinsichtlich Kupon und Tilgung sicherste Anleihen können mit großem Abschlag notieren.
- Die Ba/BB-Anleihen von High Flyer Airlines werden für spekulative Konten auf eine Haltedauer von drei Jahren geprüft; Kupon 6 Prozent, Kaufkurs 84, und es wird erwartet, dass der Kurs mit fallenden Zinsen steigt, bei einer gewissen Chance des Rückgangs.
- Die geschätzte Kursverteilung über drei Jahre ist Wahrscheinlichkeit 0,1 auf 81, 0,3 auf 87 und 0,6 auf 93.
- Die Consolidated 5s, von S&P mit AA und von Moody’s mit Aaa bewertet, haben minimales Ausfallrisiko, aber ein Zinsanstieg kann vor der Fälligkeit einen Kapitalverlust oder eine eingefrorene Position erzeugen.
- Die Prognose der Zinsen gleichwertiger Papiere im nächsten Jahr ist Wahrscheinlichkeit 0,2 auf 7,4 Prozent, 0,5 auf 6,8 Prozent und 0,3 auf 6,2 Prozent; gefragt ist die Wahrscheinlichkeit eines buchmäßigen Kapitalverlustes bis zum nächsten Jahr und die erwartete Rendite bei Verkauf im nächsten Jahr. Gekauft wird die zu 90 notierende Emission 2014.
- Die Haltedauer ist bei Aktien wie bei Anleihen und Vorzugsaktien wichtig, weil niemand ein Papier unendlich hält. Beim Verkauf entstehen Kursgewinne oder Kursverluste.
- Preisänderungen über die Haltedauer entstehen aus drei Quellen: geänderte Marktzinsen, ein geändertes Risikoprofil der Firma oder geänderte Erwartungen über die Dividenden nach der Haltedauer.
- Die Rendite eines Käufers, der heute P0 zahlt und in n Jahren zu Pn verkauft, erfüllt P0 gleich der Summe der abgezinsten Dividenden von t gleich 0 bis n plus Pn geteilt durch (1 plus i) hoch n.
- Die beste Schätzung von Pn im Zeitpunkt 0 ist der Barwert der Dividenden ab dem Jahr n plus 1. Setzt man sie ein, entsteht wieder das unendliche Dividendenmodell.
- Wer nur nebenbei handelt, sollte Strategien erwägen, die über Nacht halten; Intraday-Strategien verlangen volle Automatisierung, die meist auf Autopilot läuft und nur bei Problemen alarmiert.
- Strategien für kurzfristiges Einkommen und für langfristigen Kapitalzuwachs unterscheiden sich vor allem in der Haltedauer.
- Je regelmäßiger Gewinne realisiert und Einkommen erzeugt werden sollen, desto kürzer sollte die Haltedauer sein.
- Die Vorstellung mancher Anlageberater, maximales langfristiges Wachstum erreiche man mit Buy-and-Hold, ist mathematisch falsch.
- Maximales langfristiges Wachstum erreicht die Strategie mit der maximalen Sharpe Ratio, sofern ausreichend hoher Hebel zugänglich ist.
- Eine sehr kurze Haltedauer mit kleiner Jahresrendite und sehr hoher Sharpe Ratio ist einer langen Haltedauer mit hoher Jahresrendite und niedrigerer Sharpe Ratio vorzuziehen, auch wenn das Ziel langfristiges Wachstum ist; Schranken sind Steuern und die Grenze der Margin-Aufnahme.
- Wie lange das neue Regime gewöhnlich anhält, ist die Frage nach der optimalen Haltedauer.
- Im GS-Beispiel sind die Haltedauern selbst Regeln: 1, 5, 10, 20, 40 und 60 Tage. Ein vorgefertigtes Programm Holding Period nimmt diese Parameter auf und lässt sich in Lisp selbst bauen.
- Ein Perceptron bestimmt die besten Gewichte der Regeln mit verschiedenen Haltedauern auf einem gleitenden historischen Fenster, mit dem Ziel, den Gesamtgewinn in diesem Fenster zu maximieren.
- Das Perceptron zwingt nicht dazu, eine Position genau N Tage zu halten, auch wenn die Einzelregel im Fenster so gebaut war. Jeden Tag fällt die Entscheidung Kauf, Verkauf oder nichts, aus der neuesten Optimierung und der linear gewichteten Summe der Regeln.
- Wettbewerb bei Momentum-Strategien verkürzt den Horizont, über den der Trend anhält. Je schneller sich die Nachricht verbreitet und je früher mehr Händler den Trend aufnehmen, desto früher ist der Gleichgewichtspreis erreicht. Ein Trade nach diesem Gleichgewichtspreis ist unprofitabel.
- Momentum aus Liquiditätsbedarf oder Herdenverhalten hat keinen zuverlässig schätzbaren Horizont und ist deshalb nicht profitabel handelbar.
- Im GS-Beispiel waren die Haltedauern die einzigen Parameter, über die optimiert werden durfte. Das begrenzt den Data-Snooping-Bias.
- Eine feste Haltedauer ist der Standardausstieg für Momentum-Modelle, Reversal-Modelle und saisonale Strategien.
- Eine Quelle von Momentum ist die langsame Diffusion von Information. Dieser Prozess hat eine endliche Lebensdauer, und deren Mittelwert bestimmt die optimale Haltedauer.
- Diese optimale Haltedauer wird typischerweise kürzer, weil die Diffusion schneller wird und mehr Händler die Gelegenheit aufgreifen. Eine Woche im Backtest kann heute nur noch ein Tag sein, und die Strategie kann ein Jahr später unprofitabel werden.
- Die Haltedauer aus dem Strategie-Backtest abzuleiten ist anfällig für Data-Snooping, weil die Zahl historischer Trades begrenzt sein kann. Bei nachrichten- oder ereignisgetriebenem Momentum gibt es keine Alternative.
- Bei Mean Reversion liefert die Halbwertszeit der Ornstein-Uhlenbeck-Formel eine statistisch robustere Haltedauer, weil die ganze Zeitreihe eingeht und nicht nur die Tage mit ausgelöstem Trade.
- Die Halbwertszeit ist ln(2)/θ und die erwartete Zeit, bis der Spread die Hälfte seiner anfänglichen Abweichung vom Mittel aufgeholt hat.
- Für den Spread aus GLD und GDX beträgt diese Halbwertszeit 10,0037 Tage, also etwa 10 Tage. Ungefähr so lange soll man den Spread halten, bis er profitabel wird.
- Zielpreis µ und Halbwertszeit können gemeinsam gelten: aussteigen, sobald eines erfüllt ist.
- Die Schätzung der optimalen Haltedauer einer Mean-Reversion-Strategie kann wegen der Ornstein-Uhlenbeck-Formel recht robust sein.
- Die Schätzung der optimalen Haltedauer einer Momentum-Strategie kann wegen der kleinen Zahl von Signalen fehleranfällig sein.
- Wettbewerb unter Händlern verkürzt tendenziell die optimale Haltedauer eines Momentum-Trades.
- Faktormodelle haben typischerweise eine relativ lange Haltedauer und lange Drawdowns wegen Regimewechseln.
- Strategien mit einer Haltedauer über Wochen oder Monate statt Tagen waren von der Umstellung auf die Dezimalisierung weitgehend unberührt.
- Dieses dynamische Merkmal der Modelle erklärte wesentlich die Performance-Spaltung über 2000 bis 2002.
- Bei einer Haltedauer von zwei Monaten wird von einer Reversionswette im Mittel 2 Prozent oder 80 Cent erwartet, bei einem Jahresziel von 12 Prozent oder 1 Prozent im Monat und einer Aktie von 40 Dollar.
- Hochfrequente Reversionsstrategien setzen viele Wetten auf kleine relative Bewegungen.
- Rückgaben von Long-only-Fonds erzeugen Kursbewegungen von kumulativ viel größerem Ausmaß als diese kleinen relativen Bewegungen.
- Der Verkauf der Longs und der Rückkauf der Shorts muss über den natürlichen Zyklus der anderen Spieler anhalten; tut er das nicht, werden anfängliche Verluste umgekehrt, bevor bestehende Trades abgewickelt sind.
- Ab Mitte 2000 erzielten Praktiker der Hochfrequenz-Statistical-Arbitrage allgemein eine schlechte Rendite, in vielen Fällen über weite Teile von 2000 und 2001 eine negative.
- Die Spaltung in Misserfolge und Erfolge im Jahr 2000 markiert einen Zustandswechsel in der Dynamik der Hochfrequenz-Reversion.
- Manche Manager lieferten noch zwei weitere Jahre ausgezeichnete Renditen und stellten die Performance Anfang 2002 ebenfalls ein.
- Die Dynamik wurde erratisch, mit variabel längeren oder kürzeren Haltedauern.
- Dauert eine Bewegung doppelt so lange, ist die Rendite aus dieser Bewegung halbiert, und die praktische Wirkung ist größer als die Halbierung.
- Untätigkeit institutioneller Manager verlangsamt vordergründig das Tempo der Reversion und verlängert die Schwingungsperiode.
- Zöge man nur die Enden der Welle auseinander und änderte sich sonst nichts, würde allein diese Dynamikverschiebung die Strategierendite dramatisch senken.
- Die Evidenz zeigt, dass das Tempo der Reversion 2002 bis 2004 langsamer wurde, nicht schneller.
- Schnellere Reversion erhöht die Rendite, wenn genug Gelegenheiten das Kapital voll beschäftigen.
- Ein längerer Lookback liefert den Gewinn über eine verlängerte Dauer und damit eine viel niedrigere Rendite.
- Erfolgreiche Trades in choppy Bedingungen werden kürzer gehalten, um Ausbrüche, Fehlausbrüche oder die Rückkehr in die Range zu nutzen.
- Verlusttrades in denselben Bedingungen werden länger gehalten und drehen, bevor ferne Kursziele erreicht sind.
- Längerfristige Trades werden auf Rücksetzern aufgestockt, nachdem sie in die richtige Richtung gelaufen sind und profitabel bleiben.
- Ein Trader kürzte die vorgesehene Haltedauer, indem er auf dem ersten Rebound ausstieg, statt die Idee bis zum Anfangsziel zu halten.
- Einen längerfristigen Trade Tick für Tick zu verfolgen zeigt Unbehagen mit der Position und ist kein Argument für eine kürzere Haltedauer.
- David Adler misst die durchschnittliche Zeit bis zum Punkt maximaler Hitze, getrennt für Gewinn- und Verlusttrades; der Vergleich soll Regeln liefern, wie lange Positionen zu halten sind.
- Je Markt erfasst er die durchschnittliche Zeit, die in Verlusttrades verbracht wird.
- Die Kennzahlen zur Haltedauer gehören zu denen, die auf die Gruppe der Gewinner und die Gruppe der Verlierer getrennt angewendet werden.
- Ein ernsthafter Trader plant die erwartete Dauer jedes Trades. Verschiedene Zeitrahmen bieten verschiedene Chancen und tragen verschiedene Risiken.
- Langfristiges Trading oder Investieren misst die erwartete Haltedauer in Monaten, manchmal in Jahren.
- Der Vorteil der langen Haltedauer ist wenig tägliche Aufmerksamkeit und die Möglichkeit spektakulärer Gewinne. Der Nachteil ist, dass Drawdowns unerträglich schwer werden können.
- Swing-Trading misst die erwartete Dauer in Tagen, manchmal in Wochen.
- Die Vorteile des Swing-Tradings sind ein Reichtum an Gelegenheiten und eine ziemlich enge Risikokontrolle. Der Nachteil ist, dass große Trends verpasst werden.
- Daytrading misst die erwartete Dauer in Minuten, selten in Stunden.
- Die Vorteile des Daytradings sind sehr viele Gelegenheiten und kein Übernachtrisiko. Die Nachteile sind, dass es sofortige Reflexe verlangt und Transaktionskosten ein Faktor werden.
- Die Haltedauer zu wechseln ist ein häufiges Problem, sei es weil das Leben ein so enges Verfolgen der Märkte nicht mehr erlaubt oder weil Renditen aus längeren Bewegungen geerntet werden sollen. Der Wechsel der Zeitebene kostet sehr oft einen furchtbaren Preis.
- Was für den Scalper Signal ist, ist für den Investor Rauschen. Mit der längeren Zeitebene verschiebt sich die kognitive Arbeit weg von der Mustererkennung hin zu einer Informationsverarbeitung, die oft nicht die kennzeichnende Stärke ist.
- Verkürzen Investoren die Zeitebene, beschleunigen sie das Denken und können das explizite Schlussfolgern kurzschließen, das ihre Stärke ist.
- Klassische Scalper handeln sehr kurze Zeitebenen von Sekunden bis Minuten. Der kurzfristige Positionstrader, der Positionen Stunden bis wenige Tage hält, muss die kurzfristigen Muster übersehen, die das tägliche Brot des Scalpers sind.
- Die Mustererkennung des Scalpers ist implizit und wahrnehmungsbasiert. Die Arbeit des Investors, makroökonomische Trends oder überzeugende Bewertungen durch gründliche Recherche zu finden, ist explizit und in ausgiebiger Analyse begründet.
- Lässt man einen kurzfristigen Trade zu einer längerfristigen Position werden, statt auf einem vorher gewählten Niveau auszusteigen, steigt mit der Haltedauer auch die Variabilität der Renditen.
- Der Trader wird dadurch für einen ungeplanten großen Verlust verwundbar.
- Die Zeitebene zu strecken ist gleichbedeutend mit dem Ausweiten der Positionsgröße.
- Eine langfristige Position mit X Kontrakten kann viel riskanter sein als eine kürzere Position mit einem Vielfachen von X Kontrakten.
- Liegen Ziele und Stops relativ zur erwarteten Haltedauer zu weit weg, überschätzt man die Volatilität dieser Haltedauer. Die Position läuft oft zunächst richtig und kehrt danach um.
- Verkleinert man die Position und verlängert die Haltedauer, um einen Trend zu reiten, kann die Position ohne klar definierte Haltedauer und ohne Stop über den verlängerten Zeitraum trotzdem bedeutsame Verluste erleiden.
- Historisch fundierte Stresstests sollen zeigen, wie weit der Markt in der gewählten Haltedauer und bei absehbaren Volatilitätsniveaus gegen einen laufen kann.
- Es ist nicht ungewöhnlich, dass ein Trader Einstiegspunkte gut trifft und an kurzfristigen Bewegungen verdient, den Edge aber verliert, wenn er Positionen länger hält.
- Die Tage im Trade gehören zu den Kennzahlen des fortgeschrittenen Testens, neben Expectancy, Drawdown und Overfitting.

## Funktionsweise

- Eine Wette gilt zu einem Zeitpunkt loc als aktiv, wenn sie vor oder bei loc eröffnet wurde und loc vor ihrem Endzeitpunkt liegt oder das Ende noch unbekannt ist.
- Die Prognose zur Barriere i impliziert einen prognostizierten Preis zum Ende der Haltedauer, und im Intervall bis zu diesem Ende schwankt der Marktpreis, während weitere Prognosen entstehen können.
- Der Schätzer bildet die mittlere Haltedauer in Tagen über die Einstiegszeitpunkte.
- Wird eine bestehende Position vergrößert, wird die Einstiegszeit mit der Positionsgröße neu gewichtet.
- Wird die Position verkleinert, geht die seit dem Einstieg verstrichene Zeit mit dem geschlossenen Umfang in den Durchschnitt ein.
- Beim Drehen der Position wird die Haltedauer der alten Seite mit deren absolutem Umfang festgehalten, und die Einstiegszeit wird neu gesetzt.
- Läuft das Einstiegsmodell in kürzeren Abständen als die optimale Haltedauer, dient ein neues Einstiegssignal mit entgegengesetztem Vorzeichen als Ausstieg. Man kann glattstellen oder in die Gegenposition wechseln.
- Viele Hochfrequenz-Experten nennen keine Strategie hochfrequent, die Positionen länger als ein paar Sekunden hält. Der Autor fasst den Begriff weiter und zählt jede Strategie dazu, die keine Position über Nacht hält.

## Voraussetzungen


## Anwendung im Trading

- Wer einen Vollzeitjob hat, kann ein langfristiges System nutzen, das abends etwa eine halbe Stunde Schlussdaten braucht. Die Stop-Orders gehen für den nächsten Tag an den Broker. Viele Profis, die den ganzen Tag an den Märkten sind, nutzen trotzdem langfristige Systeme nur mit Tagesschlussdaten.
- Kurzfristig begrenzt die Zeit die Gewinne. Langfristig kann ein Trade theoretisch eine unendliche Gewinnchance haben, und ein oder zwei Trades können das ganze Jahr tragen.

## Regeln und Kriterien

- Die Halbwertszeit der Mean Reversion sagt, welche Haltedauer zu erwarten ist und welcher Lookback zu verwenden ist.
- Bei einer Halbwertszeit von 20 Tagen soll für eine Mean-Reversion-Strategie kein Lookback von 5 Tagen für gleitenden Durchschnitt oder Standardabweichung verwendet werden.
- Den Lookback auf ein kleines Vielfaches der Halbwertszeit zu setzen, liegt oft nahe am Optimum.
- Im Devisenhandel bedeutet Overnight, eine Position bis oder über 17:00 Uhr ET zu halten.
- Ist man ein Paar B.Q über Nacht long, beträgt die Zinsdifferenz iB minus iQ; ist der Zins der Quotierungswährung höher als der der Basiswährung, ist dieser Rollover-Zins ein Sollzins.
- Wegen der Abwicklung an T plus 2 wird der Rollover mit eins plus der Zahl der geschlossenen Tage multipliziert, wenn die Position den 17:00-Uhr-ET-Schluss an Tag T übersteht und Tag T plus 3 für eine der beiden Währungen ein Wochenende oder Feiertag ist; wer am Mittwoch über 17:00 Uhr ET hält, hat den dreifachen Tagessatz, weil Samstag und Sonntag geschlossen sind.
- Bei USD.CAD und USD.MXN liegt die Abwicklung an T plus 1, sodass der Rollover nur dann mit den geschlossenen Tagen multipliziert wird, wenn Tag T plus 2 ein Wochenende oder Feiertag ist; den dreifachen Tagessatz gibt es damit, wenn die Position den Donnerstag über 17:00 Uhr ET hinaus gehalten wird.
- Beim CL-Kalender-Spread beträgt die Haltedauer eines Kontraktpaars 3 Monate, also 61 Handelstage.
- 10 Tage vor Verfall des aktuellen Near-Kontrakts wird auf das nächste Kontraktpaar gerollt, und die Verfälle von Near und Far liegen 1 Jahr auseinander.
- Bei reinen Intraday-Positionen sind die Finanzierungskosten null.
- Die Strategie niedriger gegen hoher Trailing-Kurs-Gewinn-Verhältnisse am MSCI World von 1980 bis 2005 wird mit einjähriger Haltedauer und jährlichem Rebalancing gemessen: die Dezile entstehen zu Jahresbeginn, die Performance über die folgenden zwölf Monate.
- An jedem Handelstag wird jeder Trade so objektiv wie möglich einer Haltedauer zugeordnet, zusammen mit Strategie, Produktgruppe und Überzeugung.
- Ob die Rendite bis zur Endfälligkeit oder die Rendite bis zur ersten Kündigung zu verwenden ist, hängt von der langfristigen Zinsprognose ab: Bleiben die Sätze oder fallen sie weiter, wird die Anleihe mit hoher Sicherheit gekündigt, und die Rendite bis zur ersten Kündigung ist richtig; wird ein Anstieg erwartet, besonders über den laufenden Kupon hinaus, lässt sich für die Rendite bis zur Endfälligkeit argumentieren.
- Wird die Anleihe bis zur Endfälligkeit gehalten, ist die Verteilung der Renditen riskanter Anleihen stark schief; bei kürzerer Haltedauer wird sie symmetrischer, und bei einem Jahr Haltedauer, Endkurs plus Einkommen gegen Anfangskurs, liegt sie wahrscheinlich nahe an der Normalverteilung.
- Wer Visual Basic, Java, C# oder C++ kann, kann Hochfrequenzstrategien und eine große Zahl von Wertpapieren prüfen; sonst bleiben Strategien, die nur einmal am Tag oder nur wenige Aktien, Futures oder Währungen handeln. Ein beauftragter Programmierer kann diese Grenze aufheben.
- Eine durchschnittliche Haltedauer von einem Jahr erzeugt wenig Monatseinkommen, außer jeden Monat startet ein neues Teilportfolio, das jeweils ein Jahr gehalten wird.
- Auch bei durchschnittlich einem Monat Haltedauer schwankt der Monatsgewinn stark, außer das Portfolio hält Hunderte verschiedene Aktien, was aus dieser Staffelung folgen kann; monatliches Einkommen ist dann nicht verlässlich.
- Handelt eine Strategie nur wenige Male im Jahr, wird ihre Sharpe Ratio kaum hoch sein. Sie kann Teil eines Mehrstrategien-Geschäfts sein und scheidet als Hauptgewinnzentrum aus.
- Eine Mean-Reversal-Position über die Haltedauer oder eine Gewinnobergrenze zu schließen ist deutlich sinnvoller als über einen Stop-Loss, weil der Stop oft den schlechtesten Zeitpunkt trifft. Ausnahme ist ein plötzlicher Wechsel in ein Momentum-Regime wegen jüngster Nachrichten.
- Wer in mehr als einem Zeitrahmen arbeitet, sollte diese Trades in verschiedenen Konten führen, um die Leistung je Zeitrahmen zu bewerten.
- Ein sehr langfristiger Blick ändert das Portfolio wahrscheinlich nur einmal im Quartal.
- Beim Aktienhändler oder langfristigen Futurehändler dauern die Positionen 1 bis 6 Monate.
- Kürzerfristiger Handel reicht vom Daytrading bis zum Swingtrading von 1 bis 3 Tagen. Ein Swingtrader kann mehrere Trades am Tag machen, keiner länger als ein oder zwei Tage.
- Der Daytrader macht drei bis zehn Trades am Tag und ist zum Marktschluss immer draußen. Im Daytrading gibt es kein Übernachtrisiko, deshalb ist selbst in großen Märkten wenig oder keine Margin nötig.
- Beim Test der Einstiegszuverlässigkeit werden eine Stunde, das Tagesende und 1, 2, 5, 10 und 20 Tage geprüft. Besser als der Zufall zeigt sich vor allem in den Spannen von 1 bis 5 Tagen.

## Risiken und Grenzen

- Ist die Halbwertszeit sehr lang, lassen sich in einem gegebenen Zeitraum nur wenige Round-Trips abschließen, und die Strategie ist wenig profitabel.
- Bei kurzfristigen Strategien wie dem AUD-CAD-Beispiel mit ungleichem Hedge ist die Wirkung der Rollover-Zinsen meist nicht groß; Overnight-Strategien müssen sie in den Backtest nehmen.
- Lange Lookbacks und Haltedauern ergeben wenige unabhängige Signale und damit eine niedrigere Sharpe Ratio.
- Wer eine gute langfristige Gelegenheit verpasst, kann aus einem Gewinnjahr ein Verlustjahr machen. Langfristige Trades sind selten.
- Bleibt eine Strategie zu viele Tage im Trade, kann sie Marktspikes, News, Volatility Grabs und Stop-Loss-Hunting einfangen und sich zu zufällig verhalten.
- Dieselbe Zufälligkeit kann im Backtest gut aussehen und im Live-Lauf schlecht sein.
- Wochen ohne Trades können die Psyche im Live-Handel belasten.

## Beispiele

- Für USD.CAD ergibt die Regression eine Halbwertszeit von etwa 115 Tagen.
- In Tabelle 6.2 betragen die Haltedauern 10 Tage für BR, 40 Tage für HG und 25 Tage für TU.
- Die VX-ES-Rollrendite-Strategie hält die Position einen Tag.
- Die vereinfachte querschnittliche Rohstoffstrategie hält den besten und den schlechtesten Future 25 Handelstage, entsprechend einem Monat.
- Die Arbitrage gegen den Basiswert oder einen Proxy hat voraussichtlich eine kürzere Haltedauer als das Buy-and-Hold des Futures, weil dort lange gehalten werden muss, bis die laute Spot-Rendite sich herausmittelt.
- Faktoren außer möglicherweise der Hauptkomponentenanalyse ändern langsam, deshalb sind die Haltedauern beim Rang nach Faktoren so lang wie bei den querschnittlichen Modellen dieses Abschnitts.
- Das PRESSURE-Portfolio wird vierteljährlich angepasst, weil Holdings-Daten in der Regel nur vierteljährlich vorliegen.
- Das lineare Mean-Reversion-Modell für S&P-500-Aktien hält weniger als einen Tag, die gegenläufige querschnittliche Momentum-Strategie 25 Tage.
- Die übrigen Umschlagraten in Tabelle 23.2 sind Clipper 13 Prozent, FPA Capital 26 Prozent, First Eagle Global 12 Prozent, Oak Value 29 Prozent, Oakmark Select 16 Prozent, Longleaf Partners 17 Prozent, Legg Mason Value 13 Prozent und Tweedy Browne American Value 9 Prozent.
- In der Beispielaufstellung 2013, Tabelle 2.2, liegt die Summe der kurzfristigen Renditen bei 3,4 Prozent, der mittelfristigen bei 5,8 Prozent und der langfristigen bei minus 0,3 Prozent.
- Dieselbe Tabelle zeigt als Jahressumme Devisen 3,3 Prozent, Rohstoffe 5,1 Prozent, Festzins minus 0,6 Prozent, Aktien minus 0,1 Prozent und Cross-Sectional 1,2 Prozent.
- Der Großteil dieser Beispielrenditen kommt aus Devisen und Rohstoffen und aus den kurzen und mittleren Fristen.
- Die Einzelwerte lauten, kurz, mittel und lang: Devisen 2,1, 0,9 und 0,3 Prozent, Festzins 0,5, minus 0,5 und minus 0,6 Prozent, Rohstoffe 0,8, 3,2 und 1,1 Prozent, Aktien minus 0,3, 1,2 und minus 1,0 Prozent, Cross-Sectional 0,3, 1,0 und minus 0,1 Prozent.
- Für die Royal 5s of 2034, 2014 zu 800 gekauft und zehn Jahre gehalten, beträgt die Haltedauerrendite 6,25 Prozent bei unverändertem Kurs 80, 7,06 Prozent bei Kurs 90 und 7,78 Prozent bei pari; die Wahrscheinlichkeiten dieser Zinspfade sind 0,6, 0,3 und 0,1, und die Rendite bis zur Endfälligkeit von 6,67 Prozent liegt über der erwarteten Zehnjahresrendite von 6,55 Prozent.
- Mit Wahrscheinlichkeit 0,588 werden wegen steigender Zinsen nur 6,25 Prozent verdient, mit Wahrscheinlichkeit 0,020 im Ausfall nur 1,60 Prozent.
- Grand Union Power wird fünf Jahre gehalten, Dividende 2 Dollar, Kaufkurs 23,375 Dollar, erwarteter Kurs in fünf Jahren 25 Dollar bei einem dann erwarteten Yield von 8 Prozent. Die erwartete Rendite ist etwa 12 Prozent.
- Bei zyklischen Aktien ist für jedes Jahr der Haltedauer eine eigene Dividende zu prognostizieren, und der Endkurs ist schwieriger als bei Income-Aktien.
- Bei Wachstumsaktien sind die Dividenden in der nahen Haltedauer oft vernachlässigbar oder null. Die Rendite entsteht aus der Kurssteigerung bis zum Endkurs, und dieser Endkurs hängt am Dividendenstrom nach dem Horizont.
- Der CEA-Käufer vom Ende 2014 bis 2019 erwartet bei Kauf zu 138 Dollar und Endkurs 199,40 Dollar eine zusammengesetzte Jahresrendite von 12 Prozent.
- Die beste Equity-Kurve nutzt ein Optimierungsfenster von 50 Tagen: 37,93 Prozent Brutto-Gesamtrendite über sechs Monate bei 89 Roundtrips, gegen 15,77 Prozent Buy-and-hold auf GS mit 14 Prozent Drawdown. Die beste einzelne Routine, Haltedauer 10 Tage auf der 1-Prozent-Regel, kam auf 18,55 Prozent brutto. Die Länge des Fensters selbst wäre optimierbar gewesen und wurde ausgelassen.
- Bei SpikeTrade.com dauern die meisten Trades wenige Tage. Manche Mitglieder halten Wochen und sogar Monate, andere springen innerhalb von Stunden hinein und heraus.
- Daytrading heißt, Trades innerhalb einer einzigen Marktsession zu eröffnen und zu schließen.
- Der kurzfristige Devisenhändler hielt keinen Trade länger als ein oder zwei Tage und machte etwa sechs Trades täglich.
- Eine Makro-Traderin mit überlegener Bilanz musste in der neuen Firma große Ideen auf kürzeren Zeitebenen führen, weil die Risikobereitschaft nach Verlusten von nur einigen Prozent des Kapitals gekürzt werden konnte. Die Zerhacktheit nahm sie zu schlechten Preisen aus den besten Ideen. Sie überwand das, indem sie die Positionen verkleinerte, die Stops weiterte und Optionen nutzte, um in den längerfristigen Sichten durchzuhalten.
- Tina stieg vom Daytrading auf längerfristige Optionsstrukturen um. Die relativ risikoarmen Strategien ließen sie Positionen über Wochen halten, mit minimalem Zeitaufwand für Hedge oder Anpassung; Recherche und Vorbereitung lagen am Wochenende.
- Ein deliberativer Trader fühlte sich bei schnellen chartbasierten Setups gehetzt, und die Entscheidungen wurden schlecht. Nach dem Wechsel auf eine längere Haltedauer und selektivere Kriterien für Ein- und Ausstieg war die Disziplin in Ordnung.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 153–172 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-009-p153-p172|S. 153–172]]
- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 153–172 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-009-p153-p172|S. 153–172]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 115–134 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-007-p115-p134|S. 115–134]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 134–153 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-008-p134-p153|S. 134–153]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 191–210 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-011-p191-p210|S. 191–210]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 210–229 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-012-p210-p229|S. 210–229]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 248–267 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 267–286 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-015-p267-p286|S. 267–286]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 286–305 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-016-p286-p305|S. 286–305]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 305–324 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-017-p305-p324|S. 305–324]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 381–400 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-021-p381-p400|S. 381–400]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 400–419 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-022-p400-p419|S. 400–419]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 20–39 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-002-p020-p039|S. 20–39]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 229–248 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-013-p229-p248|S. 229–248]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 248–267 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-014-p248-p267|S. 248–267]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 267–286 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-015-p267-p286|S. 267–286]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-016-p286-p305|S. 286–305]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 175–178 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-012-p175-p178|S. 175–178]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 319–338 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-021-p319-p338|S. 319–338]]
- The New Trading For a Living.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-010-p172-p191|S. 172–191]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-007-p115-p134|S. 115–134]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-008-p134-p153|S. 134–153]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 335–354 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-020-p335-p354|S. 335–354]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]

## Verwandte Themen
