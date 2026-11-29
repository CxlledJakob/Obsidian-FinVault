---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Diversifikation


## Kurzdefinition

- Diversifikation nur nach Assetklasse, Sektor und Einzeltitel genügt nicht; nötig ist zusätzlich Diversifikation nach Timeframe.
- Timeframe-Diversifikation setzt die Analyse in Long- und Short-Ideen um und nicht nur in mögliche Long-Positionen.
- Ein diversifiziertes Portfolio berücksichtigt die Korrelationen zwischen den Anlagen, statt alles in die Titel mit den höchsten erwarteten Renditen zu legen.

## Kernaussagen

- Timeframe-Diversifikation heißt, kurze, mittlere und lange Laufzeiten zugleich zu halten, wie im Fixed Income üblich. Für Aktieninvestoren und Berater gilt dasselbe.
- Gelingt sie, wirkt sie als Hedge gegen große Liquidationswellen, Short-Eindeckungsrallyes und andere kurze, nachrichtengetriebene Bewegungen, die den Markt an den Bruchpunkt bringen.
- Auch in einem langfristigen Trend können Gegenbewegungen leicht 5 bis 10 Prozent zurücknehmen.
- Sektoren, Branchen und Einzeltitel laufen häufiger gegenläufig oder rotieren, als dass sie sich gemeinsam bewegen.
- Zur Streuung gehört, Titel oder Märkte zu shorten, die voraussichtlich auseinanderlaufen.
- Nur in eine Richtung positioniert zu sein ist riskant, weil Märkte abrupt drehen können.
- Markowitz' Fluch besagt, dass mit stärkerer Korrelation der Anlagen der Bedarf an Diversifikation steigt, die Lösungen aber instabiler werden.
- Der Nutzen der Diversifikation wird oft durch Schätzfehler mehr als aufgezehrt.
- Hierarchical Risk Parity baut ein diversifiziertes Portfolio aus der Information der Kovarianzmatrix und braucht dafür keine invertierbare Matrix.
- Eine Baumstruktur verbindet N Knoten mit nur N minus 1 Kanten, sodass Gewichte nur unter Peers auf den Hierarchieebenen neu verteilt werden.
- Die Gewichte laufen von oben nach unten, analog zum Aufbau vieler Manager von der Assetklasse über Sektoren zu Einzeltiteln.
- Hierarchical Risk Parity kompromittiert zwischen Streuung über alle Anlagen und Streuung über Cluster auf mehreren Hierarchieebenen.
- Dieser Kompromiss aus beiden Streuungen schützt besser gegen gemeinsame und gegen idiosynkratische Schocks als CLA oder das Inverse-Varianz-Portfolio.
- Exakte analytische Lösungen können deutlich schlechter abschneiden als näherungsweise Machine-Learning-Lösungen.
- De Miguel und Koautoren (2009) zeigen, dass naive gleichgewichtete Portfolios Mean-Variance- und risikobasierte Optimierung außer Stichprobe schlagen.
- Die große Zahl möglicher Aktienpaare macht Diversifikation leicht, doch das Gesetz der großen Zahlen hilft nur, wenn die erwartete Out-of-Sample-Rendite eines einzelnen Paars positiv ist; der Autor hat das bei Aktienpaaren nicht gefunden.
- Die kleinen Gewinne der guten Paare wurden vollständig von den großen Verlusten der schlecht gelaufenen Paare überwogen.
- Weil die meisten Futures und Währungen Momentum zeigen, erlauben Momentum-Strategien eine echte Risikostreuung über verschiedene Assetklassen und Länder.
- Momentum-Strategien zu einem Portfolio aus Mean-Reversion-Strategien hinzuzufügen ergibt höhere Sharpe Ratios und kleinere Drawdowns als jeder Strategietyp allein.
- Theoretisch macht die große Zahl der Aktien Diversifikation leicht, wenn Paare aus einem Sektor wegen gemeinsamer ökonomischer Faktoren kointegrieren.
- Ein Portfolio vieler Aktienpaare hilft nur, wenn die erwartete Out-of-Sample-Rendite des einzelnen Paares positiv ist. Der Autor hat das bei Aktienpaaren nicht gefunden: die kleinen Gewinne der guten Paare werden von den großen Verlusten der entgleisten Paare aufgezehrt.
- Das SPY-Bestandteilportfolio ist mit etwa 98 Aktien breit gestreut. Müssen wenige Titel wegen einer Leerverkaufsbeschränkung entfallen, bleibt die Wirkung begrenzt.
- Bei querschnittlicher Mean Reversion ist nicht jede einzelne Aktie profitabel, manche dienen als Hedge. Gewinne entstehen nur über alle Aktien zusammen.
- Buy-on-Gap handelt an einem Tag nur wenige Aktien und hat deshalb keine große Kapazität. Die reine Long-Fassung erschwert zusätzlich das Risikomanagement.
- Eine Variante kauft mehr Aktien, begrenzt aber die Zahl innerhalb desselben Sektors. Eine andere ist long die Aktien und short Aktienindex-Futures.
- Weil die meisten Futures und Währungen Momentum zeigen, lassen sich Risiken wirklich über Assetklassen und Länder streuen.
- Momentum-Strategien zusätzlich zu einem Portfolio aus Mean-Reversion-Strategien erzeugen höhere Sharpe Ratios und kleinere Drawdowns als jeder Typ für sich.
- Die Kelly-Allokation über das Eigenkapital des Gesamtportfolios lässt gute Strategien schlechte kurzfristig subventionieren; Kelly auf jede Strategie einzeln enthebelt die zuletzt schlechten schnell.
- Mathematisch ist die Gesamtallokation optimal, aber nur wenn die erwarteten Renditen und Volatilitäten unverändert bleiben, was nach einem schweren Drawdown zweifelhaft ist.
- Die Erfahrung des Autors ist, dass die einzelne Anwendung praktischer ist, damit jede underperformende Strategie schnell eingeht.
- Bei zufälligen Sprüngen wird der Markt unvollständig, und die üblichen Hedge-Argumente reichen zur Optionsbewertung nicht.
- Ist die Zahl der verfügbaren Titel sehr groß, ist das Risiko plötzlicher Sprünge diversifizierbar; der Markt zahlt dann über den risikofreien Zins hinaus keine Risikoprämie für das Tragen dieses Risikos.
- Unter dieser Diversifizierbarkeit lässt sich eine Optionspreisformel ableiten, die nicht von der Risikoeinstellung abhängt.
- Alternativ kann man zu einem gegebenen Satz von Risikoprämien ein risikoneutrales Maß P* wählen und den Preis darunter berechnen.
- Der Value at Risk erfüllt die Subadditivität nicht: das Risikomaß zweier Portfolios nach dem Zusammenlegen muss nicht kleiner oder gleich der Summe der Risikomaße vor dem Zusammenlegen sein.
- Die Kovarianzstruktur eines Renditevektors ist für die Portfolioauswahl wichtig. Die Hauptkomponentenanalyse erklärt diese Struktur durch wenige Linearkombinationen und senkt damit die Dimension.
- Ein Eigenwert null der Kovarianz- oder Korrelationsmatrix bedeutet eine exakte lineare Beziehung zwischen den Komponenten. Ist der kleinste Eigenwert null, ist die zugehörige Hauptkomponente konstant, und der Zufallsvektor enthält nur k−1 zufällige Größen.
- Für fünf monatliche Aktienrenditen von IBM, Hewlett-Packard, Intel, J.P. Morgan Chase und Bank of America erklären die ersten beiden Hauptkomponenten der Korrelationsmatrix etwa 74 Prozent der Gesamtvariabilität. Die erste ist eine ungefähr gleich gewichtete Marktkomponente, die zweite der Unterschied zwischen Technologie und Finanzwerten.
- Entgegen der klassischen Finanztheorie führen diese Value-Investoren hoch konzentrierte Portfolios; Tracking Error hat für sie wenig oder keine Bedeutung.
- Über die zehn Fonds liegt die durchschnittliche Zahl der Unternehmen bei rund 35 und ohne die internationalen Fonds näher bei 20, während der durchschnittliche US-Inlands-Mutual-Fund rund 160 Aktien hält.
- Im Schnitt liegen fast 40 Prozent der Assets in den Top-Ten-Positionen, in Tabelle 23.2 sind es 38,8 Prozent; über ein weites Fondsuniversum machen die Top Ten nur rund 10 Prozent der Assets aus.
- Nicht zu investieren ist der Default dieser Manager: Sie brauchen einen Grund zum Kauf, nach Graham und Dodd eine Sicherheitsmarge.
- Der durchschnittliche Fondsmanager sorgt sich mehr um Tracking Error und Benchmark-Risiko als um die beste Anlage für die Kunden; sein Default ist Eigentum, und er braucht einen guten Grund, eine Aktie nicht zu halten.
- Keynes schrieb am 6. Februar 1942 an F. C. Scott, Safety-first als kleines Spiel in vielen Firmen, über die man kein Urteil habe, statt eines substanziellen Einsatzes dort, wo die Information ausreiche, sei eine Travestie der Anlagepolitik.
- Loeb schreibt in The Battle for Investment Survival, Diversifikation sei das Eingeständnis, nicht zu wissen, was zu tun ist, und der Versuch, einen Durchschnitt zu treffen.
- Die Konzentration dieser Fonds ist keine bewusste Wahl, sondern folgt aus der Disziplin, weil es schlicht nicht viele gute Value-Gelegenheiten gibt.
- Das Brandes Institute (2004) findet, dass konzentrierte Portfolios für sich weder bessere Renditen noch bessere volatilitätsadjustierte Renditen liefern; die Konzentration der Value-Gruppe ist das Ergebnis eines Prozesses.
- Die Untersuchung der besten Value-Investoren zeigte konzentrierte Portfolios als gemeinsamen Zug, und Keynes stimmt dem zu.
- Keynes: Ein konzentriertes Portfolio ist nicht notwendig eine unausgewogene Position; die perfekte Strategie ist eine ausgewogene Lage, also eine Vielfalt von Risiken trotz großer Einzelpositionen und wenn möglich entgegengesetzter Risiken.
- Montier vermutet, dass Keynes und Graham in der Praxis nicht uneins wären: Graham glaubte an Diversifikation, hätte aber wenig übrig für Positionen in großen Aktien, über die man nichts weiß.
- Portfolios auf absoluten statt sektorrelativen Maßen verringern die Sektordiversifikation und können ziemlich große Sektorwetten erzeugen.
- Sektorbeschränkungen, die erst nachträglich gesetzt werden, mindern das Exposure auf den jeweiligen Faktor und möglicherweise die künftigen Renditen.
- Ein sektorrelativer Ansatz kann von Anfang an ein diversifizierteres Portfolio erlauben, ohne das Exposure auf den Faktor zu mindern.
- Der Kauf eines Sektors mischt teure und billige beziehungsweise momentumstarke und momentumschwache Titel und verdünnt die Prämie; je feiner die Abstufung, desto besser.
- Absolute Bewertung führt zu großen Sektorwetten, die langfristig profitabel sein können, aber anhaltende Underperformance erzeugen, wie bei Value-Managern in der TMT-Blase.
- Ein Portfolio auf sektorrelativen statt marktweiten Maßen soll diversifizierter sein und dadurch vielleicht bessere risikobereinigte Renditen bieten.
- Das sektorrelative Maß mindert die Sektorschiefe, diversifiziert die Branchenexposure aber nicht vollständig: liegt ein Sektor eng beieinander, fehlt er in Long- und Short-Portfolio.
- Gegenüber dem Zwang, alle Sektoren abzubilden, erlaubt diese Methode ein breiteres Faktorexposure und erhofft bessere Renditen.
- Beim unadjustierten globalen Kurs-Buchwert wiegt der Materialsektor im Long-Portfolio 12 Prozent und im Short-Portfolio 5 Prozent, also fast 7 Prozentpunkte Differenz; sektorrelativ sinkt diese Differenz auf fast null.
- Einzelportfolios innerhalb jedes Sektors waren nicht optimal, weil viele Sektoren zu wenig liquide Titel hatten und Tritiles statt Dezile oder Quintile den Faktorabstand und das Alpha verkleinerten.
- Die Betas der Long-Short-Länderportfolios sind im Allgemeinen negativ und deuten auf mögliche Diversifikationsgewinne.
- Eine CAPM-Annahme lautet, Anleger steuerten Risiko durch Diversifikation.
- Portable Alpha, das dieselbe Aktie zugleich long und short hält, ist hochgradig ineffizient, weil die Kosten des Short verschenkt werden.
- Ein Minimum-Varianz-Portfolio und fundamental gewichtete Indizes erzeugen höhere Rendite bei niedrigerem Risiko als der kapitalisierungsgewichtete Index, entgegen der Behauptung, das Marktportfolio sei bereits effizient.
- LTCM hielt sich 1998 über Märkte für gut diversifiziert. Geografische Diversifikation schützte nicht; nötig war Diversifikation über Strategien. Die Vorherrschaft der Convergence-Trades ließ die Firma bei anhaltender Divergenz an allen Trades zugleich bluten.
- Sind die Positionen verschieden, lassen sich Assets kreuzen, und die Preisrückkopplung eines VaR-Kreises bleibt aus. Halten alle dieselben Positionen, fehlt dieser Ausgleich.
- Portable Alpha ist nur sinnvoll, wenn das Alpha zu allen Elementen des bestehenden Portfolios unkorreliert ist. Sonst ist der Anleger long und short derselben Sache.
- Die Wahl des Rohstoffindex verändert Rendite und Diversifikationsnutzen erheblich: der GSCI besteht zu 76 Prozent aus Energie, der CRB nur zu 18 Prozent, der DJ-AIG zu 33 Prozent.
- Erb und Harvey (2005) zeigen für Dezember 1982 bis Mai 2004 eine Überschussrendite des GSCI von 4,5 Prozent pro Jahr; ein gleichgewichteter Buy-and-Hold-Index aus denselben Rohstoffen liefert nur 0,7 Prozent pro Jahr.
- Bei einer medianen Korrelation der Hedgefonds-Strategien von 0,65 ohne Dedicated Shorts liefern Fonds von Hedgefonds keinen Diversifikationsnutzen und sind zusätzlich eine Kostenfalle.
- Über 1991–2005 betragen Rendite und Risiko: DJ-AIG 4,1 und 4,4 Prozent, GSCI 5,7 und 6,3, CRB 3,1 und 2,9. Risikoadjustiert ist der CRB in dieser Stichprobe der beste Index, allein als Funktion des Zeitraums.
- Jedes Portfolio lässt sich zerlegen in eine 100-Prozent-Position im Benchmark plus ein Long-Short-Portfolio mit Nettoanlage null. Das Long-Short-Portfolio sind alle aktiven Wetten. Die Active Share ist der Grad der Nichtüberlappung mit dem Benchmark: 100 Prozent bedeutet keinerlei Überlappung.
- Active Share gleich ein Halb mal die Summe der Beträge der Gewichtsdifferenzen von Fonds und Index über alle Assets.
- Hohe Active Share und niedriger Tracking Error kennzeichnen diversifizierte Stockpicker: viele Wetten, aber ein Portfolio, das groß genug ist, einzelne Sektorpositionen zu streuen. Niedrige Active Share und hoher Tracking Error sind konzentrierte sektorartige Wetten bei relativ passiver Aktienauswahl.
- Rund die Hälfte der Active Share wird gegen andere Publikumsfonds aufgebaut. Weichen durchschnittliche und aggregierte Active Share voneinander ab, handeln die Fonds untereinander. Ein Portfolio aus Fonds kann die gesamte Active Share deshalb senken und stellt die übliche Core-Satellite-Sicht infrage.
- Die wertgewichtete durchschnittliche Active Share fiel über die Stichprobe von 80 Prozent in den 1980ern auf 60 Prozent.
- Active Share ist hoch persistent: Hohe Active Share in diesem Jahr bleibt im nächsten Jahr und darüber hinaus wahrscheinlich hoch. Der ideale Fonds verbindet hohe Active Share mit hoher vergangener Performance.
- Fonds mit sehr hoher Active Share und guter vergangener Performance haben deutlich höheres künftiges Alpha als solche mit hoher Active Share und schlechter vergangener Performance. Diese Lücke ist in den Gruppen mit hoher Active Share viel größer als in denen mit niedriger. Es gibt danach eine Gruppe von Managern mit anhaltendem Stock-Picking-Können.
- Bei Aktien, die auf 3 Prozent real bewertet sind, soll mit dem passiven Investieren auch der Core-Satellite-Ansatz verschwinden.
- Breite Mandate erhöhen die Gelegenheiten, eine Erkenntnis anzuwenden, und gelten als voraussichtlich optimal.
- Dieselbe Strategie in vielen Märkten anzuwenden kann sehr profitabel sein und ist dennoch nicht Diversifikation.
- LTCM beruhte praktisch durchgängig auf Konvergenz, ob bei US-Treasuries oder dänischen Mortgage-Backed Securities, und wiederholte die Strategien immer wieder. Geografische Diversifikation war erreicht, strategische nicht.
- Manager, die 800 US-Aktien nach Buch zu Preis reihen, Billige kaufen und Teure verkaufen und einmal je Quartal neu gewichten, wenden nur eine Erkenntnis an. Die Breite ist nicht 800, weil die Sichten nicht unabhängig sind, aber sie ist größer als vier, die Zahl der Neugewichtungen pro Jahr.
- Core-Satellite-Strukturen und der Schub der Pensionsberater haben das Verschwinden der Balanced Funds beschleunigt, die strategische und taktische Allokation kombinierten. Diese Fonds hätten einen Teil der Rückkopplung der Blasen mildern können.
- Statt endlos vieler Spezialisten mit je einer Gebühr wäre ein Manager mit einer Gebühr und der Freiheit vorzuziehen, überall dort anzulegen, wo die Gelegenheit liegt.
- Die Streuung der Equity-Kurven selbst bei relativ hohem Profit Factor und hoher Trefferquote zeigt, wie sinnvoll Diversifikation im Portfolio ist.
- Sind alle Symbole statistisch unabhängig, sinkt die Abweichung der Equity-Kurve theoretisch um die Wurzel aus zwei bei jeder Verdopplung der Elementzahl: Vier Symbole halbieren die Abweichung, acht halbieren sie erneut, für die nächste Halbierung braucht es 16 gleichzeitig gehandelte Symbole.
- Mohamed El-Erian, früherer Chef von PIMCO, sagte, Diversifikation allein reiche nicht mehr, um Risiko zu dämpfen; es brauche etwas Zusätzliches, um Risiko gut zu steuern.
- Diversifikation galt lange als das einzige Free Lunch im Investieren.
- Weil die Finanzmärkte zunehmend integriert und korreliert sind, schützt eine Diversifikation über mehrere Anlageklassen Anleger nicht mehr vor schweren Marktverlusten.
- Schwere Verluste können Anleger zur Überreaktion bringen und vorübergehende Rückschläge dauerhaft machen, wenn sie Anlagen vorzeitig schließen.
- Breit diversifizieren heißt nicht, Aktien mit verschiedenen Namen und ähnlichen Eigenschaften zu wählen, sondern nach Unternehmensgröße, Investmentstil, Branchenkonzentration und anderen Verzerrungen zu streuen.
- Nach der Krise 2007 bis 2008 mit schwerem Drawdown über viele Anlageklassen nahm der Drang zur Diversifikation zu; ein Sprichwort sagt, Diversifikation funktioniere gut, bis sie es nicht tut, weil Korrelationen im Stress scharf steigen, gerade wenn sie am nötigsten ist.
- Von 1900 bis 2012 betrug die jährliche Risikoprämie von US-Aktien über Treasury Bills im Schnitt 6,5 Prozent, für 18 Nicht-US-Märkte 4,5 Prozent; die langfristigen US-Renditen waren deutlich besser.
- Die durchschnittliche 12-Monats-Korrelation zwischen S&P 500 und MSCI EAFE betrug 1971 bis 1999 0,42 und seither 0,83; beim Median der 50 größten US-Firmen entfallen 57 Prozent des Geschäfts auf das Ausland, der Diversifikationswert von US- und Auslandsaktien hat abgenommen.
- Wegen wechselnder Gunst können Nicht-US-Aktien einem Portfolio auf Basis von Relative Strength trotzdem Wert hinzufügen; deshalb sind sie im Dual-Momentum-Portfolio enthalten.
- Schwellenländer haben weniger als 30 Jahre Kurshistorie, sind teils dünn und illiquide, teurer zu handeln und zu verwalten, und ihre Rechnungslegung entspricht nicht immer den Standards entwickelter Länder.
- Korrelationen steigen in Phasen von Marktstress scharf an, also gerade dann, wenn Diversifikation am meisten gebraucht wird.
- Die durchschnittliche 12-Monats-Korrelation zwischen S&P 500 und MSCI EAFE betrug von 1971 bis 1999 0,42 und seither 0,83, sodass der Diversifikationswert von US- und Auslandsaktien abgenommen hat.
- Von 1900 bis 2012 lag die jährliche Risikoprämie von US-Aktien über Treasury Bills im Schnitt bei 6,5 Prozent und bei 18 Nicht-US-Märkten bei 4,5 Prozent.
- Die Fünfjahres-rollierende Monatskorrelation zwischen Schwellen- und entwickelten Märkten lag in den 1990er Jahren unter 0,30 und in den letzten drei Jahren stetig über 0,90.
- Aus Diversifikationssicht haben Schwellenländer damit viel von ihrer Anziehung verloren und fügen vor allem zusätzliche Volatilität und Unsicherheit hinzu.
- Körbe aus Schwellenländeraktien erzeugen Ansteckungsrisiko und lassen die Märkte als Ganzes handeln.
- Eine Long-only-Position in Rohstoff-Futures hat allgemein keine erwartete Überschussrendite über den risikofreien Satz, anders als Aktien und Anleihen, die Kapital aufnehmen und Zahlungsströme liefern.
- Nach Erb und Harvey (2006) waren die durchschnittlichen Überschussrenditen einzelner Rohstoff-Futures von null nicht zu unterscheiden, weil der Markt abseits der Transaktionskosten ein Nullsummenspiel ist.
- Die Rollrendite lag von 1969 bis 1992 im Schnitt bei 11 Prozent pro Jahr und seit 2001 im Schnitt bei minus 6,6 Prozent.
- Nach Tang und Xiong (2012) lag die durchschnittliche Einjahres-Rollkorrelation indexierter Rohstoffe in den 1990ern und 2000ern stabil unter 0,10 und stieg bis 2009 auf 0,50.
- Vor 2008 lag die Korrelation zwischen GSCI und S&P 500 meist in einem Band von minus 0,20 bis 0,10 und liegt seither über 0,50.
- Im Börsenkrach 1929 und in der Finanzkrise 2008 sprang die Korrelation von Aktien und Rohstoffen auf über 80 Prozent, die Rohstoffdiversifikation fehlte also, als sie am nötigsten war.
- Lombardi und Ravazzolo (2013) von der Bank für Internationalen Zahlungsausgleich halten die verbreitete Ansicht, Rohstoffe gehörten als Hedge ins Portfolio, nicht mehr für gültig.
- Daskalaki und Skiadopoulos (2011) finden, dass Rohstoffinstrumente in einem traditionellen Aktien-Anleihe-Portfolio für einen nutzenmaximierenden Anleger nicht mehr vorteilhaft sind.
- Von Januar 1975 bis Dezember 2011 rentierte der GSCI mit durchschnittlich 6,1 Prozent bei 19,3 Prozent Standardabweichung, fünfjährige Treasury Bonds mit 7,7 Prozent bei 4,3 Prozent.
- Die Korrelation von Hedgefonds zum S&P 500, Monatsrenditen über ein rollierendes Vierjahresfenster, stieg nach der Deutschen Bank von unter 0,50 Mitte der 1990er auf über 0,80.
- Vierzehn der 18 Hedgefonds-Strategien erlitten 2008 gleichzeitig ihren bisher schlimmsten Drawdown, obwohl sie scheinbar verschiedene Strategien in verschiedenen Märkten verfolgten.
- Alternative Anlagen machen 10 Prozent der Pensionsfondsvermögen aus und erhalten 40 Prozent der insgesamt gezahlten Gebühren, sodass Diversifikation ohne Auswahl zur Deworsification wird.
- Goetzmann und Kumar (2008) finden bei 60.000 US-Privatanlegern von 1991 bis 1996 unterdiversifizierte, hochvolatile Portfolios aus hoch korrelierten Aktien.
- Im kapitalisierungsgewichteten Nicht-US-Aktienindex machen Schwellenländer nur 14 Prozent aus und ließen sich aus dem Dual-Momentum-Portfolio streichen, ohne die Ergebnisse wesentlich zu verdünnen.
- Absolutes Momentum kann alle Assets behalten, solange ihre Trends positiv sind, und diversifiziert damit stärker als relatives Momentum, das Assets ausscheidet.
- Die größere Diversifikation des absoluten Momentums kann die kurzfristige Volatilität eines Portfolios senken.
- Frühe Nutzer passiver Anlagen wählten Anfang der 1970er Jahre gleichgewichtete Portfolios und gaben das wieder auf, wegen höherem Umschlag, höherer Volatilität und großer Beträge in illiquiden Aktien.
- Häufiges Rebalancing gleichgewichteter Portfolios verkauft jüngste Gewinner und kauft jüngste Verlierer und läuft damit dem Momentum-Effekt entgegen.
- Der S&P 500 Low Volatility Index kann extrem sektorkonzentriert sein: derzeit liegen 62 Prozent in drei Sektoren und 76 Prozent in vier, und zeitweise lagen über zwei Drittel in nur zwei Sektoren.
- Anleger halten typischerweise eine dauerhafte Allokation in diversifizierende Assets wie Anleihen, weil sie Aktien zu Beginn von Bärenmärkten nicht verlassen können.
- Die stärkere Integration der Weltmärkte und höhere Intermarket-Korrelationen sind Gründe, warum dauerhafte Asset-Allokationen weniger Sinn ergeben können als früher.
- Liegen die Renditen eine Standardabweichung über dem Schnitt, typisch für Bullenmärkte, ist die monatliche Korrelation von US- und Nicht-US-Aktien minus 0,17; eine Standardabweichung darunter, typisch für Bärenmärkte, steigt sie auf 0,76.
- Zusammenlaufende Korrelationen unter Stress können die Risikosenkung dauerhafter Diversifikation ausbleiben lassen.
- Dual Momentum führt von naiver Diversifikation zu einer dynamisch angepassten Allokation, die sich wechselnden Regimes besser anpasst und weniger den zusammenlaufenden Korrelationen ausgesetzt ist.
- Die Korrelation der Monatsrenditen von relativem und absolutem Momentum beträgt 0,69 und stützt ihren gemeinsamen Diversifikationsnutzen.
- GEM kann wegen der gegenläufigen Performance in den Bärenmärkten 1974, 2001 und 2008 ein stabilisierendes und diversifizierendes Asset für Aktienanleger sein, die es nicht als Kernposition nutzen.
- Breite Aktienindizes sind weniger verrauscht als Einzelaktien, und ihre Transaktionskosten sind viel niedriger.
- Von 1974 bis Oktober 2013 gab es im Schnitt nur 1,35 Wechsel pro Jahr zwischen S&P 500, ACWI ex-US und Aggregate Bonds, sodass die Transaktionskosten des Indexwechsels vernachlässigbar gewesen wären.
- Die Risikosenkung durch absolutes Momentum befreit dazu, Märkte mit der höchsten Risikoprämie wie US-Aktien zu verfolgen, statt auf Diversifikation zu setzen, die Volatilität und Drawdown womöglich nicht wie versprochen senkt.
- Zu viel Diversifikation, alles einschließlich der Küchenspüle, kann zu mittelmäßigen Renditen führen, weil eine anständige Risikoprämie fehlt. Buffett: Diversifikation mag Vermögen bewahren, Konzentration baut Vermögen.
- Relatives Strength-Momentum schließt Assets aus oder verringert ihren Einfluss. Das kann den Nutzen der Multi-Asset-Diversifikation mindern und Opportunitätsverluste erzeugen, wenn zurückgebliebene Assets plötzlich outperformen.
- Das alte Paradigma verlässt sich auf Festverzinsliche, um Volatilität und Drawdown zu senken. Das half im Anleihe-Bullenmarkt der letzten 30 Jahre, muss jetzt aber nicht mehr klug sein.
- Risk Parity ersetzt die gesenkte Aktienvolatilität durch andere Risiken, treibt diesen Ansatz ins Extrem und kann im heutigen Niedrigzinsumfeld schlecht getimt sein.
- Ein typisches 60/40-Aktien-Anleihe-Portfolio hat über 7 der 11 Jahrzehnte seit 1900 mit der Inflation kaum Schritt gehalten und über rollierende Zehnjahresperioden der letzten 114 Jahre fast ein Viertel der Zeit negative Realrenditen gehabt, mit Drawdowns von minus 66 und minus 55 Prozent.
- Das traditionelle 60/40 bietet wenig risikosenkende Diversifikation, auch wenn es nach investierten Dollar ausgeglichen aussieht. Die Variation des Aktienmarktes erklärt den größten Teil der Variation seiner Performance, bei einer monatlichen Korrelation von 0,92 zum S&P 500.
- Absolutes Momentum erhöht die durchschnittliche Korrelation von acht Assets nicht: 0,22 ohne und 0,21 mit Overlay. Das spricht für die Anwendung auf Multi-Asset-Portfolios.
- Der übliche Umgang mit der Aktienlastigkeit des 60/40 ist breitere Diversifikation oder eine größere Festzinsquote. Stiftungsfonds gehen oft in Private Equity, Hedgefonds und andere riskantere Alternativen. Manche Risk-Parity-Programme diversifizieren ebenfalls breit.
- Als die Welt weniger vernetzt und die Korrelationen niedriger waren, konnte Diversifikation allein das Abwärtsrisiko besser senken. Das Market Timing des absoluten Momentums kann deshalb heute wertvoller sein.
- Das einfachere Parity-Portfolio nimmt MSCI US, lange Treasuries, REITs, Credit Bonds und Gold, mit gleichem Gewicht je Assetklasse. Credit Bonds erhöhen die Festzinsquote und liefern eine Kreditrisikoprämie bei weniger Durationsrisiko als lange Treasuries.
- REITs geben reale Assets plus etwas Aktienrisiko. Gold gibt eine reale Exposure, die sich von Immobilien unterscheidet. Gold hat die höchste Volatilität und stellt nur 20 Prozent. Anleihen stellen 40 Prozent, weil sie zweimal vertreten sind. Die Aktienexposure liegt dazwischen.
- Durch diesen Aufbau wird das Risiko zwischen Festzins, Aktien und realen Assets nichtparametrisch ausbalanciert, ohne zusätzliches Schätzrisiko. Absolutes Momentum senkt und egalisiert die Risikoexposition über alle Klassen zusätzlich.
- In einem so ausbalancierten Portfolio können Anleihen bei niedrigem Wachstum und niedriger Inflation tragen, Aktien und REITs bei hoher Inflation und hohem Wachstum.
- DeMiguel, Garlappi und Uppal (2009) testen 14 Out-of-Sample-Allokationsmodelle auf sieben Datensätzen; keines hat eine höhere Sharpe Ratio oder ein höheres Certainty Equivalent als die Gleichgewichtung.
- Absolute Momentum kann den Bedarf an aggressiver Diversifikation mit marginalen Assets geringerer erwarteter Rendite senken.
- Auf ein reines Aktienportfolio angewendet kann Absolute Momentum den Bedarf an Festzins als Diversifikator verringern oder beseitigen.
- Der Risk-Parity-Ansatz im Anhang kommt mit einer dauerhaften Festzinsquote von 40 Prozent aus, ermöglicht durch Absolute Momentum.
- Solange das angestrebte Diversifikationsniveau gehalten wird, soll eine Aktie im Portfolio mit geringerem Aufwärtspotenzial zum Erwartungswert verkauft und der Erlös in eine Aktie mit höherem Aufwärtspotenzial zum Erwartungswert gelegt werden. Unter sonst gleichen Bedingungen steigt damit die erwartete Rendite des Portfolios.
- Dafür muss nicht angenommen werden, die verkaufte Aktie habe ihren Erwartungswert bereits erreicht.
- Ein Portfolio, das den Aktienmarkt breit abbildet, kann im Wesentlichen das gesamte unsystematische, also unternehmensspezifische Risiko wegdiversifizieren.
- Der Markt bepreist Wertpapiere so, dass Anleger nur für das nicht diversifizierbare Marktrisiko entschädigt werden, das systematische Risiko der Bewegungen des Gesamtmarkts. Beta misst dieses systematische Risiko.
- Die Darstellung setzt voraus, dass Anleger bereits eine Anlagepolitik gewählt haben, die ihre Risikotoleranz abbildet und damit die Aktienquote und den Grad der Diversifikation im Aktienteil bestimmt.
- Von den Erwartungswerten einer Reihe von Anlagen zu einem Portfolio zu kommen ist komplexer, als nur die Titel mit den höchsten Erwartungswerten zu wählen. Die Inputs der Erwartungswertrechnung sind aber für die Portfoliokonstruktion nützlich.
- Der passive Anleger senkt Risiko durch Diversifikation. Der Markt entlohnt Risiko nicht, das sich durch Diversifikation beseitigen lässt. Einmal diversifiziert, glaubt er, preisgeschützt zu sein, weil höheres Risiko effizient auf höhere erwartete Renditen bepreist sei.
- Das Marktportfolio liefert die ultimative Diversifikation. Der Indexanleger, der das Marktportfolio oder ein dem Markt nahes Portfolio wie den S&P 500 kauft, muss nicht einmal das Beta kennen. Die Transaktionskosten sind niedrig. Die Gefahr bleibt, zu viel zu zahlen.
- Kapitel 19 behandelt Diversifikation und Risiko im Rahmen der Aktienrisikoanalyse für aktives Investieren.
- Der Markt bepreist eine Anlage nicht so, dass der Anleger für Risiko entschädigt wird, das sich in einem Portfolio wegdiversifizieren lässt. Diesen Gedanken teilen die Asset-Pricing-Modelle.
- Im CAPM lässt sich ein beträchtlicher Teil des Risikos wegdiversifizieren, indem man das Marktportfolio aller Anlagegüter hält, darunter Aktien, Anleihen, Immobilien und Humankapital. Die normale Rendite hängt dann nur an der Marktrisikoprämie und an der Sensitivität der Anlage gegenüber dem Marktrisiko.
- Im CAPM ist der Markt der einzige Risikofaktor, weil Risiko aus anderen Faktoren als wegdiversifizierbar gilt. Multifaktor-Analysten halten zusätzliche Risiken neben dem Marktrisiko für nicht aufhebbar.
- Ein Risikofaktor wirkt auf die Renditen aller Anlagen gemeinsam. Genau dadurch entsteht Risiko, das sich nicht wegdiversifizieren lässt.
- Die Arbitrage-Pricing-Theorie beschreibt die Renditen als sensitiv gegenüber mehreren gesamtwirtschaftlichen Einflüssen, die sich nicht wegdiversifizieren lassen, und lässt offen, welche das sind und wie viele es sind.
- Chen, Roll und Ross (1986) nennen als gemeinsame, nicht wegdiversifizierbare Faktoren Schocks der Industrieaktivität, die Inflationsrate, den Spread zwischen kurzen und langen Zinsen und den Spread zwischen Unternehmensanleihen niedrigen und hohen Risikos. Fama und French (1992) nennen Firmengröße und das Buch-zu-Markt-Verhältnis als Merkmale des Faktor-Exposure. Penman wertet beides als Vermutung.
- Ein Grundsatz der modernen Finanzierungstheorie: der Anleger senkt Risiko, indem er Titel in einem Portfolio mit anderen Titeln hält. Positive und negative Renditen gleichen sich aus.
- Sind die Renditen nicht vollkommen korreliert, liegt die Standardabweichung der Portfoliorendite unter dem Durchschnitt der Standardabweichungen der einzelnen Titel.
- Die Standardabweichung der Portfoliorendite sinkt, wenn weitere Titel hinzukommen. Der zusätzliche Rückgang wird kleiner, je größer das Portfolio schon ist. Irgendwann bringt ein weiterer Titel kaum noch etwas.
- Wer alle verfügbaren Anlagen hält, hält das Marktportfolio. Die verbleibende Variation ist nicht diversifizierbares oder systematisches Risiko, das alle Anlagen gemeinsam trifft. Wegdiversifizierbares Risiko heißt unsystematisches Risiko.
- Der S&P 500 gilt typischerweise als Näherung des Marktportfolios. Seine historische Standardabweichung liegt bei etwa 20 Prozent im Jahr um ein Mittel von 12,5 Prozent.
- Lässt sich diversifizieren, ohne hohe Transaktionskosten zu verursachen, entlohnt der Markt das diversifizierbare Risiko nicht. Entlohnt wird nur das Risiko, das in einem gut diversifizierten Portfolio zu tragen bleibt.
- Diversifikation beseitigt die Chance großer positiver und negativer Renditen nicht, und diese Chance ist größer, als die Normalverteilung vorhersagt.
- Der S&P 500 fiel 1930 um 25 Prozent, 1931 um 43 Prozent, 1937 um 35 Prozent und 1974 um 26 Prozent. Am Black Monday im Oktober 1987 fiel er an einem Tag um 29 Prozent. 2008 verlor er auf das Jahr 37,0 Prozent. Gegenseite: 1933 plus 54 Prozent, 1935 plus 48, 1954 plus 53, 1958 plus 43, 1995 plus 38 und 1997 plus 34 Prozent.
- Risk Parity geht auf die 1950er Jahre und Harry Markowitz’ Efficient Frontier zurück: Portfoliodiversifikation kann das Risiko senken und die Sharpe Ratio erhöhen.
- Eine Risk-Parity-Strategie hat über die Zeit bessere Renditen gegenüber einer Assetklasse gezeigt als Standardallokationen.
- Im klassischen Ansatz liegen etwa 60 Prozent in Aktien und damit grob 90 Prozent des Risikos; die Gewichtsstreuung eines 60/40 ist damit keine Risikostreuung, weil fast das ganze Risiko in Aktien steckt.
- Der Benchmark ist 60 Prozent S&P 500 und 40 Prozent Barclays U.S. Aggregate Bond Index.
- Das optimale Risk-Parity-Portfolio besteht aus unkorrelierten Assets mit niedrigem Aktienrisiko und einer Streuung, die in den meisten Umfeldern funktioniert.
- Von 1958 bis 2011 korrelieren Aktien mit Rohstoffen zu 0,13, Aktien mit Treasuries zu 0,16 und Rohstoffe mit Treasuries zu minus 0,11, nach Partridge und Croce.
- Erb und Harvey zeigen von Dezember 1982 bis Mai 2004 eine Sharpe Ratio von 0,55 für Long der vier besten und Short der vier schlechtesten Rohstoffe des letzten Jahres; Diversifikation der Trendfolge erhöhte die Sharpe.
- Bridgewater und AQR waren Pioniere moderner Risk-Parity-Strategien und haben über Aktien und Festzins hinaus in Inflation und Risikoprämien gestreut.
- Inflationsschutz kann Rohstoffe, Mortgage-backed Securities oder REITs sein, konkret auch TIPS und energiebezogene Rohstoffe.
- Weitere Beimischungen sind Risikoprämien wie Foreign-Exchange-Carry und der Verkauf der Volatilitätsprämie.
- Backtests zeigen, dass die Ausweitung über Aktien und Festzins hinaus, mit dynamischer Positionsverschiebung und fester Volatilität, Sharpe Ratios maximieren und Drawdowns minimieren kann.
- Aktienkörbe kaufen eine Gruppe von Titeln und sichern das Risiko eines Einzeltitels ab, indem sie diversifizieren und das idiosynkratische Risiko mildern.
- Für einen Makrohändler ist ein einzelner Titel gefährlich, weil seine Expertise nicht in Einzeltiteln liegt. Ein Korb im Sektor begrenzt dieses Risiko.
- Weil die Kurse der Titel verschieden sind, gewichtet man nach Nominalbetrag und rechnet daraus die nötige Stückzahl zurück.
- Ende Juni und Anfang Juli 2012 bewegte sich Mais wegen Dürreängsten während der Befruchtung um mehr als 20 Prozent. Düngeraktien korrelieren stark, aber nicht exakt, mit dem Maispreis. Wer den Anstieg verpasst hatte und den US-Agrarsektor bullisch sah, konnte über einen Korb von Düngerfirmen diversifizieren und das zweite Bein mitnehmen.
- Ein Index ist über viele Titel und Branchen diversifiziert. Wer die nächste starke Bewegung sucht, holt die größte Belohnung typischerweise aus den Einzeltiteln des Landes und Sektors und begrenzt das Exposure auf wenige Titel, die die Sicht am besten abbilden.
- ETFs geben Exposure, ohne den Korb einzeln zu kaufen, was die Transaktionskosten erhöhen kann. Sie sind börsennotiert, handeln wie Aktien und bilden unter anderem Aktien, Indizes, Rohstoffe, Devisen, Festverzinsliche, gehebelte Fonds und Volatilität ab. Sie verlangen Gebühren, der Prospekt nennt sie.
- Entstehung und Rücknahme am Beispiel GLD: Kauft ein Anleger eine Million Anteile zu 150 Dollar und kostet eine Unze Gold 1.500 Dollar, kauft State Street 100.000 Unzen, weil 150 Millionen Dollar Nominal geteilt durch 1.500 gleich 100.000. Das ist die Entstehung. Verkauft derselbe Anleger alle Anteile, verkauft State Street die 100.000 Unzen zurück, die Rücknahme.
- Der Anleger hält den ETF und hat einen Anspruch auf die entsprechende Goldmenge. Ist er groß genug, erlauben manche ETFs die Herausgabe des physischen Assets. Jeder ETF ist anders, maßgeblich ist der Prospekt.
- Bovespa und der Brasilien-ETF EWZ sind klar sehr hoch korreliert. Der Bovespa enthält weniger Petrobras, EWZ hatte bis zu 15 Prozent Petrobras. Liegt das Energiegewicht des Landesindex unter dem des ETF, trägt der ETF mehr Risiko.
- Festzins-ETFs sind ein schneller Weg in diversifizierte Festzinsportfolios. Sie bilden einen Anleiheindex oder eine Kategorie nach, die gewöhnlich aus großen, diversifizierten und liquiden Anleihen besteht. Das Ziel ist, den ETF liquider, aktiver und transparenter zu machen und professionellen wie privaten Anlegern Märkte zu öffnen, zu denen sie sonst keinen Zugang hätten.
- Genannte Festzins-ETFs sind SHY für Treasuries von 1 bis 3 Jahren, IEF für 7 bis 10 Jahre, TLT für 20 Jahre und länger, TBT als UltraShort auf Treasuries von 20 Jahren und länger, AGG für das gesamte US-Aggregat, LQD für Investment-Grade-Unternehmensanleihen in Dollar, TIP für TIPS, MBB für MBS, MUB für steuerfreie nationale Kommunalanleihen, PCY für Schwellenländer-Staatsschuld, HYG und JNK für High Yield und BKLN für Senior Loans.
- Der CRB-Index soll einen breiten Rohstoffkorb abbilden. Er umfasst 22 Commodities und reicht bis in die 1950er Jahre zurück.
- Der Agrar-ETF DBA enthält unter anderem Mais, Sojabohnen, Zucker, Rinder, Kaffee und Kakao. Der Rohstofffonds DBC umfasst Energie, Edelmetalle, Landwirtschaft und Industriemetalle; mehr als 50 Prozent des Index sind energielastig.
- Vor der Finanzkrise 2008 hatten Commodities eine negative Korrelation und relativ gesehen eine attraktive Sharpe Ratio. Im Vergleich 1970 bis 2006 lag die Korrelation des S&P GSCI zu Aktien bei minus 0,04, zu Anleihen bei minus 0,04 und zu Cash bei minus 0,02.
- Ohne die Annahme, dass Noise-Trader-Risiko marktweite ist oder das Arbitragekapital knapp, können Arbitrageure zu stark diversifizieren und handeln aggressiver.
- Sind die Missverständnisse über einzelne Assets unkorreliert und ist jedes Asset klein relativ zum Markt, beseitigt eine große Zahl kleiner Arbitrageure die Fehlbewertung aus demselben Grund, aus dem idiosynkratisches Risiko im Capital Asset Pricing Model nicht bepreist wird; diese Ross-Arbitrage (Ross 1976) funktioniert nicht, wenn das Sentiment korreliert ist oder die Märkte segmentiert sind.
- Ist das Noise-Trader-Risiko je Asset rein idiosynkratisch, wird es im Gleichgewicht nicht bepreist; damit es bepreist wird, muss es systematisch sein, und die betroffenen Papiere haben dann korrelierte Renditen, selbst wenn sie fundamental unkorreliert sind und nur die Noise-Trader-Nachfrage gemeinsam wirkt.
- Beeinflusst das Risiko aus der Unvorhersagbarkeit künftiger Anlegerstimmung viele Titel zugleich, wird es wie das Noise-Trader-Risiko im Gleichgewicht bepreist und lässt sich nicht wegdiversifizieren.
- Unterliegen neben Closed-End-Fonds genug weitere Aktien derselben Stimmung individueller Anleger, ist dieses Stimmungsrisiko nicht diversifizierbar und wird bepreist; in den USA sind kleinere Aktien der genannte Fall.
- Ist eine Panik auf einen Markt beschränkt, der nur einen kleinen Teil des Gesamtvermögens ausmacht, schützt Diversifikation vor Liquidationen: die Arbitrageure verkaufen ihre liquidesten Titel, um die Barforderungen der Gläubiger zu erfüllen, und das Gleichgewicht kann sich wiederherstellen.
- Dieser Verkauf drückt die Preise aller Titel, die zur Beschaffung der Mittel liquidiert werden. Liquidationen in einem Markt können so zu Liquidationen in anderen Märkten werden, besonders wenn die Schocks groß genug sind, erhebliche freiwillige und unfreiwillige Verkäufe auszulösen.
- Im Extrem fallen alle Titel gemeinsam, und Diversifikation löst das Problem nicht, vor allem wenn die Arbitrageure hoch gehebelt sind. Das Modell lässt finanzielle Ansteckung zu, ohne dass ein fundamentaler Grund die Märkte verbinden müsste.
- Spezialisiertes Wissen begrenzt, wie weit Arbitrageure diversifizieren können. Die Korrelationen zwischen den Assetklassen, die sie interessieren, können in Krisen scharf steigen und die Diversifikation als Schutz gegen erzwungene Liquidation unzureichend machen.
- Liquidationen in einem Markt können in Liquidationen in anderen Märkten übergehen, besonders wenn die Schocks groß genug sind, um neben unfreiwilligen auch erhebliche freiwillige Liquidationen auszulösen.
- Im Extrem fallen alle Papiere gemeinsam, und Diversifikation löst das Problem nicht, vor allem wenn die Arbitrageure hoch gehebelt sind.
- Das Modell lässt finanzielle Ansteckung zu, ohne dass ein fundamentaler Grund besteht, warum verschiedene Märkte sich gemeinsam bewegen müssten.

## Funktionsweise

- Hierarchical Risk Parity arbeitet in drei Stufen: Baum-Clustering, Quasi-Diagonalisierung und rekursive Bisektion.
- Hierarchical Risk Parity konvergiert günstigstenfalls in deterministischer logarithmischer Zeit und schlechtestenfalls in deterministischer linearer Zeit.
- RiskMetrics bildet den VaR zweier Positionen als Wurzel aus VaR1 zum Quadrat plus VaR2 zum Quadrat plus 2 mal ρ12 mal VaR1 mal VaR2, wobei ρ12 der Kreuzkorrelationskoeffizient der beiden Renditen ist.
- Für m Instrumente ist der Gesamt-VaR die Wurzel aus der Summe der quadrierten Einzel-VaR plus der Summe 2 mal ρij mal VaRi mal VaRj über alle Paare i < j.

## Voraussetzungen

- Die Formel für den gemeinsamen VaR setzt voraus, dass die Logrenditen der beteiligten Anlagen gemeinsam multivariat normalverteilt sind mit Mittelwert null und Kovarianzmatrix Σ t+1.

## Anwendung im Trading

- Eine praktische Anwendung ist die Allokation über mehrere Machine-Learning-Strategien.
- Seit Bridgewater in den 1990er-Jahren Risk Parity einführte, folgen große Asset Manager dem Ansatz mit zusammen über 500 Milliarden Dollar.
- Wegen ihres hohen Hebels sollten diese Fonds von einer stabileren Risk-Parity-Allokation profitieren, mit besserer risikoadjustierter Rendite und geringeren Rebalancing-Kosten.
- Niedrige Kosten sind der leichteste Weg zu risikoadjustierter Überschussrendite, Alpha; ein einmaliger Kauf mit dauerhaftem Halten sparte hohe damalige Kommissionen, emotionale Käufe und Verkäufe und mindestens 1 Prozent Managementgebühr pro Jahr gegenüber Fonds oder verwalteten Programmen.

## Regeln und Kriterien

- Die Gruppengrenzen von Cremers und Petajisto: konzentrierte Stockpicker Active Share über 80 Prozent und Tracking Error über 8 Prozent; diversifizierte Stockpicker Active Share über 80 Prozent und Tracking Error unter 8 Prozent; Sektorwetten Active Share unter 80 Prozent und Tracking Error über 6 Prozent; Closet Indexer Active Share unter 60 Prozent und Tracking Error unter 6 Prozent. Indexfonds haben effektiv Active Share null und sehr niedrigen Tracking Error.
- Um unternehmensspezifische Aktienrisiken wesentlich zu senken, soll man Portfolios aus mindestens 25 bis 30 verschiedenen Aktien bauen; diversifizierbares Risiko so zu beseitigen ist so nah an einem Free Lunch, wie Investieren kommt.
- Warren Buffett: Diversifikation ist Schutz gegen Unwissen; breite Diversifikation braucht man nur, wenn Anleger nicht verstehen, was sie tun.

## Risiken und Grenzen

- Korrelationsmatrizen behandeln jede Anlage als Ersatz für jede andere und lassen Gewichte deshalb frei in unbeabsichtigte Richtungen laufen.
- Im Zahlenbeispiel konzentriert CLA 92,66 Prozent auf die fünf größten Positionen, Hierarchical Risk Parity nur 62,57 Prozent.
- Die Standardabweichungen liegen dabei nahe beieinander, 0,4640 gegen 0,4486, CLA streicht aber einen großen Teil des Universums für eine kleine Risikoreduktion.
- Das CLA-Portfolio ist trügerisch diversifiziert, weil Stress in den fünf größten Positionen stärker durchschlägt als bei Hierarchical Risk Parity.
- Das Inverse-Varianz-Portfolio verteilt die Gewichte gleichmäßig, ignoriert die Korrelationsstruktur und ist dadurch anfällig für systemische Schocks.
- Das Alpha eines Russell-1000-Managers auf das Beta des S&P 500 zu setzen, kann wegen der Überlappung zweier Large-Cap-Inlandindizes zugleich long und short dieselbe Aktie ergeben. Die Short-Kosten sind dann vollständig verschwendet.
- Auch ein unkorreliert wirkendes japanisches Aktien-Alpha auf einem S&P-500-Beta erzeugt dasselbe Problem, sobald das Portfolio bereits japanisches Beta hält.
- Bei einem großen diversifizierten Portfolio ist das Risiko proportional zur Wurzel der Korrelation. Steigt die maßgebliche Korrelation von der mittleren Aufwärts-Halbekorrelation 0,21 auf die Abwärtskorrelation 0,38, ist der VaR mit dem Faktor 1,35 zu multiplizieren; der Diversifikationsnutzen schrumpft im Abschwung.
- Durch Hinzufügen von Symbolen erreicht man schnell abnehmende Grenzerträge.
- Eine große Menge von Symbolen mit statistisch unabhängigen Trades zu finden, ist unwahrscheinlich.
- Anleger halten typischerweise Anleihen zur Diversifikation von Aktien und zur Senkung der Volatilität; Aktien und Anleihen waren seit 1973 aber fast 70 Prozent der Zeit positiv korreliert.
- Verzögerte Liquidationen, Diversifikation und Arbitrageure, deren Mittel nicht auf vergangene Performance reagieren, mildern die Instabilität performanceabhängiger Arbitrage, beseitigen sie aber voraussichtlich nicht vollständig, besonders nicht in einer Krise.

## Beispiele

- Eine angegebene Mischung ist etwa 70 Prozent long und 30 Prozent short und wird auf dieses Verhältnis zurückgeführt, sobald die Shorts 25 oder 35 Prozent erreichen.
- Aktien lassen sich nach Liquidität, Größe, Branche und Region gruppieren, und innerhalb einer Gruppe konkurrieren sie um die Allokation.
- Die Outperformance von Hierarchical Risk Parity außer Stichprobe wird bei größerem Universum, mehr Schocks, stärkerer Korrelation oder Rebalancing-Kosten noch deutlicher.
- Das mit SPY gehandelte Aktienportfolio umfasst etwa 98 Titel; müssen wenige wegen der Short-Sale-Beschränkung entfernt werden, bleibt die Wirkung begrenzt.
- Eine Variante des Buy-on-Gap kauft mehr Aktien, begrenzt aber die Zahl der Titel innerhalb desselben Sektors.
- Der Fortune-Korb von zehn Aktien für das Jahrzehnt 2000, von dem nur eine ein KGV unter dem 50-Fachen hatte, lag zum Zeitpunkt des Textes noch rund 40 Prozent unter dem vorgeschlagenen Kauf und ist für Montier ein Beispiel dauerhaften Kapitalverlusts, nicht ein Beleg für Konzentration als Selbstzweck.
- Startet der Manager mit 100 Millionen Dollar im S&P 500, verkauft die Hälfte und legt die 50 Millionen Dollar in die Aktien, die er mag, entsteht eine Active Share von 50 Prozent. Hält er nur 50 von 500 Aktien, liegt die Active Share bei 90 Prozent, also 10 Prozent Überlappung mit dem Index.
- Der Fidelity Magellan wanderte von hoher Active Share zu einem Closet-Index-Fonds. Die Managerfolge Lynch, Smith, Vinik und Stansky zeigt, dass der Manager die Active Share trägt.
- Benchmark ist der Index mit der niedrigsten Active Share, also der höchsten Überlappung, unter S&P 500, Barra-Value- und Growth-Indizes, Russell 2000 und Wiltshire 5000. Die Datenbasis sind inländische reine US-Aktienfonds seit 1980.
- Die meisten Anlegerportfolios der damaligen Zeit hatten einen Bias zu einem Stil wie defensiv, Growth oder Large Cap; die beliebten Nifty-Fifty-Glamour-Aktien waren Avon, Coke, Disney, IBM, Kodak, McDonald’s, Merck, Polaroid und Xerox.
- Ein zufällig konstruiertes Portfolio ohne Stil-Bias war wie der Markt selbst über Small Cap, Large Cap, Value, Growth und nahezu jeden anderen Faktor verteilt und ausgewogener als der S&P 500 mit seinem Large-Cap- und Growth-Tilt.
- Der babylonische Talmud sagte vor 1.500 Jahren, ein Mann solle sein Geld zu einem Drittel in Land, einem Drittel in Ware und einem Drittel griffbereit halten; Prediger 11,2 rät, den Anteil auf sieben oder sogar acht zu teilen.
- Laut Investment Company Institute gab es 1965 nur 170 Fonds mit 35 Milliarden Dollar Vermögen und 2012 bereits 7.596 Fonds mit über 13 Billionen Dollar.
- Internationale Fonds gibt es für US-Anleger seit den 1960ern; institutionelle internationale Diversifikation setzte in den 1970ern ein.
- Royal Dutch läuft mit dem niederländischen Markt mit und Shell mit dem britischen, sodass sich das Paarrisiko nicht als rein firmenspezifisch wegdiversifizieren lässt (Froot und Dabora 1998).

## Unterschiedliche Quellenpositionen

- Kolanovic und Koautoren (2017) finden Hierarchical-Risk-Parity-Portfolios wirklich diversifiziert, mit mehr unkorrelierten Exposures und weniger extremen Gewichten und Risikoallokationen.
- Raffinot (2017) findet Portfolios aus hierarchischem Clustering robust, wirklich diversifiziert und risikoadjustiert statistisch besser als gängige Optimierungsverfahren.
- Keynes schreibt, Safety-first als kleines Spiel in vielen Firmen, über die man kein gutes Urteil habe, statt eines substanziellen Einsatzes dort, wo die Information ausreiche, sei eine Travestie der Anlagepolitik.
- Graham argumentiert, eine Anlage könne in einer Gruppe von Papieren gerechtfertigt sein, die einzeln nicht sicher genug wäre, sodass Diversifikation nötig sein kann, um das Risiko der einzelnen Papiere auf das mit den Anforderungen der Anlage noch vereinbare Minimum zu senken.
- Graham hält Diversifikation für einen integralen Teil aller Standardoperationen der Stammaktienanlage.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 1–20 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-001-p001-p020|S. 1–20]]
- Markets in Profile_ Profiting from the Auction Process.pdf, S. 214–225 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-016-p214-p225|S. 214–225]]
- Advances in Financial Machine Learning.pdf, S. 248–267 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-014-p248-p267|S. 248–267]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-018-p324-p343|S. 324–343]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 248–267 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 267–286 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-015-p267-p286|S. 267–286]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 286–305 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-016-p286-p305|S. 286–305]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 305–324 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-017-p305-p324|S. 305–324]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 400–419 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-022-p400-p419|S. 400–419]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 419–438 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-023-p419-p438|S. 419–438]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 438–457 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-024-p438-p457|S. 438–457]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 609–628 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-033-p609-p628|S. 609–628]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 1–20 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-001-p001-p020|S. 1–20]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 39–58 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-003-p039-p058|S. 39–58]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 58–77 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-004-p058-p077|S. 58–77]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 134–153 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-008-p134-p153|S. 134–153]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 134–153 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-008-p134-p153|S. 134–153]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 229–248 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-013-p229-p248|S. 229–248]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 20–39 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-002-p020-p039|S. 20–39]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-007-p115-p134|S. 115–134]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 134–153 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-008-p134-p153|S. 134–153]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-011-p191-p210|S. 191–210]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 58–77 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-004-p058-p077|S. 58–77]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 96–115 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-006-p096-p115|S. 96–115]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 115–134 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-007-p115-p134|S. 115–134]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 58–77 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-004-p058-p077|S. 58–77]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 77–96 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-005-p077-p096|S. 77–96]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 96–115 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-006-p096-p115|S. 96–115]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-007-p115-p134|S. 115–134]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-010-p172-p191|S. 172–191]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 191–210 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-012-p210-p229|S. 210–229]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 647–666 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-035-p647-p666|S. 647–666]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 666–685 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-036-p666-p685|S. 666–685]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 685–704 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-037-p685-p704|S. 685–704]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 704–723 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-038-p704-p723|S. 704–723]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 723–742 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-039-p723-p742|S. 723–742]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 742–761 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-040-p742-p761|S. 742–761]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 761–780 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-041-p761-p780|S. 761–780]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 780–799 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-042-p780-p799|S. 780–799]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 837–856 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-045-p837-p856|S. 837–856]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 856–875 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-046-p856-p875|S. 856–875]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 875–894 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-047-p875-p894|S. 875–894]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 913–932 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-049-p913-p932|S. 913–932]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 932–951 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-050-p932-p951|S. 932–951]]

## Verwandte Themen

- Hedging
- Rebalancing
