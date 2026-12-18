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
aktualisiert: 2026-12-17
---

# Delta


## Kurzdefinition

- Delta Volume ist die Differenz zwischen den Kontrakten, die zum Ask gehandelt werden, und denen, die zum Bid gehandelt werden. Angezeigt wird die Nettodifferenz.
- Market Delta, www.marketdelta.com, ist in Steenbargers Gebrauch das Volumen der ES-Futures, das zum Offer gehandelt wird, minus dem Volumen, das zum Bid gehandelt wird.
- Weis' Tick-Differenz ist die Differenz zwischen Aufwärts- und Abwärtsvolumen je Zeitperiode, geplottet als Histogramm aus tatsächlichem Volumen und nicht aus Tick-Volumen.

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
