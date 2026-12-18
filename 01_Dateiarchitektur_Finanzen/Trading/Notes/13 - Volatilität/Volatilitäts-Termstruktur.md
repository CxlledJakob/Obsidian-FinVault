---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Optionsvolatilität"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Volatilitäts-Termstruktur


## Kurzdefinition

- Die Termstruktur der Volatilität ist die Wahrscheinlichkeit, dass die Volatilität über eine gesetzte Frist in eine gegebene Spanne fällt. Der Graph ist typischerweise kegelförmig.
- Die Termstruktur ist die Verteilung der impliziten Volatilitäten über die verschiedenen Verfallsmonate desselben Basiswerts.
- Burghart und Lane (1990) bestimmen den Zweck des Volatility Cone als Darstellung der Volatilitätsspannen, die über verschiedene Handelshorizonte erfahren wurden.

## Kernaussagen

- VIX-Futures handeln typischerweise in Contango. Man kann sie outright handeln oder Basisgeschäfte machen, einen Future kaufen und einen anderen Monat verkaufen, sodass die Basis enger oder weiter wird und zusätzlich Carry anfällt.
- Bei scharfem Ausverkauf und Spike des VIX-Spot wechseln die VIX-Futures typischerweise in Backwardation, in Erwartung, dass der Spot schließlich zurückkommt.
- VIX-Optionen sind die implizite Volatilität des jeweiligen Abschnitts der VIX-Kurve und damit eine Sicht auf die Form dieser Kurve, einschließlich Kurtosis und Skew.
- Variance Swaps werden nach Strike, der Referenz der realisierten Volatilität, Vega-Nominal, Variance Units und Fälligkeit quotiert. VIX-Optionen sind die implizite Volatilität des jeweiligen Abschnitts der VIX-Kurve.
- Für den Time Butterfly wird angenommen, dass die implizite Volatilität aller Verfälle gleich ist. Unterscheidet sich die implizite Volatilität über die Verfallsmonate, kann ein Long-Time-Butterfly ein Credit sein.
- Langfristige Optionen haben größere Vega-Werte als gleichwertige kurzfristige. Deshalb ändert sich der längere Call bei einer Volatilitätsänderung schneller als der kürzere, und der Kalender weitet oder verengt sich mit der Volatilität.
- Ein Time Butterfly, auch Time Fly, besteht aus Optionen gleichen Typs und gleichen Ausübungspreises mit drei Verfallsdaten und ungefähr gleichem Zeitabstand. Die äußeren Monate heißen Flügel, der innere Körper. Er ist zugleich ein langfristiger Kalender und die Gegenposition in einem kurzfristigen Kalender mit einem gemeinsamen Verfallsmonat.
- Kurze Fristen variieren stärker als lange, deshalb ist langfristige Volatilität oft leichter zu prognostizieren. Große und kleine Schwankungen gleichen sich über lange Fristen aus.
- Die implizite entfernter Monate bleibt näher am Mittel, weil die Rückkehr über lange Fristen wahrscheinlicher ist.
- Eine Vegasumme von null belegt kein fehlendes implizites Risiko, wenn sich die implizite je Verfall verschieden schnell ändert.
- Es gibt kein einziges Termstrukturmodell für alle Händler. Die Modelle sind oft hausgemacht und sollen zur Mathematik und zur Markterfahrung des Händlers passen.
- Ein solches Modell braucht mindestens drei Eingaben: einen Primärmonat, eine mittlere Volatilität, zu der die implizite zurückkehrt, und einen Whippiness-Faktor für die Änderung der übrigen Monate relativ zum Primärmonat.
- Der Primärmonat ist oft der Frontmonat, in dem der Handel sich ballt.
- In Agrarmärkten ballt sich der Handel nahe Aussaat oder Ernte. Dann kann einer dieser Monate der bessere Primärmonat sein.
- Die Frontmonatsimplizite ist nahe dem Verfall oft instabil und passt nicht zur Termstruktur der übrigen Monate. Viele Händler bewerten den Frontmonat getrennt, das Modell gilt dann für alle anderen Monate.
- Abbildung 20-12 ist typisch, wenn nur die jüngste Volatilität des Basiswerts und das Mittel die implizite treiben. In manchen Märkten kommt ein saisonaler Volatilitätsfaktor hinzu.
- Sommerverfälle in Agrarmärkten handeln wegen Hitze und Dürre typischerweise zu höherer impliziter Volatilität, unabhängig von der Jahreszeit. Einzelne Energiemonate können wegen kalter Winter und heißer Sommer dauerhaft höher liegen.
- Ein verlässliches Termstrukturmodell ist in solchen saisonalen Märkten schwer.
- Die Kalenderspread-Implizite ist die eine Volatilität, die den Spreadpreis trifft, und vergrößert die Abweichung einzelner Monate von der Best-Fit-Linie.
- Bei abwärts geneigter Kurve liegen alle Spread-Impliziten darunter, bei aufwärts geneigter darüber. Exakt auf der Linie ist kein Kalenderspread offensichtlich fehlbewertet.
- Die Forward-Volatilität zwischen zwei Verfällen hat dieselbe Struktur wie die Spread-Impliziten und zeigt dieselbe Fehlbepreisung der Monate.
- Für einen am Geld liegenden Spread schätzt (O2 minus O1) geteilt durch (V2 minus V1) die Implizite, weil das Vega am Geld gegenüber der Volatilität relativ konstant ist.
- Mit ablaufender Zeit wandert ein aus dem Geld liegender 90-Put bei Basis 100 relativ weiter aus dem Geld. Im Investment Skew steigt seine implizite Volatilität, und der Skew wirkt schärfer. Ohne Anpassung zeigt die FTSE-Abbildung vom 16. März 2012, Index 5.965,58, die Kurven für April mit einem Monat, Juni mit drei Monaten und Dezember mit neun Monaten.
- Zum Vergleich verschiedener Verfälle wird jeder Strike in Standardabweichungen ausgedrückt, ln(X/S) geteilt durch σ mal der Wurzel aus t, am Geld 0. Theoretisch korrekter ist der Forward statt des Spots. In dieser Skala sind die FTSE-Skews von April, Mai mit zwei Monaten, Juni, September mit sechs Monaten und Dezember 2012 ähnlich, aber nicht identisch.
- Skews eines Finanzprodukts ähneln sich tendenziell über die Verfallsmonate. Skews eines Rohstoffs unterscheiden sich oft stärker. Weizen am 27. Januar 2012, März, Mai, Juli, September und Dezember, zeigt mehr Krümmung und weniger Gleichlauf, möglicherweise wegen saisonaler Volatilität oder kurzfristiger Angebots- und Nachfrageungleichgewichte.
- Dieselbe prozentuale Preisänderung ist über eine kürzere Restlaufzeit relativ größer. Ein 10-Prozent-Move über eine Woche wiegt mehr als derselbe Move über einen Monat, und das verändert die Form des Skews entlang der Laufzeiten.
- Die Volatilitäts-Termstruktur über die Verfalldaten, verbunden mit dem Skew über die Ausübungspreise, bildet die Volatility Surface. Je mehr Strikes und Verfälle vorhanden sind, desto genauer ist die Fläche.
- Sieht ein Händler die Skews zweier Verfallmonate relativ zueinander fehlbewertet, nimmt er in einem Verfall eine Skew-Position und im anderen die gegenläufige.
- Geht es nur um den Skew und nicht darum, ob die implizite Volatilität hoch oder niedrig ist, werden Kalenderspreads mit ungefähr gleichem Vega gewählt. Verbleibende Deltas lassen sich mit dem Basiswert absichern.
- Ist die implizite Volatilität im Juni niedrig im Vergleich zum März, werden Kalender gekauft, also Juni-Optionen gekauft und März-Optionen verkauft. Passen die Skews zugleich wie in der Abbildung nicht zueinander, werden Put-Kalender gewählt: aus dem Geld liegende Juni-Puts kaufen und März-Puts verkaufen. Call-Kalender werden gemieden, weil sich Volatilität und Skew ausgleichen.
- Ist die implizite Volatilität im Juni hoch im Vergleich zum März, werden Call-Kalender verkauft, weil die Juni-Calls sowohl bezüglich der impliziten Volatilität als auch bezüglich des Skews zu teuer sind.
- Scheint die Kurtosis zweier Monate relativ fehlbewertet, können Juni-Strangles gekauft und März-Strangles mit ungefähr gleichem Vega verkauft werden, damit nur die Kurtosis die Strategie treibt. Ist die Juni-Implizite zugleich niedrig gegen März, sind die Juni-Optionen relativ zu März in Volatilität und Kurtosis billig.
- VIX-Futures bilden die Termstruktur der impliziten Volatilität des S&P 500 ab. Meist liegen sie in Contango, also aufwärts geneigt: lange Laufzeiten handeln höher als kurze. Weniger häufig liegen sie in Backwardation, also abwärts geneigt.
- Ein typisches Contango zeigt die Abbildung für die Futures im August 2012. Eine Backwardation zeigen die Futures ein Jahr zuvor, im August 2011. In der zweiten Hälfte 2008, abgebildet am 28. August, 25. September, 23. Oktober und 20. November, wechselten die VIX-Futures dramatisch von Contango zu Backwardation.
- Im normalen Contango läuft der Future bei unveränderten Marktbedingungen mit der Zeit die Kurve hinunter und verliert allmählich an Wert.
- Der Futurepreis sagt, wo der Markt die SPX-Implizite am Verfall des Futures erwartet. Ist die Implizite heute hoch oder niedrig, der Markt erwartet aber eine Änderung bis zum Verfall, wird der Future entsprechend bepreist. Ein Anstieg des Index hebt den Future nicht notwendig um denselben Betrag.
- Vier Merkmale einer einfachen Future-Strategie: Im Contango fallen die VIX-Futures bei unverändertem Index mit der Zeit unvermeidlich. Der Futurepreis ändert sich fast nie so schnell wie der Index. Am Future-Verfall müssen Future- und Indexpreis zusammenlaufen. Für die meisten Händler ist die Nachbildung des Index unrealistisch, deshalb sind Futures oft unabhängig vom Index zu bewerten.
- Kaufen kann sich lohnen, wenn der Indexanstieg nahe am Verfall kommt oder so groß ist, dass die Termstruktur von Contango nach Backwardation kippt. Verkaufen kann sich lohnen, wenn der Rückgang nahe am Verfall kommt oder so groß ist, dass die Struktur von Backwardation nach Contango kippt. In beiden Fällen ist die Future-Änderung fast immer kleiner als die Indexänderung.
- Ist die Termstruktur eine Gerade mit konstanter Steigung, bleibt der Spreadwert unverändert, ob die Futures steigen oder fallen. Im Contango verlieren beide gleich schnell an Wert, in Backwardation gewinnen beide gleich schnell. Ist die Struktur gekrümmt, der viel häufigere Fall, ändert sich der kurze Future schneller als der lange.
- Bleibt die Form unverändert, ist in einem Contango-Markt der Kauf des langen und der Verkauf des kurzen Futures profitabel, in einem Backwardation-Markt der Kauf des kurzen und der Verkauf des langen.
- Wird ein Contango weniger gekrümmt oder bewegt sich Richtung Backwardation, ist der Verkauf des Spreads wahrscheinlich profitabel, also langer Monat verkauft und kurzer gekauft. Wird eine Backwardation weniger gekrümmt oder bewegt sich Richtung Contango, ist der Kauf des Spreads wahrscheinlich profitabel, also langer Monat gekauft und kurzer verkauft. Der kurze Kontrakt ändert sich fast immer schneller als der lange.
- Die rückwärtigen Future-Monate sind fortschreitend weniger volatil als der Frontmonat. Das spiegelt die zusammenlaufende Termstruktur des Index.
- Der VIX selbst ist eine 30-Tage-Implizite aus den zwei Verfällen, die 30 Tage einklammern, gewichtet nach der Nähe zu 30 Tagen. Gehandelte VIX-Kontrakte verfallen typischerweise 30 Tage vor den SPX-Optionen, aus denen sie gerechnet werden.
- Vor dem Verfall gibt es keine Optionen mit genau 30 Tagen Restlaufzeit, obwohl der VIX eine konstante 30-Tage-Implizite ist. Zwei Strips, die 30 Tage einklammern, werden so gewichtet, dass eine 30-Tage-Implizite entsteht. Am Verfall genügt eine einzelne Strip von SPX-Optionen, die in 30 Tagen verfallen.
- Die kurze und die lange Strip einer VIX-Nachbildung verfallen nicht gleichzeitig. Die lange Strip wird am VIX-Verfalls-Mittwoch durch die besondere Eröffnungsrotation geschlossen, die kurze am Freitag unmittelbar davor oder danach.
- Eine am Geld liegende Volatilität konstanter Laufzeit entsteht, indem das gewichtete Mittel der acht Geld- und Brief-Impliziten um den Geldpunkt mit dem entsprechenden Wert einer anderen Laufzeit gemittelt wird. Die Details dieser Konstruktion können die Endzahl deutlich verändern.
- Abbildung 5.3 zeigt die Termstruktur der am Geld liegenden impliziten Volatilität von QQQQ am 1. August 2007. Abbildung 5.1 zeigt die ganze Fläche desselben Tages über Strikes und Laufzeiten.
- Die Forward-Volatilität vom ersten Verfall T_1 bis zum zweiten Verfall T_2 ist die Wurzel aus (σ_2² T_2 − σ_1² T_1) geteilt durch (T_2 − T_1). Liegt die Frontmonats-Implizite unter der des zweiten Monats, wird einem anstehenden Ereignis keine Bewegung zugerechnet.
- Die dem Ereignis zugerechnete Volatilität ist die Wurzel aus (σ_1² − σ_2²) mal T_1 mal T_2 geteilt durch (T_2 − T_1). Der erwartete absolute Sprung ist die Wurzel aus (2/π) mal dieser Ereignisvolatilität.
- Teilt man alle Volatilitäten eines Monats durch die am Geld liegende Volatilität dieses Monats, ist die Kurve über die Verfälle bemerkenswert konstant. QQQQ am Morgen des 13. September 2007: skalierte 10-Delta-Werte Oktober, November, Dezember und März 1,47, 1,47, 1,46 und 1,44, 50-Delta überall 1,00, gegenüberliegendes 10-Delta 0,77, 0,77, 0,79 und 0,79. Bei Interpolation und der Breite der Geld-Brief-Spanne in Volatilität ließe sich sagen, alle Monate hätten dasselbe Smile gehabt.
- Weil Volatilität mean-reverting ist, sollte ein Volatilitätspunkt Änderung im Frontmonat von einer kleineren Änderung in den hinteren Monaten begleitet sein. In der Praxis bewegen sich die hinteren impliziten Volatilitäten viel stärker, als rationale Erwartungen vorhersagen. Sie überreagieren.
- Stein (1989) dokumentierte den Effekt zuerst. Er besteht mehr als 20 Jahre später noch. Das legt eine psychologische Komponente nahe, weil Ausführung, Anpassung der Fläche und Risikomanagement sich in dieser Zeit dramatisch geändert haben. Market Maker konzentrieren sich auf Orderflow und Risiko der kurzen Laufzeiten, wo das meiste Volumen liegt und sich das Gesamtrisiko am schnellsten ändert. Diese Aufmerksamkeit auf die Frontmonate schafft die Gelegenheit.
- Hypothese: Die langfristige implizite Volatilität ist der Durchschnitt aus der kurzfristigen impliziten Volatilität und dem erwarteten Wert der kurzfristigen impliziten Volatilität in der Zukunft. Gleichung 5.22: σ_l − Mittel = ein halb mal (σ_s − Mittel + erwartete künftige kurzfristige Abweichung). σ_l ist die langfristige, σ_s die kurzfristige implizite Volatilität, das Mittel ist das langfristige Durchschnittsniveau.
- Nach Erwartungswert und Umstellen gilt als Soll (künftige kurzfristige Volatilität minus heutige kurzfristige) minus 2 mal (langfristige minus kurzfristige) = 0. Gleichung 5.23.
- Getestet wird die Fehlreaktion, indem der Prognosefehler, der erste Term von Gleichung 5.23, auf die Steigung der Termstruktur regressiert wird. Unter rationalen Erwartungen sollte der Prognosefehler nur Rauschen sein. Stein zeigte, dass das nicht stimmt. Der Fehler ist systematisch verzerrt.
- Nimmt man für die instantane Volatilität einen AR(1)-Prozess an, ist die Proportionalitätskonstante zwischen vorderem und hinterem Niveau zu hoch. Theoretisch etwa 0,85, tatsächlich etwa 0,95. Die hinteren Monate überreagieren deutlich auf Bewegungen der kürzeren Optionen.
- Beispiel: langfristiges Mittel 0,15, Frontmonat 0,25. Bei 0,85 sollte die längere Option 0,15 + 0,85 mal (0,25 − 0,15) = 0,235 implizieren. Nutzt der Markt 0,95, liegt sie bei 0,245. 1989 war diese Differenz wirtschaftlich nicht bedeutsam, 2012 ist sie es. Stein spielte die praktische Folge herunter.
- Neben der Volatilität lassen sich Termstrukturen der impliziten Schiefe und der impliziten Kurtosis führen.
- Die Regel, dass die Futures-Kurve bei hohem VIX fällt und bei niedrigem steigt, gilt nicht immer: lag der VIX unter 20, war die Kurve in 22 Prozent der Zeit fallend, lag er zwischen 40 und 50, in 46 Prozent der Zeit steigend.
- Von 2006 bis 2011 mittelte die Frontmonats-Basis 0,66, das untere Dezil lag bei −1,40 und das obere bei 2,01; der VIX mittelte 23,7, die ersten beiden Futures 23,8 und 24,4.
- Der VIX lief in dieser Stichprobe von 9,9 bis 81,1, der Frontmonat wegen der Mean Reversion nur von 10,3 bis 69,0.
- VXX, gelistet im Januar 2009, war das erste erfolgreiche ETN auf den VIX und bildet den kurzfristigen VIX-Futures-Index von S&P ab, einen rollierenden 30-Tage-Future: täglich wird ein Dreißigstel des Front-Futures in den zweiten gerollt.
- VXZ wurde im Februar 2009 eingeführt und bildet die mittlere Frist ab, den vierten und den siebten VIX-Future.
- Liegt der zweite Future über dem ersten, verliert VXX am Rollen; eine steigende Termstruktur, also Contango, lässt VXX verfallen.
- VXX ist eine leicht gedämpfte, verfallende VIX-Reihe: die Korrelation zum VIX liegt meist über 90 Prozent, die Volatilität des VIX ist aber im Allgemeinen 1,5- bis 2-mal so groß wie die von VXX.
- VXZ ist stärker gedämpft, die Volatilität des VIX ist drei- bis viermal so groß.
- Der VXV ist der Drei-Monats-Index der impliziten Volatilität der CBOE und wird abgesehen von der Laufzeit wie der VIX berechnet; IVTS gleich VIX geteilt durch VXV, und ein IVTS über eins heißt fallende Termstruktur und Backwardation der Futures.
- Nach den Ergebnissen in Abschnitt 12.2 spricht ein IVTS über eins dafür, dass die Futures steigen.
- Es gibt keine ETNs auf den Cash-VIX, weil der VIX nicht replizierbar ist, und keine ETNs, die einen VIX-Future direkt abbilden, weil ein ETN ein auslaufendes Produkt nicht nachbilden kann.

## Funktionsweise

- Bleiben die Optionen am Geld, steigt der Kalender mit der Zeit, und der kurzfristige Kalender ist mehr wert als der langfristige. Kauf des kurzfristigen und Verkauf des langfristigen Kalenders, also Kauf des Körpers und Verkauf der Flügel, ergibt einen Debit und ist der Long-Time-Butterfly. Die Abbildung zeigt dafür minus 1 Mai-100-Call, plus 2 Juni-100-Calls und minus 1 Juli-100-Call.
- Beim gewöhnlichen Butterfly mit verschiedenen Ausübungspreisen ergibt Kauf der Flügel und Verkauf des Körpers einen Debit. Beim Time Butterfly mit verschiedenen Verfallsmonaten ergibt Kauf der Flügel und Verkauf des Körpers einen Credit.
- Der Long-Time-Butterfly bricht zusammen, wenn der Basiswert sich vom Ausübungspreis entfernt, hat deshalb negatives Gamma und positives Theta, und sein Wert fällt mit sinkender Volatilität, also positives Vega. Das ähnelt dem Long-Kalender.
- Kalenderspreads heißen auch Time Spreads oder Horizontal Spreads, weil die Verfallsmonate auf den Anzeigetafeln der Optionsbörsen früher waagerecht standen.
- Der Wert eines Kalenders hängt davon ab, wo der Markt beim Verfall der kurzen Option steht, was bis zum Verfall der langen Option geschieht, und von den Erwartungen künftiger Bewegung, wie sie die implizite Volatilität zeigt.
- Gleichung 4.9 erzeugt aus einem GARCH(1,1) eine Termstruktur der Varianzprognose: E[σ²_{t+τ}] = V + (α + β)^τ (σ²_t − V).
- GARCH-Modelle können nur Termstrukturen erzeugen, die exponentiell zum langfristigen Mittel streben.
- Eine gehöckerte Termstruktur, in der zum Beispiel die Zweimonatsvolatilität über der Einmonats- und der Dreimonatsvolatilität liegt, liegt außerhalb dieses Modells; solche Höcker werden am Optionsmarkt oft beobachtet, und der Markt glaubt insofern nicht an GARCH.
- Fallen die Futures auf den Cash zu, gewinnt der lange Front-Put wegen des höheren Gammas mehr, als der kurze zweite Put verliert; bei einem Spike des VIX verfallen beide Puts wertlos.

## Voraussetzungen


## Anwendung im Trading

- Die Tabelle Garch.xls zeigt die Volatilitäts-Termstruktur, die zum geschätzten GARCH(1,1)-Modell passt.
- Auf dem Reiter Calendar Curve lässt sich in Zelle C7 die beste Schätzung der aktuellen Volatilität eintragen; angezeigt wird die vom angepassten GARCH-Modell implizierte Kalenderkurve.

## Regeln und Kriterien

- Donninger (2011) setzt die Gewichte von VXX und VXZ nach dem IVTS: bis 0,91 sind sie −0,60 und 0,40, über 0,91 bis 0,97 sind sie −0,32 und 0,68, über 0,97 bis 1,05 sind sie −0,25 und 0,75, und über 1,05 sind sie −0,10 und 0,90.
- Die Gewichte von VXX sind in allen vier Stufen negativ.
- Bei IVTS über 0,97 wird ein steigender VIX erwartet, und der Short in VXX ist dort nur der Hedge gegen einen scharfen Rückgang.
- Bei Contango kauft der Kalender-Put-Spread den ATM-Put des Frontmonats und verkauft für denselben Dollarbetrag den Put des zweiten Monats mit demselben Strike.

## Risiken und Grenzen

- Langfristige Optionen haben größeres Vega. Zwei oder drei Punkte Fehler bei langer Laufzeit können mehr wirken als fünf oder sechs Punkte bei kurzer Laufzeit.

## Beispiele

- Bei einem Mittel von 25 Prozent können zu einem März von 30 Prozent ein Juni von 28 und ein September von 26 Prozent gehören. Fällt der März auf 20 Prozent, können Juni 22 und September 24 Prozent stehen.
- Positionsvegas April plus 15, Juni minus 36, August minus 21 und Oktober plus 42 summieren sich zu 0. Steigt April um 3 Punkte und die ferneren Monate um 2, 1,5 und 1,1 Punkte, ist der Gewinn minus 12,30. Der spiegelbildliche Rückgang bringt plus 12,30.
- Je Prozentpunkt der April-Impliziten sind die relativen Raten 0,67, 0,50 und 0,37. Die angepassten Vegas minus 24,12, minus 10,50 und plus 15,54 ergeben mit dem April-Vega von plus 15 eine Änderung von minus 4,08 je Prozentpunkt.
- Bei EuroStoxx-50-Optionen am Geld im Jahr 2010, Laufzeiten bis 24 Monate, gerechnet am ersten Freitag jedes zweiten Monats, war die Kurve Anfang Februar abwärts geneigt, im April nach fallender Indexvolatilität aufwärts invertiert, im Juni nach dem Volatilitätssprung wieder abwärts und in der zweiten Jahreshälfte relativ flach.
- Im Dezember 2010 lag die Frontmonatsimplizite trotz allgemein steigender Kurve weit über allen anderen Monaten. Das kommt in vielen Optionsmärkten häufig vor.
- Natural Gas 2009: die lange Implizite kehrt gegen etwa 40 Prozent. Der Oktober liegt wegen der Hurrikansaison, Höhepunkt August und September, Verfall gegen Ende September, stets darüber. Die US-Förderung sitzt an der nördlichen Golfküste.
- Am 5. Februar 2010, EuroStoxx 50, Basis 100, Zins 0: Februar 29,61 Prozent bei 14 Tagen, März 28,06 bei 42, April 27,15 bei 70, Juni 25,61 bei 133, September 25,08 bei 224, Dezember 24,71 bei 315, Juni 2011 23,99 bei 497 und Dezember 2011 23,80 Prozent bei 679 Tagen.
- Die Spread-Impliziten desselben Tages sind Februar/März 25,94, März/April 24,02, April/Juni 21,50, Juni/September 23,28, September/Dezember 22,70, Dezember/Juni 21,13 und Juni/Dezember 22,67 Prozent.
- Juni 2010 lag unter der Linie, September und Dezember darüber. Kauf April/Juni und Verkauf Juni/September ist ein Time Butterfly.
- Für das Aktienbuch ist April der Primärmonat, die mittlere Volatilität 30 Prozent, Juni ändert sich mit 75 Prozent der April-Rate und August mit 50 Prozent.
- April 34,27 Prozent liegt 4,27 über dem Mittel, Juni 33,20 liegt 3,20 darüber, etwa drei Viertel von 4,27, und August 32,14 liegt 2,14 darüber, etwa die Hälfte. Die aktuellen Impliziten passen zu dieser Struktur.
- Plus 20 Prozent relativ ergibt April etwa 41,12, Juni etwa 38,34 und August etwa 35,56 Prozent. Minus 20 Prozent ergibt April etwa 27,42, Juni etwa 28,06 und August etwa 28,71 Prozent.
- Die Eingaben sind Aktie 68,76, Zins 4,95 Prozent, Dividende 0,58 in zehn Wochen, April vier Wochen, Juni 13 Wochen und August 21 Wochen.
- Zins und implizite Volatilität werden über die Strikes konstant gehalten. Der Volatilitäts-Skew wird später behandelt. Gerechnet wird mit europäischen Optionen und Black-Scholes.
- Die abgebildete Kombination kauft aus dem Geld liegende Juni-Puts und verkauft aus dem Geld liegende März-Puts und verkauft zugleich aus dem Geld liegende Juni-Calls und kauft aus dem Geld liegende März-Calls. Das sind gekaufte Put-Kalender und verkaufte Call-Kalender.
- Über vier Tage im Juli 2011 stieg der Index von etwa 19,4 auf 23,7, plus 4,4 Punkte. Der August-Future mit noch etwa drei Wochen Laufzeit stieg nur von 19,3 auf 21,3. An den letzten beiden Tagen stieg der Index von 23,0 auf 23,8, die Futures änderten sich kaum.
- Über vier Tage im Dezember 2008 fiel der VIX von etwa 52,4 auf 44,9, minus 7,5 Punkte. Der Januar-Frontmonat fiel nur von 52,4 auf 47,4, minus 5,0.
- Für MSFT am 21. Mai 2007, mit ω = 0,00000505, α = 0,053 und β = 0,884 aus den Tagesrenditen vom 21. Mai 2003 bis zum 21. Mai 2007, zeigt Abbildung 4.2 die GARCH-Termstruktur.
- Der Volatility Cone von MSFT bis zum 30. April 2007 zeigt die erfahrenen Volatilitätsbereiche über 20, 40, 60, 120 und 240 Handelstage; in Tabelle 4.1 fällt das 20-Tage-Maximum von 0,465 auf ein 120-Tage-Maximum von 0,258, während die Mediane bei 0,159 und 0,181 liegen.
- Am 1. Juni 2011 stand der Front-Future bei 17,9 und der zweite bei 19,5, sodass VXX je Tag (1/30) mal (19,5 minus 17,9) gleich 0,05 verlor.
- Tägliche Anpassung zum Schluss, Start bei 100 Dollar und volle Wiederanlage brachten von Mitte August 2010 bis Mitte August 2012 eine annualisierte Rendite von 99 Prozent, einen maximalen Drawdown von 12 Prozent und eine Sharpe Ratio von 2,62.
- Das Portfolio schlug den einfachen Short in VXX: VXX fiel nach Berücksichtigung der Splits von 95,12 auf 11,51, die Sharpe Ratio war 1,5, und der Drawdown lief vom 7. Juli 2011 bei 20,11 bis zum 3. Oktober 2011 bei 56,84.
- Der Kalender-Put-Spread brachte von 2009 bis Ende 2011 im Mittel 15,2 Prozent annualisiert, bei einer Sharpe Ratio von 1,2 und einem größten Drawdown von 18 Prozent.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-011-p191-p210|S. 191–210]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 102–107 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-008-p102-p107|S. 102–107]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 235–242 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-027-p235-p242|S. 235–242]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 282 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-046-p282-p282|S. 282]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 283 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-047-p283-p283|S. 283]]

## Verwandte Themen
