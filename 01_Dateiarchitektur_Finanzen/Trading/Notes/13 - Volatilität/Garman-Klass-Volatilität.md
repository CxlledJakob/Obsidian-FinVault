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

# Garman-Klass-Volatilität


## Kurzdefinition

- Garman und Klass (1980) schätzen die Tagesvarianz σ²_t = E[(C_t − C_{t−1})² | F_{t−1}] aus Eröffnung, Hoch, Tief und Schluss unter einem einfachen Diffusionsmodell ohne Drift.

## Kernaussagen

- Garman und Klass erweitern Parkinson, indem die historische Volatilität neben Hoch und Tief auch Eröffnung und Schluss verwendet.
- Die Quelle ist Mark B. Garman und Michael J. Klass, „On the Estimation of Security Price Volatilities from Historical Data“, Journal of Business 53(1):67–78, 1980.
- Wie der Schluss-zu-Schluss-Schätzer wird Garman-Klass annualisiert, indem durch die Quadratwurzel von t geteilt wird, der Länge jedes Preisintervalls in Jahren.
- Das Teilen durch die Wurzel aus t ist dasselbe wie die Multiplikation mit der Wurzel aus der Zahl der Intervalle in einem Jahr.
- Für die Dreimonatsvolatilität des EuroStoxx 50 von 2001 bis 2010 liegt Garman-Klass durchgehend unter dem Schluss-zu-Schluss-Schätzer.
- Garman-Klass gilt nur bei geöffnetem Markt und stetigem Handel.
- Der EuroStoxx 50 wird nur knapp unter zehn Stunden berechnet, etwa von 9:00 bis 18:50 Uhr europäischer Zeit; in den übrigen Stunden ist die Indexvolatilität nicht beobachtbar.
- Für Kontrakte, die nur einen Teil des Tages handeln, empfehlen Garman und Klass, dem Schluss-zu-Schluss-Schätzer ein Gewicht zu geben.
- Ein Ansatz gewichtet die beobachtbare Volatilität mit dem Tagesanteil, an dem der Markt offen ist, und den Rest mit Schluss-zu-Schluss.
- Weil viele Märkte länger geschlossen als offen sind, erhält Schluss-zu-Schluss dabei meist das größere Gewicht.
- Bei stetigem Handel gelten Parkinson und Garman-Klass als genauer, deshalb kann ihr Gewicht gegenüber Schluss-zu-Schluss erhöht werden.
- Garman und Klass geben eine genaue Gewichtungsformel an; eine praktische Lösung ist, die Schätzer gleich zu gewichten.
- Der Garman-Klass-Schätzer ist die Wurzel aus dem Mittel von ein halb mal (ln von hi durch li) zum Quadrat, abzüglich (2 ln 2 minus 1) mal (ln von ci durch ci minus 1) zum Quadrat.
- Er ist bis zu achtmal so effizient wie der Schluss-zu-Schluss-Schätzer. Die genaue Verbesserung hängt von der Stichprobengröße ab. Die Verzerrung durch diskrete Abtastung ist stärker als bei Parkinson.
- Das Verhältnis der Garman-Klass-Varianz zur wahren Varianz beträgt nach Garman und Klass (1980) 0,38 bei Stichprobengröße 5, 0,51 bei 10, 0,64 bei 20, 0,73 bei 50, 0,80 bei 100 und 0,85 bei 200.
- Die Studien zur höheren Effizienz unterstellen eine driftlose geometrische Brownsche Bewegung und stetigen Handel. Beides gilt in realen Märkten nicht.
- Brandt und Kinlay (2005) finden auf realistischeren simulierten Daten, diskret abgetastet und mit Drift und Sprüngen, Garman-Klass zusammen mit Yang-Zhang leicht nach oben verzerrt. Alle nichtklassischen Schätzer haben dann ähnliche Effizienzen.
- In dieser Simulation, Fünf-Minuten-Takt über 25 Tage, stochastische Volatilität mit Mittel 14 Prozent und Drift 8 Prozent, korreliert Garman-Klass mit Schluss-zu-Schluss zu 0,689, mit Parkinson zu 0,768, mit Rogers-Satchell zu 0,804 und mit Yang-Zhang zu 0,995.
- An S&P-500-Daten im Fünf-Minuten-Takt vom 4. Januar 1988 bis 31. Dezember 2003 liegen die Korrelationen höher: Garman-Klass mit Schluss-zu-Schluss 0,944, mit Parkinson 0,991, mit Rogers-Satchell 0,994 und mit Yang-Zhang 0,999.
- Unter den üblichen Preisfeldern nutzt dieser Schätzer die verfügbare Information am besten.

## Funktionsweise

- Die betrachteten Schätzer sind σ̂²_{0,t} = (C_t − C_{t−1})², σ̂²_{1,t} = (O_t − C_{t−1})²/(2f) + (C_t − O_t)²/(2(1−f)) für 0 < f < 1, und σ̂²_{2,t} = (H_t − L_t)²/(4 ln 2) ≈ 0,3607 (H_t − L_t)². Dabei ist f der Tagesanteil in [0,1], an dem nicht gehandelt wird.
- Weiter gelten σ̂²_{3,t} = 0,17 (O_t − C_{t−1})²/f + 0,83 (H_t − L_t)²/((1−f) 4 ln 2) für 0 < f < 1, σ̂²_{5,t} = 0,5 (H_t − L_t)² − [2 ln 2 − 1](C_t − O_t)² ≈ 0,5 (H_t − L_t)² − 0,386 (C_t − O_t)², und σ̂²_{6,t} = 0,12 (O_t − C_{t−1})²/f + 0,88 σ̂²_{5,t}/(1−f). Ein genauerer Schätzer σ̂²_{4,t} liegt nahe bei σ̂²_{5,t}.
- Der Effizienzfaktor ist Var(σ̂²_{0,t}) / Var(σ̂²_{i,t}). Unter dem einfachen Diffusionsmodell beträgt er näherungsweise 2, 5,2, 6,2, 7,4 und 8,4 für i = 1, 2, 3, 5 und 6. Der Schätzer σ̂²_{2,t} ist der von Parkinson (1980) mit f = 0.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Weil Kurse nur diskret beobachtet werden, liegt das beobachtete Tageshoch tendenziell unter dem wahren Hoch und das Tagestief über dem wahren Tief. Die beobachtete Spanne unterschätzt die wahre Spanne und kann die Volatilität unterschätzen. Die Verzerrung hängt von Handelsfrequenz und Tickgröße ab und sollte bei intensiv gehandelten Aktien vernachlässigbar sein.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-011-p191-p210|S. 191–210]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 32–51 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-003-p032-p051|S. 32–51]]

## Verwandte Themen
