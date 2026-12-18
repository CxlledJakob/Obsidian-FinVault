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

# R-Multiple


## Kurzdefinition

- Ein R-Multiple ist das Chance-Risiko-Verhältnis eines Trades. R steht für das anfängliche Risiko.
- Man berechnet es, indem man die am Ausstieg erfassten Punkte durch das anfängliche Risiko teilt. Ebenso gehen Dollarwerte je Kontrakt oder je Los von 100 Aktien.
- Das Anfangsrisiko aus dem Stop heißt R. Es ist die Basis der R-Multiples, wie sie im Kapitel über den Erwartungswert behandelt werden.
- R ist das anfängliche Risiko einer Position, festgelegt durch den anfänglichen Stop-Loss.
- Ein R-Multiple drückt Gewinne als Vielfaches dieses Anfangsrisikos aus. Ein 10-R-Multiple ist ein Gewinn vom Zehnfachen des Anfangsrisikos.
- Bei 10 Dollar Anfangsrisiko sind 100 Dollar Gewinn ein 10-R-Gewinn.
- R ist hier die Standardeinheit für Belohnung und Risiko und der optimale Risikobetrag, festgelegt als Standardpositionsgröße im Tradingplan.
- Das R-Multiple ist der Gewinn oder Verlust eines Trades geteilt durch den Betrag, der riskiert werden sollte.

## Kernaussagen

- Die einzelnen R-Multiples einer historischen Simulation oder früherer Handelsergebnisse sind die Bestandteile der Erwartung. Ihre Größe, ihre Häufigkeit und ihre Reihenfolge bestimmen die Gesamterwartung der Methode vollständig und helfen, den Money-Management-Algorithmus zu den eigenen Zielen zu wählen.
- Gewinne als Vielfache des anfänglichen Risikos sind ein genaueres Maß als der Vergleich von Durchschnittsgewinn und Durchschnittsverlust, weil ein einzelner sehr großer Gewinn neben vielen kleinen Verlusten den Durchschnitt ungenau macht.
- Verlusttrades sind negative R-Multiples. Die Rechnung wird für alle Trades gemacht, Gewinner und Verlierer.
- Das 1-R-Niveau des Systems ist der typische kleinste Verlust und liegt dort, wo gewöhnlich die Disaster-Stops stehen. Scratch-Trades, schneller Ausstieg oder Stop auf Breakeven, zählen nicht.
- Die Gewinnquote ist umgekehrt proportional zur Länge der Serien von Verlusttrades. Die Positionsgröße muss substanzielle Verlustserien aushalten und die großen Gewinntrades ausnutzen können.
- Die maximale Zahl aufeinanderfolgender Verlusttrades über 1.000 Versuche lässt sich aus der Gewinnquote schätzen, der wahre Wert bleibt unbekannt. Auch ein fairer Münzwurf kann lange Serien liefern.
- Der zweite Weg, Einstiege zu entwerfen, sucht Signale, die Trades mit hohem R-Multiple liefern, und nicht eine hohe Trefferquote. Dieser Weg kann die Vorstellung davon ändern, worauf es beim Handel ankommt; beide Wege sind gültig.
- Gute Trendfolgesysteme verdienen ihr Geld an wenigen guten Trades je Jahr. Ein weiterer Grund für ihre niedrige Trefferquote kann sein, dass sie sich auf hohe R-Multiples konzentrieren.
- Stalking wartet auf den Zeitpunkt, an dem das Risiko möglichst klein ist. Für viele heißt das, auf einen kleineren Zeitrahmen zu wechseln, bevor man einsteigt.
- Die meisten Trendfolgesysteme verdienen an wenigen guten Trades im Jahr, und gute Systeme konzentrieren sich darauf, Trades mit hohem R-Multiple zu bekommen.
- Ein Einstieg mit einer hohen Wahrscheinlichkeit, im Beispiel etwa 25 Prozent, auf einen großen R-Multiple-Trade gibt eine gute Chance auf große, stetige Gewinne. Geld wird nicht notwendig dadurch verdient, beim Einstieg recht zu haben.
- Der Beginn einer Beschleunigung kann einen Punkt mit sehr engem Stop liefern. R ist dann niedrig, und ein hoher R-Multiple-Gewinn wird möglich. Das erfordert ausgiebige Tests.
- Schlägt nach einem Channel-Breakout die Verlangsamung in Beschleunigung um, kann das Signal nur einen engen Stop brauchen und einen sehr hohen R-Multiple ermöglichen.
- Die angeführte Musterforschung zielte nicht auf Trades mit hohem R-Multiple oder auf einen hohen Erwartungswert, wie es das Buch vertritt, sondern auf hoch zuverlässige Einstiege.
- Über viele Trades liegt der durchschnittliche Verlust bei etwa 0,5 R, abhängig von der Strategie, mit der Stops angehoben werden. Manchmal wird der Verlust 2 R oder 3 R. Solche größeren Verluste sollen sehr selten sein.
- Die primäre Aufgabe des Traders ist ein Plan, der Gewinne als große Vielfache von R erzielt. Wenige 10-R- oder 20-R-Gewinne machen ein gewaltiges System. Eines der primären Ziele ist, Trades mit großem R-Multiple zu bekommen.
- Ist R klein, werden sehr große R-Multiple-Gewinne möglich. Enge Stops machen den Verlust im einzelnen Trade aber viel wahrscheinlicher, senken die Zuverlässigkeit und können vor der großen Bewegung ausstoppen.
- Engere Stops, abgeleitet aus der Maximum Adverse Excursion der Gewinntrades, bringen kleinere Verluste und größere R-Multiples auf den Gewinnern, auch wenn es ein paar Verluste mehr geben kann.
- Ein Gewinn-Retracement-Stop setzt erst ein, wenn ein bestimmtes Gewinnniveau erreicht ist, zum Beispiel 2 R.
- Der Verlust ist nie größer als 1 R, außer der Markt läuft davon, was von Zeit zu Zeit ziemlich wahrscheinlich ist.
- Bestimmte Positionsmodelle setzen ein 1-R-Risiko über alle Märkte gleich. Das Prozent-Risiko-Modell ist das erste, das ein 1-R-Risiko für jedes gehandelte Instrument gleich bedeuten lässt.
- Im Millionenportfolio mit 1 Prozent Risiko sind 10.000 Dollar je Position ein 1-R-Risiko. Die Stops der Tabelle sind willkürlich und stehen für 1 R. Sie können bei teuren Aktien eng wirken und müssen es nicht sein, wenn große R-Multiples das Ziel sind.
- Langfristige Trader sind gewöhnlich erfolgreich wegen weniger Trades mit hohem R-Multiple im Jahr. Diese Trades dürfen nicht verpasst werden. Fehlt der größte Trade des Jahres, ist das Jahr oft nicht profitabel.
- Psychologische Fehler kommen auch daher, ein Spiel mit negativem Erwartungswert zu spielen, das meist gewinnt und gelegentlich gewaltige R-Multiples gegen einen hat.
- Der Erwartungswert wird am besten als Betrag angegeben, den man je riskiertem Dollar verdient.
- Bei einem Verhältnis größer als 4 addiert jeder Gewinntrade 4 und jeder Verlusttrade zieht 1 ab; bei 80 Prozent Verlusten bleibt die mathematische Erwartung damit positiv.
- Bei einem Verhältnis von 0,4 addiert jeder Gewinn 0,4 und jeder Verlust zieht 1 ab; eine Trefferquote von 70 Prozent ist dann eine Verluststrategie.
- Die Vergleichsbeispiele der Managementmethoden setzen ein Verhältnis von 1 voraus, sodass jeder Verlust 1 abzieht und jeder Gewinn 1 addiert.
- R ist der Betrag, der riskiert wird. Bei einem Chance-Risiko von 2:1 wird 1R für mögliche 2R gesetzt, zum Beispiel 50 Dollar Risiko für 100 Dollar Gewinn.
- Wer 1R für einen 4R-Gewinn riskiert und gewinnt, hat 1R riskiert; geht der Trade verloren, bleibt der Strategie ein Netto von 3R, nämlich 4 minus 1. Das R der Strategie zeigt, wie gut sie praktisch arbeitet.
- Im Backtest werden die erfolgreichen Trades, die fehlgeschlagenen Trades, das R der Strategie und die Erfolgsquote ausgezählt.
- Das Take-Profit kann als R im Verhältnis 2:1 zum Stop definiert sein.
- Forward-Testing dient nicht der Berechnung des R; das Paper-Trading danach bringt das Ergebnis so nah wie möglich an das echte R.
- Der KEY/BUSD-Trade hatte ein R von 2,79 bei 10,74 Prozent riskiertem Verlust und 30 Prozent angestrebtem Gewinn.
- Hohe R-Verhältnisse werden bevorzugt.
- 1,5 bis 2 R, wie die meisten Trader sie nehmen, sind ein psychologischer Faktor und keine Vorgabe der Strategie.
- Wo Stop und Ziel liegen, bestimmen Strategie und Markt, nicht ein festes Chance-Risiko-Verhältnis.
- Ein 1R-Trade riskiert denselben Betrag, den er als Belohnung anstrebt.
- Das zugehörige Bild ist, zehnmal 1 Dollar zu verlieren und beim elften Mal 30 Dollar zu gewinnen.

## Funktionsweise

- Unterschiedliche Trades haben unterschiedliche R. Riskiert man konstant einen Prozentsatz des Eigenkapitals, etwa 1 Prozent, wird jedes 1-R gleichgesetzt.
- Bei 100.000 Dollar und 1 Prozent riskiert man je Position 1.000 Dollar. Ist 1 R ein Dollar, kauft man 1.000 Aktien; ist 1 R 10 Dollar, kauft man 100 Aktien. Das 1-R-Risiko bleibt in beiden Fällen 1 Prozent des Eigenkapitals.
- Ein fortlaufender konstanter Prozentsatz des aktuellen Eigenkapitals macht 1 R unabhängig vom Zeitpunkt und vom Markt gleich, weil die Stückzahl immer so gewählt wird, dass sie diesem Prozentsatz entspricht, egal wie groß das anfängliche R ist.
- R ist der Abstand zwischen Einstiegsniveau und Stop-Loss-Niveau; das Verhältnis zählt, wie oft dieser Abstand bis zum Take Profit passt.
- Passt er zweimal hinein, ist das Verhältnis des Trades 2.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Für das Daytrading und für Wendepunkte in einer Konsolidierung muss die Volatilität reichen, um einen Gewinn vom Zwei- bis Dreifachen des anfänglichen Risikos zu erzielen. Das ist das wichtigste Kriterium der Marktauswahl.
- Rücksetzer-Setups erlauben enge Stops und ziehen daraus Trades mit hohem Verhältnis von Gewinn zu Risiko.
- Ein Engpass-Setup kann den Erwartungswert eines langfristigen Trendfolgesystems leicht um 10 bis 15 Cent je riskiertem Dollar erhöhen.
- Nach einem 4-R-Gewinn kann der nachgezogene Volatilitätsstop vom Dreifachen auf das 1,6-Fache der Average True Range angehoben werden.
- Vorgeschlagen wird ein R von 1,5 bis 2: bei 200 Dollar Risiko liegt die Gewinnchance bei 300 bis 400 Dollar.
- Auch ein R von 0,2 kann profitabel sein, also 40 Dollar Gewinn auf 200 Dollar Risiko, wenn die Trefferquote sehr hoch ist; das höhere R von 1,5 bis 2 stützt vor allem die Emotionen bei Trefferquoten unter 50 Prozent und bei Verlustserien im manuellen Handel.

## Risiken und Grenzen


## Beispiele

- 500 Dollar Risiko und 1.500 Dollar Gewinn ergeben ein R-Multiple von 3. Bei demselben Risiko sind 1.000 Dollar Gewinn 2 R, 5.000 Dollar Gewinn 10 R und 1.000 Dollar Verlust ein Verlust von 2 R.
- Einstieg am 4.8.1997 bei 2.511, Stop beim Dreifachen der Average True Range von 104 Punkten, anfänglicher Ausstieg bei 2.407. Ausstieg am 29.9.1997 bei 3.069, Gewinn 558 Punkte. Weil 1 R 104 Punkte war, ist der Gewinn ein 5,37-R-Multiple.
- Abbildung 6-2 zeigt die R-Multiples einer Stichprobe von 60 Trades des Murmelspiels aus Tabelle 6-1, mit einer langen Verlustserie zwischen Trade 46 und 55.
- Bei konstant 1,0 Prozent des aktuellen Eigenkapitals je Trade lag die Rendite über 60 Versuche bei 40,1 Prozent und der Peak-to-Trough-Drawdown bei 12,3 Prozent, mit drei wesentlichen Verlustserien von 5, 6 und 10 Trades. Gegen den Erwartungswert verliert derselbe Satz 37 Prozent des Startkapitals, bei 64 Prozent richtigen Trades und einer Gewinnserie von 10.
- Im Beispielsystem ist 1 R etwa 500 Dollar. Die Formel der Gewinnseite verwendet die Payoffs 1, 2, 3, 5, 9 und 25 mit den Wahrscheinlichkeiten 0,167, 0,111, 0,067, 0,033, 0,011 und 0,011. Auf der Verlustseite steht unter anderem ein 6:1-Verlust, der Trade von 3.221 Dollar.
- Der gesamte Gewinn des Beispielsystems von etwa 10.000 Dollar stammt von einem Trade mit 14.256 Dollar. Das Entfernen des einen Verlusts von 3.221 Dollar würde den Gewinn um 40 Prozent erhöhen. Ohne Scratch-Trades wurde an 36 von 90 Trades Geld verdient, also an 40 Prozent.
- Freds größter Fehler ist ein 25:1-Verlust, der den einen 25:1-Gewinn aufhebt. Ethels ein Gewinn von 7.358 Dollar war größer als ihr Jahresnettogewinn von 7.175 Dollar; das kommt bei guten langfristigen Systemen recht oft vor.
- Beim Mais-Stop von 450 Dollar ist ein Gewinn von 2.250 Dollar ein 5-R-Gewinn und 4.500 Dollar ein 10-R-Gewinn. Viele Verluste von etwa 225 Dollar, also 0,5 R, sind mit wenigen solchen Gewinnen tragbar.
- 100 Aktien zu 48 Dollar, Stop bei 46,50 Dollar, Risiko 150 Dollar. Ein Kursanstieg um 20 Prozent auf 57,625 bringt 960 Dollar, etwas mehr als 6 R. Mit je 150 Dollar Kosten wird aus dem möglichen Verlust 300 Dollar und aus dem Gewinn 815 Dollar, im Text 2,6 R.
- Fünf Verluste zu 100 Dollar und ein 20-R-Gewinn von 2.000 Dollar: richtig in weniger als 17 Prozent der Fälle, Gesamtgewinn 1.500 Dollar vor Kosten. Kosten von 100 Dollar je Trade ziehen 600 Dollar ab, und der 20-R-Gewinn wirkt wie 9 R.
- Ist der Drei-ATR-Stop 600 Dollar und der Gewinn 2.000 Dollar, ist das ein Trade mit 3,33 R und nach 100 Dollar Kosten 1.900 Dollar. Zwei Versuche lassen nach 200 Dollar Kosten 1.200 Dollar netto. Zwei Ausstopps vor dem Gewinn lassen 500 Dollar netto, drei Ausstopps einen Nettoverlust von 200 Dollar.
- Micron: 100 Aktien zu 52 Dollar, 1 R gleich 6 Dollar, Stop bei 46. Ab einem 2-R-Gewinn von 12 Dollar bei 64 Dollar beginnt ein 30-Prozent-Gewinn-Retracement, zuerst 3,60 Dollar. Bei 13 Dollar Gewinn werden daraus 3,90 Dollar, bei 14 Dollar Gewinn 4,20 Dollar. Der Prozentsatz kann mit dem Gewinn sinken, etwa 25 Prozent bei 3 R, 20 Prozent bei 4 R und 5 Prozent bei 7 R, oder ab 4 R bei 20 Prozent bleiben.
- Gold bei 400 Dollar, Stop 390, R gleich 1.000 Dollar. Bei 2 R, Kurs 420, werden 30 Prozent des Gewinns zurückgegeben, 600 Dollar. Bei 4 R, 4.000 Dollar Gewinn, nur noch 10 Prozent, Stop bei 436 Dollar. Die Stufen sind eine Methode, keine feste Vorgabe.
- Ein Stop von 1 Dollar auf einer teuren Aktie, fünf Verluste zu je 100 Dollar und eine Bewegung von 20 Dollar ergeben 1.500 Dollar netto bei einer Trefferquote von eins zu sechs. Dafür gelten nur der anfängliche 1-R-Stop und das Gewinnziel. Rückgänge von 1.000 Dollar und mehr im offenen Gewinn können vorkommen, nicht aber mehr als 1 R Verlust auf das Startkapital, solange der Markt nicht davonläuft.
- O’Neils 20-Prozent-Gewinn bei etwa 8 Prozent Stop ist ein 2,5-R-Gewinn.
- Trader 1 handelt große R-Multiples. 1 R ist sehr klein, Ausstopps sind häufig, die Gewinne gewöhnlich 20 R oder größer. Das Anfangsziel ist mindestens 10 R, danach werden 30 Prozent des Gewinns zurückgegeben. In 18 Prozent der Trades wird Geld verdient, der durchschnittliche Gewinn ist etwa 23-mal so groß wie der durchschnittliche Verlust. Der Erwartungswert ist 3,32 Dollar je riskiertem Dollar, nach Kosten 2,90 Dollar.
- Trader 2 hat ein viel größeres Anfangsrisiko, das Dreifache der durchschnittlichen Tagesspanne. Der durchschnittliche Verlust ist nur 0,5 R, der durchschnittliche Gewinn 2,4 R, Gewinntrades etwa 44 Prozent. Erwartungswert 77,6 Cent, nach Kosten 63 Cent.
- Trader 3 opfert die Größe der R-Multiples, um in mindestens 60 Prozent der Fälle recht zu haben. Der Stop ist das 0,4-Fache der Average True Range, das Ziel das 0,6-Fache.
- Die gelegentlichen Verluste des Market Makers von etwa 1 Dollar je Trade sind für ihn die großen Verluste, wenn der Markt ihn mitreißt, gegen Gewinn und kleinen Verlust von etwa 8 Cent.
- Im Murmelspiel mit 10.000 Dollar, Zurücklegen und 100 Zügen sind 40 Prozent der Murmeln Verlierer, und eine davon verliert 5 zu 1, also ein Minus-5-R.
- In 100 Zügen gibt es wahrscheinlich sechs oder sieben Verluste in Folge, und diese Serie kann den 5-zu-1-Verlust enthalten.
- Am Ende des Spiels verliert gewöhnlich die Hälfte des Publikums Geld, und viele gehen pleite. Die Ursache ist schlechtes Money Management, nicht die Person, die die Verlustserie gezogen hat.
- 500 Dollar geplantem Risiko und 2.000 Dollar Gewinn entsprechen 4R, weil 2.000 durch 500 geteilt wird.
- Wird der Stop ausgelassen und werden 750 Dollar verloren, obwohl nur 500 Dollar riskiert werden sollten, ist das minus 1,5R, weil 750 durch 500 geteilt wird.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 93–112 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-009-p093-p112|S. 93–112]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 153–172 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-009-p153-p172|S. 153–172]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 172–191 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-010-p172-p191|S. 172–191]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 286–305 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-016-p286-p305|S. 286–305]]

## Verwandte Themen
