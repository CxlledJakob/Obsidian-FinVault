---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Transaktionsfluss"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Footprint Chart


## Kurzdefinition

- Wenn die meisten vom Order Flow sprechen, meinen sie den Footprint: Er zeichnet die bereits ausgeführten Orders des Tapes und legt wie eine Lupe in die Kerzen, wie viele Kontrakte auf jedem Preisniveau ausgeführt wurden.
- Die Volume-Ladder-Darstellung des Footprints zeigt die Zahl der ausgeführten Kontrakte in den Spalten BID und ASK und das je Preisniveau innerhalb der Kerze gehandelte Volumen als Histogramm.

## Kernaussagen

- Order Flow ist der allgemeine Begriff für den Fluss der Orders; der Footprint ist der Abschnitt, der die ausgeführten Orders je Preisniveau zeigt.
- Sein Vorteil ist, die Interaktion von Käufern und Verkäufern maximal detailliert zu quantifizieren und zu sehen, in welcher Spalte mehr Volumen gehandelt wird.
- Nach der Art der Daten lässt er sich mit Zeit-, Range-, Volumen- und Rotationskerzen aufsetzen.
- Die Darstellungsprotokolle sind Profile, Delta, Imbalance, Histogramm, Ladder oder BID/ASK.
- Er ist stark konfigurierbar und sucht in den je Preisniveau ausgeführten Orders nach Imbalances, Übernahmen, Initiativen, unvollendeten Auktionen, Clustern und Big Trades.
- Wer die Orderkreuzung genau kennt, kommt zu dem Schluss, dass die Analyse sehr subjektiv ist und ein Handel nur mit diesem Werkzeug nicht ratsam ist.
- Drei Grundlagen des Orderflusses lauten: Ein Kauf wird mit einem Verkauf gematcht und umgekehrt, eine aggressive Order mit einer passiven, und in BID und ASK erscheint nur die Aggressivität.
- Die angezeigte Spalte hängt von der initiierenden Order ab: Buy-Market mit Sell-Limit steht in der ASK, Sell-Market mit Buy-Limit im BID.
- Nicht alles in der ASK ist Kaufdruck und nicht alles im BID Verkaufsdruck, weil dieselbe Handlung je nach Ordertyp in verschiedenen Spalten erscheint und die Absicht unbekannt bleibt.
- Im Footprint einer bullischen Entwicklung liegt an der Spitze eine Imbalance zugunsten des Ask, im Text als grüner Boden bezeichnet, mit sofort anschließender Abwärtsdrehung.
- Die Lesarten sind gefangene Käufer, Stop-Loss-Ausführungen von Longs, Gewinnmitnahmen von Longs und passiver Verkäufereinstieg über Sell Limits; am wahrscheinlichsten ist etwas von allem.
- An dieser Stelle ist das Delta höchstwahrscheinlich negativ und zeigt eine Divergenz.
- In Echtzeit lässt sich der wahre Ursprung der Ausführungen nicht bestimmen. Order Flow bleibt hochgradig subjektiv, besonders ohne genaues Verständnis der Orderkreuzung.
- Objektiv ist nur, dass eine Ausführung in der Ask-Spalte eine Kreuzung aus Buy Market und Sell Limit ist. Eine Kreuzung im Bid ist Sell Market gegen Buy Limit.
- Ein Stop Loss eines Buy Market gegen ein Take Profit eines Sell Limit erscheint im Ask, obwohl beide aus dem Markt sind und kein Kaufdruck hinzukommt. Die entsprechende Kreuzung im Bid erzeugt keinen neuen Verkaufsdruck.
- Wer ein bärisches Szenario sucht oder bereits short ist, deutet große Ask-Orders leicht als gefangene Käufer, weil das die eigene These stützt.
- Solche Imbalances treten in jedem Chartabschnitt auf und bieten allein keinen Vorteil. Die Footprint-Analyse ist dem Kontext der Wyckoff-Methode unterzuordnen.
- Der Preis-und-Volumen-Händler sieht dieselbe Stelle als Divergenz von Aufwand und Ergebnis, viele Ausführungen mit wahrscheinlich steigendem Volumen und enger Spanne, bestätigt durch die Abwärtsdrehung, und kommt mit weniger Stress zum selben Schluss.
- Der Footprint visualisiert den Order Flow und zeigt, was innerhalb der Kerzen geschieht, bevor die Orders gesendet werden.
- Die Fallstudien bauen die Lesart von Volume Profile und Order Flow in den Handelsplan ein.

## Funktionsweise

- Die Footprint-Analyse kann je nach Darstellungsprotokoll auf verschiedene Weise erfolgen.
- Der Orderflow wird diagonal und nicht horizontal gelesen, weil die Teilnehmer auf unterschiedliche Weise handeln können.
- Käufer liegen passiv auf dem BID oder greifen das ASK aktiv an. Verkäufer platzieren Gebote auf dem ASK oder greifen das BID mit Market-Orders an.
- Es gibt mit BID und ASK zwei Preise und keinen einzelnen Preis, an dem alle gleichzeitig handeln. Deshalb ist die diagonale Lesart die passende.
- Stärke oder Schwäche auf einem Preisniveau wird immer über diagonal nach oben ausgeführte Orders verglichen: ein Niveau der BID-Spalte gegen ein höheres Niveau der ASK-Spalte.

## Voraussetzungen


## Anwendung im Trading

- Orderflow innerhalb der Kerzen ist im Allgemeinen nur nützlich, wenn der Preis die Handelszonen erreicht, in denen die für den Einstieg erwarteten Imbalances gesucht werden. Alles bleibt dem Kontext unterworfen.
- Gesucht wird der Einstieg großer Händler, die Risiko nehmen, spekulieren und Positionen in eine Richtung eröffnen. Ob die beobachteten Orders wirklich direktional sind, lässt sich nie sicher wissen, deshalb bleibt das Werkzeug auf die Schlüsselzonen beschränkt.
- Die Footprint-Analyse wird nur in potenziellen Handelssituationen gemacht und sucht die Ereignisse einer wirksamen Marktdrehung: mögliche Übernahme und Initiative.
- Ist eine beendete Auktion im Footprint nicht erkennbar, wird das Volume Profile gelesen.

## Regeln und Kriterien

- Dieselbe Aktion, etwa eine bärische Drehung, kann auf viele Weisen im Footprint erscheinen. Manchmal sind Übernahme und Initiative sehr klar, manchmal nicht.
- In einer bestimmten Handelszone mit Kontext wird die Initiative in der erwarteten Richtung vor dem Visualisieren der Übernahme priorisiert, weil die Übernahme nicht immer echt erscheint.
- Für Order-Flow-Trader ist die Initiative unverzichtbar, die Übernahme nicht, weil die Spekulanten die Kontrolle endgültig aus dem Gleichgewicht bringen müssen.

## Risiken und Grenzen


## Beispiele

- Im Euro/Dollar vom 2. bis 6. Juli 2020 ist das Drehmuster zugunsten der Käufer auf dem Footprint die Delta-Rotation von minus 240 auf plus 183.
- Die bärische Kerze zeigt dort keinen klaren Prozess potenzieller Übernahme. Theoretische Muster erscheinen nicht immer gleich, deshalb braucht die Struktur Flexibilität.
- Das folgende Fortsetzungsmuster ist Kontrolle plus Test: die Kontrolle ist die maximale Handelszone innerhalb der bullischen Kerze, und der Test entwickelt sich genau an dieser Zone, bevor das Ungleichgewicht nach oben weiterläuft.
- Im Pfund/Dollar der Woche vom 29. Juni bis 3. Juli 2020 zeigen zwei Footprint-Kerzen positives Delta von 685 und 793 und Ungleichgewichte in der ASK-Spalte.
- Im S&P 500 vom 17. Juli 2020 wird der Footprint auf dem kürzeren Zeitrahmen nach dem Turning-Muster abgesucht, das das Ungleichgewicht zugunsten der Käufer anzeigt, die Positionen eröffnen.
- Dort ist die potenzielle Übernahme visuell, schwerer wiegt aber das Ungleichgewicht der bullischen Kerze mit relativ höherem Volumen als dem Durchschnitt und vergleichsweise sehr positivem Delta. Danach wird die Kauforder gesendet.
- Im US-Dollar/Kanadischer Dollar vom 22. Juli 2020 kann der Order-Flow-Chart den Kauftrigger bestätigen oder verwerfen. Gebraucht wird der aggressive Kauf über der Zone, weil der Preis noch weiterlaufen oder bärisch bleiben kann.
- Am potenziellen Spring erscheint das Ungleichgewicht in der ASK-Spalte als Signal, bevor Orders gesendet werden.
- Im Pfund/Dollar vom 3. August 2020 zeigt der Order-Flow-Chart am Ort die bärische Drehung mit viel Verkaufsaggressivität.
- Die letzte bullische Kerze legt eine Kaufübernahme nahe: hohes Volumen, viele ASK-Ausführungen und ausbleibende bullische Fortsetzung am oberen Docht.
- Das große negative Delta legt die Verkaufsinitiative nahe. Die folgende bärische Kerze mit weiter Spanne, gutem Volumen und Schluss an den Tiefs ist die SOWbar und bestätigt die Verkäuferkontrolle.
- Beim gescheiterten Reversal im Euro/Dollar vom 31. August 2020 kann eine Umkehr knapp über der Handelszone im Footprint den Short-Schluss oder, bei passendem längerfristigem Kontext, den Kauf der gescheiterten Umkehr stützen.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 153–172 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-009-p153-p172|S. 153–172]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 172–191 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-010-p172-p191|S. 172–191]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 229–248 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-013-p229-p248|S. 229–248]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 248–267 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-014-p248-p267|S. 248–267]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 305–324 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-017-p305-p324|S. 305–324]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 324–342 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-018-p324-p342|S. 324–342]]

## Verwandte Themen
