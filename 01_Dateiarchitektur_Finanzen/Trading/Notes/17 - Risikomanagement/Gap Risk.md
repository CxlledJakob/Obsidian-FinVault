---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Risikomessung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-01
---

# Gap Risk


## Kurzdefinition

- Gap Risk ist eine der größten Gefahren beim Bemessen von Positionen. Der Preis eines Assets ändert sich, ohne dass dazwischen gehandelt wird.

## Kernaussagen

- CPPI und der Stop-Loss können einen großen Drawdown über das Overnight-Gap oder bei ausgesetztem Handel nicht verhindern.
- Käufe von Out-of-the-Money-Optionen vor einem erwarteten Marktschluss können einen Teil dieses Risikos beseitigen.
- Ein Stop-Loss hält den unrealisierten Gewinn und Verlust nur dann im selbst gesetzten Limit, wenn der Markt offen ist, solange die Position gehalten wird.
- Das Aneinanderhängen der Front-Month-Preise erzeugt vom letzten Tag vor dem Rollover zum Rollover-Tag oft eine erhebliche Preislücke und damit im Backtest eine falsche Rendite oder einen falschen P&L.

## Funktionsweise

- Die Preis-Rückanpassung addiert q(T+1) minus p(T+1) zu jedem Preis am oder vor T, sodass die Änderung von T nach T+1 gleich p(T+1) minus p(T) ist; die Rendite auf der angepassten Reihe ist dann (p(T+1) minus p(T)) geteilt durch (p(T) plus q(T+1) minus p(T+1)) und nicht durch p(T).
- Die Rendite-Rückanpassung multipliziert jeden Preis am oder vor T mit q(T+1)/p(T+1) und macht damit die Rendite richtig und den P&L falsch.

## Voraussetzungen

- Wirksam ist er ohne Overnight-Positionen oder in Währungen und manchen Futures, deren elektronischer Markt außer an Wochenenden und Feiertagen immer offen ist.

## Anwendung im Trading

- Devisen werden zumindest fünf Tage die Woche von Sonntag 17:00 Uhr ET bis Freitag 17:00 Uhr ET gehandelt, ET als EDT oder EST, also GMT minus 4 oder GMT minus 5; deshalb lassen sich Stops dort sinnvoll einsetzen.

## Regeln und Kriterien


## Risiken und Grenzen

- Ist ein Markt lange geschlossen, sind Stop-Losses nutzlos, weil der Markt bei der Wiedereröffnung nach oben oder unten gappen kann.
- Gapt der Preis bei der Wiedereröffnung, kann der Stop zu einem viel schlechteren Preis ausgeführt werden, als der maximal erlaubte Verlust vorschreibt.
- Optionskäufe, die dieses Risiko beseitigen, können teuer sein und lohnen nur für erwartete Marktschließungen.
- Preis-Rückanpassung kann in der fernen Vergangenheit negative Preise erzeugen; ein additives Konstanten-Offset auf alle Preise verhindert das, erschwert aber die Renditerechnung.
- In extremen Umständen ist ein Stop-Loss auch bei geöffnetem Markt nutzlos, wenn alle Liquiditätsanbieter ihre Liquidität gleichzeitig zurückziehen.
- Beim Flash Crash am 6. Mai 2010 mussten Market Maker in Zeiten von Marktstress nur ein Gebot von 0,01 US-Dollar halten, die sogenannte Stub Quote (Arnuk und Saluzzi, 2012).
- Eine Verkaufs-Stop-Order auf Accenture, ein Unternehmen mit einem Umsatz von mehreren Milliarden US-Dollar, wurde an diesem Tag zu 0,01 US-Dollar je Aktie ausgeführt.
- Stops sind dem Gap Risk ausgesetzt und können das Abwärtsrisiko trotzdem begrenzen.
- Der Markt steigt und fällt nicht immer geordnet. Es gibt Tage, an denen die Eröffnungskurse vieler Aktien mehrere Punkte über oder unter dem Vortagsschluss liegen.
- Bei einer solchen Gap-Eröffnung können Portfolio-Versicherer die Futures möglicherweise nicht so verkaufen oder zurückkaufen, wie es die Formel vorschreibt.

## Beispiele

- Wer Positionen über das Wochenende hält und den Euro Stoxx 50 short ist, kann einen Short nicht decken, wenn die EZB am Wochenende zusagt, die Schulden Italiens und Spaniens zu monetarisieren. Der Index würde am Montag stark eröffnen, möglicherweise außerhalb des Stops.
- Am Samstag, dem 16. März 2013, vereinbarten Eurogruppe, EZB und IWF Hilfe für Zypern zur Rekapitalisierung der Banken. Zypern stimmte einer einmaligen Abgabe von 10 Prozent auf Einlagen zu. Die Vereinbarung wurde später geändert.
- Wer über dieses Wochenende den Euro Stoxx long war, sah am Montag eine sofortige Eröffnungslücke von 2,3 Prozent nach unten. Abbildung 2.2 zeigt den 15. bis 18. März 2013.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 58–77 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-004-p058-p077|S. 58–77]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]

## Verwandte Themen
