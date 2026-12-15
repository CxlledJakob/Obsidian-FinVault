---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Positionsgröße"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-14
---

# Volatility Sizing


## Kurzdefinition

- Volatility Sizing in der üblichen Risk-Parity-Konstruktion setzt die Positionsgröße eines Assets mit dem Kehrwert seiner Volatilität an und gleicht so die Risikoexposition über die Assetklassen an.

## Kernaussagen

- Stops, Gewinnziele und Positionsgrößen werden an die Volatilität angepasst: kleinere Gewinne und Verluste in niedriger Volatilität, größere, wenn die Volatilität expandiert.
- Jede unveränderliche Regelmenge für Stops, Ziele und Größe ohne diese Anpassung erzeugt bei Volatilitätswechseln stark unterschiedliche Ergebnisse und emotionale Volatilität.
- Risiko und Belohnung sind proportional. Innerhalb der eigenen Risikotoleranz zu handeln soll verhindern, dass die Schwankungen die Sicht und die Entscheidungen ändern. Der Risikoappetit zeigt sich in der Positionsgröße und in der Wahl der Märkte.
- Die Positionsgröße zu verdoppeln hat auf den Pfad der Renditen dieselbe Wirkung, wie die Handelsgröße konstant zu halten, wenn sich die Marktvolatilität verdoppelt.
- Das ist ein Dilemma für Trader, die Positionen über viele Tage und Wochen halten, und eine Herausforderung für Daytrader, die in verschiedenen Teilen des Handelstags verschiedene Volatilitätsmuster erleben.
- Das Risiko an die Volatilität des Marktes anzupassen ist ein Weg, die Einsatzgröße so zu steuern, dass wenige Verluste nicht die Gewinne vieler Tage und Wochen auslöschen.
- Der optimale Kelly-Anteil eines Ornstein-Uhlenbeck-Titels ist die Überschussdrift geteilt durch die Varianz, also umgekehrt proportional zur Varianz.
- Ein Rückgang der Volatilität erhöht diesen Anteil und damit den Hebel.
- Bei Zinssatz null entspricht eine Überschätzung der Volatilität um ein Prozent ungefähr einer Unterschätzung der Drift um zwei Prozent.
- Positive Korrelation reduziert die Summe der Absolutbeträge der Anteile, also den Bruttohebel über die Assets.
- Der zeitstetige Kelly-Anteil, der in der sicheren Region nur auf den Überschuss über c/r angewendet wird, ist (μ − r)/σ² und damit umgekehrt proportional zur Varianz der riskanten Aktie.
- Die überlebensoptimale Quote in der Gefahrenzone ist bei einer Aktie dagegen unabhängig von σ². Erst bei mehreren Aktien gehen Varianzen und Kovarianzen in diese Quote ein.

## Funktionsweise

- Weil mehr Kapital in die weniger volatilen Assets fließt, bräuchte ein Aktien-Anleihe-Portfolio mindestens 70 Prozent in Anleihen, damit Anleihen und Aktien dieselbe Risikoexposition haben.
- Lookback-Intervall und Frequenz der Volatilitätsmessung müssen gewählt werden. Diese Wahl führt Data-Snooping-Bias ein.
- Volatilität und Korrelation sind instabil und nichtstationär. Ihre Verwendung erzeugt Schätzrisiko und mögliche Instabilität des Portfolios.
- Die einfachere, nichtparametrische Variante gewichtet die Assetklassen gleich: MSCI US, lange Treasuries, REITs, Credit Bonds und Gold. Gold hat die höchste Volatilität und stellt nur 20 Prozent. Anleihen sind zweimal vertreten und stellen 40 Prozent. Die Aktienexposure liegt dazwischen.
- Credit Bonds liefern eine Kreditrisikoprämie bei weniger Durationsrisiko als lange Treasuries. REITs verbinden reale Assets mit Aktienrisiko. Gold ist eine reale Exposure, verschieden von Immobilien.
- So wird das Risiko zwischen Festzins, Aktien und realen Assets ohne zusätzliche Volatilitätsschätzung ausbalanciert. Zwölfmonatiges absolutes Momentum senkt und egalisiert die Exposition danach über alle Klassen.
- Wegen dieser Abschwächung des Abwärtsrisikos wird Risk Parity erreicht, obwohl Festverzinsliche auf höchstens 40 Prozent begrenzt bleiben.
- Das Parity-Portfolio mit absolutem Momentum hält 1974 bis 2012 insgesamt und je Dekade die höchste Sharpe Ratio und den niedrigsten Drawdown und korreliert maßvoll sowie nahezu gleich mit Aktien und mit Anleihen.
- Risk Parity passt die Allokationen auf dieselbe Volatilität an und setzt oft Hebel ein, um niedrigere erwartete Renditen aus großen Festzinsquoten auszugleichen.
- Die Positionsgröße wird an die Volatilität angepasst, damit Verluste vorhersagbarer werden und bei gleicher Volatilitätsgewichtung statistisch dieselbe Wahrscheinlichkeit haben.
- N ist diese Volatilität, der 20-Tage-exponentielle gleitende Durchschnitt der True Range, und misst die durchschnittliche Preisbewegung über 20 Tage.
- N ist eine Bewegung von einer Standardabweichung. Der empfohlene Stop für die Größenrechnung ist 2N, zwei Standardabweichungen.
- Für diskretionäre Trader ist die genaue Art der Anpassung, nachdem N und die Unit Size feststehen, eine persönliche Präferenz. Läuft die Position dagegen, wird am festgelegten Punkt der Verlust genommen.

## Voraussetzungen


## Anwendung im Trading

- Bei niedrigem Wachstum und niedriger Inflation können die größer dimensionierten Anleihepositionen das Portfolio tragen. Bei hoher Inflation und hohem Wachstum können Aktien und REITs es tragen.

## Regeln und Kriterien

- Bei 1N liegt die Chance, an einem Tag ausgestoppt zu werden, bei etwa 16 Prozent, nur die linke Seite gezählt, einmal alle 6,25 Tage. Die Prognose kann richtig sein und der Stop greift trotzdem fast an jedem sechsten Tag.
- Bei 2N sind es rund 2 Prozent, 2,3 von 100 Tagen oder einmal alle 43,5 Tage. So ist das Risiko je Unit bekannt, ohne so eng zu stoppen, dass richtige Trades zu oft ausgestoppt werden.
- Aus dem 2N-Abstand und dem Dollarverlust je Unit wird die Kontraktzahl oder das Nominal zurückgerechnet. Eine Unit sind 25 Basispunkte, im Beispiel 250.000 Dollar auf 100 Millionen Dollar.
- Bei Ausgleichspositionen mit umgekehrter Korrelation wird zusätzlich die gemeinsame N der kombinierten Positionen gerechnet.
- Bei expandierender Volatilität über die letzten 20 Tage wird die Größe angepasst, die Stops werden weiter und die Ziele höher, und die Trades dürfen mehr atmen.
- Bei bescheidener Volatilität über die letzten 20 Tage liegen Ausführung, nähere Stops und enge Ziele im Vordergrund, und Gewinne werden aggressiver mitgenommen.
- Beim Wechsel zwischen Märkten oder Titeln mit verschiedenem Volatilitätsmuster werden Stops, Ziele und Positionsgrößen ebenfalls angepasst, sonst wird zu schnell ausgestoppt, das Ziel verfehlt, oder es entstehen überproportionale Gewinne und Verluste.
- Welche Futures-Kontrakte handelbar sind, hängt von ihrem Preis, ihrer Volatilität und der Kontogröße ab.
- Bei 50.000 Dollar und 1.000 Dollar Maximalrisiko ist Gold mit einer durchschnittlichen Tagesrange von etwa 30 Dollar, also 3.000 Dollar je Kontrakt, nicht mit einem sinnvollen Stop haltbar. Mais mit etwa 10 Cent Tagesrange, also 500 Dollar je Kontrakt, lässt Durchhaltevermögen.
- Dieselbe Fähigkeit, die halbe Tagesrange zu fangen, brächte in Gold etwa 1.500 Dollar je Kontrakt und in Mais etwa 250 Dollar. Die größere Dollarschwankung ist kein Grund, den volatileren Kontrakt zu nehmen, wenn der Stop nicht ins Risikolimit passt.
- Silber und Weizen können technisch gleich aussehen und beide 2:1 bieten. Silber setzt 4.075 Dollar je Kontrakt aufs Spiel, Weizen 500 Dollar. Die Dollarvolatilität, nicht das Chartbild, entscheidet über die Zulässigkeit.
- Passt der große Kontrakt nicht, kann ein Mini die Dollarschwankung senken. Der Silber-Mini über 1.000 Unzen riskiert 815 Dollar statt 4.075 Dollar. Gold-Minis decken 20 Unzen statt 100.
- Für Anfänger ohne besonderen Markt eignen sich Mais, Zucker und in einem ruhigen Jahr Kupfer, weil sie liquide, volatil und nicht zu teuer sind. Wer die Fundamentaldaten kennt, startet in dem zugehörigen Markt, etwa Vieh, Holz oder Zinsen.

## Risiken und Grenzen

- 1.000 Aktien einer Small-Cap-Tech-Firma und 1.000 Aktien eines Dow-Titels zum selben Preis sind nicht dasselbe. Das höhere Beta lässt Gewinne und Verluste des Tech-Trades die des Large-Cap-Trades überragen.
- Ein sehr großer Einzelgewinn ist oft schlecht gemanagtes Risiko, weil eine volatile Position zu aggressiv bemessen wurde.
- In gesunkener Volatilität Positionen zu verdoppeln, während die Gelegenheit austrocknet, hat allein erhebliche Verluste erzeugt.
- Üblich ist, Volatilität mit Gelegenheit gleichzusetzen und die Handelsgröße und das Risiko zu erhöhen, wenn die Märkte volatiler werden. Das verstärkt die Schwankungen des Kontos stark und spielt mit den Emotionen.
- Im Zahlenbild entspricht ein ES-Kontrakt auf 20.000 Dollar etwa 50 Basispunkten Tagesvariation, drei Kontrakte 1,5 Prozent und zehn Kontrakte 5 Prozent.

## Beispiele


## Unterschiedliche Quellenpositionen

- Short-Volatilität kann die implizite Volatilität senken und darüber den optimalen Kelly-Anteil weiter erhöhen, bis die Hebelreibung den Prozess umkehrt.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 72–86 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-006-p072-p086|S. 72–86]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-017-p305-p324|S. 305–324]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-023-p419-p438|S. 419–438]]
- The New Trading For a Living.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-016-p286-p305|S. 286–305]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-002-p020-p039|S. 20–39]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 39–40 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-003-p039-p040|S. 39–40]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]

## Verwandte Themen
