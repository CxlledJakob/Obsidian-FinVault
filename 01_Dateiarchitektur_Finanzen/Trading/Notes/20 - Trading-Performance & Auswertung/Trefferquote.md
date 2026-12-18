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
aktualisiert: 2026-12-18
---

# Trefferquote


## Kurzdefinition

- Die Trefferquote ist der Anteil der Wetten mit positivem PnL.
- Die Trefferwahrscheinlichkeit p ist die Wahrscheinlichkeit, mit der die Gewinnauszahlung einer Wette eintritt.
- Die Zuverlässigkeit ist der Anteil der Gewinner, beim Signaleinstieg der Prozentsatz der Fälle, in denen das Signal nach einem gewählten Zeitabstand profitabel ist.
- Der Prozentsatz der Gewinne und Verluste misst das Verhältnis der Zahl der Gewinntrades beziehungsweise der Verlusttrades zur Gesamtzahl und ist ein Maß für die Zuverlässigkeit des Systems.

## Kernaussagen

- Die Trefferquote gehört zu den Performance-Kennzahlen ohne Risikoanpassung.
- Bei der Beurteilung von Runs ist eine hohe Trefferquote erwünscht, verbunden mit relativ wenigen Verlustwetten.
- Im Bild eines binären Klassifikators entspricht p der Precision: richtige Positive werden belohnt, falsche Positive werden bestraft, und Negative haben keine Auszahlung.
- Die Sharpe Ratio hängt in diesem Modell von der Precision ab.
- Viele Negative verkleinern die Zahl der Wetten und ziehen die Sharpe Ratio gegen null.
- Die beobachtete Trefferquote ist der Anteil der positiven Ergebnisse an allen Wetten.
- Die kritische Trefferwahrscheinlichkeit ist der Wert, unter dem die Strategie eine vorgegebene Ziel-Sharpe-Ratio verfehlt.
- Die Ausfallwahrscheinlichkeit der Strategie ist die Wahrscheinlichkeit, dass die Trefferquote unter diesem kritischen Wert liegt.
- Im Beispiel traf das Kaufsignal der Regel X in 700 von 1.000 Fällen zu, indem der Markt über die nächsten 10 Tage höher lag, und der induktive Schluss setzt diese Wahrscheinlichkeit für künftige Signale auf 0,7.
- Dieselbe Erfolgsquote von 70 Prozent auf nur 10 statt 1.000 Fällen machte den Schluss mindestens zehnmal unsicherer, sodass die künftige Treffgenauigkeit stark von der historischen Erfolgsquote abweichen kann.
- Je zahlreicher die angeführten Fälle und je höher ihre Qualität, desto wahrscheinlicher verallgemeinert sich die Trefferaussage zutreffend auf künftige Beobachtungen.
- Nichtuniverselle Verallgemeinerungen, auch probabilistische Verallgemeinerungen genannt, haben die Form, dass P Prozent der X die Eigenschaft Y haben oder dass X die Eigenschaft Y mit der Wahrscheinlichkeit P hat.
- Die Genauigkeit einer künstlichen Handelsregel ist der Anteil richtiger Signale und lässt sich experimentell setzen.
- Die erwartete Rendite wird gesteuert, indem die Wahrscheinlichkeit eines profitablen Monats verändert wird.
- Diese Wahrscheinlichkeit zeigt sich über eine sehr große Zahl von Monaten nach dem Gesetz der großen Zahlen; in jeder kleinen Monatsstichprobe schwankt der tatsächliche Anteil profitabler Monate zufällig um die vorgegebene Wahrscheinlichkeit.
- Eine gesetzte Wahrscheinlichkeit von 0,70 entspricht einem Roulette mit 100 Fächern, davon 70 Gewinn und 30 Verlust.
- Bei Gewinnwahrscheinlichkeit 0,50 und 24 Monaten liegt die mittlere Rendite ohne Data Mining im Schnitt bei null; wird die beste aus zwei oder mehr Regeln gewählt, zeigt sie wahrscheinlich eine Rendite über null, obwohl der Erwartungswert null ist.
- Für die Tests mit unterschiedlicher Güte wurde die Wahrscheinlichkeit eines profitablen Monats jeder Regel zufällig aus einer Verteilung gezogen, die der Vermögensverteilung ähnelt und einen langen rechten Rand hat.
- Regeln mit hoher erwarteter Rendite gelten als selten: eine erwartete Jahresrendite von 19 Prozent oder mehr trat etwa einmal unter 10.000 auf.
- Werden nur zwei Monate benutzt, ist die Wahl der Regel mit der besten beobachteten Performance nicht besser, als eine Regel zufällig aus dem Universum zu ziehen, und es ist gleichgültig, wie viele Regeln getestet werden.
- Die besten professionellen Trader haben selten eine Gewinnquote über 50 Prozent. Langfristig erfolgreiche Trader haben gewöhnlich mehr Verlierer als Gewinner.
- Die meisten Amateure akzeptieren diese Realität nicht und begrenzen deshalb den möglichen Verlust eines Trades nicht rücksichtslos.
- Eine Gewinnquote über 50 Prozent über die Zeit gehört zur Elite der Trader.
- Wer gut im Handel wird, hat etwa 30 bis 40 Prozent Gewinntrades.
- Deshalb müssen die Verluste relativ klein und die Gewinne relativ groß sein. Einen anderen Weg nennt der Text nicht.
- Wer gut im Trading wird, hat etwa 30 bis 40 Prozent Gewinntrades.
- Ein Richtungsmaß zählt Treffer und Fehler der Prognose von Auf- und Abwärtsbewegungen in einer 2×2-Tabelle; größere Werte auf der Diagonale, m11 für getroffene Anstiege und m22 für getroffene Rückgänge, bedeuten bessere Prognosen.
- Für das 8–4–1-Netz mit Heaviside-Ausgabe gilt eine Prognose als Anstieg, wenn die prognostizierte Wahrscheinlichkeit mindestens 0,5 ist; die Erfolgsquote dieser Regel beträgt 0,58.
- Diese Erfolgsquote schwankt von Schätzung zu Schätzung erheblich, und das Netz verwendet 49 Parameter.
- In der Tabelle für 24 Monate von Januar 1998 bis Dezember 1999 stehen 12 Treffer und 2 Fehler in der Zeile prognostizierter Anstieg sowie 8 Fehler und 2 Treffer in der Zeile prognostizierter Rückgang.
- Die χ²-Statistik dieser Tabelle ist 0,137 mit p = 0,71; das Netz schlägt eine Zufallswahl damit nicht signifikant.
- Über 500 Schätzläufe desselben Netzes sind Mittel und Median der Zahl der Richtungsfehler 11,28 und 11, bei einem Maximum von 18 und einem Minimum von 4.
- Torngren und Montgomery (2004): Laien und professionelle Investoren sollten monatlich aus einem Paar bekannter Blue Chips die outperformende Aktie wählen, mit Name, Branche und Zwölfmonatsperformance. Beide Gruppen lagen schlechter als ein Münzwurf.
- Die Studierenden waren rund 59 Prozent zuversichtlich, die Profis im Schnitt 65 Prozent. Bei angegebener Sicherheit von 100 Prozent lagen die Profis in weniger als 15 Prozent der Fälle richtig und deutlich hinter den Laien.
- Tyszka und Zielonka: Nur etwa ein Drittel der Finanzanalysten traf den richtigen von drei etwa gleich wahrscheinlichen Ausgängen für den Indexstand in rund eineinhalb Monaten. Bei den Wettervorhersagern für die April-Temperatur waren es etwa zwei Drittel.
- Bei Tetlock lagen Experten, die 80 Prozent oder mehr Konfidenz angaben, nur in etwa 45 Prozent der Fälle richtig. Über alle Prognosen waren sie kaum besser als ein Münzwurf.
- Ärzte, die zu 90 Prozent sicher waren, lagen bei Plous (1991) in weniger als 15 Prozent der Fälle richtig.
- Leli und Filskov (1981): Das Modell erkannte 83 Prozent neuer Fälle fortschreitender Hirnfunktionsstörung; unerfahrene Fachleute lagen bei 63 Prozent, erfahrene bei 58 Prozent.
- Mit der Ausgabe des Modells stiegen die Trefferquoten der Unerfahrenen auf 68 Prozent und der Erfahrenen auf 75 Prozent, beide weiter signifikant unter dem Modell, und die Verbesserung hing vom Ausmaß der Modellnutzung ab.
- Grove et al. (2000): Über 136 Studien lag die durchschnittliche Trefferquote der Fachleute bei 66,5 Prozent und die der Quant-Modelle bei 73,2 Prozent.
- Von den 136 Studien sprachen 64 klar für das Modell, 64 lagen ungefähr gleich, und acht sprachen für den Menschen; in diesen acht hatten die Menschen mehr Information.
- Von den in Pennsylvania auf Bewährung Entlassenen wurden 25 Prozent innerhalb eines Jahres wieder eingesperrt, flüchtig oder erneut verhaftet, und der Ausschuss hatte keinen dieser Fälle vorhergesagt.
- An der University of Texas erhielten 82 Prozent jeder der beiden nach Interviewrang getrennten Gruppen den MD; Honors und die übrigen Stufen zeigten ebenfalls keinen Unterschied, sodass das Interview keine nützliche Funktion hatte.
- Im einfachen Value-Screen auf trailing PE schlagen 50 Prozent der Aktien über ein Jahr den Markt; bei fünf Jahren steigt diese Trefferquote auf 57 Prozent, aber nicht massiv.
- Piotroski (2000) findet, dass nur 42 Prozent der Value-Aktien auf Jahressicht den Markt schlagen.
- Aus den 23 Prozent Big-Value-Aktien, die sich neu bewerten, folgt, dass nur rund ein Viertel der Type-II-Value-Aktien positive Überschussrenditen erzeugt.
- Im Growth-Portfolio haben nur rund 38 Prozent eine über dem Markt liegende Rendite; erfolgreiches Growth-Investing ist das Treffen der Gewinner.
- Die Growth-Trefferquote fällt mit längerem Horizont, weil das Risiko eines Earnings-Torpedos steigt.
- Momentum hebt den Anteil outperformanceender Growth-Aktien auf Einjahressicht von 38 auf 41 Prozent.
- Im Value-Universum steigt die Zwölfmonats-Trefferquote durch Momentum von 50 Prozent auf etwas über 55 Prozent.
- Value-Investing lässt sich als Vermeiden von Verlierern beschreiben; ein Stop-Loss wird als mögliche Lösung genannt und nicht weiter untersucht.
- Der Anteil richtiger Calls ist die Größe f im Informationskoeffizienten, definiert als 2 mal (f minus 0,5).
- Der Informationskoeffizient ist 2 mal (f minus 0,5), wobei f der Anteil der richtigen Calls des Managers ist. Ein Informationskoeffizient von 0,035 entspricht etwa 51 Prozent richtigen Entscheidungen.
- In den dismal years lagen die Informationskoeffizienten bei 0,07 für Value und Momentum, bei −0,02 für nur Value und bei 0,21 für nur Momentum.
- Das Modell billiger Länder erzeugte einen Informationskoeffizienten von etwa 0,17, unabhängig davon, ob das untere Tritil oder der Markt die Vergleichsbasis war.
- Über die von Grove et al. gesichteten Arbeiten lag die mittlere Genauigkeit der menschlichen Teilnehmer bei 66,5 Prozent und die mittlere Hit Ratio der quantitativen Modelle bei 73,2 Prozent.
- Goldbergs Regel auf zehn MMPI-Scores traf die Diagnose neurotisch oder psychotisch außer Stichprobe zu rund 70 Prozent und schlug selbst den besten Psychologen, auch wenn diesem die Regelvorhersage vorlag.
- Die Regel von Leli und Filskov erkannte 83 Prozent neuer Fälle. Unerfahrene Kliniker lagen bei 63 Prozent, erfahrene bei 58 Prozent. Mit der Modellausgabe stiegen die Quoten auf 68 und 75 Prozent und blieben unter dem Modell. Die erfahrenen waren ohne Modell schlechter als die unerfahrenen.
- Trefferquote und Profit Factor beschreiben die Performance einer Strategie am einfachsten; es gibt keine eindeutige Kombination beider, die zum Erfolg führt.
- Trendhandel akzeptiert eine relativ niedrige Trefferquote für einen relativ hohen Profit Factor.
- Sind die Indikatoren tatsächlich prädiktiv, hat kurzfristiger Handel eine höhere Trefferquote.
- Auch bei relativ hoher Trefferquote und hohem Profit Factor streuen die Equity-Kurven einer Strategie erheblich.
- Bei sorgfältig gewählten Expiration Straddles tritt in der großen Mehrheit der Fälle kein Gap ein. Im einzelnen Fall ist ein Verlust wahrscheinlicher als ein Gewinn.
- Eine Roulette-Zahl trifft im Mittel nur 1 von 38 Mal, also 37 Verluste auf einen Gewinn. Liegt der Einsatz unter dem theoretischen Wert von 95 Cent, selbst bei 50 Cent, bleibt das Spiel langfristig vorteilhaft, weil der eine Gewinn die kleinen Verluste überwiegt. Dieselbe Häufigkeitsstruktur trägt der Text auf billige Expiration Straddles über.
- Weil Verluste häufiger sind als Gewinne, wird nur ein Betrag eingesetzt, dessen Verlust verkraftbar ist. Die Rechnung setzt voraus, dass der Händler im Geschäft bleibt.
- Der Satz garantiert 75 Prozent richtige Prognosen darüber, ob der morgige Spread größer oder kleiner ist als der heutige, für unabhängig identisch verteilte stetige Größen mit Median m.
- Bedingt ist die Trefferquote, dass der nächste Spread kleiner ist gegeben der heutige liegt über dem Median, gleich 3/4, und ebenso für die Wetten auf einen Anstieg; über alle Wetten sind drei Viertel Gewinner, weil jede Medianseite die Hälfte der Zeit eintritt.
- Stimmt die Richtung nur in (50 plus ε) Prozent der Fälle, ist der Nettogewinn 2ε Prozent der Wetten; bei 51 Prozent Treffern stehen 51 Gewinner und 49 Verlierer je 100 Wetten, also netto 2 Gewinnwetten, die die Kosten aller 100 Wetten decken müssen.
- Auf- und Ab-Prognosen werden dabei als gleich genau angenommen, und der Durchschnitt ist nur bei genügend vielen Wetten ein verlässlicher Leistungsindikator.
- Liegt der Spread an acht von zehn Tagen genau auf dem Median, wird nur in 20 Prozent der Zeit prognostiziert; falsch gelesen entstünde ein Verhältnis von fünf zu eins zwischen erwarteter und tatsächlicher Rendite, richtig ist 3/4 mal 1/5 gleich 3/20.
- Symmetrie von Gewinn und Verlust vereinfacht nur; ein großer Gewinn bezahlt viele kleine Verluste, und ein Stop, der Verluste kürzt ohne Gewinne zu kappen, kann die ausbeutbare Trefferlage verbessern.
- Analytisch hat jeder der beiden disjunkten Teile der 75-Prozent-Aussage die Wahrscheinlichkeit 3/8, die Summe ist 3/4.
- Für eine diskrete Zwei-Punkt-Verteilung mit Wahrscheinlichkeit p ist die entsprechende Trefferwahrscheinlichkeit 2p mal (1 minus p) und höchstens 1/2, erreicht bei p = 1/2.
- In einer Normal-invers-Gamma-Stichprobe von 1.000 Werten gehen 75,37 Prozent der Ein-Tages-Bewegungen zum Median.
- Ein AR(1) mit r = 0,71 zeigt 62 Prozent reversive Bewegungen, nach lokalem Median mit Fenster 10 sind es 65 Prozent, also deutlich unter 75 Prozent, sobald serielle Korrelation vorliegt.
- Am US-30-Jahres-Bond-Future, etwa 250 Handelstage je Jahr, sind die bedingten Quoten für einen Anstieg gegeben der Vortag liegt unter dem Median, für einen Rückgang gegeben der Vortag liegt über dem Median, und die Gesamtquote: 1990 70, 75 und 73 Prozent, 1991 77, 72 und 74 Prozent, 1992 78, 76 und 77 Prozent, 1993 78, 76 und 77 Prozent, 1994 78, 76 und 77 Prozent, über alle Jahre 77, 75 und 76 Prozent.
- In der Praxis wird auch unter den günstigsten Umständen weniger als 0,75 beobachtet, weil die Annahmen des Satzes verletzt sind.
- Darf jeder Tag im Fenster einzeln gelten und sind die Tage unabhängig, steigt die Wahrscheinlichkeit mindestens einer reversiven Bewegung; sie wird für n von 1 bis 20 aus der Binomialverteilung gerechnet, mit Ein-Tages-Wahrscheinlichkeit 0,75 und zusätzlich gezeichnet für 0,25, 0,35 und 0,5. Ist nur die k-Tage-Bewegung als Ganzes sichtbar, bleibt die Trefferlage die des einen Tages.
- Die Wahrscheinlichkeit einer reversiven Bewegung vom Preis an Tag t ist 0,75 an Tag t plus 1 und ebenso an Tag t plus 2.
- Unter dem stationären Modell unabhängiger, identisch verteilter Preise treten Reversionsbewegungen in 75 Prozent der Zeit auf. Der Anteil hängt nicht von der Verteilungsform ab, also auch nicht davon, ob die Aktie niedrig- oder hochvolatil oder ausreißeranfällig ist.
- Der Anteil der Richtungsbewegungen ist verteilungsfrei. Der erwartete Betrag der Bewegung ist es nicht.
- Bei gleicher unbedingter Preisverteilung senkt ein höheres Verhältnis von Gewinnern zu Verlierern die Varianz der Gewinne.
- Das Verhältnis von Gewinn- zu Verlustwetten allein sagt nichts über die Stabilität außer sich selbst. Nötig sind die Beträge der Gewinne und Verluste.
- Das Signal blieb vorhanden, allgemein mit einem hohen Prozentsatz an Gewinnwetten.
- Die Minderheit der verlierenden Trades machte größere Verluste.
- Viele Trades erzeugten eine positive Rendite, im Mittel eine niedrigere als in früheren Jahren.
- Die Rendite auf abgeschlossene Roundtrip-Wetten war niedriger als zuvor.
- Wäre das Signal Rauschen, wäre der erwartete Ertrag der Wetten im Mittel null.
- Für die Mehrheit der Trades über drei Jahre ist die Korrelation von prognostizierter und erzielter Rendite positiv und statistisch signifikant.
- Die Zahl der Gewinn- versus Verlusttrades ist eine Grundkennzahl dafür, wie gut Märkte gelesen werden; der Maßstab ist der Vergleich mit den eigenen historischen Normen, nicht das Treffen einer bestimmten Zahl.
- Vor dem Handel zum Lebensunterhalt muss der durchschnittliche Prozentsatz der Gewinn- versus Verlusttrades bekannt sein, und ebenso, wie viel Variation dieser Quote für einen selbst normal ist.
- Ob der Verdienst daraus kommt, öfter richtig als falsch zu liegen, aus größeren Gewinntrades als Verlusttrades, oder aus einer Kombination, ist eine eigene Frage neben der Quote.
- Wer einen Dollar riskiert, um zwei oder mehr zu machen, kann in weniger als der Hälfte der Fälle richtig liegen und trotzdem in der Plusspalte enden.
- An einzelnen Tagen hat der Trader mit negativer Kante Gewinntage und der mit positiver Kante Verluste; über die Serie von 100 Tagen zeigt sich die Quote.
- Nichts unter den Indikatoren gibt 100 Prozent Gewinntrades; die Suche danach ist vergeblich, und die Anstrengung für den Erfolg gehört woandershin.
- Michael Seneadza wusste, dass er über die Zeit Geld machen kann, auch wenn er mehr Verlusttrades als Gewinntrades hat, solange er am Geschäfts- und Tradingplan bleibt und gute Setups weiter nimmt.
- Den Ausgang eines einzelnen Trades muss er dafür nicht kennen.
- Ein System mit einer 50:50-Chance, etwa per Münzwurf, ist ohne eine Kante über die Quote nur erfolgreich handelbar, wenn ein Profi die Disziplin für die nötigen Money-Management-Regeln aufbringt.
- Die Charts der besten Trader sind nach Chris nackte Preisbalken oder sie fehlen ganz.
- Diese Trader sind keine Magier, und auch sie haben keinen Indikator, der immer gewinnt. Divergenz von Preis, ein nahes Hoch oder Tief und eine Gelegenheit lesen sie aus dem langen Folgen des Preises.
- Dave Mabe: Eine hohe Trefferquote korreliert schlecht mit Geldverdienen, und die Trefferquote ist überschätzt.
- Eine seiner profitabelsten Strategien hatte eine Gewinnquote unter 30 Prozent.
- Die meisten guten Trader, mit denen der Autor gearbeitet hat, liegen nicht weit von einer Trefferquote von 50 Prozent.
- Ihr Erfolg kommt daher, im Recht den vollen Vorteil zu nehmen und im Unrecht die Verluste zu begrenzen.
- Anfänger konzentrieren sich darauf, recht zu haben und Unrecht zu vermeiden; erfahrene Trader rechnen damit, in einem erheblichen Teil der Trades falsch zu liegen, und akzeptieren das.
- Mike Bellafiore muss seine Win Rate kennen, neben den besten Plays, den profitabel gehandelten Aktien und den Liquiditätsstatistiken.
- Ray Barros verfolgt die Gewinn- und Verlustrate zusammen mit den durchschnittlichen Gewinn- und Verlustgrößen.
- Rob Hanna will vor dem Einstieg eine Vorstellung von seiner Erfolgsquote haben und backtestet dafür.
- Eine historische Trefferquote ist erst eine Edge, wenn sie gegen die Anytime-Odds derselben Frist gehalten wird: 25 von 30 Fällen, also 83 Prozent höhere S&P-Schlüsse nach zehn Handelstagen, standen 57 Prozent Anytime-Odds gegenüber.
- Die Anytime-Odds sind der Anteil aller Tage im Sample, an denen der Schluss zehn Handelstage später höher lag, nicht die Quote des ausgewählten Musters.
- David Adler zählt die Zahl der Gewinner und Verlierer, nach Tageszeit und je Markt, sowie die Zahl aufeinanderfolgender Gewinn- und Verlusttrades je Markt.
- Die Stundenanalyse nennt außerdem die Zahl der Gewinner und Verlierer nach der Tageszeit des Trades.
- Die Dummy-Variable ist 1, wenn die Preisänderung des Folgetages positiv ist, und 0 bei null oder negativ; die Summe der Einsen in jeder Hälfte zählt die Aufwärtstage.
- Bei einer Halbierung der Stichprobe sollten die Summen ungefähr gleich sein, wenn der laufende Tag die Folgerichtung nicht stark beeinflusst; deutlich weniger Aufwärtstage nach starken Tagen als nach schwachen Tagen stützen eine Hypothese.
- Er will klare Unterschiede sowohl in der durchschnittlichen Größe als auch in der Quote der Aufwärtstage, bevor er die Beobachtung zur Markthypothese macht.
- Sind nur die Durchschnitte verschieden und die Zahl der Gewinnstage ähnlich, kann die Trefferquote unverändert und nur die Tagesgröße betroffen sein.
- Dieselbe 0-und-1-Codierung lässt sich auf die unabhängige Variable legen, um zu prüfen, ob auf einen Aufwärtstag eher ein Aufwärts- oder ein Abwärtstag folgt.
- Wochentage lassen sich kategorisch codieren und die Folgerendite danach sortieren, ob bestimmte Wochentage günstigere oder ungünstigere Folgetage haben.
- Für das langfristige Blackjack-Vermögen wird ein Bernoulli-Spiel mit Trefferwahrscheinlichkeit 0,51 und Verlustwahrscheinlichkeit 0,49 angesetzt, passend zu einer mittleren Edge von etwa 2 Prozent.
- Die Edge eines erfolgreichen Kartenzählers schwankt je nach Günstigkeit des Decks von etwa minus 10 bis plus 10 Prozent. Wer in günstigen Lagen mehr und in ungünstigen wenig oder nichts setzt, erreicht eine einsatzgewichtete mittlere Edge von etwa 2 Prozent.
- Im Lotto 6/49 betragen die Gewinnwahrscheinlichkeiten 1 zu 13.983.816 für den Jackpot, 1 zu 2.330.636 für den Bonus, 1 zu 55.492 für fünf von sechs, 1 zu 1.032 für vier von sechs und 1 zu 57 für drei von sechs.
- Im Pferdebeispiel liegen die Wahrscheinlichkeiten, die Wette einzulösen, bei 0,570, 0,380, 0,285, 0,228 und 0,190, zu den Quoten 1 zu 1 bis 5 zu 1. Jede Kombination hat denselben erwarteten Rückfluss von 1,14 Dollar je Dollar.
- Die Wette gewinnt mit Wahrscheinlichkeit π größer als 1/2 den Bruchteil p des Vermögens und verliert ihn sonst; im Rechenbeispiel ist π = 0,60, der Vorteil also 60 minus 40 = 20 Prozentpunkte.
- Unterperformance zum Ziel 1 Prozent tritt ein, wenn die Zahl der Gewinne x die Ungleichung [x log(1 plus p) plus (T minus x) log(1 minus p)] geteilt durch T höchstens 0,01 erfüllt.
- Die Wahrscheinlichkeit dieses Ereignisses ist der Wert der kumulierten Binomialverteilung mit Gewinnwahrscheinlichkeit 0,60 an der größten ganzen Zahl x, die diese Ungleichung erfüllt.
- Die Effizienzgrenze aus Zielwachstum und Decay Rate verschiebt sich nach außen, wenn die Gewinnwahrscheinlichkeit von 60 auf 70 Prozent steigt.
- MacLean, Ziemba und Blazenko (1992) nehmen an, dass Kartenzählen eine Gewinnwahrscheinlichkeit von 51 Prozent erreichbar machen könnte.
- Die häufigste Systemwette ist Show auf einen Favoriten, und der Anteil gewonnener Wetten liegt bei etwa 59 Prozent, größengewichtet bei 71 Prozent, weil kürzere Quoten häufiger im Geld landen.
- Show- und Place-Wetten machen etwa 85 beziehungsweise 15 Prozent der Systemwetten aus.
- Die meisten erfolgreichen Spekulanten haben Trefferquoten von 35 bis 50 Prozent und sind nicht erfolgreich, weil sie Preise gut vorhersagen.
- Gute Trader verdienen gewöhnlich an weniger als der Hälfte ihrer Trades.
- Ein gutes System kann langfristig viel Geld verdienen und in 60 Prozent der Fälle verlieren.
- Die falsche Frage lautet, mit welchen Kriterien man einsteigen solle, um die meiste Zeit recht zu haben. Eine ganze Industrie beantwortet genau diese Frage.
- Heiße Investmentbücher füllen sich mit Einstiegsstrategien, die 80 Prozent Zuverlässigkeit oder große Gewinne beanspruchen.
- Der Pitch zu Volatility Breakouts behauptet nach dem Signal eine 80-prozentige Chance, am nächsten Tag Geld zu verdienen.
- Vorträge über Einstiegssignale mit hoher Wahrscheinlichkeit ziehen die Menge an, und weniger als 1 Prozent lernen dort etwas Wesentliches.
- Ein Zufallseinstieg liegt bei etwa 50 Prozent, im Allgemeinen zwischen 45 und 55 Prozent. Besser als der Zufall sind 55 Prozent oder mehr, besonders nach 1 bis 5 Tagen.
- Langfristige Systeme haben gewöhnlich eine Zuverlässigkeit unter 50 Prozent und verdienen nur an 30 bis 50 Prozent der Positionen.
- Kurzfristig muss die Zuverlässigkeit deutlich über 50 Prozent liegen, weil die Zeit die Gewinne begrenzt. Ausnahmen von dieser Faustregel kommen vor. Möglich sind 50 bis 60 Prozent, die meisten kurzfristigen Systeme liegen selten deutlich über 60 Prozent.
- Der Weg über große R-Multiples hat wahrscheinlich weniger als 35 Prozent Treffer und kann trotzdem sehr profitabel sein. Im Beispiel ist man nur in 25 Prozent der Fälle richtig.
- Einstiege hoher Wahrscheinlichkeit, die die meisten Leute wollen, funktionieren mit dem kurzfristigen Handel. Viele davon haben größere Verluste als Gewinne.
- Bei der Trendfolge kann die Zuverlässigkeit weit unter 50 Prozent liegen und trotzdem Gewinn entstehen, weil die durchschnittlichen Gewinntrades viel größer sind als die Verlusttrades.
- Ein Einstieg, der nur 40 Prozent Gewinner erzeugt, kann genügen, wenn Ausstieg und Positionsgröße verstanden sind.
- Ein Daytrading-System mit Zuverlässigkeit unter 50 Prozent und deutlich größeren Gewinnen als Verlusten brachte sehr hohe Renditen.
- Trendphasen machen möglicherweise nur 15 bis 25 Prozent der Zeit aus.
- Die erste Schlüsselvariable, die Zuverlässigkeit, ist die Zahl der Gewinntrades geteilt durch alle Trades und wird auch Hit Rate genannt. Bei 10 Aktientrades mit 6 Gewinnern beträgt sie 60 Prozent; sie ist der Anteil der Zeit, in dem man mit dem System recht hat.
- Die meisten Trader richten ihre Aufmerksamkeit auf dieses Rechtbehalten und blenden die anderen fünf Variablen aus.
- Der Schlüsselfaktor für den Wert eines Systems ist der Erwartungswert je riskiertem Dollar, nicht die Gewinnwahrscheinlichkeit. Menschen suchen dennoch Einstiege mit hoher Trefferquote, und solche Systeme gehen oft mit großen Verlusten und negativem Erwartungswert einher.
- Die Gewinnquote ist umgekehrt proportional zur Länge der Verlustserien. Die maximale Zahl aufeinanderfolgender Verluste über 1.000 Versuche lässt sich aus der Gewinnquote schätzen, der wahre Wert bleibt unbekannt.
- 95 Prozent oder mehr der Leute, die Handelssysteme entwerfen, suchen vor allem ein großartiges Einstiegssignal. Trader berichten von kurzfristigen Systemen mit 60 Prozent Zuverlässigkeit oder besser und wundern sich, warum sie kein Geld verdienen.
- Eine hohe Gewinnquote kann einen negativen Erwartungswert haben. Sehr wenige Einstiegstechniken schlagen einen einfachen Zufallseinstieg, einen Münzwurf zu einem zufälligen Zeitpunkt für long oder short.
- Der beste Weg, die Chancen zu verbessern, ist sicherzustellen, dass der Markt sich schon in der erwarteten Richtung bewegt, bevor man einsteigt.
- LeBeau und Lucas prüften Einstiegssignale historisch mit dem einzigen Ausstieg am Schluss nach 5, 10, 15 und 20 Tagen und verglichen den Anteil der Gewinntrades mit einem Zufallseinstieg. Die meisten Indikatoren waren nicht besser als der Zufall, darunter alle Oszillatoren und verschiedene Kreuzungen gleitender Durchschnitte.
- Die Zuverlässigkeit des Zufallseinstiegssystems lag bei etwa 38 Prozent. Ohne Kosten und ohne Stop hätte sie bei 50 Prozent liegen sollen. Die 12 Prozentpunkte zusätzliche Verluste kamen von Transaktionskosten und von dem Stop, obwohl er weit war.
- Ein engerer Stop senkt die Zuverlässigkeit weiter. Man muss viel mehr Trades machen, um einen Gewinn zu erzielen. Wer viele kleine Verluste nicht erträgt, scheitert an engen Stops.
- Die Strategie mit engem Stop erzeugt regelmäßig drei bis fünf Verluste in Folge. Viele Leute ertragen das nicht.
- Die waagerechte Achse der Erwartungswertgrafik ist die Zuverlässigkeit, der Prozentsatz der Gewinntrades.
- Die meisten Trendfolger verdienen in 40 bis 50 Prozent der Fälle Geld. Liegt die Zuverlässigkeit über 50 Prozent und das Verhältnis von Gewinn zu Risiko bei 3 oder besser, kann ein höherer Prozentsatz des Eigenkapitals ziemlich sicher riskiert werden.
- Für den Rest des Kapitels wird angenommen, dass jeder Trade im Portfolio beim Einstieg dieselbe Erfolgschance hat. Lässt sich erkennen, dass manche wahrscheinlicher gelingen, bekommen diese mehr Einheiten.
- Ist die Gewinnwahrscheinlichkeit unter 50 Prozent, können Verlustserien beim Martingale erheblich werden. Kasinos rechnen mit solchen Serien.
- Langfristig profitabel sind ein niedriges Chance-Risiko-Verhältnis bei hoher Trefferquote und ein hohes Verhältnis bei niedriger Trefferquote.
- Selbst bei einem hohen Verlustprozentsatz kann man profitabel bleiben: bei 80 Prozent Verlusten und einem Verhältnis über 4 ist die Erwartung positiv, weil jeder Gewinn 4 addiert und jeder Verlust 1 abzieht.
- Eine hohe Trefferquote ist belanglos, solange das Verhältnis der Strategie unbekannt ist.
- 70 Prozent Gewinne bei einem Verhältnis von 0,4 sind eine Verluststrategie, weil jeder Gewinn 0,4 addiert und jeder Verlust 1 abzieht.
- Trendfolge hat tendenziell niedrigere Trefferquoten und ein höheres Verhältnis; Mean Reversion tendenziell eine höhere Trefferquote und ein niedrigeres Verhältnis.
- Für das Limit, eine Strategie zu stoppen, werden die Gewinnprozentsätze zusammen mit dem herangezogen, was zur Aufholung eines Drawdowns nötig ist.
- Es ist sehr üblich, dass Trader bei etwa der Hälfte ihrer Trades Geld verlieren.
- Ist akzeptiert, dass grob die Hälfte aller Trades Geld verliert, besteht die erste Aufgabe darin, schnell zu erkennen, wann man falsch liegt.
- Die zweite Aufgabe besteht darin, aus den Verlusttrades zu lernen.
- Ein rein individueller Ansatz zum Trading ist suboptimal und trägt zur niedrigen Erfolgsquote einzelner Trader bei.
- Die Gewinne der Trader, die etwa die Hälfte der Trades verlieren, kommen daher, dass die Gewinntrades größer sind als die Verlusttrades.
- Ryan Worch erhebt am Monatsende den Prozentsatz der Gewinner gegen die Verlierer.
- Daneben stehen Average Win versus Loss, der prozentuale Equity-Einsatz und der prozentuale Gewinn oder Verlust je Trade.
- Er fragt, welche Merkmale die Gewinner und welche die Verlierer hatten und ob ein Muster erkennbar ist, und zeichnet das auf.
- Nur die Aufschlüsselung jedes Trades am Monatsende zeigt, ob gerade Breakouts, Mean Reversion oder Pullback-Trades belohnt werden.
- Im Münzspiel ist die Trefferquote 55 Prozent auf eine ausgeglichene Wette, 550 Gewinne von 1.000. Die Kelly-Fraktion ist dann 0,1.
- In Abbildung 8.4 wird in 45 Prozent der Fälle gewonnen, und Gewinne zahlen doppelt so viel wie Verluste. Die Kelly-Quote ist 0,175.
- Für ein binäres günstiges Spiel mit Trefferquote p über 0,5 ist die Kelly-Quote 2p minus 1, Gleichung 8.20.
- Sechs Gewinne aus zehn legen naiv die Quote 0,6 nahe. Der Posterior-Mittelwert ist (6 plus 1) durch (10 plus 2), also 7/12. Die naive Quote überschätzt immer. Etwa 27 Prozent der Posterior liegen unter 0,5.
- Gegen die naive Kelly-Quote ist die posterior-korrigierte Quote um den Faktor N durch (N plus 2) kleiner.
- Auch bei 55 Prozent Trefferquote verliert das Verdoppeln nach Verlusten irgendwann die Bankroll. Getauscht wird die Häufigkeit der Gewinne gegen die Größe der Verluste.
- Eine negative Progression kann eine Sitzung gewinnen, in der mehr Wetten verloren als gewonnen wurden, weil die Einsätze nach Verlusten größer sind.
- Für Oscars System im Craps ist die Trefferquote je Wette 244/495. Tabelle 8.2 rechnet außerdem mit 9/19 und mit 1/2.
- Je Underlying wird der Anteil der Tage festgehalten, die Gewinner oder Verlierer sind.
- Erfolgreiche Short-Volatilitäts-Trades können bis zum Verfall im Schnitt 75 Prozent Gewinntage haben.
- Ein Short-Straddle gewinnt an mehr Tagen, als er verliert, seine Verluste sind aber tendenziell größer als seine Gewinne.
- Eine hohe Trefferquote bedeutet keinen hohen Gewinn.
- Selbst eine Erfolgsquote von 99 Prozent scheitert über die Zeit in 1 von 100 Fällen, und der einzelne Trade kann genau dieser eine sein.
- Fünf aufeinanderfolgende Erfolge sind statistisch irrelevant.
- Die Trefferquote lag bei 38,46 Prozent: 10 Trades gewonnen, 15 verloren, und einen Trade hat der Autor nicht erwischt.
- Die niedrige Quote folgt daraus, dass in diesem Kapitel absichtlich riskantere Trades gewählt wurden, um verschiedene Perspektiven und Winkel zu zeigen.
- Kalkulierte Risiken können wertvolle Lernerfahrung bringen, auch wenn die Trefferquote dadurch niedriger liegt.
- Nur die sicherste Strategie für optimale Ergebnisse zu handeln kann eintönig sein und die Tiefe der gelernten Lektionen begrenzen.

## Funktionsweise

- Beim reinen Test der Einstiegszuverlässigkeit gibt es keine Stops und keine Transaktionskosten. Die Zuverlässigkeit soll vor diesen Zusätzen deutlich besser als der Zufall sein.
- Stops senken die Zuverlässigkeit, weil ein Teil der profitablen Trades mit Verlust ausgestoppt wird. Transaktionskosten senken sie ebenfalls.
- Eine Ausgangszuverlässigkeit von 60 Prozent fällt mit Stop und Transaktionskosten wahrscheinlich auf 50 bis 55 Prozent.
- Die Falsch-positiv-Rate ist der Anteil der Fälle, in denen das Konzept vorliegt, ohne dass ein guter Move folgt.
- Die im Text angegebene Formel für den Gewinnprozentsatz ist die Gesamtzahl der Trades geteilt durch die Zahl der Gewinntrades; die Formel für den Verlustprozentsatz ist die Gesamtzahl der Trades geteilt durch die Zahl der Verlusttrades.
- Die Kennzahl zeigt, wie oft gewonnen und verloren wird, und die künftige Performance wird in diesen Spannen erwartet.

## Voraussetzungen

- Ist die Zahl der Trades nicht hoch genug, lohnt die weitere Kennzahlenanalyse nicht, weil die Zuverlässigkeit voraussichtlich statistisch nicht signifikant ist.
- 50 oder weniger Trades können ein statistischer Zufall sein; eine Bewertung auf 30 Trades ist nicht dasselbe wie eine auf 300, und je mehr Trades, desto belastbarer die Deutung.
- Als Untergrenze für Schlüsse werden weniger als 30 Beispiele von Mathematikern nicht empfohlen; der Autor hält 30 für zu niedrig, nimmt sie aber als Minimum.

## Anwendung im Trading

- Bei einem Gewinnziel von 0,1 und einer Ziel-Sharpe-Ratio von 1,5 steigt die nötige Trefferwahrscheinlichkeit, wenn die Verlustauszahlung negativer wird oder die jährliche Wettzahl sinkt.
- Carstens' zweites Tool nimmt das Verhältnis von Gewinn- zu Verlusttrades; sinkt es, etwa weil Märkte fehlegelesen werden, ändern sich die simulierten Renditepfade.
- Die Quote soll je Segment getrennt werden: die durchschnittliche Zahl der Gewinner versus Verlierer kann insgesamt in Ordnung sein und in einem bestimmten Markt hinterherhinken.

## Regeln und Kriterien

- Liegt die Wahrscheinlichkeit, die kritische Trefferquote zu unterschreiten, über 0,05, wird die Strategie typischerweise als zu riskant verworfen.
- Die Verwerfungsgrenze von 0,05 gilt auch für Anlagen in Instrumenten mit niedriger Volatilität.
- Soll die Strategie eingesetzt werden, muss die kritische Trefferwahrscheinlichkeit gesenkt werden.
- Gesetze unterscheiden sich in ihrer Vorhersagekraft, und die mit den konsistentesten Beziehungen sind die wertvollsten.
- Bei sonst gleichen Bedingungen ist eine Regel der technischen Analyse, die in 52 Prozent der Fälle erfolgreich ist, weniger wertvoll als eine, die in 70 Prozent der Fälle funktioniert.
- Der Swing Entry sollte eine höhere Trefferquote haben als der Trailing-One-Bar-Entry, bei gewöhnlich größerem Kapitaleinsatz.
- Ein Einstieg sehr bald nach der Momentumumkehr der kleineren Zeitebene kann eine niedrigere Trefferquote haben, dafür einen kleineren Einsatz.
- Wirkt ein Einstieg am Ende von 20 Tagen in 60 Prozent oder mehr der Fälle zuverlässig, sieht das vielversprechend aus. Ein Schutzstop senkt diese Zuverlässigkeit, weil ein Teil der Signale den Stop unterschreitet und danach wieder profitabel würde. Ein nachgezogener Stop senkt sie noch einmal.
- Ein gutes Trendfolgesystem hat gewöhnlich eine Zuverlässigkeit unter 50 Prozent. Die meisten Trendfolgesysteme verdienen an wenigen guten Trades je Jahr, und die guten Systeme konzentrieren sich auf hohe R-Multiples.
- Ein Schluss im oberen Teil der Tagesspanne hat eine Zuverlässigkeit von 70 bis 80 Prozent für eine weiter reichende Eröffnung in derselben Richtung am nächsten Tag; das Umgekehrte gilt ebenfalls. Die Wahrscheinlichkeit, in dieser Richtung auch zu schließen, ist viel niedriger. Nach einem Trendtag, Eröffnung an einem Extrem und Schluss am anderen, ist die Umkehrwahrscheinlichkeit noch größer.
- Jede Abweichung von diesen Gewinn- und Verlustspannen kann ausreichen, das System neu zu bewerten.

## Risiken und Grenzen

- Der häufigste Induktionsfehlschluss ist die voreilige Verallgemeinerung aus zu wenigen oder qualitativ schlechten Belegen; Regelstudien mit nur wenigen erfolgreichen Signalen gehören vermutlich dazu.
- Es wird viele Setups geben, die gar nicht ausgeführt werden, und viele Verluste, bei denen der Markt sofort dreht und den Trade ausstoppt. Die Verluste sollen dann relativ klein bleiben.
- Anleger bevorzugen mehr Gewinn- als Verlustwetten und lesen das als stabilen Prozess. Dieser Schluss ist ohne die Beträge unzureichend.
- Weniger als 20 Prozent der Marktteilnehmer haben überhaupt ein System, das den Handel leitet.
- Die historische Analyse von Joes Trades fand Trefferquote und Gesamtprofitabilität bei den als hochüberzeugt markierten Ideen niedriger als bei den randständigeren Trades.
- Erreichten seine Orders oder Positionen einen bestimmten Anteil des durchschnittlichen Ein-Minuten-Volumens, stiegen die Chancen dramatisch, dass die Trades gegen ihn liefen. Bei hohem Volumen und hoher Liquidität im Buch waren auch größere Trades eher profitabel.
- Bei einer rein diskretionären Strategie lässt sich über eine begrenzte Zahl von Trades nicht wirklich wissen, ob die Performance auf Glück oder Können beruht.
- Maxwell verdiente im Scalp-Modus überraschend konsistent und verdiente nicht mehr, wenn er Positionen über Stunden oder Tage auf vorhergesagten Niveaus hielt.
- Sind 55 Prozent der Tage Gewinner, wird es nicht einfach dadurch besser, dass man diese Quote auf 65 Prozent hebt. Viele der Kennzahlen hängen zusammen.
- Manche Trader brauchen die regelmäßigen Gewinne der Short-Volatilität, andere kommen mit langen Verlustphasen und großen Gewinnen der Long-Volatilität zurecht. Beides gleich gut zu können ist unwahrscheinlich.
- Aus den letzten 50 Trades zu schließen, die Strategie funktioniere, ist Unempfindlichkeit gegenüber der Stichprobengröße: die Wahrscheinlichkeit einer Stichprobenstatistik wird ohne Rücksicht auf die Stichprobengröße beurteilt.
- Nach 10 Trades zu sagen, die Strategie funktioniere korrekt, überschätzt, was diese Trefferquote trägt.
- Über lange Zeit liegt die 20-Prozent-Variante vorn; in den ersten Trades kann die 75-Prozent-Variante trotzdem besser dastehen.

## Beispiele

- Bei symmetrischer Auszahlung und einer Trefferwahrscheinlichkeit von 0,55 erfordert eine annualisierte Sharpe Ratio von 2 insgesamt 396 Wetten pro Jahr.
- Bei 52 Wetten pro Jahr ist für eine annualisierte Sharpe Ratio von 2 eine Trefferwahrscheinlichkeit von 0,6336 nötig.
- Bei 260 Wetten, Verlustauszahlung minus 0,01 und Gewinnauszahlung 0,005 liefert eine Trefferwahrscheinlichkeit von 0,7 eine annualisierte Sharpe Ratio von 1,173.
- Bei 260 Wetten, Verlustauszahlung minus 0,01 und Gewinnauszahlung 0,005 liefert eine Trefferwahrscheinlichkeit von 0,72 eine annualisierte Sharpe Ratio von 2.
- Bei Verlustauszahlung minus 0,01 und Gewinnauszahlung 0,005 liegt die kritische Trefferwahrscheinlichkeit für eine Sharpe Ratio von null bei zwei Dritteln.
- Bei Verlustauszahlung minus 0,01 und Gewinnauszahlung 0,005 zehrt ein Rückgang der Trefferwahrscheinlichkeit von 0,7 auf 0,67 den erwarteten Gewinn auf.
- Im Value-Portfolio der billigsten 20 % erzeugen nur etwa die Hälfte der Titel die Outperformance im ersten Jahr und fast 60 % nach fünf Jahren.
- Im Portfolio der teuersten 20 % nach dem Kurs-Gewinn-Verhältnis schlagen im ersten Jahr nur 38 % der Titel den Markt und nach fünf Jahren 34 %.
- Von den langfristig besten Fonds lagen auf Basis von Jahresdaten 73 % einmal im untersten Dezil und auf Dreijahressicht einer von dreien.
- Das Portfolio aus Value-Rückkäufen minus Growth-Emittenten hatte nur in 6 von 30 Jahren eine negative Rendite.
- Der Dividendenrendite-Länderkorb trifft in 59 Prozent der Calls, der Kurs-Buchwert-Länderkorb in 56 Prozent.
- Beide Länder-Value-Strategien bestehen den t-Test auf unterschiedliche Mittel und den t-Test, dass die Long-Short-Rendite von null verschieden ist, Schwelle Betrag über 1,6 für 95 Prozent.
- Der Anteil richtiger Calls beträgt 0,57 im Kurs-Gewinn-Länderkorb.
- Der Anteil richtiger Calls beträgt 0,67 im Momentum-Länderkorb.
- Die erneut ausgewiesene Dividendenrendite trifft in 59 Prozent der Calls.
- In der Monte-Carlo-Tabelle wird ein Trade als Gewinner gewertet, wenn eine gleichverteilte Zufallszahl unter der Trefferquote liegt; 55 Prozent Gewinntrades gelten mit einem Profit Factor von 1,5 als repräsentativ für ein gutes System.
- In der Standardnormalstichprobe von 1.000 Werten als Reihe sind 351 Abwärtsbewegungen über dem Median und 388 Aufwärtsbewegungen darunter, zusammen 74 Prozent von 999 Paaren.
- Experimente mit echten Daten und einem Popcorn-Prozess zeigen einen Anteil der Gewinn-Tage bis auf 52 Prozent, obwohl 75 Prozent der Wetten gewinnen und die Sharpe Ratio über 2 liegt.
- Eine Strategie mit 80 Prozent Verlustfällen, Einzelverlusten nie über 0,1 Prozent und Gewinnen immer von 1 Prozent ist stabil und profitabel.
- Liegt der Preis über dem 95. Perzentil, stehen die Chancen 19 zu 1, dass der nächste Preis kleiner ist.
- Ein Trendfolger, der auf nur 40 Prozent der Trades Geld macht und diese Gewinner für relativ große Gewinne gegenüber den Verlierern reitet, soll diagnostizieren, wenn die Quote plötzlich auf 25 Prozent fällt: ob der Markt hackig und richtungslos geworden ist oder ob Einstieg oder Management verändert wurden.
- Je untypischer ein Fall auf 25 Prozent für den eigenen historischen Handel ist, desto eher wird in den Diagnosemodus gegangen.
- Gab es frühere Phasen mit 25 Prozent Gewinnern allein wegen langsamer, richtungsloser Märkte, kann ohne große Änderung ausgeritten und auf Märkte oder Tageszeiten mit größerer Gelegenheit fokussiert werden.
- Trader A gewinnt auf 48 Prozent der Trades, Trader B auf 52 Prozent, bei einem Größenverhältnis der Gewinner zu den Verlierern von 0,90 beziehungsweise 1,10 und 100 Dollar durchschnittlicher Größe der Gewinntage auf 20.000 Dollar.
- Über 100 Tage und zehn Läufe verliert A im Schnitt rund 3 Prozent und ist nie profitabel, B gewinnt rund 3 Prozent und verliert nie.
- Der Schritt von 52 auf 48 Prozent Gewinner ist nicht groß und kann, zusammen mit der Größe der Gewinne, aus Marktbewegung, Ausführung oder Konzentration eine Gewinnkante in einen konsistenten Verlierer drehen.
- Von 17 Place-Wetten mit erwarteter Rendite mindestens 1,20 landeten 7 im Geld, also 41 Prozent; von 14 zusätzlich gewählten Pferden mit wahrer Erwartung unter 1,20 landeten 4 im Geld, also 29 Prozent.
- Von 94 Show-Wetten mit erwarteter Rendite mindestens 1,20 landeten 52 im Geld, also 55 Prozent; von 59 zusätzlich gewählten lagen 39 im Geld, also 66 Prozent.
- Über alle ausgewerteten Bahnen wurden 312 von 531 Wetten gewonnen, 59 Prozent, größengewichtet 71 Prozent.
- In Aqueduct lagen 55 Prozent der Wetten und größengewichtet 65 Prozent im Geld, in Santa Anita 59 und 69 Prozent, in Exhibition Park 1978 56 und 72 Prozent, 1980 73 und 77 Prozent, an den Derby-Tagen 89 und 96 Prozent.
- Der Devisenhändler verdiente an 75 Prozent seiner Trades, bei etwa gleich großen Gewinnen und Verlusten.
- Rinderpreise im April lagen höher als im März in 67 Prozent der Fälle und höher als im Mai in 80 Prozent der Fälle.
- Von acht bis zehn Prognosen einer großen Preisänderung in einem typischen Jahr treten wahrscheinlich nur sechs oder sieben ein.
- Ein Muster in 14 der letzten 15 Jahre ist nicht notwendig gültig. Ein höherer Preis in 13 der letzten 14 Jahre an einem Kalendertag ist eine Korrelation, die Computer immer finden.
- Im ersten Murmelspiel gewinnt man etwa 60 Prozent der Züge, der Erwartungswert ist nur 20 Cent je Dollar. Im zweiten gewinnt man nur 36 Prozent der Züge, der Erwartungswert ist 78 Cent, fast viermal so hoch bei gleichem Opportunity-Faktor.
- Ein System mit 90 Prozent Gewinnern und 10 Prozent Verlierern, durchschnittlicher Gewinn 275 Dollar, durchschnittlicher Verlust 2.700 Dollar, hat die Erwartung minus 22,5 und verliert am Ende das Kapital.
- Das Beispielsystem über zwei Jahre hat 60 Gewinner von 103 Trades, also 58,3 Prozent, und 43 Verlierer, also 41,7 Prozent. Ohne Scratch-Trades wurde an 36 von 90 Trades Geld verdient, also an 40 Prozent.
- Freds System macht in 45 Prozent der Trades Geld, Ethels in 55,6 Prozent. Je riskiertem Dollar liegt Ethel bei 84 Cent und Fred bei 78 Cent; mal Gelegenheiten über ein Jahr liegt Fred bei 42,12 Dollar und Ethel bei 15,12 Dollar.
- Gegen den Erwartungswert gesetzt liegt man in 64 Prozent der Fälle richtig, hat eine Gewinnserie von 10 Trades und verliert 37 Prozent des Startkapitals.
- Über 1.000 Versuche im 60-Prozent-Spiel kann man leicht 10 Verluste in Folge haben. Drei Verluste in Folge haben etwa eine Chance von eins zu fünf.
- Das Zufallseinstiegssystem mit nachgezogenem Dreifach-Volatilitäts-Stop hatte eine Zuverlässigkeit von 38 Prozent, etwa der Durchschnitt eines Trendfolgesystems. Es verdiente in 80 Prozent der Läufe mit einem Kontrakt und in 100 Prozent der Läufe mit einem 1-Prozent-Risikomodell.
- Ein Elliott-Wave-Experte lag bei etwa 70 Prozent seiner Ideen richtig, aber nur 30 Prozent seiner Trades verdienten Geld. Ein sehr enger Stop warf ihn häufig hinaus, sodass er drei- oder viermal einsteigen musste; danach war er oft zu nervös für einen neuen Einstieg und verpasste die Bewegung.
- Gallachers einfache Umkehrmethode scheint trotz ihrer Schwächen 350 Prozent Rendite zu machen. Umkehrsysteme halten einen die ganze Zeit im Markt und haben keine ausgefeilten Ausstiege.
- Fünf Verlierer zu 100 Dollar und ein Gewinner von 2.000 Dollar: richtig in weniger als 17 Prozent der Fälle, Gewinn 1.500 Dollar vor Kosten. Die meisten Leute hätten mit dieser Trefferquote ein Problem.
- Im Beispiel mit Stop von 1 Dollar ist man einmal von sechs Mal richtig und macht trotzdem 1.500 Dollar netto vor Kommissionen.
- Mit dem weiten Stop von 600 Dollar kann derselbe erwartete Move ein einzelner Trade sein, der gar nicht ausgestoppt wird, statt sechs Trades mit weniger als 17 Prozent Trefferquote.
- Trader 1 verdient in 18 Prozent der Trades Geld. Die Überschrift des Standard-Trendfolgers nennt 40 Prozent Zuverlässigkeit, die Rechnung etwa 44 Prozent.
- Trader 3 muss in mindestens 60 Prozent der Fälle recht haben. Das Gewinnziel beim 0,6-Fachen der Average True Range wird in mindestens 60 Prozent der Fälle erreicht.
- Der Market Maker bekommt den Spread in etwa 90 Prozent der Fälle, hat in 5 Prozent kleine Verluste und in 5 Prozent die großen Verluste.
- Im Vince-Spiel bleibt die Gewinnchance nach drei Verlusten 60 Prozent. Zu glauben, ein Gewinn sei jetzt fällig, ist die Spielerfehlannahme. Die Chance von vier Verlusten in Folge ist 0,0256.
- Bei 50 Prozent Gewinnquote liegt kein Edge vor, wenn die durchschnittliche Gewinngröße gleich der durchschnittlichen Verlustgröße ist, ein negativer Edge, wenn der durchschnittliche Gewinn 90 Prozent des durchschnittlichen Verlusts beträgt, und ein positiver Edge, wenn er 110 Prozent beträgt.
- Über 100 oder mehr Trades wird ein Edge tendenziell sichtbar, besonders außerhalb von Strategien mit hoher Trefferquote und hohem Blowup wie dem nackten Optionsverkauf. Über etwa 10 oder 20 Trades können zufällige Serien das Bild beherrschen.
- Im IBM-Beispiel der Tabelle 9.1 stehen 16 Gewinntagen 6 Verlusttage gegenüber.
- Ein Scalper von Commodity-Future-Spreads hatte 80 Prozent Gewinntage, also 20 Prozent Verlusttage. Zwei Verlusttage in Folge waren deshalb nicht ungewöhnlich.
- 75 Prozent Treffer, 1 Dollar Gewinn in 75 Prozent der Fälle und 10 Dollar Verlust in 25 Prozent der Fälle, ergeben über 1.000 Trades minus 1.750 Dollar.
- PrivateMACross hatte im Bullenmarkt-Backtest auf BTC/BUSD vom 27. März 2020 bis 28. März 2021 bei 8 Einstiegen eine Trefferquote von 62,5 Prozent.
- Im Bärenmarkt-Backtest vom 11. August 2021 bis 12. August 2022 lag die Trefferquote bei denselben 8 Einstiegen bei 25 Prozent, bei minus 1,49 Prozent Gewinn.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 96–115 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-006-p096-p115|S. 96–115]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 115–134 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-007-p115-p134|S. 115–134]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 305–324 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-017-p305-p324|S. 305–324]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 172–176 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-013-p172-p176|S. 172–176]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-013-p229-p248|S. 229–248]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 134–153 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-008-p134-p153|S. 134–153]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 248–267 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 267–286 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-015-p267-p286|S. 267–286]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 286–305 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-016-p286-p305|S. 286–305]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 381–400 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-021-p381-p400|S. 381–400]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 400–419 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-022-p400-p419|S. 400–419]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 419–438 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-023-p419-p438|S. 419–438]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 438–457 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-024-p438-p457|S. 438–457]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-006-p096-p115|S. 96–115]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-008-p134-p153|S. 134–153]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 281–300 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-019-p281-p300|S. 281–300]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 319–338 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-021-p319-p338|S. 319–338]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 338–357 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-022-p338-p357|S. 338–357]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 1–20 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-001-p001-p020|S. 1–20]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 93–112 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-009-p093-p112|S. 93–112]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 438–457 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-024-p438-p457|S. 438–457]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 276–295 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-016-p276-p295|S. 276–295]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-012-p144-p163|S. 144–163]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 176–195 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-014-p176-p195|S. 176–195]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 210–229 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-012-p210-p229|S. 210–229]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 305–324 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-017-p305-p324|S. 305–324]]

## Verwandte Themen
