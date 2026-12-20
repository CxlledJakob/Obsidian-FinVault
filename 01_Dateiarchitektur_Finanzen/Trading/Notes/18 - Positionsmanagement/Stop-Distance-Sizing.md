---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Positionsgröße"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Stop-Distance-Sizing


## Kurzdefinition

- Die maximale Positionsgröße folgt aus dem Abstand zwischen objektivem Einstiegspreis und anfänglichem Schutzstop, umgerechnet in das Kapitalrisiko je Einheit.

## Kernaussagen

- Viele Probleme sind zyklisch. Angst vor Geldverlust führt zu zu engen Stops, die in choppiger Bewegung noch mehr Verlust erzeugen und die Angst vor Verlust weiter steigern.
- Wird das Problem als Positionsgröße neu gerahmt, lässt sich dasselbe Geldrisiko mit weiteren Stops nehmen. Das durchbricht den Verlustzyklus in choppigen Märkten.
- Wie die eigenen Muster gesehen werden, bestimmt, wie auf sie geantwortet wird.
- Liegt der logische Stop so weit weg, dass mehr als zwei Prozent des Eigenkapitals im Risiko wären, wird der Trade ausgelassen.
- Bei kleinem Konto die Stückzahl senken oder billigere Futures und Minikontrakte wählen, damit derselbe Stop-Abstand innerhalb der zwei Prozent bleibt.
- Bei 30.000 Dollar Konto dürfen am Stop höchstens 600 Dollar riskiert sein, bei 10.000 Dollar höchstens 200 Dollar.
- Auch nur ein Dollar mehr Verlust als dieses Geschäftsrisiko, Slippage und Kommissionen eingeschlossen, gilt als Bruch.

## Funktionsweise

- Zuerst 3 Prozent des verfügbaren Kontosaldos, dann das Kapitalrisiko je Einheit. Die Einheit kann ein Future-Kontrakt oder eine Aktie sein. Geteilt ergibt das die maximale Positionsgröße.
- Formel: verfügbares Kapital mal 3 Prozent, geteilt durch das Kapitalrisiko je Einheit.
- Wer diese Rechnung nicht versteht, soll sofort aufhören zu handeln, weil schon diese einfache Mathematik zum erfolgreichen Trading gehört.
- Ein Spreadsheet nimmt Einstieg, Stop, Tickwert und Kontosaldo und liegt als MS Excel unter www.highprobabilitytradingstrategies.com. Meist braucht man weder Spreadsheet noch Rechner.
- Der Stop-Abstand wird über N gelegt. N ist der 20-Tage-Durchschnitt der True Range und die Volatilität einer Standardabweichung.
- Der empfohlene Abstand ist 2N, also zwei Standardabweichungen, nicht 1N.
- Bei 1N wird man etwa einmal alle 6,25 Tage ausgestoppt, bei etwa 16 Prozent Wahrscheinlichkeit an einem Tag, nur die linke Seite gezählt. Bei 2N sind es 2,3 von 100 Tagen oder einmal alle 43,5 Tage, rund 2 Prozent.
- Die Stückzahl entsteht, indem der Dollar-Betrag, den man auf den Trade zu riskieren bereit ist, durch das Risiko je Aktie geteilt wird. Das Risiko je Aktie ist der Abstand vom Einstieg zum Stop.
- Die maximale Stückzahl ist das erlaubte Dollarrisiko geteilt durch den Dollarabstand vom Einstieg zum Stop. Der Abstand ist das Risiko je Aktie oder je Kontrakt.
- Ist der Quotient kleiner als eins, ist kein Kontrakt erlaubt.
- Dieselbe Chartstruktur und dasselbe Verhältnis 2:1 erzeugen sehr verschiedene Dollarabstände. Silber riskiert 0,815 Dollar je Unze mal 5.000 Unzen, also 4.075 Dollar. Weizen riskiert 10 Cent mal 5.000 Bushel, also 500 Dollar. Bei 1.000 Dollar Limit ist Silber verboten und Weizen mit einem oder zwei Kontrakten erlaubt.
- Gold bewegt sich im Schnitt etwa 30 Dollar am Tag, das sind 3.000 Dollar je Kontrakt. In ein Limit von 1.000 Dollar passt kein sinnvoller Stop. Mais bewegt sich etwa 10 Cent am Tag, das sind 500 Dollar je Kontrakt, und lässt einen Stop innerhalb des Limits zu.
- E-Mini: 6 Punkte Abstand mal 50 Dollar gleich 300 Dollar je Kontrakt. Bei 500 Dollar erlaubtem Risiko ein Kontrakt, bei 1.000 Dollar drei.
- Aktie: 1.000 Dollar erlaubtes Risiko geteilt durch 2 Dollar Abstand von 40 auf 38 Dollar ergibt höchstens 500 Stück.
- Die Stückzahl an Aktien oder Futures-Kontrakten folgt aus dem erlaubten Dollarrisiko und dem Abstand vom Einstieg zum Stop. Das ist das Iron Triangle of risk control in Kapitel 50.
- Das Dollarrisiko darf nie zwei Prozent des Eigenkapitals des Kontos übersteigen und wird gewöhnlich deutlich darunter gehalten.
- Die Stückzahl wird so gewählt, dass ein konstanter Prozentsatz des Eigenkapitals riskiert wird, unabhängig davon, wie groß das anfängliche R, also der Stop-Abstand in Dollar je Einheit, ist.
- Bei 100.000 Dollar und 1 Prozent, also 1.000 Dollar Risiko, kauft man 1.000 Aktien, wenn 1 R ein Dollar ist, und 100 Aktien, wenn 1 R 10 Dollar ist. Der Dollarbetrag des Risikos bleibt gleich, der Stop-Abstand je Aktie nicht.
- Die Positionsgröße folgt aus dem zulässigen Dollar-Risiko geteilt durch den Worst-Case-Verlust je Einheit. Dieser Verlust ist der Abstand vom Einstieg zum Ausstieg, der das Kapital erhalten soll, außer Slippage und einem davonlaufenden Markt.
- Gold: 10 Dollar Abstand, 100 Dollar je Punkt, 1.000 Dollar je Kontrakt. 2,5 Prozent von 50.000 Dollar sind 1.250 Dollar, geteilt durch 1.000 sind 1,25, gekauft wird ein Kontrakt.
- Mais: 5 Cent Abstand mal 5.000 Bushel sind 250 Dollar je Kontrakt. 1.250 geteilt durch 250 sind 5 Kontrakte.
- IBM: 4 Dollar Abstand, 1.250 Dollar Budget, 312,5 Aktien. Ein Abstand von nur 1 Dollar ergäbe 1.250 Aktien, deren Kaufpreis selbst volle Margin sprengt, während das Dollar-Risiko bei 2,5 Prozent bleibt.
- Das Modell macht ein 1-R-Risiko über die Instrumente gleich. Bei einer Million Dollar und 1 Prozent sind das 10.000 Dollar je Position, unabhängig vom Aktienkurs, solange der vorbestimmte Stop eingehalten wird.
- Im Prozent-Risiko-Modell folgt die Stückzahl aus dem festen Risikobetrag geteilt durch den Stopabstand. Drei Prozent Risiko können je nach Stop eine oder 30 Einheiten sein.
- Auf einer Million Dollar sind 1 Prozent 10.000 Dollar je Aktie. Ein Stop von 2 Punkten gibt in Tabelle 12-5 5.000 ATT-Aktien, ein Stop von 3 Punkten 3.300 Lucent-Aktien.
- Ein Stop von 0,5 Punkten gibt 20.000 K-Mart-Aktien, ein Stop von 2,5 Punkten 4.000 Merck-Aktien und ein Stop von 3 Punkten 3.300 Dell-Aktien.
- Wird zuerst das Stop-Loss-Niveau bestimmt, variiert die Positionsgröße: je näher am Einstieg, desto größer die Position, je weiter weg, desto kleiner.
- Wird zuerst die Positionsgröße bestimmt, variiert der Stop-Abstand mit dem vorher festgelegten Verlust: je größer die Position, desto enger der Stop, je kleiner die Position, desto weiter.
- In die Rechnung gehen der Wert der Schwankungseinheiten, der Abstand von Einstieg und Stop und der riskierte Kontoprozentsatz ein.
- Bei Fixed Fractional ist die Stückzahl der Risikobetrag geteilt durch den Verlust je Token bis zum Stop.
- Die Prozent-vom-Equity-Methode dieses Textes richtet die Größe nicht am Abstand zum Stop plus Gebühren aus, sondern an der Anfangssumme der Position.
- Ein genannter Rechner nimmt Kontowert, den riskierbaren Prozentsatz, den Einstiegspreis und den anfänglichen Schutzstop und gibt die zulässige Positionsgröße aus.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Ist das 2N eines Trades berechnet, wird der Dollarverlust zurückgerechnet, den man zu verlieren bereit ist. Daraus folgen Kontraktzahl oder Nominal.
- Eine Unit von 25 Basispunkten, im Beispiel 250.000 Dollar auf 100 Millionen Dollar, ist das Kapital im Risiko.
- Positionsgröße und historische Volatilität quantifizieren den Stop und mildern den Ankereffekt, der in einem Stop selbst liegt.
- Der Abstand vom Einstieg zum Schutzstop mal der Positionsgröße darf nie mehr als 2 Prozent des Kontokapitals sein. Ist das nicht einzuhalten, wird der Trade ausgelassen.
- Im Trend wird der weitere Stop mit einer kleineren Position ausgeglichen. In der Trading Range erlaubt der engere Stop eine größere Position, bei demselben Deckel von 2 Prozent.
- Ein Stop an der Spitze eines Kangaroo Tails ist zu weit und riskiert zu viel Kapital. Auf halber Höhe des Tails bleibt der Abstand handelbar.
- Der Stopabstand wird aus dem Rauschen bestimmt, nicht aus Wunschdenken. Zu nah holt eine bedeutungslose Intraday-Schwankung den Stop, zu weit lässt nur dünnen Schutz und erzwingt über das Eiserne Dreieck eine kleinere Stückzahl.
- SafeZone im Aufwärtstrend multipliziert die durchschnittliche Abwärtsdurchdringung des 22-Tage-EMA über 10 bis 20 Tage mit einem Faktor von mindestens zwei. Ein näherer Stop ist selbstzerstörerisch.
- Im Abwärtstrend startet der Koeffizient bei 3 und wird zur durchschnittlichen Aufwärtsdurchdringung der vorherigen Hochs multipliziert. Shorts nahe den Hochs brauchen einen weiteren Stop als Käufe nahe ruhigen Böden.
- Für kurzfristige Swings sind engere Stops in der Regel besser, für langfristige Positionen weitere. Enger senkt den Dollarbetrag und erhöht Whipsaws. Tiefer unter einem offensichtlichen Tief übersteht manche Fehlausbrüche und verliert mehr, wenn er fällt.
- Ein ATR-Stop liegt mindestens eine Average True Range vom Extrem des Einstiegsbars, zwei ATR sind sicherer. Als Trailing Stop wird er bei jedem Bar nachgezogen.
- Nic's Stop verkürzt den Abstand: Er liegt am zweittiefsten statt am tiefsten Tief und am zweithöchsten statt am höchsten Hoch, damit der Ausstieg vor dem Klumpen der offensichtlichen Stops erfolgt.
- Die Nachschau zeigte etwas zu enge Stops. Ein leicht höherer Risikobetrag verringerte die Whipsaws deutlich und brachte unterm Strich mehr.
- Ist das Risiko zu groß für das Konto, wird keine Position eröffnet. Der Yen-Trader mit 3-Prozent-Grenze und 100.000 Dollar ließ den Trade aus.
- Stops kleiner als die Tagesspanne verlangen etwa die halben Risiko-Prozentsätze oder weniger. Sehr enge Stops legen ein Volatilitätsmodell für die Größe nahe.
- Fremdes Geld unter 1 Prozent je Position, eigenes Geld unter 3 Prozent. Über 3 Prozent ist das Risiko eines Gunslingers.
- Empfohlen ist, den Stop zuerst über die Zonen der technischen Analyse zu legen und die Größe danach zu berechnen.

## Risiken und Grenzen

- Ein Sicherheitsschema, das Gefahr als jeden Rückgang von einem Equity-Hoch definiert, macht schon relativ kleine Rücksetzer zum Anlass der Gewinnmitnahme und erschwert, in Gewinntrades zu bleiben.
- Ein Kauf über dem Hoch des Vortags mit Stop unter dem Tief dieses Tages kann nach einem Tag mit weiter Range einen weiten Stop bedeuten. Das legt entweder viel Geld ins Risiko oder verkleinert die Position.
- War der Tag vor dem Ausbruch sehr eng, setzt ein Stop direkt unter seinem Tief den Trade dem Risiko aus, vom Marktrauschen ausgestoppt zu werden.
- Weil der Stop den Preis nicht garantiert, ist eine Einheit mit 500 Dollar Risiko weniger riskant als zwei Einheiten mit je 250 Dollar.
- Für enge Stops empfiehlt Tharp das Prozent-Volatilitätsmodell, das diese Trades angleichen kann, ohne große Positionen aufzubauen.
- Ein Risiko von 5 Prozent auf den Stop am 21-Tage-Extrem entspricht etwa 1 Prozent Eigenkapital, wenn die Basis die 20-Tage-Average-True-Range ist. Diese Basis muss festliegen, bevor die Prozentsätze gewählt werden.
- Trades, deren Stop so weit liegt, dass sie für das Modell zu riskant sind, werden abgelehnt.

## Beispiele

- Ein Abstand von 6,5 Punkten im ES ist bei 50 Dollar je Punkt 325 Dollar. 600 Dollar Maximalrisiko ergeben aufgerundet zwei Kontrakte.
- Ein Abstand von 21,05 Dollar je Google-Aktie, 526,83 minus 505,78, ergibt bei 1.500 Dollar Maximalrisiko nach dem Text 72 Aktien.
- CAS bei 10 Dollar, Stop bei 9 Dollar, 1 Dollar Verlust je Token und 750 Dollar Risiko ergeben 750 Tokens; der Maximalverlust bleibt 750 Dollar oder 1,5 Prozent eines Portfolios von 50.000 Dollar.
- DAB bei 230 Dollar im Short, Stop bei 240 Dollar, 10 Dollar je Token und 150 Dollar Risiko ergeben 15 Tokens und einen Einsatz von 3.450 Dollar, Steuern ignoriert.
- CAF bei 15 Dollar im Long, Stop bei 13 Dollar, 2 Dollar je Stück und 98,25 Dollar festes Risiko ergeben 49,13 Stück für 736,95 Dollar.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 172–176 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-013-p172-p176|S. 172–176]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 183–202 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-013-p183-p202|S. 183–202]]
- The New Trading For a Living.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The New Trading For a Living.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-016-p286-p305|S. 286–305]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- The New Trading For a Living.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-019-p343-p362|S. 343–362]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 153–172 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-009-p153-p172|S. 153–172]]

## Verwandte Themen
