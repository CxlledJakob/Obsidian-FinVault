---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Trendindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Moving Average Convergence Divergence


## Kurzdefinition

- Der MACD misst die Differenz zwischen zwei gleitenden Durchschnitten und wird gewöhnlich im Indikatorfenster als Histogramm aus senkrechten Balken dargestellt.
- Der MACD ist eine Form eines Trendabweichungsindikators.

## Kernaussagen

- Viele Trader stützen Momentumentscheidungen auf den MACD, und viele Systeme und Strategien sind um MACD-Signale und MACD-Muster gebaut.
- Stochastic und MACD liefern ungefähr dieselbe Momentuminformation, weil beide Preisindikatoren ungefähr dasselbe darstellen, eine Änderung der Rate-of-Change des Preistrends.
- Der Autor bevorzugt einen Indikator mit Overbought- und Oversold-Zonen, etwa den DTosc aus Stochastic und RSI oder einen Stochastic, doch der MACD oder ein anderer vertrauter Indikator kann ebenso nützlich sein.
- Der MACD, Moving-Average-Convergence-Divergence-Oszillator, wurde von Gerald Appel in den 1970er Jahren entwickelt.
- Er beobachtet zwei exponentiell gewichtete gleitende Durchschnitte und vergleicht die Linien.
- Die schnellere Linie ist die Differenz der exponentiell gewichteten Durchschnitte von 12 und 26 Tagen, genannt 12/26; die langsamere Linie ist der 9-Tage-Durchschnitt und wird manchmal Signallinie genannt.
- Kreuzt die schnelle Linie 12/26 über die langsame Linie 9, ist das ein bullisches Signal; kreuzt sie darunter, ist es bärisch.
- Auf Bloomberg erzeugt man den MACD mit MACD <GO>.
- Oszillatoren sind für sich nicht so kraftvoll wie ein Preischart oder die Trendanalyse und müssen mit anderen Indikatoren kombiniert werden.
- Die MACD-Linien gehören zu den Trendfolgeindikatoren und sind koinzident oder nachlaufend: sie drehen, nachdem der Trend gedreht hat.
- Das MACD-Histogramm gehört zu den Oszillatoren und ist führend oder koinzident. Es dreht oft vor dem Preis.
- Steigt ein Oszillator wie das MACD-Histogramm auf einen neuen Gipfel, zeigt das einen kraftvollen Trend und legt nahe, dass das letzte Markthoch erneut getestet oder übertroffen wird.
- Oszillatoren fangen Wendepunkte in flachen Märkten, geben aber verfrühte und gefährliche Signale, sobald ein Trend beginnt. Trendfolgeindikatoren wie die MACD-Linien verlieren in flachen Märkten scharf an Signalqualität.
- Der MACD besteht aus drei exponentiellen gleitenden Durchschnitten und erscheint als zwei Linien, deren Kreuzungen Handelssignale geben.
- Das MACD-Histogramm ist MACD-Linie minus Signallinie, gezeichnet als senkrechte Balken. Es zeigt nicht nur, ob Bullen oder Bären kontrollieren, sondern ob sie stärker oder schwächer werden, und ist eines der besten Werkzeuge für Techniker.
- Liegt die schnelle Linie über der langsamen, ist das Histogramm positiv und über der Nulllinie; liegt sie darunter, ist es negativ und unter der Nulllinie. Berühren sich die Linien, ist das Histogramm null.
- Die Neigung des Histogramms ist wichtiger als seine Lage über oder unter der Mittellinie. Gehandelt wird in Richtung der Neigung, weil sie zeigt, ob Bullen oder Bären dominieren.
- Die besten Kaufsignale entstehen unter der Mittellinie, wenn die Neigung nach oben dreht und die Bären erschöpft sind; die besten Verkaufssignale entstehen über der Mittellinie, wenn die Neigung nach unten dreht und die Bullen erschöpft sind.
- Handeln in Richtung einer Kreuzung von MACD- und Signallinie heißt, mit dem Strom zu gehen; dieses System erzeugt weniger Trades und Whipsaws als mechanische Systeme auf einem einzelnen gleitenden Durchschnitt.
- Ein neues Hoch des täglichen MACD-Histogramms über drei Monate zeigt sehr starke Bullen und wahrscheinlich weiter steigende Preise; ein neues Dreimonatstief zeigt sehr starke Bären und wahrscheinlich tiefere Preise.
- Ein neues Histogrammhoch in einer Rally bedeutet einen gesunden Aufwärtstrend, und die nächste Rally testet das alte Hoch wahrscheinlich erneut oder übertrifft es. Ein neues Tief im Abwärtstrend bedeutet, dass die Preise ihr letztes Tief wahrscheinlich erneut testen oder unterschreiten.
- Divergenzen zwischen Histogramm und Preis sind selten, gehören aber zu den stärksten Signalen und markieren oft große Wendepunkte; sie fehlen an manchen wichtigen Hochs und Tiefs, doch eine sichtbare Divergenz macht eine große Umkehr wahrscheinlich.

## Funktionsweise

- Ein kürzerer Balken als der vorherige bedeutet eine engere Spanne zwischen den zwei gleitenden Durchschnitten und einen Verlust an Momentum.
- Entsteht ein Balken auf der anderen Seite der Mittellinie, auch Signallinie genannt, hat der schnellere gleitende Durchschnitt den langsameren nach oben oder unten gekreuzt.
- Eine bärische Momentumumkehr liegt vor, wenn ein Balken oberhalb der Mittellinie kürzer ist als der vorherige Balken.
- Eine bullische Momentumumkehr liegt vor, wenn ein Balken unterhalb der Mittellinie kürzer ist als der vorherige Balken.
- Jede dieser Lagen ist eine engere Spanne zwischen kürzerfristigem und längerfristigem Durchschnitt, also eine Abnahme des Momentums, und damit eine Änderung der Preis-Rate-of-Change.
- Gewöhnlich fällt diese Momentumänderung mit einer Änderung des Preistrends zusammen, manchmal nicht.
- Der MACD hat keine Overbought- und Oversold-Zonen; für Dual-Time-Frame-Momentum-Strategien genügt die Änderung der Balkenhöhe.
- Ein Trendabweichungsindikator wird berechnet, indem zwei einfache gleitende Durchschnitte verglichen werden, indem zwei exponentielle gleitende Durchschnitte verglichen werden, oder indem der Schlusskurs als Abweichung von einem gewichteten gleitenden Durchschnitt ausgedrückt wird.
- Jeder Preis ist der Wertkonsens der Menge im Moment des Geschäfts. Ein gleitender Durchschnitt ist der durchschnittliche Konsens einer Periode. Die schnelle MACD-Linie spiegelt den kürzeren Konsens, die langsame Signallinie den längeren.
- Nimmt der Abstand zwischen MACD- und Signallinie zu, wird das Histogramm höher oder tiefer, je nach Richtung; nähern sich die Linien, wird es kürzer.
- Die Neigung ergibt sich aus zwei benachbarten Balken: ist der letzte höher, zeigt die Neigung aufwärts; ist der letzte tiefer, zeigt sie abwärts.
- Läuft die Neigung mit den Preisen, ist der Trend sicher; läuft sie dagegen, ist die Gesundheit des Trends fraglich.
- Martin Pring entwickelte das Jahreszeitenmodell für Preise. Elder wendet es auf technische Indikatoren an und findet, dass es dort noch besser arbeitet, am Beispiel des MACD-Histogramms.
- Die Neigung des MACD-Histogramms ist das Verhältnis zweier benachbarter Balken.
- Steigt das MACD-Histogramm unter seiner Mittellinie, ist Frühling. Steigt es darüber, ist Sommer. Fällt es über der Mittellinie, ist Herbst. Fällt es unter der Mittellinie, ist Winter.
- Das Modell gilt für die meisten Indikatoren und Zeitrahmen, auch intraday, und für eine Vielzahl von Handelsvehikeln.
- Die erste Fassung des Triple Screen nutzte die Neigung des wöchentlichen MACD-Histogramms als trendfolgenden Wochenindikator. Sie war sehr empfindlich und gab viele Kauf- und Verkaufssignale.
- Elder wechselte später auf die Neigung eines wöchentlichen EMA und danach auf das Impulse-System, das beide verbindet: weniger sprunghaft als das MACD-Histogramm und schneller als die EMA-Neigung.
- Die Neigung des MACD-Histogramms ist das Verhältnis seiner zwei letzten Balken. Sie gibt ein Kaufsignal, wenn sie nach oben dreht, und ein Verkaufssignal, wenn sie nach unten dreht.
- Die Kraft eines Trends bildet die Steigung des MACD-Histogramms ab. Für diese Kraft zählt nur die Beziehung der letzten zwei Balken, nicht die Lage über oder unter null.
- Ein höherer oder weniger tiefer letzter Balken, entsprechend m bis M oder y bis v, bedeutet steigende Steigung und Kraft nach oben. Ein tieferer letzter Balken, entsprechend v bis y oder M bis m, bedeutet fallende Steigung und Kraft nach unten.
- Steigender EMA plus steigendes MACD-Histogramm, besonders unter null, färbt den Balken grün. Fallender EMA plus fallendes Histogramm, besonders über null, färbt ihn rot.
- Viele Divergenz-Scans sind unzuverlässig: zu viele Fehlalarme, und viele gute Divergenzen fehlen. Eine Divergenz ist ein analoges Muster, für das Auge klar und für digitale Verarbeitung schwer. John Bruns baute deshalb einen halbautomatischen MACD-Divergenz-Scanner.
- Der Scanner sucht nicht die fertige Divergenz, sondern Muster, die ihr vorausgehen. Haben die Teile A und B Gestalt und beginnt Teil C als zweites Top oder zweites Tief, setzt er rote Punkte über oder grüne Punkte unter die Bar.
- Ein ganzes Histogramm-Tief, das die Nulllinie nie nach oben kreuzt, zählt als ein Boden. Der Anstieg über die Mittellinie bricht dem Bären das Rückgrat. Vollständig ist die bullische Divergenz, wenn das Histogramm auf der ersten blauen Bar nach roten Bars nach oben tickt.
- Der Scan über Wochen- und Tagescharts aller 500 S&P-Werte dauert etwa eine Minute. Danach werden die Listen geprüft, bullische und bärische Listen in der Größe verglichen, und die Kandidaten auf fünf oder sechs gekürzt.
- Mehrere Wochen lang standen vier bis fünf bullischen Kandidaten 70 bis 80 bärische gegenüber. Das Ungleichgewicht war das Signal, Shorts für den kommenden Abschwung zu suchen.
- Der Scanner ist kein automatischer Trade-Finder, sondern ein Wachhund. Nach dem Punkt muss der Händler das Niveau bestimmen, an dem die Divergenz vollständig wäre, und Einstieg, Ziel und Stop aufschreiben.
- Bei SLB wurde das gesamte eingekreiste Histogramm unter null als ein Boden gelesen. In C fiel der Kurs auf ein neues Tief, das Histogramm nur auf ein viel flacheres. Der Aufwärtstick des Histogramms vollendete die bullische Divergenz.

## Voraussetzungen


## Anwendung im Trading

- Für den MACD sind die Regeln selbst abzuleiten: Zuerst wird festgelegt, welche Indikatoraktivität eine Momentumänderung ist, etwa ein höherer oder tieferer Histogrammbalken, und dann werden Regeln für die vier Lagen des Momentums der höheren Zeitebene gebildet.
- Nach dem Text wird der MACD am besten über Trendlinienverletzungen und über Kreuze der Overbought- und Oversold-Marken gedeutet.
- Der MACD auf dem Monatschart ist ein brauchbarer Ersatz für den KST und unterliegt dabei vielen Whipsaws.
- Die Chartbeispiele nutzen das MACD-Histogramm 12-26-9 zusammen mit dem Impulse-System. Ein Ticken des Histogramms gegen den Ausbruch vollendet die Divergenz.
- Bei VRSN konnte das Histogramm beim Schluss über dem Widerstand nicht über null steigen. Am nächsten Tag tickte es nach unten, die bärische Divergenz war komplett, und der Short wurde sofort eröffnet.
- Im Daytrade wird beim ersten Zeichen einer Divergenz gegen den Trade ausgestiegen. Bei EGO blieb die Verkaufsorder am Tageshoch bei 9,75 Dollar ungefüllt und wurde auf 9,70 Dollar nachgezogen.
- Bei KO begleitet eine bullische Divergenz den falschen Abwärtsbruch, bei ISRG eine bärische den falschen Aufwärtsbruch. In beiden Fällen wechselt das Impulse-System auf Blau und gibt den Trade frei.

## Regeln und Kriterien

- Weil der MACD keine Overbought- und Oversold-Zonen hat, wird auf eine Momentumumkehr gewartet, bevor ein Setup der höheren Zeitebene gilt.
- Ein kürzerer Bar von unterhalb der Signallinie ist die bullische MACD-Umkehr der höheren Zeitebene.
- Ein längerer Bar von oberhalb der Signallinie ist die bullische MACD-Umkehr der kleineren Zeitebene.
- Der Trailing-One-Bar-High der kleineren Zeitebene wird nur ausgeführt, solange das Momentum der höheren Zeitebene in der gesetzten Richtung bleibt.
- Kreuzt die schnelle MACD-Linie über die Signallinie, wird long gegangen und der Schutzstop unter das letzte kleinere Tief gelegt; kreuzt sie darunter, wird short gegangen und der Schutzstop über das letzte kleinere Hoch gelegt.
- Gekauft wird, wenn das Histogramm aufhört zu fallen und nach oben tickt, mit Schutzstop unter dem letzten kleineren Tief; geshortet wird, wenn es aufhört zu steigen und nach unten tickt, mit Schutzstop über dem letzten kleineren Hoch.
- Auf Tagescharts tickt das Histogramm so oft, dass nicht jede Drehung gehandelt wird. Neigungswechsel sind auf Wochencharts viel bedeutsamer und gehören deshalb zum Triple Screen in Kapitel 39. EMA und Histogramm zusammen bilden das Impulse-System in Kapitel 40.
- Das Histogramm gibt zwei Signalarten: eine häufige an jedem Preisbalken und eine seltene, extrem starke, die auf dem Tageschart einer Aktie nur wenige Male im Jahr vorkommt, auf Wochencharts noch seltener und auf Intraday-Charts häufiger.
- Das Histogramm arbeitet auf Wochen-, Tages- und Intraday-Charts. Signale längerer Zeitebenen führen zu größeren Preisbewegungen; das gilt für alle technischen Indikatoren.
- Wöchentliche Studien werden jeden Tag gemacht, nicht erst am Freitag, weil ein Trend mitten in der Woche drehen kann und der Markt nicht auf den Kalender schaut. Der jüngste Wochenbar bildet die laufende Woche ab, montags identisch mit dem Tagesbar, und wird montags stark abgewertet, ab Donnerstag deutlich mehr vertraut.
- Frühling ist die beste Jahreszeit, um long zu gehen. Herbst ist die beste Jahreszeit, um short zu gehen.
- Im Frühling dreht der Indikator unter der Mittellinie nach oben. Das ist die beste Zeit, Longs aufzubauen, mit dem höchsten Gewinnpotenzial und relativ kleinem Risiko, weil der Schutzstop knapp unter dem Markt liegen kann.
- Im Sommer steigt der Indikator über die Mittellinie. Stärke ist zu nutzen, um Gewinne auf Longs mitzunehmen. Das Gewinnpotenzial ist niedriger als im Frühling, das Risiko höher.
- Im Herbst liegt der Indikator über der Mittellinie, fällt aber. Das ist die beste Jahreszeit, Shorts aufzubauen.
- Im Winter fällt der Indikator unter die Mittellinie. Schwäche ist zu nutzen, um Gewinne auf Shorts mitzunehmen.
- Mit kurzen Schwankungen über und unter der Mittellinie ist zu rechnen. Der Frühling kann von Frost unterbrochen werden, der Winter von einer warmen Phase.
- Ein Markt kann im Herbst stark rallyen, und er kann früh in einer bullischen Bewegung fallen. Mehrere Indikatoren und Techniken sind nötig, um Whipsaws zu vermeiden.
- Die besten Kaufsignale entstehen, wenn das MACD-Histogramm unter seiner Mittellinie nach oben dreht. Die besten Verkaufssignale entstehen, wenn die Neigung über der Mittellinie nach unten dreht. Das sind die Indikator-Jahreszeiten.
- Dreht die Neigung nach oben, darf man nur von der Long-Seite handeln oder abseits stehen. Dreht sie nach unten, darf man nur von der Short-Seite handeln oder abseits stehen.
- Besser im Frühling kaufen als im Sommer. Im Gold-Wochenchart waren die Kaufsignale A und E von besserer Qualität als C, weil C über der Mittellinie lag.
- Steigt das wöchentliche MACD-Histogramm und fällt der tägliche Stochastic unter 30, ist das eine überverkaufte Kaufgelegenheit. Fällt das wöchentliche MACD-Histogramm und steigt der tägliche Stochastic über 70, ist das eine überkaufte Short-Gelegenheit.
- Verkaufssignal: Die Preise erreichen die obere Kanallinie, während das MACD-Histogramm eine bärische Divergenz zeichnet.
- Kaufsignal: Die Preise erreichen die untere Kanallinie, während ein Indikator eine bullische Divergenz zeichnet.
- Gewöhnlich dreht das tägliche MACD-Histogramm vor dem wöchentlichen. Tickt es im Aufwärtstrend nach unten, schwächt das Aufwärtsmomentum, und Gewinne werden genommen, ohne auf ein Verkaufssignal zu warten.
- Die Impulsfarbe folgt den Steigungen von EMA und MACD-Histogramm. Conditional Formatting färbt Kursbalken danach. Ohne diese Funktion werden die beiden Steigungen beobachtet, und ihre Kombination nennt die Farbe des letzten Balkens.

## Risiken und Grenzen

- Signallinien-Kreuze gelten vielen als brauchbare Signale, besonders wenn die Parameter einen geglätteten Indikator ergeben. Mit den Standardwerten auf Tagescharts lösen sie zahlreiche Whipsaws aus.
- Ein Mega-Reverse-Divergence gibt es als Konzept nicht.
- Eine Handelsentscheidung steht nie auf einem einzelnen Indikator. Mehrere verstandene Indikatoren werden zu einem System verbunden.
- Zehn, zwanzig oder fünfzig Indikatoren vertiefen die Analyse nicht, weil die meisten aus denselben fünf Daten entstehen: Eröffnung, Hoch, Tief, Schluss und Volumen. Der Preis ist primär.
- Wer an den MACD-Linien lange genug dreht, kann ihnen jedes gewünschte Signal entlocken; sie werden nicht zu oft optimiert, auch wenn andere Durchschnitte als 12, 26 und 9 genutzt werden.

## Beispiele

- Am selben S&P-Tagesabschnitt wie beim Stochastic lag jede MACD-Momentumumkehr innerhalb eines Bars zur Stochastic-Umkehr.
- In einem starken Aufwärtstrend mit nur wenige Tage dauernden kleinen Korrekturen machte der MACD bullische und bärische Momentumumkehren innerhalb von ein oder zwei Bars zu jedem kleinen Preishoch und -tief.
- In diesem Aufwärtstrend der größeren Zeitebene wäre der MACD sehr wirksam gewesen, um Einstiegssignale zu identifizieren.
- Beim Wochen-EUR/USD machte der MACD am letzten Bar einen kürzeren Bar von unterhalb der Signallinie, die bullische Umkehr der höheren Zeitebene, in der Woche zum 20. Oktober.
- Drei Tagesbars nach dem 20. Oktober machte der Tages-MACD eine bullische Umkehr, einen längeren Bar von oberhalb der Signallinie. Am Folgetag wurde der Long einen Tick über dem Hoch des Vortags ausgeführt, solange das Wochenmomentum bullisch blieb.
- Am Union-Pacific-Chart zeigte das MACD-Histogramm einen sehr kraftvollen Trend, als es auf den höchsten Gipfel mehrerer Monate stieg.
- Das Jahreszeitenbeispiel ist der Tageschart von Vertex Pharmaceuticals, VRTX, mit dem MACD-Histogramm 12-26-9.
- Die gezeigten Swing-Charts nutzen MACD-Linien und das MACD-Histogramm 12-26-9, so bei HES, TRQ und dem Monatschart von Ford.
- Bei Ford 2011 schwächte sich das monatliche MACD ab, als der Kurs über seinen damaligen engeren Monatskanal ausschlug und einen Kangaroo Tail zeichnete. Dort wurden Gewinne mitgenommen.
- Im TRQ-Trade war das wöchentliche MACD sehr flach, aber positiv, und das tägliche MACD stand kurz davor, eine positive Divergenz zu bestätigen, ebenso der RSI.
- HES wurde geshortet, als es ein kurzfristiges Doppel-Top mit bärischen Divergenzen in allen Indikatoren zeichnete, und gedeckt, als die Indikatoren überverkauft wurden.
- Abbildung 39.1 ist Gold weekly mit 26- und 13-EMAs und dem MACD-Histogramm 12-26-9.
- Am rechten Rand dieses Charts war der Aufwärtstrend sehr stark, weil Signal E aus einer bullischen Divergenz kam: ein Doppelboden der Preise bei A und E mit einem viel flacheren zweiten Boden des Indikators.
- Abbildung 39.4 zeigt AMZN auf 30 Minuten mit einem 13-Bar-EMA und dem MACD-Histogramm 12-26-9.
- Abbildung 40.2 zeigt SSYS auf Wochenbasis mit 13- und 26-Wochen-EMAs und dem MACD-Histogramm 12-26-9 zusammen mit dem Impulse-System.
- Die Abbildungen 41.2 und 41.3 nutzen das MACD-Histogramm 12-26-9 zusammen mit Kanälen und dem Impulse-System.
- Bei SIX, Fläche A, legt ein neues Rekordtief des MACD-Histogramms an der unteren Kanallinie einen erneuten Test oder ein Unterschreiten dieses Tiefs nahe. Fläche D kauft die bullische Divergenz des Histogramms zwischen A und D mit Bruch bei C.
- Fläche E: neues Rekordhoch des Histogramms an der oberen Linie, erneuter Test oder Überschreiten wahrscheinlich. Fläche F: Bruch des Histogramms unter null nach dem Rücklauf zum Wert, Setup für eine mögliche bärische Divergenz. Fläche G: bärische Divergenz zwischen E und G mit Bruch bei F, Verkauf und Short.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 42–61 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-004-p042-p061|S. 42–61]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 77–96 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-005-p077-p096|S. 77–96]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 96–115 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-007-p115-p134|S. 115–134]]
- The New Trading For a Living.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-010-p172-p191|S. 172–191]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- The New Trading For a Living.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-018-p324-p343|S. 324–343]]

## Verwandte Themen
