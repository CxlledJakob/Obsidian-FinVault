---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Stress Test


## Kurzdefinition


## Kernaussagen

- Hat das Modell im Backtest frühere Stressphasen überstanden, gibt es nach der Erfahrung des Autors keinen Grund, den Hebel vor einer kommenden Krise zu senken.
- Besser ist ein von Anfang an konservativerer Hebel in guten Zeiten als eine Senkung in schlechten, weil die unbekannten Unbekannten schaden und das Modell vor ihnen nicht abgeschaltet werden kann.
- Ein Stresstest soll über das VaR hinausgehen und die möglichen Worst-Case-Szenarien finden. Der Text nennt zwei brauchbare Wege.
- Der erste Weg backtestet den eigenen Gewinn und Verlust über die letzten 500 Handelstage. Bei etwa 252 Handelstagen im Jahr sind das rund zwei Jahre.
- Die Tage werden vom besten zum schlechtesten sortiert. Angesehen werden der Durchschnitt der fünf schlechtesten Tage, also das schlechteste eine Prozent aller Tage, und der schlechteste Tag. Diese Zahl liegt über dem VaR.
- So wird sichtbar, was in Bewegungen von drei Standardabweichungen oder in Tail-Ereignissen verloren werden kann.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Für die VaR-Berechnung nennt der Text als interessierende Wahrscheinlichkeit p = 0,01 im Risikomanagement und p = 0,001 im Stresstest.

## Risiken und Grenzen

- In langen Phasen niedriger Volatilität ist noch mehr Vorsicht nötig. Waren die letzten 500 Handelstage vergleichsweise zahm, zeigen selbst die fünf schlechtesten Tage und der schlechteste Tag nicht, wie viel verloren werden kann.
- Dann wird der Gewinn und Verlust des Portfolios an extremen Tagen angesehen, etwa am Crash im Oktober 1987, am Japan-Erdbeben 2011 und an der Herabstufung der USA. So werden Minen sichtbar, die im VaR oder im Stresstest einer ruhigen Phase fehlen.

## Beispiele

- Tabelle 2.1 nennt als Stresstage den 6. Oktober 1973, Beginn des Jom-Kippur-Kriegs und der Ölkrise 1973, den 19. Oktober 1987, Black Monday, den 2. August 1990, Beginn des Golfkriegs, den 22. Dezember 1994, Peso-Krise und Aufgabe des Zielbandes, den 2. Juli 1997, Asienkrise und Abwertung des thailändischen Baht, und den 17. August 1998, russischer Default und Abwertung des Rubel.
- Weitere Tage derselben Tabelle sind der 23. September 1998, LTCM, der 23. Dezember 2001, Argentinien fällt auf 132 Milliarden Dollar aus, der 19. März 2003, Einmarsch in den Irak, der 29. September 2006, Kollaps von Amaranth, und der 17. März 2008, JPMorgan Chase bietet 2 Dollar für Bear Stearns.
- Die Tabelle nennt außerdem den 15. September 2008, Lehman-Pleite, den 6. Mai 2010, Flash Crash, den 11. März 2011, Japan-Erdbeben, den 18. März 2011, koordinierter G7-Verkauf des Yen, und den 5. August 2011, S&P stuft die Bonität der USA herab.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]

## Verwandte Themen
