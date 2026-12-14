---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Positionsgröße"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-13
---

# Stop-Distance-Sizing


## Kurzdefinition

- Die maximale Positionsgröße folgt aus dem Abstand zwischen objektivem Einstiegspreis und anfänglichem Schutzstop, umgerechnet in das Kapitalrisiko je Einheit.

## Kernaussagen

- Viele Probleme sind zyklisch. Angst vor Geldverlust führt zu zu engen Stops, die in choppiger Bewegung noch mehr Verlust erzeugen und die Angst vor Verlust weiter steigern.
- Wird das Problem als Positionsgröße neu gerahmt, lässt sich dasselbe Geldrisiko mit weiteren Stops nehmen. Das durchbricht den Verlustzyklus in choppigen Märkten.
- Wie die eigenen Muster gesehen werden, bestimmt, wie auf sie geantwortet wird.

## Funktionsweise

- Zuerst 3 Prozent des verfügbaren Kontosaldos, dann das Kapitalrisiko je Einheit. Die Einheit kann ein Future-Kontrakt oder eine Aktie sein. Geteilt ergibt das die maximale Positionsgröße.
- Formel: verfügbares Kapital mal 3 Prozent, geteilt durch das Kapitalrisiko je Einheit.
- Wer diese Rechnung nicht versteht, soll sofort aufhören zu handeln, weil schon diese einfache Mathematik zum erfolgreichen Trading gehört.
- Ein Spreadsheet nimmt Einstieg, Stop, Tickwert und Kontosaldo und liegt als MS Excel unter www.highprobabilitytradingstrategies.com. Meist braucht man weder Spreadsheet noch Rechner.
- Der Stop-Abstand wird über N gelegt. N ist der 20-Tage-Durchschnitt der True Range und die Volatilität einer Standardabweichung.
- Der empfohlene Abstand ist 2N, also zwei Standardabweichungen, nicht 1N.
- Bei 1N wird man etwa einmal alle 6,25 Tage ausgestoppt, bei etwa 16 Prozent Wahrscheinlichkeit an einem Tag, nur die linke Seite gezählt. Bei 2N sind es 2,3 von 100 Tagen oder einmal alle 43,5 Tage, rund 2 Prozent.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Ist das 2N eines Trades berechnet, wird der Dollarverlust zurückgerechnet, den man zu verlieren bereit ist. Daraus folgen Kontraktzahl oder Nominal.
- Eine Unit von 25 Basispunkten, im Beispiel 250.000 Dollar auf 100 Millionen Dollar, ist das Kapital im Risiko.
- Positionsgröße und historische Volatilität quantifizieren den Stop und mildern den Ankereffekt, der in einem Stop selbst liegt.

## Risiken und Grenzen

- Ein Sicherheitsschema, das Gefahr als jeden Rückgang von einem Equity-Hoch definiert, macht schon relativ kleine Rücksetzer zum Anlass der Gewinnmitnahme und erschwert, in Gewinntrades zu bleiben.

## Beispiele

- Ein Abstand von 6,5 Punkten im ES ist bei 50 Dollar je Punkt 325 Dollar. 600 Dollar Maximalrisiko ergeben aufgerundet zwei Kontrakte.
- Ein Abstand von 21,05 Dollar je Google-Aktie, 526,83 minus 505,78, ergibt bei 1.500 Dollar Maximalrisiko nach dem Text 72 Aktien.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 172–176 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-013-p172-p176|S. 172–176]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 183–202 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-013-p183-p202|S. 183–202]]
- The New Trading For a Living.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The New Trading For a Living.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-016-p286-p305|S. 286–305]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- The New Trading For a Living.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-019-p343-p362|S. 343–362]]

## Verwandte Themen
