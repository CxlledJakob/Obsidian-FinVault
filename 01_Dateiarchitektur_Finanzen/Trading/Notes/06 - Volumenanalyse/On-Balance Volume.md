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

# On-Balance Volume


## Kurzdefinition

- Der kumulative On-Balance-Volume-Indikator gilt als vielleicht die erste Preis-Volumen-Funktion und wird Joseph Granville sowie Woods und Vignolia zugeschrieben.
- Er ist die kumulative Summe des mit Vorzeichen versehenen gesamten Marktvolumens; das Vorzeichen folgt dem Vorzeichen der Änderung eines Marktindex im gewählten Zeitintervall.
- Joseph Granville beschrieb das On-Balance Volume in New Strategy of Daily Stock Market Timing. Er nutzte es als führenden Indikator des Aktienmarkts; andere Analysten wandten es auf Futures an.
- OBV steigt oder fällt oft vor den Preisen und wirkt als führender Indikator.

## Kernaussagen

- On-Balance Volume wird am besten mit Divergenzen und mit Trendlinienanalyse interpretiert.
- Das OBV ist kein Oszillator und kennt keine Overbought- oder Oversold-Zustände.
- Das On-Balance Volume ist kein Oszillator und kennt keine überkauften oder überverkauften Zustände.

## Funktionsweise

- Die Fallstudie nahm die tägliche Änderung des S&P 500: stieg der Index, wurde das gesamte NYSE-Volumen positiv zum bisherigen Stand addiert, fiel er, wurde es negativ addiert, also abgezogen.
- Bei unverändertem Schluss ist der Faktor ft gleich 0; bei höherem Schluss ist ft gleich 1 und bei tieferem Schluss gleich −1.
- Das Tages-On-Balance-Volume ist der Faktor ft mal dem NYSE-Volumen, und der kumulative Stand ist der Vortagesstand plus dieses Produkt.
- Zusätzlich wurden gleitende Durchschnitte über 10 und 30 Tage gebildet: OBV10 gleich MA(OBV, 10) und OBV30 gleich MA(OBV, 30).
- Tabelle 8.2 führt Cumulative On-Balance Volume sowie OBV10 und OBV30 als Eingabereihen 9 bis 11.
- Preise sind der Wertkonsens, Volumen sind die Emotionen der Teilnehmer. OBV hilft, die Intensität der Bindung und den Schmerz der Verlierer zu verfolgen.
- Ein neues Hoch des OBV zeigt kraftvolle Bullen, leidende Bären und wahrscheinlich steigende Preise. Ein neues Tief zeigt kraftvolle Bären, leidende Bullen und wahrscheinlich fallende Preise.
- Weicht das OBV-Muster vom Preismuster ab, sind die Massengefühle nicht im Takt mit dem Mengenkonsens. Eine Menge folgt eher dem Bauch als dem Kopf, deshalb gehen Volumenänderungen den Preisänderungen oft voraus.
- Die Muster der OBV-Gipfel und -Böden sind viel wichtiger als die absoluten Stände, die vom Startdatum der Rechnung abhängen.

## Voraussetzungen


## Anwendung im Trading

- Hsu und Kuan bilden komplexe Regeln auch über alle einfachen Regeln eines Themas, zum Beispiel alle Regeln, die auf einem gleitenden Durchschnitt des On-Balance Volume beruhen.
- Sie betrachteten 2.040 On-Balance-Volume-Regeln.
- Signalisierten davon 1.158 eine Short-Position und 882 eine Long-Position, wurde eine Short-Position von 0,135 Einheiten genommen, weil (882 minus 1.158) geteilt durch 2.040 gleich −0,135 ist.
- Das Voting innerhalb desselben Themas nimmt eine Position von einer Einheit in Richtung der Mehrheit der einfachen Regeln.
- Die Fractional Position desselben Themas skaliert die Positionsgröße mit dem Nettoanteil der Regeln, die long sind, minus der Regeln, die short sind, geteilt durch die Gesamtzahl.

## Regeln und Kriterien

- Sicherer ist es, in Richtung eines Trends zu handeln, den das OBV bestätigt.
- Ein neues Hoch des OBV bestätigt die Bullen, wahrscheinlich weiter steigende Preise und ein Kaufsignal. Fällt OBV unter sein vorheriges Tief, bestätigt es die Bären, tiefere Preise und ein Short-Signal.
- Die stärksten Signale sind Divergenzen. Rally, Abverkauf, neues Kurshoch, aber niedrigeres OBV-Hoch: bärische Divergenz und Verkaufssignal. Rückgang, Erholung, neues Kurstief, aber flacherer OBV-Boden: bullische Divergenz und Kaufsignal.
- Langfristige Divergenzen sind wichtiger als kurzfristige. Divergenzen über mehrere Wochen sind stärker als solche über wenige Tage.
- Liegen die Preise in einer Trading Range und bricht OBV auf ein neues Hoch aus, ist das ein Kaufsignal; bricht es auf ein neues Tief, ist das ein Short-Signal.

## Risiken und Grenzen

- Als Schwäche gilt, dass schon eine winzige positive oder negative Kursänderung das gesamte Tagesvolumen positiv oder negativ setzt.
- Chaikens Accumulation Distribution sowie Bostians Intra-day Intensity und Williams’ Variable Accumulation Distribution sollten dieses Alles-oder-nichts mildern, indem kleine Kursänderungen nicht wie große behandelt werden.

## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 400–419 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-022-p400-p419|S. 400–419]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 495–514 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-027-p495-p514|S. 495–514]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 153–172 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-009-p153-p172|S. 153–172]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 172–191 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-010-p172-p191|S. 172–191]]
- The New Trading For a Living.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-009-p153-p172|S. 153–172]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 39–58 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-003-p039-p058|S. 39–58]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 77–96 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-005-p077-p096|S. 77–96]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 96–115 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-006-p096-p115|S. 96–115]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 134–153 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-008-p134-p153|S. 134–153]]

## Verwandte Themen

- Granville stellt On-Balance Volume in Granville's New Strategy of Daily Stock Market Timing for Maximum Profit (1976) dar.
- Die Zuschreibung an Woods und Vignolia findet sich im Abschnitt Body of Knowledge auf der Website der Market Technicians Association.
- Die im Text verwendete Formulierung des On-Balance Volume ist die aus dem Technical Indicators Reference Manual für AIQ Trading Export Pro von AIQ Systems.
- Granville verband OBV mit dem Net Field Trend und dem Climax-Indikator. Für jede Dow-Aktie bewertete er das OBV-Muster als steigend, fallend oder neutral, den Net Field Trend als +1, −1 oder 0. Der Climax-Indikator ist die Summe der Net Field Trends aller 30 Dow-Aktien.
- Rallyt der Markt und der Climax-Indikator macht ein neues Hoch, bestätigt das die Stärke und gibt ein Kaufsignal. Rallyt der Markt und der Climax-Indikator macht einen niedrigeren Gipfel, gibt das ein Verkaufssignal.
- Granville rechnete von Hand. OBV, Net Field Trend und Climax-Indikator lassen sich programmieren und lohnen die Anwendung auf alle Aktien des S&P 500; die Methode kann Signale für S&P-500-Futures und -Optionen liefern.
