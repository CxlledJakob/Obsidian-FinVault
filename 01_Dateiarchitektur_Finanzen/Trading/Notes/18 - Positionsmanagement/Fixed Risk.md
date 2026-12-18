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
aktualisiert: 2026-12-18
---

# Fixed Risk


## Kurzdefinition

- Das lineare Modell berücksichtigt das Geld auf dem Konto nicht und riskiert immer denselben Geldbetrag.

## Kernaussagen

- Tom Basso handelt ein Portfolio von Instrumenten zu festgesetzten Risikogrenzen als Prozentsatz des Eigenkapitals und hält das anfängliche Risiko auf diesen Grenzen.
- Das laufende Risiko bleibt ein fester Prozentsatz des Eigenkapitals, zusammen mit der laufenden Volatilität.
- Dadurch weiß er, wie stark das Portfolio über Nacht schwanken kann, und das liegt innerhalb der Grenzen, bei denen er schlafen kann.
- Der Stop hängt nur indirekt am Risiko, außer das Risiko ist zu groß, um überhaupt eine Position einzugehen. Das Risiko steuert er im Money Management.
- Feste Handelsgröße heißt, jedes Mal dieselbe Menge zu handeln, zum Beispiel stets 100 Optionen oder 1.000 Vega.
- Jedes System, das Wert findet, ist mit einer festen Handelsgröße auf lange Sicht profitabel. In Backtests wird diese Größe oft benutzt, weil sie die Profitabilität der zugrunde liegenden Methode am klarsten zeigt.
- Im Münzbeispiel endet der feste Satz von 5 Dollar je Wette bei 620 Dollar und schwankt deutlich weniger als der proportionale Satz von 5 Prozent, der bei 5.207 Dollar endet.
- Die Größe nach Gefühl anzupassen ist eine schlechte Idee. Solche Entscheidungen können die Trade-Auswahl dominieren.

## Funktionsweise

- Es wird kein Prozentsatz des Vorhandenen riskiert, sondern ein fester Betrag, sodass der Prozentsatz je Trade sich verändert.
- Das Risiko wird nur einmal im ersten Trade in Abhängigkeit vom Kapital bestimmt; der danach festgelegte Betrag je Trade bleibt künftig konstant.
- In einer Verlustserie stellt dieser konstante Betrag jedes Mal einen höheren Risikoprozentsatz dar, weil der Kontostand sinkt.
- In einer Gewinnserie sinkt der Prozentsatz, den jeder Trade am Kontokapital ausmacht, weil der Betrag konstant bleibt.

## Voraussetzungen


## Anwendung im Trading

- Das Modell wird vor allem für Entnahmekonten genutzt, bei denen Gewinne regelmäßig abgezogen werden und das Konto in jeder Periode auf das Anfangskapital zurückgesetzt wird, damit nicht viel Geld beim Broker liegt.

## Regeln und Kriterien

- In der Prozent-vom-Equity-Variante trifft das feste Risiko die Anfangssumme der Position, nicht die Differenz zum Stop-Loss plus Gebühren.
- Bei 10.000 Dollar und 15 Prozent Max Heat, also 1.500 Dollar, sind 2,5 Prozent gleich 250 Dollar und damit höchstens sechs Positionen; sechs solche Trades riskieren genau die 15 Prozent.
- Live wird mit einem kleineren Betrag begonnen, zum Beispiel 15 Dollar je Einstieg, und dieser Betrag fortlaufend bis zum festen Risikoprozentsatz erhöht.
- Der feste Risikoprozentsatz liegt bei 1,5 bis 2 Prozent des Kapitals.

## Risiken und Grenzen

- Der große Nachteil gegenüber dem Exponentialmodell ist, dass der Zinseszinseffekt nicht genutzt werden kann.

## Beispiele

- Nach einem Trade über 250 Dollar nennt das Beispiel Saldo 9.750 Dollar, verbleibende Heat 1.250 Dollar, festes Risiko 195 Dollar und weiter sechs Positionen.
- Nach einem zweiten Trade über 195 Dollar stehen Saldo 9.555 Dollar, verbleibende Heat 1.055 Dollar, festes Risiko 191,1 Dollar und fünf Positionen.
- Fließen beim Schließen des ersten Trades 695 Dollar zurück, steht das Portfolio bei 10.250 Dollar, die verbleibende Heat bei 1.537,5 Dollar, das feste Risiko bei 205 Dollar und die Zahl der verbleibenden Positionen bei sieben.
- Der aktuelle Saldo in diesem Beispiel schließt den offenen Trade aus, und die Max Heat in Dollar ist die Ersteinlage mal dem Heat-Prozentsatz.

## Unterschiedliche Quellenpositionen

- In diesem Abschnitt ist das feste Risiko ein konstanter Geldbetrag, dessen Prozentsatz am Konto sich mit dem Kontostand ändert, und nicht ein fester Prozentsatz des Eigenkapitals.
- In diesem Text heißen drei Prozentsätze des Eigenkapitals feste Risiken: konservativ 2,5 Prozent, moderat 5 Prozent und aggressiv 10 Prozent, Letzteres selten genutzt.
- Fixed Fractional Position Sizing wird hier zugleich Fixed-Risk-Position-Sizing genannt und meint den auf den Stop-Loss begrenzten Verlust, nicht eine immer gleiche Stückzahl.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 39–40 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-003-p039-p040|S. 39–40]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 362–381 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-020-p362-p381|S. 362–381]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-012-p144-p163|S. 144–163]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 153–172 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-009-p153-p172|S. 153–172]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]

## Verwandte Themen
