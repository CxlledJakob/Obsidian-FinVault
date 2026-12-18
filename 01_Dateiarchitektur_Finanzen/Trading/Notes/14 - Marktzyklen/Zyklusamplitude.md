---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/14 - Marktzyklen/14 - Marktzyklen|14 - Marktzyklen]]"
weitere_hauptthemen: []
unterthema: "Zyklische Analyse"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Zyklusamplitude


## Kurzdefinition


## Kernaussagen

- Ein Bandpassfilter nach den Gleichungen 5-1 und 5-2 zeigt die Amplitude der zyklischen Swings in den Eingangsdaten genau an.
- Die Amplitude dieser Swings variiert zwischen Aktien, weil die Preise von Pennystocks bis über 100 Dollar je Aktie reichen; ein Pennystock kann wegen der viel kleineren Basis keinen so großen Swing haben wie ein Blue Chip.
- Die Amplitude des Marktdatenspektrums ist nicht flach (Spectral Dilation), und Trader müssen das beim Einsatz von Filtern berücksichtigen.
- Jährliche Zyklusschwankungen sind größer als monatliche, monatliche größer als tägliche und tägliche größer als stündliche (Spectral Dilation). Die Schwankungsgröße ist ungefähr linear proportional zur Zyklusperiode.
- Es ist unrealistisch zu erwarten, dass ein relativ kurzer 12-Balken-Marktzyklus über eine Stichprobe von 64 Balken in Amplitude und Frequenz konstant bleibt.
- Abbildung 9.2 ist eine Sinuswelle mit Amplitude und Periode und dient als Archetyp des Spread-Signals.
- Fehlende Energie im Signal wird zu einer kleineren Amplitude, der Spanne von Gipfel zu Tal.
- Ein kürzerer Lookback projiziert eine größere Amplitude und eine längere Phase.
- Abbildung 9.3 zeigt Spreads um eine zugrunde liegende Sinuswelle bei großem Rauschen, Abbildung 9.4 dieselben Spreads bei niedriger Volatilität.
- Der mögliche Gewinn aus dem Rauschen ist in Abbildung 9.4 viel kleiner.
- Abbildung 9.5 zeigt die Sinuswelle mit vorübergehender Störung: der Spread wird weit aus dem normalen Bereich gestoßen und kehrt danach in das normale Variationsmuster zurück.
- Die Abbildung kennzeichnet zwischen t1 und t2 einen Verlustabschnitt und einen Rebound.
- Das Variationsprinzip besagt, dass Aktien ähnliche Zyklen durchlaufen, die Preisausmaße und Dauern dieser nominalen Zyklen aber wegen fundamentaler und psychologischer Gründe verschieden sind.
- Ein Magnitude Failure entsteht in einem Bullenmarkt, wenn ein zyklisches Hoch unter seinem Vorgänger liegt.
- Im Bärenmarkt ist ein jedes folgende zyklische Hoch unter dem Vorgänger normal und kein Magnitude Failure.
- Das Proportionalitätsprinzip ist die Idee einer Reaktion, die der vorangegangenen Aktion entspricht.
- Werden mehrere Zyklen zu einem verbunden, heißt das Prinzip Summation.

## Funktionsweise

- Die automatische Verstärkungsregelung (AGC) soll ein einheitliches Indikatorbild unabhängig von der Spanne der Preisswings liefern. Sie teilt den aktuellen Wert durch den Betrag des jüngsten maximalen Swings, sodass die normierte Wellenform ein Maximum von 1 und ein Minimum von −1 hat.
- Ehlers nutzt eine Fast-Attack-Slow-Decay-AGC: Der Normierungsfaktor darf vor dem Vergleich mit dem nächsten Wert etwas abklingen, damit nicht auf den größten Swing der gesamten Historie normiert wird.
- Ist der nächste Wert größer als der Normierungsfaktor, wird der Normierungsfaktor sofort auf diesen Wert gesetzt; ist er kleiner, klingt der Faktor um einen weiteren kleinen Betrag ab und wird mit dem dritten Wert verglichen, und so fort.
- Ohne Zurücksetzen klingt der Normierungsfaktor exponentiell ab: Bei Abklingfaktor K für den ersten Wert ist er K² für den nächsten und K³ für den dritten Wert.
- Für theoretische Sinussignale ist die effektive Verstärkung der AGC der Abklingfaktor hoch die halbe Periode: Gain = K^(Period/2).
- Im Code wird der Normierungsfaktor als Peak = 0,991 * Peak[1] fortgeschrieben, bei AbsValue(BP) > Peak auf AbsValue(BP) gesetzt, und bei Peak ungleich 0 ist Signal = BP / Peak.
- In der DFT und im Kammfilter wird die Wellenamplitude jeder Periode durch die Periode geteilt, um Spectral Dilation zu kompensieren.
- Eine automatische Verstärkungsregelung (AGC) mit schnellem Anstieg und langsamem Abklingen normiert die Spektralkomponenten und minimiert die Varianz der Spektralleistung über die Zeit; auf Leistungsbasis ist der Abklingfaktor 0,995 statt 0,991 auf Amplitudenbasis.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Über den Bereich von 10 bis 48 Bars ist das Verstärkungsverhältnis K^24 / K^5 = K^19. Ehlers wählt einen Verstärkungsabfall von 1,5 dB, also Ratio = 10^(−0,075) = 0,841, und daraus K = 0,841^(1/19) = 0,991.
- Den Abklingfaktor 0,991 verwendet Ehlers im restlichen Buch, außer wenn die AGC zur Amplitudenkompensation als Funktion der Zyklusperiode eingesetzt wird.

## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 55–70 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-006-p055-p070|S. 55–70]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 121–140 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-011-p121-p140|S. 121–140]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-011-p191-p210|S. 191–210]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 153–172 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-009-p153-p172|S. 153–172]]

## Verwandte Themen
