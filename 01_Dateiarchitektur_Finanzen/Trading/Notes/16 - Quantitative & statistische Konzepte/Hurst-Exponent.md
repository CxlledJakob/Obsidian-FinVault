---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Modelle"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Hurst-Exponent


## Kurzdefinition

- Die Varianz der Logpreisänderung über die Spanne τ wird angenähert durch τ hoch 2H, und H ist der Hurst-Exponent.
- Für einen geometrischen Random Walk ist H gleich 0,5, für eine mean-reverting Reihe ist H kleiner als 0,5, und für eine trendende Reihe ist H größer als 0,5.
- Je weiter H gegen null sinkt, desto stärker ist die Mean Reversion, und je weiter H gegen 1 steigt, desto stärker ist der Trend; H misst also den Grad von Mean Reversion oder Trend.
- Der Hurst-Index einer Renditereihe ist H gleich log(m) geteilt durch log(n), mit m gleich (Maximum der ri minus Minimum der ri) geteilt durch die Standardabweichung und n gleich der Zahl der Beobachtungen.

## Kernaussagen

- Auf den Tageskursen von USD.CAD um 17:00 Uhr ET liefert genhurst(log(y), 2) den Hurst-Exponenten 0,49 und deutet damit nur auf schwache Mean Reversion.
- Wegen der endlichen Stichprobe ist die statistische Signifikanz eines geschätzten H nötig, bevor die Null H gleich 0,5 verworfen wird. Für USD.CAD liefert vratiotest h gleich 0 und pValue gleich 0,367281, die Random-Walk-Null wird also nicht verworfen.
- Für den Zwei-Jahres-Treasury-Future TU beträgt der Hurst-Exponent 0,44.
- Der Variance-Ratio-Test verwirft für TU die Hypothese eines Random Walk nicht.
- Der Widerspruch zu den positiven Lag-Korrelationen löst sich dadurch, dass die Reihe auf verschiedenen Zeitrahmen Momentum und Mean Reversion zeigt.
- Der Variance-Ratio-Test kann die einzelnen Zeitrahmen nicht prüfen, in denen die Korrelationen stärker als im Durchschnitt sind.
- Hurst-Exponent und Variance-Ratio-Test werden mit genhurst und vratiotest berechnet, der Korrelationskoeffizient mit corrcoef.
- Der Hurst-Koeffizient ist ein Weg, die Steigung der Leistungsdichte von Marktdaten zu erfassen; er liegt zwischen 0 und 1 und hängt mit dem Potenzkoeffizienten α des 1/F^α-Spektrums über H = 1 − α/2 zusammen.
- Der Hurst-Koeffizient wird eher geschätzt als berechnet.
- Der Hurst-Koeffizient hängt mit der spektralen Leistungsdichte des Rauschens und mit der fraktalen Dimension zusammen; Ehlers verwendet die Begriffe austauschbar.
- Ein Hurst-Koeffizient zwischen 0,5 und 1 zeigt „persistentes Verhalten“, also langfristige Abhängigkeit; ein Wert zwischen 0 und 0,5 zeigt „antipersistentes Verhalten“.
- Bei einem Wert von 0,5 (echter Random Walk) gibt es keine Korrelation zwischen einem Element und einem künftigen Element.
- Ein Hurst-Index zwischen 0 und 0,5 spricht dafür, dass die Renditereihe eines Portfolio-Managers mean-reverting, also antipersistent, ist. Der Wert 0,5 spricht für eine völlig zufällige Reihe. Ein Wert zwischen 0,5 und 1 spricht für Persistenz, also Gedächtnis in der Renditereihe.
- Persistente positive Renditen oder Überschussrenditen wären für einen Asset Manager eine wünschenswerte Eigenschaft.
- H. E. Hurst entwickelte den Hurst-Index ursprünglich, um die optimale Wasserspeicherung am Nil zu bestimmen. Nilfluten sind extrem persistent mit einem Hurst-Index von 0,9. Aktienmärkte haben einen Hurst-Index von etwa 0,7, nach Clarkson (2001).
- Reine Persistenz in den Renditen eines Traders lässt sich mit dem Hurst-Exponenten messen. Ein Exponent größer als ein halb zeigt Persistenz, einer kleiner als ein halb Antipersistenz oder Mean Reversion.
- Der Hurst-Exponent gilt für statistisch selbstähnliche Datenmengen, deren statistische Eigenschaften konstant sind. Er hängt eng mit der fraktalen Dimension einer Datenmenge und der Chaostheorie zusammen; Sinclair verweist auf Peters (1996) und liegt damit außerhalb des Buchs.
- Die einfache Näherung h gleich ln(R/S) geteilt durch ln(N/2) unterschätzt h, wenn h unter 0,4 liegt. Für kurze Datenreihen, bei denen die Regression unzuverlässig wird, gibt sie trotzdem eine brauchbare Schätzung.
- Wird die Rescaled-Range-Analyse auf Handelsergebnisse angewendet, ist die betrachtete Zeitreihe die Reihe der logarithmischen Renditen.

## Funktionsweise

- Die Varianz ist Var(τ) gleich dem Mittel von |z(t+τ) minus z(t)| zum Quadrat, wobei z der Logpreis log(y) ist und das Mittel über alle t läuft.
- Beim geometrischen Random Walk gilt dieses Mittel proportional zu τ; die Proportionalität wird für großes τ zur Gleichheit und kann für kleines τ von der Geraden abweichen.
- Bei Mean Reversion oder bei positiver Korrelation aufeinanderfolgender Preisbewegungen gilt stattdessen die Proportionalität zu τ hoch 2H.
- Die verallgemeinerte Fassung ist das Mittel von |z(t+τ) minus z(t)| hoch 2q proportional zu τ hoch 2H(q); im Beispiel wird q gleich 2 gesetzt.
- Stationarität bedeutet hier nicht, dass die Varianz zeitunabhängig und H gleich null ist, sondern nur, dass die Varianz langsamer wächst als bei normaler Diffusion.
- Wer langfristiges Trendverhalten ohne festes Zeitfenster prüfen will, berechnet den Hurst-Exponenten zusammen mit dem Variance-Ratio-Test, um die Null eines Random Walk auszuschließen.
- Dieselben Tests, in Kapitel 2 für Mean Reversion beschrieben, dienen hier als Momentum-Tests.
- Im Ehlers-Code ist die Datenlänge die einzige Eingabe (Vorgabe 30, gerade Zahl); die fraktale Dimension wird in den Hurst-Koeffizienten H = 2 − D umgerechnet und anschließend mit einem 20-Bar-SuperSmoother geglättet.
- Die Rescaled-Range-Analyse, oft R/S-Analyse, startet beim fairen Münzwurf: die erwartete Differenz zwischen der Zahl der Köpfe und der Zahl der Zahlen in N Versuchen wächst wie N hoch 1/2. Das ist ein Kennzeichen der Brownschen Bewegung. Allgemein gilt R ungefähr c mal N hoch h, und im Münzwurf ist h gleich 0,5, Gleichung 9.9.
- Hurst (1951) verallgemeinerte den Sonderfall h gleich 0,5.
- Aus der Reihe x tief t wird die kumulierte Abweichung D tief t,N als Summe von k gleich 1 bis t von (x tief k minus M tief N) gebildet. M tief N ist der Mittelwert von x tief t über N Perioden, Gleichung 9.10. Die Spannweite R ist das Maximum von D tief t,N minus das Minimum von D tief t,N, Gleichung 9.11.
- Die reskalierte Spannweite R/S ist diese Spannweite geteilt durch die Standardabweichung der ursprünglichen Beobachtungen. Definiert ist h durch R/S gleich (a mal N) hoch h, Gleichung 9.12.
- Logarithmiert wird ln(R/S) gleich h mal ln(N) plus ln(a), Gleichung 9.13, und das lässt sich durch lineare Regression schätzen. Dafür braucht es ziemlich viele Daten.
- Hurst gab eine einfache Näherung aus einem einzigen Wert, h gleich ln(R/S) geteilt durch ln(N/2), Gleichung 9.14. Sie nimmt an, dass die Konstante a in Gleichung 9.14 gleich ein halb ist.
- Diese Näherung neigt dazu, h zu überschätzen, wenn h über 0,7 liegt.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Der Variance-Ratio-Test prüft die Null, dass H wirklich 0,5 ist, also dass das Varianzverhältnis gleich 1 ist (Lo, 2001).
- Beim vratiotest bedeutet h gleich 1 die Ablehnung der Random-Walk-Hypothese auf dem 90-Prozent-Niveau, und h gleich 0 bedeutet, dass ein Random Walk möglich bleibt; pValue ist die Wahrscheinlichkeit, dass die Null zutrifft.

## Risiken und Grenzen

- Nach Ehlers hat der Hurst-Koeffizient keine direkte praktische Anwendung im Trading, weil er eine Schätzung ist und keinen prognostischen Wert hat; er spiegelt nur die allgemeine Marktstruktur.
- Das Ergebnis hängt von den eigenen Annahmen ab; der Hurst-Koeffizient ändert sich dramatisch mit der Länge der Daten, die für die Schätzung genutzt werden.
- Die Ergebnisse hängen kritisch von der gewählten Eingangsdatenlänge ab.

## Beispiele

- Für USD.CAD liefert genhurst den Wert H gleich 0,49 und damit eine schwach mean-reverting Reihe.
- Für dieselben Logpreise von USD.CAD liefert der Variance-Ratio-Test h gleich 0 und pValue gleich 0,367281, also etwa 37 Prozent Wahrscheinlichkeit für einen Random Walk, und die Null wird nicht verworfen.
- Für den Zwei-Jahres-Treasury-Future TU beträgt der Hurst-Exponent 0,44, und der Variance-Ratio-Test verwirft die Random-Walk-Hypothese nicht.
- Der Widerspruch zu den Korrelationstests löst sich dadurch, dass dieselbe Reihe auf verschiedenen Zeitebenen Momentum und Mean Reversion zeigt; der Variance-Ratio-Test kann die einzelnen Ebenen, auf denen die Korrelation überdurchschnittlich ist, nicht prüfen.
- Auf etwa einem Jahr Tagesdaten von Dollar General (DG) schwankt der Hurst-Koeffizient mit Eingangslänge 30 zwischen Persistenz und Antipersistenz; mit Eingangslänge 200 spiegelt sich der Aufwärtstrend in einem Anstieg über 0,5.
- Auf einer theoretischen Sinuswelle, deren Periode von 10 auf 40 Bars steigt, zeigt der Indikator mit Eingabe 20 Zyklen kürzer als die Eingabe als antipersistent und längere Zyklen als persistent; die Periodizität im persistenten Fall entsteht, weil Hochs und Tiefs der Wellenform die Boxen der fraktalen Dimension füllen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 151–170 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-011-p151-p170|S. 151–170]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-011-p144-p163|S. 144–163]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-007-p115-p134|S. 115–134]]
- Cycle Analytics for Traders (Advanced Technical Trading -- Ehlers, John F_ -- 10_1002_9781118728611, 2013 nov 18 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118728611 -- 1af2315757f5680b2f83029a006fd7ab -- Anna’s .pdf, S. 71–83 → [[Trading/Pilot/blocks/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f/cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f-block-007-p071-p083|S. 71–83]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-007-p115-p134|S. 115–134]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 176–195 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-014-p176-p195|S. 176–195]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 195–198 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-015-p195-p198|S. 195–198]]

## Verwandte Themen

- Eine klare mathematische Darstellung von ADF- und Variance-Ratio-Test steht in den Kursnotizen von Walter Beckert (Beckert, 2011).
