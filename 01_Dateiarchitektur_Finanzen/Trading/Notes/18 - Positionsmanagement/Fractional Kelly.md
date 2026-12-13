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
aktualisiert: 2026-12-13
---

# Fractional Kelly


## Kurzdefinition

- Half-Kelly ist der halbe von der Kelly-Formel empfohlene Hebel, den viele Händler routinemäßig einsetzen.

## Kernaussagen

- Ein überschätzter Mittelwert oder eine unterschätzte Varianz überschätzt den optimalen Hebel und kann bei ausreichender Höhe zum Ruin führen, also das Eigenkapital auf null bringen.
- Ein unterschätzter Hebel bewirkt nur eine untermaximale zusammengesetzte Wachstumsrate; viele Händler ziehen das vor.
- Der Kelly-Hebel wird am besten als Obergrenze gesehen und nicht als Hebel, der benutzt werden muss.
- Die Key Points empfehlen den Half-Kelly-Hebel, wenn das Ziel die Maximierung des langfristigen Nettovermögens ist.
- Wegen unsicherer Parameterschätzung und weil Renditen real nicht gaußsch sind, halbieren Händler den empfohlenen Hebel. Das heißt Half-Kelly-Betting.
- Half-Kelly verkleinert die Verkäufe, die das ständige Rebalancing auf die Kelly-Gewichte erzwingt, einschließlich des Realisierens von Verlusten. Die meisten Händler ziehen das vor.
- Selbst Half-Kelly kann zu aggressiv sein, weil die Kelly-Formel in stetigen Märkten eine Gauß-Verteilung voraussetzt und große Verluste viel häufiger auftreten, als die Glockenkurve erlaubt.
- Der eingesetzte Hebel ist immer der kleinere aus Half-Kelly und dem Höchsthebel, den der schlimmste historische Einperiodenverlust bei gegebenem erträglichem Einperioden-Drawdown noch zulässt.
- Auf einem Retail-Konto ist der Gesamt-Hebel auf 2 bei Overnight-Positionen oder 4 bei reinem Intraday-Handel begrenzt. Jedes fi wird dann mit demselben Faktor l geteilt durch die Summe der Beträge aller fi gekürzt. Gegenläufige Positionen, die jeweils mit T-Bills ausgeglichen sind, können einen höheren Hebel erlauben, als diese Formel anzeigt.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Oft liegt der Kelly-Hebel aus Backtest oder kurzem Walk-forward weit über dem vom Broker erlaubten Höchsthebel.
- Manchmal hätte der Kelly-Hebel schon im Backtest bankrott gemacht, weil die Renditen nicht gaußisch sind und der maximale Drawdown minus 1 beträgt.
- Die dreifach gehebelten ETFs BGU und TNA von Direxion liegen über dem Kelly-Hebel von etwa 1,8 der Russell-1000- und Russell-2000-Indizes; ihr Nettoinventarwert kann auf null gehen, und Kaufen-und-Halten ist ungeeignet, wie der Sponsor selbst einräumt.

## Beispiele

- Beim S&P 500 ist der größte historische Tagesverlust etwa 20,47 Prozent am 19. Oktober 1987. Bei höchstens 20 Prozent erträglichem Tages-Drawdown auf das Eigenkapital ist der Höchsthebel etwa 1, Half-Kelly dagegen 1,26. Half-Kelly hätte Black Monday nicht überstanden.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]

## Verwandte Themen
