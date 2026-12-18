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

# Market Impact


## Kurzdefinition

- Market Impact ist der positive Zusammenhang zwischen Preisänderung und Orderflow-Ungleichgewicht.
- Market Impact ist die Wirkung der eigenen Order auf die Marktpreise und kann bei wenig liquiden Titeln einen großen Teil der gesamten Transaktionskosten ausmachen.

## Kernaussagen

- Eine einzelne Order über einen ganzen großen Block am Hoch drückt den Preis und schmälert den Verkaufsgewinn.
- Kauf in großem Volumen hebt den Preis gegen den Käufer. Verkauf in großem Volumen drückt ihn gegen den Verkäufer.
- In einem illiquiden Titel oder einer illiquiden Währung tritt diese Gegenbewegung sehr schnell ein.
- Die zweite Modellgeneration untersucht, welchen Einfluss Volumen auf Preise hat; Beispiele sind Kyle (1985) und Amihud (2002).
- Diese Modelle achten auf signiertes Volumen und auf das Orderflow-Ungleichgewicht.
- In Kyles Modell erfasst λ den Preiseinfluss und wird über Δpt = λ (bt Vt) + εt auf dem signierten Volumen geschätzt.
- Amihud (2002) misst die tägliche Preisreaktion, die mit einem Dollar Handelsvolumen einhergeht, und nutzt sie als Proxy des Preiseinflusses.
- Eine genannte Umsetzung setzt den Betrag der logarithmischen Bar-Rendite gleich λ mal der Summe des Dollarvolumens der Trades in diesem Bar, plus einem Fehlerterm.
- Hasbrouck (2009) schätzt den Preiseinflusskoeffizienten auf Trade-and-Quote-Daten mit einem Gibbs-Sampler bayesianisch.
- Die Regression erklärt die Log-Preisänderung durch die Summe der vorzeichenbehafteten Quadratwurzeln des Dollarvolumens.
- Das so geschätzte λi nähert die effektiven Handelskosten an.
- Tägliche Amihud-Lambdas weisen eine hohe Rangkorrelation zu Intraday-Schätzungen des effektiven Spreads auf.
- Der Autor hält die t-Werte dieser mikrostrukturellen Schätzungen für informativer als die Mittelwerte, weil sie mit der Standardabweichung des Schätzfehlers skalieren.
- Eine Bewegung des SPX um 1 Prozent erzwingt nach Cheng und Madhavan (2009) Käufe oder Verkäufe im Umfang von etwa 17 Prozent des Market-on-Close-Volumens und hat damit signifikanten, momentum-erzeugenden Market Impact.
- Das Rebalancing gehebelter ETFs nahe dem Schluss erzeugt Momentum im Marktwert des Portfolios und in den Basiswerten.
- Momentum Ignition legt eine große Buy-Limit-Order auf den Best Bid, um Kaufdruck vorzutäuschen und andere zum Kauf am Ask zu bewegen.
- Zum Slippage gehört neben dem Bid-Ask-Spread der Betrag, um den die Order des Anlegers den Marktpreis schiebt, nach oben beim Kauf und nach unten beim Verkauf.
- Das Platzieren oder Ausführen einer Order kann das Verhalten der anderen Marktteilnehmer ändern, sodass der Gewinn einer Hochfrequenzstrategie selbst mit dem historischen Gesamtorderbuch von diesen Reaktionen abhängt.
- Wer große Größen handelt, verringert den Market Impact von Ein- und Ausstieg, wenn die Position schrittweise auf- und abgebaut wird.
- Cheng und Madhavan schätzen, dass eine Bewegung des SPX um 1 Prozent Käufe oder Verkäufe von etwa 17 Prozent des Market-on-Close-Volumens erzwingt und damit erheblichen, momentumtreibenden Market Impact hat.
- Das Rebalancing eines dreifach gehebelten ETF wie DRN mit über hundert Millionen Dollar Eigenkapital nahe dem Schluss verkauft bei negativer Portfoliorendite die Komponenten und kauft bei positiver.
- Ende Januar 2009 lag das AUM aller gehebelten ETFs, Long und Short, bei 19 Milliarden Dollar.
- High-Frequency-Händler können nahe einer Unterstützung künstlichen Verkaufsdruck erzeugen, indem sie große Verkaufsorders legen, um den nächsten Tick nach unten zu treiben.
- Große institutionelle Orders werden nicht mehr als ein Block ausgeführt, sondern in winzige Child Orders zerlegt und über den Tag sowie verschiedene Plätze ausgeführt.
- Eine aktuellere Analyse des Intraday-Rebalancing stammt von Rodier, Haryanto, Shum und Hejazi, 2012.
- Das CAPM setzt keine Transaktionskosten voraus, also weder Kommission noch Geld-Brief-Spanne, und dass jede Long- oder Short-Position in jeder Größe den Marktpreis nicht beeinflusst.
- In beliebiger Größe zu handeln, ohne einen Fußabdruck im Markt zu hinterlassen, ist für ein großes Institut nur ein Wunsch und eine der zwei Schlüsselannahmen, an denen das CAPM scheitert.
- Diese Preisannahme gehört zu den Annahmen, die der Realität offenkundig widersprechen.
- Am 19. Oktober 1987 fiel der Dow Jones Industrial Average um 22,6 Prozent, der größte prozentuale Tagesverlust der Geschichte, ohne erkennbare Nachrichten; eine intensive Suche fand keinen überzeugenden Auslöser.
- Cutler et al. (1991) untersuchen die 50 größten eintägigen Aktienkursbewegungen in den USA nach dem Zweiten Weltkrieg und finden, dass viele auf Tage ohne wesentliche Ankündigungen fielen.
- Roll (1984) argumentiert, Wetternachrichten müssten wegen der extremen geografischen Konzentration der US-Orangensaftproduktion und des sehr stabilen Geschmacks den größten Teil der Future-Bewegung erklären, findet aber nur einen relativ kleinen Anteil.
- Roll (1988) erklärt die Renditevariation großer Aktien durch aggregierte ökonomische Einflüsse, gleichzeitige Branchenrenditen und öffentliche firmenspezifische Nachrichten und findet ein durchschnittliches adjustiertes Bestimmtheitsmaß von nur 0,35 bei Monatsdaten und 0,2 bei Tagesdaten.
- Die Ankündigungstagesrenditen von Aufnahmen in den S&P 500 sind mit dem Wachstum der Indexfonds scharf gestiegen, bis auf durchschnittlich nahezu 5 Prozent (Wurgler und Zhuravskaya 1999).
- Ein größerer Nachfrageschock, gemessen am Indexgewicht und am voraussichtlich von Indexfonds gekauften Anteil, geht mit einer größeren Ankündigungsrendite einher, im Widerspruch zu perfekter Arbitrage.
- Der Preiseinfluss bleibt, weil Ersatzportfolios selbst historisch schwer mehr als 25 Prozent der Varianz der aufgenommenen Aktie teilen.
- In weniger als vollkommen liquiden Märkten kann der Preiseinfluss von Trades sehr groß werden.
- Aktienpreise reagieren auf uninformierte Verschiebungen der Nachfrage, und stärker, wenn die Substitute weniger vollkommen sind. Aktien, deren Renditen schwerer zu replizieren sind, haben am Ankündigungstag der Indexaufnahme größere Renditen (Abbildung 2.4, Wurgler und Zhuravskaya 1999).
- Abbildung 2.3 trennt, nach Ausschluss der extremen zwei Risikquartile, 96 Indexaufnahmen am Median der Dollargröße des Nachfrageschocks der Indexfonds in eine Gruppe mit großem und eine mit kleinem Schock und zeigt die mittleren kumulierten abnormalen Renditen gegenüber dem wertgewichteten CRSP-Markt.
- Die Block-Discount-Hypothese beruht darauf, dass Nachfragekurven von Aktien deutlich fallen können, sodass der Erlös aus der Liquidation eines großen Blocks unter dem Preis der marginalen Aktie liegt, mit dem der Nettoinventarwert gerechnet wird.
- Im voll investierten Gleichgewicht fällt der Preis mehr als eins zu eins mit dem Noise-Trader-Schock: die Ableitung des Preises der zweiten Periode nach dem Schock ist kleiner als minus 1, und die zweite Ableitung ist negativ. Je höher die Bindung der Mittel an die Performance, desto größer ist der Preisrückgang je Einheit des Schocks.
- Diese Ableitung misst die Resilienz des Marktes, null bei Effizienz und minus 1, wenn es keine performanceabhängige Arbitrage gibt und die Preise eins zu eins mit dem Schock fallen. Unter performanceabhängiger Arbitrage verlieren die Märkte in extremen Lagen die Resilienz, und die Arbitrageure halten die kleinsten Positionen, wenn die Preise am weitesten von den Fundamentalwerten entfernt sind.
- Fire Sales drücken den Preis bei konstant gehaltenem Noise-Trader-Schock noch weiter unter den Fundamentalwert, weil die besten Käufer kapitalknapp sind und externes Kapital nicht leicht kommt (Shleifer und Vishny 1992, Stein 1996, Pulvino 1998).
- Im Beispiel mit Sicherheiten, die von 100 auf 90 Dollar fallen, hat die Bank keinen Anreiz, über 80 Dollar zu verkaufen, weil nur die Schuld von 80 Dollar ihr zusteht. Die Verwertung kann den Transaktionswert bis auf 80 Dollar drücken.
- Kennt die Bank Bestände und eine bevorstehende unfreiwillige Liquidation, hat sie einen Anreiz, diese Titel leerzuverkaufen und bei der Liquidation billiger zurückzukaufen, möglicherweise vom Fonds selbst. Das drückt die Preise und beschleunigt die Liquidation.
- Warther (1995) zeigt, dass Zu- und Abflüsse von Publikumsfonds die gleichzeitigen Renditen der Titel beeinflussen, die diese Fonds halten.
- Bei dünn gehandelten Verliereraktien können schon kleine Trades den Preis verändern und einen höheren Kaufpreis oder einen niedrigeren Verkaufspreis erzeugen.
- Mehrere Studien schließen, dass Blocktransaktionen die Preise beeinflussen.
- Zum Preiseinfluss gehören neben Ausführungsgebühren und Bid-Ask-Spreads die Preisänderungen, die der eigene Handel auslöst; ein vollständiger Test berücksichtigt sie, bevor er über eine Strategie urteilt.
- Große Summen lassen sich nicht augenblicklich zwischen Aktien- und Anleihenmarkt umschichten, ohne die Märkte zu bewegen und erhebliche Transaktionskosten zu verursachen.
- Käufe von Small-Cap-Indexfonds treiben die Kurse nach oben, Verkäufe bei Rückgaben drücken sie nach unten. Window Dressing verschärft Kursbewegungen in beide Richtungen.
- Wollen alle eine Reverse Conversion, also das billigere Synthetikum kaufen und den teureren Future verkaufen, entsteht Aufwärtsdruck auf den Call, Abwärtsdruck auf den Put und Abwärtsdruck auf den Future. Steigt nur der Call auf 5,50, gilt 5,50 − 1,50 = 104,00 − 100. Fällt nur der Put auf 1,25, gilt 5,25 − 1,25 = 104,00 − 100. Fällt nur der Future auf 103,75, gilt 5,25 − 1,50 = 103,75 − 100. Am Ende muss C − P = F − X gelten. Der Ausgangsunterschied 3,75 gegen 4,00 ist ohne Transaktionskosten ein Arbitragegewinn von 0,25, wenn alle Geschäfte zu diesen Preisen zustande kommen.
- Erfahrene Händler kennen die Put-Call-Parität, deshalb sind Preisungleichgewichte sehr kurzlebig. Tun alle dasselbe, werden die Preise schnell ins Gleichgewicht gedrückt. Ungleichgewichte der synthetischen Beziehung sind gewöhnlich klein und dauern selten länger als ein paar Sekunden.
- Große Market-on-Close-Orders aus der Indexarbitrage verursachten gegen Geschäftsschluss am letzten Handelstag unerwartete Kurssprünge der Indexaktien und störten den normalen Handel.
- Die meisten Indizes werden aus dem letzten Trade jeder Aktie gerechnet. Dieser letzte Kurs muss den Handel nicht treffen. Beispiel: Geld-Brief 43,10–43,30, letzter Trade 300 Stück zu 43,30, davor 2.400 zu 43,15 und 1.800 zu 43,10.
- Manche Börsen setzen deshalb einen volumengewichteten Durchschnittspreis über eine festgelegte Spanne vor dem Schluss. In dem Beispiel ist der Schlusskurs (300 × 43,30 + 2.400 × 43,15 + 1.800 × 43,10) / (300 + 2.400 + 1.800) = 43,14, und dieser Wert geht in den Index.
- Ist eine Indexaktie ausgesetzt, bleibt der Index auf dem letzten Trade stehen, der vom erwarteten Wiedereröffnungskurs stark abweichen kann. Beispiel: Index 1.425,50, letzter Trade 63,00, Indikation 67,50 bis 68,00, Gewicht 2,5 Prozent. Mit 67,75 wird der Index auf 1.425,50 × [1 + 0,025 × (67,75 – 63,00) / 63,00] = 1.428,19 geschätzt.
- Kennt der Händler den Indexeffekt je Aktienpunkt, hier 0,57, lautet dieselbe Schätzung 1.425,50 + (4,75 × 0,57) = 1.428,21.
- Eine Aktie wird am häufigsten ausgesetzt, wenn wichtige Unternehmensnachrichten anstehen. Die Börse will den Anlegern Zeit geben, die Information aufzunehmen.
- Die prozentuale Indexänderung aus einer Aktie ist die prozentuale Aktienänderung mal dem Gewicht der Aktie, gleich ob der Index preis-, kapitalisierungs- oder gleichgewichtet ist. Der neue Indexstand ist der alte mal (1 + Summe aus prozentualer Änderung der Aktie i mal ihrem Gewicht).
- In einem sehr dünnen Markt muss der Käufer deutlich über dem letzten Preis bieten und der Verkäufer deutlich darunter verlangen.
- Eine Aktie mit nur 100.000 Stück in Publikumsbesitz, die jährlich nur 10 Prozent der ausgegebenen und ausstehenden Aktien umschlägt, also 10.000 Aktien, kann von Abschluss zu Abschluss erhebliche Preissprünge zeigen. Kein einzelner Käufer oder Verkäufer kann dabei mehr als wenige Stücke auf einmal umsetzen, ohne den Preis zu bewegen.
- In einem vollkommen wettbewerblichen Markt kann kein einzelner Käufer oder Verkäufer den Preis beeinflussen. Die Wertpapiermärkte erfüllen das für manche Papiere und für andere nicht.
- Verkaufeten viele Anleger zugleich auf Margin, trieb ihr gemeinsamer Verkauf den Markt stärker nach unten, als er sonst gefallen wäre. 1929 erzeugte das Unterschreiten der Margin-Grenzen weitere Verkäufe und weitere Rückgänge; Thompson, Williams und Findlay (2003, S. 22) führen darauf den Crash vom 29. Oktober zurück.
- Leerverkauf kann Abwärtsbewegungen der Kurse verstärken. Der Securities Exchange Act von 1934 erlaubt der SEC, dafür Regeln zu setzen.
- Die Emissionsbank setzt den Preis einer Neuemission nach Marktbedingungen, Kursen vergleichbarer Papiere und den eigenen Vertriebskosten. Beim Firm Commitment garantiert das Konsortium diesen Preis, bei Best Efforts verkaufen die Banken nur als Agenten.
- Im Primärmarkt, besonders bei jungen Firmen, fördern die Usancen der Emissionsbanken die Effizienz nicht. Ein nie gehandeltes Papier ist sehr schwer zu bepreisen, und nach der Erstemission steigen viele Aktien stark.
- Beim wöchentlichen Angebot an Treasury Bills über mehrere Milliarden Dollar sollte ein Geschäft über mehrere Millionen den Markt kaum verrücken.
- Länger laufende Emissionen sind kleiner. Wer am Markt 10 Millionen Dollar einer Unternehmensanleihe von 200 Millionen erwerben will, muss den Preis unter Umständen deutlich hinaufbieten, um die Order zu füllen.
- Am Kapitalmarkt ist die Preisänderung aufeinanderfolgender Geschäfte in der Regel größer als am Geldmarkt.
- Ratings mildern den Preiseinfluss in dünnen Märkten. Wer statt einer einzelnen Emission 10 Millionen Dollar Aa-gerateter Industrieanleihen mit Fälligkeit in 10 bis 15 Jahren sucht, erhält mehrere verschiedene Papiere zu einem deutlich angemesseneren Preis.
- Große Fonds können wesentliche Beträge einer aussichtsreichen Emission nicht erwerben, ohne den Marktpreis zu beeinflussen, außer sie bauen die Position über die Zeit auf.
- Eine große Position in einem dünn gehandelten Titel lässt sich nicht leicht auflösen, ohne den Preis zu beeinflussen.
- Deshalb steigt die Rendite eines großen Fonds nicht wesentlich, selbst wenn die Aktien kleiner Firmen den Markt deutlich schlagen, weil diese Titel nur einen kleinen Prozentsatz des Fondsvermögens ausmachen.
- Der Akt der Liquidation selbst bewegt den Preis gegen den Händler, der eine Long-Position veräußert oder eine Short-Position glattstellt.
- Der Preiseinfluss des Handels einer bestimmten Menge eines Wertpapiers zu einem gegebenen Zeitpunkt ist schwer zu messen und hängt von der Marktstimmung und von der Verteilung der ökonomischen Information unter den Anlegern ab.
- In illiquiden Märkten schließen Händler die Position allmählich, um den Preiseinfluss ihrer Transaktionen zu minimieren.
- Für große Positionen und illiquide Instrumente können die Kosten der Liquidation erheblich sein, insbesondere wenn schnell geschlossen werden muss.
- Ein Markt, in dem ein Handelsversuch einen großen Einfluss auf den Preis hat, wird illiquide genannt.
- In illiquiden Märkten schließen Händler eine Position schrittweise über die Zeit, um den Preiseinfluss ihrer Transaktionen klein zu halten.
- Der Zeittakt dieser Liquidation hängt davon ab, wie groß die zu schließende Position relativ zum Markt ist.
- Ein großes Stück lässt sich nicht abschließen, ohne die Preise der Ausführung zu verschieben.
- Schon das bloße Anzeigen eines Bids für eine große Aktienzahl kann die Preise heben, bevor auch nur eine Aktie gekauft wurde.
- Die Schätzung aus halbem durchschnittlichem Bid-Ask-Spread plus Kommission gilt, solange die Ordergröße nicht viel größer ist als die durchschnittliche Größe von Best Bid und Best Offer.
- Zur Begrenzung des Market Impact wird die Stückzahl der Order an die Liquidität gebunden. Als Faustregel überschreitet jede Order 1 Prozent des durchschnittlichen Tagesvolumens nicht.
- Eine zweite Begrenzung skaliert die Ordergröße mit der Marktkapitalisierung. Linear zu skalieren ist ungeeignet, weil Marktkapitalisierungen über mehrere Größenordnungen reichen, von einigen zehn Millionen bis zu Hunderten von Milliarden.
- Linear wäre das Kapitalgewicht der größten Large Cap etwa das 10.000-Fache der kleinsten Small Cap. Für den Diversifikationsnutzen soll das Verhältnis bei erfüllter Volumengrenze nicht über etwa 10 liegen. Ein Gewicht proportional zur vierten Wurzel der Marktkapitalisierung leistet das.
- Institutionelle Händler zerlegen eine große Order in viele kleinere und führen sie über die Zeit aus. Das senkt den Market Impact und erzeugt Slippage, die Differenz zwischen dem Preis, der das Signal auslöst, und dem durchschnittlichen Ausführungspreis der ganzen Order. Weil die Ausführung dauert, kann diese Slippage groß sein.
- Dieses Zerlegen taugt für Privathändler gewöhnlich nicht, weil ihre Ordergröße den Market Impact selten so groß macht, dass das Mittel nötig wäre.
- Ändern sich die Gewinnerwartungen, kann Momentum entstehen, weil Anleger eine große Order schrittweise ausführen, um den Market Impact zu begrenzen. Zusammen mit dem allmählichen Bekanntwerden der Quartalszahlen führt das zum Post-Earnings-Announcement Drift.
- Neben der langsamen Diffusion von Information erzeugt die schrittweise Ausführung einer großen Order Momentum, aus Liquiditätsbedarf oder aus privaten Anlageentscheidungen eines großen Investors.
- Diese Ursache erklärt wahrscheinlich mehr Fälle von kurzfristigem Momentum als jede andere.
- Mit den ausgefeilteren Ausführungsalgorithmen der großen Broker wird es zunehmend schwerer zu erkennen, ob hinter dem beobachteten Momentum eine große Order steht.
- Mit Milliarden wird man selbst zum Nachfrager von Liquidität und muss für diese Liquidität zahlen.
- Um diese Kosten zu minimieren, müssen die Positionen notwendig lange gehalten werden.
- Diese langen Bestände sind makroökonomischen Regimewechseln ausgesetzt, die dem Portfolio großen Schaden zufügen können.
- Manchmal erzeugen besondere und vorübergehende Ursachen, die nur die Nachfrage oder nur das Angebot treffen, die Preisabweichung.
- Folgen immer mehr Leute demselben Chartsystem, erhalten sie das Kaufsignal etwa gleichzeitig, und die konkurrierenden Käufe treiben den von der Gruppe gezahlten Durchschnittspreis nach oben. Verkauft die größere Gruppe gleichzeitig, um einen Verlust zu kappen oder einen Gewinn zu schützen, sinkt der erzielte Durchschnittspreis.
- Das Beispiel prognostiziert für IBM eine annualisierte Rendite von 10 Prozent über die nächste Woche und möchte für 10 Millionen Dollar kaufen. Eine Nachfrage dieser Größe wird gewöhnlich nicht zum aktuellen Briefkurs gefüllt; sehr wahrscheinlich steigt der Brief, während die Nachfrage gefüllt wird. Das ist Market Impact.
- Market Impact entsteht bei den meisten Geschäften, unabhängig von der Größe, weil der Markt zwischen der Prognose zum zuletzt verfügbaren Preis und der späteren Platzierung und Füllung nicht stillsteht.
- Ohne echte Handelshistorie lässt sich Market Impact nicht abschätzen. Auch mit Historie bleibt es eine Schätzung eines unsicheren Ereignisses. Kapitel 10 behandelt neuere Entwicklungen mit kritischen Folgen für die Statistical Arbitrage.
- Eine gute Schätzung des wahrscheinlich erzielbaren Fill-Preises erlaubt dem Handelssystem, potenziell unprofitable Trades aus der Portfoliooptimierung zu filtern. Die Bedeutung ist groß.
- In der Prognosefunktion steckt Market Impact nur oberflächlich. Stillschweigend wird angenommen, die Aktien ließen sich sofort zum aktuellen Preis handeln.
- Dass sich Preise mit und gegen den gewünschten Trade im Mittel über viele Tage ausgleichen, gilt ebenfalls nur oberflächlich. Die eigene Teilnahme ist im Modellbau nicht enthalten: eine Kauforder erhöht die Nachfrage und zieht den Preis nach oben, eine Verkaufsorder das Gegenteil. Der eigene Handel führt eine Kraft gegen einen selbst ein.
- Die Prognosen sind deshalb eigentlich nur gültig, solange nicht nach ihnen gehandelt und am Markt teilgenommen wird.
- Die Information, dass die Prognosen gehandelt werden, in den Modellbau aufzunehmen, ist zu schwierig; gleichbedeutend fehlen die nötigen Daten. Kapitel 10 beschreibt, was derzeit für wenige schon routinemäßig möglich ist. Der pragmatische Weg ist eine Prognose, die gilt, wenn man passiver Beobachter bleibt, und danach eine Anpassung für die eigene Teilnahme.
- Market Impact ist eine Funktion dessen, was gehandelt wird. Mit c als aktuellem Portfolio erweitert sich die Zielfunktion um den Term minus Market Impact von (p minus c).
- Die funktionale Form von Market Impact ist für die meisten Teilnehmer ein ungelöstes Forschungsproblem, wegen unzureichender Daten, typischerweise nur die eigenen Orders und Fills, und in manchen Fällen wegen fehlender Motivation.
- Market Impact ist in der Prognosefunktion nur oberflächlich enthalten: das Modell unterstellt, die Aktien ließen sich sofort zum aktuellen Preis handeln, und die eigene Marktteilnahme geht in den Modellbau nicht ein.
- Eine eigene Kauforder erhöht die Nachfrage und zieht den Preis nach oben, eine Verkaufsorder wirkt entgegengesetzt; der eigene Handel führt damit eine Kraft gegen die eigene Prognose ein.
- Die Prognosen gelten deshalb nur, solange man sie nicht handelt; dass sich günstige und ungünstige Preisbewegungen über viele Tage ausmitteln, ist ebenfalls nur oberflächlich richtig.
- Die Information, dass die Prognosen gehandelt werden, in den Modellbau aufzunehmen, gilt als zu schwierig, auch weil die nötigen Daten fehlen; der Behelf ist eine Prognose für den passiven Beobachter und danach eine Anpassung für die aktive Teilnahme.
- Market Impact ist eine Funktion dessen, was gehandelt werden soll: in der Zielfunktion steht er als Term in der Differenz aus neuem Portfolio p und aktuellem Portfolio c, neben den bisherigen Strafternen.
- Die funktionale Form ist für die meisten Teilnehmer ein ungelöstes Forschungsproblem, weil die Daten typischerweise auf die eigenen Orders und Fills beschränkt sind und teils die Motivation fehlt.
- Morgan Stanley und andere Broker bauten Handelswerkzeuge mit Modellen, die den Market Impact als Funktion von Ordergröße und Tageszeit prognostizieren, moderiert durch das aktienspezifische tägliche Handelsvolumen.
- Institutionelle Manager begannen, Trades direkt zu arbeiten, statt sie einem Block-Desk zu übergeben, und senkten nach eigener Aussage Courtage und Slippage-Kosten dramatisch.
- Soweit Blockhandel Dispersion zwischen den Aktien erzeugt, verkleinert die Verlagerung zu kleineren Trades mit größerer Slippage-Kontrolle die Menge der Reversionsgelegenheiten.
- Der Pfizer-Glaxo-Spread bewegt sich bei einem Kapitalzufluss in Pharmaaktien um einen kleineren Betrag als unter dem Blocktrade-Ansatz.
- Der Anfang der 2000er bei Morgan Stanley entstandene algorithmische Handel hat die Gelegenheiten des klassischen Pair Trading systematisch zerstört.
- Die angebotenen Werkzeuge sollten nicht systematisch Slippage erzeugen.
- Ein großer Teil des Orderflows von Institutionen und Hedgefonds wird elektronisch im Haus gegeneinander aufgerechnet.
- Liegt der Warrantpreis plus Ausübungspreis unter dem Aktienpreis, hebt der Kauf der Warrants den Warrantpreis und der Leerverkauf der Aktie senkt den Aktienpreis, bis Warrantpreis plus Ausübungspreis wieder über dem Aktienpreis liegt.
- Das Modell berücksichtigt, dass die eigene Einsatzgröße die Quoten verändert; Isaacs 1953 ist das erste Modell mit diesem Merkmal, beschränkt auf Sieg-Wetten, mit linearem Nutzen und geschlossener Lösung.
- Der Einfluss auf die Quoten ist in Exhibition Park viel größer als in Santa Anita, deshalb sind die Einsätze dort viel kleiner; selbst dort übersteigen etwa 10 Prozent der Einsätze 1.000 Dollar.
- Wer mehr auf ein Pferd setzt, erhöht dessen zustandsabhängigen Preis und senkt die Auszahlung je Dollar gegenüber den anderen Pferden.
- Thrall zeigt im Isaacs-Modell: Gibt es positive Gewinne und kennt jeder neue Investor alle früheren Einsätze, werden die Gewinne geteilt und gehen im Grenzwert gegen null; für das Place-und-Show-Modell ist ein ähnliches Ergebnis wahrscheinlich.
- Im britischen Place-Pool kann die Auszahlung einer 1-Pfund-Wette bei großem Einsatz auf ein Pferd bis auf 1 Pfund fallen.
- Die größeren Pools in Santa Anita machen positive Gewinne schon bei niedrigeren Schwellen der erwarteten Rendite möglich.
- Der Erwartungswert je Dollar ist am ersten Dollar gemessen und fällt mit großen eigenen Einsätzen, weil diese die Quote bewegen.
- Größere Pools verkleinern diesen Einfluss, höheres Vermögen vergrößert den gesetzten Betrag.
- In Santa Anita liegt der durchschnittliche Systemeinsatz bei etwa 7 Prozent des Pools, und die Quote reagiert wenig.
- Bei einer Coupled Entry geht im Fall eines Doppelerfolgs der beiden Pferde der gesamte Place-Pool nach Take und Breakage an diese Place-Scheine, deshalb ist die Auszahlung dann hoch.
- Die Änderung des optimalen Einsatzes mit Q wurde am exakten nichtlinearen Programm über Q von 0,809 bis 0,859 geschätzt und ist in diesem Bereich unabhängig vom Niveau von Q.
- Die britische Kelly-Formel unterstellt kleine Einsätze, die die Quote kaum verändern, und maximiert dann den erwarteten Logarithmus des Vermögens in geschlossener Form.
- Grauer und Hakansson nehmen an, dass der Investor die Preise nicht beeinflusst.
- Sobald in England der Place-Anteil eines Pferdes die Mindestauszahlung auslöst, verändert zusätzliches Geld auf diesem Pferd die Auszahlung nicht mehr über 1 Pfund je Pfund hinaus, und weiteres Setzen zahlt sich nicht aus.
- Am Kentucky Derby bestimmt der bereits liegende Show-Einsatz auf Sunny's Halo, wie viel Systemkapital den Erwartungswert je Dollar noch auf 1,10, 1,06 oder 1,02 senken kann: 19.323, 41.175 und 68.409 Dollar.
- Beeinflusst die Größe der eigenen Wetten die Quoten, also die Preise, sind die optimalen Einsätze abhängig und müssen diese Preiswirkung berücksichtigen.
- Beeinflussen die Einsätze die Quoten nicht und sind zwei Wetten unabhängig, lässt sich der optimale Einsatz analytisch angeben.
- Ab drei Wetten, deren Größe die Quoten beeinflusst, ist ein nichtkonvexes nichtlineares Programm zu lösen.
- Ein einzelner großer Operator oder Investor kann oft nicht in einer einzigen Session 25.000 bis 100.000 Aktien kaufen, ohne den Preis zu stark zu heben. Er verteilt die Linie deshalb auf Tage, Wochen oder Monate.
- Indem er große Mengen anbietet, drückt er den Preis auf die Unterkante seiner Spanne und veranlasst Floor-Trader und andere, Longs zu verkaufen oder short zu gehen, weil die Aktie schwach aussieht.
- Bei diesem Druck kann er 10.000 Stück verkaufen und 20.000 kaufen und bleibt mit 10.000 Stück an den tieferen Preisen long. Der eigene Verkauf ist das Mittel, den Preis gegen die anderen und zugunsten der eigenen Linie zu bewegen.
- 50.000 Stück wären für Interessen in einer wichtigen Aktie eine kleine Menge. In einem weniger wichtigen Papier hätte ein solches Volumen eine deutliche Wirkung. Die Mengen sind Illustration.
- Verkaufsorders über eine große Zahl von Brokern erzeugen den Anschein schwerer Liquidation und lassen die Aktie sehr schwach aussehen, während er akkumuliert.
- In einem Asset mit sehr geringem Volumen kann eine große Institution den Preis mit relativer Leichtigkeit bewegen; liquide Assets machen einen solchen Einzeleinfluss unwahrscheinlicher und dienen als Schutz vor Manipulation.
- Große Market Orders bewegen den Preis durch mehrere Niveaus nach oben oder unten, wenn auf einem einzelnen Niveau nicht genug Volumen liegt, um die nötige Liquidität zu finden; das tritt vor allem in Phasen höherer Volatilität auf und erzeugt Slippage.
- Ab einer bestimmten Größe verändert der Market Impact den Preis deutlich gegenüber dem Quote, der beim Beginn des Hedges sichtbar war. Der Blick auf den aktuellen Markt genügt nicht. Ähnlich der Heisenbergschen Unschärfe verändert die eigene Order den Markt.
- Die Tiefe sieht meist etwa V-förmig aus: die kumulierte Größe von Bids und Offers gegen den Abstand vom aktuellen Preis, Tabelle 6.2 und Abbildung 6.9. Merrill Lynch am 24. August 2007, 9:13 CST: 1.000 Stück kaufen erschiene zu einem Schnitt von 75,475, 200 zu 75,44, 500 zu 75,45 und 300 zu 75,54. Oft wird besser gefüllt, weil nur ruhende Limits sichtbar sind, weil kleinere Blöcke neue Verkaufsorders anziehen und weil Dark Liquidity und Icebergs Größe verbergen.
- Diese Form der Impact-Analyse wurde zuerst bei Merrill Lynch vorgeschlagen (Gatheral 2001).
- Der Market Impact F(n) ist die Änderung des logarithmischen Mid-Preises durch einen Trade von n Aktien. Δ ln S ist die Summe von Vorzeichen von n_i mal F vom Betrag von n_i. Gleichung 6.16.
- Trades liegen nicht in festen Abständen. In einer konzeptionellen Handelszeit, die in der Wirklichkeit nie bekannt ist, ist die Zahl der Trades je Intervall Poisson-verteilt mit konstantem λ. Belebte Aktien haben schnelle Handelszeit, ruhige langsame. E[N_Δt] = Var[N_Δt] = λ Δt.
- Mehrere Forscher finden, dass der Impact mit der Wurzel der Trade-Größe skaliert (Hasbrouck 1991; Madhavan und Smidt 1991; BARRA 1997): F(n) = α mal Wurzel aus n.
- Damit ist Var[Δ ln S] = α² µ Δt, µ die je Einheit Handelszeit gehandelten Aktien. Hebt man den Zeitwechsel auf, gilt σ²_t = α² µ_t. Der Impact-Parameter ist α = σ_t / Wurzel aus µ_t. Zu schätzen bleibt das Volumen je Zeiteinheit, die Volatilität ist bekannt.
- Der Zusammenhang von Volumen und Volatilität ist vielfach bestätigt (Clark 1973; Tauchen und Pitts 1983; Karpoff 1987). Offen ist, ob Volumen die Volatilität verursacht oder umgekehrt, und ob Handelszeit in Trade-Zahl oder in Stückvolumen gemessen wird. Hier sind diese Wahlen äquivalent.
- Stärken: einfach zu verstehen und zu schätzen, mehr Aktivität heißt weniger Impact, keine Daten auf Einzelticket-Ebene nötig. Wie BSM lässt sich das Modell je Markt mit einem Vorfaktor tunen. DAX-Aktien können glatter sein als FTSE-Aktien. Merrill Lynch hatte solche Vorfaktoren, geschätzt durch Befragung der eigenen Händler. Sie werden nicht angegeben, weil sie vermutlich veraltet sind. Der Autor meint, kann aber nicht beweisen, dass sie eher die Haltung einzelner Händler spiegeln als eine fundamentale Eigenschaft des jeweiligen Markts.
- Short-Gamma-Hedger, die am neuen Hoch den Offer zahlen, schieben das Hoch durch ihren eigenen Impact weiter nach oben. Verkäufer treffen den Bid, etwas tiefer. Der kumulierte Impact des Kreuzens der Spanne gibt langen und kurzen Positionen verschiedene Volatilitäten.
- Gleichung 6.22 schätzt den Market Impact als Alpha gleich Volatilität geteilt durch die Wurzel aus der je Zeiteinheit gehandelten Aktienzahl. Gebraucht werden eine Volatilitätsschätzung und dieses Volumen.
- Gleichung 6.21 schreibt die Renditevarianz als Alpha quadrat mal die Aktienzahl je Einheit tatsächlicher Zeit.
- Das Modell ist einfach zu verstehen und zu schätzen. Es passt zur Intuition, dass mehr Aktivität in einer Aktie den eigenen Impact senkt. Einzeltransaktionen werden nicht gebraucht.
- Es dient als Rahmen wie Black-Scholes-Merton und die Hedging-Modelle aus Kapitel 1 und wird je Markt mit einem Vorfaktor skaliert. DAX-Aktien können glatter sein als FTSE-Aktien.
- Große Institute meiden den öffentlichen Markt, weil sie dort schwer eine Gegenpartei finden, möglicherweise einen schlechteren Preis erhalten und Front Running durch Hochfrequenzalgorithmen ausgesetzt sind; der Dark Pool vermeidet diesen negativen Einfluss.
- Dark-Pool-Transaktionen haben keinen unmittelbaren Einfluss auf die Preisbildung, weil sie nicht durch Angebot und Nachfrage des öffentlichen Marktes bestimmt werden.
- Studien zufolge reagieren die Akteure der öffentlichen Märkte auf den Bericht ausgeführter Dark-Pool-Orders, sobald er erscheint, und können die Analyse der Interaktion bis zu diesem Zeitpunkt erheblich verändern.
- Bietet der Eigentümer des Marktes den endgültigen Preis und ist er zugleich die Gegenpartei, ist der Retail-Trader der Gefahr ausgesetzt, dass die Preisbewegungen manipuliert werden.
- Bei einem Market Maker mit Dealing Desk öffnet die Möglichkeit, die Gegenseite der Kundengeschäfte zu übernehmen, einen Interessenkonflikt: Gewinnt der Kunde, verliert der Broker, und umgekehrt.
- Die Markttiefe, das Gesamtvolumen der Limit-Orders im Buch, misst, ob der Markt große Market Orders aufnehmen kann, ohne den Tokenpreis wesentlich zu bewegen.
- Eine Iceberg-Order zerlegt eine sehr große Summe in wiederholte kleinere Limits desselben Werts, damit der Markt nicht beeinflusst wird.
- TWAP verteilt die Order über die Zeit, damit eine große Summe die Liquidität nicht zerstört und ein schlechter Kauf durch die Mittelung der Einstiege vermieden wird.
- Eine Wallet-to-Wallet-Transaktion außerhalb des Buchs, etwa der Verkauf eines NFT-Marktplatzes samt Tokens, bewegt den Buchpreis nicht; die öffentliche Ankündigung des Verkaufs würde ihn belasten, die Ankündigung einer Übernahme kann den Impact mindern oder bullisch drehen.

## Funktionsweise

- Deshalb erledigen die Insider Kauf und Verkauf nicht in einer Session, sondern über zwei, drei oder vier Sessions.
- Dieselbe Gegenbewegung zwingt auch Distribution, Selling Climax und Buying Climax, sich über einen Zeitraum zu erstrecken.
- High-Frequency-Händler können nahe einer Unterstützung große Sell Orders legen, um den nächsten Tick nach unten zu treiben.
- Große institutionelle Orders, die früher als Block Trades liefen, werden in winzige Child Orders zerlegt, über Handelsplätze verteilt und über den Tag ausgeführt.
- Wer ein großes Bid für Flipping hält, kann an die Flipper verkaufen und den Bid-Preis nach unten drücken.
- Kauf oder Verkauf eines Wertpapiers verursacht Transaktionskosten, die den zu investierenden Betrag verringern. In der Portfolioselektion wurde das ignoriert, weil die Kosten unabhängig davon anfallen, was gekauft wird. Bei der Revision gilt das nicht.
- Die Werkzeuge enthalten Modelle, die den Market Impact als Funktion von Ordergröße und Tageszeit prognostizieren, moderiert durch das aktienspezifische tägliche Handelsvolumen.
- In 60 Handelstagen von XYZ reichen die einzelnen Kauf- und Verkaufstransaktionen von 100 bis 100.000 Aktien, und die Ausführungsinformation aller Orders ist aufgezeichnet.
- Trägt man die Ordergröße gegen die Preisänderung vom Orderpreis oder vom Marktpreis zur Orderzeit bis zum durchschnittlichen Ausführungspreis ab, zeigt sich eine deutliche Beziehung und viel Variation.
- Ein Teil der Variation verschwindet, wenn jeder Tag nach dem Gesamtvolumen der Aktie an diesem Tag skaliert wird.
- Orders bis zur Sichtbarkeitsschwelle haben an Tagen mit großem Volumen weniger Impact.
- Eine mathematische Kurve oder ein statistisches Modell auf den Daten von Ordergröße und Market Impact beantwortet, wie viel der Kauf von 10.000 Aktien XYZ kostet.
- Kauf- und Verkaufsantworten können sich unterscheiden und davon abhängen, ob die Aktie an dem Tag steigt oder fällt.
- Die Aufteilung der 60 Tage in Aufwärts- und Abwärtstage beleuchtet diesen Unterschied.
- Formal könnte ein umschließendes Modell eine Indikatorvariable für Auf- oder Abwärtstag enthalten und die Signifikanz des geschätzten Koeffizienten testen.
- Wegen zweifelhafter Unabhängigkeit und anderer Bedingungen für die Gültigkeit solcher Tests ist es besser, Prognosemodelle für die vereinten Daten und für Auf- und Abwärtstage getrennt zu bauen und die Prognosen zu vergleichen.
- Ein Nachteil getrennter Modelle ist, dass Interaktionseffekte zwischen Volumen, Auf- oder Abwärtstag und Kauf oder Verkauf nicht geschätzt werden können.
- Wer Verständnis sucht, lässt damit eine ernste Lücke, weil Interaktionen Feinheiten zeigen, die eine Analyse Faktor für Faktor oft nicht einmal andeutet; wer eine brauchbare Prognose sucht, wiegt die Lücke praktisch weniger schwer, je nach Art der Interaktionen.
- Die Tageszeit ist für die Schätzung des Market Impact ebenfalls signifikant, weil sie dem Muster des kumulierten Handelsvolumens folgt.
- Eine Order im langsamen, dünner gehandelten Teil des Tages verlangt mehr Geduld bei gegebenem Slippage-Limit oder die Bereitschaft, das Limit zu erhöhen.
- Die Daten lassen sich in Körbe für langsame und nicht langsame Tagesabschnitte schneiden oder in Halbstundenstücke, und für jeden Korb wird ein eigenes Modell geschätzt.
- Fruchtbare Verfeinerungen sind, die Parameter über die Zeitscheiben mit einer glatten Funktion zu modellieren, und Klassifikationsverfahren wie Regressionsbäume, um natürliche Gruppen zu finden.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Wird die große Buy-Limit-Order beim Flipping gefüllt, kann der anschließende Verkauf mit Verlust erfolgen.
- Eine aktuellere Impact-Analyse zum Rebalancing gehebelter ETFs stammt von Rodier, Haryanto, Shum und Hejazi (2012).
- Die Regulation NMS im Juli 2007 trug zum drastischen Rückgang der durchschnittlichen Trade-Größen und zum Verschwinden des NYSE-Blocktrades bei.
- Hätten die Aktien perfekte Substitute, voraussichtlich andere Titel derselben Branche, müssten diese Bestimmtheitsmaße nach Kontrolle der firmenspezifischen Nachrichten nahe bei eins liegen; sie liegen weit darunter. Die verfügbaren Substitute sind weit von perfekt entfernt, und andere Schocks als Nachrichten bewegen die Kurse.
- Die Aufnahme in den S&P 500, die voraussichtlich keine Information über die Firma vermittelt, ging 1976 bis 1996 mit einem durchschnittlichen Kursanstieg von 3,5 Prozent einher; Nachfrageverschiebungen bewegen die Kurse, und Arbitrage beseitigt diesen Einfluss nicht.
- Anleger nutzen die Preiswirkung von Blocktransaktionen nicht aus, weil sie dafür sehr oft handeln müssten und Transaktionskosten anfallen; ein Parkett-Specialist kann schnell, oft und zu keinen oder sehr niedrigen Kosten handeln.
- Eine Strategie, die in sehr kleine Firmen investiert, kann auf dem Papier Überschussrenditen erzeugen, die in der Praxis nicht bestehen, weil der Preiseinfluss erheblich ist.
- Bei dünnem Handel können schon kleine Orders den Kaufpreis heben oder den Verkaufspreis drücken.
- Wird eine einzigartige, hochprofitable Strategie über ein Proprietary-Konto gehandelt, kann die Firma sie erkennen und mit viel eigenem Kapital nachhandeln. Die Strategie erleidet dann mit der Zeit höhere Market-Impact-Kosten.
- Im Retail-Konto ist das Risiko, dass die Strategie bekannt wird, klein oder null, besonders wenn der Broker keine eigene Proprietary-Einheit hat. Bei der Proprietary-Firma können Manager profitable Strategien leicht nachhandeln.
- Wer eine solche Strategie gefunden hat, bevorzugt deshalb oft ein Retail-Konto.
- Merrill Lynch hatte eine Liste solcher Vorfaktoren. Sie wird nicht angegeben, weil sie wahrscheinlich veraltet ist und durch Befragen von Händlern geschätzt wurde. Sie spiegelt vermutlich die Haltung einzelner Händler ebenso wie eine fundamentale Markteigenschaft. An dieser Stelle kann ein aufmerksamer Händler die Gesamtperformance spürbar ändern.
- Das Modell lässt nicht zu, dass Verkäufe einen anderen Market Impact haben als Käufe.
- Das Modell berücksichtigt das Inventar des Market Makers nicht. In der Praxis hat dieses Inventar einen großen Einfluss auf den Impact einer bestimmten Order.

## Beispiele

- Nick Leeson konnte die Positionen, die Barings zu Fall brachten, nicht auflösen, ohne den Markt gegen den eigenen Kauf und Verkauf zu bewegen.
- Die Histogramme von Kyles, Amihuds und Hasbroucks Lambdas sind auf E-mini-S&P-500-Futures geschätzt.
- Die mittleren abnormalen Ankündigungsrenditen, Überschuss über die wertgewichtete CRSP-Marktrendite, steigen von 2,32 Prozent 1976 bis 1980 über 2,70 Prozent 1981 bis 1985 und 4,25 Prozent 1986 bis 1990 auf 4,87 Prozent 1991 bis 1996; der Anteil positiver Werte steigt von 85 auf 100 Prozent.
- Am 24. Oktober 1989 entschied der Computer von Renaissance Investment Management, rund 1 Milliarde Dollar aus US-Schatzwechseln in den Aktienmarkt zu schwenken. In praktisch jeder der sechzig gekauften Aktien kam es zu einem starken Kursanstieg.
- Elf der zwanzig größten prozentualen Gewinner an der NYSE an diesem Tag waren Renaissance-Ziele. Die Aktien stiegen nicht wegen der Geschäftsgrundlagen, sondern weil der Computer darauf bestand, Aktien im Wert von 1 Milliarde Dollar bis 16 Uhr zu erwerben.
- Die Broker waren angewiesen, so zu kaufen, dass der Durchschnittskaufpreis jeder Aktie unter dem Tagesschluss lag. Ein Broker mit dieser Auflage drängt spät am Tag in den Markt und macht den Schlusskurs leicht zum Tageshoch.
- Am 19. Oktober 1987 trieb der Verkauf der Portfolio-Versicherer die Aktienindex-Futures bis zu 10 Prozent unter die Aktienkurse. Arbitrageure kauften die Futures und verkauften die Aktien, und dieser Verkauf trieb die Aktienkurse noch tiefer.
- Aktien, die in den S&P 500 aufgenommen werden, schlugen den Markt nach Barron's in der ersten Woche nach der Aufnahme um fast 4 Prozent. Bei Blockbuster stieg die Marktkapitalisierung am Aufnahmetag um über 155 Millionen Dollar oder 9,1 Prozent, ohne fundamentale Änderung.
- IRN im S&P 600 SmallCap hatte ein Dreimonats-Durchschnittsvolumen von etwa 51.000 und einen Schluss von 4,45 Dollar. 1 Prozent sind 510 Aktien im Wert von 2.269 Dollar.
- Große Beträge der United States Liberty 4¼s waren im Krieg aus patriotischen Gründen gekauft und mit Bankkrediten finanziert worden. Der allgemeine Wunsch, diese Kredite 1921 bis 1922 abzulösen, löste starke Verkäufe aus und drückte den Kurs. Dieser besondere Verkaufsdruck etablierte für die Liberty Bonds eine niedrigere Preisbasis als für erstklassige Eisenbahnanleihen, die in der Sicherheit schwächer und steuerlich stärker benachteiligt waren.
- Im September 1920 notierten die United States Liberty Fourth 4¼s, fällig 1938, bei 84½ mit 5,64 Prozent Rendite, ohne Anrechnung der Steuerbefreiung, und die Union Pacific First 4s, fällig 1947, bei 80 mit 5,42 Prozent. Die Lage bot einen Tausch aus den alten Eisenbahnanleihen in die Liberty Bonds.
- Wenig später erschien eine weniger ausgeprägte Abweichung zwischen diesen Liberty Bonds und den United States Victory 4¾s, fällig 1923.
- Beim unlogischen Preisverhältnis der Interborough-Rapid-Transit-5s und -7s im Jahr 1933 kaufte ein erheblicher Sinkfonds die 5s und nicht die 7s und trug so dazu bei, den Preis der 5s übermäßig anzuheben.
- Sind bis 11:30 Uhr 4 Millionen Aktien gehandelt und das typischerweise 30 Prozent des Tages, bis 14 Uhr aber 40 Prozent, werden in den nächsten 90 Minuten 1,3 Millionen Aktien erwartet; 100.000 Stück sollten dann nicht viel kosten.
- Bei Log-Nutzen und 10.000 Dollar Startvermögen entfallen in Santa Anita 14 Place-Wetten auf 11.932 Dollar und 77 Show-Wetten auf 104.142 Dollar, zusammen 116.074 Dollar; bei Show liegen 57,1 Prozent der Wetten und 85,3 Prozent der Dollar über 1.001 Dollar.
- In Exhibition Park sind es 17 Place-Wetten über 4.954 Dollar und 94 Show-Wetten über 33.507 Dollar, zusammen 38.461 Dollar; bei Show liegen 9,7 Prozent der Wetten und 39,5 Prozent der Dollar über 1.001 Dollar.
- Die Show-Wette auf Sunny's Halo von 52 Dollar bei 1.000 Dollar Vermögen ist die um Q korrigierte Optima; ohne Korrektur wären es 48 Dollar.

## Unterschiedliche Quellenpositionen

- Hasbrouck empfiehlt wie der Großteil der Literatur 5-Minuten-Time-Bars für die Tick-Stichprobe.
- Stochastische Stichproben, die mit der Marktaktivität synchronisiert sind, können nach dem Text bessere Ergebnisse liefern als die empfohlenen 5-Minuten-Time-Bars.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- A Complete Guide to Volume Price Analysis.pdf, S. 58–77 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 438–457 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-024-p438-p457|S. 438–457]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 58–77 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-004-p058-p077|S. 58–77]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 96–115 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-006-p096-p115|S. 96–115]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-007-p115-p134|S. 115–134]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 58–77 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-004-p058-p077|S. 58–77]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 286–305 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-016-p286-p305|S. 286–305]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 457–476 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-025-p457-p476|S. 457–476]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 20–39 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-002-p020-p039|S. 20–39]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 77–96 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-005-p077-p096|S. 77–96]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 495–514 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-027-p495-p514|S. 495–514]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-003-p039-p058|S. 39–58]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 179–198 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-013-p179-p198|S. 179–198]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 742–761 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-040-p742-p761|S. 742–761]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-004-p058-p077|S. 58–77]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-012-p210-p229|S. 210–229]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-005-p077-p096|S. 77–96]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-006-p096-p115|S. 96–115]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 127–130 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-010-p127-p130|S. 127–130]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 115–134 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-007-p115-p134|S. 115–134]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
