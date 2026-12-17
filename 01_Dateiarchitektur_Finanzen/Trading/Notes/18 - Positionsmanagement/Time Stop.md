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
aktualisiert: 2026-12-17
---

# Time Stop


## Kurzdefinition

- Der Time Stop ist die vertikale Barriere, also eine Ablaufgrenze nach einer Zahl von Bars oder Tagen seit der Positionsaufnahme.
- Der Time Stop ist eine maximale Haltedauer, nach der die Position unabhängig von Stop und Gewinnziel geschlossen wird.
- Der zeitbasierte Ausstieg legt eine Haltedauer fest und schließt die Position, wenn diese Haltedauer erreicht ist.
- Der Time Stop nimmt aus einer Position nach einer festen Zeit heraus, wenn bis dahin kein Gewinn oder kein Gewinn über einer willkürlichen Schwelle entstanden ist.

## Kernaussagen

- h legt diese vertikale Barriere fest.
- Der Zeitpunkt der ersten Berührung liegt nicht nach ti,0 plus h.
- Wird die vertikale Barriere zuerst berührt, kann das Label das Vorzeichen der Rendite oder 0 sein.
- Der Autor bevorzugt das Vorzeichen der Rendite.
- Ein fehlender Zeitstempel für die vertikale Barriere schaltet sie ab.
- Wird für die vertikalen Barrieren False übergeben, sind sie abgeschaltet.
- Die Konfiguration nur mit vertikaler Barriere, [0,0,1], entspricht der Fixed-Time-Horizon-Methode.
- Alle bisher besprochenen Momentum-Strategien verwenden nur zeitbasierte Ausstiege.
- Ein Stop-Loss kann zusätzlich oder stattdessen die Ausstiegsbedingung sein.
- Durch den zeitbasierten Ausstieg oder einen Stop-Loss ist der Verlust einer Momentum-Position immer begrenzt.
- Durch den zeitbasierten Ausstieg ist der Verlust einer einzelnen Momentum-Position begrenzt; der kumulierte Verlust vieler aufeinanderfolgender Verlustpositionen ist damit nicht ausgeschlossen.
- Viele Trader und Anleger sagen, eine Position, die nicht ziemlich schnell in die gewünschte Richtung läuft, werde es wahrscheinlich nicht tun.
- Ein großer Trader behandelte jeden Tag im Trade als völlig neuen Tag. Konnte er den Einstieg an diesem Tag nicht rechtfertigen, schloss er. Das ist faktisch ein Time Stop.
- Leute steigen gewöhnlich ein, weil sie erwarten, dass der Kurs kurz nach dem Einstieg in ihre Richtung läuft. Bei einem bedeutsamen Einstiegssignal ist ein Ausstieg nach einer Zeit ohne Gewinn deshalb potenziell nützlich.
- Ein solcher zeitlicher Ausstieg erzeugt einen Verlust, aber einen kleineren als der Treffer des Worst-Case-Stops. Ein Beispiel ist der Ausstieg am Schluss nach zwei Tagen, wenn die Position nicht profitabel ist.

## Funktionsweise

- Für jeden Ereigniszeitpunkt ist die vertikale Barriere der nächste Preis-Bar bei oder unmittelbar nach einer Anzahl von numDays Tagen.
- Liegt dieser Index hinter dem Ende der Schlusskurs-Serie, bleibt am Ende ein fehlender Wert.
- Die maximale Haltedauer begrenzt, wie lange eine Position offen bleiben kann.
- Am Ende der Frist wird geschlossen, auch wenn der Gewinn noch zwischen Stop und Gewinnziel liegt.
- Im Beispiel beträgt die Frist 100 Beobachtungen.
- Die maximale Haltedauer entspricht der vertikalen Barriere der Triple-Barrier-Methode.
- Geschlossen wird beim ersten Treffer von Gewinnziel, Stop oder Haltedauer.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- In der Konfiguration [1,1,1] begrenzen Gewinnziel, Stop und die maximale Haltedauer den Ausstieg gemeinsam.
- In der Konfiguration [0,1,1] endet die Position nach einer Anzahl Bars, sofern nicht vorher der Stop greift.
- In der Konfiguration [1,0,1] wird bis zu einem Gewinn oder bis zum Überschreiten der maximalen Haltedauer gehalten, ohne Rücksicht auf zwischenzeitliche Buchverluste.
- In der Konfiguration [1,1,0] ist die vertikale Barriere aus, Gewinn wird mitgenommen, solange kein Stop greift, und die Haltedauer ist nicht begrenzt.
- Swing-Trades brauchen einen Sicherheitsventil-Ausstieg (Safety Valve), weil sie in Erwartung eines Preiswendepunkts eingegangen werden.
- Das Sicherheitsventil kann entweder auf der Zeit im Trade oder auf einem Preisausbruch beruhen.
- Ein zeitbasiertes Sicherheitsventil muss die Periodizität des gehandelten Zyklus berücksichtigen. Ein Monatszyklus besteht meist aus 10 Bars aufwärts und 10 Bars abwärts, die erwartete Haltedauer ist also etwa 10 Bars; ist man nach etwa der Hälfte nicht im Gewinn, sollte man wahrscheinlich mit Verlust aussteigen.
- Aggressiver ist eine Quick-out-Regel: Ist der Trade in den ersten ein oder zwei Bars nicht profitabel, wird ausgestiegen und auf eine bessere Gelegenheit gewartet.
- Für das Sicherheitsventil eines Verlusttrades gibt es zwei Optionen: Ausstieg nach Preis oder nach Zeit im Trade.
- Dritte Überzeugung zum Abbruch: Ist die Zeit gegen die Position, sollte man wahrscheinlich in einer besseren Position sein und steigt aus.
- Der primäre Vorteil des Spekulanten ist, dass er zu keinem bestimmten Zeitpunkt im Markt sein muss. Er steigt nur ein und bleibt nur drin, solange das voll vorteilhaft ist.
- Die Wahl ist persönlich. Ein langfristiger Trader, der nicht wieder in den Markt kommt, wenn die große erwartete Bewegung plötzlich einsetzt, soll ihn nicht nutzen. Ebenso wenig, wer Mühe hat, in eine schon verlassene Position zurückzugehen. Wer kurzfristig handelt, findet Time Stops wahrscheinlich eine ausgezeichnete Ergänzung.
- Vor der Nutzung ist die Wirksamkeit in der eigenen Methode zu prüfen. Bei einem Drei-Tage-Time-Stop ist zu bestimmen, wie oft eine Position drei Tage nichts tut und dann startet. Reichen die Beispiele, um eine große Bewegung zu verpassen, sind solche Stops zu meiden. Schneiden sie nur die Verluste schneller, sind sie aufzunehmen.
- Ein diskretionärer Stop kann ein Time Stop sein. Diskretionäre Stops werden für Anfänger nicht empfohlen.

## Risiken und Grenzen

- Die Regel könnte alle drei Barrieren verwenden und das Gitter dadurch auf 20 mal 20 mal 20 Knoten erweitern.
- Das Kapitel beschränkt das Gitter auf die beiden horizontalen Barrieren, damit die Darstellung anschaulich bleibt.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 216–235 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-016-p216-p235|S. 216–235]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 235–239 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-017-p235-p239|S. 235–239]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 191–210 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-011-p191-p210|S. 191–210]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]

## Verwandte Themen
