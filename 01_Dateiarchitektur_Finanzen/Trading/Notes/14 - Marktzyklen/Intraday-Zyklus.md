---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/14 - Marktzyklen/14 - Marktzyklen|14 - Marktzyklen]]"
weitere_hauptthemen: []
unterthema: "Zeitzyklen"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Intraday-Zyklus


## Kurzdefinition

- Unter normalen Handelsbedingungen zeigt die Transaktionsaktivität ein tägliches periodisches Muster; an der NYSE ist sie zu Beginn und am Schluss der Handelszeit schwerer und in der Mittagszeit dünner, also U-förmig, und die Dauern zwischen den Transaktionen folgen demselben Tageszyklus.

## Kernaussagen

- Hochfrequente Daten sind Beobachtungen in feinen Zeitabständen, in der Finanzanwendung oft täglich oder feiner; die höchste Frequenz sind die Transaktionen selbst, mit der Zeit in Sekunden.
- Transaktionen liegen nicht in gleichen Zeitabständen, sodass die beobachteten Transaktionspreise keine gleichabständige Zeitreihe bilden; die Dauer zwischen Trades kann Information über die Handelsintensität enthalten.
- Für IBM vom 1. November 1990 bis 31. Januar 1991 umfasst der TORQ-Datensatz 63 Handelstage und 60.328 Transaktionen; betrachtet werden nur die normalen Stunden von 9:30 bis 16:00 Uhr Eastern Time, Preisänderungen zwischen Handelstagen bleiben außen vor.
- Die Zahl der Transaktionen in 5-Minuten-Intervallen hat eine Autokorrelation mit Periode 78, und 78 ist die Zahl der 5-Minuten-Intervalle eines Handelstags.
- Der über 63 Tage gemittelte Verlauf dieser 78 Intervalle zeigt eine U-Form: mehr Handel zur Eröffnung und zum Schluss, dünnerer Handel über die Mittagsstunden.
- In den normalen Stunden gibt es 59.838 Zeitintervalle zwischen Trades; 6.531 davon haben die Dauer null, also mehrere Transaktionen in derselben Sekunde, das sind etwa 10,91 Prozent.
- Unter diesen Mehrfachtransaktionen hatten 1.002 unterschiedliche Preise, etwa 1,67 Prozent aller Intraday-Transaktionen; Dauern von null können die statistische Modellierung der Zeit zwischen Trades damit stören.
- Über Nacht unterscheiden sich Aktienrenditen erheblich von Intraday-Renditen.
- Längere Dauern zwischen Trades zeigen fehlende Handelsaktivität und damit eine Phase ohne neue Information; die Dynamik der Dauern enthält deshalb Information über die Intraday-Aktivität.
- Weil die Intraday-Transaktionen ein Tagesmuster haben, wird die bereinigte Dauer Δt*_i = Δt_i / f(t_i) modelliert, wobei f(t_i) die deterministische zyklische Komponente ist.
- Für die IBM-Daten wird f(t_i) = exp[d(t_i)] mit quadratischen Funktionen und Indikatoren angesetzt; kein einzelnes Schätzverfahren für f dominiert die anderen in den statistischen Eigenschaften.
- f5 ist der Indikator der ersten fünf Minuten nach 9:30 Uhr Eastern Time, f6 der Indikator der zweiten fünf Minuten, und f7 der Indikator der letzten 30 Minuten von 15:30 bis 16:00 Uhr.
- Die per Kleinste-Quadrate angepasste Gleichung lautet ln(Δt_i) = 2,555 + 0,159 f1(t_i) + 0,270 f2(t_i) + 0,384 f3(t_i) + 0,061 f4(t_i) − 0,611 f5(t_i) − 0,157 f6(t_i) + 0,073 f7(t_i).
- f3(43200) = f4(43200), und 43.200 Sekunden seit Mitternacht entsprechen 12:00 Uhr mittags.
- Nach dieser Bereinigung ist das Tagesmuster der über 5-Minuten-Intervalle gemittelten Dauern weitgehend entfernt.
- Die Hazard-Funktion eines EACD ist über die Zeit konstant, die eines WACD monoton; beides ist einschränkend, weil die Intensität von Aktientransaktionen weder konstant noch monoton sein muss.
- Ein GACD mit verallgemeinerter Gamma-Verteilung lässt auch U-förmige und umgekehrt U-förmige Hazard-Funktionen zu.
- Am 31. Dezember 1999 schloss der Markt bereits um 13:00 Uhr statt um 16:00 Uhr; sonst gelten 9:30 bis 16:00 Uhr Eastern Time.
- Die IBM-Transaktionsdauern der ersten fünf Handelstage im November 1990 werden vor der WACD-Schätzung um die deterministische Komponente bereinigt; verwendet werden 3534 positive adjustierte Dauern.
- Auch nach Bereinigung des Tagesmusters unterscheiden sich die Handelsdynamiken, gemessen an den Intraday-Transaktionsdauern, zwischen Phasen starken und schwachen Handels.
- In den Zeitdauern zwischen Preisänderungen gibt es kein Tagesmuster.
- Marktaktivitäten werden oft durch das Eintreffen von Nachrichten und anderer Information getrieben.
- Der Devisenmarkt ist von Sonntag 22 Uhr bis Freitag 21 Uhr GMT handelbar, von der Eröffnung in Sydney bis zum Schluss in New York, dank der Globex-Session.
- Drei Hauptsitzungen tragen den größten Teil des Volumens und hängen an Eröffnung und Schluss der großen Börsen: London für Europa, New York für Amerika und Tokio für Asien.
- In der asiatischen Session, 23 Uhr bis 8 Uhr GMT, ist die Aktivität unbedeutend, das Volumen sehr niedrig, und die Bewegungen sind wenige und meist überlappend.
- Mit der europäischen Session, 7 Uhr bis 16 Uhr GMT, steigt das Volumen mit der Zahl der Händler; die höchste Aktivitätskonzentration liegt in der amerikanischen Session, 12 Uhr bis 21 Uhr GMT.
- Die Sitzungen haben ihr höchstes Volumen in den Stunden der Überlappung, weil dann die meisten Händler aktiv sind.
- Die Intraday-Volatilität folgt einem wiederkehrenden Muster: ein Gipfel zur Eröffnung, ein Abflauen über den Tag und ein leichtes Wiederaufleben zum Schluss. Gemessen wurde die mittlere Parkinson-Volatilität der 30-Minuten-Renditen von Microsoft, Citigroup und Genentech vom 23. April 2007 bis 4. Juni 2007. Dasselbe Muster ist für Währungen, Anleihen und Aktienindizes dokumentiert (Lequex 1999).
- Über Zeiträume von mehr als ein paar Tagen mittelt sich dieses schnelle Muster heraus. Darunter dominiert die Pfadabhängigkeit die Ungenauigkeit der Volatilitätsprognose.
- Auf der Tagesskala sind die Unterschiede klein. Aktienvolatilitäten sind freitags eher niedriger und montags eher höher.
- Schnelle Intraday-Saisonalität mittelt sich heraus.
- Für kürzere Zeiträume überwältigen die Effekte der Pfadabhängigkeit Ungenauigkeiten in der Volatilitätsprognose massiv.

## Funktionsweise

- Ein Tagesmuster der Handelsdauer lässt sich über einen lokalen Durchschnitt bereinigen: ein Handelstag wird in 39 Zehn-Minuten-Intervalle geteilt, di ist der Durchschnitt aller Log-Dauern des i-ten Intervalls über alle Handelstage, und die adjustierte Dauer ist tj/exp(di) für j in diesem Intervall.
- Zur Bereinigung des Tagesmusters der Handelsdauer gibt es ausgefeiltere Verfahren; die einfache Anpassung verwendet nur diesen lokalen Durchschnitt.
- Das Tagesmuster des Handels lässt sich an der Zahl der Geschäfte je Fünf-Minuten-Intervall und an der Stichproben-Autokorrelationsfunktion dieser Reihe prüfen.
- Regular Trading Hours sind die regulären Sitzungszeiten eines Instruments an einer bestimmten Börse oder einem Marktzentrum und variieren nach Instrument, Börse und Wochentag.
- Nach den regulären Stunden folgt gewöhnlich eine Pause von 30 bis 60 Minuten für Wartung und die Stapelverarbeitung der Tagesgeschäfte; danach läuft die elektronische Session über Nacht bis zum nächsten Morgen.
- Die elektronische Session beginnt typischerweise gegen 17:30 Uhr und endet am folgenden Morgen um 8:30 Uhr Central Time USA.
- Globex ist eine elektronische Handelsplattform der CME für Futures, Optionen und Rohstoffkontrakte über viele Assets, läuft 24 Stunden ohne geografische oder Zeitzonengrenze und verbindet die regulären mit den elektronischen Stunden.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- In etwa der ersten halben Stunde der amerikanischen Session ist der Markt schwer zu verfolgen: zur Eröffnung schlagen sich alle Geschäfte im Preis nieder, die nach dem Ende der vorigen Session bei geschlossenem Markt stattfanden, und das erzeugt hohe, meist zufällige Volatilität, die die Strategie verzerren kann.
- Deshalb soll man einige Minuten warten, bis der Markt dieses Rauschen verdaut hat und die Mehrheit der Händler sich mit Absicht positioniert.

## Risiken und Grenzen


## Beispiele

- Die Intraday-Preisänderungen von IBM in dieser Stichprobe, gemessen in Ticks von 0,125 Dollar, haben die Häufigkeiten 0,66, 1,33, 14,53, 67,06, 14,53, 1,27 und 0,63 Prozent für ≤ −3 bis ≥ 3 Ticks.
- Die Abbildungen 2.8 und 2.9 stellen die Intraday-Volatilität von C und von DNA über die Central Standard Time von 8 bis 16 Uhr dar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-015-p267-p286|S. 267–286]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-017-p305-p324|S. 305–324]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 32–51 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-003-p032-p051|S. 32–51]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 51–52 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-004-p051-p052|S. 51–52]]

## Verwandte Themen
