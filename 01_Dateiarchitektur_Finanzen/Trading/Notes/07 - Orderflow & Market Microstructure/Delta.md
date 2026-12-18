---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Transaktionsfluss"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Delta


## Kurzdefinition

- Delta Volume ist die Differenz zwischen den Kontrakten, die zum Ask gehandelt werden, und denen, die zum Bid gehandelt werden. Angezeigt wird die Nettodifferenz.
- Market Delta, www.marketdelta.com, ist in Steenbargers Gebrauch das Volumen der ES-Futures, das zum Offer gehandelt wird, minus dem Volumen, das zum Bid gehandelt wird.
- Weis' Tick-Differenz ist die Differenz zwischen Aufwärts- und Abwärtsvolumen je Zeitperiode, geplottet als Histogramm aus tatsächlichem Volumen und nicht aus Tick-Volumen.
- Das Delta misst in einem gegebenen Zeitraum die Differenz zwischen dem auf dem BID gehandelten Volumen und dem auf der ASK gehandelten Volumen; ist die Differenz positiv, ist das Delta positiv, und umgekehrt.

## Kernaussagen

- Verkaufen auf einem Balken 500 Kontrakte zum Bid und kaufen nur 200 zum Ask, ist die Nettodifferenz 300 verkaufte Kontrakte. Der Indikator zeigt das als negativen Volumenbalken von minus 300.
- Delta zeigt die Nettodifferenz zwischen Kauf und Verkauf, während der Markt steigt und fällt, und ist eine weitere Lesart des Verhältnisses von Volumen und Preis.
- Der Ansatz passt zu Märkten mit offener Börse, etwa Futures und Aktien.
- Delta und Cumulative Delta sind relativ neu und in der Regel nicht kostenlos als Standardindikator verfügbar.
- Die Autorin hält eine zunehmende Nutzung für wahrscheinlich, besonders für E-Mini-Indexhändler.
- Das Herz der Market-Delta-Software von Trevor Harnett, www.marketdelta.com, trennt das Volumen, das zum Offer-Preis des Marktes gehandelt wird, vom Volumen, das zum Bid gehandelt wird.
- Diese Trennung gibt den Tradern unmittelbare Lesarten der kurzfristigen Stimmung.
- Das ist für Intraday-Trader sehr wertvoll und liefert ein nützliches Ausführungswerkzeug für Trader auf längeren Zeitrahmen.
- Steenbarger hat über diese Software nicht nur die eigene Lernkurve beobachtet, sondern auch die Kurven der Trader, die das Werkzeug nutzen.
- Die Indikatoren zeigen Deltas gewöhnlich in unterschiedlichen Größen, sodass auch die Differenz zwischen den Deltas sichtbar wird.
- Es ist ein verbreiteter Irrtum, alles ASK-Volumen als Käufe und alles BID-Volumen als Verkäufe mit direktionalem Ursprung zu lesen.
- Abwärtsbewegungen mit positivem Delta und Aufwärtsbewegungen mit negativem Delta kommen vor; wäre jedes ASK-Volumen direktionaler Kauf und jedes BID-Volumen direktionaler Verkauf, wäre das der Heilige Gral, und so einfach ist der Kreuzungsmechanismus nicht.
- Das normale Delta liegt auf einer horizontalen Achse mit dem Wert 0 und wird je nach Spalte der Ausführung positiv oder negativ gezeichnet.
- Das Delta wird bei jeder ausgeführten Order aktualisiert und kann deshalb wie der Preis Dochte an seinen Extremen ausbilden.
- Ein Docht an der Unterseite des Deltas bedeutet, dass die Differenz zugunsten des BID zwischendurch außerordentlich groß war und danach viel aktiver in der ASK gehandelt wurde, sodass diese Umkehr als Docht stehen bleibt.
- Die Interpretation ist nicht so einfach wie die Grundrechnung, kann aber in bestimmten Momenten nützlich sein.
- Bei positivem Delta wird eine bullische Kerze erwartet, bei negativem Delta eine bärische.
- Wäre alles im Ask Markt-Kauf mit der Absicht, Aufwärtsdruck zu erzeugen, könnte ein positives Delta keine bärische Kerze ergeben.
- Im Beispiel hat die bärische Kerze, die die Drehung einleitet, ein sehr positives Delta von plus 235.
- Dieses positive Delta kann aus vielen aggressiven Käufen entstehen, die von passiven Sell Limits blockiert wurden und den Preis nicht steigen ließen; die Kreuzungen erscheinen im Ask.
- Gibt es danach wenige Buy Limits im Bid, bewegen wenige aggressive Verkäufe den Preis nach unten, und das positive Delta steht auf einer bärischen Kerze.
- An der Spitze der bullischen Entwicklung mit Ask-Imbalance und sofortiger Abwärtsdrehung ist das Delta höchstwahrscheinlich negativ und zeigt eine Divergenz.

## Funktionsweise


## Voraussetzungen

- Gebraucht wird ein Markt mit offener Börse, damit Ask- und Bid-Geschäfte getrennt gezählt werden können. Genannt werden Futures und Aktien.

## Anwendung im Trading

- Zusammen mit dem NYSE TICK, der Zahl der Aktien auf Upticks minus der Zahl auf Downticks, liest er in einem kurzfristigen Trade, ob das Gleichgewicht der Stimmung in seiner Richtung liegt.
- Dreht diese Stimmung gegen die Position, kann er nach Ermessen vor dem Stop-Loss aussteigen.

## Regeln und Kriterien

- Größere Ausschläge wiegen schwerer als die kleinen Werte.
- Das bisher größte Netto-Aufwärtsvolumen auf einer engen, volumenschwachen Bar deutet auf Short-Eindeckung und schwache Longs.
- Ein Sprung im Netto-Abwärtsvolumen an den Tagen nach dem Hoch zeigt Angebot und verstärkt die schweren Gesamtvolumen.
- Am Verkaufshöhepunkt mit über 45 Millionen Aktien kann ein Netto-Aufwärtsvolumen von 1,2 Millionen Aktien anzeigen, dass Short-Eindeckung und neuer Kauf die Long-Liquidation übertreffen.
- Eine Spanne von 30 Pips, ein Netto-Abwärtsvolumen von minus 99 Ticks und ein Tick-Volumen von 441, alle zugleich neue Hochs, sind eine bärische Verhaltensänderung.

## Risiken und Grenzen


## Beispiele

- Im bärischen Zwei-Kerzen-Muster dreht das Delta von plus 197 auf minus 171 und legt einen Kontrollwechsel zugunsten der Verkäufer nahe, bestätigt durch die folgende bärische Reaktion.
- Vor der bullischen Drehung markiert eine Kerze ein Delta von minus 536. Steigt der Preis danach, ist das ein erster Hinweis auf eine Übernahme, denn echte aggressive Verkäufe hätten den Fall fortgesetzt.
- Die folgende bullische Kerze hat wenig Commitment: keine Imbalance stützt die Bewegung, und das Delta ist gegenüber dem zuvor Gesehenen nicht sehr bedeutend. Der Markt ist höchstwahrscheinlich noch nicht bereit zu steigen.
- Die wirksame Drehung zeigt neue Übernahmen in der ersten bärischen Kerze mit Delta minus 312 und danach eine bullische Initiative-Kerze mit Delta plus 607, relativ hohem Volumen und ASK-Imbalances.
- Die bullische Kontrollkerze hat weite Spanne, gutes Volumen und positives Delta. Der Rücksetzer darauf erzeugt eine Zwei-Kerzen-Umkehr mit guter Delta-Rotation.
- Die bärische Kontrolle entsteht auf einer Kerze mit großem Displacement, hohem Volumen und großem negativem Delta und legt starken aggressiven Einstieg der Verkäufer nahe.
- Im Euro/Dollar vom 2. bis 6. Juli 2020 stellt die Rotation des Delta von minus 240 auf plus 183 auf dem Footprint das Drehmuster zugunsten der Käufer dar.
- Im Pfund/Dollar der Woche vom 29. Juni bis 3. Juli 2020 zeigen zwei Kerzen positives Delta von 685 und 793.
- Im S&P 500 vom 17. Juli 2020 hat die bullische Kerze des Turning-Musters ein vergleichsweise sehr positives Delta bei relativ höherem Volumen als dem Durchschnitt.
- Im Pfund/Dollar vom 3. August 2020 legt das große negative Delta die große Verkaufsbeteiligung nahe, die Verkaufsinitiative und den möglichen Beginn des bärischen Ungleichgewichts.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- A Complete Guide to Volume Price Analysis.pdf, S. 153–157 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-009-p153-p157|S. 153–157]]
- Advances in Financial Machine Learning.pdf, S. 286–305 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-016-p286-p305|S. 286–305]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 281–300 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-019-p281-p300|S. 281–300]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 121–129 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-011-p121-p129|S. 121–129]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 172–191 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-010-p172-p191|S. 172–191]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 248–267 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-014-p248-p267|S. 248–267]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 305–324 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-017-p305-p324|S. 305–324]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 324–342 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-018-p324-p342|S. 324–342]]

## Verwandte Themen
