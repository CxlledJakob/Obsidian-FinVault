---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Verlustrisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-11-29
---

# Risk of Ruin


## Kurzdefinition


## Kernaussagen

- Ein optimaler Hebel impliziert, dass das Konto historisch nie ruiniert wird, das Eigenkapital also nie null erreicht.
- Ist der maximale Drawdown minus 100 Prozent, ist auch die zusammengesetzte Wachstumsrate minus 100 Prozent; dieser Hebel ist nicht optimal.
- Ein überschätzter Kelly-Hebel, durch überschätzten Mittelwert oder unterschätzte Varianz, führt bei ausreichender Höhe schließlich zum Ruin.
- Nichtgaußische Renditen können den Kelly-Hebel schon im Backtest auf einen maximalen Drawdown von minus 1 bringen.
- Half-Kelly wird gewählt, weil die Folge eines zu hohen Hebels der Ruin sein kann und die Folge eines zu niedrigen nur eine geringere Wachstumsrate ist.
- Das Verkaufen in die Verluste wegen konstanten Hebels kann eine Ansteckung auslösen, wie beim Zusammenbruch der Quant-Fonds im August 2007: ein Fonds liquidiert ähnliche Positionen, die anderen erleiden Verluste und müssen ebenfalls liquidieren.
- Am 6. Mai 2010 wurde eine Sell-Stop-Order auf Accenture zu 0,01 Dollar je Aktie ausgeführt, weil Market Maker im Stress nur ein Stub Quote von 0,01 Dollar halten mussten und die Liquidität zugleich verschwand.
- Es gibt ein für das langfristige Überleben optimales Maß an Risikoübernahme; ein risikoneutraler Investor kann sehr hohe erwartete Renditen erzielen und doch mit Beinahe-Sicherheit bankrottgehen (Merton und Samuelson 1974).
- Viele Arbitrageure leihen Geld und Wertpapiere und können von den Kreditgebern liquidiert werden, wenn die Preise gegen sie laufen und der Wert der Sicherheiten fällt.
- Eine höhere erwartete Rendite der Noise Trader ist mit einer hohen langfristigen Wahrscheinlichkeit niedrigen Vermögens vereinbar, weil ihre Renditevarianz größer ist. Unter rationalen Investoren haben logarithmische Präferenzen die höchste Wahrscheinlichkeit, das Vermögen über einer Schwelle zu halten (Merton und Samuelson 1974).
- De Long et al. (1991) zeigen, dass überkonfidente Noise Trader bessere langfristige Überlebenschancen haben können als rationalere, stärker risikoaverse Arbitrageure, wenn beide risikoaverser sind als bei logarithmischer Präferenz.
- Selbst wenn Noise Trader Vermögen verlieren, kehren sie zurück, weil sie Arbeitseinkommen verdienen und in jeder Periode neue Noise Trader hinzukommen; der Satz, Irrationalität werde aus dem Markt gedrängt, ist deshalb nicht haltbar.
- Wird eine Wertpapierleihe gekündigt, muss der Leerverkäufer sofort zurückkaufen, und ein Short Squeeze durch große Halter kann die Prämie sehr groß machen.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Ein Stop-Loss über dem maximalen Intraday-Drawdown des Backtests kann ein künftiges Black-Swan-Ereignis am Weg in den Ruin hindern.
- Ohne diesen Schutz kann ein Wechsel von Mean Reversion zu einem anhaltenden Trend einen Verlust von 100 Prozent erzeugen.
- Bei CPPI wird die Strategie aufgegeben, wenn das Handels-Subkonto vollständig verloren ist; der Drawdown des Gesamtkontos ist dann auf minus D begrenzt.

## Risiken und Grenzen


## Beispiele

- Im Monte-Carlo-Beispiel ist bei Hebel 31 die Wachstumsrate minus 1, weil die schlechteste Periodenrendite minus 0,0331 beträgt und jeder Hebel über 1 geteilt durch 0,0331 gleich 30,2 in dieser Periode zum Totalverlust führt.
- Die dreifach gehebelten ETFs BGU und TNA liegen über dem Kelly-Hebel von etwa 1,8 der Russell-Indizes; ihr Nettoinventarwert kann auf null gehen.
- Wer die scheinbare Überbewertung des S&P 500 durch einen Leerverkauf ausnutzen wollte, ist voraussichtlich nicht mehr im Geschäft: ein Short Anfang 1998 bei einem Kurs-Gewinn-Verhältnis von 24 verlor bis Jahresende 28,6 Prozent, ein Short Anfang 1997 verlor 33,4 Prozent und danach weitere 28,6 Prozent, und der Hedge long Russell 2000 verlor 30,8 Prozent.
- Ein Arbitrageur, der Mitte 1983 Royal Dutch bei 10 Prozent Abschlag kaufte und Shell leerverkaufte, sah den Abschlag in sechs Monaten auf nahezu 25 Prozent steigen; war er gehebelt oder musste er die Verluste erklären, hat er sie vielleicht nicht überlebt und die Position zwangsweise geschlossen.
- Hebel auf die etwa 7 Prozent pro Jahr aus der 30-prozentigen Fehlbewertung hätte die Durchschnittsrendite erhöht und zugleich das Risiko einer Liquidation bei weiterer Ausweitung mitgebracht.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 229–248 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 58–77 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-004-p058-p077|S. 58–77]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]

## Verwandte Themen
