---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/02 - Trendanalyse/02 - Trendanalyse|02 - Trendanalyse]]"
weitere_hauptthemen: []
unterthema: "Trendmodelle"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-17
---

# Moving-Average-Struktur


## Kurzdefinition


## Kernaussagen

- Die Kreuzung zweier gleitender Durchschnitte wird durch zwei Parameter bestimmt, die Rückblickfenster des kurzen und des langen Durchschnitts.
- Ein Kaufsignal entsteht, wenn der kurze Durchschnitt den längeren nach oben kreuzt, ein Verkaufssignal, wenn er ihn nach unten kreuzt.
- Die größte Zahl solcher Regeln ist das Produkt aus der Zahl der geprüften Kurzfristwerte und der Zahl der geprüften Langfristwerte; alle Kombinationen zu prüfen heißt erschöpfende Suche oder rohe Gewalt.
- Gleitende-Durchschnitts-Bänder sind neben Kanalausbrüchen eine weitere Form in der Kategorie der Trendfolgeregeln.
- Wird eine Crossover-Regel aus zwei gleitenden Durchschnitten optimiert, ist jede getestete Regel dieselbe außer den Parameterwerten, also der Zahl der Tage für den kurzfristigen und den langfristigen Durchschnitt.
- Die Regel mit 26 und 55 Tagen erzeugt Renditen, die mit der Regel mit 27 und 55 Tagen hoch korreliert sind.

## Funktionsweise

- Ein kurzer und ein langer gleitender Durchschnitt ergeben vier Zustände, Tabelle 2.3. Trend: beide positiv. Trendwende: kurz negativ, lang positiv. Neuer Trend: kurz positiv, lang negativ. Countertrend: beide negativ.
- Ausgangspunkt ist die Position des Traders. Ist er long, während beide Durchschnitte negativ sind, ist er counter-trend. Ist er short, während beide positiv sind, ist er ebenfalls counter-trend.
- Wer im Countertrend short ist, zählt als long den Trend. Dafür werden die Vorzeichen von Tabelle 2.3 umgedreht.
- Eine Trendwende liegt vor, wenn der kurze Durchschnitt negativ zu drehen beginnt. Ein neuer Trend liegt vor, wenn der kurze Durchschnitt im Countertrend positiv dreht, und das kann auch ein False Breakout sein.
- Ein gewichteter gleitender Durchschnitt gewichtet die Daten nach vorn. Ein einfacher behandelt alle Daten gleich. Ein exponentieller gewichtet die Daten ebenfalls nach vorn.
- Ein zentrierter gleitender Durchschnitt bildet Trendwechsel genauer ab und löst Signale weniger rechtzeitig aus. Ein nicht zentrierter löst Kauf- und Verkaufssignale aus, wenn der Preis ihn kreuzt.
- Je kürzer die Zeitspanne, desto größer die Empfindlichkeit. Je länger die Zeitspanne, desto bedeutsamer das Signal.
- Richtungswechsel eines gleitenden Durchschnitts sind bedeutsamer als Kreuzungen und weniger rechtzeitig.
- Ein gleitender Durchschnitt filtert alle Schwankungen heraus, die gleich lang oder kürzer sind als seine Zeitspanne.
- Zwei geeignet gewählte gleitende Durchschnitte, einer vom anderen subtrahiert, isolieren eine einzelne Welle, ohne dass längere oder kürzere Wellen die Lesart stören.
- Die Richtung der Welle, die länger ist als die untersuchte, setzt den Trend; ist dieser Trend aufwärts, kommen die Zyklusgipfel spät, ist er abwärts, kommen sie früh.
- Gleitende Durchschnitte sollen um die Hälfte ihrer Zeitspanne zurückgesetzt gezeichnet werden: der Mittelpunkt eines 200-Tage-Durchschnitts der Dow Jones Industrials liegt bei 100 Tagen, der letzte Punkt gehört 100 Tage zurück auf den Chart.
- Gleitende Durchschnitte hinken dem Markt hinterher; ihre Platzierung auf der aktuellen Zeit in den meisten Aktiencharts ist theoretisch falsch.
- Gleitende Durchschnitte auf Aktiencharts sind Projektionen des künftigen Trends und sind ähnlich zu lesen wie einfache Trendlinien.
- Ein gleitender Durchschnitt glättet Preisschwankungen, um den zugrunde liegenden Richtungstrend zu zeigen.
- Ein typisches System ist ein Crossover-Oszillator aus zwei gleitenden Durchschnitten oder aus Preis und einem Durchschnitt. Ein- und Ausstieg liegen dort, wo ein Indikator den anderen kreuzt. Ein Beispiel ist Donchians 5-Tage- gegen den 20-Tage-Durchschnitt.
- Durch Systemtests lässt sich die Länge der Durchschnitte an das Preisverhalten jedes Marktes anpassen, um die Kreuzungen zu finden, die die Wendungen erfassen und den Lag verringern.
- Weitere Glättung neben den Durchschnitten sind Preisfilter oder Sensitivitätsbänder um die Durchschnitte und ein dritter Durchschnitt. Beides gehörte zur ursprünglichen Architektur von ProfitTaker. Verbreitet sind auch Bollinger-Bänder und die Kombination aus 4-, 9- und 18-Tage-Durchschnitt.
- Verschobene Durchschnitte kommen dem gewünschten vorauseilenden Indikator am nächsten, nehmen aber an, der künftige Durchschnittswert sei identisch mit dem heute berechneten. Das ist unter realen Handelsbedingungen eine höchst unrealistische Annahme.
- Durchschnitte vorherzusagen behält ihren Glättungsnutzen und beseitigt ihren Lag vollständig.
- VantagePoint besteht aus fünf getrennten Netzen. Das vierte sagt, was ein 5-Tage-Durchschnitt der Schlüsse in 2 Tagen sein wird. Das fünfte sagt, was ein 10-Tage-Durchschnitt der Schlüsse in 4 Tagen sein wird. Die Durchschnittsprognosen bestimmen die Trendrichtung. Trends werden vorhergesagt, indem Durchschnitte bis zu 4 Tage im Voraus prognostiziert werden.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Dreht der kurze Durchschnitt negativ, kann ein Ausstieg oder eine kleinere Positionsgröße die Performance verbessern.
- Wer sich als Trendtrader sieht, soll so viele Tage wie möglich long im Trend sein und kann 75 bis 80 Prozent der Zeit dort liegen. Der Text sagt, der Trend sei der Freund.
- Unter sonst gleichen Bedingungen ist eine Kreuzung am verlässlichsten, wenn der Durchschnitt relativ flach verläuft.
- Die 3-Prozent-Crossover-Regel passt eher zu einem gleitenden Durchschnitt mit einer Zeitspanne von 40 Wochen als zu 10 Tagen, 10 Wochen oder 120 Stunden.
- Eine brauchbare Kombination sind ein 10-Tage- und ein 25-Tage-SMA. Ein 10- und ein 11-Tage-SMA, ein 3- und ein 65-Wochen-EMA sowie ein 30- und ein 31-Stunden-SMA liegen zu nah beieinander oder zu weit auseinander und sind praktisch nicht brauchbar.
- Kommen drei gleitende Durchschnitte mit deutlich verschiedenen Zeitspannen zusammen, sind Käufer und Verkäufer im Gleichgewicht, und der Preis steht vor einer relativ großen Bewegung in eine der beiden Richtungen.
- Einen gleitenden Durchschnitt vorzuziehen, verringert die Whipsaws, und manche Signale kommen weniger rechtzeitig. Sind Zeitspanne und Zahl der vorgezogenen Perioden sorgfältig gewählt, ist das ein guter Ansatz.
- Trendlinien können die Analyse gleitender Durchschnitte wirksamer machen. Werden Trendlinie und Durchschnitt ungefähr gleichzeitig durchstoßen, verstärken sich beide Ereignisse.

## Risiken und Grenzen

- Gleitende Durchschnitte reagieren an Wendepunkten langsam. Klassische Systeme steigen oft mehrere Tage nach der Richtungsänderung ein und aus, geben Gewinne zurück und können Gewinner in Verlierer drehen.
- Crossover-Systeme erzeugen in seitwärts oder nicht trendenden Märkten Fehlsignale und Sägezähne, wenn die Durchschnitte sich kreuzen.

## Beispiele

- Ein Beispiel hält den S&P 500 long, wenn das Verhältnis aus Schlusskurs des Dow-Jones-Transportation-Average und Schlusskurs des S&P 500 über seinem 50-Tage-Durchschnitt liegt, und sonst short.
- Tabelle 2.4, ein Jahresbeispiel mit 252 Tagen und 8,9 Prozent Rendite: Trend 162 Tage, 64 Prozent der Tage, plus 9,8 Prozent. Trendwende 39 Tage, 15 Prozent, minus 2,2 Prozent. Neuer Trend 29 Tage, 12 Prozent, plus 2,4 Prozent. Countertrend 22 Tage, 9 Prozent, minus 1,1 Prozent.
- Der Fließtext nennt für dieselbe Trendwende minus 2,4 Prozent bei 15 Prozent der Handelstage.
- Im Chart mit zwei Durchschnitten über je 50 Tage ist die durchgezogene Linie der gewichtete Durchschnitt, weil sie als frontgewichtete Linie schneller dreht.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 77–96 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-005-p077-p096|S. 77–96]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 96–115 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-006-p096-p115|S. 96–115]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]

## Verwandte Themen
