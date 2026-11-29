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
aktualisiert: 2026-11-29
---

# Volatility Sizing


## Kurzdefinition

- Volatility Sizing in der üblichen Risk-Parity-Konstruktion setzt die Positionsgröße eines Assets mit dem Kehrwert seiner Volatilität an und gleicht so die Risikoexposition über die Assetklassen an.

## Kernaussagen


## Funktionsweise

- Weil mehr Kapital in die weniger volatilen Assets fließt, bräuchte ein Aktien-Anleihe-Portfolio mindestens 70 Prozent in Anleihen, damit Anleihen und Aktien dieselbe Risikoexposition haben.
- Lookback-Intervall und Frequenz der Volatilitätsmessung müssen gewählt werden. Diese Wahl führt Data-Snooping-Bias ein.
- Volatilität und Korrelation sind instabil und nichtstationär. Ihre Verwendung erzeugt Schätzrisiko und mögliche Instabilität des Portfolios.
- Die einfachere, nichtparametrische Variante gewichtet die Assetklassen gleich: MSCI US, lange Treasuries, REITs, Credit Bonds und Gold. Gold hat die höchste Volatilität und stellt nur 20 Prozent. Anleihen sind zweimal vertreten und stellen 40 Prozent. Die Aktienexposure liegt dazwischen.
- Credit Bonds liefern eine Kreditrisikoprämie bei weniger Durationsrisiko als lange Treasuries. REITs verbinden reale Assets mit Aktienrisiko. Gold ist eine reale Exposure, verschieden von Immobilien.
- So wird das Risiko zwischen Festzins, Aktien und realen Assets ohne zusätzliche Volatilitätsschätzung ausbalanciert. Zwölfmonatiges absolutes Momentum senkt und egalisiert die Exposition danach über alle Klassen.
- Wegen dieser Abschwächung des Abwärtsrisikos wird Risk Parity erreicht, obwohl Festverzinsliche auf höchstens 40 Prozent begrenzt bleiben.
- Das Parity-Portfolio mit absolutem Momentum hält 1974 bis 2012 insgesamt und je Dekade die höchste Sharpe Ratio und den niedrigsten Drawdown und korreliert maßvoll sowie nahezu gleich mit Aktien und mit Anleihen.
- Risk Parity passt die Allokationen auf dieselbe Volatilität an und setzt oft Hebel ein, um niedrigere erwartete Renditen aus großen Festzinsquoten auszugleichen.

## Voraussetzungen


## Anwendung im Trading

- Bei niedrigem Wachstum und niedriger Inflation können die größer dimensionierten Anleihepositionen das Portfolio tragen. Bei hoher Inflation und hohem Wachstum können Aktien und REITs es tragen.

## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]

## Verwandte Themen
