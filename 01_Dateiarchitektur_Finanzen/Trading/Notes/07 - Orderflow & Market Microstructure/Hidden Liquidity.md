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

# Hidden Liquidity


## Kurzdefinition

- Dark-Pool-Orders werden nicht als Bid und Ask angezeigt. Sie entstehen aus institutionellen Orders abseits der Börsen oder aus dem internen Kreuzen von Kundenorders.
- Hidden Orders sind Limit-Orders, die nicht ins Orderbuch gestellt werden.

## Kernaussagen

- Große Institute verbergen große Transaktionen in Dark Pools. Die Einzelheiten werden erst veröffentlicht, wenn der Handel abgeschlossen ist.
- Eine Blockorder am Stück würde den Preis zu weit bewegen. Sie wird deshalb gestückelt oder im Dark Pool vollständig versteckt.
- Für den Beobachter gibt es dabei keine Transparenz.
- Was zu einem Zeitpunkt im Orderbuch sichtbar ist, ist unwahrscheinlich die gesamte Stückzahl, die sich handeln ließe. Zu sehen sind nur ruhende Limitorders.
- Dark Liquidity meinte ursprünglich das interne Kreuzen großer Institute und umfasst inzwischen jeden Handel, der nicht direkt sichtbar ist. Algorithmen, die das ganze Geschäft nicht auf einmal zeigen, sind nicht mehr auf ausgefeilte algorithmische Hedgefonds beschränkt.
- Eine Iceberg-Order zeigt immer nur die Spitze. Der größere Teil bleibt verborgen. Deshalb ist die Ausführung oft besser als das sichtbare Buch, etwa beim Kauf von 1.000 Merrill-Lynch-Aktien, der im Buch einen Schnitt von 75,475 Dollar ergäbe.
- Ähnlich der Heisenbergschen Unschärfe verändert die eigene Interaktion den Markt. Der Blick auf den aktuellen Markt genügt nicht, um den Market Impact zu schätzen.
- In einem Dark Pool wird das gehandelte Volumen erst 24 Stunden später bekannt, weil die Transaktionen nicht sofort gemeldet werden.
- Sehr bedeutende Transaktionen können verborgen stattfinden, und die Absicht des Käufers lässt sich dann nicht einschätzen.
- Diese Geschäfte werden nicht durch Angebot und Nachfrage des öffentlichen Marktes bestimmt und haben keinen unmittelbaren Einfluss auf die Preisbildung.
- Sobald der Bericht veröffentlicht wird, können die Akteure der öffentlichen Märkte darauf reagieren und die bis dahin gelesene Interaktion erheblich verändern.
- In nicht zentralisierten Märkten gibt es so viele Orderbücher wie Market Maker, und von der Markttiefe ist nur der Preis von BID und ASK sichtbar.
- Die im Orderbuch sichtbare Liquidität ist nie die Liquidität, die auf diesen Niveaus tatsächlich liegt; sichtbar sind nur Limit-Orders.
- Market-Orders sind nirgends zu sehen, weil sie aus einer Initiative entstehen und sofort ausgeführt werden; Stop-Orders werden ebenfalls nicht angezeigt, weil sie bei Erreichen des Preises zur Market-Order werden.
- Auch bestimmte erweiterte Orderanweisungen erscheinen nicht im Buch, sodass nur ein nicht sehr hoher Prozentsatz aller wartenden Orders analysiert wird.
- Wartende Orders können bis zur Ausführung jederzeit von dem entfernt werden, der sie gelegt hat.
- Spoofing legt riesige Kontraktmengen in BID und ASK, ohne sie ausführen zu wollen, und löscht sie, kurz bevor der Preis das Niveau erreicht.
- Eine Iceberg-Order zerlegt eine große Limit-Order in kleinere Teile, damit die wirkliche Größe verborgen bleibt, und legt nach der Füllung des sichtbaren Teils schnell nach.
- Die meiste Orderbuch-Software hat nur Level II und zeigt in den meisten Märkten nur zehn Liquiditätsebenen über und unter dem aktuellen Preis; dahinter liegt weitere Liquidität, sichtbar vor allem für Liquiditätsprovider mit Level III.
- Eine Iceberg-Order zeigt bei einer sehr großen Summe nur eine kleinere Limit-Order und legt nach jeder Ausführung erneut eine Limit-Order desselben Werts, damit der Markt nicht bewegt wird.
- Eine Wallet-to-Wallet-Transaktion außerhalb des Buchs, etwa der Verkauf eines NFT-Marktplatzes samt Tokens, bleibt dem öffentlichen Orderbuch verborgen und bewegt den Tokenpreis nicht.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Das ist die im Text selbst genannte Ausnahme von der Aussage, Volumen lasse sich als einzige Aktivität nicht verbergen.

## Beispiele

- Liquidnet und Posit von ITG stellen solche nicht angezeigte Liquidität bereit. Ein Broker kann sie nutzen, nur intern kreuzen oder auf alternative Handelssysteme verzichten.
- Sigma X leitet an das interne Crossing-Netz und an externe Liquiditätsgeber. Der Ausführungskurs verbessert sich dabei gegenüber Interactive Brokers oft um mehr als ein paar Cent je Aktie.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- A Complete Guide to Volume Price Analysis.pdf, S. 58–77 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-004-p058-p077|S. 58–77]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 115–134 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-007-p115-p134|S. 115–134]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
