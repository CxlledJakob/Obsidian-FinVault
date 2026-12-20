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

# Reverse Stress Test


## Kurzdefinition


## Kernaussagen

- Die Anleiheanalyse fragt, wie weit der Umsatz fallen müsste, bevor die Zinszahlungen gefährdet sind.
- Bei Consolidated, mit operativen Fixkosten von 80 Millionen Dollar, einer variablen Kostenquote von 0,2 und Zinsen von 5 Millionen Dollar, gilt X minus 80 minus 0,2 mal X gleich 5. Daraus folgt ein Umsatz X von 106,25 Millionen Dollar, bei dem das EBIT gleich den Zinsen ist.
- Der Umsatz müsste gegenüber 2014 um 11,5 Prozent fallen und 12,9 Prozent unter der Prognose für 2015 liegen, bevor die Zinszahlung gefährdet wäre. Consolidated setzte 2014 120 Millionen Dollar um, die Prognose für 2015 liegt bei 122 Millionen Dollar.
- Welche Wahrscheinlichkeit dem Ereignis zukommt, dass der Umsatz 2015 unter 106,25 Millionen Dollar liegt, ist die schwerste und sehr subjektive Frage, die der Analyst zu beantworten hat.

## Funktionsweise

- Ein Rückgang dieser Größe ist in vielen Branchen möglich. Wäre Consolidated eine Eisenbahn, könnte die Wahrscheinlichkeit recht hoch sein. Bei einem Versorger ist die Chance eines Umsatzrückgangs von über 3 oder 4 Prozent nicht groß.
- Industrieunternehmen haben unterschiedliche Muster der Umsatzschwankung. Der beste Anhalt kann die Erfahrung der vergangenen Jahre sein.
- Ein Regressionsschätzer zeigt nur Trends und hilft für sich nicht, die Wahrscheinlichkeit zu bestimmen, dass eine Projektion schlechter ausfällt als erwartet.
- Zuerst kann das R² die Enge des Fits prüfen. Ein niedriges R² kann das Vertrauen in den Schätzwert senken und dazu führen, die historischen Eingangsdaten auf große frühere Rückgänge zu untersuchen.
- Hält der Analyst die Verteilung für im Wesentlichen normal, kann der Standardfehler der Schätzung die Wahrscheinlichkeit P von R kleiner oder gleich 106,25 Millionen Dollar bestimmen.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Wegen der hohen operativen Fixkosten würde schon ein Umsatzrückgang von 11,5 Prozent das EBIT von Consolidated vollständig aufzehren. Bei geringerem operativem Hebel wäre ein größerer Umsatzrückgang verkraftbar, bevor die Zinsen gefährdet sind.
- Neben der Stabilität der Umsätze soll der Analyst die Kostenstruktur prüfen, um die Wahrscheinlichkeit der Zinsdeckung bei fallendem Umsatz zu bestimmen.
- Selbst bei einem Umsatz von 106,25 Millionen Dollar muss die Firma die Anleihezinsen nicht notwendig ausfallen lassen, weil Zinsen aus Cashflows gezahlt werden und nicht nur aus dem EBIT.

## Beispiele

- Ist die Umsatzverteilung normal mit einem Standardfehler von 2 Millionen Dollar, ist diese Wahrscheinlichkeit näherungsweise null. Dafür müsste ein Wert eintreten, der fast acht Standardfehler vom Erwartungswert entfernt liegt, angesetzt als (122 minus 106) geteilt durch 2.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Quantitative financial analytics_ the path to investment profits.pdf, S. 210–229 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-012-p210-p229|S. 210–229]]

## Verwandte Themen
