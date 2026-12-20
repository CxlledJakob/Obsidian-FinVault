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

# Durchschnittsgewinn


## Kurzdefinition

- Der Durchschnittsgewinn ist die mittlere Rendite der Wetten, die einen Gewinn erzielt haben.
- Der mittlere Gewinn je Wette ist der Erwartungswert der positiven Wettenergebnisse.

## Kernaussagen

- Der Durchschnittsgewinn gehört zu den Performance-Kennzahlen, die Dollarbeträge und Renditen ohne Risikoanpassung ausweisen.
- Der Erwartungswert einer künstlichen Handelsregel ist die Wahrscheinlichkeit eines profitablen Monats mal dem durchschnittlichen Gewinn minus die Wahrscheinlichkeit eines Verlustmonats mal dem durchschnittlichen Verlust.
- Durchschnittsgewinn und Durchschnittsverlust sind bekannt, weil die Regeln auf die absoluten monatlichen prozentualen Änderungen des S&P 500 von August 1928 bis April 2003 angewendet wurden; absolut heißt, das Vorzeichen der tatsächlichen Monatsänderung wurde ignoriert.
- Über fast 900 Monatsbeobachtungen betrug die durchschnittliche absolute Monatsrendite des S&P 500 3,97 Prozent, und dieser Wert geht als durchschnittlicher Gewinn in die Formel der erwarteten Rendite ein.
- Vor dem Handel zum Lebensunterhalt muss aus ausreichender Erfahrung die durchschnittliche Größe des Gewinntrades bekannt sein; sie gehört zu den vier Größen, die den wahrscheinlichen Renditepfad bestimmen.
- Die durchschnittliche Größe der Gewinner zeigt, ob der Einstieg Punkte liefert, an denen die Rendite günstig ist relativ zur Hitze, die der Trade aushält.
- 60 Prozent Gewinntrades helfen nicht, wenn die durchschnittliche Größe der Verlierer doppelt so groß ist wie die der Gewinner.
- Wachsen die Gewinner im Schnitt und schrumpfen die Verlierer, wird gut gehandelt; was dabei richtig läuft, soll festgehalten werden, damit es konsistent bleibt.
- Expandieren oder schrumpfen durchschnittliche Gewinn- und Verlustgröße gleichzeitig, kann das höhere oder niedrigere Marktvolatilität oder größere beziehungsweise kleinere Positionsgrößen sein; entscheidend sind die relativen Verschiebungen.
- David Adler gruppiert alle Gewinner und alle Verlierer und wendet auf beide Gruppen die durchschnittliche Gewinngröße und die durchschnittliche Verlustgröße an, neben der Zahl der Gewinner und Verlierer.
- Dieselbe Trennung je Markt nennt den durchschnittlichen Gewinn und den durchschnittlichen Verlust für jeden Markt.
- Die Stundenanalyse misst unter anderem die Größe der Gewinner und der Verlierer nach der Tageszeit, zu der der Trade stattfand.
- Bei der Trendfolge kann die Zuverlässigkeit weit unter 50 Prozent liegen und trotzdem Gewinn entstehen, weil die durchschnittliche Größe der Gewinntrades so viel größer ist als die Größe der Verlusttrades.
- Ein einzelner Trade kann das ganze Jahr machen. Die Gewinne aus nur einem Trade können erheblich sein.
- Ein Kundensystem im Daytrading beruht darauf, dass die Gewinne deutlich größer sind als die Verluste. Die Zuverlässigkeit liegt unter 50 Prozent, und es bringt trotzdem sehr hohe Renditen.
- In Formel 6-1 ist AW der durchschnittliche Gewinn.
- Im Beispielsystem über zwei Jahre beträgt der durchschnittliche Gewinn 1.353,68 Dollar.
- Der Vergleich der durchschnittlichen Größe der Gewinntrades mit der der Verlusttrades bleibt grob, sobald ein einzelner sehr großer Gewinn neben vielen kleinen Verlusten steht.
- Ryan Worch erhebt am Monatsende in der Post-Analyse aller Trades unter anderem Average Win versus Loss.
- Daneben stehen der Prozentsatz der Gewinner gegen die Verlierer, der prozentuale Equity-Einsatz, der prozentuale Equity-Gewinn oder -Verlust und der prozentuale Gewinn oder Verlust je Trade.
- Er fragt, welche Merkmale die Gewinner hatten, zeichnet das auf und leitet daraus ab, was in der jeweiligen Umgebung belohnt wird, etwa Breakouts, Mean Reversion oder Pullback-Trades.
- Je Underlying wird die Größe der durchschnittlichen Gewinntage festgehalten, zusammen mit dem durchschnittlichen täglichen Gewinn und Verlust, brutto und netto nach Gebühren, Kommissionen und Courtage.
- Erfolgreiche Trades ähneln einander. Erfolgreiche Short-Volatilitäts-Trades können bis zum Verfall im Schnitt 75 Prozent Gewinntage haben.

## Funktionsweise

- Im Algorithmus zur Ausfallwahrscheinlichkeit wird er als Mittel der historischen Ergebnisse größer als null geschätzt.
- Der Erwartungswert einer asymmetrischen Wette ist die Trefferwahrscheinlichkeit mal diesem Gewinn plus die Gegenwahrscheinlichkeit mal der Verlustauszahlung.
- In der Formel der mathematischen Erwartung wird der durchschnittliche Gewinn mit dem Prozentsatz der Gewinne multipliziert; davon wird der durchschnittliche Verlust mal dem Prozentsatz der Verluste abgezogen.
- In den Verhältnisbeispielen addiert ein Gewinntrade 4, wenn das Verhältnis über 4 liegt, und 0,4, wenn das Verhältnis 0,4 ist.
- Die Formel für den Durchschnittsgewinn ist die Summe der Gewinne geteilt durch die Zahl der Gewinntrades.
- Durchschnittsgewinn und Durchschnittsverlust geben einen Hinweis auf die Art der eigenen Trades.

## Voraussetzungen


## Anwendung im Trading

- Henry Carstens' zweites Prognosetool nimmt die durchschnittliche Größe des Gewinntrades, das Verhältnis der Zahl der Gewinn- zu den Verlusttrades und das Größenverhältnis von Gewinnern zu Verlierern und zeigt bei vielen Läufen plausible Renditepfade sowie erwartbare Läufe und Renditen über eine Folge von 100 Trades.
- Schrumpft der durchschnittliche Gewinntrade, etwa in langsamen Märkten, ändern sich diese simulierten Renditepfade.
- Ein Meilenstein in Steenbargers Entwicklung war, Verlusttrades konsistent kleiner als Gewinner zu halten; in der frühen Phase beeinträchtigten wenige große Verlierer die Gesamtperformance.

## Regeln und Kriterien

- Bei der Auswertung einzelner Trades gilt als Zeichen eines gesunden Systems, dass der größte Verlust kleiner ist als der kleinste Gewinn aus den Gewinntrades.

## Risiken und Grenzen

- Ein niedriger Erwartungswert von 15 Cent je riskiertem Dollar oder weniger, gemessen an echten Handelsergebnissen, kann daher kommen, dass Gewinne in Panik zu früh mitgenommen werden.
- Ein Short-Straddle gewinnt an mehr Tagen, als er verliert, seine Verluste sind aber tendenziell größer als seine Gewinne. Viele dieser Kennzahlen hängen zusammen.
- Zu wissen, dass 55 Prozent der Tage Gewinner sind, macht die Verbesserung nicht so einfach, wie diese Quote auf 65 Prozent zu heben.

## Beispiele

- Im Rechenbeispiel beträgt die Gewinnauszahlung 0,005.
- Von acht bis zehn Prognosen einer großen Preisänderung in einem typischen Jahr treten wahrscheinlich nur sechs oder sieben ein. Wer sich in der Hälfte davon rechtzeitig positioniert und die Gewinne laufen lässt, soll ein extrem profitables Jahr haben.
- Der Euromark-Spread von September 1996 gegen September 1997 lief 76 Ticks vom Tief zum Hoch. Die Spreadbewegung war größer als der Abwärtsmove im September 1996 und etwa 75 Prozent des Abwärtsmoves im September 1997.
- Der ausgewiesene Gesamtgewinn der Gewinntrades des Beispielsystems ist 54.147 Dollar, bei 60 Gewinnern von 103 Trades.
- Freds Optionssystem vom 1. Mai bis 31. August hat neun Gewinne mit zusammen 10.129,04 Dollar; der Durchschnitt dieser Gewinne ist 1.125,45 Dollar.
- Ethels Aktientrades über ein Jahr haben zehn Gewinne mit zusammen 19.396 Dollar; der Durchschnitt dieser Gewinne ist 1.939,60 Dollar.
- Ethels einzelner Gewinn von 7.358 Dollar war größer als ihr gesamter Jahresnettogewinn von 7.175 Dollar. Der gesamte Überschuss des Beispielsystems von etwa 10.000 Dollar geht auf den einen Trade mit 14.256 Dollar Gewinn zurück.
- Am P/L Forecaster von Henry Carstens auf Vertical Solutions verglich Steenbarger drei Kurven über 100 Trades, alle mit 50 Prozent Gewinnquote: ohne Edge, wenn die durchschnittliche Gewinngröße gleich der durchschnittlichen Verlustgröße ist; mit negativem Edge, wenn der durchschnittliche Gewinn 90 Prozent des durchschnittlichen Verlusts beträgt; mit positivem Edge, wenn der durchschnittliche Gewinn 110 Prozent des durchschnittlichen Verlusts beträgt.
- Über die 100 Trades wurde der Edge oder sein Fehlen sichtbar. Unterwegs lagen überraschend Auf- und Abwärtsläufe, die rein zufällig waren.
- Viele Läufe des Forecasters zeigen, wie viele Wege bei konstantem Edge zu einem relativ konstanten Endpunkt führen und dabei äußerst verschiedene Pfade haben.
- Im IBM-Beispiel der Tabelle 9.1 beträgt der gesamte Gewinn 7.852 Dollar, der durchschnittliche Tagesgewinn oder -verlust 356,90 Dollar, der größte Tagesgewinn 1.063 Dollar und der durchschnittliche Gewinn 620 Dollar.
- Im Beispiel mit 75 Prozent Trefferquote beträgt der Gewinn je Gewinntrade 1 Dollar, bei 10 Dollar Verlust je Verlusttrade, und über 1.000 Trades entsteht ein Verlust von 1.750 Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 319–338 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-021-p319-p338|S. 319–338]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 438–457 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-024-p438-p457|S. 438–457]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 176–195 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-014-p176-p195|S. 176–195]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]

## Verwandte Themen
