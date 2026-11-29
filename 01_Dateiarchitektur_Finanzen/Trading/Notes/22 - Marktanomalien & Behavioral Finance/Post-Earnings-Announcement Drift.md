---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/22 - Marktanomalien & Behavioral Finance/22 - Marktanomalien & Behavioral Finance|22 - Marktanomalien & Behavioral Finance]]"
weitere_hauptthemen: []
unterthema: "Renditeanomalien"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-01
---

# Post-Earnings-Announcement Drift


## Kurzdefinition

- Post-Earnings-Announcement Drift ist das Anhalten der Kursbewegung nach einer Gewinnmeldung in derselben Richtung.

## Kernaussagen

- Von Gewinnmeldungen getriebenes Preismomentum dauerte früher mehrere Tage und hält inzwischen kaum bis zum Börsenschluss.
- Das betrifft vor allem das kürzerfristige nachrichtengetriebene Momentum, das im nächsten Kapitel behandelt wird.
- Die Wirkungsdauer von Momentum wird immer kürzer, je mehr Händler es aufgreifen.
- Als langsame Diffusion von Information verstanden, endet das Momentum früher, wenn mehr Händler die Information schneller und früher lernen.
- Die Haltedauer muss deshalb womöglich ständig verkürzt werden, ohne dass es dafür einen vorhersagbaren Zeitplan gibt.
- Der Effekt ist seit 1968 bekannt, Bernard und Thomas fassen ihn 1989, und er war nach dem Text noch 2011 nicht vollständig wegarbitriert, auch wenn die Dauer kürzer geworden sein kann.
- Die Strategie kauft zur Eröffnung, wenn die Rendite sehr positiv ist, und leerverkauft, wenn sie sehr negativ ist, und schließt am selben Tag.
- Sie braucht weder die Deutung der Meldung als gut oder schlecht noch den Vergleich mit den Analystenerwartungen; der Markt zeigt das über die Rendite.
- Overnight-Halten bringt keine zusätzlichen Gewinne, weil die Overnight-Renditen im Mittel negativ sind.
- Für ein Universum von S&P-500-Aktien beträgt die APR vom 3. Januar 2011 bis 24. April 2012 6,7 Prozent und die Sharpe Ratio 1,5.
- Die Rendite wird durch 30 geteilt, die maximale Zahl von Positionen an einem Tag in diesem Backtest; das enthält einen gewissen Look-ahead-Bias, der begrenzt bleibt, weil die tägliche Höchstzahl der Meldungen recht vorhersagbar ist.
- Weil die Strategie intraday ist, lässt sie sich mindestens vierfach hebeln, was eine annualisierte Durchschnittsrendite nahe 27 Prozent ergibt.
- Viele veröffentlichte Ergebnisse von vor zehn oder zwanzig Jahren zeigten, dass der Drift länger als einen Tag dauerte; das kann ein Beispiel dafür sein, dass die Dauer durch größere Bekanntheit kürzer geworden ist.
- Ob eine noch kürzere Haltedauer bessere Renditen bringt, bleibt zu testen.
- Ein rein technisches Modell derselben Art zieht aus Fusionen und Übernahmen eine APR von etwa 3 Prozent.
- Hafez fand entgegen der üblichen Annahme, dass der Kurs des Übernahmeziels nach der ersten Ankündigung stärker fällt als der des Käufers.
- Die Meldungszeiten für etwa ein Jahr lassen sich für ein durch allsyms gegebenes Universum von earnings.com holen; prevDate und todayDate stehen im Format yyyymmdd, und nur Meldungen nach dem vorigen Schluss und vor der heutigen Eröffnung werden als Auslöser gesetzt.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Auslöser sind nur Meldungen nach 16:00 Uhr ET des vorigen Handelstags und vor 9:30 Uhr ET der Eröffnung.
- Die Meldung gilt als überraschend genug, wenn die Rendite vom vorigen Schluss zum Open mindestens eine halbe 90-Tage-Standardabweichung dieser Rendite beträgt; Short bei höchstens minus einer halben.
- Die Tagesrendite des Tests wird durch 30 geteilt, weil höchstens 30 Positionen an einem Tag vorkamen.

## Risiken und Grenzen

- Die Division durch 30 enthält einen gewissen Look-ahead-Bias, den der Text für nicht schwerwiegend hält, weil die Höchstzahl der Meldungen pro Tag recht vorhersehbar ist.
- Weitere Ereignisse mit möglichem Drift sind Earnings Guidance, Analystenratings und Empfehlungsänderungen, Same-Store-Sales sowie Airline Load Factors; Hafez (2011) untersucht sie umfassend.

## Beispiele

- Im S&P-500-Universum vom 3. Januar 2011 bis 24. April 2012 beträgt die APR 6,7 Prozent und die Sharpe Ratio 1,5.
- Als Intraday-Strategie lässt sie sich mindestens vierfach hebeln und kommt dann auf eine annualisierte Durchschnittsrendite nahe 27 Prozent.
- Ein analoges technisches Modell zieht bei Fusionen und Übernahmen noch etwa 3 Prozent APR.

## Unterschiedliche Quellenpositionen

- Veröffentlichungen von vor zehn oder zwanzig Jahren zeigten einen Drift über mehr als einen Tag; der Text sieht darin ein Beispiel, dass die Dauer durch größere Bekanntheit kürzer wird.
- Ob eine noch kürzere Haltedauer bessere Renditen liefert, bleibt zu testen.
- Hafez findet entgegen verbreiteter Annahme, dass die Aktie des Übernahmeziels nach der ersten Ankündigung stärker fällt als die des Käufers.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 115–134 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-007-p115-p134|S. 115–134]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 134–153 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-008-p134-p153|S. 134–153]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 153–172 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-009-p153-p172|S. 153–172]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
