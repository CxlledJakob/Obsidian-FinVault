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

# Transaktionskostenmodell


## Kurzdefinition

- Im ETF-Trick bestehen die Transaktionskosten aus einem Kostensatz je Dollar Umsatz, den daraus berechneten Rebalancing- und Spread-Kosten sowie ansetzbaren Margin- und Finanzierungskosten.
- Die Transaktionskosten eines Assets sind die mit einem horizonspezifischen Faktor skalierte Quadratwurzel aus der absoluten Änderung seiner Kapitalallokation.

## Kernaussagen

- Tau i ist der Kostensatz für einen Dollar Umsatz in Instrument i.
- Im Beispiel beträgt dieser Satz einen Basispunkt.
- Die Rebalancing-Kosten werden nicht in den Investitionswert K eingebettet.
- Im Code lassen sich diese Kosten als negative Dividende behandeln.
- Kauf oder Verkauf einer Einheit des virtuellen ETF wird mit den Kosten belastet, die dem Kreuzen seines Bid-Ask-Spreads entsprechen.
- Transaktionskostenfunktionen sind nicht notwendig linear.
- Nichtlineare Kosten kann die Strategie anhand der angegebenen Größen simulieren.
- Die Carry-Variable kann neben Dividende oder Kupon auch Marginkosten oder Finanzierungskosten belasten.
- Die Serie eines investierten Dollars berücksichtigt den Implementation Shortfall.
- Die Kostenfunktion τ[ω] darf jede funktionale Form annehmen.
- Die als Beispiel verwendete Form ist ohne Beschränkung der Allgemeinheit die Summe der mit cn,h skalierten Quadratwurzeln der absoluten Allokationsänderungen.
- Im ersten Horizont ist τ1 die Summe von cn,1 mal der Quadratwurzel aus dem absoluten Abstand zwischen ωn,1 und der Anfangsallokation ω*n.
- Ab dem zweiten Horizont ist τh die Summe von cn,h mal der Quadratwurzel aus dem absoluten Abstand zwischen ωn,h und ωn,h−1.
- τ[ω] ist ein Vektor der Länge H.
- Der Vektor Ch = {cn,h} bestimmt die relativen Transaktionskosten der Assets und ändert sich mit dem Horizont h.
- Die erwarteten Investmentrenditen sind r = diag[μ′ω] − τ[ω].
- Die Kosten sind unstetig, ändern sich mit h und sind in r eingebettet.
- Eine Lösung wird auch bei unstetigen Kostenfunktionen gefunden, ohne analytische Eigenschaften der Zielfunktion zu verwenden.
- In den Beispiel-Backtest-Codes sind keine Transaktionskosten enthalten, obwohl sie für einen aussagekräftigen Backtest entscheidend sind.
- Die Transaktionskosten von Forex sind stark venue-abhängig, weil die Bid-Ask-Spreads desselben Währungspaars zwischen den Plätzen erheblich variieren, und sie müssen im Backtest berücksichtigt werden.
- Hard to borrow kann beim Leerverkauf heißen, dass der Leerverkäufer dem Aktienverleiher Zinsen zahlt, statt wie im Normalfall Zinsen zu erhalten.
- Die Dezimalisierung der US-Aktienpreise verengte die Bid-Ask-Spreads drastisch, sodass Pair-Trader, die wie Market Maker agieren, auch geringere Market-Making-Gewinne erzielen (Serge, 2008).
- Handelskosten im Regeltest umfassen Brokerprovisionen und Slippage.
- Slippage kommt vom Bid-Ask-Spread und davon, dass die Order den Preis beim Kauf nach oben und beim Verkauf nach unten schiebt.
- Sollen Regeln als eigenständige Strategien verglichen werden, sind die Kosten anzusetzen, weil häufige Umkehrsignale höhere Kosten verursachen als seltene Signale.
- Dient der Test nur der Suche nach prognosestarken Signalen, können Kosten den Wert einer häufig umkehrenden Regel verdecken.
- In den Studien dieses Buches wurden keine Handelskosten angesetzt, weil das Ziel Regeln mit Prognosekraft waren und nicht Regeln für den eigenständigen Handel.
- Je häufiger eine Strategie handelt, desto stärker drücken die Transaktionskosten die Profitabilität.
- Zu den Kosten gehören die Brokerkommission, der Bid-Ask-Spread als Liquiditätskosten bei Marktpreisen, Opportunitätskosten nicht ausgeführter Limit Orders, Market Impact bei großem Volumen und Slippage aus der Verzögerung zwischen Senden und Ausführung.
- Market Impact kann bei wenig liquiden Titeln einen großen Teil der Gesamtkosten ausmachen; schon das Anzeigen eines großen Bids kann die Preise heben, bevor eine Aktie gekauft ist.
- Slippage aus der Ausführungsverzögerung ist im Schnitt Kosten; ist sie im Schnitt ein Gewinn, sollte die Order absichtlich um einige Sekunden später gesendet werden.
- Die Kosten lassen sich schätzen als die Hälfte des durchschnittlichen Bid-Ask-Spreads plus Kommission, wenn die Order nicht viel größer ist als die durchschnittliche Größe von Best Bid und Best Offer.
- Keine Backtest-Performance ist realistisch ohne Transaktionskosten. Eine Strategie mit hoher Sharpe Ratio vor Kosten kann nach Kosten sehr unprofitabel werden.
- Die in Kapitel 2 behandelten Kostenarten sind Kommission, Liquiditätskosten, Opportunitätskosten, Market Impact und Slippage.
- Viele Händler wählen den Broker oder die Proprietary-Firma nur nach der Kommission. Die Kommission ist wichtig, weil eine Strategie mit kleiner Rendite durch hohe Kommissionen unprofitabel werden kann. Sie ist aber nur ein Teil der gesamten Transaktionskosten und manchmal ein kleiner Teil.
- Ausführungsgeschwindigkeit und Zugang zu Dark-Pool-Liquidität gehen ebenfalls in die Transaktionskosten ein.
- Ein besserer Ausführungskurs kann höhere Kommissionen mehr als ausgleichen. Der Vergleich der tatsächlichen Ausführungskosten gelingt kaum ohne gleichzeitigen Handel bei mehreren Brokern.
- Als die Volatilität in manchen Branchen sank, der Versorgersektor nach Gatev und anderen, wurden Regeln auf der rohen Standardabweichung unbrauchbar, weil die erwartete Rendite eines Trades unter die Transaktionskosten fiel.
- Eine Untergrenze für die Mindestrendite der Trades behob das und lieferte in späteren Jahren ein wertvolles Werkzeug des Risikomanagements.
- Eine gute Schätzung des wahrscheinlich erzielbaren Fill-Preises erlaubt es, potenziell unprofitable Trades aus der Portfoliooptimierung zu filtern.
- Market Impact entsteht bei den meisten Geschäften unabhängig von der Größe, weil der Markt zwischen Prognose und Füllung nicht stillsteht, und ist eine Funktion der Umschichtung vom aktuellen Portfolio c zum Zielportfolio p.
- Die Zielfunktion zieht diesen Kostenblock ab: p′f minus Market Impact von (p minus c) minus k p′Σp minus die Lagrange-Terme der Faktorexposures.
- Die funktionale Form von Market Impact ist für die meisten Teilnehmer ungelöst, weil die Daten typischerweise auf die eigenen Orders und Fills beschränkt sind und die Motivation manchmal fehlt.
- Im Beispiel steigt der Brief von IBM sehr wahrscheinlich, während eine Kaufnachfrage von 10 Millionen Dollar gefüllt wird, obwohl die Prognose 10 Prozent annualisiert über die nächste Woche lautet. Ohne Handelshistorie ist die Einwirkung nicht zu messen, mit Historie bleibt sie eine Schätzung.
- Die eigene Order ist in der passiven Prognose nicht enthalten: ein Kauf erhöht die Nachfrage und zieht den Preis gegen den Käufer. Die Prognose wird deshalb für einen passiven Beobachter gebaut und danach um die eigene Teilnahme korrigiert.
- Die Beispiele zum universellen Portfolio ignorieren Handelskosten.
- In der Praxis würde nicht täglich gehandelt, sondern nur, wenn der Zuwachs von W größer ist als der Logarithmus der normierten Transaktionskosten.
- Im Margin-Beispiel werden die Kredite täglich zu 6 Prozent Jahreszins verrechnet, mit r = 0,000233 je Tag. Der gehebelte Preisrelativ ist 2x minus 1 minus r.
- Dempster, Evstigneev und Schenk-Hoppe untersuchen, wie Transaktionskosten das volatilitätsinduzierte Wachstum von Fixed-Mix-Strategien verändern.
- Wachstum bleibt erhalten, wenn die Transaktionskosten hinreichend klein sind. Der Vergleich mit Buy and Hold braucht keine Nutzenannahme; die Renditen werden als stationär vorausgesetzt.
- Im Binomialbeispiel ist der risikolose Titel kostenfrei. Kauf und Verkauf des riskanten Titels kosten einen proportionalen Satz ε von 0 einschließlich bis unter 1.
- Nach einem Anstieg wird riskantes Volumen im aktuellen Wert A verkauft, mit v + (1−ε)A = vu − A, also A = v(u−1)/(2−ε). Der Erlös, der der Kasse zufließt, ist (1−ε)A.
- Nach einem Rückgang wird Volumen gekauft, wofür die Kasse (1+ε)B benötigt. Aus v − (1+ε)B = v/u + B folgt −B = v(1/u − 1)/(2+ε).
- Der Portfoliowert wird jede Periode mit einer Zufallsgröße multipliziert, die die Werte g′ = 1 + (1+ε)/(2+ε)·(1/u − 1) und g″ = 1 + (1−ε)/(2−ε)·(u − 1) jeweils mit Wahrscheinlichkeit 1/2 annimmt.
- Die asymptotische Wachstumsrate ist (1/2) ln φ(ε, u), wobei φ das Produkt dieser beiden Faktoren ist. Sie ist positiv genau dann, wenn 0 ≤ ε < (u−1)/(u+1). Diese Schwelle heißt ε*(u).
- Die Volatilität des riskanten Titels ist ln u. Bei festem positivem ε und kleiner Volatilität schneidet die Strategie schlechter ab als jedes Einzelasset. Die Wachstumsrate ist minimal bei u*(ε) = (1−ε)^{−1/2}(1+ε)^{1/2} und strebt für u gegen unendlich gegen unendlich.
- Die theoretischen Wachstumsbefunde bleiben unter hinreichend kleinen proportionalen Transaktionskosten gültig. Ob die Kosten in realen Märkten klein genug sind, ist nur empirisch zu entscheiden.
- Wird jede Periode rebalanciert, tritt volatilitätsinduziertes Wachstum in diesem Beispiel genau für Kostensätze unterhalb von ε*(u) auf.
- Q ist der Rückzahlungsanteil und 1 minus Q der Track Take; die Sieg-Auszahlung je Dollar auf Pferd i ist W mal Q geteilt durch Wi, wenn i gewinnt, und sonst null.
- Der Track Take liegt im Mittel bei etwa 18 Prozent; Santa Anita zahlt in der Zufallswett-Rechnung 82,5 Prozent zurück, Exhibition Park 81,9 Prozent.
- Auszahlungen auf 2-Dollar-Wetten werden auf die nächsten 0,10 Dollar abgerundet.
- Die Place-Auszahlung je Dollar ist 1 plus (P mal Q minus Pi minus Pj) geteilt durch (2 mal Pj), wenn i und j die ersten beiden sind, und sonst null; nach Rückzahlung der Einsätze wird der verbleibende Place-Pool gleichmäßig auf die Place-Wetter dieser beiden Pferde verteilt.
- Die Show-Auszahlung ist analog 1 plus (S mal Q minus Si minus Sj minus Sk) geteilt durch (3 mal Sk), wenn das Pferd unter den ersten drei ist.
- In Nordamerika hängt die Place- und Show-Auszahlung von der Zahl der Gewinnscheine auf jedem Qualifikanten ab, weil der Nettogewinn nach Rückzahlung der Einsätze gleichmäßig geteilt wird.
- In Großbritannien wird der gesamte Pool nach dem Take in einen, zwei, drei oder vier gleiche Teile geteilt, je nachdem ob höchstens vier, fünf bis sieben, acht bis fünfzehn oder sechzehn und mehr Pferde starten; es gibt dort Place und keine Show-Wette, und Buchmacher bieten feste Quoten neben dem Totalisator.
- Bei der Mindestauszahlung sind Arbitragen möglich, für die USA nach Hausch und Ziemba 1990 und für Großbritannien und andere Orte nach Jackson und Waldron 2003.
- Im Minus-Pool liegt der Take unter 1 minus Q, weil eine gewinnende 2-Dollar-Wette mindestens 2,10 Dollar zahlen muss.
- Die Place-Auszahlung eines Pferdes hängt davon ab, welches andere Pferd mit ihm ins Ziel kommt, und sie ist unabhängig davon, ob es selbst Erster oder Zweiter wird; der Wetter hofft, dass ein Longshot und kein Favorit mit ihm platziert ist.
- Der Track Take ist eine Kommission von 14 bis 22 Prozent auf jeden gesetzten Dollar.
- Q, der Rückzahlungsanteil, liegt nach Snyder zwischen 0,852 in Ontario und 0,779 in Saskatchewan.
- Die Einsatzregressionen sind auf Q gleich 0,829 und einen Take von 17,1 Prozent an Exhibition Park kalibriert.
- Breakage kommt zum Take hinzu: im Mittel 1,79 Prozent der Auszahlung bei 5-Cent-Rundung und 3,14 Prozent bei 10-Cent-Rundung.
- In Churchill Downs wird aus 15 Prozent Take mit 10-Cent-Breakage etwa 18,1 Prozent, in Exhibition Park aus 15,8 Prozent Take mit 5-Cent-Breakage etwa 17,6 Prozent.
- Die Place-Auszahlung ist 1 plus (P mal Q minus Pi minus Pj) geteilt durch (2 mal Pj), wenn die beiden Pferde die ersten beiden sind; die Gleichungen ohne Breakage sind deshalb nicht ganz korrekt.
- Die Show-Auszahlung ist 1 plus (S mal Q minus Si minus Sj minus Sk) geteilt durch (3 mal Sk).
- INT, der größte ganze Teil, zusammen mit der Multiplikation und Division durch 20, bildet in der Erwartungswertformel die Rundung einer 2-Dollar-Auszahlung auf die nächsten 10 Cent ab.
- Neben dem Take fallen bei tatsächlicher Anwesenheit 3 bis 10 Dollar oder mehr je Tag für Parken, Fahrt, Programm, Form, Eintritt und Essen an.
- Der britische Sieg-Take liegt bei etwa 20,6 Prozent und der Place-Take bei 26,5 Prozent, die Breakage ist vom Typ 10 Pence; der Place-Take liegt 5 Prozentpunkte über dem Sieg-Take.
- Qw wird auf 0,794 und Qp auf 0,735 gesetzt; die Herleitung über die durchschnittliche Breakage von 4,5 Pence, weil die Rundung 0 bis 9 Pence sein kann, liefert für Place etwa 0,745.
- Die Auszahlung, wenn Pferd i gewinnt, ist Qw mal W geteilt durch Wi, und abzüglich der durchschnittlichen Breakage gleich der Quote, weil britische Quoten die Gesamtrendite meinen.
- Der Tote-Take ist größer als die durchschnittliche Buchmachermarge, und Takes vor Ort sind viel kleiner als Takes außerhalb der Bahn.
- Grauer und Hakansson berichten alle Renditen brutto, ohne Transaktionskosten und ohne Steuern, auch weil die Ibbotson-Sinquefield-Reihen Kosten und Steuern auslassen und viele Investoren steuerbefreit sind; die Behandlung der Kosten bleibt einer späteren Studie vorbehalten.
- Kontinuierliche Portfoliotheorie ist bei nichttrivialen Transaktionskosten schwer handhabbar; das ist einer der Gründe für das diskrete Mehrperiodenmodell.
- Die vier großen Kostenarten sind Brokerkommissionen, Ausführungskosten, Steuern und psychologische Kosten. Die Kosten stecken gewöhnlich im Erwartungswert. Jede gesenkte Art kann die Bottom Line stark verändern.
- Je weniger Trades, desto weniger wiegt der Kostensatz je Trade. Bei einem Ziel von 5.000 Dollar je Trade fallen 100 Dollar Kosten kaum auf. Bei 50 Dollar Durchschnittsgewinn wiegen 100 Dollar Kosten schwer.
- Der Market Maker muss seinen Vorteil bekommen, der Broker seine Kosten. Der Gewinn ist der Rest.
- Psychologische Kosten können der bedeutendste Faktor überhaupt sein. Je mehr gehandelt wird, desto stärker wirken sie.
- Stetige Replikation nach BSM erzeugt nach Beweisen über die geometrische Brownsche Bewegung über jeden Zeitraum unendliche Transaktionskosten. Praktisch kommen diskrete Stückelung, Kommissionen und die Geld-Brief-Spanne hinzu. Den Bid-Ask-Bounce zu hedgen, kostet und nimmt kein Risiko weg.
- Die festen Kosten eines Basisgeschäfts sind Courtage, Börsen- und Clearinggebühren und leicht zu bestimmen. Schwerer sind die proportionalen Kosten, dominiert von der Geld-Brief-Spanne. Bei kleiner Größe sind sie die halbe quotierte Spanne, typisch für einzelne Händler in Zinsen oder Indizes. Darüber verändert Market Impact den Preis.
- Leland (1985) nimmt Kosten über eine geänderte Volatilität in den Preis, verlangt aber weiter stetiges Hedgen und sagt nicht, wann zu hedgen ist. Lange Position: σ mal Wurzel aus 1 minus (λ/σ) mal Wurzel aus 8/(π Δt). Kurze Position: Plus statt Minus. Bei 10 Prozent fair und 1 Prozent Spanne muss täglich gehedgt zu mehr als 15,9 Prozent verkauft werden.
- Hodges und Neuberger (1989) machen den Händler indifferent zwischen Restrisiko und Hedge-Kosten. Die exponentielle Nutzenfunktion wird maximiert, das Ergebnis hängt im Wesentlichen nicht von der genauen Nutzenform ab. Es gibt keine analytische Lösung, die Rechnung ist für Echtzeit zu langsam.
- Whalley und Wilmott (1993, 1994) sind der Fall kleiner Kosten. Die handelsfreie Zone liegt bei der partiellen V nach S plus oder minus der dritten Wurzel von [(3/2) mal exp(−r(T−t)) mal λ mal S mal Gamma² / γ]. Kostenform tc = λ mal Betrag von N mal S. Kosten gegen null stellt das BSM-Delta wieder her. Die Asymmetrie von Long- und Short-Gamma geht verloren, das Band sitzt auf dem BSM-Delta.
- Zakamouline, unabhängig Risher (2004), behält die wichtigen Züge von Hodges und Neuberger. Das Band liegt um das BSM-Delta bei der geänderten Volatilität σ_m, plus oder minus (H_1 + H_0), mit σ_m² = σ² (1 − K). H_0 = λ / (γ S σ² T). H_1 = 1,12 mal λ hoch 0,31 mal T hoch 0,05 mal (exp(−rT)/σ) hoch 0,25 mal der Wurzel aus (Betrag von Gamma geteilt durch γ). K = −4,76 mal λ hoch 0,78 durch T hoch 0,02 mal (exp(−rT)/σ) hoch 0,25 durch (γ S² mal Betrag von Gamma) hoch 0,15. H_0 hält das Band auch weit aus dem Geld offen.
- Leland ist der risikoneutrale Spezialfall von Hodges und Neuberger, Whalley und Wilmott der Fall kleiner Kosten mit Risikoaversion. Simulationen zeigen, dass die Näherungen die volle Strategie deutlich untertreffen können: Bei gegebenen Kosten hat ein mit Whalley-Wilmott gehedgtes Portfolio mehr Varianz als eines nach Hodges und Neuberger.
- Verglichen wird auf einer Effizienzgrenze. Ertrag ist der Replikationsfehler, die gesamte Wirkung aller Transaktionskosten. Risiko ist die Varianz dieses Fehlers, also Mean-Variance. Andere Risikomaße sind zulässig. Zeithedges von 1,25 Handelstagen bis 50 Tage, kurzer einjähriger Call. Zakamouline kostet bei gegebenem Risiko am wenigsten, dominiert aber nicht auf jedem Risikoniveau.
- Gatheral (2001), Merrill Lynch: F(n) = α mal Wurzel aus n, bestätigt von Hasbrouck (1991), Madhavan und Smidt (1991) und BARRA (1997). Daraus α = σ_t / Wurzel aus µ_t. Mehr Aktivität, kleinerer Impact. Je Markt mit einem Vorfaktor tunbar. Die Merrill-Vorfaktoren, durch Befragung der Händler geschätzt, werden als vermutlich veraltet weggelassen.
- Wird der Markt unruhig, ist höhere Volatilität nicht dasselbe wie eine weitere Spanne. Höhere Volatilität verengt bei am Geld das Hedge-Band, eine weitere proportionale Spanne verbreitert es. Kosten schätzt man als Abstand des Ausführungskurses zum vorigen Trade, Volatilität über viele Trades relevanter Größe.
- Ein zu Nullkosten eingekaufter langer Butterfly zwischen 90, 100 und 110 Prozent kann nur verdienen, wenn er nicht stetig gehedgt wird. Dynamisches Hedgen der angesammelten Deltas kauft hoch und verkauft tief. Der Hedge muss das globale Gammaprofil berücksichtigen. Ein billiger statischer Hedge in anderen Optionen ist dem dynamischen Hedge im Basiswert weit vorzuziehen.
- Im Zahlenbeispiel frisst die Spanne von 0,1 Dollar im Basiswert den erwarteten Gewinn von 10.000 Dollar je nach Frequenz auf 9.791, 9.220, 8.830 oder 7.952 Dollar ab, Monte Carlo mit 10.000 Pfaden, short 1.000 Vega, 40 gegen 50 Prozent Volatilität, ein Jahr, Aktie 100 Dollar.
- Der wirksamste Weg, die Hedgekosten zu senken, ist seltener zu hedgen.
- Die Bündelung der Deltas in Indexprodukte spart Transaktionskosten, weil nur das Restrisiko gehedgt wird. Der Index hedgt die Einzelaktienoptionen schlechter als die Aktien selbst.
- Erfolgreiches Hedging entfernt das meiste Risiko zu den geringsten Kosten.
- Die einfache Kostenschätzung des Impacts ist Alpha gleich Volatilität geteilt durch die Wurzel des Volumens je Zeiteinheit. Sie kommt ohne Einzeltransaktionen aus und wird mit einem marktspezifischen Vorfaktor skaliert.
- Den eingesparten Hedgekosten stehen die Fehler aus falsch geschätzten und instabilen Betas gegenüber.

## Funktionsweise

- Zu einem Roll- oder Anpassungstermin werden je Instrument der alte Absolutbestand mal Schlusskurs und der neue Absolutbestand mal den nächsten Eröffnungskurs addiert, mit Punktwert und Kostensatz multipliziert und über die Instrumente summiert.
- Die Kosten für Kauf oder Verkauf einer Einheit des virtuellen ETF sind die Summe über den absoluten vorherigen Bestand mal Schlusskurs mal Punktwert mal Kostensatz.
- Der Punktwert ist der Dollarwert eines Punktes und schließt den Wechselkurs ein.
- Die Zahl handelbarer Korbeinheiten ist das Minimum der Quotienten aus Volumen und absolutem vorherigem Bestand und wird damit vom am wenigsten aktiven Glied bestimmt.
- Die Kosten gehen in den Zähler der Sharpe Ratio ein, weil sie von den erwarteten Überschussrenditen abgezogen werden.
- Für jede diskrete Trajektorie werden die Transaktionskosten über die Horizonte hinweg bewertet, bevor die Sharpe Ratio verglichen wird.
- Kauf oder Verkauf verursacht Transaktionskosten, die den anzulegenden Betrag senken. In der Portfolioselektion ließ sich das ignorieren, weil die Kosten unabhängig davon anfallen, was gekauft wird. Bei der Revision gilt das nicht.
- bi und si sind die Kauf- und Verkaufstransferkosten des i-ten Assets und werden der Bequemlichkeit halber proportional angenommen. Für Cash gilt b0 gleich s0 gleich 0.
- tc und tg sind die Steuersätze auf gewöhnliches Einkommen und auf Kapitalgewinne. Die Rendite ri ist die Bardividendenrendite rc,i plus die Kursgewinnrendite rg,i.
- Das Cashkonto am Jahresende ist β0 gleich α0 plus der Summe rc,i mal αi, multipliziert mit (1 minus tc). Der Bestand im i-ten Risikoasset vor der Revision ist βi gleich (1 plus rg,i) mal αi.
- Die Budgetnebenbedingung lautet: die Summe der Bestände nach der Revision γi ist gleich der Summe der Bestände βi minus der Summe von δi mal bi plus ωi mal [si plus (1 plus rg,i) hoch minus 1 mal (rg,i minus si minus rg,i mal si) mal tg].
- Die Zielfunktion maximiert die Summe (1 plus µi) mal γi minus λ mal der Doppelsumme γi mal γj mal Cij, bei nichtnegativen Beständen und ohne gleichzeitigen Kauf und Verkauf desselben Titels.
- Im Beispiel betragen die Kosten 5 Basispunkte je Trade, als Satz 0,0005. Ein Trade ist ein Kauf oder ein Leerverkauf, kein Roundtrip.
- Kosten fallen nur an, wenn sich die Gewichte ändern. Die tägliche P&L nach Kosten ist die P&L minus die Summe der absoluten Gewichtsänderungen mal den Einweg-Satz.

## Voraussetzungen

- Die Renditen sind je Horizont multivariat normal und über die Zeit unabhängig, aber nicht identisch verteilt.

## Anwendung im Trading

- Das Problem betrifft besonders große Asset Manager, weil übermäßiger Turnover und Implementation Shortfall die Profitabilität ihrer Strategien entscheidend schmälern können.
- Anders als bei Garleanu und Pedersen (2012) wird nicht vorausgesetzt, dass die Renditen aus einer identisch und unabhängig verteilten Normalverteilung stammen.

## Regeln und Kriterien

- Für jeden Wechsel in 90-Tage-Treasury-Bills oder aus ihnen heraus werden 20 Basispunkte Transaktionskosten abgezogen.
- Die Zahl dieser Transaktionen pro Jahr reicht von 0,33 bei REITs bis 1,08 bei High-Yield-Anleihen.
- Ein Formationszeitraum von zwölf Monaten soll die Transaktionskosten und zugleich das Risiko von Data Snooping begrenzen.
- Momentum auf Branchen oder Sektoren eng verwandter Branchen hat erheblich niedrigere Transaktionskosten als Einzelaktienmomentum und ist viel leichter umzusetzen, nach Moskowitz und Grinblatt (1999).
- Nennen die Autoren keine Transaktionskosten im Backtest, ist anzunehmen, dass die Ergebnisse vor Kosten gelten, und die Gültigkeit selbst zu beurteilen.
- Strategien aus Foren funktionieren oft nur, solange Transaktionskosten nicht eingerechnet werden.
- Heutige Transaktionskosten über einen Backtest zu legen, in dem die Spreads früher viel weiter waren, macht die frühe Periode unrealistisch renditestark.
- Gefordert werden relativ niedrige Kommissionen, eine breite Palette handelbarer Instrumente, Zugang zu einem tiefen Liquiditätspool und vor allem eine API für Echtzeitdaten und Orderübermittlung.
- Viele Retail-Broker und Proprietary-Firmen lassen keine Futures und keine Devisen zu. Das begrenzt das Wachstum des Handelsgeschäfts ernsthaft.
- Mehrere Konten, Retail und Proprietary, lassen sich parallel halten, wenn das den Proprietary-Firmen und der NASD als außerhalb liegende Geschäftstätigkeit offengelegt und vorher erlaubt wurde. Eine Remote-Mitgliedschaft erzwingt gewöhnlich kein Wettbewerbsverbot. So lassen sich Kostenstruktur, Ausführungsgeschwindigkeit und Liquiditätstiefe vergleichen, und verschiedene Strategien können auf dem passenden Konto laufen.
- Neben einem Broker- oder Proprietary-Wechsel mit niedrigerer Provision lässt sich an der Ausführung selbst an den Transaktionskosten sparen.
- Aktien unter 5 Dollar bleiben typischerweise außen vor, so der institutionelle Usus. Für festes Kapital sind mehr Stücke nötig, die Provision steigt, und der prozentuale Bid-Ask-Spread erhöht die Liquiditätskosten.
- Gegen Market Impact bleibt jede Order bei höchstens 1 Prozent des durchschnittlichen Tagesvolumens, und die Kapitalgewichte folgen eher der vierten Wurzel der Marktkapitalisierung als einer linearen Skala.
- Eine große Order über die Zeit zu zerlegen senkt den Market Impact und erhöht die Slippage, die Differenz zwischen Signalpreis und durchschnittlichem Ausführungspreis. Für die übliche Ordergröße eines Privathändlers ist das Mittel ungeeignet.
- Langsame Brokersoftware, Prüfungen gegen Kaufkraft und Risikokriterien, eine langsame Börsenanbindung und fehlende Dark-Pool-Tiefe sind Ausführungskosten und gehören zur Brokerwahl.
- Liegen die Ausführungskosten deutlich über der Erwartung, ist die Minimierung der Transaktionskosten erneut zu prüfen. Paper Trading schätzt diese Kosten realistischer als der Backtest allein.
- Wer keinen besonderen Service braucht, soll auf die beste Ausführung zum niedrigsten Preis achten. Aktienhändler können unbegrenzt über das Internet für unter 10 Dollar handeln, gegenüber früheren Discount-Brokern mit 50 Dollar für den Kauf von 100 Aktien plus 50 Dollar für den Verkauf. Nötig sind eine gute Ausführung zu einem vernünftigen Preis und ein Internet-Broker, der in hoch volatilen Phasen erreichbar ist, wenn sofort gehandelt werden muss.
- Futures-Broker berechnen typischerweise einen Preis je Round Turn, also Ein- und Ausstieg zusammen. Sätze von 30 Dollar und darunter sind verhandelbar, bei hohem Volumen manchmal deutlich besser.
- Ausführungskosten jenseits der Kommission sind die Bid-Ask-Differenz und die Kosten hoher Volatilität. Monroe Trout maß die Slippage je Broker und kaufte am Ende eine eigene Brokerfirma.
- Kurzfristige Trader zahlen die vollen Steuern auf ihre Gewinne. Futures-Positionen werden am Jahresende zum Markt bewertet, und auf unrealisierte Gewinne ist Steuer zu zahlen. 20.000 Dollar offener Gewinn am 31. Dezember können besteuert werden, danach können 15.000 Dollar dieses offenen Gewinns wieder abgegeben werden, die Steuer kommt erst im nächsten Jahr zurück.
- Immobilienanleger umgehen einen Teil der Gewinnsteuer mit Formular 1031 und dem Kauf eines teureren Objekts. Langfristige Aktienanleger wie Warren Buffett zahlen keine Steuer auf unrealisierte Aktiengewinne. Börsengebühren kommen auf jede Transaktion und auf die Datenkosten. Steuern gehören in die Planung, das Thema overall liegt außerhalb des Buches.
- Die Handelsgebühren liegen je nach Börse etwa zwischen 0,1 und 1 Prozent des gehandelten Betrags.
- Bei einer Order von 100 Dollar gehen 0,10 bis 1 Dollar an die Börse.
- Die Gebühr fällt beim Kauf und beim Verkauf an und verdoppelt sich dadurch.
- Bei einem Take-Profit von 1 Prozent nimmt eine Gebühr von 0,1 Prozent 20 Prozent des Gewinns; man muss den Markt deutlich schlagen, auch wenn die Gebühr klein wirkt.

## Risiken und Grenzen

- Werden die Rebalancing-Kosten in den Investitionswert eingebettet, erzeugt das Shorten des Spreads beim Anpassen der Gewichte fiktive Gewinne.
- Die Handelszeiten der Bestandteile stimmen nicht exakt überein, deshalb ist der Spread nicht immer zum letzten veröffentlichten Kurs und ohne Latenzrisiko handelbar.
- Zusammen mit den unstetigen, horizonspezifischen Kosten ist die Aufgabe kein konvexes quadratisches Programm.
- Der Preis dieser allgemeinen Kostenfunktionen ist ein extrem hoher Rechenaufwand, vergleichbar mit der Bewertung aller Wege im Problem des Handlungsreisenden.
- Die Backtests dieses Buchs enthalten keine Transaktionskosten, weil diese empfindlich von der genauen Ausführungsmethode und vom genauen Aktienuniversum abhängen.
- Ein Backtest einer Aktienpaar-Strategie auf Trade- oder Quote-Preisen ist unrealistisch, wenn nicht nur 100 Stück gehandelt werden oder erhebliche Transaktionskosten angesetzt werden.
- Market Orders auf beiden Seiten, nachdem das Signal von den NBBO-Preisen kam, können erheblichen Slippage erzeugen.
- In der Open-to-Close-Variante des linearen Long-Short verdoppeln sich die Transaktionskosten gegenüber einmal täglichem Handel, weil zweimal am Tag gehandelt wird; auch diese Kosten fehlen im Backtest.
- Die Backtests dieses Buches setzen keine Transaktionskosten an. Die Kosten hängen empfindlich von der Ausführungsmethode und vom Aktienuniversum ab.
- Ein Paar-Backtest auf Trade- oder Quote-Preisen ist unrealistisch, wenn die NBBO-Größe wie bei AAPL oft nur 100 Aktien beträgt, außer es werden nur 100 Stück gehandelt oder erhebliche Kosten angesetzt.
- Market Orders auf beiden Beinen nach einem NBBO-Signal können erheblichen Slippage erzeugen. Die praktische Antwort sind Limit Orders mit Teilausführung und aktiver Nachsteuerung.
- Die Intraday-Variante des linearen Long-Short-Modells verdoppelt die Transaktionskosten gegenüber einem Handel pro Tag. Diese Kosten stecken nicht in den berichteten Renditen.
- MOO-, LOO-, MOC- und LOC-Fills liegen am Open oder Close der Primärbörse, der Backtest nutzt aber konsolidierte Eröffnungen und Schlüsse. Die tatsächlichen Renditen sind deshalb gewöhnlich niedriger.
- Ein mit Gewinn verkauftes Asset unterliegt der Steuer und senkt die reinvestierbaren Mittel. Eine leicht unterlegene Position zu halten kann wünschenswert sein, wenn die Kapitalertragsteuer jeden Vorteil aufzehrt.
- Die Modelle enthalten Steuern und Transaktionskosten, aber keine Informationskosten. Ohne Informationskosten könnte fortlaufend revidiert werden. Wie oft eine Revision zu prüfen ist, bleibt offen.
- Die Märkte für Wertpapiere sind hinsichtlich der Transaktionskosten verhältnismäßig effizient. Für alternative Anlagen gilt das nicht ebenso, und die individuelle Steuer- und Haltedauerstruktur erschwert die Renditeschätzung aus einem allgemeinen Index.
- Bei Haltedauern von Minuten oder Sekunden sind Transaktionskosten im Test entscheidend. Ohne sie scheinen die einfachsten Strategien bei hoher Frequenz zu funktionieren.
- Schlusskurse reichen nicht. Bid, Ask und Last werden gebraucht, um den Gewinn einer Ausführung am Bid gegen eine am Ask zu bestimmen. Manchmal braucht man historische Orderbuchdaten.
- Hochfrequenzstrategien verdienen oft eine kleine Gebühr dafür, dass sie vorübergehenden Liquiditätsbedarf decken.
- Kurzfristiger Handel mit vielen Gelegenheiten hat hohe psychologische Kosten. Man muss dauernd in Höchstform sein, sonst wird ein potenziell großer Trade nicht eröffnet oder ein Fehler kostet Jahre von Gewinnen.
- Daytrader berichten, fast jeden Tag Geld zu verdienen und an einem Tag fast einen Jahresgewinn zurückzugeben. Solche Fehler kommen aus großen psychologischen Patzern oder aus einem Spiel mit negativem Erwartungswert, das meist gewinnt und gelegentlich gewaltige R-Multiples gegen einen hat.
- Auch langfristige Trader haben den Faktor: Der Erfolg hängt an wenigen hohen R-Multiples im Jahr. Fehlt der größte Trade, ist das Jahr oft nicht profitabel. Ein mechanischer Plan auf dem britischen Pfund wurde ausgelassen, und genau dieser Trade hätte das Jahr gemacht. Psychologie wirkt, weil die Trades ausgeführt werden müssen.
- Ein geplotteter gleitender Durchschnitt enthält diese Gebühren nicht, sodass der am Chart geschätzte Gewinn größer sein kann als der des Trades.
- Tests der besten Durchschnittskreuzung auf BTCUSD, die die Börsengebühren einbeziehen, liefern andere Zahlen als das visuell gerundete Chart.

## Beispiele

- Bei S&P-500-Aktien betragen die durchschnittlichen Transaktionskosten ohne Kommission etwa 5 Basispunkte; ein Roundtrip zählt als zwei Transaktionen und kostet etwa 10 Basispunkte.
- Beim ES liegen die Transaktionskosten bei etwa 1 Basispunkt.
- Die Bollinger-Mean-Reversion auf dem ES alle fünf Minuten hat eine Sharpe Ratio von etwa 3 ohne Kosten und von minus 3 nach Abzug von 1 Basispunkt.
- Ein weiteres Beispiel zur Kostenwirkung steht in Beispiel 3.7.
- Die Ein-Tages-Umkehr auf dem S&P 500 hat 2006 ohne Kosten eine Sharpe Ratio von etwa 0,25 und mit 5 Basispunkten eine von etwa −3,19.
- Dieselbe Strategie mit Positionsupdate zur Eröffnung statt zum Schluss erreicht 4,43 vor Kosten und 0,78 nach Kosten.
- Im GLD-GDX-Paar sind die Kosten nicht eingerechnet. Weil selten gehandelt wird, haben sie keinen großen Einfluss auf die Sharpe Ratio.
- Über REDIPlus und Sigma X verbessert sich der Ausführungskurs gegenüber Interactive Brokers oft um mehr als ein paar Cent je Aktie, genug für die höheren Kommissionen.
- Im Retail liegen die Kommissionen niedrig, vielleicht unter 0,5 Cent je Aktie, und die monatlichen Datengebühren sind gering. Proprietary-Firmen haben höhere Kommissionen und deutliche monatliche Gebühren.
- Der Januar-Backtest auf den S&P 600 setzt 5 Basispunkte Einwegkosten an, onewaytcost gleich 0,0005. Von der halben Differenz der Dezil-Januarrenditen werden zweimal diese Einwegkosten abgezogen.
- Die Jahr-für-Jahr-Rendite von mehr als 13 Prozent im Jahr vor 2002 bei Heston und Sadka ist vor Transaktionskosten angegeben. Der spätere Backtest des Autors weist minus 0,9167 im Jahr aus.
- Ein Take von 14, 15 und 17 Prozent lässt in Aqueduct aus 2.500 Dollar Startvermögen 7.090, 6.292 und 5.058 Dollar werden.
- Ohne Breakage, mit 5-Cent-Breakage und mit 10-Cent-Breakage lauten die Endvermögen in Exhibition Park 1978 bei 2.500 Dollar Start 8.319, 7.521 und 6.918 Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 343–362 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-019-p343-p362|S. 343–362]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 134–153 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-008-p134-p153|S. 134–153]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 495–514 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-027-p495-p514|S. 495–514]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 127–130 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-010-p127-p130|S. 127–130]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 96–115 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-006-p096-p115|S. 96–115]]

## Verwandte Themen
