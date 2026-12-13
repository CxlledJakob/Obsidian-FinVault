---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Renditekennzahlen"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Compound Annual Growth Rate


## Kurzdefinition

- Die k-Perioden-Bruttorendite ist das Produkt der k Einperioden-Bruttorenditen und heißt Compound Return; die k-Perioden-Nettorendite ist (Pt − Pt−k)/Pt−k.
- Die annualisierte Durchschnittsrendite über k Jahre ist das geometrische Mittel dieser k Einperioden-Bruttorenditen minus eins, also das Produkt hoch 1/k minus 1, gleich exp[(1/k) Summe ln(1 + Rt−j)] minus 1.
- Die geometrische Durchschnittsrendite, also die annualisierte Rendite, ist der konstante Satz, der mit sich selbst über die kumulierte Periode aufgezinst genau die kumulierte Rendite ergibt.

## Kernaussagen

- Das Ziel ist die Maximierung des langfristigen Eigenkapitalwachstums; Risiko wird nur vermieden, soweit es dieses Ziel stört.
- Der optimale Hebel maximiert das Nettovermögen oder gleichbedeutend die zusammengesetzte Wachstumsrate.
- Hebel null erzeugt weder Risiko noch Rendite.
- Drei Methoden berechnen diesen Hebel; jede hat eigene Annahmen und Nachteile.
- Ist der maximale Drawdown bei einem Hebel minus 100 Prozent, ist die zusammengesetzte Wachstumsrate ebenfalls minus 100 Prozent, und der Hebel ist nicht optimal.
- Der Hebel muss konstant gehalten werden, mit oder ohne Drawdown-Nebenbedingung, damit die Wachstumsrate optimiert wird.
- Die drei Methoden zur Maximierung der zusammengesetzten Wachstumsrate sind die Kelly-Formel unter Gauß-Annahme, die Monte-Carlo-Optimierung einer nichtgaußschen Verteilung und die direkte Optimierung der historischen Wachstumsrate im Backtest.
- Im Beispiel zweier unkorrelierter gaußscher Strategien mit annualisierten Überschussrenditen von 30 und 60 Prozent und Volatilitäten von 26 und 35 Prozent sind die Kelly-Hebel 4,4 und 4,9, der Bruttohebel 9,3 und die annualisierte Wachstumsrate g = F transponiert mal C mal F geteilt durch 2 gleich 2,1, bei risikofreiem Zins null.
- Wird dieser Bruttohebel proportional auf ein Maximum von 2 gekürzt, auf 0,95 und 1,05, fällt g auf 0,82; Gleichung 8.3 gilt nur bei optimalen Hebeln.
- Unter dieser engen Nebenbedingung ist g mit 0,96 höher, wenn die gesamte Kaufkraft auf die Strategie mit der höchsten Wachstumsrate gelegt wird, also F2 gleich 2 und F1 gleich 0.
- Ist die Rendite gaußisch, reduziert sich g(f) analytisch auf f mal m minus f zum Quadrat mal m zum Quadrat geteilt durch 2, und das Maximum reproduziert Kelly sowie im Ein-Strategie-Fall die maximale Rate aus Gleichung 8.3.
- Für die Mean-Reversion-Strategie liegt das Maximum der auf 100.000 Pearson-Ziehungen geschätzten Wachstumsrate bei einem Hebel von 19, nahe am Kelly-Wert 18,4; die historische Optimierung trifft 18,4.
- Bei Hebel 31 ist die Wachstumsrate minus 1, weil die schlechteste Periodenrendite minus 0,0331 beträgt und jeder Hebel über 1 geteilt durch 0,0331 gleich 30,2 in dieser Periode zum Totalverlust führt.
- In einer CPPI-Simulation über 100.000 Tage mit D gleich 0,5 ist die tägliche Wachstumsrate 0,002484 gegen 0,002525 beim Hebel f mal D auf dem Gesamtkonto.
- Konstanter Hebel 5 auf 100.000 Dollar Eigenkapital verlangt einen Marktwert von 500.000 Dollar. Nach einem Tagesverlust von 10.000 Dollar müssen weitere 40.000 Dollar liquidiert werden, damit der Marktwert 5 mal 90.000 gleich 450.000 Dollar ist; nach einem Gewinn von 20.000 Dollar sind 80.000 Dollar zuzukaufen, weil der Zielwert 550.000 und der aktuelle Wert 470.000 Dollar ist.
- Das US-Value-Portfolio und das Portfolio mit hohem prognostiziertem Wachstum haben seit 1988 sehr ähnliche Renditen erzeugt: Die CAGR des Value-Portfolios beträgt 13,7 Prozent, die des hohen Prognosewachstums 14,0 Prozent.
- Global verdient das Portfolio mit hohem prognostiziertem Gewinnwachstum 10,2 Prozent CAGR pro Jahr, während das Low-PE-Portfolio 15,4 Prozent CAGR pro Jahr erzeugt.
- Die Abbildungen 26.9 und 26.10 zeigen die US- beziehungsweise globalen Portfolios auf der Basis 1987 gleich 100.
- Über die 1990er wuchsen die realen Dividenden nur mit 1,3 % CAGR, während die einbehaltene Gewinnrendite 2,4 % verlangt hätte.
- Von Gipfel zu Gipfel, oder gleichwertig von Tal zu Tal, sind die logarithmierten US-Gewinne nie um mehr als 6 % pro Jahr gewachsen.
- Bottom-up-Analysten erwarteten weiterhin 12 % Gewinnwachstum für das nächste Jahr und 12 % p.a. über die nächsten fünf Jahre.
- Seit 1975 wuchs die US-Marktkapitalisierung mit 13 Prozent CAGR und der Preisindex mit 10 Prozent CAGR; die Differenz ist eine Verwässerung von 3 Prozent pro Jahr.
- Nominales CAGR von Gewinn, Dividende und BIP liegt ohne Ausnahme beim Gewinn und bei der Dividende unter dem BIP, im Schnitt um 1 bis 2 Prozentpunkte pro Jahr; real um 1 bis 3 Prozentpunkte.
- USA, CAGR Gewinn, Dividende, BIP: nominal 1970–2001 gleich 6,0, 5,1 und 7,5 Prozent, 1970–1998 gleich 7,0, 6,0 und 8,1; real 1970–2001 gleich 1,0, 0,2 und 3,1, 1970–1998 gleich 1,5, 0,6 und 3,2.
- Vereinigtes Königreich: nominal 1970–2001 gleich 8,5, 8,0 und 10,2, 1970–1998 gleich 12,0, 10,9 und 13,4; real 1970–2001 gleich 0,9, 0,4 und 2,5, 1970–1998 gleich 1,7, 0,7 und 3,0.
- Deutschland: nominal 1970–2001 gleich 5,8, 6,0 und 6,1, 1970–1998 gleich 5,3, 6,0 und 8,0; real 1970–2001 gleich 2,3, 2,5 und 2,7, 1970–1998 gleich 0,9, 1,6 und 3,5.
- Frankreich ab 1972: nominal bis 2001 gleich 8,0, 7,9 und 8,5, bis 1998 gleich 6,9, 7,4 und 9,0; real bis 2001 gleich 2,0, 1,9 und 2,5, bis 1998 gleich 0,5, 0,9 und 2,5.
- Das Ende der Stichprobe 1998 statt 2001, wegen der schwersten US-Gewinnrezession seit den 1930ern im Jahr 2001, ändert diese CAGR-Schlussfolgerung kaum.
- Die Indexverwässerung, Wachstum des Verhältnisses von Marktkapitalisierung zu Preis 1970–2002, beträgt im Vereinigten Königreich 4,7 Prozent, in Deutschland 4,5, in Frankreich 8,7 und in Japan 3,2 Prozent.
- Die mediane geometrische nominale Zehnjahresrendite beim Kauf im KGV-Quartil 32- bis 20-fach beträgt 5,7 Prozent pro Jahr, im Quartil 13,5- bis 4,0-fach 15 Prozent pro Jahr, Stichprobe 1926–1992.
- Die Wirkungen des Aufzinsens selbst moderater Renditen über viele Jahre sind zwingend. Beharrlichkeit bei selbst relativ bescheidenen Renditen ist für das Aufzinsen des Nettovermögens von größter Bedeutung.
- Eine Folgerung ist, dass es sehr schwer ist, sich von auch nur einem großen Verlust zu erholen. Er kann die nützlichen Wirkungen vieler Jahre Anlageerfolg auf einmal zerstören.
- Ein Anleger tut wahrscheinlicher gut daran, stetig gute Renditen bei begrenztem Abwärtsrisiko zu erzielen, als volatile und manchmal spektakuläre Gewinne bei erheblichem Kapitalrisiko.
- Ein Anleger mit 16 Prozent Jahresrendite über ein Jahrzehnt hat am Ende mehr Geld als ein Anleger mit 20 Prozent pro Jahr in neun Jahren und einem Verlust von 15 Prozent im zehnten Jahr.
- Das zweite Muster schlägt das erste in neun von zehn Jahren und liefert erhebliches psychisches Einkommen. Sind beide professionelle Verwalter, hat der zweite möglicherweise eine zufriedenere Kundschaft, die in 90 Prozent der Zeit besser abschneidet, und damit eine erfolgreichere Firma. Das kann erklären, warum Risikovermeidung nicht der primäre Fokus der meisten Institutionen ist.
- Sind die Renditen nicht konstant, ist das arithmetische Mittel positiv verzerrt und die annualisierte Rendite liegt immer darunter.
- Aufgezinst über die ganze Periode trifft die annualisierte Rendite die ursprüngliche kumulierte Rendite, das arithmetische Mittel nicht. Sie ist der bessere Indikator für das Endvermögen. Performanceanalysten sollen annualisierte Renditen verwenden.
- Für die historische Performance ist der konstante Aufzinsungssatz nötig, der denselben Endwert erzeugt wie die historische Renditereihe.
- Die CAGR ist das geometrische Mittel der Bruttorenditen minus eins und hat die definierende Eigenschaft, dass ihre N-fache Aufzinsung den terminalen Bruttorenditefaktor immer wiederherstellt. Der interne Zinsfuß wird dafür manchmal genannt, passt aber nicht vollkommen, deshalb bleibt der Text bei CAGR.
- Das geometrische Mittel der Bruttorenditen ist höchstens das arithmetische, also liegt die CAGR höchstens beim Durchschnitt der prozentualen Renditen. Stets ist der terminale Faktor höchstens das arithmetische Mittel hoch N, und dieses Mittel stellt den Endwert nicht wieder her.
- Weder die Summe noch der Durchschnitt der prozentualen Renditen, auf den Anfangskurs angewendet, stellt den Endwert wieder her. Diese Eigenschaft braucht die spätere, widerspruchsfreie Analyse.
- Über 30 Jahre wuchs der Umsatz von American Funeral Supplies von weniger als 10 Millionen Dollar auf knapp unter 7 Milliarden Dollar, mit einer zusammengesetzten Rate von 24,4 Prozent.
- Die Jahreswachstumsraten des Umsatzes betrugen 2010/11 (4.814 − 4.666) / 4.666 = 0,032, 2011/12 (5.976 − 4.814) / 4.814 = 0,241 und 2012/13 (6.883 − 5.976) / 5.976 = 0,152, im Durchschnitt 0,142.
- Die Aufzinsung über die Vierjahresperiode ergibt 4.666(1 + g) hoch 3 = 6.883 und damit g = 0,138.
- Die Projektion für American Funeral Supplies setzt das Umsatzwachstum auf 0,14, als aggressive Sicht vor dem Hintergrund des nur bescheidenen Wachstums 2010/11, und nicht auf das zusammengesetzte g = 0,138 aus 4.666(1 + g) hoch 3 = 6.883.
- Gespräche mit dem Management und die öffentlich angekündigten Absichten legen nahe, dass 14 Prozent jährlich zusammengesetztes Wachstum entweder eine erhebliche Investition in neues Kapital, eine größere Übernahme oder beides verlangt.
- Die fortgeschriebenen Umsätze bei 14 Prozent lauten 7.846, 8.945, 10.197, 11.625 und 13.253, in derselben Millionen-Dollar-Einheit wie der Umsatz 2013 von 6.883.
- Die zusammengesetzte jährliche Wachstumsrate der CEA-Gewinne von 7,56 Dollar je Aktie 2015 auf 9,97 Dollar 2019 liegt knapp über 7 Prozent: 7,56 geteilt durch 9,97 ist 0,758, der Vierjahresfaktor bei 7 Prozent ist 0,763, und das reicht nicht, die Aktie als Growth-Aktie einzustufen.
- Außergewöhnlich hohes Gewinnwachstum, bei dem das Wachstum und nicht das Unternehmensrisiko die Multiples bestimmt, liegt über 10 Prozent jährlich zusammengesetzt und das über mindestens zehn Jahre.
- Ist die Thesaurierungsquote b konstant, muss das Dividendenwachstum dem Gewinnwachstum gleichen. Bleiben auch die Zinsen konstant, notiert die Aktie zu einem konstanten Kurs-Gewinn-Verhältnis.
- Langfristigen Reichtum zu maximieren ist gleichbedeutend mit der Maximierung der langfristigen zusammengesetzten Wachstumsrate g. Alle Handelsgewinne werden reinvestiert, sodass die gehebelte zusammengesetzte Rate zählt.
- Kann der Ruin, Eigenkapital null oder darunter, mit positiver Wahrscheinlichkeit eintreten, sind langfristiger Reichtum und langfristige Wachstumsrate sicher null.
- Bei einem geometrischen Random Walk mit je 50 Prozent Chance auf plus 1 Prozent oder minus 1 Prozent pro Minute verliert ein ungehebelter Kauf, Finanzierungszins null, langfristig 0,005 Prozent oder 0,5 Basispunkte pro Minute. Die zusammengesetzte Rate ist g = m − s hoch 2 / 2 und nicht die Einperiodenrendite m, hier null.
- Das geometrische Mittel einer Zahlenmenge ist stets kleiner als das arithmetische Mittel, außer alle Zahlen sind gleich. Ist das arithmetische Mittel der Renditen null, ist die durchschnittliche zusammengesetzte Rendite negativ.
- Risiko senkt deshalb immer die langfristige Wachstumsrate.
- Bei optimalem Kelly-Hebel ist die maximale zusammengesetzte Wachstumsrate g = r + S hoch 2 / 2, mit S als Sharpe Ratio des Portfolios. Höheres S hebt das maximale Eigenkapitalwachstum, sofern dieser Hebel benutzt wird.
- Unter der Gauß-Annahme gilt für eine Strategie g(f) = r + f m − s hoch 2 mal f hoch 2 / 2. Für mehrere Strategien ist g(F*) = r + F* transponiert mal C mal F* / 2.
- Der Kelly-Hebel f hängt nicht von der Zeitskala ab. Ob Rendite und Standardabweichung annualisiert werden, ändert f nicht.
- Nutzt man den Kelly-Hebel, ist die langfristige zusammengesetzte Wachstumsrate eines Portfolios proportional zum Quadrat der Sharpe Ratio und nicht zur durchschnittlichen Rendite.
- Haben zwei Portfolios dieselbe Durchschnittsrendite, ist das mit der kleineren Standardabweichung vorzuziehen, weil das Wachstum an der Sharpe Ratio und nicht an der Durchschnittsrendite hängt.
- Ein hoch gehebeltes Niedrig-Beta-Portfolio sollte ein höheres langfristiges zusammengesetztes Wachstum erzeugen als ein ungehebeltes Hoch-Beta-Portfolio.
- Hochfrequenzstrategien erzeugen wegen ihrer hohen Sharpe Ratios typischerweise das höchste langfristige zusammengesetzte Wachstum.
- Das Niedrig-Beta-Portfolio wird gehebelt, um die maximale zusammengesetzte Wachstumsrate zu erreichen, nachdem es gegenüber Hoch-Beta vorgezogen wurde.

## Funktionsweise

- Unter einer guten Gauß-Näherung erzeugt der Kelly-Hebel die höchste zusammengesetzte Wachstumsrate, wenn alle Gewinne reinvestiert werden.
- Bei risikofreiem Zins null ist der Erwartungswert der Wachstumsrate g(f) der Durchschnitt von log(1 plus f mal R).
- Ist R gaußisch, lässt sich dieses g(f) analytisch reduzieren, und das Maximum aus der Ableitung nach f gleich null reproduziert die Kelly-Formel.
- Bei optimalen Hebeln und risikofreiem Zins null ist die annualisierte zusammengesetzte Wachstumsrate g gleich F transponiert mal C mal F, geteilt durch 2.
- Bei stetiger Verzinsung ist der Nettowert A = C exp(r × n), wobei r der Jahreszins, C das Anfangskapital und n die Zahl der Jahre ist. Der Barwert ist C = A exp(−r × n).
- Die Näherung der annualisierten Rendite durch das arithmetische Mittel der Einperiodenrenditen kann in manchen Anwendungen zu ungenau sein.
- Bacon rechnet sie als Produkt der Faktoren (1+r_i) über n Perioden, erhoben zur Potenz f/n, minus 1. f ist die Zahl der Perioden im Jahr, monatlich 12 und vierteljährlich 4, n die Zahl der beobachteten Perioden.
- Das arithmetische Mittel teilt die Summe der Periodenrenditen durch n. Arithmetisch meint additive Beziehungen, geometrisch multiplikative oder aufzinsende.
- Der arithmetische Satz über ein Intervall ist die prozentuale Änderung geteilt durch die Intervalllänge. Im Grenzwert ist die momentane Rendite (1/S) mal dS/dt. Der logarithmische Satz hat denselben Grenzwert. Bei konstantem Satz ist der Kurs Anfangswert mal e hoch (Satz mal Zeit), die Zinseszinsformel. Beide momentanen Sätze liefern dieselbe Kursentwicklung.
- Die Log-Rendite ist der Logarithmus der Bruttorendite und liegt nahe an der prozentualen Rendite, weicht bei großen Unterschieden aber stark ab. Die Entwicklung des Logarithmus zeigt, dass die Log-Rendite unter der prozentualen liegt. Die Näherung taugt nur, wenn der Betrag der prozentualen Rendite unter 1 liegt.
- Log-Renditen sind symmetrisch, weil der Logarithmus von 1/R gleich dem negativen Logarithmus von R ist. Prozentzahlen haben diese Symmetrie nicht. Eine Verdopplung ist +100 Prozent und +0,693 im Logarithmus, eine Halbierung −50 Prozent und −0,693.
- Stetige Aufzinsung ist der Grenzwert immer häufigerer Aufzinsung, Endwert gleich Anfangswert mal e hoch (Satz mal Zeit). Bei gleichen periodischen Einzahlungen und konstantem Satz und Betrag ist der Endwert der Annuität Betrag durch Satz mal (e hoch (Satz mal n) minus 1).
- Die 72er-Regel teilt 72 durch den Zinssatz und nennt so ungefähr die Jahre bis zur Verdopplung. Die Endwerte bleiben unanschaulich. Bei 12 Prozent stetig über 20 Jahre ist der Faktor 11,0231; bei 5 Prozent dauert derselbe Endwert 48 Jahre.

## Voraussetzungen

- Das Endvermögen nach n Perioden folgt aus drei Annahmen: dieselben Anlagemöglichkeiten stehen in jeder Periode bereit, ihre Ergebnisse sind über die Zeit unabhängig, und alles Einkommen wird reinvestiert.
- Wi,n gleich W0 mal dem Produkt von j gleich 1 bis n von (1 plus ρi,j). Die Erwartung der n-ten Wurzel von Wi,n geteilt durch W0, minus 1, ist gleich der Erwartung der n-ten Wurzel des Produkts der Bruttorenditen, minus 1.

## Anwendung im Trading

- Über einen Zeitraum lässt sich die geometrische Mittelrendite eines Portfolios mit der anderer Portfolios oder eines Marktindex vergleichen.
- Ist das Intervall hinreichend lang, sollte übertriebenes Risiko sich in vielen niedrigen Periodenrenditen und damit in einem kleineren geometrischen Mittel zeigen. Endvermögen ist in diesem Zusammenhang ein gleichwertiger Begriff. Tritt das nicht ein, wird die Gleichsetzung historischer Variabilität mit Risiko zunehmend zweifelhaft.
- Das geometrische Mittel erlaubt sehr kurze Anlageperioden. Weil Fonds ihre Bestände ein- bis viermal täglich oder öfter bewerten, lassen sich bis zu tausend Beobachtungen je Jahr gewinnen.
- Jede neue Beobachtung kann aufgenommen werden, ohne alte zu verwerfen. Daraus ließe sich eine kumulative Verwaltungs-Performancegebühr bestimmen, von der ein Teil gegen schwache künftige Performance einbehalten wird.
- Die Vergangenheit ist im Allgemeinen ein versunkener Aufwand. Erscheinen Kontinuitätsannahmen nicht gültig, ist die Prognosekraft dieser Maße ernsthaft zweifelhaft.

## Regeln und Kriterien

- Buffett sagt gern, die erste Regel des Investierens sei, kein Geld zu verlieren, und die zweite, die erste nie zu vergessen. Verlustvermeidung soll das primäre Ziel jedes Anlegers sein. Das heißt nicht, niemals irgendein Verlustrisiko einzugehen. Es heißt, dass ein Portfolio über mehrere Jahre keinem spürbaren Kapitalverlust ausgesetzt sein soll.
- Verlustvermeidung ist der sicherste Weg zu einem profitablen Ergebnis. Vermeiden von Verlusten ist die wichtigste Voraussetzung für Anlageerfolg.
- Ein Ziel einer bestimmten Rendite zu setzen macht diese Rendite nicht erreichbar. Zu sagen, man wolle beispielsweise 15 Prozent im Jahr verdienen, sagt nichts darüber, wie das zu erreichen ist. Renditen sind keine direkte Funktion davon, wie lange oder hart man arbeitet oder wie viel man verdienen möchte.
- Ein Grabenarbeiter kann eine Überstunde für zusätzlichen Lohn arbeiten. Ein Anleger kann nicht beschließen, härter nachzudenken oder Überstunden zu machen, um eine höhere Rendite zu erzielen. Alles, was er tun kann, ist einem durchgehend disziplinierten und strengen Ansatz zu folgen. Über die Zeit kommen die Renditen.
- Werfen dreißigjährige Staatsanleihen 8 Prozent ab, lässt sich eine Weile eine Jahresrendite von 15 Prozent durch Kursgewinne aus fallenden Zinsen erzielen. Werden die Anleihen bis zur Fälligkeit gehalten, beträgt die Rendite 8 Prozent. Werfen Schatzwechsel 6 Prozent ab, lässt sich aus ihrem Besitz nicht mehr erzielen.
- Renditen über Zeiträume von weniger als einem Jahr zu annualisieren ist schlechte Performancepraxis, weil die bisherige Jahresrendite nicht für den Rest des Jahres fortgeschrieben werden darf.
- Eine Lücke in der Performancehistorie, wie kurz auch immer, lässt sich nicht überbrücken. Kumulierte und damit annualisierte Renditen lassen sich dann nicht verketten. Einen Index für die Lücke einzusetzen ist nicht Best Practice.

## Risiken und Grenzen

- Ein unterschätzter Hebel lässt nur eine untermaximale Wachstumsrate; ein überschätzter kann zum Ruin führen.
- CPPI erzeugt nicht dieselbe zusammengesetzte Rendite wie der Hebel f mal D auf dem Gesamtkonto, außer jede Periode ist positiv.
- Ob CPPI langfristig dieselbe Wachstumsrate wie der Hebel f mal D hat, ist dem Autor kein mathematischer Beweis bekannt.
- Das Anvisieren von Renditezielen lenkt den Blick auf das Aufwärtspotenzial statt auf das Abwärtsrisiko. Je nach Kursniveau müssen Anleger erhebliches Abwärtsrisiko eingehen, um eine Chance auf vorgegebene Renditeziele zu haben.
- Aktien haben kein festes mathematisches Band wie die vertraglichen Cashflows einer hochwertigen Anleihe, kein Fälligkeitsdatum und keinen Fälligkeitspreis. Der Eigentümer erhält die Cashflows des Geschäfts nicht. Er profitiert von der Kurssteigerung.
- Weil Aktienkurse nicht vorhersehbar steigen, sondern ungleichmäßig schwanken, lässt sich fast jede Prognose aufstellen und rechtfertigen. Jede gewünschte Rendite lässt sich vorhersagen, indem man nur die Schätzung der künftigen Kurse zurechtbiegt.
- Langfristig sind auch Aktienkurse an die Leistung des zugrunde liegenden Geschäfts gebunden, wenn auch lockerer als Anleihen. Ist der herrschende Kurs durch den zugrunde liegenden Wert nicht gerechtfertigt, fällt er schließlich. Wer zu einem Preis gekauft hat, der selbst übermäßig optimistische Annahmen abbildete, erleidet Verluste.
- In den meisten praktischen Anwendungen genügt Aufzinsung im Halbquartal, im Quartal oder monatlich. Stetige Aufzinsung dient der Näherung, der Mathematik und dem Financial Engineering.
- Log-Renditen sind mathematisch nützlich, aber weniger verbreitet als Prozentzahlen. Der Text hält Prozentzahlen von 10.500 Prozent für kognitiv bedeutungslos. In jedem betrachteten Jahr gibt es viele US- und kanadische Aktien, die Marktkapitalisierung und Liquidität erfüllen und im Einjahreshorizont entweder über 100 Prozent gewinnen oder über 50 Prozent verlieren. Im Januar 2008 waren es 5.050 Titel: 2.080 oder 41,19 Prozent verloren mindestens 50 Prozent, 783 oder 15,50 Prozent mindestens 75 Prozent, 223 oder 4,42 Prozent mindestens 90 Prozent, 18 oder 0,36 Prozent mindestens 99 Prozent, und nur 15 oder 0,30 Prozent gewannen 100 Prozent oder mehr.
- Eine Dezibelskala, zehn mal der Zehnerlogarithmus der Bruttorendite, gilt als für die menschliche Wahrnehmung natürlich, überrascht aber weiterhin. Für den negativen Bereich, für Wechsel vom Negativen ins Positive und für Sprünge von sehr kleinen zu mittleren Werten fehlt noch eine bessere Skala.

## Beispiele

- Im Beispiel zweier unkorrelierter Strategien beträgt g bei den Kelly-Hebeln 2,1.
- Unter dem Höchsthebel 2 fällt g bei proportionaler Kürzung auf 0,82 und steigt auf 0,96, wenn die gesamte Kaufkraft auf die Strategie mit der höchsten Wachstumsrate geht.
- Für die Mean-Reversion-Strategie aus Beispiel 5.1 liegt das Monte-Carlo-Maximum von g nahe 19 und numerisch bei 19, gegenüber Kelly 18,4.
- Bei Hebel 31 ist die Wachstumsrate minus 1, also Ruin.
- Die historische Optimierung derselben Strategie ergibt ebenfalls den Hebel 18,4.
- Nach 100.000 Tagen liegen CPPI und die Alternative bei D gleich 0,5 in einer Simulation bei 0,002484 gegen 0,002525 Wachstumsrate pro Tag.
- Bei 10 Prozent Jahreszins und 1 Dollar Startkapital beträgt der Wert nach einem Jahr 1,10000 bei jährlicher, 1,10250 bei halbjährlicher, 1,10381 bei vierteljährlicher, 1,10471 bei monatlicher, 1,10506 bei wöchentlicher und 1,10516 bei täglicher Zinszahlung.
- Bei stetiger Verzinsung nähert sich derselbe Wert exp(0,1); der Text nennt 1,1052, Tabelle 1.1 weist für unendlich viele Zahlungen 1,10517 aus. Die Periodenzinsen der Tabelle sind 0,1, 0,05, 0,025, 0,0083, 0,1/52 und 0,1/365.
- Die zusammengesetzte jährliche einfache Bruttorendite des CRSP-Value-Weighted-Index über 996 Monate von 1926 bis 2008 ist das Produkt aller monatlichen Faktoren (1 plus Rt), potenziert mit 12/996, minus 1, ungefähr 0,093.
- Das Produkt der Bruttofaktoren beträgt 1592,953, und diese Zahl hoch (12/996) minus 1 ergibt 0,0929, also etwa 9,3 Prozent pro Jahr.
- Ein Dollar zu Beginn von 1926 wäre Ende 2008 etwa 1593 Dollar wert.
- Tabelle 27.5 nennt unter der Überschrift 1980 bis 2005 die CAGR von Buy-and-hold des Marktes mit 6,6 % bei Risiko 17,9 und Rendite zu Risiko 0,37, von Buy-and-hold des Value-Index mit 7,8 %, 17,2 und 0,45, vom Long-only-Portfolio auf das zehnjährige Graham-und-Dodd-Kurs-Gewinn-Verhältnis mit 17,8 %, 23,1 und 0,77 und vom zugehörigen Long/Short-Portfolio mit 22,4 %, 16,7 und 1,34.
- Der umgebende Text ordnet dieselben Renditen von 6,6 %, 7,8 %, 17,8 % und 22,4 % p.a. einer Anlage von 100 Dollar seit 1990 zu und nennt für das Long/Short-Portfolio den Zeitraum 1990 bis 2004.
- Das Long-only-Portfolio hatte höheres Risiko als die Buy-and-hold-Strategien; wird das Risiko angeglichen, bleibt eine Rendite von 13,2 % p.a.
- Das Long/Short-Portfolio lieferte die Mehrrendite mit weniger Risiko als die Buy-and-hold-Strategien.
- Jahresrenditen 10,5 Prozent, minus 5,6 Prozent, 23,4 Prozent, minus 15,7 Prozent und 8,9 Prozent ergeben kumuliert 18,2 Prozent.
- Das arithmetische Mittel von 4,3 Prozent ergibt fünfmal aufgezinst 23,4 Prozent, über der kumulierten Rendite von 18,2 Prozent.
- Die annualisierte Rendite von 3,4 Prozent ergibt fünfmal aufgezinst weiterhin 18,2 Prozent.
- Plus 20 Prozent und danach minus 20 Prozent führen 100 Pfund über 120 Pfund auf 96 Pfund. Das arithmetische Mittel ist 0 Prozent, die annualisierte Rendite minus 2,02 Prozent, und minus 2,02 Prozent aufgezinst trifft 96 Pfund.
- Bei den vier Bruttorenditen 1,10, 1,05, 0,95 und 1,20 ist der terminale Faktor 1,3167, das geometrische Mittel 1,07123 und die CAGR 0,07123. Der Durchschnitt der prozentualen Renditen ist 0,075, das arithmetische Mittel der Bruttorenditen 1,075, und 1,075 hoch 4 ergibt 1,3355 statt 1,3167.
- SPY: mittlere Jahresrendite 11,23 Prozent, annualisierte Standardabweichung 16,91 Prozent, risikofreier Satz 4 Prozent, mittlere Überschussrendite 7,231 Prozent, Sharpe Ratio 0,4275, Kelly-Hebel 2,528. Die annualisierte gehebelte zusammengesetzte Wachstumsrate einschließlich Finanzierungskosten beträgt 13,14 Prozent. Ungehebelt ist g = 0,1123 − (0,1691) hoch 2 / 2 = 9,8 Prozent und nicht die mittlere Jahresrendite von 11,23 Prozent.
- Für OIH, RKH und RTH liegt die maximale zusammengesetzte Wachstumsrate des Kelly-Portfolios bei 15,29 Prozent, über den 12,78 Prozent, die OIH allein als Titel mit der höchsten Einperiodenrendite erreicht.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-002-p020-p039|S. 20–39]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-004-p058-p077|S. 58–77]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-005-p077-p096|S. 77–96]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 324–343 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-018-p324-p343|S. 324–343]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 552–571 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-030-p552-p571|S. 552–571]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 571–590 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-031-p571-p590|S. 571–590]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 96–115 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-006-p096-p115|S. 96–115]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-003-p039-p058|S. 39–58]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-004-p058-p077|S. 58–77]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 248–267 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-014-p248-p267|S. 248–267]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 267–286 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-015-p267-p286|S. 267–286]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-016-p286-p305|S. 286–305]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-026-p476-p495|S. 476–495]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 175–178 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-012-p175-p178|S. 175–178]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-002-p020-p039|S. 20–39]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-003-p039-p058|S. 39–58]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-004-p058-p077|S. 58–77]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 438–457 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-024-p438-p457|S. 438–457]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-025-p457-p476|S. 457–476]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-027-p495-p514|S. 495–514]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-028-p514-p533|S. 514–533]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 742–761 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-040-p742-p761|S. 742–761]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 875–883 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-047-p875-p883|S. 875–883]]

## Verwandte Themen

- Der stetig verzinste Satz zu einer Effektivrendite r ist ln(1+r). Für 12 Prozent effektiv sind das 11,33 Prozent. Einfache Renditen sind positiv verzerrt, stetig verzinste nicht, und sie sind additiv über die Teilperioden.
- Dieselbe effektive Rendite von 12 Prozent entspricht je Halbjahr 5,83 Prozent, nominal 11,66 Prozent, und nominal monatlich 11,39 Prozent. Die Effektivrendite ist (1 + Nominalrendite/n) hoch n minus 1.
