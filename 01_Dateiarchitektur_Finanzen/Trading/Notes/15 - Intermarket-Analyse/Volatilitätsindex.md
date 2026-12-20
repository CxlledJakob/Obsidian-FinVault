---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/15 - Intermarket-Analyse/15 - Intermarket-Analyse|15 - Intermarket-Analyse]]"
weitere_hauptthemen: []
unterthema: "Risikoindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Volatilitätsindex


## Kurzdefinition

- Der VIX misst die implizite Volatilität des US-Aktienmarkts aus den quotierten Preisen der S&P-500-Call- und Put-Optionen.

## Kernaussagen

- Der VIX-Index ist mean-reverting und im ADF-Test mit 99 Prozent Sicherheit stationär.
- VX ist der Future auf den VIX an der Futures-Börse der CBOE, der CFE.
- Die back-adjustierten Front-Month-Preise von VX mean-reverten laut ADF definitiv nicht und fallen außerhalb weniger Spitzen unaufhaltsam.
- Mean Reversion der VX-Preise zeigt sich erst nach den Spitzen um den 20. November 2008 in der Kreditkrise, den 20. Mai 2010 nach dem Flash Crash und den 3. Oktober 2011.
- Der Unterschied zwischen VIX und dem Front-Month-VX ist vollständig die Roll-Rendite.
- VX war etwa drei Viertel der Zeit in Contango, und die durchschnittliche Roll-Rendite ist annualisiert minus 50 Prozent (Simon und Campasano, 2012).
- Dieses Contango ist der Grund, warum eine Momentum-Strategie auf VX ziemlich gut funktioniert.
- VIX ist kein gehandelter Basiswert, deshalb gilt Gleichung 5.7 für den VX-Future nicht, und die Log-Preise der VX-Futures gegen die Restlaufzeit liegen nicht auf einer Geraden.
- VX-Kalenderspreads sind mean-reverting, obwohl der VX-Future selbst nicht mean-reverting ist; die Formeln von Dupoyet, Daigler und Chen 2011 erklären das nicht.
- Ein ADF-Test auf dem Verhältnis Back zu Front von VX zeigt Stationarität mit 99 Prozent Wahrscheinlichkeit.
- Volatilität ist mit dem Aktienindex antikorreliert: fällt der Markt, steigt die Volatilität stark, und in geringerem Maß gilt das auch umgekehrt.
- Ein Punkt Bewegung im VX-Future entspricht 1.000 Dollar.
- Die Rollrendite von VX kann bis minus 50 Prozent annualisiert betragen.
- VX ist mit ES hoch antikorreliert, der Korrelationskoeffizient der Tagesrenditen erreicht minus 75 Prozent.
- Die Rollrendite von ES beträgt nur etwa 1 Prozent annualisiert, deshalb hat ES fast dieselben Renditen wie der Basiswert.
- Einen Optionskorb zu halten, der den VIX nachbildet, ist sehr teuer, und kein ETF-Sponsor tut das.
- Gleichung 5.7 gilt für VX nicht, die Forward-Preise liegen nicht auf einer Geraden, und die Rollrendite wird als Preisdifferenz zwischen VIX und VX geteilt durch die Zeit bis zur Fälligkeit gemessen.
- Ist der Frontkontrakt teurer als der Spot, ist die Rollrendite negativ.
- In Kapitel 5 lieferte die Kointegration von VX und ES eine Mean-Reversion-Strategie; hier werden der große Rollrendite-Betrag von VX, der kleine von ES und die Antikorrelation für eine Momentum-Strategie genutzt.
- Der VIX, der Index der impliziten Volatilität, wurde als führender Risikoindikator für die Rendite des nächsten Tages getestet.
- Führende Risikoindikatoren sagen voraus, ob die nächste Periode riskant wird; allgemeine Risikoindikatoren fallen nur mit der riskanten Phase zusammen.
- Es gibt keinen Risikoindikator für alle Strategien: Was für eine Strategie riskant ist, kann für eine andere hoch profitabel sein.
- Nach Multiplikation der Preise lautet die Regression ES mal 50 gleich minus 0,3906 mal VX mal 1.000 plus 77.150 Dollar, bei einer Residual-Standardabweichung von 2.047 Dollar.
- Das Portfolio long 0,3906 VX und long ein ES soll stationär sein.
- Die Bollinger-ähnliche Strategie auf diesem Portfolio erzielt vom 29. Juli 2010 bis zum 8. Mai 2012 12,3 Prozent annualisiert und eine Sharpe Ratio von 1,4 und war um die Herabstufung der US-Bonität besonders profitabel.
- Eine andere Strategie auf VX gegen ES nutzt nicht die Mean Reversion des Spreads und wird als Momentum-Strategie behandelt.
- Im Regime ab August 2008 ist die Volatilität bei gegebenem Indexstand niedriger als 2004 bis Mai 2008, die Spannweite der Volatilitäten aber größer.
- Es gibt keinen Risikoindikator für alle Strategien: eine für die eine Strategie riskante Phase kann für eine andere hochprofitabel sein.
- Die Buy-on-Gap-Aktienstrategie hatte vom 11. Mai 2006 bis 24. April 2012 etwa 8,7 Prozent annualisierte Durchschnittsrendite und eine Sharpe Ratio von 1,5. Lag der VIX des Vortags über 35, einer üblichen Schwelle für hochriskante Phasen, stieg die annualisierte Tagesrendite auf 17,2 Prozent bei einer Sharpe Ratio von 1,4; die Strategie profitiert von diesem Risiko.
- Die FSTX-Opening-Gap-Strategie hatte vom 16. Juli 2004 bis 17. Mai 2012 etwa 13 Prozent annualisierte Durchschnittsrendite und eine Sharpe Ratio von 1,4. Bei VIX über 35 am Vortag fielen sie auf 2,6 Prozent und 0,16; der VIX sagt, am Folgetag nicht zu handeln.
- Führende Risikoindikatoren sagen das Risiko der nächsten Periode voraus, gewöhnliche Risikoindikatoren sind nur gleichzeitig mit der riskanten Periode.
- Neben dem VIX werden der TED Spread, der Hochzins-ETF HYG, der mexikanische Peso MXN sowie die ETFs ONN und OFF als mögliche führende Indikatoren genannt.
- ONN steigt in Risk-on-Stimmung und hält einen Korb riskanter Assets, OFF ist das Spiegelbild; ein hoher OFF kann ein guter führender Indikator sein. Zum Zeitpunkt des Schreibens hatten diese ETFs nur etwa sieben Monate Historie, zu wenig, um Vorhersagekraft zu bestätigen.
- In der europäischen Schuldenkrise 2011 reagierte der MXN besonders empfindlich auf schlechte Nachrichten, obwohl die mexikanische Wirtschaft gesund blieb; Kommentatoren sahen ihn als Stellvertreter für riskante Assets insgesamt.
- Auf kurzen Skalen ist eine plötzliche große Orderflow-Änderung ein führender Indikator: negativ bei Aktien, Rohstoffen und riskanten Währungen, positiv bei US-Treasuries, USD, JPY oder CHF, bevor die Information sich weiter verbreitet.
- Weil Paniken selten sind, ist der Test dieser Indikatoren anfällig für Data-Snooping-Bias, und kein Finanzindikator sagt natürliche Katastrophen voraus; der höherfrequente Orderflow könnte der nützlichste sein.
- Der Volatilitätsindex eines Marktes ist selbst zu einem Finanzinstrument geworden.
- Der von der Chicago Board Options Exchange erstellte VIX wird seit dem 26. März 2004 als Future gehandelt.
- Der VIX der CBOE ist eine implizite Volatilität.
- Der VIX nutzt den S&P 500 als Referenz und wird aus verschiedenen Strikes der impliziten Volatilität mit einem Monat Laufzeit hochgerechnet. Er beobachtet die Änderung der impliziten Volatilität des S&P 500. Der Spot, Ticker VIX Index, wird täglich als relativer Vergleich zur Aktienperformance beobachtet.
- Bei großen Verkäufen kann der VIX in wenigen Tagen von den mittleren Zehnern auf 30 steigen. VIX-Optionen sind dann starke Hedges, und viele Händler nutzen den VIX als asymmetrischen Hedge, besonders in Optionen.
- VIX-Futures und VIX-Optionen bergen große Verluste, wenn man das Produkt nicht kennt, und sind mit äußerster Vorsicht zu nutzen. Ein Optionshintergrund ist besonders bei VIX-Optionen nötig.
- VIX-Futures handeln typischerweise in Contango. Basisgeschäfte kaufen einen Future und verkaufen einen anderen Monat, mit der Idee, dass die Basis enger oder weiter wird, und vereinnahmen zusätzlich Carry.
- Bei scharfem Ausverkauf und Spike des VIX-Spot handeln die Futures typischerweise in Backwardation, in Erwartung, dass der Spot schließlich zurückkommt.
- VIX-Optionen sind sehr liquide. Sie sind die implizite Volatilität des gehandelten Kurvenabschnitts, also die Volatilität der Volatilität, und eine stärkere Sicht auf Kurtosis und Skew, die in beide Richtungen sehr aggressiv laufen kann, Abbildung 8.5.
- Weitere Indizes: V2X für den Euro Stoxx, im Fragment als Euro Stoxx 500 Volatility Index bezeichnet, VXN für den Nasdaq, VXD für den DJIA, RVX für den Russell 2000, GVZ für Gold und OVX für Rohöl.
- Abbildung 8.4, CBOE und Bloomberg, zeigt Korrelation der Tagesrenditen von VIX und S&P 500 sowie den durchschnittlichen täglichen VIX-Schluss für 2004 bis 2011. In der gedruckten Reihenfolge sind die Korrelationen −0,76, −0,83, −0,82, −0,85, −0,84, −0,75, −0,84 und −0,86, die Schlüsse 15,5, 12,8, 12,8, 17,5, 32,7, 31,5, 22,5 und 24,2.
- Die implizite Drei-Monats-Volatilität von AUD/USD gibt fast dieselbe Anzeige wie der VIX, ist hoch mit ihm korreliert und invers zum S&P 500, Abbildung 8.18. Der VIX ist der wirksamere Faktor, beide zusammen auf absoluter Basis glätten Fehler.
- 1993 begann die CBOE, Werte für den Volatilitätsindex VIX zu verbreiten, eine theoretische 30-Tage-Implizite, berechnet aus den Preisen von Optionen auf den OEX, das Options Exchange Index und damals ihr meistgehandeltes Produkt.
- Der VIX wurde ein weithin anerkannter Finanzindikator, nicht nur in der Optionsgemeinde. Andere Börsen schufen eigene Volatilitätsindizes, der VIX blieb der bekannteste.
- Zuerst stammten die verbreiteten VIX-Werte aus OEX-Optionen. 2003 begann die CBOE, den VIX aus den Preisen von S&P-500-Optionen mit dem Kürzel SPX zu rechnen, weil SPX den OEX als meistgehandeltes Indexprodukt abgelöst hatte und der S&P 500 breiter beachtet war als der OEX.
- Der ursprüngliche VIX wurde aus Calls und Puts an den zwei Ausübungspreisen gerechnet, die den Indexpreis einklammerten, im Wesentlichen den am Geld liegenden Optionen. Je Verfallsmonat wurden Call- und Put-Implizite an jedem dieser Strikes gemittelt und mit dem Abstand zwischen Ausübungspreis und Indexpreis gewichtet. Die zwei nahen Verfälle wurden danach zu einer theoretischen 30-Tage-Impliziten gewichtet.
- Die Börsen suchten eine einzige Zahl für das allgemeine Umfeld der impliziten Volatilität, weil es viele Basiswerte und je Basiswert viele Ausübungspreise und Verfallsmonate gibt.
- Die ursprüngliche VIX-Methode beschreibt Robert Whaley, „Derivatives on Market Volatility: Hedging Tools Long Overdue“, Journal of Derivatives, Herbst 1993, Seiten 71 bis 84.
- Im Beispiel der ursprünglichen Methode, Index 863,40, Strikes 860 und 870, 14 und 42 Tage, ergibt die veröffentlichte 30-Tage-Rechnung 21,0204 und wird auf 21,02 gerundet. Die Monatsimpliziten im Text sind 21,9835 und 20,0769, in der Schlussinterpolation stehen 20,0769 und 22,2785 mit den Gewichten 0,5714 und 0,4286.
- Zwei Einwände erzwangen die neue Methode: Streit über das Bewertungsmodell und seine Inputs, einschließlich vorzeitiger Ausübung des amerikanischen OEX, und die Beschränkung auf am Geld liegende Optionen. Die neue Methode folgt dem Goldman-Sachs-Papier von Demeterfi, Derman, Kamal und Zou vom März 1999.
- Der VIX ist die Kosten einer Strip aus Optionen an jedem verfügbaren Strike, aus den zwei Verfällen, die 30 Tage einklammern. Verwendet werden nur aus dem Geld liegende Preise gegenüber dem Forward, der über Put-Call-Parität am nächsten am Geld liegenden Strike bestimmt wird. Je Strike gilt das Mittel von Bid und Ask. Zwei aufeinanderfolgende Bids ungleich null beenden die Einbeziehung weiterer äußerer Strikes. Der Beitrag wird nach dem Strike-Abstand gewichtet. Ein Bewertungsmodell ist nicht nötig, nur der Treasury-Bill-Satz nahe dem Verfall.
- Gehandelte VIX-Kontrakte verfallen typischerweise 30 Tage vor den zugehörigen SPX-Optionen, gewöhnlich am dritten Mittwoch des Vormonats. Am Verfall bestimmt die besondere Eröffnungsrotation die Preise. Ein Buy-Print hebt den Verfallswert tendenziell, ein Sell-Print senkt ihn. Fehlt ein Handel, gilt das Mittel von Bid und Ask.
- Die CBOE begann 2004 mit VIX-Futures, Kürzel UX oder VX je nach Kurslieferanten. Sie werden in den VIX zur Eröffnung am Verfalls-Mittwoch abgerechnet, und jeder Volatilitätspunkt ist 1.000 Dollar wert.
- VIX-Optionen werden seit 2006 gehandelt. Sie sind europäisch, also ohne vorzeitige Ausübung, werden ebenfalls in den Eröffnungs-VIX am Verfalls-Mittwoch abgerechnet, und jeder Volatilitätspunkt ist 100 Dollar wert.
- Anders als ein Aktienindex lässt sich der VIX nicht leicht nachbilden, weil Komponenten und Gewichte sich ständig ändern, sobald Optionen ins Geld oder aus dem Geld laufen. Für die meisten Händler sind Futures, Optionen oder daran gekoppelte Produkte der einzige praktische Weg. Die Derivate folgen dem Index nicht immer, und neue Händler sind vom Ergebnis oft überrascht.
- Von 2003 bis 2012 beträgt die Korrelation der täglichen prozentualen Änderungen von S&P 500 und VIX minus 0,7444. Die prozentuale VIX-Änderung ist ungefähr 5,7-mal so groß wie die des S&P 500 und läuft entgegengesetzt.
- Der VIX sagt die folgende realisierte Volatilität nicht erkennbar voraus. Die Korrelation der VIX-Änderung mit der Änderung der realisierten Volatilität über die nächsten gegen die vorherigen 30 Tage ist plus 0,1561. Der Index wird manchmal Fear Index genannt, weil Hedger in einem fallenden Markt Schutz kaufen, ohne auf die realisierte Volatilität zu achten.
- Über 2003 bis 2012 erreichte die 50-Tage-Volatilität des VIX gelegentlich fast 200 Prozent und fiel selten unter 50 Prozent. Der VIX kann sich kurzfristig verdoppeln oder verdreifachen. Der Frontmonat-Future ist selten so volatil wie der Index, rückwärtige Monate sind noch weniger volatil.
- Auf sehr niedrigem VIX-Niveau ist ein Anstieg wahrscheinlicher, auf sehr hohem ein Rückgang. Eine Aktienindex-Implizite unter 5 Prozent oder über 100 Prozent würde überraschen. Am 19. März 2012, VIX 15,04 und Juni-Future 23,95, implizieren die VIX-Optionen fast keine Chance, dass der VIX im Juni unter 10,00 liegt. Ihr Skew ist ein halbes Stirnrunzeln: niedrige Strikes verlieren die Implizite sehr schnell, hohe Strikes flachen ab.
- Die VIX-Methode wandelt die Kosten einer Optionsstrip in einen Volatilitätswert mit konstanter Varianzexposition um, analog dazu, aus einem Optionspreis eine implizite Volatilität zu machen.
- Am Verfall bestimmt eine einzelne Strip von SPX-Optionen mit 30 Tagen Restlaufzeit den VIX-Kontrakt. Vorher werden zwei Strips, die 30 Tage einklammern, passend gewichtet. Theoretisch wird jede Strip dynamisch delta-neutral gehalten. Kauf der einen und Verkauf der anderen heben die Gammas ungefähr auf, das Gesamtgamma liegt nahe null, und Nachsichern entfällt.
- Die Nachbildung ist praktisch schwer. Die kurze Strip verfällt am Freitag vor oder nach dem Mittwoch. Schließt der Händler sie selbst, gibt er an jeder Option den Bid-Ask ab. Liegt der Freitag vorher, trägt er die lange Strip fünf Tage nackt. Eine gute Lösung fehlt.
- Im Geld gelaufene Optionen müssen in aus dem Geld liegende umgewandelt werden, weil der VIX aus aus dem Geld liegenden Preisen gerechnet wird. Je im Geld liegender Option wird ein Basiskontrakt ge- oder verkauft, synthetisch die gegenläufige aus dem Geld liegende Option. Einen leicht handelbaren SPX-Korb aus 500 Aktien gibt es nicht. Gleichzeitig verfallende S&P-500-Futures können als Proxy dienen, sonst Combos mit demselben Strike.
- Für die meisten Händler ist die Nachbildung eines realisierten Varianz- oder VIX-Kontrakts nicht realistisch. Eine professionelle Derivatefirma kann sie in manchen Fällen suchen.
- Die häufigste Verwendung ist die Spekulation. Eine Meinung zur realisierten Volatilität wird über den Variance Swap gehandelt, eine Meinung zur impliziten Volatilität über den VIX-Kontrakt, direkt über VIX-Futures oder über die Volatilität des VIX mit VIX-Optionen.
- Variance-Kontrakte sichern eine Gamma-Position ab, VIX-Kontrakte eine Vega-Position. Ein long Aktienportfolio kann wegen der inversen Korrelation von Aktienmarkt und impliziter Volatilität mit gekauften VIX-Futures, gekauften VIX-Calls oder verkauften VIX-Puts abgesichert werden.
- Market Maker sind indirekt long Volatilität, weil höheres Volumen oft aus höherer Volatilität folgt, und shorten manchmal den VIX, aber nicht so groß, dass die Market-Making-Tätigkeit leidet. Wer rebalancieren muss, ist mit Näherrücken der Periode short Volatilität, weil weite Spreads das Rebalancing verteuern, und kann long VIX gehen. Ein Covered-Call-Schreiber, der einen stillen Markt will, ist short Volatilität und sichert sich gewöhnlich durch Kauf von VIX-Futures.
- Steigen die Preise stetig, sinkt das Volatilitätsniveau im Allgemeinen, weil Selbstzufriedenheit einsetzt.
- Fällt ein Markt, führt wachsende Angst zu einem sich ausweitenden Volatilitätstrend.
- Als Kontra-Indikator gilt: je höher der VIX, desto bullischer der Markt, und je niedriger der VIX, desto bärischer der Markt.
- Er dient der Analyse von Marktstimmung oder Erwartungen, misst die kurzfristige Unsicherheit, soll die Volatilität der Renditen von Finanzassets vorhersagen und gibt Teilnehmern und Aufsehern Information.
- Der VIX heißt Fear Index, weil hohe Indexstände mit Marktextremen zusammenfallen.
- Börsen listen zunehmend volatilitätsabhängige Produkte, Futures, ETFs und ETNs. Das schafft neue Volatilitätstrades und Relative-Value-Wetten. Behandelt werden VIX-Futures, ETNs und gehebelte ETFs.
- VIX-Futures sind ein klarer, einfacher Weg, auf implizite Volatilität zu wetten, und stellen eigene Probleme. Dazu wird eine Basishandelsstrategie betrachtet, die diese Futures nutzt.
- Ein gleichartiger Trade lässt sich mit VXX und VXZ umsetzen, den iPath-ETNs auf die kurzfristige und die mittelfristige implizite Volatilität des S&P 500.
- UVXY ist der von ProShares ausgegebene doppelt gehebelte VIX-ETN. Optionen darauf können von mehr Volatilitätsarten abhängen als jedes andere Produkt: der impliziten Volatilität von UVXY, der realisierten Volatilität von VXX, der Termstruktur der VIX-Futures, der realisierten Volatilität des VIX sowie der impliziten und der realisierten Volatilität des S&P 500.
- Der VIX hat von 1990 bis 2011 eine annualisierte Tagesvolatilität von 0,96, eine annualisierte Wochenvolatilität von 0,84 und eine annualisierte Monatsvolatilität von 0,59.
- Dass die kurzfristig gemessene Volatilität über der längerfristig gemessenen liegt, ist hier das Zeichen für Mean Reversion im Variance-Ratio-Test von Campbell, Lo und MacKinlay (1997).
- Der Mittelwert, zu dem der VIX zurückkehrt, ist oft nicht offensichtlich und ändert sich langsam.
- Von Januar 1990 bis Mai 2012 fällt die durchschnittliche prozentuale Volatilitätsspanne mit dem VIX: 27,75 Prozent bei VIX unter 20 an 3.102 Tagen, 19,78 Prozent bei 20 < VIX < 30 an 1.925 Tagen, 13,73 Prozent bei 30 < VIX < 40 an 407 Tagen, 9,26 Prozent bei 40 < VIX < 50 an 111 Tagen und minus 11,52 Prozent bei VIX über 50 an 56 Tagen.
- Hohe VIX-Stände wirken intuitiv wie Risikoaversion, entsprechen aber nicht der Risikoaversion, die das Modell von Bakshi und Madan abbildet.
- Bei hoher Volatilität können die Händler erwarten, dass Mean Reversion dominiert und die Spannen senkt; dieser Effekt fehlt in dem Modell.
- Die realisierte-zu-implizite Spanne des S&P 500 lässt sich lose als Abstand zwischen der rollierenden 30-Tage-Schluss-zu-Schluss-Volatilität und dem VIX approximieren.
- Der VIX liegt fast immer über dieser 30-Tage-Volatilität; der Durchschnitt der Prämie in Abbildung 4.5 beträgt 3,09.
- Im April 2007 wurde die Spanne negativ, zusammen mit einem Spike der 30-Tage-Schluss-zu-Schluss-Volatilität, weil die historische Volatilität rückwärts blickt.
- Der VIX der CBOE beruht auf dem S&P 500. Indizes nach ähnlichen Verfahren gibt es von kommerziellen Anbietern wie ivolatility.com. Früher wurde er aus gemittelten impliziten Optionsvolatilitäten gebaut, jetzt beruht er auf modellfreier Volatilität. Abbildung 5.5 zeigt ihn vom Beginn 1990 bis Ende Juli 2007.
- Der VIX hat zwei Regime: ein hohes, volatiles zwischen 20 und 40 und ein ruhigeres zwischen 10 und 20. Die Volatilität des Index hängt positiv mit seinem Niveau zusammen. Große Bewegungen nach oben sind häufiger als nach unten. Zumindest lokal scheint er mean-reverting.
- Nach der Definition über negative Autokorrelation der Renditen ist der VIX mean-reverting: täglich −0,04, wöchentlich −0,21, monatlich −0,12.
- Das zugehörige Modell ist R_t = ρ (R_{t−1} − µ) + µ + σ Z_t, mit Z aus der Standardnormalverteilung. Eine Realisation mit µ = 0, ρ = −0,2 und σ = 2,8 zeigt Abbildung 5.6.
- Eine Bollinger-Strategie, Verkauf zwei Standardabweichungen über einem EWMA oder Kauf zwei darunter, Ausstieg am nächsten Tagesschluss, erzeugte seit Januar 1990 62,2 Prozent Gewinntrades, durchschnittliche Gewinner 1,05 Punkte, durchschnittliche Verlierer 0,93 Punkte.
- Das System ist in der Praxis unbrauchbar, weil der Kassa-VIX nicht gehandelt wird. Die grobe Analyse läuft über den Index, gehandelt wird das Niveau der am Geld liegenden Option.
- Große Bewegungen der impliziten Volatilität kehren sich oft um. Formalere Prognosemodelle der impliziten Volatilität bleiben als Handelswerkzeug begrenzt, auch wo Erfolg beansprucht wird (Ahoniemi 2006; Brooks und Oozeer 2002).
- Der VIX ist mean-reverting, neigt aber zu größeren Bewegungen nach oben als nach unten.
- Die simulierte Abweichung des VIX vom einfachen gleitenden Durchschnitt sieht annähernd normal aus, ist aber deutlich fat-tailed und schief.
- Der Gipfel der Gewinn- und Verlustfunktion dieses VIX-Trades liegt nahe 0,75 Standardabweichungen, dem theoretischen Punkt von Gleichung 8.46.
- Abbildung 11.1 zeigt den VIX und die 30-Tage-realisierte Volatilität des S&P 500, um zu betonen, dass die implizite Volatilität im Allgemeinen höher ist als die realisierte.
- Die Volatilitätsprämie ist proportional größer, wenn die implizite Volatilität niedrig ist.
- Der Verkauf von Optionen läuft in stabilen oder fallenden VIX-Umgebungen besser.
- Der Verkauf des 20-Delta-Strangle im zweiten Verfall der QQQ-Optionen, wenn der VIX unter seinem gleitenden Durchschnitt liegt, erbrachte eine annualisierte durchschnittliche Wochenrendite von 21,8 Prozent, eine annualisierte Gesamtrendite von 69,8 Prozent, eine Sharpe Ratio von 1,68 und einen größten prozentualen Drawdown von 10,3 Prozent.
- Der VIX wurde 1993 von der CBOE als Benchmark der Aktienmarktvolatilität eingeführt; 2003 wurde er auf einen modellunabhängigen, vorausschauenden Index umgestellt, den vom S&P-500-Optionsmarkt über die nächsten 30 Tage erwarteten Volatilitätswert, eine diskrete Fassung von Gleichung 12.2.
- Die Indexstände wurden bis zum 2. Januar 1990 zurückgerechnet; die Herleitung des Fair Value ist bei der CBOE verfügbar.
- Soweit der Autor weiß, stammt die erste Untersuchung der diskreten Fassung von Demeterfi et al. (1999), die den Effekt einer endlichen Strike-Zahl prüfen; Carr und Wu (2006) vergleichen die beiden Methoden.
- Nach Gleichung 12.3 ist σ²_VIX gleich (2/T) mal der Summe (ΔX_i durch X_i²) mal exp(rT) mal V(X_i), minus (1/T) mal (F durch X_0 minus 1) zum Quadrat, mit F gleich X_0 plus exp(rT) mal (C_0 minus P_0) und ΔX_i gleich (X_{i+1} plus X_{i−1}) durch 2; T rechnet die CBOE minutengenau.
- Gleichung 12.6 interpoliert die ersten beiden Verfälle auf 30 Tage: VIX gleich 100 mal der Wurzel aus { [T1 σ²_VIX1 mal (NT2 minus N30) durch (NT2 minus NT1) plus T2 σ²_VIX2 mal (N30 minus NT1) durch (NT2 minus NT1)] mal N365 durch N30 }.
- Der Cash-VIX ist kein handelbares Asset; er lässt sich augenblicklich replizieren, braucht dafür aber fortlaufendes Rebalancing, um bei 30 Tagen zu bleiben und wegen der Konkavität der Quadratwurzel.
- VIX-Futures werden seit März 2004 gehandelt, VIX-Optionen seit 2006, und die Futures werden auf den Cash-Wert des VIX abgerechnet.
- Weil der VIX nicht statisch replizierbar ist, gilt Cash-and-Carry nicht; der Fair Value der Futures ist modellabhängig, ein Konsensmodell fehlt, und die Marktpreise schwingen nicht erkennbar um die Modellwerte.
- Nach Simon und Campasano (2012) prognostiziert die Basis die Futures: über dem Cash-VIX tendieren sie zu fallen, darunter zu steigen, entgegen rationalen Erwartungen, nach denen die Futures unverzerrte Prognosen des künftigen Cash-VIX wären.
- Von 2006 bis 2011 mittelte der VIX 23,7, die ersten beiden Futures 23,8 und 24,4, das Hoch war 81,1 und das Tief 9,9; der Frontmonat lief nur von 10,3 bis 69,0, die Front-Basis mittelte 0,66 bei Dezilen von −1,40 und 2,01.
- VXX besteht seit Januar 2009 und rollt täglich ein Dreißigstel vom Front-Future in den zweiten; VXZ besteht seit Februar 2009 und nutzt den vierten und den siebten Future.
- Der VXV ist der sonst wie der VIX berechnete Drei-Monats-Index; IVTS ist VIX geteilt durch VXV.
- Die implizite Volatilität der VIX-Optionen liegt tendenziell über der anschließenden realisierten Volatilität; Barnea und Hogan (2012) messen von Oktober 2006 bis November 2010 im Mittel 3,26 Prozent.
- Zum Vergleich mit dem Gesamtmarkt notierte der VIX bei 16,5.
- Gegenüber der eigenen Volatilitätsprognose von 12,6 Prozent ergab das einen Edge von 31 Prozent.
- Dieser Spread lag etwas höher als üblich, aber nicht dramatisch.
- Der VIX misst die implizite Volatilität von Optionen auf den S&P 500 und wird oft als Angstmaß bezeichnet.
- Der VIX läuft gewöhnlich entgegengesetzt zum S&P 500. Ein steigender VIX fällt gewöhnlich mit einem schwächeren Aktienmarkt zusammen.
- Steigende Volatilität ist für die meisten Aktien negativ. Basiskonsumgüter und Versorger profitieren davon. Der VIX ist positiv mit der relativen Performance der Basiskonsumgüter korreliert.
- Den VIX kann man über eine Exchange-Traded Note kaufen, um sich gegen einen fallenden Aktienmarkt abzusichern. Ein steigender VIX ist auch eine gute Zeit, defensive Dividendenaktien zu kaufen.

## Funktionsweise

- Basiskonsumgüter werden bei steigender Volatilität aus zwei Gründen gesucht: sie sind defensiv, weil sie nicht am Auf und Ab des Konjunkturzyklus hängen, und sie zahlen Dividenden, die den Schlag eines durch steigende Volatilität fallenden Aktienmarkts dämpfen.

## Voraussetzungen


## Anwendung im Trading

- Die lineare Ratio-Strategie mit 15 Tagen Lookback erzielt auf VX vom 27. Oktober 2008 bis zum 23. April 2012 eine annualisierte Rendite von 17,7 Prozent bei einer Sharpe Ratio von 1,5 und lief vor Oktober 2008 deutlich schlechter.
- Die Regression ES mal 50 gleich minus 0,3906 mal VX mal 1.000 plus 77.150 Dollar hat eine Residuen-Standardabweichung von 2.047 Dollar.
- Long 0,3906 VX und long ein ES soll ein stationäres Portfolio sein.
- Die Bollinger-Band-ähnliche Strategie auf diesem Portfolio erzielt vom 29. Juli 2010 bis zum 8. Mai 2012 eine annualisierte Rendite von 12,3 Prozent bei einer Sharpe Ratio von 1,4.
- Vom 29. Juli 2010 bis zum 7. Mai 2012, einem Zeitraum, der nicht für die Hedge Ratio verwendet wurde, beträgt die annualisierte Rendite 6,9 Prozent bei einer Sharpe Ratio von 1.
- SPY korreliert mit dem VIX-Spot passend, gehandelt wird aber ES, weil Futures leichter zu handeln sind als ein ETF.
- Das Kapitel zur Mean Reversion von Währungen und Futures gipfelt im VX-Future, der die Grundlage einiger recht lukrativer Strategien bilden kann.
- Hohe VIX-Stände zeigen nach jüngeren Studien zum VIX und zum S&P 500 gewöhnlich einen überverkauften Markt an, fallen mit Markttiefs zusammen und bieten Gelegenheiten für Long-Positionen.
- Niedrige Indexstände signalisieren einen überkauften Markt, fallen gewöhnlich mit einer Marktdecke zusammen und sind ein Zeitpunkt, Short-Positionen zu suchen.
- Ein Trader nutzte den VIX als Maß: Fiel er unter ein bestimmtes Niveau, zog er den Aktienindexhandel zurück und suchte Setups in Einzelaktien, die überdurchschnittliches Volumen handelten.
- Diese Regel antwortete auf das Zerdrücken der Volatilität über die Assets im Gefolge aktivistischer Zentralbankpolitik, bei dem die Momentum-Fortsetzung über Jahre fehlte.
- In ruhigen Märkten mit niedrigem VIX wird ein Momentum-Trader, der Ausbrüche in Richtung von Volumen und Volatilität reitet, häufig hin- und hergeworfen und aus Trades genommen.
- Sinclair kauft oder verkauft den VIX, nachdem er um einen bestimmten Betrag von seinem gleitenden Durchschnitt abgewichen ist. Das ist keine realistische Handelsidee, sondern ein Test, ob Gleichung 8.46 noch etwas trägt, wenn die vereinfachenden Annahmen fehlen.
- Aggressives Scalping kann mehr Gewinn erzeugen. Weil das linke Ende der Kurve viel schneller abfällt, ist es wahrscheinlich sicherer, etwas seltener als optimal zu handeln.
- Abbildung 11.6 zeigt die Gewinne aus dem Verkauf des 20-Delta-Strangle in den QQQ-Optionen der zweiten Fälligkeit nur dann, wenn der VIX unter 35 liegt.
- Dieser Verkauf bei einem VIX unter 35 erzielte eine annualisierte durchschnittliche Wochenrendite von 17,8 Prozent.
- Dieser Verkauf bei einem VIX unter 35 erzielte eine annualisierte Gesamtrendite von 41,7 Prozent.
- Die Sharpe Ratio dieses Verkaufs bei einem VIX unter 35 betrug 1,30.
- Das Ergebnis ist gegenüber dem konkret gewählten VIX-Niveau und gegenüber dem Instrument, das die implizite Volatilität misst, ziemlich robust.
- Eine weitere Variante verkauft Optionen nur, wenn der VIX unter einem exponentiell gewichteten gleitenden Durchschnitt mit Decay-Faktor 0,95 liegt.
- Diese Variante schneidet deutlich besser ab; die Ergebnisse zeigt Abbildung 11.7.

## Regeln und Kriterien

- Liegt der VX-Frontkontrakt um 0,1 Punkte mal der Zahl der Handelstage bis zum Settlement über dem VIX, werden 0,3906 Frontkontrakte VX und ein Frontkontrakt ES geshortet und einen Tag gehalten.
- Liegt der VX-Frontkontrakt um dieselbe Schwelle unter dem VIX, werden 0,3906 Frontkontrakte VX und ein Frontkontrakt ES gekauft und einen Tag gehalten.
- Die Hedge Ratio folgt der Preisregression in Gleichung 5.11 und nicht der Renditeregression von Simon und Campasano 2012, das Settlement ist der Tag nach dem Kontraktverfall.
- Der Basis-Trade wird nur eröffnet, wenn die erwartete tägliche Konvergenz größer als 0,1 VIX-Punkte ist, und er wird fünf Tage gehalten: über dem Cash wird der Front-Future verkauft, darunter gekauft.
- Ungehedgt war der mittlere Gewinn der Shorts 656 Dollar bei 53 Gewinnern und 29 Verlierern, der der Longs 1040 Dollar bei 22 Gewinnern und 20 Verlierern.

## Risiken und Grenzen

- Das Future-Preismodell mit konstanter Roll-Rendite gilt nur, wenn der Basiswert ein gehandeltes Asset ist; der VIX ist keines, und die Log-VX-Preise gegen die Restlaufzeit liegen nicht auf einer Geraden.
- Alternative Formeln für VX, etwa von Dupoyet, Daigler und Chen 2011, erklären nach dem Befund des Autors die mean-reverting Eigenschaft der VX-Kalender-Spreads nicht.
- Um die Finanzkrise 2008 wechselt das Regime von VIX und seinen Futures.
- Von August 2008 bis 2012 ist die Volatilität bei gegebenem Indexstand niedriger als von 2004 bis Mai 2008, die Spannweite der Volatilitäten aber größer.
- Backtests solcher Indikatoren sind wegen seltener Paniken anfällig für Data-Snooping.
- Kein Finanzindikator sagt natürliche oder andere nichtfinanzielle Katastrophen voraus.
- Die rohen Kennzahlen des Filters, der nur bei einem VIX unter 35 verkauft, wirken nicht stark verbessert.
- Der Gewinn-Verlust-Verlauf dieses Filters ist deutlich glatter.
- Dieser Filter vermeidet die furchtbare Volatilität von 2008.
- Der größte prozentuale Drawdown des Verkaufs des 20-Delta-Strangle nur bei einem VIX unter 35 betrug 31,4 Prozent.
- Das Ergebnis des Filters, der nur bei einem VIX unter seinem gleitenden Durchschnitt verkauft, ist erheblich weniger robust als der Filter über das VIX-Niveau.
- Die Turbulenz von 2008 lässt sich mit fast jeder Wahl des gleitenden Durchschnitts vergleichsweise einfach vermeiden.
- Phasen, in denen der VIX in einer Spanne oszilliert, etwa von 2000 bis 2003, sind nicht einfach zu handhaben.
- Der Moving-Average-Filter übertrifft den Niveaufilter vor allem wegen der Ergebnisse vor 2004.
- Nach 2004 verdoppeln beide Strategien ihr Equity-Niveau.
- Diese besondere Wahl des gleitenden Durchschnitts funktionierte gut im oszillierenden VIX-Regime; es ist nicht sicher, ob das allgemein gilt.

## Beispiele

- Die Buy-on-Gap-Aktienstrategie aus Kapitel 4 hatte vom 11. Mai 2006 bis 24. April 2012 etwa 8,7 Prozent annualisierte Durchschnittsrendite und eine Sharpe Ratio von 1,5.
- Lag der VIX des Vortags über 35, einer üblichen Schwelle für hoch riskante Phasen, betrug die annualisierte Durchschnittsrendite dieses Tages 17,2 Prozent bei einer Sharpe Ratio von 1,4; die Strategie profitiert also von diesem sogenannten Risiko.
- Die FSTX-Opening-Gap-Strategie hatte vom 16. Juli 2004 bis 17. Mai 2012 etwa 13 Prozent annualisierte Durchschnittsrendite und eine Sharpe Ratio von 1,4.
- Bei einem VIX des Vortags über 35 fallen diese Werte auf 2,6 Prozent und eine Sharpe Ratio von 0,16; der VIX sagt hier, am Folgetag nicht zu handeln.
- Die im Kapitel genannte weltweite Finanzkrise ging mit einem starken Anstieg der Marktvolatilität einher, unter anderem des Volatilitätsindex VIX der Chicago Board Options Exchange, und mit starken Rückgängen der Marktindizes.
- Das Rechenbeispiel setzt einen Indexpreis von 863,40 voraus, eingeklammert von den Ausübungspreisen 860 und 870. Der nächste Kontrakt, Monat 1, hat noch 14 Tage bis zum Verfall, der zweite Kontrakt hat noch 42 Tage.
- Zwischen Januar und Mai 2008 war die Gesamtmarktvolatilität, gemessen am VIX, deutlich gesunken. Die Frage war, ob diese Volatilität von Tag zu Tag sich auch in niedrigere Volatilität für sehr kurze Zeitebenen übersetzt.
- Im S&P-E-Mini betrug die mediane Hoch-Tief-Spanne der Halbstundenperioden im Januar bei hohem VIX 0,60 Prozent und im Mai bei niedrigerem VIX 0,28 Prozent. Für den aktiven Daytrader liefen die Märkte im Mai nur halb so weit.
- Abbildung 3.5 zeigt den VIX und sein Mittel von 2000 bis 2003, Abbildung 3.6 von 2004 bis 2006; beide Fenster sind mean-reverting, aber zu einem sehr verschiedenen Mittel.
- Die positive Korrelation von VIX und dem Verhältnis XLP zu S&P 500 galt besonders in den Bärenmarktjahren 2000 bis 2002, wieder 2008, als ein springender VIX Geld in defensive Aktien schob, und 2011, als Basiskonsum zu den stärksten Sektoren gehörte.
- Im August 2011 fiel ein springender VIX mit einem scharfen Rückgang der US-Aktien zusammen, und das Verhältnis XLU zu S&P 500 sprang. Versorger waren der stärkste Sektor des Jahres. Im Oktober begann das Verhältnis zu fallen, als der VIX zurückging und der S&P 500 sich erholte.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-008-p134-p153|S. 134–153]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 172–191 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-010-p172-p191|S. 172–191]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 72–86 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-006-p072-p086|S. 72–86]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 97–114 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-006-p097-p114|S. 97–114]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 276–295 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-016-p276-p295|S. 276–295]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 1–19 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-001-p001-p019|S. 1–19]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 53–65 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-005-p053-p065|S. 53–65]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 163–175 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-013-p163-p175|S. 163–175]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 226 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-019-p226-p226|S. 226]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 229 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-022-p229-p229|S. 229]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 230–231 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-023-p230-p231|S. 230–231]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 235–242 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-027-p235-p242|S. 235–242]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 251 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-036-p251-p251|S. 251]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 197–216 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-012-p197-p216|S. 197–216]]

## Verwandte Themen
