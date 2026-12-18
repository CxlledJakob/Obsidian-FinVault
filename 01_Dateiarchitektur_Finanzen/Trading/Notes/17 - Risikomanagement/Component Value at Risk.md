---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: C
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Component Value at Risk


## Kurzdefinition


## Kernaussagen

- Unter Basel II hält eine Bank 8 Prozent der risikogewichteten Aktiva ihres Kreditportfolios als Risikokapital. Die RWA des Portfolios sind die Summe der Einzel-RWA, und RWAi = wi ei setzt Risikogewicht und Exposure zusammen.
- Im IRB-Ansatz ist das Risikokapital der Gegenpartei i gleich RCi = c δi ei Φ((Φ⁻¹(p̄i) + √ρ Φ⁻¹(0,999))/√(1 − ρ)).
- Für c = 1 ist RCi der asymptotische Beitrag des Risikos i zum 99,9-Prozent-VaR des Gesamtportfolios in einem Einfaktor-Gauß-Schwellenmodell mit Asset-Korrelation ρ, bei großem m, relativ homogenen Exposures und deterministischem Loss Given Default δi ei.
- Die Herleitung setzt Xi = √ρ F + √(1 − ρ) εi mit unabhängigen Standardnormalen und, mit Ψ = −F, die bedingte Ausfallwahrscheinlichkeit Φ((Φ⁻¹(p̄i) + √ρ Ψ)/√(1 − ρ)). Für große m gilt dann qα(L) ≈ Σ δi ei pi(qα(Ψ)).
- Im einfacheren Standardansatz hängt wi vom Typ der Gegenpartei, Staat, Bank oder Unternehmen, und vom Rating ab. Für ein Unternehmen mit Moody’s-Rating von A+ bis A− ist wi = 50 Prozent. Die gewählte Option muss für das gesamte Portfolio gelten.
- Die Formel ist portfoliotheoretisch motiviert, bildet die wahre Abhängigkeitsstruktur aber nicht ab: ρ wird ad hoc gesetzt, das Einfaktormodell ist besonders für international tätige Banken zu einfach, die Regel ist asymptotisch, und die historische Ausfallerfahrung des Portfolios spielt formal keine Rolle.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-020-p362-p381|S. 362–381]]

## Verwandte Themen
