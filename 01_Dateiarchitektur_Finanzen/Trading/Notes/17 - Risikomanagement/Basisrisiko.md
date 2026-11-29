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
aktualisiert: 2026-11-01
---

# Basisrisiko


## Kurzdefinition


## Kernaussagen

- Futures verschiedener Fälligkeit haben verschiedene Preise. Selbst bei unverändertem Spot bleibt eine Rendite, weil alle Preise zum Spot konvergieren müssen. Das ist die Rollrendite, auch ohne tatsächliches Rollen in den nächsten Kontrakt.
- Die Gesamtrendite zerlegt sich in Spot-Rendite und Rollrendite. Im Modell ist F(t, T) = S(t) mal exp(γ(t − T)). Mit einem Spot S(t) = c mal e hoch αt ist die Gesamtrendite α plus γ.
- Backwardation heißt, nahe Kontrakte sind teurer als ferne, und die Rollrendite ist positiv. Contango heißt das Umgekehrte, und die Rollrendite ist negativ.
- Das Log-Marktwert-Signal eines Kalenderspreads, long der ferne und short der nahe Kontrakt, ist γ mal (T1 − T2) mit T2 größer als T1 und hängt im Modell nicht vom Spot ab, nur von der Rollrendite. Bei großem Abstand muss diese einfache Formel nicht gelten.
- Eine Produzenten-ETF kointegriert gewöhnlich mit dem Spot, wegen der Rollrendite aber nicht notwendig mit dem Future derselben Ware.
- Die Zeichnung mit geraden Log-Preisen ist nur eine Eselsbrücke: reale Log-Futures sind nicht linear in der Zeit, Kontrakte können sich vor dem Verfall schneiden, und der Spot zum Verfall ist nicht konstant.
- Futures-Renditen bestehen aus zwei Komponenten, der Spot-Rendite und der Rollrendite.
- Backwardation bedeutet positive Rollrendite, und ferne Kontrakte sind billiger als nahe Kontrakte; Contango bedeutet negative Rollrendite, und ferne Kontrakte sind teurer als nahe.
- Wegen der Rollrendite erzeugt Mean Reversion des Spotpreises nicht notwendig Mean Reversion des Futurespreises.
- Mean Reversion von Futures-Kalenderspreads gehandelter Basiswerte hängt von der Mean Reversion der Rollrenditen ab.
- Gleichung 5.7 gilt nur für einen Future, dessen Basiswert gehandelt wird; VIX ist keiner, und die Log-Preise der VX-Futures gegen die Restlaufzeit liegen nicht auf einer Geraden.
- Die 3:2:1-Hedge-Ratios des Crack Spreads folgen daraus, dass drei Barrel CL ungefähr zwei Barrel RB und ein Barrel Heizöl ergeben; das gilt nicht für alle Raffinerien.
- CL und BZ im Verhältnis 1:1 sind trotz verwandter Rohöle weit von stationär entfernt, weil BZ CL anhaltend geschlagen hat.
- Als wahrscheinliche Ursachen dieser Divergenz nennt der Text die steigende US-Ölproduktion, den Pipeline-Engpass in Cushing, Oklahoma, und das Embargo gegen iranisches Öl 2012, das Europa und damit BZ stärker traf als die USA.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-011-p191-p210|S. 191–210]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-012-p210-p229|S. 210–229]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 58–77 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-004-p058-p077|S. 58–77]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 115–134 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-007-p115-p134|S. 115–134]]

## Verwandte Themen
