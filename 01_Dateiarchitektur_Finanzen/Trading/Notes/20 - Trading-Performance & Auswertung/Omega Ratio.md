---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/20 - Trading-Performance & Auswertung/20 - Trading-Performance & Auswertung|20 - Trading-Performance & Auswertung]]"
weitere_hauptthemen: []
unterthema: "Risikoadjustierte Kennzahlen"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Omega Ratio


## Kurzdefinition

- Shadwick und Keating (2002) definieren in „A universal performance measure“ die Omega Ratio als Gewinn-Verlust-Verhältnis, das die Information der höheren Momente der Renditeverteilung aufnimmt.

## Kernaussagen

- Das Omega-Risikomaß von Keating und Shadwick 2002 nutzt die gesamte Renditeverteilung, weil die ersten zwei Momente das interessierende Verhalten nicht erfassen.
- Omega von r ist das Integral von r bis b von (1 minus F(x)) dx, geteilt durch das Integral von a bis r von F(x) dx. (a, b) ist das Intervall der Renditen, F die Verteilungsfunktion und r die Schwellenrendite, Gleichung 9.5.
- Das ist der durchschnittliche Wert der Renditen über der Schwelle im Vergleich zum durchschnittlichen Wert der Renditen unter der Schwelle. Je höher Omega, desto wünschenswerter die Strategie.

## Funktionsweise

- Die Omega Ratio ist der Mittelwert von max(ri minus rT, 0) geteilt durch den Mittelwert von max(rT minus ri, 0).
- Sie dient als Rangstatistik; höher ist besser. Sie ist gleich 1, wenn die Zielrendite rT die mittlere Rendite ist.
- Die Omega Ratio passt implizit sowohl an die Schiefe als auch an die Kurtosis der Renditeverteilung an.
- Die Omega-Sharpe-Ratio ist (rP minus rT) geteilt durch das Downside Potential und gleich Omega minus 1. Sie ordnet Portfolios in derselben Reihenfolge wie die Omega Ratio.
- Kazemi, Schneeweis und Gupta (2003) schreiben Omega von r als C(r) geteilt durch P(r), Gleichung 9.6. C ist ein Call auf die Strategie und P ein Put auf die Strategie, beide mit Strike an der Schwelle und über eine Periode.
- Das ist der Wert des Calls unter der wahren Renditeverteilung, nicht unter der risikoneutralen und nicht unter der Lognormalverteilung. Die Form ist eher begrifflich als rechnerisch nützlich und kann Optionshändlern die Intuition erleichtern.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Extreme Ereignisse in die Zukunft fortzuschreiben ist, wie Optionshändler wissen, nicht besonders klug. Das Vorhandensein oder Fehlen einzelner Extreme kann Omega deutlich verändern.
- Dass Omega die gesamte Verteilung nutzt, macht die Messung nicht robust. Das gilt für alle besprochenen Risikomaße und ist hier besonders zu betonen.

## Beispiele

- Bei Monatsziel 0,5 Prozent und Jahresziel 6,17 Prozent betragen Upside Potential 1,77 Prozent, Downside Potential 1,37 Prozent und Omega 1,29. Die Omega-Sharpe-Ratio ist damit 0,29.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 176–195 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-014-p176-p195|S. 176–195]]

## Verwandte Themen

- Die Bernardo-und-Ledoit-Ratio (1996) ist der Spezialfall der Omega Ratio mit Zielrendite 0.
- Die d-Ratio von Lavinio (1999) kehrt die Bernardo-Ledoit-Ratio um und bezieht die Häufigkeit positiver und negativer Renditen ein. Sie liegt zwischen 0 und unendlich; niedriger ist besser.
- Eine d-Ratio von 0 bedeutet, es gibt keine Rendite unter null, eine d-Ratio unendlich bedeutet, es gibt keine Rendite über null. Positiv schiefe Renditen haben niedrigere d-Ratios.
- Im Kappa von Kaplan und Knowles (2004) ist K1 die Sharpe-Omega-Ratio.
- Die Omega Excess Return von Sortino und Koautoren (1997) hängt mit der Omega Ratio nicht zusammen.
