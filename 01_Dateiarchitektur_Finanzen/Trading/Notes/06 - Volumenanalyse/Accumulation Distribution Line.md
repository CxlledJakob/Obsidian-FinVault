---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/06 - Volumenanalyse/06 - Volumenanalyse|06 - Volumenanalyse]]"
weitere_hauptthemen: []
unterthema: "Volumenindikatoren"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Accumulation Distribution Line


## Kurzdefinition

- Die Accumulation-Distribution-Volumenfunktion wird Marc Chaiken zugeschrieben; ähnliche Funktionen sind die Intra-day Intensity von David Bostian und die Variable Accumulation Distribution von Larry Williams.
- Sie soll die als Schwäche des On-Balance Volume gesehene Alles-oder-nichts-Zuordnung mildern, die das gesamte Tagesvolumen schon bei winziger Kursänderung positiv oder negativ zählt.
- Accumulation/Distribution wurde von Larry Williams entwickelt und 1973 in How I Made One Million Dollars beschrieben. Es war als führender Indikator für Aktien gedacht; mehrere Analysten wandten es auf Futures an.
- Das Besondere ist, dass es neben dem Volumen die Beziehung von Eröffnung und Schluss verfolgt. Die Idee ähnelt japanischen Kerzen, die westlichen Tradern zur Zeit des Buches noch nicht bekannt waren.
- A/D = [(Close − Open) ÷ (High − Low)] · Volume. Ein laufendes Total der Tageswerte ergibt den kumulativen Indikator.

## Kernaussagen


## Funktionsweise

- Chaiken kennzeichnet den Tag über die Lage des Schlusses in der Hoch-Tief-Spanne: die Differenz zwischen Schluss und Mitte der Tagesspanne, geteilt durch die Spannengröße.
- Der Range Factor ist Rft gleich ((Pct minus Plt) minus (Pht minus Pct)) geteilt durch (Pht minus Plt), mit Schluss, Tief und Hoch.
- Das Tagesvolumen der Funktion ist ADVt gleich Vt mal Rft, und die kumulative Reihe ist der Stand vom Vortag plus Vt mal Rft.
- Nur ein Schluss am Tageshoch oder am Tagestief weist das gesamte Volumen positiv als Akkumulation oder negativ als Distribution zu; typischerweise wird nur ein Bruchteil des Volumens zugeordnet.
- Ein Schluss über der Mitte der Tagesspanne gilt als von bullischer Akkumulation beherrscht und soll höhere Preise vorhersagen; ein Schluss darunter gilt als bärische Distribution und soll tiefere Preise vorhersagen.
- Ein als kumulative Summe definierter Preis-Volumen-Indikator zeigt langfristige Trends wie Vermögenspreise und Zinsen und ist nichtstationär; ein gleitender Durchschnitt derselben Funktion ist stationär, trendfrei und bleibt wegen positiver wie negativer Tageswerte nahe bei null.
- Bei Williams vergleicht der Zähler des Range-Faktors den Eröffnungspreis mit dem Schluss.
- Chaiken vergleicht den Schlusskurs mit dem Mittelpreis der Tagesspanne.
- A/D ist feiner geeicht als das On-Balance Volume, weil es Bullen oder Bären nur einen Bruchteil des Tagesvolumens gutschreibt, im Verhältnis zu ihrem Sieg an diesem Tag.
- Schließt der Kurs über der Eröffnung, haben die Bullen gewonnen und A/D ist positiv; schließt er darunter, haben die Bären gewonnen und A/D ist negativ; schließt er auf der Eröffnung, hat niemand gewonnen und A/D ist null.
- War die Hoch-Tief-Spanne fünf Punkte und der Weg von Eröffnung zu Schluss zwei Punkte, wird nur 2/5 des Tagesvolumens dem siegreichen Lager gutgeschrieben.
- Wie beim OBV zählt das Muster der A/D-Hochs und -Tiefs; der absolute Stand hängt nur vom Startdatum ab.
- Steigt der Markt und die meisten sehen auf neue Hochs, dreht A/D nach unten, wenn höher eröffnet und tiefer geschlossen wird, und warnt, dass der Aufwärtstrend schwächer ist, als er wirkt. Tickt A/D nach oben, während die Preise fallen, gewinnen die Bullen Kraft.
- Eröffnungen spiegeln den Druck, der sich bei geschlossenem Markt aufgebaut hat, und werden von Amateuren dominiert, die abends Nachrichten lesen und morgens handeln. Profis handeln den ganzen Tag und oft gegen die Amateure. Zum Schluss dominieren die Profis, weil die Abrechnung vom Schluss abhängt.
- A/D verfolgt den Tageskampf von Amateuren und Profis. Es tickt nach oben, wenn der Schluss über der Eröffnung liegt, also die Profis bullischer sind als die Amateure, und nach unten, wenn der Schluss darunter liegt und die Profis bärischer sind. Gewettet wird mit den Profis und gegen die Amateure.

## Voraussetzungen


## Anwendung im Trading

- Die Fallstudie rechnete die Funktion mit den Dow-Jones-Industrials statt mit dem S&P 500, weil für den S&P 500 keine täglichen Hochs und Tiefs vorlagen, und nahm an, die Schlusslage des Dow in seiner Spanne ähnele der des S&P 500.
- Gleitende Durchschnitte der täglichen Accumulation-Distribution-Werte wurden für 10 und 30 Tage gebaut: ADV10 gleich MA(ADV, 10) und ADV30 gleich MA(ADV, 30).
- Tabelle 8.2 führt Cumulative Accum. Distr. Volume als CADV sowie ADV10 und ADV30 als Eingabereihen 12 bis 14.

## Regeln und Kriterien

- Öffnet der Markt tief und schließt hoch, läuft er von Schwäche zu Stärke. A/D steigt und zeigt, dass die Profis bullischer sind als die Amateure und die Aufwärtsbewegung wahrscheinlich weiterläuft.
- Fällt A/D, sind die Profis bärischer als die Amateure. Schwächt der Markt über den Tag, erreicht er in den folgenden Tagen wahrscheinlich ein tieferes Tief.
- Die besten Signale sind Divergenzen zwischen A/D und Preis. Rallyt der Preis auf ein neues Hoch und A/D auf einen niedrigeren Gipfel, wird geshortet: die Profis verkaufen in die Rally.
- Eine bullische Divergenz liegt vor, wenn der Preis auf ein neues Tief fällt, A/D aber auf einem höheren Tief als im vorherigen Rückgang aufsetzt. Die Profis kaufen den Rückgang, und eine Rally kommt.
- Nach einer Divergenz von A/D und Preis werden Stops gesetzt, weil auch Profis irren können, und die Hound-of-the-Baskervilles-Regel aus Kapitel 23 gilt.
- A/D und japanische Kerzen betrachten beide den Unterschied von Eröffnung und Schluss; A/D geht weiter, weil es das Volumen einbezieht.

## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 400–419 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-022-p400-p419|S. 400–419]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 495–514 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-027-p495-p514|S. 495–514]]
- The New Trading For a Living.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-009-p153-p172|S. 153–172]]

## Verwandte Themen

- Der Accumulation-Distribution-Indikator wird von der Body of Knowledge der Market Technicians Association und von Colby, The Encyclopedia of Technical Market Indicators, 2. Auflage (2003), Marc Chaiken zugeschrieben. Eine bestimmte Veröffentlichung wird nicht genannt.
- Chaikens Indikator ähnelt einem Indikator von Larry Williams aus The Secret of Selecting Stocks for Immediate and Substantial Gains (1971), 1986 bei Windsor Books neu aufgelegt.
