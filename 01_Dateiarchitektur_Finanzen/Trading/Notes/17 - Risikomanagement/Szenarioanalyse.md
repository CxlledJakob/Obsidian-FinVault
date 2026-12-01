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
aktualisiert: 2026-12-01
---

# Szenarioanalyse


## Kurzdefinition

- Ein Szenario ist die Proforma unter einer bestimmten Bedingung. Die Szenarioanalyse wiederholt die Proforma unter alternativen Zukünften.
- Ein Value-at-Risk-Profil ist die Verteilung der Werte über die möglichen Ergebnisse, also wie der Wert vom erwarteten Wert abweichen kann. Es ist nicht das VaR eines Handelportfolios.
- In der Szenarioanalyse werden erwartete Cashflows und Assetwerte unter verschiedenen Szenarien geschätzt, um die Wirkung des Risikos auf den Wert zu sehen. Die engste Form betrachtet den besten Fall, den wahrscheinlichsten Fall und den schlechtesten Fall, danach wird die Analyse verallgemeinert.

## Kernaussagen

- Statt der Geschichte sollen Szenarien simuliert werden, denn ein gewöhnlicher Backtest ist eine historische Simulation und lässt sich leicht überfitten.
- Die Geschichte ist nur der realisierte Zufallspfad und hätte völlig anders sein können.
- Eine Strategie soll unter einer breiten Spanne von Szenarien profitabel sein, nicht nur auf dem anekdotischen historischen Pfad.
- Das Ergebnis von Tausenden Was-wäre-wenn-Szenarien zu überfitten ist schwerer.
- Vergangene Beobachtungen lassen sich auch dazu nutzen, Szenarien zu simulieren, die in der Vergangenheit nicht eingetreten sind; dieser weitere Gebrauch ist viel weniger bekannt als die historische Simulation.
- Das Ziel der Backtest-Cross-Validation ist nicht historisch genaue Performance, sondern künftige Leistung aus einer Reihe von Out-of-Sample-Szenarien.
- Die Cross-Validation prüft k alternative Szenarien, von denen nur eines der historischen Folge entspricht.
- Das CV-Ergebnis zeigt nicht, wie die Strategie in der Vergangenheit gelaufen wäre, sondern wie sie künftig unter verschiedenen Stressszenarien abschneiden kann.
- Tabelle B.6 vergleicht 60/40- und Parity-Portfolios mit und ohne zwölfmonatiges absolutes Momentum insgesamt und nach Dekaden, 1974 bis 2012. Das Parity-Portfolio mit absolutem Momentum hält durchgehend die höchste Sharpe Ratio und den niedrigsten Drawdown.
- Bei niedrigem Wachstum und niedriger Inflation können Anleihen das Portfolio tragen. Bei hoher Inflation und hohem Wachstum können Aktien und REITs es tragen.
- Die Differenz der Monatsrenditen des Parity-Portfolios mit und ohne zwölfmonatiges absolutes Momentum zeigt 2008 bis 2009 etwas höhere Volatilität. Die Trendlinie der durchschnittlichen Renditedifferenz blieb über die Zeit konstant.
- Von 1900 bis 2012 lag die Wahrscheinlichkeit einer negativen Realrendite des 60/40 bei 35 Prozent für ein Jahr, 20 Prozent für fünf Jahre und 10 Prozent für zehn Jahre, bei einem realen Maximum Drawdown von 66 Prozent.
- Abbildung B.13 zerlegt den Maximum Drawdown in Fenster von 1, 3, 6 und 12 Monaten. Abbildung B.14 zeigt ihn im rollierenden Fünfjahresfenster von 1979 bis 2012. Abbildung B.18 zeigt die Quartilsspannen der rollierenden Zwölfmonatsrenditen, 1975 bis 2012.
- Staatliche Eingriffe lassen sich in der Szenarioanalyse berücksichtigen. Mit der Expectations-Infrastruktur lässt sich die mögliche Wirkung auf den Shareholder Value beziffern.
- Basisraten dienen dazu, große Kursbewegungen zu beurteilen und die Wahrscheinlichkeit der Ausgänge zu beziffern. Sie geben eine Orientierung für Kauf, Verkauf oder Halten.
- Untersucht wurden 5.400 Fälle über 25 Jahre, in denen eine Aktie an einem Tag um 10 Prozentpunkte gegenüber dem S&P 500 fiel, getrennt nach Gewinnereignissen und Ereignissen ohne Gewinnmeldung.
- Vor dem Rückgang wurden Momentum, Bewertung und Qualität gemessen. Zusätzliche Faktoren verkleinern die Referenzklassen, machen die Beobachtungen aber ähnlicher.
- Berechnet wurden die durchschnittlichen Überschussrenditen der folgenden 30, 60 und 90 Handelstage.
- Parallel dazu 6.800 eintägige relative Kursgewinne von mindestens 10 Prozentpunkten über ein Vierteljahrhundert. Anstiege infolge von Übernahmen wurden entfernt, weil Gewinne sonst schwerer zu deuten sind als Verluste.
- Kaufsignale waren häufiger bei schwachem Momentum und attraktiver Bewertung, Verkaufssignale häufiger bei positivem Momentum und einer Bewertung mit hohen Erwartungen.
- Der Kategoriedurchschnitt ist nur eine naive Vorgabe. Jede Kategorie hat eine Renditeverteilung, und die Überschussrendite im Einzelfall kann vom Mittel abweichen.
- Die für die Bewertung zentrale Proforma prognostiziert die erwarteten Ausgänge. Erwartungswerte sind Durchschnitte über die gesamte Spanne möglicher Ausgänge, und die Proforma kann alle diese Ausgänge abbilden.
- Die Szenarioanalyse ist das Gegenstück des Bewertungsrasters der einfachen Prognose auf der Stufe der vollen Prognose.
- Sie zeigt das Aufwärts- und Abwärtspotenzial und bewertet das fundamentale Risiko. Sie bildet Unsicherheit ab, beseitigt sie aber nicht. Aktienanlage bleibt riskant.
- Beispielfragen sind ein Umsatzwachstum von 4 statt 5 Prozent und ein Rückgang der prognostizierten Gewinnmarge auf 6 Prozent.
- Mit Verständnis des Risikos steuert der Manager das Risiko durch Szenarioplanung. Er legt die möglichen Szenarien an und plant, wie das Geschäft in jedem Szenario zu führen ist, einschließlich Anpassung bei pessimistischen Ausgängen und Umgang mit Wachstum.
- Diese kontingente Planung erzeugt detailliertere Szenarien. Die Value-at-Risk-Analyse hilft, Pläne zu formulieren und auf das Risiko zu prüfen, das sie enthalten.
- Politisches Risiko durch Regierungs- oder Regulierungswechsel kann dazu führen, Umsatzausgänge für Kombinationen aus BIP und politischem Ausgang zu spezifizieren.
- Die Analyse lässt sich auf längere Horizonte ausdehnen: wo die Firma in drei oder fünf Jahren unter verschiedenen Szenarien steht. Extreme Tail-Ereignisse werden selten beobachtet, ihr Effekt lässt sich aber modellieren.
- Beispielfragen: Was müsste geschehen, damit der Aktienkurs um 20 Prozent fällt, wie wahrscheinlich das ist und wo die kritischen Risiken liegen.
- Der Wert einer Anpassungsoption wird erfasst, indem mehr Umsatzausgänge und kompliziertere Asset-Turnover-Treiber spezifiziert und Wahrscheinlichkeiten zugewiesen werden. Auch der Liquidationswert kann einbezogen werden.
- Wachstumsoptionen werden erfasst, indem Umsatz-, Margen- und Asset-Turnover-Szenarien bei Ausübung angelegt und mit Wahrscheinlichkeiten versehen werden.
- Das Growth-Return-Profil zeigt, wie sich die erwartete Rendite aus dem Kauf zum Marktpreis mit der Wachstumserwartung ändert. Der Achsenabschnitt ist die erwartete Rendite ohne Wachstum.
- Die stilisierten Beispiele ignorieren Kostenrisiko, das Risiko aus Operating-Liability-Leverage und andere Faktoren neben dem BIP-Wachstum. Sie beruhen auf einer Umsatzverteilung für nur eine Periode.
- Firmen mit ähnlichen Value-at-Risk-Profilen werden einer Risikoklasse zugeordnet. Innerhalb der Klasse werden die Growth-Return-Profile verglichen.
- Die Pro-forma-Analyse prognostiziert künftige Liquiditäts-, Solvenz- und operative Kennzahlen, die zum Ausfall führen, und explizit die Fähigkeit, Cash für den Schuldendienst zu erzeugen. Sie nutzt die volle Information, nicht nur die aktuellen Kennzahlen.
- Ausfall tritt ein, wenn der für den Schuldendienst verfügbare Cash kleiner ist als die Anforderung. Verfügbarer Cash ist Free Cashflow minus Nettodividenden. Die Anforderung umfasst Zins, Vorzugsdividende, Nettotilgung und Leasing.
- Ein einzelnes Ausfallszenario genügt nicht. Andere operative und Finanzierungsannahmen sind möglich, darunter andere Dividenden und neue Schuldaufnahme.
- Die Schritte sind: Profile des verfügbaren Cash für alle Szenarien, die Schuldendienst-Anforderung festlegen, den Default Point identifizieren und die Wahrscheinlichkeit der Ausfallszenarien beurteilen.
- Weil jährlich bedient werden muss, wird ein Profil je künftigem Jahr erzeugt, besonders in Jahren großer Fälligkeiten.
- Die Ausfallwahrscheinlichkeit ist die Summe der Wahrscheinlichkeiten der ausfallenden Szenarien. Formal ist sie die Wahrscheinlichkeit, dass der verfügbare Cash kleiner ist als die Anforderung. Dieses Maß ist die Distanz zum Ausfall und die Basis für den Kreditpreis.
- Die Default-Planung ist Teil der Szenarioplanung. Eine im Beispiel eingebettete Strategie ist, die Dividende zu streichen, um mehr Cash für den Schuldendienst zu erzeugen.
- Die Default-Planung ist Teil der Szenarioplanung. Jede Finanzierungsstrategie erzeugt eine andere Menge von Ausfallszenarien und ein anderes Value-at-Risk-Profil.
- Die Treasurerin plant das wahrscheinlichste Szenario und kontingent die Abweichungen, einschließlich der Verwendung eines Cash-Überschusses und der Deckung eines Cash-Mangels.
- Ein Default-Szenario ist eine Prognose, unter der die Firma ausfällt. Die Default-Strategie ist der Plan zum Umgang mit dem Ausfall.
- Das Value-at-Risk-Profil der Schuld zeigt den für den Schuldendienst verfügbaren Cash unter alternativen Szenarien und identifiziert die Ausfallszenarien.
- Im PPE-Beispiel streicht Szenario 2 die Dividende, um mehr Cash für den Schuldendienst zu erzeugen. Weitere Strategien ändern die Operationen, die Finanzierung, den Vermögensverkauf oder das Hedging.
- Analoge sind keine absolute Prognose. Sie sind eine Straßenkarte zu wahrscheinlicheren Ausgängen in verschiedenen Szenarien. Genutzt wird, was man weiß, statt zu raten, was man nicht weiß.
- Ein brauchbares Szenario verbindet hohe historische Korrelation mit einem ähnlichen wirtschaftlichen Umfeld. Rund 80 Prozent Korrelation in zwei Erholungsphasen ist aussagekräftiger als ein Vergleich über verschiedene Klimata.
- Queries fragen, wie Assets bei früheren Vorfällen desselben Ereignisses gelaufen sind. Auch sie sagen den nächsten Ausgang nicht sicher voraus.
- Discounted Cashflow und relative Bewertung fassen das Risiko in einer Zahl zusammen, ein höherer Diskontsatz, niedrigere Cashflows oder ein Abschlag auf den Wert, und verlangen oft unrealistische Annahmen über die Natur des Risikos. Die Szenarioanalyse gibt stattdessen den Wert unter einzelnen Ausgängen an.
- Die einfachste Fassung schätzt den Wert im besten Fall, im wahrscheinlichsten Fall und im schlechtesten Fall. Danach wird die Analyse auf allgemeinere Szenarien erweitert.
- Entscheidungsbäume sind der vollständigere Weg für sequenzielles Risiko. Monte-Carlo-Simulationen sind der vollständigste der drei Wege, das Risiko über das Spektrum zu beurteilen.
- Die erwarteten Cashflows sind entweder der wahrscheinlichkeitsgewichtete Durchschnitt aller Szenarien oder die Cashflows des wahrscheinlichsten Szenarios. Der erste Weg ist präziser und wird selten genutzt, weil er weit mehr Information verlangt. In beiden Fällen weichen andere Szenarien nach oben oder unten von den Erwartungen ab.
- Die Szenarioanalyse schätzt erwartete Cashflows und Assetwerte unter verschiedenen Szenarien, um die Wirkung des Risikos auf den Wert besser zu sehen, statt alle Ausgänge in einem einzelnen Erwartungswert zu bündeln.
- Im engsten Best-und-schlechtester-Fall werden nur drei Szenarien betrachtet, der beste, der wahrscheinlichste und der schlechteste Fall, und alle anderen ignoriert. Auch mehrere Szenarien sind keine vollständige Erfassung aller möglichen Ausgänge.
- Die Summe der Wahrscheinlichkeiten der betrachteten Szenarien kann unter eins liegen. Bei Entscheidungsbäumen und Simulationen muss sie eins ergeben. Deshalb lässt sich dort ein Erwartungswert über die Ausgänge berechnen, der mit der einzelnen risikoadjustierten Schätzung vergleichbar ist.
- Die Szenarioanalyse ist immer nur eine Ergänzung der risikoadjustierten Bewertung, weil sie nicht das volle Spektrum der möglichen Ausgänge betrachtet.
- Szenarioanalyse und Entscheidungsbäume werden um diskrete Ausgänge gebaut. Simulationen passen besser zu stetigem Risiko. Von den beiden diskreten Verfahren passt der Entscheidungsbaum besser zu sequenziellem Risiko, die Szenarioanalyse leichter zu Risiken, die gleichzeitig eintreten.
- Korrelierte Risiken lassen sich in der Szenarioanalyse subjektiv bündeln. Das Hochzinsszenario enthält zugleich langsameres Wirtschaftswachstum, das Niedrigzinsszenario höheres. Im Entscheidungsbaum sind korrelierte Risiken schwer abzubilden. Simulationen können die Korrelationen ausdrücklich modellieren, wenn man sie schätzen und prognostizieren kann.
- Bei neuem und unberechenbarem Risiko fallen Analysten auf die Szenarioanalyse zurück, trotz ihrer unsystematischen und subjektiven Behandlung des Risikos.
- Werden die drei Verfahren als Ergänzung genutzt, bleiben die Cashflows erwartete und nicht risikoadjustierte Cashflows, und der Diskontsatz ist risikoadjustiert. Der risikofreie Satz kann erwartete Cashflows nicht abzinsen. Der risikoadjustierte Satz darf sich je nach Ausgang ändern.

## Funktionsweise

- Eine Antwort auf die Frage nach einem Stressszenario ist, die Beobachtungen in ein Testset mit dem gewünschten Zeitraum und ein Trainingsset mit dem Rest zu teilen.
- Für jeden Zeitraum des Backtests wird die Leistung eines Klassifikators simuliert, der alles außer diesem Zeitraum kannte.
- Eine Analyse des erwarteten Werts braucht Wahrscheinlichkeiten für Szenarien des Wertauslösers, typischerweise des Umsatzwachstums, und Ergebnisse aus der Expectations Infrastructure; eine Revisionschance entsteht, wenn der Markt ein Ergebnis übersieht oder seine Wahrscheinlichkeit zu hoch oder zu niedrig ansetzt.
- Makroschocks, scharfe Änderungen von Rohstoffpreisen wie Öl, Naturkatastrophen wie Hurrikans und Erdbeben, Inflation, geopolitische Unruhe und Notenbankpolitik, lassen sich über die Branchenkarte auf Wirtschaft, Branche und Firma und dann auf Umsatz, operative Kosten und Investitionen sowie auf die sechs Wertfaktoren bis zu Umsatzwachstum, operativer Marge und inkrementeller Investitionsquote durchrechnen.
- Zahlenmäßige Wahrscheinlichkeiten sind Wörtern vorzuziehen: dem Ausdruck reale Möglichkeit ordneten Tausende Menschen Werte zwischen 25 und 85 Prozent zu, etwa statt einer vagen Formulierung eine Wahrscheinlichkeit von 70 Prozent, dass das Umsatzwachstum im nächsten Jahr 10 Prozent übersteigt.
- Wegweiser prüfen die These unterwegs: die genannte Wachstumsrate sollte mit der genannten Häufigkeit eintreten, abweichende Ergebnisse sind der Anlass, die These zu revidieren, und ein Grund zum Ausstieg ist, dass die Analyse danebenliegt.
- Das Profil entsteht, indem für jedes mögliche Ergebnis ein Pro-forma-Abschluss gerechnet und daraus ein Wert abgeleitet wird.
- Fünf Schritte: ökonomische Faktoren identifizieren, die auf die Risikotreiber wirken; Schutzmechanismen in der Firma erkennen; die Wirkung auf die fundamentalen Risikotreiber festlegen; Pro-forma-Abschlüsse für alternative Szenarien rechnen; für jedes Szenario den Residual Operating Income und den Wert mit dem risikofreien Satz berechnen.
- Wer die Operationen bewertet, braucht nur die operativen Treiber. Wer auf dem vollen Residualgewinn bewertet, braucht operative und Finanzierungstreiber.
- Die Bewertung im Beispiel behandelt jedes Ergebnis als ewige Rente: Wert der Operationen gleich Net Operating Assets plus prognostizierter Residual Operating Income geteilt durch 0,06.
- Der erwartete Wert einer Ergebnismenge ist die Summe aus jedem Ergebnis mal seiner Wahrscheinlichkeit.
- Eine Schätzmethode für die Varianz des Projektbarwerts weist Marktszenarien Wahrscheinlichkeiten zu, schätzt unter jedem Szenario Cashflows und einen Barwert und berechnet dann die Varianz über diese Barwerte.
- Alternativ werden Verteilungen für die einzelnen Inputs geschätzt, etwa Marktgröße, Marktanteil und Gewinnmarge, und die Varianz der resultierenden Barwerte per Simulation ermittelt.
- Der Simulationsweg passt am besten, wenn nur eine oder zwei Quellen die künftigen Cashflows wesentlich unsicher machen. Verteilungen für Marktgröße und Marktanteil stammen oft aus Markttests.
- Der Best Case lässt sich auf zwei Arten bauen. Entweder wird jeder Input auf sein bestes oder schlechtestes Ergebnis gesetzt, oder es wird die zulässige Kombination der Inputs gewählt, die den höchsten Wert ergibt. Die erste Art kann unzulässig sein, weil hohes Umsatzwachstum niedrigere Preise und niedrigere Margen verlangen kann. Die zweite ist realistischer und aufwendiger.
- Vier Bestandteile tragen die Analyse. Erstens die zwei oder drei entscheidendsten Faktoren, etwa die Konjunktur bei einem Autobauer mit einem neuen Werk, die Reaktion der Wettbewerber bei einem neuen Konsumprodukt oder das Verhalten der Aufsicht bei einem regulierten Unternehmen. Zweitens die Zahl der Szenarien je Faktor. Drittens die Cashflows des Assets unter jedem Szenario. Viertens die Wahrscheinlichkeiten.
- Mehr Szenarien sind realistischer und schwerer zu unterscheiden. Cashflows unter fünf Szenarien zu schätzen ist leichter als unter fünfzehn. Die Zahl hängt davon ab, wie verschieden die Szenarien sind und wie gut sich die Cashflows darunter prognostizieren lassen.
- Für makroökonomische Szenarien zu Wechselkursen, Zinsen und Wirtschaftswachstum kann man auf Prognosedienste zurückgreifen. Für Branche und Wettbewerber braucht man Kenntnis der Industrie. Die Wahrscheinlichkeiten summieren sich nur dann auf eins, wenn die Szenarien das volle Spektrum abdecken. Bei einer Teilmenge lässt sich kein Erwartungswert rechnen.
- Das Ergebnis sind die Werte unter jedem Szenario und, wenn die Wahrscheinlichkeiten vorliegen, der Erwartungswert über die Szenarien. Sind die Szenarien unvollständig, gibt es keinen Erwartungswert.
- In der Theorie lassen sich zahlreichen Cashflow-Szenarien Wahrscheinlichkeiten zuordnen und zum Erwartungswert verrechnen, Wahrscheinlichkeit mal Barwert, summiert. In der Praxis begnügt man sich wegen der Schwierigkeit dieser Zuordnung mit wenigen wahrscheinlichen Szenarien.
- Die Sensitivitätsanalyse prüft die Wirkung verschiedener Cashflow-Prognosen und verschiedener Diskontsätze auf den Barwert. Ändern bescheidene Annahmen den NPV erheblich, ist Vorsicht geboten.
- Die Zukunft ist außer in ziemlich weiten Grenzen nicht prognostizierbar. Was schiefgehen kann, übersteigt zahlenmäßig das, was gut gehen kann.
- Michael Price unterscheidet drei Phasen der Insolvenz mit unterschiedlichem Risiko und unterschiedlicher Berechenbarkeit: direkt nach dem Antrag die größte Unsicherheit und die besten Schnäppchen, während der Planverhandlung mehr Information bei bleibender Unsicherheit über die Behandlung der Klassen, und zwischen fertigem Plan und Austritt die niedrigsten, aber berechenbarsten Renditen.
- Die dritte Phase dauert gewöhnlich drei Monate bis ein Jahr, sofern der Plan nicht angefochten, von einer Klasse abgelehnt wird oder an einer Schlüsselbedingung scheitert, und ähnelt am ehesten einer Risk-Arbitrage-Anlage.
- Voll gedeckte ungesicherte Ansprüche werden zu Nullkuponanleihen: Pari kommt am Ende, die Rendite hängt von der Dauer ab, und der pessimistischere Käufer zahlt weniger für dieselbe Rendite.
- Der Schuldner will nach der Reorganisation maximales Cash und minimale Schuld und hohe Investitionen während Chapter 11; die Gläubiger wollen maximale Ausschüttungen und lehnen überhöhte Investitionen ab. Der Konflikt wird in der Planverhandlung und zuletzt vom Insolvenzgericht gelöst.
- Ein Plan braucht die Zustimmung des Insolvenzrichters sowie die Mehrheit der Anzahl und zwei Drittel des Dollarbetrags jeder Gläubigerklasse.

## Voraussetzungen


## Anwendung im Trading

- Im Kimberly-Clark-Fall werden verschiedene Zukunftsszenarien durchgespielt, und es wird beobachtet, wie sich Profitabilität, Wachstum, Cashflows und der Wert je Aktie ändern. Ein neues Szenario verlangt nur geänderte Eingaben im Tabellenblatt.
- Die Profile einzelner Firmen gehen in das Risikoprofil eines Portfolios ein. Portfolios lassen sich so bauen, dass sie einer Risikoart ausgesetzt sind und andere durch Diversifikation klein halten.
- Der Anleger meidet Firmen mit bestimmten Risikomerkmalen und schließt einzelne Expositionen mit Finanz- und Rohstoffhedges, etwa das Zinsrisiko einer hoch gehebelten Ölfirma bei gewünschtem Ölpreisrisiko.
- Die Spanne zwischen bestem und schlechtestem Wert, skaliert mit der Größe, misst das Risiko. Riskantere Anlagen haben die größere Spanne. Anleger, die Ausstrahlung auf das Portfolio fürchten, lesen die Folgen am schlechtesten Fall ab.
- Die wertvollste Information ist die Spanne der Werte über die Szenarien. Riskantere Assets schwanken darüber stärker, sicherere bleiben stabiler. Zusätzlich zeigt die Analyse, welche Inputs den Wert am stärksten bewegen. Liegt der Wert in manchen Szenarien deutlich niedriger, lässt sich nach Absicherungen dagegen suchen.
- Schon das Durchdenken der Szenarien prüft, wie der Wettbewerb unter verschiedenen makroökonomischen Umfeldern reagiert und was das Abwärtsrisiko am Wert mindert und das Aufwärtspotenzial vergrößert.

## Regeln und Kriterien

- Bei einem kurzfristigen Event-Trade nach einer Query wird der Verlust geschnitten, sobald ein False Positive erkennbar ist und die Position dagegen läuft.
- Diskretes, korreliertes und gleichzeitiges Risiko wird der Szenarioanalyse zugeordnet. Diskretes, unabhängiges und sequenzielles Risiko dem Entscheidungsbaum. Stetiges Risiko den Simulationen.
- In der extremen Form werden bester und schlechtester Fall dem Erwartungswert gegenübergestellt. In der allgemeineren Form wird der Wert unter einer kleinen Zahl wahrscheinlicher Szenarien geschätzt, von optimistisch bis pessimistisch.
- Mit mehr Daten und Rechenleistung ist eine Kapitalbudgetierung mit 20 bis 30 Szenarien nicht ungewöhnlich.
- Mehrere Bewertungsmethoden liefern eine Spanne. Zu nehmen sind die niedrigeren Werte, außer ein starker Grund spricht dagegen.
- Ein Schnäppchen ist auf verborgene Fehler zu prüfen, etwa Eventualverbindlichkeiten, anhängende Prozesse oder ein überlegenes Wettbewerbsprodukt. Ein Haus in den Vororten von Boston, das 1990 mindestens 300.000 Dollar kosten sollte und für 150.000 Dollar angeboten wird, wirft zuerst die Frage auf, was daran falsch ist.
- Vor dem Kauf finanziell angeschlagener Papiere ist jedes der drei Szenarien zu prüfen: der Emittent zahlt Zins und Tilgung weiter, er bietet einen Tausch an, oder er fällt aus und meldet Insolvenz an.
- Die Wirkung der Not auf die Ergebnisse reicht von vorübergehend, mit Erholung auf historische Profitabilität nach Tausch, frischem Kapital oder Reorganisation, bis zu einem dauerhaften Schatten des früheren Geschäfts.

## Risiken und Grenzen

- Overprecision, das übertriebene Vertrauen, den künftigen Verlauf zu kennen, ist ein häufiger Fehler beim Festlegen von Szenarien und Wahrscheinlichkeiten; ein Premortem nach Gary Klein, etwa ein Zeitungsartikel ein Jahr nach einer Übernahme mit den Gründen des Scheiterns, öffnet das Feld der Ergebnisse.
- Tetlock fand, dass Expertenprognosen politischer, sozialer und ökonomischer Ausgänge kaum besser waren als der Zufall und nur geringfügig besser als die von beiläufig informierten Laien, bei höherem Vertrauen als Können; Expectations-Investoren rechnen deshalb nicht damit, besser zu prognostizieren als die Experten, und halten eine Spanne makrogetriebener Ergebnisse offen.
- Best-und-schlechtester-Fall ist meist wenig informativ. Dass ein Asset im besten Fall viel und im schlechtesten wenig wert ist, überrascht nicht. Eine Aktie zu 50 Dollar mit 80 Dollar im besten und 10 Dollar im schlechtesten Fall hat eine so weite Spanne, dass sich kaum beurteilen lässt, ob sie ein gutes Investment ist.
- Die Szenarioanalyse passt zu diskreten Ausgängen. Bei stetigem Risiko oder sehr vielen möglichen Werten werden Szenarien schwer zu setzen.
- Gefahr ist die Doppelzählung. Eine im Erwartungswert unterbewertete Anlage abzulehnen, weil sie in einem Szenario deutlich überbewertet wirkt, zählt Risiko doppelt, das schon im Erwartungswert steckt oder das diversifizierbar ist und in der Entscheidung keine Rolle spielen sollte.
- Mit mehr Szenarien und größerer Unsicherheit wird die Szenarioanalyse komplizierter und potenziell nützlicher.
- Am riskanten Ende des Spektrums liegen Ames Department Stores und Integrated Resources, am risikoarmen Ende die gesicherten Anleihen der Public Service Company of New Hampshire und von Jones & Laughlin Steel.

## Beispiele

- Anleger fragen oft, wie eine Strategie in einem Stressszenario abgeschnitten hätte, das so unvorhersehbar war wie die Krise 2008, die Dotcom-Blase, der Taper Tantrum oder der China-Schrecken 2015 bis 2016.
- Ein Klassifikator, trainiert vom 1. Januar 2009 bis 1. Januar 2017 und getestet vom 1. Januar 2008 bis 31. Dezember 2008, liefert für 2008 keine historisch genaue Leistung, weil das Training Daten nutzt, die erst nach 2008 verfügbar waren.
- Das Ziel dieses Tests war, eine Strategie, die 2008 nicht kannte, einem Stressszenario wie 2008 auszusetzen.
- Die Forscher teilten die frühe Marktreaktion auf die Coronavirus-Pandemie 2020 in drei Phasen: Inkubation vom Jahresbeginn bis 17. Januar, Ausbruch vom 20. Januar bis 21. Februar und Fieber vom 24. Februar bis 20. März, endend am Jahrestief der Aktienmärkte; alle Renditen sind risikobereinigt.
- Nahrung und Lebensmitteleinzelhandel hatten in Inkubation und Ausbruch schwache Renditen und outperformten im Fieber scharf, als der Markt das Ausmaß der Krise nachzog; Hotels, Restaurants und Freizeit lagen anfangs relativ neutral und fielen dann steil.
- Aktien von Firmen mit hoher Verschuldung hatten im Fieber schlechtere Renditen als die mit niedriger Verschuldung; Geschäfte mit hohen Fixkosten wie Hotels und Fluggesellschaften haben tendenziell auch überdurchschnittlichen finanziellen Leverage und standen vor existenziellen Drohungen, Firmen mit hohen Cashbeständen schnitten gut ab, weil sie den Sturm überstehen konnten.
- Sieben BIP-Szenarien von minus 1 bis plus 5 Prozent Wachstum, Wahrscheinlichkeiten 0,1, 0,1, 0,2, 0,2, 0,2, 0,1 und 0,1. Beide Firmen haben denselben Umsatzpfad von 25 bis 175 Millionen Dollar.
- Firma A hat höhere Fixkosten und weniger anpassbare Net Operating Assets. Ihre Werte über die Szenarien laufen von minus 40 bis 484 Millionen Dollar, die von Firma B von minus 31 bis 283 Millionen. A hat eine höhere Wahrscheinlichkeit niedriger und eine höhere Wahrscheinlichkeit hoher Werte.
- Operating Leverage und die Flexibilität des Asset Turnovers bestimmen das Abwärtsrisiko und vergelten es mit Aufwärtspotenzial.
- Die Profile von Firma A und Firma B beruhen auf sieben Szenarien für das BIP-Wachstum. Die erwarteten Umsätze beider Firmen sind 100 Millionen Dollar, zugleich der Median in Szenario 4.
- Das Growth-Return-Profil von Nike bei 74 Dollar im Juli 2010 reicht von 2,80 Prozent erwarteter Rendite bei minus 3 Prozent Wachstum bis 11,05 Prozent bei plus 7 Prozent Wachstum. Ohne Wachstum sind es 5,28 Prozent.
- PPE-Szenario 1: Umsatzwachstum 5 Prozent, Marge 7,85 Prozent, Asset Turnover 1,762, Ausschüttung 40 Prozent. Die Schuld wird bis Jahr 4 getilgt, danach hält die Firma Nettofinanzvermögen. Die Verschuldungskapazität nimmt zu. Kein Ausfall.
- PPE-Szenario 2: Der Umsatz sinkt jährlich um 5 Prozent, die Marge ist 1 Prozent. Das Nettobetriebsvermögen sinkt mit dem Umsatz, aber nicht vollkommen flexibel, der Asset Turnover fällt. Die Dividende entfällt ab Jahr 1. In Jahr 4 stehen 1,42 Millionen gegen 4,25 Millionen Schuldendienst. Ausfall.
- In der abgebildeten Verteilung liegt die Summe der Wahrscheinlichkeiten links vom Default Point bei etwa 3,5 Prozent.
- In der Pro-forma-Übung zahlt die Firma keine Dividende. Szenario a: Umsatzwachstum 4 Prozent je Jahr, die aktuelle operative Marge bleibt, der Asset Turnover ist 1,14. Szenario b: der Umsatz sinkt jährlich um 4 Prozent, die operative Marge fällt auf 2 Prozent, der Asset Turnover auf 0,98, weil manche Vermögenswerte unflexibel sind.
- Die langfristige Schuld ist ein 8-Prozent-Kupon über 695 Millionen Dollar mit Fälligkeit in fünf Jahren. Der gesetzliche Steuersatz ist 38 Prozent. Zu prognostizieren sind der verfügbare Cash und die Schuldendienst-Anforderung unter beiden Szenarien.
- Am Dollar-Index war die Phase vom 16. März bis 21. November 2011, 180 Tage, am stärksten mit der Phase bis zum 20. Oktober 2008 korreliert, 79 Prozent. Diese Phase beginnt im Text am 12. Februar 2008 und enthält Bear Stearns und die Lehman-Pleite.
- Danach stieg der Dollar sowohl 2008 als auch 2011. Mit den zusätzlichen Tagen lag die Korrelation über 85 Prozent. Die Phase 2011 hatte nicht denselben Stress, aber es wurde über eine Double-Dip-Rezession gesprochen.
- Ist die jüngere Historie zu ruhig, werden Extremszenarien wie der Oktober 1987, das Japan-Erdbeben 2011 und die Herabstufung der USA auf den heutigen Gewinn und Verlust gelegt, weil sie im VaR und in einem Stresstest der letzten 500 Tage fehlen können.
- Die Verstaatlichung einer venezolanischen Firma wird in zwei Szenarien gefasst: Going Concern, die Eigentümer behalten die Cashflows, und Verstaatlichung, der Erlös für die Eigentümer entspricht nicht dem fairen Wert. Der Erwartungswert ist der gewichtete Durchschnitt der beiden Werte.
- Statt eines einzigen Mischwerts für Wells Fargo werden drei Szenarien mit 10, 60 und 30 Prozent Wahrscheinlichkeit gerechnet. Zum Kurs Anfang 2009 wirkt die Aktie unterbewertet, die Bewertung hängt aber an diesen Wahrscheinlichkeiten.
- Coca-Cola wird im nächsten Jahr Limonade verkaufen und ziemlich sicher mehr als in diesem Jahr, denn das geschah jedes Jahr seit 1980. Wie viel mehr und welcher Gewinn daraus entsteht, bleibt unklar, weil Preis, Nachfrageempfindlichkeit, Wettbewerber und Steuersätze wirken.
- Southland und Interco verfehlten 1990 eigene Prognosen von wenigen Jahren zuvor um mehr als 50 Prozent.
- Für Esco war ein vernünftiger, vielleicht der wahrscheinlichste Fall, dass die derzeit bei null liegenden Gewinne allmählich steigen, unprofitable Verträge auslaufen und auf angesammeltem Cashflow Zinsen verdient werden. Die Alternative war, dass die Ergebnisse auf dem gedrückten Niveau bleiben.
- Ein nachteiliger Ausgang der zwei anhängigen Vertragsstreitigkeiten mit der US-Regierung hätte Esco Zigmillionen Dollar Cash kosten und zu hohen Verlusten zwingen können. Hinzu kamen mögliche Kürzungen der Verteidigungsausgaben und die Schwierigkeit, kleiner als die meisten Wettbewerber ohne Emerson zu arbeiten.
- Andererseits konnte Esco beide Streitigkeiten gewinnen oder zu annehmbaren Bedingungen vergleichen. Sie wurden tatsächlich innerhalb von Monaten nach dem Spin-off vorläufig zu für Esco günstigen Bedingungen beigelegt. Das neue Management wollte Cashflow statt Umsatz maximieren und Verträge nach risikoarmer Profitabilität annehmen.
- Im dauerhaft gedrückten Fall lag der Barwert bei 5,87 Dollar zu 12 Prozent und 4,70 Dollar zu 15 Prozent. Bei einem zusätzlichen Free Cashflow von 20 Cent je Aktie über zehn Jahre lag er bei 14,76 und 10,83 Dollar.
- Der Worst Case eines erheblichen Verlusts aus den strittigen Verträgen war im Kurs von 3 Dollar wahrscheinlich schon enthalten. Nach den öffentlichen Filings kaufte der Vorsitzende des Boards kurz nach dem Spin-off Aktien auf eigene Rechnung am offenen Markt.
- Bei der BankAmerica-Vorzugsaktie aus der Seafirst-Übernahme 1983 konnte der Rücknahmepreis nach bestimmten Problemkrediten neu gesetzt werden: überstiegen die Verluste 500 Millionen Dollar auf einem Pool von 1,2 Milliarden, würde die Vorzugsaktie mit 25 Dollar ursprünglichem Nennwert voraussichtlich zu nur 2 Dollar eingezogen, und der Kurs fiel zeitweise auf Niveaus, die selbst dann attraktiv waren.
- Die Contingent-Value Rights, die Dow Chemical im Dezember 1989 den Aktionären von Marion Laboratories gab, wurden zwei oder drei Jahre später nach Wahl von Dow in bar eingelöst, wenn die Marion-Aktie festgelegte Niveaus verfehlte: die Differenz am 30. September 1991 zwischen 45,77 Dollar und dem durchschnittlichen Marion-Kurs vom 19. Juni bis 18. September 1991, höchstens 15,77 Dollar je Right.
- Dow hielt rund 67 Prozent von Marion Merrell Dow, das Publikum die übrigen 92 Millionen Aktien und eine ähnliche Zahl Contingent-Value Rights.
- Bei Becor durften höchstens 57,5 Prozent der Aktien die Cash-Gegenleistung erhalten; wählten alle möglichst viel Cash, entfielen je Aktie 9,775 Dollar Cash, 1,275 Dollar einjährige Notes, 4,25 Dollar fünfzehnjährige Schuldverschreibungen, 0,085 Vorzugsaktien und 0,255 Warrants.
- Die Cash-Option bei Becor war fast sicher mehr wert als das Papierpaket; ein kleiner Teil der Halter wählte sie nicht und erhöhte damit den Wert für die große Mehrheit.
- Selbst bei vernachlässigbaren Warrant-Preisen lag die Becor-Gegenleistung bei mindestens 14 Dollar: die einjährigen Notes nahe pari, weil pro forma fast genug Cash zu ihrer Tilgung da war, die fünfzehnjährigen Titel nach Vergleichspapieren bei mindestens 50 Prozent des Nennwerts, die Vorzugsaktie konservativ bei 25 Prozent ihres Liquidationsvorzugs; am Markt war sie etwa 14,25 Dollar wert.
- Becor zu 10 Dollar war ein Schnäppchen, ob die Fusion kam oder nicht; bei Ablehnung erschien eine Liquidation ähnlich werthaltig, der Buchwert lag bei 12 Dollar und bestand fast ganz aus Cash.
- Im Bezugsrechtsbeispiel XYZ mit 1 Million Anteilen zum Nettoinventarwert von 25 Dollar sinkt der Wert auf 20 Dollar, wenn alle das Recht zu 15 Dollar ausüben; zeichnen 50.000 nicht, liegt er bei 20,13 Dollar.
- Die MKT-Certificates von 1958 berechtigten nur zu Einzahlungen in einen Tilgungsfonds, und nur nachdem die kumulierten Gewinne ein in der Anleihebedingung festgelegtes Niveau erreicht hatten.
- Company X muss die Schuld von 100 auf 75 Millionen Dollar senken und bietet Anleihen bei 50 Cent den Tausch in neue Anleihen gleicher Seniorität im Wert von 75; stimmen nur manche zu, opfern sie 25 Prozent, und scheitert der Schuldner trotzdem, haben sie einen kleineren Insolvenzanpruch als die, die gehalten haben.
- Das Tauschangebot entspricht dem Gefangenendilemma: Kollusion würde beide frei lassen, Isolation gibt jedem den Anreiz zu gestehen; Tauschangebote setzen deshalb oft eine sehr hohe Annahmequote voraus.
- Beim Prepack stimmen die Gläubiger vor dem Antrag zu, die Abwicklung dauert Monate statt Jahre, und bis zu ein Drittel des Dollarbetrags einer Klasse kann gezwungen werden, weil Mehrheit der Anzahl und zwei Drittel des Betrags genügen.
- Bei Jamaica Savings Bank hätte die in der Holding gehaltene Hälfte des Erlöses, 80 Millionen Dollar, bei einem Rückkauf zu zwei Dritteln des Buchwerts, einem Aufschlag von 40 Prozent auf den Ausgabepreis, ein Drittel der gerade ausgegebenen Aktien zurückkaufen und den Pro-forma-Buchwert von 21,12 auf 25,00 Dollar heben können, plus 18 Prozent; die meisten Aktionäre hätten zu dem Preis vielleicht nicht verkauft, der Kurs wäre aber fast sicher gestiegen.
- Kapitalintensive Betriebe bleiben auf lange Sicht relativ unberührt, vertrauens- oder imageabhängige können unumkehrbar leiden; eine Holding kann Insolvenz anmelden, während die Töchter weiterarbeiten, wie bei Texaco, Schuld auf operativer Ebene erzeugt größere Verwerfungen.
- Bei der Bank of New England kostete 1 Million Dollar Nennwert der Nachranganleihen zu 10 1/2 genau 105.000 Dollar und entsprach dem Erlös aus 30.000 leerverkauften Aktien zu 3,50 Dollar.
- Szenario Insolvenz, wie Anfang 1991 eingetreten: Die Anleihen verlieren im schlimmsten Fall den Einsatz und können etwas zurückerhalten, die Aktie wird sicher wertlos, der Leerverkauf gleicht den Verlust mindestens aus, dazu kommen Zinsen auf den Leerverkaufserlös und Kupons, tatsächlich zwei halbjährliche Zahlungen.
- Szenario Überleben: Verdoppelt sich der Aktienkurs nicht nur, sondern verdreifacht er sich auf 10,50 Dollar, scheinen die Anleihen deutlich über 30 bis 40 zu handeln, dem Break-even der Anleihehalter, zusätzlich zu Kupons und Zinsen auf dem Short-Guthaben.
- Szenario Tausch in Eigenkapital, von der Bank ernsthaft geprüft und letztlich undurchführbar: Die Anleihen hätten von der Prämie über dem Markt profitiert, die zum Tausch nötig gewesen wäre, die Aktie wäre durch Verwässerung und Verkaufsdruck aus der Ausgabe großer Mengen neuer Aktien gefallen.
- Harcourt Brace Jovanovich war im Januar 1990 fast sicher 1,4 bis 1,7 Milliarden Dollar wert, vielleicht mehr, bei etwa 800 Millionen Dollar vorrangiger Schuld und 950 Millionen Dollar Nachrang zu 25 Cent; selbst pessimistisch und bei schlechteren Ergebnissen blieb der Nachrang attraktiv. In der Insolvenz wäre sein Wert gestiegen, weil die Zinsen an ungesicherte Senior-Gläubiger ausgesetzt worden wären. General Cinema bot ein Jahr später 1,5 Milliarden Dollar, die Nachranganleihen sollten fast 50 Cent erhalten.

## Unterschiedliche Quellenpositionen

- Strategen verstehen die Szenarioanalyse als qualitative Übung, deren Nutzen darin liegt, das Denken der Entscheider zu weiten. Es geht um plausible künftige Erzählungen und nicht um wahrscheinliche Ausgänge. Auch Szenarien mit sehr kleiner Wahrscheinlichkeit haben Nutzen, weil sie zu Bildern zwingen, die von der offiziellen Sicht abweichen.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 210–229 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-012-p210-p229|S. 210–229]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 229–248 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-013-p229-p248|S. 229–248]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 552–571 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-030-p552-p571|S. 552–571]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 685–704 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-037-p685-p704|S. 685–704]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 704–723 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-038-p704-p723|S. 704–723]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-039-p723-p742|S. 723–742]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 799–818 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-043-p799-p818|S. 799–818]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 894–913 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-048-p894-p913|S. 894–913]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 913–932 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-049-p913-p932|S. 913–932]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 932–951 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-050-p932-p951|S. 932–951]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-008-p134-p153|S. 134–153]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 153–172 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-009-p153-p172|S. 153–172]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-010-p172-p191|S. 172–191]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 191–210 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-011-p191-p210|S. 191–210]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-003-p039-p058|S. 39–58]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]

## Verwandte Themen
