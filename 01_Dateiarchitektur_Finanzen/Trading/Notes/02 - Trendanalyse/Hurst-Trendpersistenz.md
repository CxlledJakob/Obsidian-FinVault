---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/02 - Trendanalyse/02 - Trendanalyse|02 - Trendanalyse]]"
weitere_hauptthemen: []
unterthema: "Trendmodelle"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Hurst-Trendpersistenz


## Kurzdefinition

- Der Hurst-Exponent H misst den Grad von Mean Reversion oder Trend einer Logpreisreihe: H gleich 0,5 ist ein geometrischer Random Walk, H größer als 0,5 ist ein Trend, und je näher H an 1 liegt, desto stärker ist der Trend.

## Kernaussagen

- Bei positiver Korrelation aufeinanderfolgender Preisbewegungen ist das Mittel von |z(t+τ) minus z(t)| zum Quadrat proportional zu τ hoch 2H und nicht proportional zu τ. z ist der Logpreis.
- Je weiter H gegen null sinkt, desto stärker ist die Mean Reversion. Auf USD.CAD ist H gleich 0,49, die Reihe ist also schwach mean-reverting und nicht trendend.
- Der Variance-Ratio-Test prüft die Null, dass H wirklich 0,5 ist. Für USD.CAD ist h gleich 0 und pValue gleich 0,367281, ein Random Walk bleibt möglich.
- Stationarität bedeutet hier nicht, dass die Varianz zeitunabhängig und H gleich null ist, sondern nur, dass die Varianz langsamer wächst als bei normaler Diffusion.
- Ein Hurst-Index zwischen 0,5 und 1 bedeutet, dass die Renditereihe persistent ist, also Gedächtnis hat. Persistente positive Renditen oder Überschussrenditen sind für einen Asset Manager wünschenswert.
- Ein Hurst-Index zwischen 0 und 0,5 bedeutet mean-reverting oder antipersistent, der Wert 0,5 eine völlig zufällige Reihe.
- Der Hurst-Index ist H gleich log(m) geteilt durch log(n), wobei m die Spannweite der Renditen geteilt durch die Standardabweichung und n die Zahl der Beobachtungen ist.
- Aktienmärkte haben einen Hurst-Index von etwa 0,7, Nilfluten einen von 0,9, nach Clarkson (2001).
- Lipper Micropal nutzt für das Persistenz-Ranking den Hurst-Index. Für den Kapitalerhalt verwendet Lipper die Summe der negativen Renditen über die kumulierte Periode.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Nach Ehlers kann der Hurst-Koeffizient relativ zur gewählten Eingangslänge Trendmodus (größer als 0,5) und Zyklusmodus (kleiner als 0,5) im Markt abgrenzen.
- Auf Tagesdaten von Dollar General (DG) wird der längerfristige Trend mit Eingangslänge 200 durch einen Hurst-Koeffizienten über 0,5 angezeigt, während er mit Eingangslänge 30 zwischen Persistenz und Antipersistenz schwankt.
- Zyklusperioden kürzer als der Eingabeparameter des Hurst-Indikators erscheinen als antipersistent, längere Zyklusperioden als persistent.

## Regeln und Kriterien


## Risiken und Grenzen

- Nach Ehlers hat der Hurst-Koeffizient keinen prognostischen Wert und daher keinen direkten Nutzen im Trading.
- Das Bild des Hurst-Koeffizienten hängt kritisch von der Datenlänge ab, mit der er berechnet wird.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 71–83 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-007-p071-p083|S. 71–83]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-007-p115-p134|S. 115–134]]

## Verwandte Themen
