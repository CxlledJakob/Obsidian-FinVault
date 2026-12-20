---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Portfolioführung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Volatility Stop


## Kurzdefinition

- Ein Volatility Stop im ATR-Kanal liegt mindestens eine Average True Range vom Einstieg entfernt.

## Kernaussagen

- Volatilitätsstops beruhen darauf, dass die Volatilität zum Teil Rauschen ist. Ein Stop beim Mehrfachen der Average True Range, im Beispiel das Dreifache, liegt wahrscheinlich jenseits des unmittelbaren Rauschens und gehört nach der Erfahrung des Autors zu den besten Stops.
- Ein 10-Tage-Durchschnitt der Average True Range mal einer Konstanten zwischen 2,7 und 3,4, vorgeschlagen von Wilder, liegt außerhalb des Tagesrauschens und ist wahrscheinlich ein guter Stop für die meisten langfristigen Trendfolger.
- Der Volatilitäts-Trailing-Stop liegt nach Wilder zwischen dem 2,7- und dem 3,4-Fachen der Average True Range der letzten 10 Tage. Das Random-Entry-System nutzte 3,0. Bei Wochenvolatilität genügt wahrscheinlich das 0,7- bis 2-Fache.
- Ein fester Dollarstop ist je Markt an die Volatilität anzupassen. Dieselben 1.500 Dollar hinter dem Schluss sind in S&P, Mais, einer teuren und einer billigen Aktie Unsinn. Deshalb kann man gleich einen volatilitätsbasierten Stop verwenden.
- Das Prozent-Volatilitätsmodell ist für Trader mit engen Stops gedacht und kann solche Trades angleichen, ohne große Positionen aufzubauen.
- Die Tagesvolatilität ist dabei nicht das tatsächliche Risiko.
- Der Dev-Stop von Cynthia Kase hängt von der Standardabweichung der Preisbewegung ab.
- Die Korrelation zwischen SPY-Volumen und der Average True Range für SPY betrug 0,82; steigt das Volumen, sorgt die höhere Volatilität dafür, dass Stops vom zufälligen Rauschen getroffen werden.

## Funktionsweise

- Die Average True Range der letzten 10 Tage kann als Betrag des Marktrauschens gelten.
- Bewegt sich der Preis um diese Spanne oder um ein Vielfaches davon gegen die Position, ist das ein Grund auszusteigen.
- In dem Beispiel gehört dieser Stop zu einem Volatility-Breakout-Einstieg, der eine Theorie perfekter Ordnung im erwarteten Zeitfenster bestätigt.

## Voraussetzungen


## Anwendung im Trading

- Das Dow-30-System beendet die Position mit einem Trailing Stop von dreifacher Volatilität, entweder als Stop oder als Gewinnmitnahme.
- Manche Trader setzen den Trailing Stop mit fortgeschritteneren Volatilitätswerkzeugen wie dem ATR oder mit gleitenden Durchschnitten.
- Einen idealen Abstand automatisch festzulegen ist nicht leicht, weil Märkte und Aktienbewegungen sich ständig ändern und es keinen idealen Abstand gibt; der ATR ist in dieser Anwendung besonders nützlich.
- Der automatische Trailing Stop hält einen anfangs festgelegten Abstand in Geldeinheiten oder als Prozentsatz zum aktuellen Preis und bewegt sich nur in die eigene Richtung.
- Eine Weise, anpassungsfähig zu bleiben, ist, die jüngste mediane Marktvolatilität zu verfolgen und die Chancen zu berechnen, bestimmte Aufwärts- und Abwärtsziele zu treffen, falls diese mediane Volatilität für den laufenden Tag hält.
- Ist die Session belebter als in der jüngeren Vergangenheit, sollten die Stops weiter sein, und das geht in die Positionsgröße ein.
- Läuft der Handel langsamer als jüngst, werden die Stops zu den konservativeren Zielen passend gesetzt.
- Die volatilitätsbasierte Setzung der Stops macht Flexibilität zur Routine.
- Wer Ziele und Stops an aktualisierte Volatilitätsschätzungen anpasst, ist zugleich diszipliniert und flexibel.

## Regeln und Kriterien

- Alles, was näher als eine ATR am Einstieg liegt, steht im normalen Marktrauschen und wird leicht von einer zufälligen kurzfristigen Bewegung getroffen.
- Liegt der Stop weiter als eine ATR weg, wird er eher nur von einer echten Umkehr getroffen.
- Die Linien bei einer, zwei und drei ATRs um den EMA dienen dem Setzen der Stops ebenso wie Einstiegen und Gewinnzielen.
- Normale Rückläufe enden nahe minus einer ATR; ein Stop innerhalb dieser Zone sitzt im gewöhnlichen Rauschen.
- Ein Ausstieg bei einem ungewöhnlich großen Move gegen die Position, im Beispiel dem Zweifachen der durchschnittlichen Tagesvolatilität an einem Tag, ist einer der besten Ausstiege und zugleich ein bekannter Einstieg, der Volatility Breakout. Als einziger Ausstieg taugt er nicht, weil er mit dem Schluss nachzieht.
- Das skizzierte Trendfolgesystem nutzt das Dreifache der Volatilität als Worst-Case-Stop und als täglich vom Schluss nachgezogenen Stop, dazu den Ausstieg, wenn der Markt an einem Tag um das Zweifache der Tagesvolatilität vom Schluss des Vortags gegen die Position läuft. Nach 4 R wird der Trailing Stop auf das 1,6-Fache der Average True Range verengt.
- Für Kaufmans adaptiven Durchschnitt, Gallachers Fundamentalhandel und Ken Roberts’ 1-2-3-Methode empfiehlt der Text unter anderem einen Volatilitätsstop, einen MAE-Stop oder einen Dev-Stop statt des einfachen ursprünglichen Stops.
- Ein Stop bei 2 ATRs ist der Ausstieg mit Verlust, wenn der Kurs um das Zweifache der Average True Range unter den Einstieg fällt.
- ATR Trailing Stops von HPotter färben die Stop-Orte nach ATR-Vielfachen auf dem Hauptchart ein, zusätzlich zur roten Standard-ATR im unteren Fenster.

## Risiken und Grenzen

- Der Autor lässt prüfen, wie oft eine Linie bei 2,5 ATRs unter dem Kurs berührt würde und ob die ATR den Trade so vor normalen Schwankungen schützt.

## Beispiele

- IBM: 200 Aktien bei 145 Dollar, durchschnittliche Tagesvolatilität 1,50 Dollar. Das Zweifache ist 3 Dollar, der Ausstieg am nächsten Tag liegt bei 142 Dollar, wenn der Markt dorthin läuft. Fällt der Schluss nur um je 1 Punkt, wandert dieser Volatilitätsausstieg mit und könnte theoretisch bis null nachziehen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 362–381 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-020-p362-p381|S. 362–381]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 59–78 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-004-p059-p078|S. 59–78]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 115–134 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-007-p115-p134|S. 115–134]]

## Verwandte Themen
