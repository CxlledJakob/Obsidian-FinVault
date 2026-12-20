---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Positionsgröße"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Notional Exposure


## Kurzdefinition

- Ein Forward tauscht Geld gegen Ware erst zu einem späteren Termin. Bei Geschäftsabschluss fließt kein Geld, ein Barwert ist damit nicht verbunden. Der Kontrakt hat aber einen Notional Value oder Nominalwert.
- Der Notional Value eines Aktienindex-Futures ist der Indexstand mal dem Index-Multiplikator, den die Börse dem Kontrakt zuweist. Die Aktienmenge zur Nachbildung richtet sich nach diesem Betrag.
- Im Nominalwert-Ansatz, dem ältesten Verfahren zur Quantifizierung des Risikos eines Portfolios, ist das Risiko die Summe der Nominalwerte der einzelnen Wertpapiere, wobei jeder Nominalwert mit einem Faktor für die Risikoeinschätzung der breiten Assetklasse gewichtet sein kann.

## Kernaussagen

- Bei physischen Waren ist der Nominalwert die Zahl der bei Fälligkeit zu liefernden Einheiten mal dem Stückpreis. 1.000 Einheiten zu 75 Dollar ergeben einen Nominalwert von 75.000 Dollar.
- Ist die physische Lieferung unpraktisch, etwa bei einem Aktienindex, weil alle Aktien im richtigen Verhältnis und teils als Bruchstücke geliefert werden müssten, ist der Nominalwert der Kassepreis des Index oder Instruments mal dem Point Value. Ein Index bei 825,00 mit einem Point Value von 200 Dollar hat einen Nominalwert von 165.000 Dollar.
- Die Börse setzt den Point Value so, dass der Nominalwert als handelbar gilt. Ist er zu hoch, kann der Kontrakt für die meisten Teilnehmer zu riskant sein. Ist er zu niedrig, können die Transaktionskosten untragbar werden, weil für das gewünschte Ergebnis sehr viele Kontrakte gehandelt werden müssen.
- Eine Preisänderung wirkt auf den vollen Nominalwert. Steigt der Preis im Beispiel von 75 auf 80 Dollar, beträgt die Variation 5 mal 1.000, also 5.000 Dollar, die die Börse vom Verkäufer auf den Käufer überträgt.
- Beispiel: kapitalisierungsgewichteter Index mit Divisor 68.000 notiert bei 100,00, der Multiplikator ist 1.000 Dollar je Punkt. Der Notional Value ist 100,00 × 1.000 Dollar = 100.000 Dollar.
- Ein preisgewichteter Index wird durch dieselbe Stückzahl jeder Komponente nachgebildet, weil das Gewicht proportional zum Kurs ist. Bei 100.000 Dollar sind das je etwa 667 Aktien von A zu 80, B zu 20 und C zu 50. Beim kapitalisierungsgewichteten Index sind es etwa 147 A, 2.941 B und 588 C. Beide Bestände ergeben etwa 100.000 Dollar.
- Nachzubilden ist der Future, nicht der Kassaindex. Ohne Dividenden steigt der Future je Indexpunkt um 1 + r × t, sodass der Aktienbestand den Notional der reinen Indexnachbildung um diesen Faktor übersteigt.
- Bei vier Monaten und 6 Prozent Zins ist der Faktor 1,02: aus 147, 2.941 und 588 Aktien werden etwa 150, 3.000 und 600. Nach einem Monat, noch drei Monate Laufzeit, ist der Faktor 1,015 und der Bestand etwa 149, 2.985 und 597.
- Bei langfristigen Futures in einem hohen Zinsumfeld liegt der nötige Aktien-Notional deutlich über der Futures-Position. Nahe dem Verfall oder bei niedrigen Zinsen sind beide fast gleich.
- Gewinn oder Verlust eines Kontrakts auf realisierte Volatilität am Verfall hängt vom Preis des Eröffnungsgeschäfts, vom Nominalbetrag des Geschäfts und vom Verfallswert ab.
- Quotierungen enthalten typischerweise einen Preis in Volatilitätspunkten und eine Volatilitätsexposition als Vega-Nominal. Ein Market Maker, der realisierte Volatilität mit 19,50 bis 20,50 für 10.000 Dollar Vega-Nominal stellt, kauft bei 19,50 Prozent und verkauft bei 20,50 Prozent, und jeder Volatilitätspunkt ist 10.000 Dollar wert.
- Eine Kundenorder, 25.000 Dollar Vega-Nominal bei 30 zu kaufen, ist bereit, 30 Prozent Volatilität zu zahlen, wobei jeder Volatilitätspunkt 25.000 Dollar wert ist.
- Wird in Volatilitätspunkten mit Vega-Nominal quotiert, aber in Varianzpunkten abgerechnet, ist jeder Varianzpunkt laut Konvention das Vega-Nominal geteilt durch das Doppelte des Volatilitätspreises.
- Zahlt der Käufer 20 für 10.000 Dollar Vega-Nominal und wird in Varianzpunkten abgerechnet, ist jeder Varianzpunkt 10.000 geteilt durch (2 mal 20) gleich 250 Dollar wert.
- Overlay-Strategien setzen Derivate mit Bezug auf die unterlegten oder Kernanlagen ein, oft über einen weiteren, unabhängigen Manager. Der Overlay-Manager kann wenig, keine oder negative physische Vermögenswerte halten.
- Traditionelle Renditemethoden mit negativen Vermögenswerten sind dann ungeeignet. In den Nenner gehört der Wert der unterlegten Anlagen oder ihr Nominalwert.
- Ein Aktienindex-Future ist eine Vereinbarung, Barausgleichszahlungen auf Basis der Bewegung eines Aktienindex auszutauschen; physische Assets werden nicht geliefert. Er hat im Portfolio keinen Marktwert, sondern zwei Beine ökonomischen Exposures von jeweils gleichem Wert, eines für den Aktienindex und eines für ökonomisches oder notionelles Cash.
- Der Kauf eines Aktienindex-Futures erzeugt eine lange Aktienposition und eine kurze Cash-Position; der Verkauf erzeugt eine kurze Aktienposition und eine lange Cash-Position. Aktienindex-Futures selbst erzeugen kein Währungs-Exposure.
- Gewinne und Verluste werden täglich im Variation-Margin-Konto realisiert, das ein Vermögenswert des Portfolios bleibt. Ökonomische Exposures und Rendite lassen sich in zwei gleich große notionelle Assets zerlegen, eines long und eines short. Libor auf dem notionellen Cash-Asset erfasst den Zinseffekt; dieses synthetische Einkommen ist Teil der realisierten Rendite im Variation-Margin-Konto.
- Die Allokationseffekte umfassen sowohl die physischen als auch die notionellen Futures-Assets. Ob die Futures mit den Sektoren zusammengefasst oder getrennt ausgewiesen werden, folgt daraus, ob die Sektor-Manager oder der Asset Allocator für die Kontrakte verantwortlich sind.
- Jedes Bein eines Swaps lässt sich durch ein passendes notionelles ökonomisches Asset darstellen; die Differenz beider ist der unrealisierte Gewinn oder Verlust des Kontrakts. Beim Plain-Vanilla-Zinsswap ist der Nominal normalerweise fest, das Festzinsbein steht als notionelles Asset in der Anleihekategorie, das variable Libor-Bein als Cash.
- Aktienindex-Swaps lassen sich ähnlich wie Aktienindex-Futures durch notionelle Assets abbilden, mit dem Unterschied, dass die notionellen Werte nicht identisch sein müssen. Die Differenz sind unrealisierte Verluste und Gewinne, die an jedem Zahlungstermin realisiert werden. Der Nominal kann konstant bleiben oder sich mit dem Aktienindex ändern.
- Beim Standard-Aktienindex-Swap zahlt eine Partei periodisch die Wertänderung eines Aktienindex plus Dividendenrendite auf einen Nominalwert und erhält einen festen oder variablen Zins auf denselben Nominalwert. Fällt der Index, kann der Verkäufer zusätzliche Zahlungen für die negative Wertänderung plus Zinsen erhalten.
- Beim Credit Default Swap sind die notionellen Assets die passenden Sektoren Unternehmensanleihe und Staatsanleihe, laufzeitbereinigt, wenn das zum Entscheidungsprozess passt. Die Prämie ist eine Anzahl Basispunkte per annum auf den Nominalwert des Referenzassets.
- In der Leverage-Formel zählen physische und ökonomische Assets, notionelles Cash bleibt außen vor. Ein Contract for Difference bildet eine virtuelle Position: der Käufer zahlt dem Verkäufer die Wertdifferenz des Referenzassets zwischen heutigem Wert und Kontraktzeitpunkt, bei negativer Differenz zahlt der Verkäufer.
- Für die Attribution mit Optionen ist das ökonomische Exposure über das Delta zu verwenden. Die Option liefert nur einen Teil der Bewertung; der Rest des ökonomischen Werts wird über notionelle Assets ergänzt. Die Grundlagen dafür legt Stannard (1996).
- Im Beispiel Long Call auf Massive Firm Inc. stehen Aktienkurs und Strike bei 100 Dollar, der Optionspreis bei 10 Dollar und das Delta bei 50 Prozent. Am Periodenende notiert die Aktie bei 102 und die Option bei 11. Der ökonomische Wert ist 5.000, der Optionsanfangswert 1.000, der nötige notionelle Cashbestand 4.000.
- Das notionelle Exposure von 4.000 rentiert mit dem Libor von 0,1 Prozent auf 4.004. Zusammen mit der Option, die von 1.000 auf 1.100 und damit um 10,0 Prozent steigt, ergibt das auf 5.000 eine kombinierte Rendite von 2,08 Prozent. Gewichtet mit dem verbleibenden Cash von 5.000 zu 0,1 Prozent entsteht die Portfoliorendite von 1,09 Prozent auf 10.000.
- Delta und Exposure ändern sich laufend. Werden die notionellen Asset-Exposures täglich neu berechnet, lässt sich der Einfluss von Gamma deutlich verringern.
- Equitised Cash zur synthetischen Nachbildung des Underlyings einer Wandelanleihe ist als notionelles Equity und als notionelles negatives Cash in die Attribution aufzunehmen, auch wenn es nicht entlang des Deltas der eingebetteten Option angepasst wird.
- Die Participation Rate einer Wandelanleihe beschreibt im Unterschied zum Delta das Exposure des gesamten Instruments gegenüber Kursänderungen des Underlyings. Weil ein großer Teil der Bewertung aus dem Anleiheelement stammt, ist die Beteiligung am Anstieg typischerweise größer als am Rückgang, im Beispiel 75 Prozent Upside-Capture gegen 65 Prozent Teilnahme am Abwärtspfad.
- Nach den EIPC-Nutzerfragen sind die Attributionseffekte von Derivaten auf das ökonomische Exposure zu stützen, wenn das den Investmententscheidungsprozess zutreffend abbildet.
- Der Einfluss von Derivaten ist wie bei jeder anderen Assetklasse entlang des Entscheidungsprozesses zu rechnen. Es kann unpassend sein, die Wirkung der Derivate für sich allein auszuweisen.
- Als das Kapitel zuerst geschrieben wurde, entsprach ein S&P-Kontrakt etwa 450.000 Dollar Aktien. Der Kontrakt wurde seither um 50 Prozent verkleinert.
- Ein Kontrakt ist eine Einheit eines Rohstoffs oder Futures. Ein Maiskontrakt umfasst 5.000 Bushel.
- Eine Tagesbewegung von 4 Cent im Mais entspricht bei 5.000 Bushel einer Preisvariation von 200 Dollar.
- Ein Goldkontrakt umfasst 100 Unzen, und ein Punkt ist 100 Dollar wert. Bei einer Tagesrange von 3 Dollar hat ein Kontrakt 300 Dollar Tagesvolatilität.
- Im Krypto-Futures-Handel ist die gesteuerte Positionsgröße der gehebelte Nominalwert: an Binance können 100 Dollar bei bis zu 125x eine Position um 11.660 Dollar kontrollieren, etwas weniger wegen der Gebühren.
- 300 Dollar bei 10x und 3.000 Dollar bei 1x sind im Ergebnis dieselbe Position; der Hebel ändert hier den Kapitaleinsatz, nicht den Nominalwert.
- Für eine Position von 1.000 Dollar bei 10x beträgt der eigene Einsatz 100 Dollar und der geliehene Teil 900 Dollar; bei 5x sind mindestens 200 Dollar eigener Einsatz nötig.

## Funktionsweise

- Der Nenner der Rendite überlagerter Anlagen enthält den Nominalwert der überlagerten Anlagen plus den Wert der Overlay-Anlagen einschließlich unrealisierter Gewinne und Verluste. Der Zähler stammt ausschließlich aus den Overlay-Anlagen.

## Voraussetzungen


## Anwendung im Trading

- Die Margin richtet sich nach dem Risiko für die Börse und hängt vom Nominalwert sowie von möglichen Preisschwankungen über die Laufzeit ab. Bei 75.000 Dollar Nominalwert kann die Börse 3.000 Dollar verlangen, die Käufer und Verkäufer sofort hinterlegen.
- Varianten dieses Ansatzes sind weiterhin im standardisierten Ansatz der Baseler Regeln in Gebrauch, etwa beim operationellen Risiko.

## Regeln und Kriterien


## Risiken und Grenzen

- Der Vorteil ist die scheinbare Einfachheit; ökonomisch ist der Ansatz aus mehreren Gründen fehlerhaft.
- Er unterscheidet nicht zwischen Long- und Short-Positionen und kennt kein Netting: eine durch ein gegenläufiges Devisentermingeschäft abgesicherte Fremdwährungsposition zählt als das Doppelte des Risikos der ungesicherten Position.
- Er bildet keinen Diversifikationsnutzen ab; Kredite an m mehr oder weniger unabhängig ausfallende Gesellschaften erscheinen genauso riskant, als wäre der gesamte Betrag an eine Gesellschaft verliehen.
- Bei Derivateportfolios versagt er, weil der Nominalbetrag des Underlyings und der ökonomische Wert der Derivateposition weit auseinanderliegen können.
- Manche Futures-Kontrakte sind trotz hohen Hebels so groß im Nominalwert, dass ein kleines Konto sie nicht handeln kann.

## Beispiele

- Kauft jemand realisierte Volatilität bei 20 Prozent mit 1.000 Dollar je Volatilitätspunkt und beträgt die realisierte Volatilität 23,75 Prozent, ist der Gewinn 1.000 mal (23,75 minus 20,00) gleich 3.750 Dollar. Beträgt sie 18,60 Prozent, ist der Verlust 1.000 mal (18,60 minus 20,00) gleich 1.400 Dollar.
- Bei 250 Dollar je Varianzpunkt und Kaufpreis 20 ist der Verlust bei 19 Prozent realisierter Volatilität 250 mal (361 minus 400) gleich 9.750 Dollar. Bei 23 Prozent ist der Gewinn 250 mal (529 minus 400) gleich 32.250 Dollar. Bei 50 Prozent ist der Gewinn 250 mal (2.500 minus 400) gleich 525.000 Dollar, der Verkäufer verliert denselben Betrag.
- Ein Volatilitäts-Cap von 40, Varianz 1.600, begrenzt Gewinn und Risiko in diesem Beispiel auf 250 mal (1.600 minus 400) gleich 300.000 Dollar.
- Ein Devisentermingeschäft ist die Vereinbarung, einen vorab festgelegten Betrag ausländischer Währung zu einem künftigen Zeitpunkt zu einem vorab festgelegten Kurs zu kaufen oder zu verkaufen.
- Der Nennwert einer ausfallfreien Nullkuponanleihe wird auf eins normiert.
- Der Platin-Future an der NYMEX hat eine Margin von nur 8.100 Dollar und einen Nominalwert von derzeit etwa 100.000 Dollar.
- Eine nicht seltene Tagesbewegung von 6 Prozent in diesem Kontrakt bedeutet einen P&L-Ausschlag von 6.000 Dollar.
- Der E-mini S&P 500, ES, an der CME, die bald mit der NYMEX fusionieren sollte, hat einen Nominalwert von etwa 67.500 Dollar.
- Eine Tagesbewegung von 6 Prozent oder mehr im ES kam in den letzten 15 Jahren nur zweimal vor; die Margin beträgt 4.500 Dollar, 55 Prozent der Platin-Margin.
- Das Prozent-Risiko-Modell sagt nichts über den Wert der Aktien, nur über die Risikoexposure. Bei 10.000 Dollar Risiko je Titel liegt der Positionswert von ATT in Tabelle 12-5 bei 308.125 Dollar.
- Bei demselben Risiko von 10.000 Dollar liegen die Positionswerte bei Lucent bei 350.625 Dollar, bei K-Mart bei 295.000 Dollar, bei Merck bei 499.500 Dollar und bei Dell bei 458.700 Dollar.
- Das 0,5-Prozent-Volatilitätsmodell hat nichts mit dem Wert des Basiswerts zu tun. Es begrenzt auf einer Million Dollar die Exposure auf die laufende Marktvolatilität auf 5.000 Dollar je Position.
- Im Equal-Leverage-Modell mit 3 Prozent des Eigenkapitals je Position wird bei einer Million Dollar keine Position größer als 30.000 Dollar.
- Das sind im Beispiel 1.000 Aktien einer 30-Dollar-Aktie und 300 Aktien einer 100-Dollar-Aktie.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-002-p020-p039|S. 20–39]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 457–476 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-025-p457-p476|S. 457–476]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-003-p039-p058|S. 39–58]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 229–248 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-013-p229-p248|S. 229–248]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 248–267 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-014-p248-p267|S. 248–267]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 267–286 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-015-p267-p286|S. 267–286]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-003-p039-p058|S. 39–58]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
