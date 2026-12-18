---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Trendindikatoren"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-17
---

# Kaufman Adaptive Moving Average


## Kurzdefinition

- Kaufmans adaptiver gleitender Durchschnitt ist seine Lösung dafür, den Einstieg zu beschleunigen, wenn die Märkte sich bewegen, und nichts zu tun, wenn sie seitwärts laufen.
- Die Efficiency Ratio ist das Verhältnis der Bewegungsgeschwindigkeit zum Rauschen: die Nettobewegung des Preises zwischen zwei Zeitpunkten geteilt durch die Summe der einzelnen Preisbewegungen, jede als positive Zahl genommen.
- Adaptive gleitende Durchschnitte wurden Mitte der 1990er Jahre populär. Kaufman sowie Chande und Kroll haben Versionen, die ihre Geschwindigkeit nach einer Kombination aus Marktrichtung und Geschwindigkeit ändern.

## Kernaussagen

- Längere Trends sind die verlässlichsten, reagieren aber sehr langsam auf neue Marktbedingungen. Langfristige gleitende Durchschnitte bilden eine große kurzfristige Preisbewegung kaum ab, und wenn sie ein Signal geben, ist die Bewegung gewöhnlich schon vorbei.
- Eine sauberere oder schnellere Preisbewegung kann einen kurzen Zeitrahmen für den Einstieg nutzen. Eine verrauschte oder langsame Bewegung muss einen längeren Zeitrahmen nutzen.
- Handel in Trendrichtung ist nach Kaufman ein sicherer, konservativer Ansatz. Trendfolge muss den Trend vom zufälligen Rauschen trennen, der zufälligen Aktivität zu jedem Zeitpunkt.
- Das Markteffizienz-Filter lässt sich wahrscheinlich an fast jede Art von Einstieg anpassen. Kaufman hat damit ein Mittel, um festzustellen, wann ein Seitwärtsmarkt vorliegt.

## Funktionsweise

- Kaufman aktualisiert das Verhältnis ständig über 10 Tage; eine größere Zahl ist wählbar. Bewegungsgeschwindigkeit ist der Schluss von gestern minus der Schluss vor 10 Tagen. Die Volatilität ist die Summe der Absolutbeträge von Schluss heute minus Schluss gestern über diese 10 Tage. Die Efficiency Ratio ist Geschwindigkeit geteilt durch Volatilität.
- Die Ratio läuft von 1, kein Rauschen in der Bewegung, bis 0, das Rauschen überwiegt die ganze Bewegung.
- Sie lässt sich auf eine Spanne von Geschwindigkeiten verschiedener Einstiegssignale abbilden. Kaufman gibt dafür ein Beispiel mit unterschiedlichen gleitenden Durchschnitten; die Abbildung ist etwas heikel. Man kann auch einfach verlangen, dass die Zahl über einem festen Wert liegt, zum Beispiel 0,6, bevor ein Einstiegssignal genommen wird.
- Der schnellste nutzbare Trend ist durch das vorhandene Rauschen begrenzt. Wird der Markt volatiler, muss ein langsamerer Trend her, damit man nicht hin- und hergeworfen wird. Je schneller der Preis läuft, desto weniger wiegt dasselbe Rauschen.
- Die tägliche Preisschwankung ist ein gutes Maß des Marktrauschens. Bei viel Rauschen muss der Durchschnitt sehr langsam sein, um Sägezahntrades zu vermeiden. Bei glattem Markt können schnelle Durchschnitte genutzt werden, weil ein Sägezahn viel unwahrscheinlicher ist.
- Der adaptive Durchschnitt misst zuerst die Geschwindigkeit der Marktbewegung gegen das Rauschen und stellt dann die Geschwindigkeit des Durchschnitts nach Geschwindigkeit und Rauschfaktor ein. Er braucht mindestens ein Maß der aktuellen Markteffizienz und eine Abbildung dieses Zustands auf verschiedene Durchschnitte.
- Kaufmans Effizienzverhältnis läuft von 0 bis 1. Null heißt keine Marktbewegung außer Rauschen, eins heißt reine Bewegung ohne Rauschen. In einem sehr effizienten Markt ist die Gesamtbewegung gleich der Bewegung zwischen den zwei Zeitpunkten, das Verhältnis ist 1,0.
- Beispiel effizient: Der Kurs steigt in zehn Tagen um 10 Punkte, jeden Tag um 1 Punkt, Verhältnis 10 geteilt durch 10 mal 1 gleich 1,0. Beispiel ineffizient: Der Kurs bewegt sich über zehn Tage nur um 1 Punkt, jeden Tag aber um 10 Punkte auf oder ab, Verhältnis 1 geteilt durch 10 mal 10 gleich 0,01. Ohne Preisbewegung ist das Verhältnis null.
- Die Glättungskonstante ist SC gleich 2 geteilt durch N plus 1. Für den schnellen 2-Tage-Durchschnitt ist sie 2/3 gleich 0,66667, für den langsamen 30-Tage-Durchschnitt 2/31 gleich 0,06452. Die Differenz, die Kaufman einsetzt, ist 0,60215.
- Die skalierte Glättungskonstante ist Effizienzverhältnis mal 0,60215 plus 0,06452. Bei einem Effizienzverhältnis von 1,0 wird sie 0,66667, bei 0 wird sie 0,06452, passend zu 2 und 30 Tagen.
- Kaufman empfiehlt, die endgültige Glättungskonstante vor der Anwendung zu quadrieren, weil der 30-Tage-Wert sonst noch eine Wirkung hat. Das Quadrieren unterdrückt den Handel, wenn das Effizienzverhältnis zu niedrig ist.
- Die Formel lautet: AMA gleich AMA von gestern plus SC zum Quadrat mal der Differenz aus heutigem Kurs und AMA von gestern.

## Voraussetzungen


## Anwendung im Trading

- Ein Markteffizienzverhältnis lässt sich auf andere Einstiege abbilden, etwa einen adaptiven Channel-Breakout, dessen Kanallänge sich anpasst, oder einen adaptiven Volatility Breakout, dessen nötige Ausbruchsgröße von der Markteffizienz abhängt.

## Regeln und Kriterien

- Der AMA entspricht einer exponentiellen Glättung und soll gehandelt werden, sobald er einen Richtungswechsel signalisiert: kaufen, wenn der AMA nach oben dreht, verkaufen, wenn er nach unten dreht.
- Diese Signale erzeugen viele Sägezähne. Kaufman setzt deshalb einen Filter: ein Prozentsatz mal der Standardabweichung der eintägigen AMA-Änderung über die letzten 20 Tage.
- Für Futures und Devisen schlägt er einen kleinen Filter von 10 Prozent vor, für Aktien- und Zinsmärkte einen größeren von 100 Prozent.
- Für ein Kaufsignal wird der Filter zum tiefsten Kurs in einem Abwärtstrend addiert, für ein Verkaufssignal vom höchsten Kurs in einem Aufwärtstrend subtrahiert. Das ist der adaptive Einstieg.

## Risiken und Grenzen


## Beispiele

- Liegt die durchschnittliche Tagesvolatilität bei etwa 3 Punkten, ist eine Bewegung von 4 Punkten wenig bedeutsam und kann leicht ins Rauschen zurücklaufen. Eine Bewegung von 30 Punkten, etwa über einen Monat, ist bei diesem Tagesrauschen handelbar.
- Bewegt sich der Markt an einem einzigen Tag um 20 Punkte, ist ein Hintergrundrauschen von 3 Punkten je Tag wenig bedeutsam.
- Ist der AMA von gestern 40 und der heutige Kurs 47, beträgt die Differenz 7 Punkte. In einem effizienten Markt hebt das den AMA um fast 3,1 Punkte, fast die Hälfte von 7. Bei einem Effizienzverhältnis von etwa 0,3 bewegt sich der AMA nur um etwa 0,4 Punkte. Ein Trade aus einer AMA-Bewegung ist im effizienten Markt viel wahrscheinlicher.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 93–112 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-009-p093-p112|S. 93–112]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]

## Verwandte Themen
