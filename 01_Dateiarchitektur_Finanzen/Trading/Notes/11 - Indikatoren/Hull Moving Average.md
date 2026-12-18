---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: []
unterthema: "Trendindikatoren"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Hull Moving Average


## Kurzdefinition

- Der Hull Moving Average wurde von Alan Hull entwickelt. Er erkennt den aktuellen Markttrend schneller als andere gleitende Durchschnitte, ohne die Glätte zu opfern.

## Kernaussagen


## Funktionsweise

- Im Pine-Script-Beispiel heißt er Hull Moving Average, das Kürzel ist HMA, overlay ist true, und er liegt auf dem Hauptchart.
- Die Länge ist eine ganze Zahl mit Mindestwert 1 und im Original 9. Sie steht für die berücksichtigten historischen Kerzen.
- Die Quelle kann OHLC, nur Open, nur Close oder eine andere Kombination sein. Im Beispiel ist die Quelle der Close.
- Berechnet wird der gewichtete gleitende Durchschnitt aus dem Zweifachen des WMA der Quelle über die halbe Länge minus dem WMA über die volle Länge, und die Glättungsperiode ist die abgerundete Quadratwurzel der Länge.

## Voraussetzungen


## Anwendung im Trading

- Eine eigene Kopie setzt die Standardlänge von 9 auf 12 und berücksichtigt damit eine längere Periode.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]

## Verwandte Themen
