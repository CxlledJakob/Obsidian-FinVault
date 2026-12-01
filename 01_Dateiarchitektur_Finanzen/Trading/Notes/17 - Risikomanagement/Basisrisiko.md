---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Risikomessung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-01
---

# Basisrisiko


## Kurzdefinition


## Kernaussagen

- Futures verschiedener Fälligkeit haben verschiedene Preise. Selbst bei unverändertem Spot bleibt eine Rendite, weil alle Preise zum Spot konvergieren müssen. Das ist die Rollrendite, auch ohne tatsächliches Rollen in den nächsten Kontrakt.
- Die Gesamtrendite zerlegt sich in Spot-Rendite und Rollrendite. Im Modell ist F(t, T) = S(t) mal exp(γ(t − T)). Mit einem Spot S(t) = c mal e hoch αt ist die Gesamtrendite α plus γ.
- Backwardation heißt, nahe Kontrakte sind teurer als ferne, und die Rollrendite ist positiv. Contango heißt das Umgekehrte, und die Rollrendite ist negativ.
- Das Log-Marktwert-Signal eines Kalenderspreads, long der ferne und short der nahe Kontrakt, ist γ mal (T1 − T2) mit T2 größer als T1 und hängt im Modell nicht vom Spot ab, nur von der Rollrendite. Bei großem Abstand muss diese einfache Formel nicht gelten.
- Eine Produzenten-ETF kointegriert gewöhnlich mit dem Spot, wegen der Rollrendite aber nicht notwendig mit dem Future derselben Ware.
- Die Zeichnung mit geraden Log-Preisen ist nur eine Eselsbrücke: reale Log-Futures sind nicht linear in der Zeit, Kontrakte können sich vor dem Verfall schneiden, und der Spot zum Verfall ist nicht konstant.
- Futures-Renditen bestehen aus zwei Komponenten, der Spot-Rendite und der Rollrendite.
- Backwardation bedeutet positive Rollrendite, und ferne Kontrakte sind billiger als nahe Kontrakte; Contango bedeutet negative Rollrendite, und ferne Kontrakte sind teurer als nahe.
- Wegen der Rollrendite erzeugt Mean Reversion des Spotpreises nicht notwendig Mean Reversion des Futurespreises.
- Mean Reversion von Futures-Kalenderspreads gehandelter Basiswerte hängt von der Mean Reversion der Rollrenditen ab.
- Gleichung 5.7 gilt nur für einen Future, dessen Basiswert gehandelt wird; VIX ist keiner, und die Log-Preise der VX-Futures gegen die Restlaufzeit liegen nicht auf einer Geraden.
- Die 3:2:1-Hedge-Ratios des Crack Spreads folgen daraus, dass drei Barrel CL ungefähr zwei Barrel RB und ein Barrel Heizöl ergeben; das gilt nicht für alle Raffinerien.
- CL und BZ im Verhältnis 1:1 sind trotz verwandter Rohöle weit von stationär entfernt, weil BZ CL anhaltend geschlagen hat.
- Als wahrscheinliche Ursachen dieser Divergenz nennt der Text die steigende US-Ölproduktion, den Pipeline-Engpass in Cushing, Oklahoma, und das Embargo gegen iranisches Öl 2012, das Europa und damit BZ stärker traf als die USA.
- Contango, also nähere Futures billiger als fernere, entsteht durch Lager- und Transportkosten. Wer Gold im Tresor hält, verliert die Opportunitätskosten des Kapitals und zahlt Lagerkosten; beides wird an den Futures-Preis weitergegeben.
- Backwardation, also nähere Futures mit Aufschlag gegenüber ferneren, kann bei Angebotsknappheit entstehen. Als die Elfenbeinküste, der größte Kakaoexporteur, die Ausfuhr stoppte, war das nahe Angebot extrem knapp, und wer sofort Kakao wollte, zahlte eine hohe Prämie. Nach der Wiederaufnahme der Exporte wäre der Preis deutlich niedriger zu erwarten.
- Kurz vor der Ernte ist der agrarische Endbestand aufgezehrt und das kurze Angebot eng. Der Frontkontrakt handelt dann voraussichtlich mit Prämie gegenüber der neuen Ernte: sofort verfügbarer Mais kostet mehr als Mais aus der kommenden Ernte.
- Dieselbe Commodity-Kurve kann Contango und Backwardation zugleich zeigen. Direkt nach der Maisernte, wenn das Angebot am höchsten ist, ist der Future dieses Monats relativ zum späteren Verlauf des Erntejahres niedrig zu erwarten; Trag- und Lagerkosten erzeugen dann Contango. Im Jahresverlauf, wenn der Bestand schwindet, handeln die näheren Kontrakte vor der nächsten Ernte mit Prämie. Der Mais-Futures-Strip vom 30. September 2013 zeigt dieses Muster von Dezember 2013 bis Dezember 2016.
- Der ETF USO bildet den WTI-Kontrakt ab, unterliegt aber Contango und den Futures-Rolls. Je nach Haltedauer und gezahlten Gebühren entspricht seine Rendite nicht der des Futures-Markts.
- Brent ist eine etwas geringere Sorte als WTI und hat in den letzten Jahren dennoch mit Aufschlag zu WTI gehandelt. Die Nordsee ist erschöpft, Brent ist das marginale Fass, das aus dem Nahen Osten nach China und Indien verschifft wird, und die Nachfrage nach Brent ist deshalb aggressiver. Die Pipelines in Cushing sind weniger effizient und stauen Angebot, was WTI drückt. Dazu reagiert Brent am kurzen Ende stärker auf Angebotsschocks im Nahen Osten, etwa Iran oder Libyen.
- Der Crack Spread ist die Raffineriemarge zwischen dem Rohstoff Rohöl und dem verkaufbaren Fertigprodukt, etwa Benzin und Heizöl. Ist er hoch, laufen Raffinerien wie Valero, Tesoro und Sunoco gut. Verengt er sich oder wird er negativ, werden die Margen stark gedrückt, und die Raffinerien drosseln die Produktion.
- Weil die Benzinproduktion fast doppelt so hoch ist wie die von Heizöl, ist der 3:2:1-Crack der gebräuchlichste: drei Rohöl-Futures gegen zwei Benzin-Futures, RBOB, und einen Heizöl-Future. Weitere übliche Verhältnisse sind 2:1:1 und 5:3:2. CRKS ist der Bloomberg-Schirm der wichtigsten Crack Spreads. Häufig beobachtet wird der Spread aus WTI Cushing gegen RBOB und Heizöl im Hafen von New York.
- Den Crack Spread bewegen Angebotsstaus in Cushing und andere Faktoren des WTI-Preises, die Fahrnachfrage nach Benzin, Stillstände von Raffinerien und Hurrikane, die Raffinerien und Angebot lahmlegen.
- Die Heizöl-Futures stellen ab dem Liefermonat Mai 2013 auf eine neue Sorten- und Qualitätsspezifikation um, die Fungible Grade 61 der Colonial Pipeline für schwefelarmes Diesel, ein saubereres Heizöl.
- Benzin und Heizöl notieren in Cent je Gallone, Rohöl in Dollar je Barrel, und ein Barrel sind 42 Gallonen. Beispiel des 3:2:1 am 1. Juni 2012: WTI 83,23 Dollar, Benzin 265,68 Cent, Heizöl 262,79 Cent. 265,68 mal 2 mal 0,42 plus 262,79 mal 1 mal 0,42 gleich 333,54 Dollar. 83,23 mal 3 gleich 249,69 Dollar. Die Differenz von 83,85 Dollar gilt für drei Barrel, je Barrel sind das 27,95 Dollar theoretischer Crack.
- Die aktuelle Kapazität von Keystone liegt bei rund 400.000 Barrel täglich. Keystone XL würde 600.000 Barrel täglich hinzufügen, zusammen 1 Million, und den WTI-Brent-Spread voraussichtlich zusammendrücken. Der Angebotsstau in Cushing ist ein Hauptgrund, warum WTI trotz etwas höherer Qualität mit Abschlag zu Brent handelt.
- WTI, CL1 an der CME über die NYMEX, umfasst 1.000 Barrel; bei 100 Dollar je Barrel ist der Nominalwert 100.000 Dollar, Lieferung nach Cushing. Brent, CO1 an der ICE, umfasst ebenfalls 1.000 Barrel und ist nach Sullom Voe lieferbar, einer Insel nördlich von Schottland. Brent bepreist mehr als die Hälfte des international gehandelten Rohöls und reagiert am stärksten auf seewärtige Angebotsschocks. Die Optionen auf beiden Märkten sind sehr liquide.
- Für Rohölpreise und den Crack Spread ist das Angebot in PADD II und PADD III am wichtigsten, weil dort die meisten US-Raffinerien sitzen. Die Heizölnachfrage kommt überwiegend aus PADD I, deshalb ist die Nachfrage dieser Region für den Heizölpreis entscheidend.
- Selbst wenn einzelne Aktien bessere Substitute haben als der Markt insgesamt, bleibt Fundamentalrisiko ein Hindernis, weil die Substitute nicht perfekt sind und eine Wette auf relative Preise das idiosynkratische Risiko trägt, dass die Nachrichten der Short-Seite überraschend gut oder die der Long-Seite überraschend schlecht ausfallen.
- Wer Ford gegenüber General Motors und Chrysler für teuer hält, kann Ford leerverkaufen und eine Kombination aus General Motors und Chrysler kaufen und so das allgemeine Risiko der Autoindustrie abgeben, bleibt aber dem Risiko ausgesetzt, dass Ford überraschend gut und General Motors oder Chrysler überraschend schlecht abschneiden.
- Bei unvollkommenen Substituten wird die Arbitrage riskant; solcher Handel heißt gewöhnlich Risk Arbitrage, weil er die statistische Wahrscheinlichkeit und nicht die Sicherheit der Konvergenz der relativen Preise nutzt.
- Selbst Papiere mit identischen Dividenden in allen Zuständen sind für einen Arbitrageur, der das eine nicht in das andere umwandeln kann, keine perfekten Substitute, weil sich die relative Fehlbewertung ausweiten kann und er dann vielleicht liquidieren muss.
- Bei nur nahen statt perfekten Substituten wird die Arbitrage noch riskanter, weil die relativen Preise auch aus fundamentalen Gründen und nicht nur wegen des Sentiments auseinanderlaufen können.
- Froot und Dabora (1998) dokumentieren, dass Royal Dutch mit dem niederländischen Markt und Shell mit dem britischen Markt mitläuft, sodass der Arbitrageur Preisbewegungen beider Märkte ausgesetzt ist.
- Nach der Aufnahme einer Aktie in den Index lässt der Zusammenhang zwischen der Aktie und dem Ersatzportfolio nach, und der Hedge wird schlechter.
- Aktien, deren Renditen schwerer nachzubilden sind, erzielen am Ankündigungstag größere Renditen; in der Untersuchung ist der Marktindex das einzige Hedge-Asset, und die Preise reagieren stärker, wenn die Substitute weniger vollkommen sind (Wurgler und Zhuravskaya 1999, Abbildung 2.4).
- Zwei Schuldtitel desselben Staates in verschiedenen Währungen können nach Absicherung des Wechselkursrisikos identische Cashflows haben und dennoch zu unterschiedlichen Preisen handeln, weil ein selektiver Ausfall nur eines Titels sie zu unvollkommenen Substituten macht.
- Der russische Inlandsschuldenausfall vom August 1998 hat gezeigt, dass solche selektiven Ausfälle möglich sind und dass die Währungshedges selbst dem Ausfall der Gegenpartei unterliegen.
- Der Hedge aus Kauf eines unterbewerteten Closed-End-Fonds und Leerverkauf seines Portfolios verliert, wenn sich der Abstand von Fondspreis und Nettoinventarwert nach Aufbau der Position weitet, auch wenn der Hedge machbar und kostenlos ist und der Horizont nur endlich ist.
- Zur Unvollkommenheit dieses Hedges gehören die schwierige exakte Nachbildung des Fondsportfolios und die Zinsen auf geliehene Wertpapiere; Pontiff (1996) findet im Querschnitt, dass höhere derartige Kosten mit größerer Fehlbewertung des Fonds gegenüber seinem Portfolio einhergehen.
- Die in Japan gezeichneten und in Privatgeschäften an US-Anleger verkauften Puts auf den japanischen Aktienmarkt waren theoretisch ein attraktiver, aber ungenauer Hedge für jedes Aktienportfolio.
- Ein Hedge eines diversifizierten Portfolios großer Aktien durch den Verkauf einer passenden Menge S&P-500-Index-Futures beseitigt Gewinne und Verluste aus breiten Marktbewegungen; der Anlageerfolg hängt danach davon ab, wie die eigenen Bestände gegenüber dem Markt abschneiden.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Für Aktien oder Anleihen als Ganzes gibt es kein Ersatzportfolio und deshalb keine risikolose Absicherung, wenn die ganze Klasse fehlbewertet ist (Figlewski 1979, Campbell und Kyle 1993).

## Beispiele

- Wer eine in den S&P 500 aufgenommene Aktie verkauft und ein Ersatzportfolio kauft, hat keinen risikolosen Trade: Indexer können die Aktie weiter relativ nach oben kaufen, und das Ersatzportfolio kann sich aus fundamentalen Gründen relativ verschlechtern.
- Wurgler und Zhuravskaya (1999) messen die Substitute im Geist von Roll (1988) danach, wie viel der vergangenen Rendite sich nachbilden lässt, und finden, dass sich selbst historisch schwer Portfolios bauen lassen, die mehr als 25 Prozent der Varianz mit der aufgenommenen Aktie teilen.
- Die japanischen Puts waren viel billiger als Puts auf den US-Markt und boten deutlich mehr Potenzial, falls Japan auf historische Bewertungsniveaus fiel, weil der Markt nach US-Kriterien erheblich überbewertet war.
- Bis Mitte 1990 war der japanische Aktienmarkt um 40 Prozent gegenüber den Niveaus weniger Monate zuvor gefallen, und die Put-Halter verdienten je nach Kontraktbedingungen ein Vielfaches des Einsatzes; der Rückgang ging nicht mit einem wesentlichen Fall der US-Kurse einher, sodass die Puts kein nötiger Hedge der US-Bestände waren, sondern eine gute Anlage, die unter anderen Umständen als Hedge hätte dienen können.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-011-p191-p210|S. 191–210]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-012-p210-p229|S. 210–229]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 58–77 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-004-p058-p077|S. 58–77]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 115–134 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-007-p115-p134|S. 115–134]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-002-p020-p039|S. 20–39]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-011-p191-p210|S. 191–210]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 286–305 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-016-p286-p305|S. 286–305]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 457–476 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-025-p457-p476|S. 457–476]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 229–248 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-013-p229-p248|S. 229–248]]

## Verwandte Themen
