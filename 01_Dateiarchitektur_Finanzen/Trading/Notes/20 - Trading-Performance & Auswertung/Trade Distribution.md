---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Trade-Auswertung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Trade Distribution


## Kurzdefinition

- Die Trade-Verteilung ist die Größe, die Häufigkeit und die Reihenfolge der einzelnen R-Multiples. Sie bestimmt die Gesamterwartung der Methode vollständig.
- Die Trade Distribution beschreibt, auf welche Weise Gewinn- und Verlusttrades über die Zeit zustande kommen. Sie zeigt die Gewinnserien und die Verlustserien.

## Kernaussagen

- Die Gewinnquote ist umgekehrt proportional zur Länge der Serien von Verlusttrades. Die Positionsgröße muss substanzielle Verlustserien aushalten und zugleich die großen Gewinntrades ausnutzen.
- Die maximale Zahl aufeinanderfolgender Verluste über 1.000 Versuche lässt sich aus der Gewinnquote schätzen, der wahre Wert bleibt unbekannt. Auch eine faire Münze kann lange Serien gleicher Ausgänge liefern.
- Viele Trader scheitern an einem soliden System, weil sie auf die Verteilung nicht vorbereitet waren, überhebelt oder unterkapitalisiert waren. Für eine bessere Entscheidung über Positionsgröße und Hebel wertet man mindestens zehnmal so viele Trades aus wie eine Stichprobe von 60.
- Beim Gruppieren werden die Trades in Gewinn- und Verlustspannen gelegt, hier 500 Dollar, weil das den Mindestverlust am besten beschrieb. Die Matrix zeigt, welche Auszahlungen den Erwartungswert tragen.
- Zehn tägliche Hedge-Pfade derselben Option, Vega 1.000 Dollar, implizit gleich realisiert 30 Prozent, liefern die Gewinne minus 516, 154, minus 108, minus 537, 331, minus 1.741, minus 230, 138, 423 und 1.984 Dollar. Der Mittelwert ist minus 10,2 Dollar bei großer Spannweite.
- Die Verteilung sieht grob normal aus. Bei täglichem Hedge sind Kurtosis 4,05 und Schiefe 0,25, bei wöchentlichem Hedge Kurtosis 3,66 und Schiefe 0,16, Tabelle 7.1 und Abbildungen 7.4 und 7.5.
- Die Streuung hängt vom Schlusskurs ab und ist am größten, wenn nahe am Strike verfallen wird. Dieselbe realisierte Volatilität auf zwei Pfaden kann zwei verschiedene Gewinne erzeugen.
- Häufigeres Hedgen verengt die Verteilung ungefähr mit der Wurzel der Hedgezahl. Der Hedge zur realisierten Volatilität macht das Endergebnis sicherer und den Pfad verrauscht, der Hedge zur impliziten Volatilität glättet den Pfad und streut das Endergebnis stärker.
- Aus dem Geld liegende Positionen haben weit mehr Varianz als am Geld liegende.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele

- Abbildung 6-2, 60 Trades des Murmelspiels aus Tabelle 6-1, zeigt eine lange Verlustserie zwischen den Trades 46 und 55.
- Bei 1,0 Prozent Einsatz über diese 60 Versuche gab es drei wesentliche Verlustserien von 5, 6 und 10 Trades, eine Rendite von 40,1 Prozent und einen Peak-to-Trough-Drawdown von 12,3 Prozent.
- Gegen den Erwartungswert gesetzt, bei konstant 1,0 Prozent, ist man in 64 Prozent der Fälle richtig, erlebt eine Gewinnserie von 10 Trades und verliert 37 Prozent des Startkapitals.
- Im 60-Prozent-Spiel kann man über 1.000 Versuche leicht 10 Verluste in Folge haben. Drei Verluste in Folge haben bei drei aufeinanderfolgenden Ereignissen etwa eine Chance von eins zu fünf.
- Im zweiten Murmelspiel ist die Gewinnchance 36 Prozent, die Auszahlungen reichen von 1:1 bis 20:1 auf der Gewinnseite und von 1:1 bis 3:1 auf der Verlustseite, der Erwartungswert ist 78 Cent je Dollar.
- Im Beispielsystem über 103 Trades geht der gesamte Gewinn von etwa 10.000 Dollar auf einen Trade mit 14.256 Dollar zurück. Das Entfernen des Verlusts von 3.221 Dollar würde den Gewinn um 40 Prozent erhöhen. Ohne Scratch-Trades wurde an 36 von 90 Trades Geld verdient.
- Freds Verteilung enthält einen 25:1-Verlust, der den einen 25:1-Gewinn aufhebt. Bei Ethel war ein Gewinn von 7.358 Dollar größer als der Jahresnettogewinn von 7.175 Dollar; das ist bei guten langfristigen Systemen recht oft so.
- Die positive Seite der Beispielmatrix ist (0,167 mal 1) plus (0,111 mal 2) plus (0,067 mal 3) plus (0,033 mal 5) plus (0,011 mal 9) plus (0,011 mal 25) gleich 1,127, die negative (0,367 mal 1) plus (0,189 mal 2) plus (0,033 mal 3) plus (0,011 mal 6) gleich 0,91.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 131–143 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-011-p131-p143|S. 131–143]]

## Verwandte Themen
