---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Mikrostruktur"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Dark Pool


## Kurzdefinition

- Dark Pools sind eine Einrichtung, mit der große Institute große Transaktionen verbergen. Die Details werden erst nach dem Abschluss veröffentlicht.
- Dark-Pool-Liquidität entsteht aus institutionellen Orders, die abseits der Börsen zusammengeführt werden, oder aus dem Kreuzen interner Kundenorders des Brokers.
- Diese Orders werden nicht als Bid- und Ask-Quotierungen angezeigt.
- Ein Dark Pool ist ein privater Off-Exchange-Markt, der institutionelle Investoren zusammenbringt; die Transaktionen werden nicht sofort gemeldet, und das gehandelte Volumen ist erst 24 Stunden später bekannt.

## Kernaussagen

- Eine einzelne Order für einen ganzen Block am Hoch würde den Preis zu weit drücken und den Verkaufsgewinn schmälern.
- Die Alternative ist, die Order in kleinere Blöcke zu teilen oder sie vollständig im Dark Pool zu verstecken.
- Es gibt dabei keine Transparenz, und die wenigsten Trader oder Investoren wissen davon.
- Der Aufstieg von Dark Pools und Hochfrequenzhandel macht den Handel mancher Mean-Reversion-Strategien in den letzten Jahren recht herausfordernd, darunter Interday- und Intraday-Aktienmodelle, ETF-Paare und -Triplets, ETFs gegen ihre Komponentenaktien, Währungspaare sowie Futures-Kalender- und Intermarket-Spreads.
- Die NBBO-Größen von Aktien und ETFs sind sehr klein geworden, unter anderem weil institutionelle Händler Dark Pools oder nicht angezeigte Iceberg-Orders nutzen.
- Weitere Ursachen sind die Zerlegung großer Orders in sehr kleine Child-Orders durch Ausführungsalgorithmen, häufig ersetzte Kleinorders von Hochfrequenzhändlern und die Zurückhaltung der Market Maker, große Größen zu zeigen.
- Dark Liquidity bezeichnete ursprünglich das interne Kreuzen von Geschäften durch große Finanzinstitute. Die Bedeutung wurde seitdem auf jeden Handel ausgedehnt, der nicht direkt sichtbar ist.
- Algorithmen, die das gesamte Geschäft nicht auf einmal dem Markt zeigen, waren früher eher ausgefeilten algorithmischen Hedgefonds vorbehalten und stehen jetzt den meisten institutionellen Händlern zur Verfügung.
- Was zu einem Zeitpunkt im Orderbuch steht, ist unwahrscheinlich die gesamte handelbare Stückzahl. Zu sehen sind nur ruhende Limitorders. Dark Liquidity ist ein zunehmender Grund, warum die Ausführung oft besser ist als das sichtbare Buch.
- Der Handel in nicht zentralisierten US-Aktienmärkten liegt bei ungefähr 35 Prozent, davon entfallen 16 bis 18 Prozent auf Dark Pools; einer Bloomberg-Studie zufolge macht der Dark-Pool-Handel insgesamt bereits über 30 Prozent des gesamten Handelsvolumens aus.
- Der Dark-Pool-Anteil am europäischen Aktienhandel wuchs von 1 Prozent im Jahr 2009 auf 8 Prozent im Jahr 2016.
- Große Institute gehen dorthin, weil sie am öffentlichen Markt schwer eine Gegenpartei finden, möglicherweise einen schlechteren Preis bekommen und Front Running durch Hochfrequenzalgorithmen ausgesetzt sind.
- Im Dark Pool vermeiden sie diesen negativen Einfluss und erhalten bessere Kommissionen, weil sie die Gebühren der öffentlichen Märkte sparen.
- Entgegen einer verbreiteten Ansicht sind Dark Pools stark reguliert: Ihre Eigentümer sind bei SEC und FINRA registriert und unterliegen regelmäßigen Audits und Prüfungen ähnlich einem öffentlichen Markt.
- Neben privaten Instituten betreiben öffentliche Börsen eigene Dark Pools, darunter die NYSE, die meistgehandelte und liquideste Börse der Welt.
- Die CME, der Markt mit der weltweit größten Zahl an Options- und Terminkontrakten, bietet diesen undurchsichtigen Handel über Block Trades an.
- Die Aktivität in Dark Pools spielt eine wichtige Rolle für die Intraday-Renditen und die damit verbundene Unsicherheit und hat damit mikrostrukturelle Folgen.
- In einem analysierten Asset können sehr bedeutende Transaktionen verborgen stattgefunden haben, und die Absicht des Käufers lässt sich dann nicht einmal einschätzen.
- Diese Geschäfte werden nicht durch Angebot und Nachfrage des öffentlichen Marktes bestimmt und haben keinen unmittelbaren Einfluss auf die Preisbildung.
- Studien sagen, dass die Akteure der öffentlichen Märkte auf den Bericht der im Dark Pool ausgeführten Orders reagieren, sobald er veröffentlicht wird, und die bis dahin gelesene Interaktion erheblich verändern können.
- Wer mehr Tokens handeln will als die üblichen Trader, tut das außerhalb des klassischen Orderbuchs, in Dark Pools, an privaten Börsen oder in alternativen Handelssystemen, ohne den Tokenpreis zu bewegen.
- Im Beispiel läuft der Verkauf eines NFT-Marktplatzes samt Tokens als Wallet-to-Wallet-Transaktion und nicht als Dump ins öffentliche Buch.
- Die Ankündigung eines solchen Verkaufs würde den Preis belasten; die Ankündigung einer Übernahme durch ein größeres Unternehmen mindert den Impact oder dreht ihn in eine bullische Nachricht.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Ausführungsgeschwindigkeit und Zugang zu Dark-Pool-Liquidität gehen in die Transaktionskosten ein. Die Kommission ist manchmal nur ein kleiner Teil.
- Ein besserer Ausführungskurs bei einem großen Broker, wegen eines modernen Ausführungssystems und schnellem Zugang zu tieferen Dark Pools, kann höhere Kommissionen mehr als ausgleichen. Der Vergleich gelingt kaum, ohne gleichzeitig bei mehreren Brokern zu handeln und die tatsächlichen Ausführungskosten zu vergleichen.
- Zugang zu einem tiefen Liquiditätspool gehört zu den geforderten Eigenschaften des Handelskontos.

## Regeln und Kriterien

- Ein Block Trade ist nach der CME eine privat gehandelte Termin-, Options- oder Kombinationstransaktion, die außerhalb der öffentlichen Auktion ausgeführt werden darf; die Teilnahme ist auf Teilnehmer an zulässigen Kontrakten im Sinne des Commodity Exchange Act beschränkt.
- Rule 526 regelt Block Trades an CME, CBOT, NYMEX und COMEX: Sie sind nur in bestimmten Produkten erlaubt, die Mindestgröße variiert nach Produkt, Transaktionsart und Ausführungszeit, und sie dürfen jederzeit zu einem fairen und angemessenen Preis ausgeführt werden.

## Risiken und Grenzen

- Für die praktische Analyse ändert das wenig, weil sich daran nichts ändern lässt. Es schränkt aber die Aussage ein, Volumen sei die einzige Aktivität, die sich nicht verbergen lässt.

## Beispiele

- Alternative Handelssysteme mit Dark-Pool-Liquidität sind Liquidnet und Posit von ITG. Ein Broker kann einen oder mehrere solcher Anbieter nutzen, nur sein internes Crossing-Netz, oder gar kein alternatives Handelssystem.
- Die Engine Sigma X der Plattform REDIPlus von Goldman Sachs leitet Orders ins interne Crossing-Netz und an externe Liquiditätsanbieter. Der Ausführungskurs verbessert sich damit oft um mehr als ein paar Cent je Aktie gegenüber Interactive Brokers, genug, um die höheren Kommissionen auszugleichen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- A Complete Guide to Volume Price Analysis.pdf, S. 58–77 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-004-p058-p077|S. 58–77]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 115–134 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-007-p115-p134|S. 115–134]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
