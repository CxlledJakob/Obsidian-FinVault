---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Systementwicklung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Exit-Logik


## Kurzdefinition

- Die Triple-Barrier-Methode bestimmt den Ausstieg danach, welche von drei Barrieren zuerst berührt wird.
- Die Standard-Handelsregel bestimmt, wann eine bereits eröffnete Gelegenheit verlassen wird.
- Viele Strategien halten eine Position, bis ein Gewinnziel oder ein Stop-Loss erreicht ist.

## Kernaussagen

- Zwei horizontale Barrieren setzen Gewinnmitnahme und Stop-Loss als dynamische Funktion der geschätzten Volatilität.
- Die dritte Barriere ist vertikal und begrenzt die Haltedauer in der Zahl der Bars seit Positionsaufnahme.
- Wird die obere Barriere zuerst berührt, ist das Label 1.
- Wird die untere Barriere zuerst berührt, ist das Label -1.
- Wird die vertikale Barriere zuerst berührt, kann das Label das Vorzeichen der Rendite oder 0 sein.
- Der Autor bevorzugt das Vorzeichen, weil damit ein Gewinn oder Verlust innerhalb der Grenzen realisiert wird.
- Ob 0 besser passt, ist am jeweiligen Problem zu prüfen.
- Das Label ist pfadabhängig und erfordert den gesamten Kursverlauf von ti,0 bis ti,0 plus h.
- ti,1 ist der Zeitpunkt der ersten Berührung und liegt nicht nach ti,0 plus h.
- Die horizontalen Barrieren sind nicht notwendig symmetrisch.
- Jede der drei Barrieren kann abgeschaltet werden: In der Konfiguration [pt, sl, t1] bedeutet 0 inaktiv und 1 aktiv.
- Wer erkennt, dass eine schon bestehende Position einen Verlust erwartet, braucht eine Ausstiegsregel, die diesen Verlust klein hält.
- Ein rationaler Marktteilnehmer eröffnet keine Position unter der Annahme, dass ein Verlust das erwartete Ergebnis ist.
- Die abgeleitete Ausstiegsregel ist die Kombination aus Gewinnziel und Stop, die zum Preisprozess gehört.
- Die Kombination aus Gewinnziel und Stop wird aus den Eigenschaften des Preisprozesses bestimmt.
- Auch ohne ausdrücklich gesetzten Stop gibt es eine implizite Grenze, an der die Position nicht mehr finanziert werden kann oder der Buchverlust nicht mehr tragbar ist.
- Die implizite Stop-Grenze ist ein Margin Call oder die Schmerzgrenze eines steigenden Buchverlusts.
- Weil die meisten Strategien ein Gewinnziel und einen Stop-Loss haben, werden die Ergebnisse als binomialer Prozess modelliert.
- Der Portfoliomanager setzt Verlustschwelle, Gewinnschwelle und jährliche Wettfrequenz und gibt die Ausstiege mit den Aufträgen an die Händler.
- Die Trefferwahrscheinlichkeit bestimmt der Markt, und die Ziel-Sharpe-Ratio bestimmt der Investor.
- Man braucht keine echte Stationarität: kurzfristige oder saisonale Mean Reversion lässt sich mitnehmen, wenn die Position geschlossen wird, bevor der Preis das nächste Gleichgewicht erreicht.
- Saisonale Mean Reversion heißt, dass die Reihe nur in bestimmten Tagesabschnitten oder unter bestimmten Bedingungen zum Mittel zurückkehrt.
- Für Momentum-Strategien gibt es zwei übliche Ausstiegsarten, den zeitbasierten Ausstieg und den Stop-Loss.
- Alle bisher besprochenen Momentum-Strategien verwenden nur zeitbasierte Ausstiege: eine Haltedauer wird festgelegt, und bei ihrem Erreichen wird die Position geschlossen.
- Ein Stop-Loss kann die Ausstiegsbedingung oder eine zusätzliche Ausstiegsbedingung sein.
- Stop-Losses sind mit Momentum-Strategien verträglich und mit Mean-Reversion-Strategien nicht, weil sie deren Einstiegssignalen widersprechen; das wird in Kapitel 8 wieder aufgenommen.
- Durch zeitbasierten Ausstieg oder Stop-Loss ist der Verlust einer Momentum-Position immer begrenzt.
- Eine willkürlich gesetzte Gewinnobergrenze bei Momentum ist unratsam, weil das Aufwärtspotenzial sonst unbegrenzt ist.
- Die zwei üblichen Ausstiege von Momentum-Strategien sind zeitbasiert und Stop-Loss.
- Alle bisher besprochenen Momentum-Strategien nutzen nur den zeitbasierten Ausstieg: eine Haltedauer wird festgelegt, und bei ihrem Erreichen wird geschlossen.
- Ein Stop-Loss kann die Ausstiegsbedingung sein oder zusätzlich zur Haltedauer gelten.
- Stop-Losses passen zu Momentum: dreht das Momentum, wird die Gegenposition eröffnet, und weil die alte Position verloren hätte, wirkt dieser Ausstieg als Stop.
- Stop-Losses passen nicht zu Mean Reversion, weil sie den Einstiegssignalen widersprechen; das wird in Kapitel 8 wieder aufgenommen.
- Der kumulierte Verlust aufeinanderfolgender Verlustpositionen einer Momentum-Strategie kann trotzdem ruinös sein.
- Eine willkürliche Gewinnobergrenze ist unratsam, weil das Aufwärtspotenzial von Momentum sonst unbegrenzt ist.
- Die Opening-Gap-Strategie hält vom Open bis zum Close desselben Tages; die Rendite ist die Position mal (Open minus Close) geteilt durch Open.
- Die PEAD-Strategie wird am Schluss desselben Tages geschlossen. Ob eine noch kürzere Haltedauer bessere Renditen bringt, bleibt zu testen.
- Die DRN-Strategie steigt am Handelsschluss aus.
- Beim Ratio Trade wird verkauft, sobald der Bid um einen oder mehrere Ticks steigt, oder eine Verkaufsorder auf den Best Ask gelegt, wenn der Spread die Round-Trip-Kommission übersteigt; sonst Verkauf zum ursprünglichen Best Bid.
- Beim Ticking wird zum Best Ask minus einem Tick verkauft; scheitert die Füllung, Verkauf zum ursprünglichen Best Bid mit Verlust der Kommissionen plus einem Tick.
- Stop Hunting deckt die Short-Position, sobald die Sell-Stops ausgelöst sind und das Abwärtsmomentum läuft.
- Einstiegssignale sind je Strategie sehr speziell. Ausstiegssignale beruhen dagegen gewöhnlich auf einem von vier Gründen: fester Haltedauer, Zielpreis oder Gewinnobergrenze, dem jüngsten Einstiegssignal oder einem Stop-Preis.
- Eine feste Haltedauer ist der Standardausstieg für Momentum, Reversal und saisonale Strategien. Saisonale Strategien können momentum- oder reversalbasiert sein.
- Momentum aus langsamer Informationsdiffusion hat eine endliche Lebensdauer. Deren mittlerer Wert bestimmt die optimale Haltedauer und lässt sich gewöhnlich im Backtest finden.
- Diese optimale Haltedauer wird typischerweise kürzer, weil Information schneller diffundiert und mehr Händler die Gelegenheit aufgreifen. Was im Backtest mit einer Woche Haltedauer funktionierte, kann jetzt nur noch mit einem Tag funktionieren, und die ganze Strategie kann ein Jahr später unprofitabel sein.
- Ist das Papier mean-reverting, ist der fertige Zielpreis der historische Mittelwert, µ in der Ornstein-Uhlenbeck-Formel. Zielpreis und Halbwertszeit können gemeinsam als Ausstieg dienen: aussteigen, sobald eines von beiden erfüllt ist.
- Zielpreise in Momentum-Modellen brauchen ein fundamentales Bewertungsmodell. Fundamentale Bewertung ist höchstens eine ungenaue Wissenschaft, deshalb sind Zielpreise dort schwerer zu rechtfertigen als bei Mean Reversion.
- Wäre der Gewinn über fundamentale Zielpreise so einfach, müssten Anleger nur täglich die Berichte der Aktienanalysten lesen.
- Ausstiegssignale sollen für Mean-Reversion- und für Momentum-Strategien unterschiedlich gebildet werden.
- Ein Stop-Loss kann zu Momentum-Strategien passen, zu Reversal-Strategien aber nicht.
- Ein Popcorn-Move endet, wenn die Spread-Reihe zum lokalen Mittel zurückkehrt, zuzüglich eines Stücks jenseits des Mittels durch stochastische Resonanz.
- Eine Katastrophenbewegung wird bislang am besten als beendet bestimmt durch eine feste Dauer nach der Entdeckung eines Spikes in der Gegenrichtung ihrer Entwicklung.
- Entwickelte sich die Katastrophe als Anstieg über den zugrunde liegenden Trend, ist die beendende Änderung ein plötzlicher Rückgang.
- Die bislang beste Ausstiegsregel für das Ende der Wette kombiniert die Dauer und die Größe der katastrophischen Bewegung.
- Eine erhebliche Gefahr ist, zu lange zu warten und in eine folgende Katastrophe zu geraten, die die Gewinne der ersten aufhebt.
- In der Katastrophenbewegung zielt die Reaktion auf ein altes, nicht wirklich relevantes Benchmark-Niveau statt auf das Mittel.
- Kurzfristige katastrophische Rücknahmen sind gewöhnlich partiell.
- Fehlt zu einem Kaufsignal ein gegenläufiges Verkaufssystem, ist das System nicht präzise entworfen.
- Der Leitsatz, die überdehnte Seite zahlen zu lassen, hielt den Wettbewerbsinstinkt wach und den Trader in Gewinntrades.
- Im Journalbeispiel lief der Markt nach einem zu frühen Gewinnausstieg fünf Punkte weiter.
- Verlusttrades in choppy Phasen wurden länger gehalten und drehten, bevor die fernen Ziele erreicht waren.
- Ein Trader nahm den Gewinn oft auf dem ersten Rebound zur Hochwassermarke und kürzte damit die ursprüngliche Idee.
- Die Position lief danach ohne ihn zum Anfangsziel.
- Viele werden aus guten Trades geschüttelt, wenn das Ziel ist, nicht zu verlieren, statt Gewinne zu maximieren.
- Chuck LeBeau bindet den Satz, Verluste kurz zu halten und Gewinne laufen zu lassen, ganz an Ausstiege: Verluste abzubrechen ist ein Ausstieg, Gewinne laufen zu lassen ebenfalls.
- Wirkliches Geld entsteht durch intelligente Ausstiege, nicht durch eine heiße Einstiegstechnik.
- David Mobley: Die goldene Regel des Tradings entsteht dadurch, wie man den Markt verlässt, nicht dadurch, eine magische Aktie zu wählen. Das betrifft die Kapitel 9 und 10.
- Der Pitch zu Volatility Breakouts sagt nicht, wie das Kapital geschützt wird, wenn der Markt gegen die Position läuft, und nicht, wie oder wann Gewinne mitgenommen werden.
- Auf einer Konferenz 1995 antwortete ein Redner über Einstiege mit hoher Wahrscheinlichkeit auf die Frage nach dem Ausstieg scherzhaft, man wolle wohl alle seine Geheimnisse.
- Etwa ein Jahr später sagte ein einstündiger Vortrag vor 600 Menschen zu Ausstiegen nur, man solle einen engen Stop halten und auf Money Management achten.
- Sobald der innere Ort erreicht ist, gehört die Bedeutung der Ausstiege für Gewinne und Verluste zu den drei Schlüsseln des Buches.
- Die goldene Regel, Verluste kurz zu halten und Gewinne laufen zu lassen, hat nichts mit dem Einstieg zu tun und alles mit den Ausstiegen.
- Nach dem Einstieg tut der Markt, was er will. Kontrolle bleibt nur über die Ausstiege.
- Ein professionelles System hat bis zu zehn Komponenten. Der Einstieg ist wahrscheinlich die unwichtigste.
- Joe hatte keine klaren Ausstiege, weder zum Schutz des Kapitals noch zur Gewinnmitnahme, weil er verstehen wollte, was vorgeht. Insgesamt lag er etwa 60 Prozent richtig, aber wenn er nicht verstand, gewann er fast nie. Tharp: dann aussteigen, das System liege kaum über dem Zufall.
- Die meisten haben keine Antwort darauf, wie sie aus einem Trade herauskommen, der wirklich gegen sie läuft, und ihnen fehlt die Reserve-Absicherung.
- Tom Basso begrenzt den Gewinn eines Trades nicht. Gewinne sollen laufen. Ein Trade, der nie zum Ausstieg zwingt, wäre willkommen. Er nutzt Trailing- oder technische Stops und ist draußen, sobald sie getroffen werden.
- Tharp: Entgegen der verbreiteten Meinung gehört ein Großteil der Betonung auf Stops und Ausstiege.
- Die Verzerrung nimmt sichere kleine Gewinne und gibt Verlusten Raum, schneidet also Gewinne kurz und lässt Verluste laufen.
- Der gute Trader soll Gewinnmitnahmen sorgfältig beobachten und beim ersten Anzeichen von Unglück wie ein Hirsch fliehen.
- Der dritte Teil des Konzepts soll sagen, wann der Move vorbei ist. Danach wird festgelegt, wie Gewinne mitgenommen werden.
- Vor der Wahl des Ausstiegs sind die eigene Lage, der Zeithorizont und das Konzept zu bedenken.
- Nach Tharps Meinung steuern die Ausstiege den Erwartungswert, und die besten Systeme haben drei oder vier verschiedene Ausstiege, die einzeln zu testen sind.
- Der alte Satz, Gewinne laufen zu lassen und Verluste kurz abzuschneiden, beschreibt die Trendfolge genau.
- Im Trend sitzt der Händler die Fahrt ab, solange der Trend in seine Richtung läuft. Das ist das Laufenlassen der Gewinne.
- Dreht die Richtung gegen die Position, wird sofort glattgestellt. Liegt man vorn, ist es ein Gewinn. Liegt man hinten, ist der Trade abgebrochen und ein ausufernder Verlust verhindert.
- Ein positiver Erwartungswert entsteht durch Stops und Ausstiege.
- Der Daytrader kann Gewinne nicht laufen lassen, weil der Tag endet und zur Glattstellung zwingt.
- Der erste Schlüssel, Ordnungskonzepte profitabel zu handeln, sind gute Ausstiege: Sie bewahren das Kapital, wenn das Konzept nicht arbeitet, und erzeugen eine hohe Auszahlung, wenn es arbeitet.
- Selbst ein Genauigkeitsvorteil von nur 1 Prozent bleibt handelbar, wenn Ausstieg und Positionsgröße stimmen. Wer die Vorhersage zurücknimmt und sich auf Ausstiege und Positionsgröße konzentriert, soll ganz gut fahren.
- Tharp sieht in Ausstiegen und Positionsgröße weitgehend ungenutzte Anwendungsfelder für neuronale Netze. Der Schwerpunkt der Netze muss dort liegen, nicht bei dem, was die Verzerrungen anregt.
- Wendepunkte geben manchmal Gewinnziele und einen Hinweis, wann der Markt verlassen wird.
- Die Ausstiege steuern die relative Größe der Gewinne gegenüber den Verlusten. Die Positionsgröße ist eine zusätzliche Variable und legt die Größe relativ zum Eigenkapital fest.
- Jedes System braucht einen Weg aus dem Markt, der das Kapital erhält. Das ist der Disaster-Stop und eines der wichtigsten Kriterien eines Systems.
- Zum Disaster-Stop gehören sein Zweck sowie die Vor- und Nachteile weiter und enger Stops.
- Gewinnmitnahme-Ausstiege haben je nach Zweck verschiedene Aufgaben. Mehrere Ausstiege haben Vorteile, und Einfachheit der Ausstiege ist wichtig. Die Ausstiege sollen die zuvor festgelegten Ziele erfüllen.
- Ohne dass beim Einstieg genau feststeht, wann die Position verlassen wird, gibt es nach der Meinung des Autors kein Handelssystem. Der Worst-Case-Ausstieg zum Kapitalerhalt wird vorab bestimmt. Dazu kommt eine Vorstellung, wie Gewinne mitgenommen werden und wie sie laufen gelassen werden.
- Die goldene Regel, Verluste kurz zu schneiden und Gewinne laufen zu lassen, ist ein Kommentar zu den Ausstiegen.
- Reich wird man über die Ausstiege und über das Beherrschen des Position Sizing. Die meisten Leute denken vor allem an Einstieg oder Setups, und das macht nicht erfolgreich.
- Ausstiege steuern, ob ein Gewinn entsteht und wie groß Gewinn oder Verlust wird. Wer Kontrolle will, kontrolliert damit zwei Größen, den Markt selbst aber nicht.
- Die meisten Systeme brauchen mehrere Ausstiege. Für jedes Systemziel ist eine eigene Ausstiegsstrategie zu erwägen.
- Neben dem anfänglichen Stop-Loss gibt es Ausstiege, die einen Verlust erzeugen, aber das anfängliche Risiko verkleinern, Ausstiege, die Gewinne maximieren, Ausstiege, die zu viel Rückgabe verhindern, und psychologische Ausstiege. Die Kategorien überlappen.
- Um Gewinne zu maximieren, muss man bereit sein, einen großen Teil der schon aufgelaufenen Gewinne zurückzugeben.
- Im Systemdesign funktionieren einfache Konzepte am besten, weil sie auf Verstehen statt auf Optimierung beruhen und sich über viele Märkte verallgemeinern lassen. Mehrere Ausstiege können trotzdem einfach sein. Im Markt liegt jeweils nur der Ausstieg, der dem aktuellen Kurs am nächsten ist.
- Systeme brauchen spezifische Regeln für den Ausstieg mit Verlust und den Ausstieg mit Gewinn.
- Sieht der Autor in den Eröffnungsminuten deutlich unterdurchschnittliches Volumen und sehr wenig Kauf- oder Verkaufsdruck, wird die Gewinnmitnahme opportunistischer und oft wird an dem Tag nicht gehandelt.
- Norbert Beckstrom fragt im Tagesreview, wie viele Trades vor dem Stop oder dem Gewinnziel verlassen wurden und wie das ausgegangen ist.
- Yvan Byeajee ist um 8:00 Uhr Pazifikzeit aus den Daytrades des Tages draußen und hat die Orders gelegt, um neue Swing-Ideen zu öffnen und bestehende zu schließen.

## Funktionsweise

- applyPtSlOnT1 prüft auf dem mit der Positionsseite multiplizierten Renditepfad, ob Stop-Loss oder Gewinnmitnahme vor der vertikalen Schranke eintreten.
- Die Funktion liefert die Zeitstempel, an denen die einzelnen Barrieren berührt wurden.
- Der Ausstiegszeitpunkt ist der früheste dieser Zeitstempel.
- getBins setzt die realisierte Rendite auf diesen ersten Kontakt und das Label auf das Vorzeichen dieser Rendite.
- Der Ausstieg erfolgt, sobald der Mark-to-Market-Gewinn die positive Gewinnschwelle erreicht oder die negative Stop-Schwelle erreicht.
- Weil die Stop-Schwelle unter der Gewinnschwelle liegt, kann nur eine der beiden Bedingungen den Ausstieg auslösen.
- Der endgültige Gewinn der Gelegenheit ist ihr Mark-to-Market-Ergebnis zum Ausstiegszeitpunkt.
- Der Mark-to-Market-Gewinn nach t Transaktionen ist die Positionsgröße mal der Differenz aus dem dann beobachteten Preis und dem Einstiegspreis.
- Scaling-in skaliert auch schrittweise aus: der Gewinn muss nicht bis zur vollen Rückkehr zum Mittel warten.
- Schon kleine Rückläufe lassen sich realisieren, sodass die Strategie auch profitabel bleiben kann, wenn die Reihe nicht wirklich stationär ist und nie zum Mittel zurückkehrt.
- In der Modellrechnung von Schoenberg und Corwin werden alle Kontrakte erst bei F geschlossen, also ohne average-out, selbst wenn mit average-in eingestiegen wurde.
- Für den preisbasierten Ausstieg aus einem Verlusttrade wird ein Kanal aus einem SuperSmoother auf Hochs und Tiefs gebildet, auf Wunsch erweitert um einen Bruchteil der durchschnittlichen Barspanne. Fällt der Preis in einer Long-Position unter den unteren Kanal, wird mit Verlust ausgestiegen, eventuell mit Umkehr in eine Short-Position.
- Der preisbasierte Ausstieg stützt sich darauf, dass der Swing-Trade eine Rückkehr zum Mittel erwartet und die Preise in einem Kanal schwanken; bleibt die Umkehr aus, kommt es wahrscheinlich zum Kanalausbruch.
- Der Ausstieg nach dem Prinzip Gewinne laufen lassen hält in einer profitablen Long-Position länger, weil die geglätteten Preise bei steigenden Kursen immer über den verzögerten geglätteten Preisen liegen; beim Drehen gibt man etwas aufgelaufenen Gewinn ab, das ist der Preis für die Vermeidung des Whipsaw-Ausstiegs.
- Läuft das Modell erneut und hat das jüngste Signal das entgegengesetzte Vorzeichen zur offenen Position, gibt es zwei Möglichkeiten: mit dem neuen Signal glattstellen oder die Position schließen und die Gegenposition eröffnen. In beiden Fällen ist das neuere Einstiegssignal der Ausstieg.
- Das ist ein üblicher Ausstieg, wenn das Modell in kürzeren Abständen laufen kann als die optimale Haltedauer.
- Bei Momentum bedeutet ein jüngeres Einstiegssignal gegen die bestehende Position, dass die Momentumrichtung gedreht hat und ein Verlust, genauer ein Drawdown, entstanden ist. Der Ausstieg kommt einem Stop-Loss nahe.
- Statt einen willkürlichen Stop-Preis als zusätzlichen Parameter zu setzen, ist der Ausstieg über das jüngste Einstiegssignal aus der Begründung des Momentum-Modells gerechtfertigt.
- Bei einem Reversal-Modell erzeugt ein erneuter Lauf nach einem Verlust ein neues Signal mit demselben Vorzeichen. Ein Reversal-Einstiegsmodell empfiehlt deshalb nie einen Stop-Loss.
- Es kann dagegen einen Zielpreis oder eine Gewinnobergrenze empfehlen, wenn die Umkehr so weit gelaufen ist, dass die gegenüberliegende Einstiegsschwelle erreicht wird.
- Eine Mean-Reversal-Position über Haltedauer oder Gewinnobergrenze zu schließen ist deutlich sinnvoller als über einen Stop-Loss, weil der Stop hier oft den Ausstieg zum schlechtesten Zeitpunkt bedeutet.
- Die Ausnahme ist, wenn man glaubt, wegen jüngster Nachrichten plötzlich in ein Momentum-Regime geraten zu sein.
- Ob die katastrophische Bewegung ein einzelner großer Move oder ein Trend über mehrere Perioden ist, der Beginn zeigt sich durch Cuscore-Überwachung.
- Eine zweite modifizierte Cuscore-Statistik behandelt den Aufbau der Katastrophe selbst als Trend und schätzt ihn vom geschätzten Beginn bis eine oder zwei Perioden vor der jüngsten Beobachtung.
- Dieser Cuscore sucht einen Spike entgegen der Aufbaurichtung; ein Spike darf eine oder zwei Perioden dauern, deshalb bleiben die jüngsten paar Beobachtungen aus der Trendschätzung ausgeschlossen.
- Ein diskretionärer Trader prüft vergangene Ergebnisse Trade für Trade auf Ein-Lot- oder Ein-Aktien-Basis. Aus dem Risiko beim Einstieg, gegeben durch den anfänglichen Ausstiegspunkt, und dem geschlossenen Gewinn oder Verlust ergibt sich das Chance-Risiko-Verhältnis jedes Trades.

## Voraussetzungen


## Anwendung im Trading

- Untersucht wird der Ausstiegskorridor einer Position, die bereits besteht, also die Lage eines Ausführungshändlers.
- Die Bestimmung der Ein- und Ausstiegsschwellen für die Anlageentscheidung selbst behandelt zum Beispiel Bertram 2009.
- Das Modell zeigt, welche Kombinationen aus Frequenz, Trefferwahrscheinlichkeit und Auszahlung unwirtschaftlich sind.
- Fundamentale Preisziele geben eine grobe Idee, ob ein schneller kleiner Gewinn mitgenommen oder auf ein großes langfristiges Kursziel gehalten wird.
- Richtig gedeutete technische Indikatoren geben Richtung und Timing. LeBeau hat nach 30 Jahren Handel noch keine technische Methode gefunden, die Kursziele gültig vorhersagt. Gute Fundamentalanalyse kann ungefähre Gewinnziele bestimmen. Selbst eine grobe Idee der Größenordnung ist ein großer Vorteil, auch wenn die Treffgenauigkeit begrenzt bleibt.
- Der saisonale Ansatz steigt aus, wenn die wiederkehrenden Trends realisiert sind. Verkaufsdruck am First Notice Day kann Gewinnmitnahme und danach einen neuen oder erneuten Einstieg bieten.
- Gewinne zu früh in Panik mitzunehmen, kann einen Erwartungswert von 15 Cent je riskiertem Dollar oder weniger erzeugen, wenn man die echten Handelsergebnisse ansieht.
- Am Morgen des 3. Juli 2007 beschlossen sie, die Position wenn irgend möglich zu liquidieren.
- Die implizite Volatilität hatte nachgegeben, und ein guter Teil des Erwarteten war bereits realisiert.
- Am 2. Juli 2007 gab die Volatilität deutlich auf 34 nach; der Versuch, auf der Geldseite zurückzukaufen, blieb ohne Ausführung.

## Regeln und Kriterien

- Die Konfiguration [1,1,1] ist der Standard: Gewinn realisieren, eine maximale Verlusttoleranz und eine maximale Haltedauer.
- Bei [0,1,1] endet die Position nach einer Anzahl Bars, sofern sie nicht vorher ausgestoppt wird.
- Bei [1,1,0] wird Gewinn mitgenommen, solange kein Stop greift, und die Position darf beliebig lange gehalten werden.
- Die Konfiguration [0,0,1] entspricht der Fixed-Time-Horizon-Methode.
- Bei [1,0,1] läuft die Position bis zu einem Gewinn oder bis zum Ende der maximalen Haltedauer, ohne Rücksicht auf zwischenzeitliche Buchverluste.
- Bei [1,0,0] wird gehalten, bis ein Gewinn entsteht, und die Position kann jahrelang im Verlust gebunden bleiben.
- Die Konfiguration [0,1,0] hält nur bis zum Stop und gilt als ziellos.
- Bei [0,0,0] gibt es keine Barrieren, die Position bleibt auf Dauer gesperrt, und es entsteht kein Label.
- Der Bollinger-Ausstieg liegt bei exitZscore Standardabweichungen vom Mittel, mit exitZscore kleiner als entryZscore.
- exitZscore gleich 0 bedeutet den Ausstieg am aktuellen Mittel.
- exitZscore gleich minus entryZscore bedeutet den Ausstieg erst jenseits des gegenüberliegenden Bands, sodass dort ein Signal mit umgekehrtem Vorzeichen entsteht.
- Im GLD-USO-Beispiel mit exitZscore gleich 0 wird die Long-Position geschlossen, sobald der Z-Score mindestens minus exitZscore ist, und die Short-Position, sobald er höchstens exitZscore ist.
- Mehrere Ausstiege zum Scaling-in liegen bei exitZscore gleich 0, 1, 2 bis N minus 1, passend zu den Einstiegen 1, 2, 3 bis N.
- Beim Kalman-Beispiel wird die Long-Position geschlossen, sobald der Prognosefehler e größer als minus der Wurzel aus Q ist, und die Short-Position, sobald e kleiner als die Wurzel aus Q ist.
- Im Buy-on-Gap werden alle Positionen zum Marktschluss liquidiert.
- In der Intraday-Variante des linearen Long-Short werden alle Positionen zum Marktschluss liquidiert.
- Eine genannte Variante setzt Intraday-Gewinnobergrenzen.
- Für GLD gegen GDX soll zumindest eine Regel den Handel beenden, sobald der Ölpreis eine bestimmte Schwelle überschreitet.
- Bei einem einzelnen Aktienpaar setzt konsistente Profitabilität voraus, dass man jedes Unternehmen fundamental versteht und die Position verlässt, bevor schlechte Nachrichten eines der beiden öffentlich werden.
- Wer bei Aktienpaaren auf Overnight-Positionen verzichtet, kann die Änderungen der fundamentalen Unternehmensbewertung vermeiden, die längere Positionen treffen.
- Beim Bollinger-Band bedeutet exitZscore gleich 0 einen Ausstieg am aktuellen Mittel. exitZscore gleich minus entryZscore bedeutet einen Ausstieg erst jenseits des gegenüberliegenden Bandes, der dort das Gegensignal auslöst.
- Schrittweises Aussteigen nimmt Gewinn bei jeder kleinen Rückkehr mit und wartet nicht auf die volle Rückkehr zum Mittel. Dadurch kann die Strategie auch profitabel bleiben, wenn die Reihe nicht stationär ist und den Mittelwert nie erreicht.
- Im Vergleich von Schoenberg und Corwin wird dagegen jeder Kontrakt erst beim Endpreis F geschlossen, auch wenn der Einstieg ein average-in war.
- Beim Kalman-Beispiel wird der Long geschlossen, sobald der Prognosefehler e über minus der Wurzel von Q steigt, und der Short, sobald e unter die Wurzel von Q fällt.
- Ein Kontraktpaar im CL-Kalenderspread wird drei Monate gehalten, gerechnet als 61 Handelstage, und zehn Tage vor Verfall des nahen Kontrakts in das nächste Paar gerollt.
- Die Fälligkeiten von nahem und fernem Kontrakt liegen ein Jahr auseinander.
- Fehlt ein Z-Score, ist die Position null. Ein positiver Z-Score dreht die Ausgangslage long fern und short nah um.
- Im Devisenhandel sind Stop-Losses brauchbar, weil von Sonntag 17:00 Uhr ET bis Freitag 17:00 Uhr ET durchgehend gehandelt wird. Ist ein Markt lange geschlossen, sind Stops nutzlos, weil er zur Wiedereröffnung gappen kann.
- Die Long-Short-Position wird aufgelöst, wenn der Spread die gegenüberliegende Grenze Mittel plus Zielabweichung erreicht; der Logreturn des Portfolios ist dann das Doppelte der Zielabweichung, der Nettogewinn dieses Doppelte minus η, und er ist positiv, wenn das Doppelte der Zielabweichung die Kosten übersteigt.
- Der Auflösungszeitpunkt tritt ein, weil der Spread mean-reverting ist.
- Ist die Zielabweichung größer als η, kann schon bei Rückkehr des Spreads auf den Mittelwert μw aufgelöst werden; der Nettogewinn ist dann die Zielabweichung minus η.
- Swing-Trades brauchen ein Sicherheitsventil für den Ausstieg, weil sie in Erwartung eines Wendepunkts eingegangen werden. Es kann auf der Haltedauer oder auf einem Preisausbruch beruhen.
- Bei Futures mit Long und Short kann der Ausstieg aus einer Long-Position zum Einstieg in die nächste Short-Position werden. Bei Long-only kann das Short-Einstiegssignal als Ausstieg der Long-Position dienen.
- Bei Aktien auf der Long-Seite gelingt der Ausstieg am besten, wenn ein SuperSmoother auf den Schlusskursen unter sich selbst, um einige Bars verzögert, kreuzt; das minimiert Whipsaws und unnötig frühe Ausstiege.
- Der Ausstieg aus dem S&P 500 erfolgt, wenn die Überschussrendite der letzten 12 Monate negativ wird, und das Kapital geht in den Barclays US Aggregate Bond Index.
- Im Index bleibt man, bis die Überschussrendite des S&P 500 wieder positiv ist.
- Absolutes Momentum steigt nicht an den exakten Gipfeln 1981, 1989, 2000 und 2007 aus, gibt vor dem Ausstieg aber relativ wenig Gewinn zurück und verlässt den Markt früh in jedem Bärenmarkt.
- Kurze Korrekturen wie im Oktober 1987 lösen keinen Ausstieg aus.
- In Bullenmärkten bleibt die Position ruhend wie bei einem Stop, und anders als bei einem Stop gibt es einen Wiedereinstieg, sobald der Trend wieder positiv ist.
- Ausstiegsschwellen und die Haltedauer zählen zu den freien Parametern der Faustregel von höchstens fünf Parametern.
- Ob Positionen über Nacht gehalten werden, ist eine qualitative Entscheidung, die durch wiederholtes Testen auf demselben Datensatz Data-Snooping-Bias aufnehmen kann.
- In einem Modell ohne freie Parameter ist ein fester Gewinn-Cap kein Eingabeparameter. Er wird bestimmt, indem solche Größen in einem gleitenden Lookback-Fenster dynamisch optimiert werden.
- Regel 1 löst die Spread-Wette auf, wenn der Spread 0 Dollar erreicht; im CAL-AMR-Beispiel mit Spanne von minus 2 bis 6 Dollar ist der Einstieg bei 4 Dollar.
- Regel 2 ersetzt diese Ausstiegsbedingung durch eine Umkehr der Long- und Short-Positionen, in einer Variante des Turtle Trade der Rohstoffhändler.
- Unter Regel 2 wird immer eine Position gehalten: sie wartet darauf, dass der Spread von einem niedrigen Wert aus wächst oder von einem hohen Wert aus fällt.
- Mit der Umkehr kamen mehr Trades und größere Gewinne, ohne zusätzliche Arbeit.
- Regel 3 lässt die Umkehrwette von Regel 2 unverändert und fügt nur einen zweiten Einstieg bei 6 Dollar hinzu; 2003 gab es keine Umkehrwette, die Position wurde ins Jahr 2004 vorgetragen.
- Am Bild von CAL und AMR wird die Position aufgelöst, wenn der Spread sich schließt, nachdem bei weitem Spread die billigere Aktie gekauft und die teurere leerverkauft wurde.
- Die automatische 20-Prozent-Marge setzt im ersten Beispiel, Spanne minus 2 bis 7 Dollar, den Ausstieg von Regel 1 bei 0 Dollar und den Einstieg bei 5 Dollar. Im zweiten Beispiel, Spanne 3 bis 22 Dollar, liegen Ausstieg und Einstieg bei 7 und 18 Dollar.
- Regel 2 auf den rollierenden Drei-Monats-Grenzen des CAL-AMR-Spreads 2000 bis 2003 ergibt 19 Trades, das erste Quartal 2000 ausgenommen, weil die Grenzen auf unzureichenden Daten beruhen: 4 Verlusttrades und 15 Gewinntrades.
- Sowohl die gewinnenden als auch die verlierenden dieser Trades durchlaufen Phasen erheblicher Mark-to-Market-Verluste, bevor gegen Ende des Trades Gewinne anfallen.
- Die obere Grenze bedeutet, den Spread zu shorten, die untere, den Spread zu kaufen.
- Regel 4 löst die Positionen auf, wenn der Spread zum Mittel zurückkehrt, statt anzunehmen, er laufe über das Mittel hinaus bis zu einem Extrem auf der gegenüberliegenden Seite.
- In Abbildung 2.5, Tafel b, erkennt die Turtle-Regel einen einzigen Trade mit 2 Dollar Gewinn. Die Popcorn-Regel, Ausstieg bei der Rückkehr zum Mittel, erkennt vier Trades mit zusammen 4 Dollar Gewinn und enthält Zeiten, in denen kein Kapital gebunden ist.
- Den Popcorn-Prozess mit dem Turtle Trade auszunutzen ist nicht effizient. Viele ausgearbeiteteren Modelle, für Paar-Spreads oder kompliziertere Funktionen von Preishistorien, beruhen auf der Rückkehr zum Mittel und nicht auf dem sinusförmigen Turtle-Prozess.
- Stochastische Resonanz, beschrieben in Kapitel 3, erlaubt eine wertvolle Änderung der Ausstiegsbedingung von Regel 4.
- Ein Spread, von dem die Rückkehr zum lokalen Mittel erwartet wird, kann weiter steigen, über den Punkt hinaus, an dem Stop-Loss-Grenzen den Ausstieg erzwingen.
- Die Reversions-Ausstiegsregel wird von Ausstieg bei Prognose null abgeändert zu einem Ausstieg ein wenig auf der anderen Seite der Nullprognose, von der aus die Wette eröffnet wurde.
- Dieses Wenig wird aus der Schwankungsspanne des Spreads in den jüngeren Episoden kalibriert, in denen er um das lokale Mittel irrte, bevor er ausbrach; GARCH, stochastische Volatilität oder andere Volatilitätsprognosen können dafür nützlich sein.
- Das Muster der Abweichungen zwischen Prognose und Ergebnis erlaubt reichere Reaktionen auf Verluste als ein pauschaler Stop in Form eines einfachen Prozentverlusts.
- Ein Stop-Loss als früher Ausstieg aus einer Wette, die nicht gemäß der Prognose läuft, soll Verluste kappen, ohne Gewinne zu begrenzen, und ändert damit die Nutzenfunktion: das Prognosemodell ist nur eines von mehreren Elementen.
- Drei archetypische Bahnen der kumulierten Rendite von Eröffnung bis Auflösung sind dauerhafter Gewinn, dauerhafter Verlust bis zur Streichung und die J-Kurve aus anfänglichem Verlust, Aufholung und Gewinn.
- Alle signalisierten Wetten werden gehalten, bis das Modell ein Ausstiegssignal erzeugt; die Wetten werden nicht neu gewichtet, und es wird keine Stop-Loss-Regel angewendet.
- Spreads, die sich verengen, führen zu Wettausstiegen, also zu Gewinnmitnahmen.
- Dauert der Verkauf lange genug, und bei einem großen Bestand ist das fast garantiert, vollendet sich der natürliche Handelszyklus der Spread-Strategie, und die neuen Trades steigen aus und schreiben die Verluste fest.
- Manche zuvor eröffneten Positionen enden auf ihrer natürlichen Dynamik, und das Modell wartet danach auf neue Einstiegsbedingungen.
- Statt beim Prognosewert 0 auszusteigen, wird ein Intervall um 0 bestimmt und auf ein stark günstiges Ergebnis gemäß der Rauschverteilung gewartet; der Eingang liegt bei a, der Ausgang bei b und nicht bei c.
- Ein kürzerer Lookback signalisiert den Ausstieg zu früh und schreibt den Verlust fest.
- Ein längerer Lookback erzeugt den Standardgewinn über eine verlängerte Dauer und damit eine viel niedrigere Rendite.
- Nirgendwo werden Gewinne beschleunigt; ohne Eingriff muss die Rendite sinken.
- In einem den ganzen Tag choppy Markt gehört zum Plan, Gewinne schneller mitzunehmen.
- Ein Trader stieg nicht aus, bevor hochvolumiges Weglaufen der überdehnten Long- oder Short-Seite sichtbar war.
- Derselbe Trader stockte auf Rücksetzern auf, solange diese Seite überdehnt blieb.
- Ein Ausstoppen am vorab gesetzten Niveau bei sehr günstigem Chance-Risiko und ein späterer Wiedereinstieg mit Gewinn gilt als positive Episode.
- Ausgestiegen wird am geplanten Stop oder am bezeichneten Gewinnziel.
- Das Ziel wird zu Beginn festgelegt.
- In choppy Märkten werden erfolgreiche Trades kürzer gehalten, um den Move zurück in die Range oder den Ausbruch zu nutzen, statt auf ferne Ziele zu warten.
- Läuft der Markt in die richtige Richtung, wird der ursprüngliche Plan bekräftigt: nichts hat sich geändert.
- Die Buchgewinne werden dabei nicht verbucht, und der erste Rücksetzer wird nicht genutzt, um einen verpassten besseren Ausstieg nachzuholen.
- Läuft der Trade gegen einen, werden die Verluste geschnitten. Mit der Menge wird nicht gestritten; das Urteil entscheidet nur, wann man geht.
- Der rationale Schritt ist, die Realität anzunehmen und den verlierenden Trade zu schließen, statt zu feilschen oder auf Vergebung zu hoffen.
- Lässt sich die Fassung nicht zurückgewinnen, werden alle Trades geschlossen und das Konto flach gestellt.
- Die Ausstiegsbedingungen stehen schriftlich fest, bevor die Position eröffnet wird. Bei offener Position darf der Plan nicht geändert werden.
- Ein disziplinierter Trader nimmt Gewinne an den Zielen und schneidet Verluste kurz ab. Vor dem Trade stehen Einstieg, Ziel und Stop fest.
- Triple Screen setzt Gewinnziele auf den langfristigen Charts und Stops auf der mittleren Zeitebene: Ziele auf der Woche und Stops auf dem Tag, beim Paar 25 und 5 Minuten das Ziel auf 25 Minuten und den Stop auf 5 Minuten.
- Beim Kauf eines Rücksetzers auf dem Tageschart ist die Wertzone des Wochencharts ein gutes Ziel.
- Triple Screen verlangt ziemlich enge Stops, weil in Richtung der Marktströmung gehandelt wird und verlierenden Trades wenig Raum bleibt: mit der Strömung gehen oder aussteigen.
- Ein kurzfristiger Momentum-Trader nimmt Gewinne, sobald eine der beiden Zeitebenen nach Blau verblasst.
- Schräge rote Pfeile zeigen blaue Balken nach einer Serie grüner Balken weit weg vom Wert. Die Bullen würgen ab; das ist die Zeit, Kasse zu machen und auf die nächste Kaufgelegenheit zu warten.
- Das Impulse-System hilft zu erkennen, wann ein Trend zu schwächeln beginnt, und legt einen Ausstieg nahe.
- Ein kurzfristiger Momentum-Trader schließt, sobald die Impulsfarbe die Traderichtung auch nur auf einer der beiden Zeitebenen nicht mehr stützt. Gewinne werden genommen, wenn das Kaufsignal verschwindet, ohne auf ein Verkaufssignal zu warten.
- Gewöhnlich dreht das tägliche MACD-Histogramm vor dem wöchentlichen. Tickt es in einem Aufwärtstrend nach unten, schwächt das Aufwärtsmomentum.
- Shorts werden gedeckt, sobald das Impulse-System auch nur auf einer Zeitebene aufhört, rot zu sein. Der dynamischste Teil des Rückgangs ist vorbei.
- Das System legt vorsichtige Einstiege und schnelle Ausstiege nahe. Anfänger springen hinein und brauchen sehr lange für den Ausstieg, in der Hoffnung, der Markt drehe zu ihren Gunsten.
- Ein Swing-Trader darf im Trade bleiben, wenn eine Zeitebene blau wird. Long und eine Zeitebene wird rot: verkaufen und an die Seitenlinie. Short und das System wird grün: die Short-Position decken.
- Eingestiegen wird, wenn ein Trendmuster entsteht, ausgestiegen, wenn es wieder im Chaos versinkt.
- Gewinnmitnahme liegt am Wert oder an der Kanallinie: bei steigendem Kanal an der oberen Linie, bei fallendem Kanal an der unteren Linie.
- Nach einem Stoß über die obere Linie und der Rückkehr zum Durchschnitt wird die Long-Position verkauft, wenn der Markt wieder die Oberseite des Kanals erreicht. Nach einem Bruch unter die untere Linie werden Shorts gedeckt, wenn die Preise zur unteren Kanallinie zurückkehren.
- Bei den ATR-Kanälen werden Long-Gewinne genommen, wenn die Preise nicht über plus 2 ATRs halten.
- Die Liste der Ausstiegstaktiken ist länger als die der Strategien. Ausgestiegen wird, weil das Ziel oder der Stop getroffen wurde, weil der Kurs die Value-Zone oder das Envelope erreicht, weil der Trade nirgendwohin läuft oder zu drehen beginnt. Zwei negative Ausstiege heißen, den Schmerz nicht auszuhalten oder einen Junk-Trade erst nach dem Einstieg zu erkennen.
- Auf dem Long-Tradebill ist das A-Ziel 30 Prozent der Höhe des Tageskanals, addiert zum Einstiegspreis.
- Der Soft-Stop bleibt im Kopf. Der harte oder katastrophale Stop ist die echte Order und darf auf dem Long-Tradebill nicht tiefer liegen als der Stop aus Abschnitt 3.
- Nach dem Einstieg werden drei Schritte abgehakt: den Stop legen, einen Tagebucheintrag anlegen und eine Gewinnmitnahme-Order platzieren.
- Die Nachschau geschlossener Trades zeigte zwei Ausstiegsprobleme. Die Stops waren etwas zu eng, und ein leicht höherer Risikobetrag verringerte die Whipsaws deutlich und brachte unterm Strich mehr. Kurzfristige Swing-Trades waren oft gut, größere Trends, die aus diesen Bewegungen entstanden, wurden oft verpasst; die Methoden wurden danach angepasst.
- Bei Micron wurde das Ziel 28 bis 32 nicht erreicht, bevor der Preis stoppte und umkehrte; nach dem Bruch der Aufwärtstrendlinie begründen leichtes Volumen und enge Preisspanne auf dem zweiten Rallyversuch nach 18 Dollar den Ausstieg.
- Überläuft der Preis ein Abwärtsziel, wird am Stop-Look-and-Listen-Punkt nicht automatisch gedeckt: bei 38 Dollar fehlten ein Stoppen des Abwärtstrends und ein Selling Climax, und der Short wurde erst acht Dollar tiefer bei Punkt C geschlossen.
- Counts sind nur Punkte zum Stoppen, Schauen und Hören und nie exakte Umkehrpunkte; der vertikale Linienchart zeigt die Aktion, wenn diese projizierten Punkte erreicht werden.
- Der langfristige Händler, der einen großen Trend oder langfristige Fundamentalwerte erfassen will, nutzt einen recht weiten Stop und will nicht ständig im Markt ein- und aussteigen. Er verdient nur an 30 bis 50 Prozent der Positionen und will Gewinne bis zum 20-Fachen des durchschnittlichen Risikos. Die Ausstiege sind auf diese großen Gewinne ausgelegt.
- Der kurzfristige Händler nutzt recht enge Stops. Er muss in mehr als 50 Prozent der Positionen richtig liegen, weil die Zeit für sehr große Belohnungen fehlt, und sucht kleine Verluste bei einem Chance-Risiko-Verhältnis von etwa 1.
- Möglich bleibt, in 50 bis 60 Prozent der Fälle zu verdienen, die Verluste minimal zu halten und einige wenige Trades mit großem Gewinn mitzunehmen.
- Trägt beim langfristigen System nicht genug von den großen Trades zum Erwartungswert bei, werden die Ausstiege so geändert, dass diese großen Trades erfasst werden.
- Beim Weg über große R-Multiples bleibt der anfängliche Stop stehen, auch wenn dadurch ein Gewinn entwischt, und die großen Gewinne werden mitgenommen, wenn sie kommen.
- Beobachtet wird, ob die großen Moves plötzlich und scharf oder allmählich enden, und daraus folgt, wie man aus ihnen aussteigen will.
- Donchians Kreuzung aus 5-Tage- und 20-Tage-Durchschnitt bestimmt Ein- und Ausstiegspunkte.
- Die vorhergesagten Hochs und Tiefs von VantagePoint setzen Ein- und Ausstiegspunkte und Stops.
- An einem prognostizierten Aufwärtstag stellt der Daytrader die Longposition intraday knapp unter dem vorhergesagten Hoch glatt. An einem Abwärtstag steigt er aus der Shortposition ein paar Ticks über dem vorhergesagten Tief aus.
- Trendfolge steigt aus, wenn der Trend vorbei ist oder das Signal sich als falsch erweist.
- Wer die Wahrscheinlichkeit hoher R-Multiples maximieren will und enge Stops mit einem 20-R-Ziel nutzt, muss Trailing Stops vermeiden oder sehr weit setzen. Die einzigen Ausstiege sind dann der anfängliche 1-R-Stop und das Gewinnziel.
- Ein Ausstieg, der mit mehreren Kontrakten einstiegt und dann portionsweise aussteigt, erzeugt große Verluste und kleine Gewinne und widerspricht der goldenen Regel.
- Kaufman nimmt Gewinn mit, wenn die Effizienz ein vorgegebenes Niveau überschreitet, zum Beispiel 0,8, weil ein hohes Effizienzverhältnis sich nicht halten lässt und gewöhnlich schnell fällt. Sein zweites Basissignal ist der Richtungswechsel des adaptiven Durchschnitts über eine Schwelle in die Gegenrichtung.
- Gallachers System ist ein Umkehrsystem und damit immer im Markt, nimmt aber nur Positionen in Richtung der Fundamentaldaten. Solange sich die Fundamentaldaten nicht stark ändern, wird ein Long nur auf einem 10-Tage-Tief geschlossen und nicht umgekehrt, ein Short nur auf einem 10-Tage-Hoch.
- Zur Strategiedefinition gehört die Lage von Stop-Loss und Take-Profit.
- Für jeden Trade muss genau feststehen, wo Einstieg, Stop-Loss und Take-Profit liegen.
- Der Plan beantwortet, ob aktiv gemanagt wird, ob und wo Teilgewinne genommen werden, ob und wie weit ein Trailing Stop läuft und ob Breakeven gilt.
- Bewegt sich der Markt gegen die Erwartungen, ist der einzige Instinkt, die Position zu verlassen.
- Gute Trader schließen die Position, wenn sie glauben, unrecht zu haben; große Trader drehen sie um.
- Nach einem verlorenen Trade wird nicht hinterhergejagt, und ein Trade wird nicht vorweggenommen.
- Im Tab „Normal Noise simple“ wird die Position gehalten, bis der Basiswert zum fairen Wert zurückkehrt.
- Einen perfekten Ausstieg gibt es ebenso wenig wie einen perfekten Einstieg; ausgestiegen wird nach den Bedingungen der Strategie.
- Der Take-Profit kann auf R im Verhältnis 2:1 zum Stop, auf einer Widerstandslinie, einer Fibonacci-Folge oder auf anderen Bedingungen beruhen.
- Geteilte Ziele auf dem 4-Stunden-Chart: der erste Gewinn an einer lokalen 4-Stunden-Widerstandslinie, der nächste vor einer Wochenlinie, der letzte vor einer sehr starken Monatslinie.
- Wegen exponentieller Anstiege von Krypto-Tokens, die es so im klassischen Aktienhandel nicht gibt, lässt der Autor fast immer 10 Prozent des ursprünglichen Einstiegs bis zu einer höheren Widerstandslinie laufen oder behält sie als Tokens; das schmälert den Gewinn wie eine Steuer. Gedacht ist das erst, wenn man bereits profitabel ist und diese Läufe vermisst.
- Eine frühe Exit-Bedingung oder Trade-Invalidierung liegt vor, wenn im Long ein Doppeltop oder eine starke Widerstandslinie erscheint oder der Trade zu lange läuft, ohne dass der Preis sich in eine Richtung bewegt.
- Im Forward-Test kann der Preis schon gelaufen sein, die Unterstützung weiter weg liegen und das Take-Profit dadurch höher ausfallen als im Plan; ist das eine Abwandlung, wird sie anders gekennzeichnet, damit ihre Ergebnisse nicht zur Originalstrategie zählen.
- Im Nur-Long-Beispiel von TradingView wird über strategy.exit geschlossen, wenn die Positionsgröße größer als null ist und der kurze Durchschnitt den langen nach unten kreuzt, mit Stop gleich Close.
- In Freqtrade hängt die Ausstiegsbedingung daran, dass der lange SMA den kurzen nach oben kreuzt, ohne die Verschiebung um eine Kerze, die der Einstieg verwendet.
- Im Code stehen minimal_roi von 0 auf 10,5, stoploss auf minus 1,0, trailing_stop auf False, process_only_new_candles auf False, use_exit_signal auf True, exit_profit_only auf False und ignore_roi_if_entry_signal auf False. Der Text sagt, minimal_roi, stoploss und trailing_stop würden nicht genutzt.
- Ausstiege sind Market Orders mit Time in Force GTC.
- Ausgestiegen wird, wenn MA 9 unter MA 21 kreuzt. Im Code kreuzt SMA 21 über SMA 9, und exit_long wird auf 1 gesetzt.
- Ein Volatilitätsausstieg ersetzt die Ausstiegsbedingung: nach Y Kerzen, sobald mindestens Z Prozent Gewinn erreicht sind, wenn das System X Prozent volatil ist.
- Am Anfang sind Indikatoren vorzuziehen, die Information über die Preisbewegung liefern, und keine Indikatoren, die Ein- und Ausstiegsorte vorgeben, bis ein Gefühl für die Bewegung da ist.
- Verschwindet das Einstiegssignal, der graue oder orange Pfeil und die graue oder grüne Fläche, gilt der Trade als gegen die Position gelaufen und wird geschlossen.
- Bei diesem Ausstieg war ein SL-Timeout von 300 Sekunden gesetzt.
- Läuft der Kurs danach doch in die erwartete Richtung, muss der Indikator nicht falsch sein: die Bedingungen können Verlustlagen ähnlich genug sein, dass schnelles Schließen besser ist.
- Sieht man SL-Hunting, lässt sich der Ausstieg mit einem SL-Timeout oder einem höher gezogenen Stop anpassen, oder das Ereignis bleibt Teil der Statistik, einschließlich der Fälle, in denen man davon profitiert.
- Viele abgelehnte Kerzen sind ein Grund zu schließen, und der Schluss kann auf dem Docht liegen.
- Ein verlierender Trade wird bevorzugt schnell verlassen, auch wenn dadurch mehr Gelegenheiten entgehen, und später zu einem besseren Preis wieder eröffnet.
- Ein Stop ist für ein Trendsystem in einem Trendmarkt wirksam und kann für einen nicht trendenden Markt oder ein Mean-Reversion-System ungeeignet sein.
- Gewinnmitnahme nützt einer Mean-Reversion- oder Kurzfriststrategie und ist in einem Trendmarkt oder bei langfristigem Vorgehen weniger wirksam.
- Zu Lernzwecken stehen in allen Trades dieses Buchs Stops; im eigenen Handel setzt der Autor sie nicht immer, und die Praxis gilt nicht in jeder Lage.
- Wird das Stop-Signal des Indikators verpasst, hier um 8 Uhr UTC, läuft der Trade weiter, bis der eigene Stop-Loss greift.
- Ohne weitere Bestätigung eines möglichen Rücksetzers außer dem Widerstand läuft ein Spike durch diese Linie, ohne dort zu reagieren.

## Risiken und Grenzen

- Jede Anlagestrategie hat Stop-Loss-Grenzen, ob selbst gesetzt, von der Risikoabteilung erzwungen oder durch einen Margin Call ausgelöst.
- Eine Strategie auf Positionen aufzubauen, die an der Börse ausgestoppt worden wären, ist unrealistisch.
- Die übliche Kalibrierung von Ein- und Ausstiegsparametern über historische Simulationen führt zu Backtest-Overfitting.
- Schoenberg und Corwin zeigen, dass auch der Ausstieg an zwei oder mehr Bollinger-Bändern im Backtest nie optimal ist.
- Nicht jede stationäre Reihe trägt, wenn die Halbwertszeit beispielsweise zehn Jahre lang ist.
- Ein Short-Einstiegssignal als Ausstieg bei Aktien ist nicht optimal, weil Aktienkurse sich nicht symmetrisch bewegen: Sie haben einen Aufwärtsdrall und steigen meist langsamer als sie fallen, sodass eine antizipierte Abwärtsbewegung oft zu einem frühen Ausstieg aus einem sonst sehr profitablen Trade führt.
- Da Swing-Trades den Wendepunkt antizipieren, läuft der Preis zwangsläufig manchmal weiter und wird zu einer neuen Trendbewegung; dann steht man genau auf der falschen Seite.
- Eine Geschichte aus vielen kleinen Verlusten und gelegentlichem sehr großem Gewinn kann den aufsummierten großen Verlust vor dem großen Gewinn verschweigen; das Spiel bleibt unsicher, nur die Regeln sind andere.
- Die Frage, wann eine Katastrophenbewegung vorbei ist, ist nicht mit dem Erfolg beantwortet, den der Autor in anderen Bereichen der Statistical-Arbitrage-Modellierung erreicht hat.
- Für Modellierung und Vorschrift der Handelsregel bleibt an dieser Stelle viel Raum zur Verbesserung.
- Traditionelle Durchschnittssysteme steigen oft mehrere Tage nach der Richtungsänderung aus, geben Gewinne zurück und können Gewinner in Verlierer drehen.
- SHIELD markiert den Stop nur auf dem Chart und verkauft bei Treffer nicht von Hand, sondern behandelt die Position als Investment; alternativ holt ein Take-Profit bei 0 Prozent den Einsatz heraus. In beiden Fällen wird der Trade im Journal als Verlust gebucht. Die Investment-Variante bindet Kapital und kann am Beginn eines Bärenmarktes über Jahre entwertete Coins hinterlassen.
- Bedingungen werden am Kerzenschluss berechnet, sodass Ausstiege, die live auslösen würden, im Skript fehlen können.
- Trades auf höheren Timeframes dauern länger, binden Kapital und können bei plötzlichen Marktereignissen ausgestoppt werden, auch mit guter Strategie.

## Beispiele

- Im GLD-GDX-Spread wird jede Position geschlossen, wenn der Betrag des Z-Scores höchstens 1 ist, der Spread also innerhalb einer Standardabweichung um sein Trainingsmittel liegt.
- Mit Einstieg bei 1 und Ausstieg bei 0,5 Standardabweichungen steigt die Sharpe Ratio im Training von etwa 2,3 auf 2,9 und im Test von etwa 1,5 auf 2,1. Dieser Satz ist damit besser.
- Oft verschlechtert eine auf dem Training optimierte Schwelle das Testset. Dann zählt ein auf beiden Mengen gutes Paar, nicht unbedingt das auf dem Training beste.
- Beim Short in Discovery Communications (DISCA) hieß die Strategie „fading an extreme“ und die Ausstiegstaktik „started turning“. Die Nachschau zwei Monate später bestätigte beide Entscheidungen. Die Lehre: beim nächsten gleichen Muster einsteigen.
- Beim Kauf von Molycorp (MCP) hieß die Strategie „pullback to value“. Am Folgetag wurde mit kleinem Gewinn verkauft. Die Nachschau zeigte, dass die Wiederaufnahme des Bärentrends verpasst wurde; der kleine Gewinn war richtig, ein großer Trade wurde übersehen. Die Lehre: geschlossene Trades noch etwa eine Woche beobachten und bereit sein, wieder einzusteigen oder umzukehren.
- O’Neils grundlegende Gewinnregel nimmt 20 Prozent Gewinn mit, sobald er erreicht ist. Bei einem Stop von etwa 8 Prozent ist das ein 2,5-R-Gewinn und damit ein Ziel. Er mildert die Regel mit 36 weiteren Verkaufsregeln und acht weiteren Regeln, wann eine Aktie zu halten ist.
- Der Besucher aus Australien hatte nur Einstiege erforscht. Der Autor verlangte mindestens ebenso viel Zeit für Gewinnausstiege wie für den Einstieg und mindestens ebenso viel, eher mehr, für das Position Sizing.
- Beim Listing einer neuen Münze auf Binance kaufte der Autor nach dem ersten Dump-Loch und verkaufte bei 20 Prozent und mehr.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 175–178 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-012-p175-p178|S. 175–178]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-002-p020-p039|S. 20–39]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 210–225 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-012-p210-p225|S. 210–225]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 202–214 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-014-p202-p214|S. 202–214]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The New Trading For a Living.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-004-p058-p077|S. 58–77]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-019-p343-p362|S. 343–362]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 134–153 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-008-p134-p153|S. 134–153]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 1–20 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-001-p001-p020|S. 1–20]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-002-p020-p039|S. 20–39]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 39–40 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-003-p039-p040|S. 39–40]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 419–438 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-023-p419-p438|S. 419–438]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 373–392 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-022-p373-p392|S. 373–392]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 255 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-040-p255-p255|S. 255]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 285 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-049-p285-p285|S. 285]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 172–191 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-010-p172-p191|S. 172–191]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 210–229 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-012-p210-p229|S. 210–229]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 267–286 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-015-p267-p286|S. 267–286]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 286–305 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-016-p286-p305|S. 286–305]]

## Verwandte Themen
