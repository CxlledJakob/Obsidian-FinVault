---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Mikrostruktur"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Slippage


## Kurzdefinition

- Der durchschnittliche Slippage je Umschlag sind die Ausführungskosten eines Portfolioumschlags ohne Brokergebühren.
- Der Slippage je Umschlag sind die Ausführungskosten ohne Brokergebühren.
- Slippage entsteht durch den Bid-Ask-Spread und durch den Betrag, um den die Order des Anlegers den Preis schiebt, nach oben beim Kauf und nach unten beim Verkauf.
- Slippage aus einer Verzögerung ist die Differenz zwischen dem Preis, der die Order auslöst, und dem Ausführungspreis.
- Die Verzögerung liegt zwischen dem Senden der Order an den Broker und der Ausführung an der Börse und kommt von Internet- oder Softwareproblemen.
- Slippage ist die Differenz zwischen dem Preis, der das Handelssignal auslöst, und dem durchschnittlichen Ausführungspreis der gesamten Order.
- Slippage ist die Preisdifferenz zwischen dem, was man beim Markteintritt zu zahlen erwartet, und dem, was man tatsächlich zahlt. Wer bei 15 kaufen will und bei 15,5 kauft, hat einen halben Punkt Slippage.
- Slippage liegt vor, wenn eine Market Order zu einem anderen Preis ausgeführt wird als dem angefragten, weil der Markt schwankt.

## Kernaussagen

- Slippage geht zusammen mit den Brokergebühren in die Dollar-Performance je Umschlag ein.
- Strategien scheitern oft an falschen Annahmen über Ausführungskosten.
- Slippage geht zusammen mit den Brokergebühren in die Dollar-Performance und in die Rendite auf die Ausführungskosten ein.
- Die Rendite auf die Ausführungskosten soll ein großes Vielfaches sein, sodass die Strategie eine schlechtere Ausführung übersteht.
- Die marktweise Auflösung einer am Geld liegenden Conversion oder Reversal zwingt dazu, jeden Kontrakt ungünstig zu handeln, zum Offer zu kaufen oder zum Bid zu verkaufen, und führt wahrscheinlich zu einem Verlust. Oft lässt sich die Position auf einmal zu einem fairen Preis gegen eine Gegenseite mit dem entgegengesetzten Pin-Risiko kreuzen, zu Even Money.
- Beinweises Ausführen birgt immer das Risiko einer adversen Preisänderung vor dem Abschluss. Wer zuerst Puts und den Basiswert kauft, kann den Call nicht mehr profitabel verkaufen, wenn die Callpreise fallen. Auch ein Börsenprofi kann Call-Kauf und Put-Verkauf für eine günstige synthetische Long-Position halten und den Basiswert danach billiger vorfinden als erwartet.
- Der Arbitragegewinn von 0,25 aus dem Unterschied 3,75 gegen 4,00 gilt nur, wenn Transaktionskosten ignoriert werden und alle Geschäfte wirklich zu diesen Preisen zustande kommen.
- Die synthetischen Futurespreise bei geschlossenem Future streuen von 133,20 bis 133,30, möglicherweise weil die Notierungen den Bid-Ask-Spread nicht abbilden oder nicht zeitgleich sind. Wäre der Future noch offen, läge er wahrscheinlich in dieser Spanne, und ein synthetischer Kauf oder Verkauf ist innerhalb dieser Spanne zu erwarten.
- Kann eine Firma kurzfristiges Geld nur über den Verkauf von Boxen aufnehmen, muss sie die Boxen wahrscheinlich unter dem theoretischen Wert verkaufen. Das erhöht die Kreditkosten. Margin und Transaktionskosten erhöhen sie weiter.
- Eine fehlbewertete Conversion oder Reversal ist klein und sehr kurzlebig. Daraus profitiert wahrscheinlich nur ein Berufshändler mit niedrigen Transaktionskosten und sofortigem Marktzugang.
- Das Vorzeichen dieser Slippage kann in beide Richtungen gehen; im Schnitt ist sie Kosten und kein Gewinn.
- Ist die Slippage im Schnitt ein Gewinn, sollte das Programm die Order absichtlich um einige Sekunden später senden.
- Jede Verzögerung bei der Übermittlung der Order an den Broker erzeugt Slippage und damit real entgangenen Gewinn.
- In schnellen Märkten zählt jede Millisekunde. Eine schnellere Internetverbindung kann sich über vermiedene Slippage bald selbst tragen.
- Wird eine große Order in viele kleinere zerlegt und über die Zeit ausgeführt, sinkt der Market Impact, und es entsteht Slippage. Weil die Ausführung dauert, kann diese Slippage groß sein.
- Für Privathändler ist das Zerlegen gewöhnlich ungeeignet, weil ihre Orders selten groß genug sind, um den Market Impact auf diesem Weg senken zu müssen.
- Slippage kann außerhalb der eigenen Kontrolle liegen: die Brokersoftware verarbeitet Orders zu langsam, die Order wird vor dem Routing gegen Kaufkraft und Risikokriterien geprüft, die Leitung zur Börse ist langsam, oder der Broker erreicht keine ausreichend tiefe Dark-Pool-Liquidität.
- Diese Ausführungskosten gehen in die Wahl des Brokers ein.
- Unter der Plus-Tick-Regel vor Juni 2007 konnte ein profitabler Short nur mit großer Slippage zustande kommen, selbst wenn er im Backtest sofort erscheint.
- Beim Vergleich von Paper Trading und Backtest zählt eine erwartete Ausführungsverzögerung der Paper Trades zu den Transaktionskosten und erklärt einen Teil der Differenz.
- Dezimalisierung und Wettbewerb sind für den einzelnen Trade im Mittel in Slippage-Rechnungen nicht sichtbar.
- Konservativ gibt es eine Wirkung, aber ihre Größe reicht nicht für das Ergebnis einer Rendite von null.
- Manager, die Trades direkt arbeiten, haben Courtage- und Slippage-Kosten nach eigener Aussage dramatisch gesenkt.
- Größere Slippage-Kontrolle bei kleineren Trades statt bei Blocktrades verkleinert, soweit Blockhandel Dispersion erzeugt, die Menge der Reversionsgelegenheiten.
- Die Broker boten automatische Handelstechnik an, die nicht systematisch Slippage erzeugt.
- Die angebotene automatische Handelstechnik erzeugte nicht systematisch Slippage.
- Die Kunden suchten niedrigere Transaktionskosten oder marginale Verbesserungen des Ausführungspreises.
- Eine Order im langsamen Tagesabschnitt verlangt mehr Geduld bei gegebenem Slippage-Limit oder ein höheres Limit.
- Die Tageszeit wurde in der zuvor skizzierten Analyse von Ordergröße und Market Impact nicht behandelt.
- Anhaltender Druck auf Courtage und Technikgebühren ist die unvermeidliche Folge der höheren Zahl von Wetten.
- Idealerweise erfolgt die Wette auf den Katastrophensprung ohne Market Impact.
- Die Slippage in diesen Kelly-Anwendungen ist die Veränderung der Quote durch die eigene Wette, und das Optimierungsmodell nimmt sie in die Transaktionskosten auf.
- Viele Darstellungen des Kelly-Kriteriums lassen Slippage und andere Portfolioungleichheiten aus.
- Breakage rundet die Auszahlung ab, im Beispiel von 2,25 und 2,18 auf 2,20 oder 2,10 je 2-Dollar- oder 1-Dollar-Wette.
- Im britischen Place-Pool kann ein großer Einsatz auf ein Pferd die Auszahlung einer 1-Pfund-Wette auf 1 Pfund drücken.
- Die Auszahlung im Backtest wird so gerechnet, als wären die eigenen Einsätze im Pool gewesen, also einschließlich ihrer Wirkung auf Quote, Take und Breakage.
- Breakage ist eine zusätzliche Kommission, weil Auszahlungen auf eine 2-Dollar-Wette auf die nächsten 10 oder 20 Cent abgerundet werden.
- Abrunden auf die nächsten 10 Cent je 2 Dollar heißt 5-Cent-Breakage, also 5 Cent je Dollar; Abrunden auf die nächsten 20 Cent heißt 10-Cent-Breakage.
- 10-Cent-Breakage ist nie kleiner als 5-Cent-Breakage und gewöhnlich deutlich größer.
- Im Minus-Pool müssen auf ein Gewinn-Ticket 2,10 Dollar gezahlt werden, in Kentucky 2,20 Dollar, selbst wenn die Auszahlung vor Breakage nur 2,08 oder 1,73 Dollar beträgt.
- Aus 15 Prozent Take werden in Churchill Downs mit 10-Cent-Breakage etwa 18,1 Prozent Gesamtabgabe, aus 15,8 Prozent Take in Exhibition Park mit 5-Cent-Breakage etwa 17,6 Prozent.
- Die eigene Wette verschlechtert die Quote, deshalb liegt die realisierte Rendite unter dem Erwartungswert des ersten Dollars.
- Ein durchschnittlicher Trader gibt dreimal so viel für Slippage aus wie für Kommissionen; die Hürde aus Slippage ist damit dreimal so hoch.
- Trading ist ein Minussummenspiel: die Gewinner erhalten weniger, als die Verlierer verlieren, weil die Branche Geld abzieht. Bei einer Wette von 20 Dollar auf die nächsten 100 Dow-Punkte über Broker ist der Verlierer 23 Dollar los, der Gewinner erhält 17, und zwei Broker verdienen.
- Roulette ist ein Minussummenspiel, weil das Kasino drei bis sechs Prozent jedes Einsatzes abschöpft und das Spiel langfristig nicht gewinnbar ist; Kommissionen und Slippage wirken im Handel ähnlich.
- Ein Cent Slippage auf tausend Aktien sind 10 Dollar je Order und oft mehr als die Kommission.
- Die Slippage von Market Orders steigt mit der Volatilität und schießt in die Höhe, wenn der Markt zu laufen beginnt.
- Bevor der Trader selbst einen Cent verdient, muss er Broker und Börsenapparat tragen; einfach besser als der Durchschnitt zu sein genügt im Minussummenspiel nicht.
- Slippage ist geringer, wenn Positionen während kurzer Bars eröffnet oder geschlossen werden, und in ruhigen Märkten kleiner als in laufenden.
- Eingestiegen wird während kurzer oder normaler Bars. Hohe Bars eignen sich zur Gewinnmitnahme. In einen laufenden Markt einzusteigen gleicht dem Sprung auf einen fahrenden Zug; sicherer ist, auf den nächsten zu warten.
- In liquiden Märkten sind bessere Ausführungen und weniger Slippage zu erwarten als in dünnen Märkten mit niedrigem Volumen.
- Je höher das Open Interest, desto aktiver der Markt und desto weniger Slippage riskiert man beim Ein- und Ausstieg.
- Kurzfristige Trader sollten sich auf die Kontrakte mit dem höchsten Open Interest konzentrieren. In den Futures liegt das höchste Open Interest tendenziell in den Frontmonaten.
- Eine profitable Position in einer illiquiden Aktie kann am Ausstieg durch besonders schlechten Slippage verloren werden.
- In einem Titel mit nur 9.000 Aktien durchschnittlichem Tagesvolumen begannen Elders eigene Verkäufe einer 6.000-Aktien-Position den Preis zu drücken. Der Ausstieg dauerte mehrere Tage.
- Bei US-Aktien mit mehr als einer Million gehandelter Aktien am Tag bleibt der Slippage klein, wenn er auftritt, weil viele Orders auf beiden Seiten liegen und der Ein- und Ausstieg unbemerkt bleibt.
- Zu den Kosten der Trendfolge gehören nicht nur Kommissionen, sondern auch die Slippage der Trades.
- Je langfristiger die Trendfolge-Indikatoren, desto weniger beeinträchtigen die gesamten Transaktionskosten die Gewinne. Das ist ein klarer Vorteil der Trendfolge.
- Kurzfristige Modelle haben es schwer, die Kosten der größeren Tradezahl zu überwinden.
- Je weniger Trades, vorausgesetzt die Geduld ist da, desto weniger wird an Transaktionskosten ausgegeben und desto leichter ist ein Gewinn.
- Kommissionen und Slippage am Aktienmarkt können leicht weitere 150 Dollar auf der Verlustseite oder auf der Gewinnseite ausmachen, besonders ohne Handel über das Internet.
- Im Beispiel werden aus 150 Dollar Kursrisiko und 960 Dollar Kursgewinn mit je 150 Dollar Kosten ein möglicher Verlust von 300 Dollar und ein Gewinn von 815 Dollar. Aus etwas mehr als 6 R werden im Text 2,6 R.
- Enge Stops erhöhen die Transaktionskosten stark. Der Autor sieht selten ein System, dessen Gewinne über Jahre viel größer sind als die verursachten Transaktionskosten. Eine Million Dollar Nettogewinn geht wahrscheinlich mit mehr als einer Million Dollar Transaktionskosten einher.
- Wer ständig ein- und aussteigt, kann sich die Gewinne von den Kosten auf null bringen lassen. Das wird zum Hauptfaktor, wenn klein gehandelt wird und die Kosten je Trade viel höher sind, als sie sein sollten.
- Sind Slippage und Kommissionen 100 Dollar je Trade, werden vom 1.500-Dollar-Gewinn aus fünf kleinen Verlusten und einem 20-R-Gewinn von 2.000 Dollar 600 Dollar abgezogen. Der 20-R-Gewinn wirkt wie ein 9-R-Gewinn. Für kurzfristige Trader ist das wahrscheinlich der wichtigste Erfolgsfaktor.
- Diese Art häufiger Aktienstops war wegen der sehr hohen Kommissionen selbst bei Discount-Brokern schwierig. Discount-Handel über das Internet hat das geändert. Für die Strategie mit engem Stop und hohem R werden erneut tiefe Discount-Kommissionen als wichtig genannt.
- Nach Transaktionskosten fällt der Erwartungswert von Trader 1 von 3,32 auf 2,90 Dollar je riskiertem Dollar, von Trader 2 von 77,6 auf 63 Cent, von Trader 3 von 50 auf 30 Cent und vom Market Maker von etwa 1,8 auf etwa 1,2 Cent.
- Die Kosten je Trade gehören zur Erwartungswertgleichung. Je weniger Trades, desto weniger fällt der Kostensatz je Trade ins Gewicht. Viele langfristige Trendfolger denken wenig über Handelskosten nach, weil sie gegen den möglichen Gewinn unbedeutend sind.
- Wer 5.000 Dollar je Trade im Blick hat, beachtet 100 Dollar Handelskosten kaum. Wer kurzfristig handelt und im Schnitt 50 Dollar je Trade verdient, muss 100 Dollar Kosten sehr ernst nehmen.
- Ausführungskosten sind die Kosten des Ein- und Ausstiegs jenseits der Brokerkommission, typischerweise die Bid-Ask-Differenz und die Kosten hoher Volatilität. Läuft der Markt und ist der Market Maker unsicher, die Position mit Gewinn zu legen, steigt die Ausführungskosten, um sein Risiko zu decken.
- Das Worst-Case-Risiko einer Position gilt außer Slippage und einem davonlaufenden Markt. Im Millionenportfolio kommen zu 50.000 Dollar Positionsrisiko Slippage und Kosten hinzu, und fünf Aktien können das Margin-Limit von 2 Millionen Dollar mit Transaktionskosten überschreiten.
- Slippage wird gewöhnlich als negatives Ereignis aus der Dynamik des Orderflusses gesehen, kann aber auch zu den eigenen Gunsten eintreten und indirekt nützen.
- Steigen große Trader in einer Zone niedriger Liquidität ein, verursachen sie Slippage, die den erzielten Durchschnittspreis negativ beeinflusst.
- Deshalb brauchen sie Liquiditätszonen an den Pivots, weil nur dort alle Orders liegen, die sie zum Aufbau der Position brauchen.
- Slippage und ein großer Spread sind zwei stille Killer für Kurzfristtrader, weil Market Maker die Gewinne aufzehren.
- Deshalb verlangt Steve Ryans Scan ein durchschnittliches Tagesvolumen von 1 Million oder mehr.
- Gebühren und Slippage können sich beim Handel schnell summieren.
- Die Kreuzung exponentieller gleitender Durchschnitte lässt Gebühren und Slippage aus; die eingezeichneten Ein- und Ausstiege sehen dann funktionierend aus, die Durchrechnung nicht.
- Ursachen sind zu wenig Liquidität am gewünschten Preis, also zu wenig Limit-Orders, um die Order zu decken, der Bid-Ask-Spread, eine schnelle Wegbewegung des Preises oder die Verzögerung zwischen Absenden und Ausführung.
- Limit-Orders haben keinen Slippage, können aber aus denselben Gründen nur teilweise gefüllt werden.
- Slippage kann positiv sein, wenn der erhaltene Preis besser ist als der ursprünglich angeforderte.

## Funktionsweise

- Sie entsteht vor allem in Phasen höherer Volatilität und bei großen Market Orders: der Preis läuft durch mehrere Niveaus nach oben oder unten, um die Liquidität zu finden, wenn auf einem einzelnen Niveau nicht genug Volumen liegt.
- Kurz vor wichtigen Nachrichten kann sinkende Liquidität den Spread deutlich weiten, sodass der vor der Ausführung gesehene Preis nicht dem tatsächlichen Handelspreis entspricht.
- Beim Absenden von der Plattform kann die Order nicht zu dem Preis ausgeführt werden, der im Moment des Klicks auf dem Bildschirm stand.

## Voraussetzungen


## Anwendung im Trading

- Die Kosten der Slippage misst man nur so: den Preis beim Absenden der Market Order notieren, mit der Füllung vergleichen und die Differenz mit der Zahl der Aktien oder Kontrakte multiplizieren. Eine Tabelle dafür stellt Elder unter www.elder.com bereit.
- Slippage senken heißt, liquide Märkte mit hohem Volumen zu handeln, dünn gehandelte Aktien zu meiden, in ruhigen Phasen ein- oder auszusteigen, Limit Orders zu nutzen, die Kurse beim Orderzeitpunkt aufzuzeichnen und vom Broker notfalls einen besseren Fill am Floor zu verlangen.
- Ein Daytrader braucht gute Ausführung bei minimalen Kosten und minimalem Slippage. Die minimalen Kosten gibt es nur, wenn man das dem Broker sagt.
- Dieselbe diskretionäre Ausführung, die ein langfristiger Trendfolger bei einem echten Ausbruch will, ist für den Daytrader schlecht.
- Die Handelskosten sind eines der sechs Schlüsselelemente, neben Zuverlässigkeit, Chance-Risiko-Verhältnis, Gelegenheitsniveau, Eigenkapitalgröße und Positionsgrößenalgorithmus.
- Im Dow-30-Test von Januar 1992 bis Juni 1997 wurde mit 0,5 Prozent Handelskosten gerechnet.

## Regeln und Kriterien

- Zu den Handelskosten im Regeltest gehören Brokerprovisionen und Slippage.
- Regeln mit häufigen Umkehrsignalen verursachen höhere Handelskosten als Regeln mit seltenen Signalen; das ist zu berücksichtigen, wenn sie als eigenständige Handelsregeln verglichen werden.
- Geht es nur darum, Signale mit Prognoseinformation zu finden, können Handelskosten den Wert einer häufig umkehrenden Regel verdecken.
- Die Regelstudien dieses Buches setzten keine Handelskosten an, weil sie Prognosekraft suchten und nicht eigenständige Handelsstrategien.
- Nähert sich der First Notice Day und beginnt das Open Interest des Frontmonats zu fallen, während das des nächsten Monats steigt, ist das das Signal, die Position in den nächsten Monat zu rollen.
- Ein korrekter Strategietest muss Slippage einbeziehen, zusammen mit Gebühren, niedrigeren Timeframes, der Bewegung innerhalb der Kerze, Repainting und Drawdown.

## Risiken und Grenzen

- Market Orders auf beiden Seiten, nachdem das Signal von den NBBO-Preisen kam, können erheblichen Slippage erzeugen. Stattdessen gehen Limit Orders auf eine oder beide Seiten, mit kleinen Teilmengen, vorübergehend ungedeckten Positionen und aktiver Storno- und Neueinreichung.
- Bei einer NBBO-Größe von oft nur 100 Aktien, wie bei AAPL, ist ein Backtest auf Trade- oder Quote-Preisen unrealistisch, außer die Strategie handelt nur 100 Stück oder setzt erhebliche Transaktionskosten an.
- Die Backtests enthalten keine Transaktionskosten. In der Intraday-Long-Short-Variante verdoppeln sie sich gegenüber der Fassung mit einem Handel pro Tag.
- Wer dieselben aktiven Aktien daytradet und kein A-Trader ist, dessen Konto wird von Slippage, Kommissionen und Kosten zermürbt.
- Ein Nachteil des Daytradings ist, dass Transaktionskosten ein Faktor werden, weil die Ziele viel kleiner sind.
- Öffnet eine Aktie nach schlechten Nachrichten am nächsten Morgen scharf unter dem Stop, verspricht das massiven Slippage. Für neue und fortgeschrittene Trader bleibt, den Verlust zu nehmen.
- Nur kalt disziplinierte Profis dürfen den Stop ziehen und versuchen, den Ausstieg als Daytrade ab dem ersten Tick zu handeln. Rückpraller nach Eröffnungslücken geben manchmal einen kleineren Verlust, manchmal einen tieferen. Die meisten sollen diese Technik nie nutzen.
- Beim Scannen großer Listen werden Aktien ausgelassen, deren durchschnittliches Tagesvolumen unter einer halben Million oder sogar unter einer Million Stück liegt. Ihre Charts sind zerrissener, und ihr Slippage ist schlechter als bei lebhafter gehandelten Aktien.
- Stop-Orders werden nicht immer genau zum Stop-Preis ausgeführt, besonders bei Round Lots.
- Steht der Stop eines Long bei 58, verkauft der Broker, sobald der erste Umsatz bei 58 stattfindet. Ist das beste Gebot dann 57 3/4 und zahlt der Bieter nicht 57 7/8, wird das Round Lot zu 57 3/4 verkauft.
- Beim Odd Lot wird ein Stop bei 58, sobald ein Round Lot zu 58 umgeht, zum Round-Lot-Preis abzüglich des Odd-Lot-Aufschlags ausgeführt, also zu 57 7/8.
- Den Broker trifft kein Vorwurf, wenn er nicht genau zum gesetzten Stop-Preis herauskommt, denn die Stop-Order weist an, zum Markt zu handeln, sobald der Stop-Preis erreicht ist.
- In dünnen Märkten kann ein Stop bei 70 zu 69 oder 68 ausgeführt werden, in sehr schlechten Märkten zu 65.
- Der Office-Stop für einen neuen Short hängt an der Aufmerksamkeit des Brokers. Er muss sofort verkaufen, nachdem das Tape den genannten Preis berührt hat. Ausführung genau zu diesem Preis ist dabei nicht zugesichert.
- Butterfly-Spreads sind für Händler außerhalb des Floors wegen der Kommissionen sehr teuer. Der Floortrader nutzt sie wegen niedrigerer Kommissionen und seines Market-Maker-Vorteils.

## Beispiele

- Dazu gehört der Verlust, der entsteht, wenn ein Wertpapier zu einem Fill-Preis über dem Mittelpreis im Zeitpunkt der Weitergabe an den ausführenden Broker gekauft wird.
- Ein Beispiel ist der Verlust aus einem Kauf zu einem Fill-Preis, der über dem Mittelpreis im Zeitpunkt der Order an den Broker liegt.
- Eine T1-Leitung kostet zwischen 700 und 1.500 Dollar, Kabel oder DSL gewöhnlich unter 50 Dollar. Eine T1 überträgt mit 1,5 Megabit je Sekunde, etwa doppelt so schnell wie Kabel oder DSL.
- Die Verbindung beim Hoster ist voraussichtlich schneller als zu Hause oder im Büro. Für ultra-hochfrequenten Handel ist es vorteilhaft, die Server nahe einem Internet-Backbone und so nah wie möglich an der Börse zu stellen, an der ausgeführt wird.
- Der Ausführungskurs über Sigma X lag oft um mehr als ein paar Cent je Aktie besser als bei Interactive Brokers, genug, um höhere Kommissionen auszugleichen.
- Ein recht aktiver Trader mit 20.000 Dollar Konto, einem Roundturn je Tag an vier Tagen die Woche und 10 Dollar je Seite, gibt je Woche 80 Dollar und bei 50 Wochen im Jahr 4.000 Dollar an Kommissionen aus, das sind 20 Prozent des Kontos. George Soros liefert im Schnitt 29 Prozent Jahresrendite und wäre nicht dort, wenn er 20 Prozent an Kommissionen zahlte; die Slippage-Hürde liegt noch dreimal höher.
- Beim Vergleich von 100-Dollar- und 600-Dollar-Stops ändert sich die Rangfolge erst, nachdem Slippage und Kommissionen abgezogen sind. Mit dem weiten Stop und zwei Versuchen bleiben nach 200 Dollar Kosten 1.200 Dollar, mehr als die 900 Dollar des engen Stops nach Verlusten und Kosten im ersten Rechenbeispiel.
- Kaufman addiert zu den 100 Punkten aus den erratischen Gegenbewegungen noch Slippage und Transaktionskosten und hält größere Stops deshalb für besser.
- Buffett will die Transaktionskosten des Ein- und Aussteigens nicht zahlen und ebenso wenig die Steuerfolgen.
- Monroe Trout brauchte sehr niedrige Slippage, maß sie je Trade und je Broker und ersetzte Broker, wenn sie zu hoch wurde. Schließlich kaufte er eine eigene Brokerfirma, damit die Orders richtig ausgeführt wurden.
- Für einen kurzfristigen Trader kann richtige Ausführung den Unterschied zwischen einem soliden Gewinn und keinem Gewinn bedeuten. Der Broker ist darauf zu prüfen, dass jeder, der die Orders bearbeitet, genau versteht, was erreicht werden soll.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 286–305 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-016-p286-p305|S. 286–305]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The New Trading For a Living.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-001-p001-p020|S. 1–20]]
- The New Trading For a Living.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-005-p077-p096|S. 77–96]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- The New Trading For a Living.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-010-p172-p191|S. 172–191]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-018-p324-p343|S. 324–343]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-019-p343-p362|S. 343–362]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 229–248 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-013-p229-p248|S. 229–248]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen

- Futures-Kommissionen beruhen gewöhnlich auf einem Round Turn, also dem gesamten Vorgang aus Einstieg und Ausstieg, statt Einstieg und Ausstieg getrennt zu berechnen.
