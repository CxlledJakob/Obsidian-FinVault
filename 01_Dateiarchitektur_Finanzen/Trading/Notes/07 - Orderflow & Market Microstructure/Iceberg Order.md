---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Mikrostruktur"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Iceberg Order


## Kurzdefinition

- Eine Iceberg-Order zeigt dem Markt nicht das gesamte Geschäft auf einmal. Zu jedem Zeitpunkt ist nur die Spitze sichtbar, der größere Teil bleibt verborgen. Daher der Name.

## Kernaussagen

- Solche Algorithmen, die das ganze Geschäft nicht auf einmal zeigen, waren früher eher ausgefeilten algorithmischen Hedgefonds vorbehalten und stehen jetzt den meisten institutionellen Händlern zur Verfügung.
- Eine Iceberg-Order zerlegt eine große Limit-Order in kleinere Portionen, um die wirkliche Größe der ursprünglichen Order zu verbergen.
- Genutzt wird sie vor allem von institutionellen Händlern, die eine riesige Zahl Kontrakte in einer gegebenen Preisspanne passiv ausführen wollen, über Algorithmen mit dieser Technik, ohne den Preis gegen sich zu drehen.
- Hinter einer solchen Order steht nur eine Quelle, ein einzelner großer Händler, nicht eine Ansammlung von ihnen.
- An der Oberfläche liegt eine scheinbar normale Kontraktzahl, aber sie ist nur ein Teil einer viel größeren Order, und nach der Füllung dieses Teils legt die große Order schnell nach.
- Das klarste Bild einer Übernahme: Viele aggressive Käufer drücken die ASK, alle diese Buy-Markets kreuzen die Sell-Limits des Icebergs, und der Preis darf nicht nach oben.

## Funktionsweise

- Eine Iceberg-Order wird eingesetzt, wenn die Summe sehr groß ist und den Markt nicht beeinflussen soll: sie stellt eine kleinere Limit-Order und nach jeder Ausführung erneut eine Limit-Order desselben Werts.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Wird eine Limit-Order einer bestimmten Größe gefüllt und sofort am selben Preis von einer Order exakt derselben Größe abgelöst, kann das eine Iceberg-Order anzeigen und eine versteckte Unterstützungs- oder Widerstandslinie markieren.

## Risiken und Grenzen


## Beispiele

- Wer 1.000 Merrill Lynch kaufen will, kann mit einer Iceberg-Order die 700 angebotenen Stücke bis 75,44 kaufen und danach 100 Stück zu 75,44 bieten. Wird dieses Gebot ausgeführt, bietet das System automatisch wieder 100 Stück zu 75,44, bis die gesamte Order gefüllt ist.
- Im sichtbaren Buch von Merrill Lynch, MER, um 9:13 CST am 24. August 2007 würde ein Kauf von 1.000 Stück zu einem Schnitt von 75,475 gefüllt: 200 zu 75,44, 500 zu 75,45 und 300 zu 75,54. In der Wirklichkeit ist die Ausführung oft besser, unter anderem weil Iceberg-Orders und andere nicht vollständig gezeigte Orders Größe verbergen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
