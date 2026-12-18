---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsmessung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Yang-Zhang-Volatilität


## Kurzdefinition

- Yang und Zhang (2000) empfehlen bei über n Tage konstanter Volatilität den robusten Schätzer σ̂²_yz = σ̂²_o + k σ̂²_c + (1−k) σ̂²_rs.

## Kernaussagen

- In manchen Simulationen ist Yang-Zhang bis zu 14-mal so effizient wie Schluss-zu-Schluss. Das hängt stark davon ab, welcher Anteil der Volatilität von Eröffnungssprüngen stammt. Dominieren diese Sprünge, ist der Schätzer nicht besser als Schluss-zu-Schluss.
- Er verarbeitet Drift und Sprünge und nutzt die verfügbaren Daten am effizientesten.
- Brandt und Kinlay (2005) zeigen Yang-Zhang und Rogers-Satchell nach unten verzerrt, weil beide von Extrempreisen abhängen und weiter Stetigkeit annehmen.
- Auf realistischeren simulierten Daten, diskret abgetastet und mit Drift und Sprüngen, sind Yang-Zhang und Garman-Klass leicht nach oben verzerrt. Die nichtklassischen Schätzer haben dann ähnliche Effizienzen, und die Unterschiede werden undeutlicher.
- Simuliert im Fünf-Minuten-Takt über 25 Tage, stochastische Volatilität mit Mittel 14 Prozent und Drift 8 Prozent, korreliert Yang-Zhang mit Schluss-zu-Schluss zu 0,693, mit Parkinson zu 0,777, mit Garman-Klass zu 0,995 und mit Rogers-Satchell zu 0,813.
- Am S&P 500 im Fünf-Minuten-Takt vom 4. Januar 1988 bis 31. Dezember 2003 korreliert Yang-Zhang mit Schluss-zu-Schluss zu 0,942, mit Parkinson zu 0,99, mit Garman-Klass zu 0,999 und mit Rogers-Satchell zu 0,996. An Marktdaten liegen die Korrelationen der Schätzer deutlich höher als in der Simulation.

## Funktionsweise

- Die normierten Größen sind o_t = ln(O_t) − ln(C_{t−1}), u_t = ln(H_t) − ln(O_t), d_t = ln(L_t) − ln(O_t) und c_t = ln(C_t) − ln(O_t).
- σ̂²_o ist die Stichprobenvarianz der normierten Eröffnungen mit Nenner n−1, σ̂²_c die der normierten Schlüsse mit Nenner n−1. σ̂²_rs = (1/n) Σ [u_t(u_t − c_t) + d_t(d_t − c_t)] ist der Schätzer von Rogers und Satchell (1991).
- Das Gewicht k = 0,34 / [1,34 + (n+1)/(n−1)] minimiert die Varianz des Schätzers. σ̂²_yz ist eine Linearkombination dieser drei Schätzungen.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- H_t − L_t heißt die Preisspanne des t-ten Tages und hat zu spannbasierten Volatilitätsschätzern geführt (Alizadeh, Brandt und Diebold, 2002). Weil Kurse nur diskret beobachtet werden, unterschätzt die beobachtete Tagesspanne die wahre Spanne und kann die Volatilität unterschätzen. Die Verzerrung hängt von Handelsfrequenz und Tickgröße ab und ist bei intensiv gehandelten Aktien vernachlässigbar.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-011-p191-p210|S. 191–210]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 32–51 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-003-p032-p051|S. 32–51]]

## Verwandte Themen
