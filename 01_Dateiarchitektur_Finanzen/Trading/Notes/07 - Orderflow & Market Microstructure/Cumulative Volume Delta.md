---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Transaktionsfluss"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Cumulative Volume Delta


## Kurzdefinition

- Cumulative Volume Delta summiert das Delta, indem jeder weitere Balken zum vorherigen addiert wird, und zeigt die Summe als Folge von Balken.
- Die kumulative Linie der Netto-Auf- und Abwärtsvolumina zeigt den Trend des Netto-Volumens und unterscheidet sich vom On-Balance-Volume, das auf Auf- oder Abwärtsschlüssen beruht.

## Kernaussagen

- Die Darstellung gibt eine Sicht auf die Tages- oder Intraday-Preisaktion.
- Sie soll die Stärke des Kaufens oder Verkaufens zeigen, das zur Preisaktion gehört.
- Delta und Cumulative Delta sind in der Volume Price Analysis relativ neu und in der Regel nicht kostenlos als Standardindikator verfügbar. Das kann sich ändern.
- Die Autorin rechnet damit, dass Delta und seine Ableitungen in bestimmten Märkten häufiger genutzt werden, besonders bei E-Mini-Indexhändlern.
- Orderflow ist bei Lyons (2001) vorzeichenbehaftetes Transaktionsvolumen: Kauf von 100 Einheiten ergibt plus 100, Verkauf von 100 Einheiten minus 100.
- Orderflow sagt die kurzfristige Preisbewegung in derselben Richtung voraus.
- Orderflow ist ein Informationsstrom jenseits der üblichen Bid-, Ask- und Last-Preise.
- Kauf aus dem Orderbuch heißt Kauf zum Ask, gleichbedeutend mit einer Market Order zum Kauf, und ergibt positiven Orderflow in Höhe der Stückzahl.
- Orderflow sagt Preisbewegungen voraus, weil Market Maker daraus fundamentale Information lesen und Bid und Ask entsprechend setzen.
- Die Dringlichkeit großer gleichgerichteter Market Orders zeigt, dass die Information neu und nicht weit bekannt ist.
- Für Aktien und Futures lässt sich aus jedem Tick, also Änderungen von Best Bid, Ask sowie Transaktionspreis und -größe, bestimmen, ob am Bid mit negativem oder am Ask mit positivem Orderflow gehandelt wurde.
- Im Devisenmarkt melden die meisten Dealer keine Transaktionspreise; für diese Strategie kann auf Währungsfutures ausgewichen werden.
- Weis plottet die Differenz zwischen Aufwärts- und Abwärtsvolumen je Zeitperiode als Histogramm und verwendet dafür tatsächliches Volumen, nicht Tick-Volumen.
- Nicht alle Werte sind bedeutsam; größeres Gewicht liegt auf den größeren Ausschlägen.
- Von Tag 1 bis Tag 47 dominierte der Netto-Kauf den Anstieg.
- Ein großer Sprung im Netto-Abwärtsvolumen zeigt, dass die Aktie auf Angebot trifft, und verstärkt die bärische Botschaft der schweren Gesamtvolumen.
- Ein höherer Schluss mit Schub im Netto-Aufwärtsvolumen legt weiteren Anstieg nahe; fehlt am nächsten Tag die Fortsetzung, gerät die Aktie in Gefahr.
- Sind die Netto-Aufwärtsvolumina der wenigen Aufwärtsbars im Abverkauf klein gegen die Netto-Abwärtsvolumina, läuft die kumulative Netto-Volumenlinie im Gleichschritt mit dem Preis.
- Im Abverkauf von Bar 1 bis Bar 22 gab es nur sieben Aufwärtsbars.
- Neben dem normalen Delta, das auf einer horizontalen Achse mit dem Wert 0 positiv oder negativ gezeichnet wird, gibt es die akkumulierte Variante, die fortlaufend gezeichnet wird, ohne diese horizontale Achse zu berücksichtigen.

## Funktionsweise

- Es werden alle Delta-Daten gesammelt und jeder folgende Balken zum vorherigen addiert. Die Summen erscheinen als Balkenserie.
- Ist der Orderflow je Transaktion bestimmt, lässt sich der kumulative oder der durchschnittliche Orderflow über ein Look-back-Fenster berechnen.
- Dieser Wert wird benutzt, um vorherzusagen, ob der Preis steigt oder fällt.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen


## Beispiele


## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- A Complete Guide to Volume Price Analysis.pdf, S. 153–157 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-009-p153-p157|S. 153–157]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Trades About to Happen_ A Modern Adaptation of the Wyckoff Method.pdf, S. 121–129 → [[Trading/Pilot/blocks/trades-about-to-happen/trades-about-to-happen-block-011-p121-p129|S. 121–129]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]

## Verwandte Themen
