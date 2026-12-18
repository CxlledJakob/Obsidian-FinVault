---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/18 - Positionsmanagement/18 - Positionsmanagement|18 - Positionsmanagement]]"
weitere_hauptthemen: []
unterthema: "Trade Management"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Gewinnziel


## Kurzdefinition

- Das Gewinnziel ist die obere horizontale Barriere der Gewinnmitnahme in der Triple-Barrier-Methode.
- Das Gewinnziel ist die positive Schwelle, bei deren Erreichen die offene Gelegenheit geschlossen wird.
- Das Gewinnziel ist die positive Auszahlung einer Wette, die mit der Trefferwahrscheinlichkeit eintritt.
- Take Profit und Stop Loss sind dieselben zuvor beschriebenen Ordertypen und erhalten beim Schließen nur einen anderen Namen, um Gewinn und Verlust zu unterscheiden.

## Kernaussagen

- Nach dem Bruch werden die verlassenen Stauzonen zu einfachen Zielen für das Führen und Schließen von Positionen.
- Sie sind eine sichtbare Karte der Stellen, an denen der Markt kämpfen, drehen oder Unterstützung finden kann.
- Unterstützung und Widerstand dienen damit als Ziel für den Ausstieg, nicht nur als Einstiegssignal.
- Gewinnmitnahme und Stop-Loss sollen eine Funktion des Risikos der Wette sein.
- Liegt die feste Schwelle weit über der herrschenden Volatilität, ist das Ziel zu hoch, liegt sie weit darunter, ist es zu niedrig.
- Die Breite der oberen Barriere ist der Faktor ptSl[0] mal dem Ziel trgt.
- Ist dieser Faktor 0, gibt es keine obere Barriere.
- Wird die obere Barriere zuerst berührt, erhält die Beobachtung das Label 1.
- Dieselbe Schwelle unabhängig von der beobachteten Volatilität ist ein Grund, die Fixed-Time-Horizon-Methode in den meisten Fällen zu meiden.
- Eine Ersatzschwelle ist ein variables Sigma, geschätzt als rollierende exponentiell gewichtete Standardabweichung der Renditen.
- Volumen- oder Dollar-Bars halten die Volatilität näher an der Konstanz.
- Ohne bekannte Marktseite müssen die horizontalen Barrieren symmetrisch sein oder entfallen, weil Gewinnziel und Stop nicht unterscheidbar sind.
- Gewinnziel und Stop entsprechen den horizontalen Barrieren des Meta-Labeling.
- Bei einer Prognose von null und einer Halbwertszeit von 5 liegt das Leistungsmaximum bei kleinen Gewinnzielen und weiten Stops.
- Die optimale Regel hält das Inventar dann, bis ein kleiner Gewinn entsteht, auch wenn zwischenzeitlich das Fünf- oder Siebenfache als nicht realisierter Verlust ansteht.
- Bei Prognose null und kurzer Halbwertszeit verbindet die schlechteste Regel einen engen Stop mit einem hohen Gewinnziel.
- Auf der Diagonalen, auf der Gewinnziel und Stop symmetrisch sind, liegt die Performance am nächsten bei null.
- Bei Prognose 5 und Halbwertszeit 5 ist das optimale Gewinnziel um 6 zentriert, bei Stops zwischen 4 und 10, und das Gebiet hat eine rechteckige Form.
- Bei Prognose 5 und Halbwertszeit 10 liegt das optimale Gewinnziel um 5, und die guten Stops liegen zwischen 7 und 10.
- Bei Prognose 5 und Halbwertszeit 25 liegt das optimale Gewinnziel um 3, und die guten Stops liegen zwischen 9 und 10.
- Steigt die Halbwertszeit weiter, spreizt sich das Gebiet der besten Performance.
- Bei positiver Prognose gibt es anders als bei Prognose null kein symmetrisches Gebiet der schlechtesten Performance.
- Dasselbe qualitative Muster erscheint bei einer Prognose von 10, wenn die Halbwertszeit von 5 bis 100 steigt.
- Liefert die Strategie ein Gewinnziel, lässt sich der dazu passende Stop aus den Simulationen bestimmen.
- Gibt das Fondsmanagement einen maximalen Stop vor, lässt sich das dazu passende Gewinnziel bestimmen.
- Bei negativer Prognose ist die Heatmap das gedrehte Gegenbild der positiven Prognose, und Gewinne des einen Falls werden zu Verlusten des anderen.
- Der Fall mit negativer Prognose ist das umgekehrte Bild des Falls mit positiver Prognose, so wie der Verlust des Spielers der Gewinn des Hauses ist.
- Bei Prognose minus 5 und Halbwertszeit 5 liegt das schlechteste Gebiet um einen Stop von 6 und bei Gewinnzielen zwischen 4 und 10.
- Bei Prognose minus 5 und Halbwertszeit 10 spreizt sich das Gebiet der schlechtesten Performance, aus dem Rechteck wird ein Quadrat, und die Performance wird weniger negativ.
- Bei Prognose 5 und Halbwertszeit 50 spreizt sich das Gebiet guter Performance.
- Für einen Preis aus einem diskreten Ornstein-Uhlenbeck-Prozess gibt es nach der Vermutung genau eine Kombination aus Gewinnziel und Stop, die die Sharpe Ratio maximiert.
- Die für eine Ziel-Sharpe-Ratio nötige Trefferwahrscheinlichkeit hängt vom Gewinnziel, von der Verlustschwelle und von der Wettfrequenz ab.
- Für die Darstellung der nötigen Trefferwahrscheinlichkeit wird ein Gewinnziel von 0,1 zusammen mit einer Ziel-Sharpe-Ratio von 1,5 verwendet.
- Das Aufwärtspotenzial einer Mean-Reversion-Strategie ist durch die natürliche Gewinnobergrenze begrenzt, gesetzt als das Mittel, zu dem die Preise zurückkehren.
- Das Aufwärtspotenzial einer Momentum-Strategie ist unbegrenzt, außer es wird willkürlich eine Gewinnobergrenze gesetzt, was unratsam ist.
- Feste Ausstiegsziele beseitigen extreme Ergebnisse und verringern damit die Schwere der Ränder in der Stichprobenverteilung der Performancestatistik.
- Nur wenn Regeln an festen Zielen aussteigen, ist der Befund praktisch nützlich, dass eine leichtschwänzige Renditeverteilung den Data-Mining-Bias deutlich mindert; in den meisten Fällen bleiben Forscher an die vom Marktverhalten erzeugten Renditeverteilungen gebunden.
- Geld entsteht erst im geschlossenen Trade. Der bestmögliche Einstieg allein bringt keinen Dollar.
- Nie an einem vorher festgelegten Kursziel aussteigen. Der Markt läuft oft durch ein Ziel, manchmal erheblich. Ein Ausstieg am Ziel kann den weiteren Trend verpassen.
- Kursziele oder andere Bedingungen können ein Grund sein, den Schutzstop näher an den Markt zu ziehen, aber nie ein Grund, zu einem bestimmten Preis auszusteigen.
- Was man zurückgibt, weil der Markt vor dem Ausstieg ein kleines Stück gegen die Position läuft, soll durch die Fälle mehr als ausgeglichen werden, in denen er durch ein Kursziel trendet.
- Die mögliche Belohnung ist nie bekannt, sondern eine beste Schätzung eines Mindestkursziels, gewöhnlich optimistisch, um den Trade zu rechtfertigen.
- Es gibt keine feste Formel für Preisziele oder für die Momentum-Lage, die das Mitdenken beim laufenden Trade ersetzen würde. Manche Lehrer behaupten, das Geheimnis gefunden zu haben. Der Text sagt, sie haben es nicht.
- Preisziele werden nicht immer erreicht. Die Entscheidung folgt der wahrscheinlichen Lage bis zum letzten Bar.
- Einen kleinen Gewinn zu früh sichern, wenn ein großer Gewinn wahrscheinlich ist, widerspricht dem Trade-Ziel. Das Ziel nicht aus den Augen verlieren.
- Das Ziel des Tradings ist, Hochwahrscheinlichkeitsbedingungen zu identifizieren, nicht jedes Kursziel und nicht jeden Trend zu erfassen.
- Das minimale Gewinnziel der ersten Einheit kann das 50-Prozent-Retracement des vorangehenden Rückgangs sein.
- Die Hälfte einer Position kann an einem kleineren Retracement geschlossen werden, die zweite Einheit für ein weiter entferntes Ziel bleiben.
- Ein relativ kleiner Gewinn auf einer Einheit wird schnell mitgenommen, damit der Zwei-Einheiten-Trade auch bei einem Fehlschlag der größeren These netto vorn liegen kann.
- Das Aufwärtspotenzial einer Momentum-Strategie ist unbegrenzt, solange keine willkürliche Gewinnobergrenze gesetzt wird; eine solche Obergrenze ist unratsam.
- Das Aufwärtspotenzial einer Mean-Reversion-Strategie ist durch den Mean begrenzt, zu dem die Preise zurückkehren.
- Ohne Kauf auf Basis des inneren Werts fehlt die Grundlage für die Entscheidung, wann verkauft wird.
- Wer in Papieren über dem inneren Wert spekuliert, hat für Gewinnmitnahme oder Verlustbegrenzung nur das Kriterium, wie sie sich verhalten, und das ist kein Maßstab.
- Ein Covered Write kann einen Zielpreis für den Verkauf oder den Kauf des Basiswerts festlegen.
- Wer eine Aktie besitzt und ab einem bestimmten Kurs verkaufen will, verkauft einen Call mit diesem Ausübungspreis. Erreicht der Kurs den Strike, ist der Verkauf festgelegt. Erreicht er ihn nicht, behält der Investor die erhaltene Prämie.
- Wer kaufen will, wenn der Kurs um einen festgelegten Betrag fällt, verkauft einen Put mit Ausübungspreis gleich dem Zielkaufpreis. Fällt der Kurs unter den Strike, wird er zugeteilt und kauft. Fällt er nicht darunter, behält er die Put-Prämie.
- Unternehmen nutzen den Verkauf von Puts mit Ausübungspreis gleich dem gewünschten Rückkaufpreis für Aktienrückkäufe. Entweder kaufen sie die eigene Aktie zu diesem Preis zurück oder sie verdienen die Put-Prämie.
- Ein Zielpreis oder eine Gewinnobergrenze ist eine der vier üblichen Grundlagen eines Ausstiegssignals, neben fester Haltedauer, dem jüngsten Einstiegssignal und einem Stop-Preis.
- Ist das Papier mean-reverting, ist der fertige Zielpreis der Mittelwert der historischen Preise, µ in der Ornstein-Uhlenbeck-Formel.
- Dieser Zielpreis kann zusammen mit der Halbwertszeit als Ausstieg dienen. Ausgestiegen wird, sobald eines der beiden Kriterien erfüllt ist.
- Zielpreise lassen sich auch in Momentum-Modellen nutzen, wenn ein fundamentales Bewertungsmodell der Firma vorliegt. Weil diese Bewertung höchstens ungenau ist, sind sie dort schwerer zu rechtfertigen als bei Mean Reversion.
- Wäre der Gewinn über fundamentale Zielpreise so einfach, genügte es, täglich die Berichte der Aktienanalysten zu lesen.
- Ein Reversal-Modell kann einen Zielpreis oder eine Gewinnobergrenze empfehlen, wenn die Umkehr die gegenüberliegende Einstiegsschwelle erreicht.
- Eine von einem Mean-Reversal-Modell empfohlene Position über Haltedauer oder Gewinnobergrenze zu schließen ist deutlich sinnvoller als über einen Stop-Loss.
- Es ist schwer, eine Aktie über einen Gewinn von mehr als 200 Prozent zu halten, ohne sich gefährlich der Bullenmarkt-Psychologie zu ergeben (S. 324). Anders gesagt: Sei ein Anleger, kein Spekulant.
- Obwohl es keine obere Grenze für den Preis einer Wandelanleihe gibt, gibt es eine sehr reale Grenze für den Gewinn, den der Inhaber erzielen kann, solange er eine Anlageposition behält. Um einen größeren Gewinn zu suchen, muss er den bereits in der Hand liegenden Gewinn riskieren.
- Im Wandelbeispiel, Anleihe zu pari wandelbar in zwei Aktien zum Preis von 50, ist bei einer Aktie von 65 der Wandelwert 130. Der ursprüngliche Käufer steht dann vor dem Problem, dass der künftige Anleihepreis in weiten Grenzen ganz vom Kurs der Stammaktie abhängt.
- Die meisten Distressed-Anleger hielten das Bradlees-Paket nicht über die ganze Fahrt. Im März 1999 lag es bei 62 Cent, am 8. Juli 1999 bei 1,55 Dollar. Bis August 1999 waren die Aktien allein weit mehr wert als die alten Anleihen. Bradlees beantragte im Dezember 2000 ein zweites Mal den Konkurs und wurde diesmal liquidiert.
- Ist der High-Yield-Abstand auf dem engsten Stand, wie Anfang 2007 unter 200 Basispunkten, ist der Markt zu zuversichtlich über das Risiko, und es wird Zeit zu verkaufen. Ist er auf dem weitesten Stand, wie 1991 oder 2002, werden die Anleger für das Risiko reichlich bezahlt.
- Der Inhaber von Bezugsrechts-Warrants kann den spekulativen Gewinn in Kasse verwandeln und den Senior-Titel behalten. Bei einer Wandelanleihe muss er das ganze Papier verkaufen, um den Gewinn zu sichern. Bei einem Beteiligungstitel schützt nur der Verkauf des ganzen Titels den Hauptgewinn.
- Die Gewinnobergrenze einer niedrigpreisigen Anleihe gegenüber einer Stammaktie ist praktisch nur von geringer Bedeutung, weil der Stammaktienkäufer seinen Gewinn gewöhnlich nicht höher realisiert.
- Eine 4-Prozent-Anleihe zu 35 kann höchstens um etwa 70 Punkte oder 200 Prozent steigen. Ein durchschnittlicher Stammaktienkauf zu 35 lässt sich ohne Preisgabe an die Hausse-Psychologie nicht für einen größeren Gewinn halten.
- Ab ungefähr 70, bei Kupons von 4 Prozent oder mehr, beginnt das eigentliche spekulative Feld und bietet eine maximale Wertsteigerung von mindestens 50 Prozent der Kosten.
- Eine zeitliche Erhöhung des Wandlungspreises kürzt nicht nur den möglichen Gewinn derer, die später wandeln, sondern kann zur Wandlung zum falschen Zeitpunkt verleiten und damit einen ernsten Verlust riskieren.
- Bei einer Mengenstaffel soll der Senior-Titel in einer engen Spanne schwanken, während die Aktie steigt, weil früh und in großem Umfang gewandelt wird, sobald die Anleihe nur wenig über den ursprünglichen Kosten wert ist. Erst der letzte Block gibt den Titel frei, mit der Aktie unbegrenzt zu steigen.
- Gewinnziele können auf der Gesamtvolatilität des Marktes, auf klaren Unterstützungs- und Widerstandsniveaus und auf dem Zeitrahmen des gehandelten Musters beruhen.
- Viele Trades stützen sich auf historische Analysen der Wahrscheinlichkeit, bestimmte Preisniveaus zu erreichen: das Hoch oder Tief des Vortags und Pivot-Punkte aus Hoch, Tief und Schluss des Vortags. Diese Niveaus dienen als Ziele der Setups.
- Mit einem festen Ziel vor Augen ist es leichter, beim Trade zu bleiben. Ohne vordefiniertes Ziel gerät man leicht in die Tick-Bewegungen und handelt aus Angst und Gier, die mit der ursprünglichen Idee nichts zu tun haben.
- Im eigenen Mustervergleich lag die bessere Performance bei kürzer gehaltenen Trades mit klaren Zielen und Stops.
- Ein häufiges Muster ist, aus Leistungsangst Gewinntrades vorzeitig zu kappen.
- Der Blick auf den P/L einer großen Position kann dazu führen, Gewinne zu schnell mitzunehmen, um einen sicheren Gewinn zu verbuchen.
- Ist die Angst gemeistert, die über selbstschädigendes Selbstgespräch läuft, laufen die Trades eher bis zu den vorgesehenen Zielen.
- Aus Angst vor Verlust wird es unmöglich, Trades bis zum logischen Stop-Loss oder bis zum Gewinnziel zu halten. Die Sorge, einen Gewinn zu schützen oder einen Verlust zu verkleinern, lässt dem Plan vorgreifen und führt zum frühen Ausstieg.
- Der Preis dieses Musters ist, nie voll an der Oberseite der eigenen Ideen teilzunehmen und im Gewinn- und Verlustverlauf herumzuhacken.
- Solange das Muster ausgeführt wird, bleibt man nicht in Kontakt mit der Verlustangst und kann sie nicht meistern. Die Wiederholung verstärkt das Muster.
- Ist die Position richtig bemessen und das Chance-Risiko in Stops und Zielen angemessen, wird entweder das Ziel erreicht und das Geld verdient, oder der Ausstieg erfolgt am vorbestimmten Stop. Keines von beiden ist katastrophal.
- Verlusttrades in choppy Phasen drehten, bevor die fernen Ziele erreicht waren.
- Ein Trader gab das ursprüngliche Ziel auf, wartete auf die Hochwassermarke und nahm den Gewinn oft auf dem ersten Rebound.
- Die Position lief danach ohne ihn zum Anfangsziel.
- Viele zielen darauf, nicht zu verlieren, statt die Gewinne zu maximieren, und werden dadurch aus guten Trades geschüttelt.
- Eine vollständig geformte Trade-Idee enthält nicht nur ein Einstiegs-Setup, sondern auch ein Gewinnziel; zu oft bleibt das Ziel unausgesprochen, obwohl es im Kern jeder Idee liegt.
- Ein Trade ergibt nur Sinn, wenn erwartet wird, dass die Preise sich in der angenommenen Weise so weit bewegen, dass das relativ zum eingegangenen Risiko bedeutsam ist.
- Wie Geschäfte Zielrenditen auf ihre Investitionen setzen, setzen Trader Zielrenditen auf ihre Trade-Ideen.
- Das Ziel definiert die mögliche Bewegung zugunsten; der Stop-Loss-Punkt fasst die adverse Bewegung, die vor dem Ausstieg hingenommen wird.
- Wer ohne klar definierte Ziele und Stop-Losses handelt, gleicht einem Wissenschaftler ohne klare Hypothese: man kann handeln, um zu sehen, was geschieht, aber das wird auf lange Sicht kaum profitabel sein.
- Browne definiert Wachstum als das möglichst schnelle Erreichen eines hohen Vermögensziels und löst zwei Varianten: minimale erwartete Zeit bis zum Ziel und maximale erwartete abgezinste Belohnung bei Erreichen des Ziels.
- Die optimalen Wachstumspolitiken investieren einen proportionalen Betrag des Abstands zur Gefahrenzone und ähneln damit den CPPI-Politiken von Black und Perold (1992).
- Ein Wachstumsmaß von MacLean, Ziemba und Blazenko ist die mittlere erste Durchgangszeit bis zu Vermögen mindestens U; ein Sicherheitsmaß ist die Wahrscheinlichkeit, U über dem Start zu erreichen, bevor L darunter erreicht wird.
- Die Überlebensaufgabe maximiert die Wahrscheinlichkeit, die sichere Region c/r vor dem Bankrottpunkt a zu erreichen. Für ein Zwischenziel b strikt unter c/r existiert eine optimale Politik.
- Diese Politik investiert einen konstanten Anteil des Abstands zum sicheren Punkt c/r, unabhängig vom konkreten Ziel b und vom Bankrottpunkt a, und wird mit Annäherung an b vorsichtiger.
- Browne (2000) misst die Rendite als erwartete Zeit bis zu Anlagezielen relativ zu einer Benchmark und maximiert sie unter einer Shortfall-Nebenbedingung.
- Die Graphen der Wachstum-Sicherheit-Analyse vergleichen die Wachstumsrate mit der Wahrscheinlichkeit, das höhere Ziel vor dem tieferen Niveau zu erreichen.
- In der sicheren Region minimiert die Kelly-Anlage des Überschusses über c/r die erwartete Zeit bis zu einem höheren Zielvermögen b, und eine verwandte konstante Überschussquote maximiert die erwartete diskontierte Belohnung für das Erreichen dieses Ziels.
- Die minimale erwartete Zeit beträgt (1/(r + γ)) ln((r b − c)/(r x − c)) und hängt nicht davon ab, dass die Anlagequote selbst vom Ziel b abhinge. Die Quote ist vom Ziel unabhängig.
- Ein Sicherheitsmaß ist die Wahrscheinlichkeit, ein Ziel U oberhalb des Startvermögens zu erreichen, bevor ein tieferes Niveau L erreicht wird. Verdoppeln vor Halbieren ist der Fall U = 2 y0 und L = y0/2.
- Ein weiteres Sicherheitsmaß ist die Wahrscheinlichkeit, ein vorgegebenes Vermögen bt bis zu einem festen Zeitpunkt zu erreichen.
- Die erwartete Erstpassagenzeit misst, wie lange es im Mittel dauert, ein bestimmtes Vermögensniveau zu erreichen, im Beispiel den Stand eines Millionärs.
- Die Wahrscheinlichkeit, ein festes Zielvermögen in einer festen Frist zu erreichen, wird am Beispiel von 200.000 Dollar in hundert Tagen illustriert.
- Für Blackjack, Lotto und den Jahresspread wird die Wahrscheinlichkeit berichtet, zu verdoppeln, zu vervierfachen, zu verdreifachen oder zu verzehnfachen, bevor das Vermögen halbiert wird.
- Im Lotto-Fall A dauert das Ziel 10 Millionen Dollar vor einem Fall auf 1 Million Dollar bei vollem Kelly im Mittel 22 Millionen Jahre, bei Half Kelly 384 Millionen Jahre und bei Quarter Kelly 915 Millionen Jahre, gerechnet mit 100 Ziehungen im Jahr. Im Fall B sind es 2,5, 19,3 und 482 Millionen Jahre.
- Ein mögliches Ziel ist, die Wahrscheinlichkeit des Totalverlusts innerhalb von N Versuchen zu minimieren; ein anderes, die Wahrscheinlichkeit zu maximieren, ein festes Ziel an oder vor dem N-ten Versuch zu erreichen.
- Die Wahrscheinlichkeit, das Ziel C irgendwann bis zum Versuch n zu berühren, wird über die Brownsche-Bewegungs-Formel für das Supremum genähert; die Näherung ist nur für großes n gut.
- Die Wahrscheinlichkeit, am Ende von n Versuchen über dem Ziel zu liegen, ist ein einfacheres Problem als das Berühren irgendwann bis n. Der nach diesem Kriterium optimale feste Bruch ist nicht der Kelly-Bruch.
- Die Strategie, die die Wahrscheinlichkeit maximiert, C bis zur Zeit n zu erreichen, setzt im Allgemeinen veränderliche Brüche, abhängig von Restzeit und Abstand zum Ziel.
- Die erwartete Zahl der Versuche bis zum Ziel C ist in stetiger Näherung (ln C)/g(f) und hat das eindeutige Minimum bei f*. Asymptotisch minimiert Kelly die erwartete Zeit: das Verhältnis der Kelly-Zeit zur größten unteren Schranke über alle Strategien geht mit wachsendem C gegen 1.
- Viele Trader betonen im Plan den Einstieg und nicht den Ausstieg und machen deshalb je Trade nicht genug Gewinn. Wer den Ausstieg nicht vor dem Öffnen durchdacht hat, hat das Risiko der Position nicht ausreichend berechnet.
- Ein richtig gebauter Low-Risk-Plan liefert die optimalen Gewinne innerhalb der eigenen Komfortzone. Die Gewinne zu maximieren heißt dann, den Plan zu befolgen.
- Ein Plan, der Jahr für Jahr 50 Prozent bringt und die Gewinne aufzinst, macht einen zu einem der besten Trader. Manche Pläne der Klienten von Tharp zielen auf dreistellige Jahresrenditen.
- Manche Trader verschenken große Gewinne, weil sie schon bei einem Gewinn von einem Dollar aussteigen.
- Tom Basso begrenzt nicht, wie viel er in einem Trade verdienen kann. Die Philosophie ist, Gewinne laufen zu lassen.
- Ein Trade, der in seine Richtung weiterläuft, sodass er nie aussteigen muss, wäre willkommen.
- Er steigt nicht an einem Kursziel aus, sondern über Trailing-Stops oder technische Stops. Sobald die getroffen werden, ist er draußen.
- Tharp nennt Kursziele neben Reversal-Stops, Trailing-Stops und technischen Stops als mögliche Form der Gewinnmitnahme und sagt, die Betonung gehöre entgegen der verbreiteten Meinung auf Stops und Ausstiege.
- Auf die Frage nach dem Ziel antwortete ein erfolgreicher Trendfolger: bis zum Mond. Er habe noch keins dort ankommen sehen, aber vielleicht eines Tages. Passt der Markt, bliebe er für den Rest des Lebens im Trade, sobald die Trendkriterien erfüllt sind.
- Fundamentalanalyse hat gegenüber der technischen Analyse einen klaren Vorteil bei der Bestimmung von Kurszielen. Technische Indikatoren geben Richtung und Timing und bleiben bei der Größenordnung kurz.
- LeBeau hat nach 30 Jahren noch keine technische Methode gefunden, die Kursziele gültig vorhersagt. Gute Fundamentalanalyse hilft, ungefähre Gewinnziele zu bestimmen.
- Mit fundamentalen Kurszielen soll eine grobe Idee entstehen, ob ein schneller kleiner Gewinn genommen oder auf ein großes langfristiges Kursziel gehalten wird. Die Genauigkeit ist begrenzt, aber schon die grobe Größenordnung ist ein großer Vorteil.
- Im besten Fall nennt die Fundamentalanalyse Richtung und allgemeine Größenordnung. Sie sagt selten, wann die Bewegung beginnt, und selten, wie weit die Preise genau laufen.
- Tritt der Worst Case nicht ein, soll das System so viel Gewinn wie möglich entstehen lassen und so wenig wie möglich davon zurückgeben. Das leisten nur die Ausstiege.
- Manche Systeme, zum Beispiel Elliott Wave, prognostizieren Gewinnziele. Ein zweiter Weg setzt das Ziel aus historischen Tests als bestimmtes Vielfaches des Anfangsrisikos, im Beispiel 4 R. Wird es erreicht, wird der Gewinn genommen oder ein viel engerer Stop gesetzt. Alle danach genannten Methoden lassen sich ab dem Ziel verengen.
- Ein Gewinn-Retracement-Ausstieg gibt nur einen festgelegten Prozentsatz des Gewinns zurück und verengt diesen Prozentsatz nach einem Meilenstein, etwa einem Kundenbericht oder einem Gewinnziel.
- Beim Schließen einer offenen Position gibt es grundsätzlich zwei Ergebnisse, Gewinn oder Verlust.
- Teilgewinnmitnahme heißt TP1, Take Profit 1; für die Verteilung von TP1 und TP2 gibt es keine absolute Wahrheit, und der Autor setzt TP1 gewöhnlich auf die Hälfte der Position.
- 50 Prozent der Positionsgröße werden geschlossen, wenn der Markt eine Liquiditätszone erreicht; die restlichen 50 Prozent laufen bis zu einem weiteren Gewinnmitnahmepunkt oder bis zum Stop-Loss.
- Gewinnzonen sind mit Price Action die Liquiditätszonen, mit VSA die Klimax-Aktionen, mit Wyckoff die Phase A als Ende des vorherigen Trends und mit Volume Profile die Zonen hohen Handelsvolumens, im Wesentlichen alte Akkumulations- oder Distributionsstrukturen.
- Im Beispiel liegt der erste Take Profit in der unmittelbarsten Liquiditätszone, die mit dem oberen Teil der Akkumulationsstruktur zusammenfällt.
- Der zweite Take Profit liegt dort, wo der Preis die alte Hochvolumen-Zone der Distributionsstruktur erreicht, konkret am VPOC, dem Niveau mit dem höchsten Handelsvolumen des gesamten Profils.
- Ein letzter marginaler Rest kann gehalten werden, bis eine Klimax-Aktion oder Phase A der Wyckoff-Methode zeigt, dass die Bewegung gestoppt hat.
- Zuerst wird entschieden, ob zwei oder mehr Take Profits gesetzt werden, danach welcher Prozentsatz jedem zugeordnet wird.
- Bei einem Trendfolge-Trade, von dem ein langer Lauf erhofft wird, können TP1 und TP2 gesetzt und ein letzter Teil von 5 oder 10 Prozent weiterlaufen gelassen werden, falls der Markt unerwartete Niveaus erreicht.
- Der Hauptvorteil der Teilmitnahme ist, dass eine Gewinnposition nicht zur Verlustposition wird, und sie gibt Ruhe.
- Der Nachteil ist weniger Gewinn, wenn der Trade das Endziel erreicht, weil dasselbe Ende mit kleinerer Restmenge nach vorherigem Teilschluss nicht dasselbe ist wie mit der vollen Position.
- Bei All-or-nothing werden Einstieg, Stop-Loss und Take-Profit festgelegt, es wird mit der vollen Position eingestiegen, und sie läuft, bis Stop oder Take Profit erreicht ist.
- All-or-nothing wird allgemein für roboterausgeführte automatische Strategien genutzt und wenn der Trader nicht vor dem Bildschirm sein kann.
- Gier zeigt sich darin, das Take-Profit-Niveau weiter wegzuschieben, wenn der Trade sich ihm nähert, weil man glaubt, der Preis laufe weiter.
- Dieselbe Gier hält Positionen zu lange oder setzt unrealistische Ziele, und all das führt langfristig zu weniger Geld.
- Buchgewinne offener Positionen sind nicht garantiert, bis sie geschlossen sind.
- Ein Trade ist nur ein Gewinner, wenn die Position geschlossen und der Gewinn festgeschrieben ist.
- Der Tradingplan soll genau sagen, wo bei jedem Trade die Gewinne mitgenommen werden.
- Die Angst, einen Gewinn in einen Verlust umschlagen zu lassen, lässt Geld auf dem Tisch, weil der Gewinn zu früh mitgenommen wird.
- Es kann schwer sein, aus einer gut aussehenden Position auszusteigen, die in die eigene Richtung läuft; meist ist genau dann der Ausstieg richtig.
- Pier Luigi Pellegrino nutzt als Ordermanagement eine adaptive Ausstiegstaktik mit Trailing Stops und Gewinnzielen.
- Steve Spencer verlangt in jeder Handelsidee neben Entry, Stop und Risikobetrag ein Ziel, bevor die Idee ins Journal kommt.
- Dieselben Auswahlkriterien auf alle Trades anzuwenden erlaubt, Gewinner und Verlierer am Tagesende objektiv zu bewerten.

## Funktionsweise

- In der Fixed-Time-Horizon-Methode ist das Label 1, wenn die Rendite über den Horizont h größer als Tau ist, -1, wenn sie unter minus Tau liegt, und 0, wenn ihr Betrag höchstens Tau ist.
- getDailyVol liefert die Tagesvolatilität, mit der die Vorgaben für Gewinnmitnahme und Stop-Loss gesetzt werden.
- Beim Meta-Labeling ist die Seite bekannt, deshalb darf die obere Barriere eine andere Breite haben als die untere.
- Verkaufen ist schwerer als der Kauf von Schnäppchen, weil die Papiere näher an der vollen Bewertung liegen und deshalb eine eigene Disziplin brauchen.
- Ob man voll investiert ist, beeinflusst die Dringlichkeit, bei Annäherung an die volle Bewertung Cash zu heben; bessere Schnäppchen machen einen eifrigeren Verkäufer, und Privatanleger müssen die Steuerfolgen bedenken.
- Der Take Profit schließt die Position mit Gewinn und ist stets die Gegenorder zur Eröffnung: nach einem Kauf eine Verkaufsorder, nach einem Leerverkauf eine Kauforder.
- Zum Ausstieg braucht es eine Gegenpartei, deren Order das Gegenteil der eigenen Order ist.
- Ein Buy Limit ist eine schwebende Order unter dem aktuellen Preis und dient dem Kauf-Einstieg sowie dem Schließen einer Short-Position als Take Profit.
- Ein Sell Limit ist eine schwebende Order über dem aktuellen Preis und dient dem Verkaufs-Einstieg sowie dem Schließen einer Long-Position als Take Profit.
- Für das Chance-Risiko-Verhältnis wird der Abstand zwischen Einstieg und Take Profit gemessen und geprüft, wie oft das R, der Abstand vom Einstieg zum Stop Loss, darin enthalten ist.
- Ist der Gewinnabstand doppelt so groß wie der Stop-Abstand, ist das Verhältnis des Trades 2.

## Voraussetzungen


## Anwendung im Trading

- Hineinkommen ist leicht, hinausgehen ist der schwere Teil. Die historischen Zonen helfen, den Ausstieg an das eigene Preisverhalten des Marktes zu hängen.
- Ein Bruch durch eine Decke macht aus dieser Decke einen Boden, der als natürliches Schutz- und Zielniveau der laufenden Bewegung dient.
- Dieselbe Logik gilt abwärts: der alte Boden wird zur Decke und damit zum Ziel, an dem ein Short-Rücksetzer Widerstand findet.
- Das nahe bei null liegende Ergebnis symmetrischer Schwellen bei Prognose null soll bei der Beschriftung von Beobachtungen mit der Triple-Barrier-Methode beachtet werden.
- Ein positives langfristiges Gleichgewicht entspricht dem Geschäft eines Positionshalters wie eines Hedgefonds oder eines Asset Managers.
- Auch wenn ein Großteil der Position vor dem geplanten Ziel herausgenommen wird, kann ein kleines Reststück stehen bleiben, das entweder das Ziel erreicht oder auf null ausgeht. Mit der Zeit kann dieses Stück größer werden.
- Statt einer klassischen Take-Profit-Order kann ein Trailing Stop die Gewinne mitnehmen, damit der Preis so weit wie möglich in die eigene Richtung läuft und ein zu frühes Take Profit die möglichen Gewinne nicht begrenzt.
- Der Trailing Stop ist dafür besonders nützlich bei Trendfolge-Trades oder bei Trades, die einen langen Lauf suchen.
- Trocknet das Volumen aus, sorgt die fehlende Volatilität dafür, dass Gewinnziele nie erreicht werden.
- Eine adaptive Weise ist, die jüngste mediane Marktvolatilität zu verfolgen und die Chancen zu berechnen, bestimmte Aufwärts- und Abwärtsziele zu treffen, falls diese mediane Volatilität für den laufenden Tag hält.
- Ist die Session belebter als in der jüngeren Vergangenheit, ist mehr Bewegung zu erwarten, und entferntere Ziele werden angesteuert.
- Läuft der Handel langsamer als in der jüngeren Vergangenheit, bleiben die Preisziele konservativ.
- Ohne Anpassung an die wechselnde Marktteilnahme bleiben Gewinne liegen, wenn der Handel anzieht, und in langsameren Märkten werden Gewinne nicht mitgenommen.
- Wer Ziele und Stops an aktualisierte Schätzungen der Marktvolatilität anpasst, ist zugleich diszipliniert und flexibel.
- Steady Eddy plant die Trades mit Zielen und Stops. Er sucht weder große Gewinne noch große Verluste, sondern moderate Einsätze mit möglichst viel Beständigkeit und eine positiv geneigte Gewinn-Verlust-Kurve. Gewinnen und Verlieren gehören beide zum Spiel.
- Gewinnziele werden im Positions- und Risikomanagement geführt, zusammen mit Stops, der Positionsgröße und dem schrittweisen Ein- oder Aussteigen; dieses Management ist eine der sieben Grundtätigkeiten auf dem Weg von Best Practices zu Best Processes.

## Regeln und Kriterien

- In der Konfiguration [1,1,1] soll ein Gewinn bei begrenzter Verlusttoleranz und begrenzter Haltedauer realisiert werden.
- In der Konfiguration [1,0,0] wird die Position gehalten, bis ein Gewinn entsteht.
- Eine Ausnahme: Steht ein Urlaub an und die Daten können nicht jede Nacht aktualisiert werden, liegen zwei offene Orders im Markt, der Schutzstop und die Take-Profit-Order zum Ausstiegspreis.
- Vor dem Einstieg wird die allgemeine Ausstiegsstrategie beider Units und das Ziel des Trades bestimmt. Das heißt nicht, einen Zielpreis zu wählen und bei Erreichen zu verkaufen, sondern Ziel und Bedingungen für Stop-Anpassung und Ausstieg jeder Unit festzulegen.
- Preisziele werden oft nach den Pivot-Hochs und Pivot-Tiefs angepasst, die der Trend erzeugt.
- Es gibt keine feste, regelbasierte Ausstiegsstrategie für alle Märkte, Bedingungen und Zeitebenen, wenn die mögliche Rendite maximiert werden soll. Eine objektive Regel auf Preis oder Momentum ist leicht gemacht, maximiert die Belohnung aber nicht.
- Der Satz, man könne nichts falsch machen, wenn man einen Gewinn mitnehme, ist absoluter Unsinn. Zu schneller Gewinn auf der vollen Position begrenzt die mögliche Rendite stark und kann den Trend der größeren Zeitebene verpassen.
- Die Mindestbelohnung nach abgeschlossener Korrektur ist ein neues Extrem jenseits des Korrekturbeginns. Die 100-Prozent-Alternate-Price-Projection kann das Belohnungsziel sein und wird oft, nicht immer, erreicht.
- Änderungen der Ausstiegsstrategie müssen eine logische Folge derselben Faktoren sein, auf denen der Einstieg beruhte: Momentum, Muster, Preis und Zeit.
- Ist ein Ziel erreicht, wird der Stop nachgezogen, nicht zum festen Zielpreis verkauft. Die kurzfristige Unit wird an einem Ziel der kleineren Korrektur herausgenommen, die langfristige bleibt auf das größere Ziel ausgerichtet.
- Konkrete Ziele der langfristigen Unit werden nachgesetzt, wenn der Trend fortschreitet. Vorher gilt ein allgemeines Ziel.
- Gewöhnlich ist das kleinste erwartete Korrektur-Retracement 50 Prozent; bei einer möglichen Welle 4 liegt es bei 38,2 bis 50 Prozent der Welle 3, und die Teilziele werden danach gesetzt.
- In einem starken Trend kann die Hälfte am Median eines Regressionskanals und der Rest an dessen Oberseite genommen werden.
- Ein Tagestrade kann das Ziel an der 100-Prozent-APP haben und ohne mehrere Einheiten geführt werden.
- Nach Abschluss eines korrektiven Intraday-Hochs oder -Tiefs folgen oft schnelle Bewegungen, besonders auf der Short-Seite.
- Die einzige gültige Verkaufsregel ist, dass jede Anlage zum richtigen Preis zu verkaufen ist.
- Verkaufsentscheidungen müssen wie Kaufentscheidungen auf dem zugrunde liegenden Unternehmenswert beruhen.
- Verkaufsregeln auf bestimmten Kurs-Buchwert- oder Kurs-Gewinn-Multiples ergeben keinen Sinn.
- Regeln, nach einem Gewinn von X Prozent zu verkaufen, ergeben keinen Sinn.
- Verkaufspreisziele, die schon beim Kauf gesetzt werden, als könne nichts in der Zwischenzeit die Entscheidung beeinflussen, ergeben keinen Sinn.
- Wann genau verkauft wird, hängt von den verfügbaren alternativen Gelegenheiten ab.
- Auf den zusätzlichen Bruchteil eines Punkts zu warten ist töricht, wenn die Aktie knapp unter dem inneren Wert notiert und der Markt viele Schnäppchen bietet.
- Eine Aktie mit Gewinn zu verkaufen und darauf Steuern zu zahlen ist unerwünscht, wenn sie noch deutlich unterbewertet ist und keine besseren Schnäppchen verfügbar sind.
- Steuererwägungen können ein zusätzlicher Faktor der Verkaufsentscheidung sein.
- Der Call-Verkauf zur Festlegung eines Verkaufspreises wird durch den Besitz der Aktie besichert. Der Put-Verkauf zur Festlegung eines Kaufpreises muss mit genug Barmitteln für den Kauf besichert werden. Ein cash-gesicherter Put verlangt eine Einlage in Höhe des Ausübungspreises.
- Ist der Put europäisch und eine vorzeitige Ausübung ausgeschlossen, genügt als Einlage der Barwert des Ausübungspreises, X geteilt durch 1 plus r mal t.
- Value-Investoren beginnen typischerweise zu verkaufen, wenn der Kurs noch 10 bis 20 Prozent unter ihrer Einschätzung des zugrunde liegenden Werts liegt.
- Dieser Verkaufsbeginn hängt von der Liquidität, einem möglichen Katalysator, der Managementqualität, dem Risiko und dem Hebel des Geschäfts und dem Vertrauen in die Annahmen ab.
- Ein Papier soll vollständig verlassen sein, wenn es den vollen Wert erreicht; überbewertete Papiere zu halten ist das Gebiet der Spekulanten.
- Einmal gesetzte Verkaufsziele sind regelmäßig an alle aktuell verfügbare Information anzupassen.
- Der konservative Käufer privilegierter Emissionen hält sie gewöhnlich nicht für einen Anstieg von mehr als 25 bis 35 Prozent.
- Eine wirklich erfolgreiche Anlageoperation im Wandelfeld dauert nicht lange. Gekauft wird mit der Möglichkeit langen Haltens, aber in der Hoffnung, dass der mögliche Gewinn ziemlich bald anfällt.
- Wird vor allem als sichere Anleihe gekauft, gilt die Grenze des Gewinns, auf den konservativ gewartet werden kann. Eine bei 100 gekaufte Anleihe würde etwa bei 125 verkauft und durch eine andere gute Wandelanleihe um den Nennwert ersetzt.
- Wandelpapiere, die vor allem als Engagement in der Stammaktie gekauft wurden, dürfen für einen größeren Gewinn gehalten werden. Steigt die Anleihe von 100 auf 150, ist die große Prämie allein kein beherrschender Verkaufsgrund. Maßgebend ist, ob die Stammaktie weit genug gestiegen ist.
- Im typischen Fall wandelt der Anleger nicht. Er hält oder verkauft. Der Umtausch gibt Vorrang und unbedingten Anspruch auf Kapital und Zinsen auf. Läuft es danach schlecht, können die Aktien weit unter die ursprünglichen Anleihekosten fallen, und verloren sind Gewinn und ein Teil des Kapitals.
- Steigt die Anleihe stark, schrumpft die laufende Rendite auf ein unattraktives Maß, und der Umtausch in die Aktie brächte gewöhnlich einen erheblichen Einkommensgewinn. Trotzdem soll der Anleger in diesem Punkt verkaufen und nicht wandeln.
- Hat der Kurs die Anlagespanne verlassen, wird verkauft. Steigt die Anleihe danach noch viel höher, gilt das Urteil dadurch nicht als widerlegt.
- Käufe einer diversifizierten Liste führender Stammaktien unter ihrem Normalwert werden verkauft, wenn ein Preis wesentlich über dem Normalwert erreicht ist, etwa ein Drittel höher, oder auf einer Skala 20 bis 50 Prozent höher.
- Der Normalwert wird gebildet, indem ein Multiplikator auf die Durchschnittsgewinne von gewöhnlich sieben bis zehn Jahren angewandt wird. Der Multiplikator kann der Kapitalisierung der Gewinne zum etwa Zweifachen des aktuellen Zinses erstklassiger Industrieanleihen entsprechen.
- Der Volleigentümer muss erwarten, zu früh zu verkaufen und den Markt nach dem Verkauf weiter steigen zu sehen. Auf Margin ist das Verfahren undurchführbar, weil der Marginhändler unmittelbare Ergebnisse braucht.
- Der Tag beginnt mit Kurszielen je Trade, mit denen man leben kann, neben Positionsgrößen-Leitlinien, Verlustgrenzen je Trade und Tagesverlustgrenzen.
- Das Risiko je Trade soll deutlich kleiner sein als das Belohnungspotenzial in den Gewinnzielen.
- Ausstiegsregeln umfassen klare Gewinnziele und Stop-Loss-Niveaus. Zusammen mit Einstiegsregeln, Positionsgrößenregeln und der Grundlogik des Trades werden sie aufgeschrieben oder laut gesprochen und sind der Plan für kontrolliertes Handeln statt Pressing.
- Bei bescheidener Volatilität über die letzten 20 Tage bleiben die Gewinnziele eng, und Gewinne werden aggressiver und opportunistischer mitgenommen. Das senkt die Frustration, wenn Bewegungen drehen.
- Bei expandierender Volatilität über die letzten 20 Tage werden die Gewinnziele angehoben. Oft gibt es mehrere Kursziele: Teilgewinn, wenn das erste Ziel erreicht ist, der Rest läuft zum weiteren zweiten Ziel.
- Die letzten 20 Tage liefern die mediane Hoch-Tief-Spanne über Halteperioden wie 30 und 60 Minuten. Liegt die heutige Spanne am oberen Ende dieser Erwartungen, wird einer ausgedehnten Bewegung nicht hinterhergelaufen, sondern Gewinn mitgenommen.
- Für den aktiven Trader ist vorher geplant, wo Gewinne mitgenommen werden. Nichts davon bleibt dem Zufall.
- Paralleles Paper Trading führt die simulierten Trades wie echte, einschließlich Gewinnzielen, Stop-Losses und Entscheidungen, aufzustocken oder zu reduzieren.
- Bei Erschöpfung werden Risiko und Belohnung nicht mehr kalibriert, und Einstiege stützen sich auf einfache Muster ohne echten Edge.
- Eine Regel lautet, nie einzusteigen, ohne zuerst das Risiko am Stop-Loss und die Belohnung am Gewinnziel zu messen und ein Verhältnis von Belohnung zu Risiko von 2:1 oder besser zu haben.
- Eine Änderung der Kriterien für die Gewinnziele erlaubte, bestimmte Trades etwas länger zu halten. Die Handelsgröße wurde dabei halbiert, weil die längeren Haltezeiten für sich unbequem waren. Mit dem Komfort auf der halben Größe wurde schrittweise zum vorherigen Risiko zurückgekehrt.
- Das Kursziel wird zu Beginn des Trades festgelegt, sodass das Gewinnpotenzial den Verlust übersteigt, den man zu akzeptieren bereit ist.
- Ausgestiegen wird am bezeichneten Gewinnziel oder am geplanten Stop.
- In choppy Märkten bleiben die Kursziele bescheiden, und erfolgreiche Trades wurden kürzer gehalten, statt auf ferne Ziele zu warten.
- Läuft der Markt in die richtige Richtung, wird der ursprüngliche Plan samt Ziel bekräftigt.
- Die Buchgewinne werden dabei nicht mental verbucht.
- Linien bei einer, zwei und drei Average True Ranges über und unter einem EMA dienen auch als Gewinnziele.
- Nach dem Kauf wird, je nachdem wie bullisch der Titel wirkt, eine Order zur Gewinnmitnahme bei +1, +2 oder sogar +3 ATR gelegt.
- Kerry steigt aus Gewinnpositionen in Schritten aus: ein Drittel bei 1 ATR, ein weiteres Drittel bei 2 ATR und der Rest bei 3 ATR.
- Länger als kurz außerhalb von drei ATRs zu handeln ist sehr ungewöhnlich und gehört zu den Extrembewegungen; dann ist ein Rücksetzer zu erwarten.
- In jeden Trade-Plan gehören drei Zahlen: Einstieg, Ziel und Stop. Vor dem Markt ist zu entscheiden, wie viel man zahlt, wie viel man riskiert und wie viel man zu gewinnen erwartet.
- Das Verhältnis von möglicher Belohnung zu Risiko soll normalerweise besser als zwei zu eins sein. Abweichen nur, wenn die technischen Signale besonders stark sind.
- Das Ziel nicht zurechtbiegen, um einen Grenzfall akzeptabel zu machen. Das Ziel muss realistisch sein.
- Der wöchentliche Trade-Plan bei SpikeTrade enthält Einstieg, Ziel und Stop. Wer auf dem Papier übt, passt Gewinnziele und Stops jeden Tag an.
- Vor dem Einstieg werden Einstieg, Ziel und Stop aufgeschrieben. Ohne diese drei Zahlen ist der Trade Glücksspiel.
- Triple Screen setzt die Gewinnziele auf den langfristigen Charts: auf den Wochencharts, wenn mit Woche und Tag gearbeitet wird, und auf dem 25-Minuten-Chart, wenn das Paar 25 und 5 Minuten ist.
- Wer einen Rücksetzer auf dem Tageschart kauft, findet in der Wertzone des Wochencharts ein gutes Ziel.
- Ein Kanal, der ungefähr 95 Prozent aller Preise enthält, hilft beim Setzen der Gewinnziele. Im 5-Minuten-Chart von AMZN ist das ein Kanal von 0,6 Prozent um den 13-Bar-EMA.
- Blaue Balken nach einer Serie grüner Balken weit weg vom Wert zeigen, dass die Bullen abwürgen, und sind eine Zone der Gewinnmitnahme.
- Ein kurzfristiger Momentum-Trader nimmt Gewinne, sobald eine der beiden Zeitebenen nach Blau verblasst.
- Gekauft wird unter dem Wert, Gewinne werden am Wert genommen. Über dem Wert wird geshortet und am Wert gedeckt. Wert ist die Zone zwischen kurzem und langem gleitenden Durchschnitt.
- Steigt der Kanal, werden Gewinne an der oberen Kanallinie genommen. Fällt er, werden Shorts an der unteren Kanallinie gedeckt.
- Nach einem Stoß über die obere Linie wird die Long-Position verkauft, wenn der Markt nach der Rückkehr zum Durchschnitt wieder die Oberseite des Kanals erreicht.
- Nach einem Bruch unter die untere Linie in einem scharfen Abwärtstrend werden Shorts gedeckt, wenn die Preise zur unteren Kanallinie zurückkehren.
- Einstiege gegen Ausbrüche haben ihr Gewinnziel in der Wertzone.
- Für Aktien und Futures sind gewöhnliche Kanäle die Gewinnziele. Ein Bollinger-Band ist ein bewegliches Ziel.
- Bei Lovvorns Kanälen werden Long-Gewinne genommen, wenn die Preise nicht über plus 2 ATRs halten.
- Ein Momentum-Trade nimmt Gewinne, sobald das Kaufsignal verschwindet, und wartet nicht auf ein Verkaufssignal. Shorts werden gedeckt, sobald der Impuls aufhört, rot zu sein.
- Das Ziel eines Optionsschreibers ist nicht, an einem einzelnen Trade einen großen Schlag zu machen, sondern stetiges Einkommen herauszuarbeiten.
- Fällt die geschriebene Option auf die Hälfte ihres Werts, wird erwogen, sie zurückzukaufen und den Gewinntrade zu schließen. Hat sie 80 Prozent ihres Werts verloren, soll man aus dem Trade draußen sein.
- Ein Call, der zu 90 Cent geschrieben wurde und auf 10 Cent fällt, wird zurückgekauft. Der Großteil des möglichen Gewinns ist dann verdient, und das weitere Risiko lohnt nicht.
- Bewegt sich der Basiswert weit vom Ausübungspreis weg und bleibt noch Zeit, kann der Optionspreis nahe seinem Tief nur noch in kleinen Resten verfallen. Für den Schreiber bleibt dann wenig zu gewinnen bei fortgesetztem Risiko.
- Mit billigen, weit aus dem Geld liegenden Puts wird ein zehnfacher Gewinn oder besser angestrebt. Solche Renditen erlauben eine Serie falscher Trades und trotzdem ein positives Ende, wenn eine große Umkehr gefangen wird.
- Nachfragegetriebene Märkte haben kleinere Gewinnziele als angebotsgetriebene.
- Vor dem Schreiben wird Triple Screen benutzt, um Trends, Umkehren und Kursziele zu bestimmen.
- Im Goldbeispiel steigt der Preis von 1.500 auf 1.575 Dollar je Unze. Der Kassakauf von 100 Unzen für 150.000 Dollar bringt 7.500 Dollar oder 5 Prozent vor Kommissionen. Dieselbe Bewegung auf der Future-Margin von 7.500 Dollar ist eine Rendite von 100 Prozent.
- Einstieg, Gewinnziel und Stop werden vor dem Trade aufgeschrieben. Fehlt eine der drei Zahlen, ist es ein Glücksspiel und kein Trade.
- Jedes geplante Geschäft braucht ein Gewinnziel, analog zu Gehalt und Leistungen vor einer Zusage. Verdient wird am Ende vielleicht mehr oder weniger, aber eine Erwartung muss dastehen.
- Die mögliche Belohnung soll mindestens doppelt so groß sein wie das Risiko. Einstieg, Ziel und Stop werden aufgeschrieben und ergeben die Ja-oder-Nein-Entscheidung.
- Genug ist das Machtwort. Gleitende Durchschnitte, Hüllen und jüngere Unterstützungen und Widerstände zeigen, was für den einzelnen Trade genug ist. Diese Ziele sind bescheiden und realistisch, nicht auf den Mond gerichtet. Genug in einem Trade nach dem anderen ergibt über die Zeit ein sehr gutes Ergebnis.
- Für Swingtrades setzen gleitende Durchschnitte und Kanäle das Ziel. Für Daytrades gelten sie auch, aber Oszillatoren werden stärker beachtet, und beim ersten Zeichen einer Divergenz gegen den Trade wird ausgestiegen. Für Positionstrades liegt das Ziel gewöhnlich an früherer Unterstützung oder früherem Widerstand.
- Paradox: Je länger die erwartete Haltedauer, desto größer das Gewinnpotenzial, weil eine Aktie in einem Monat viel weiter laufen kann als in einer Woche. Zugleich steigt die Unsicherheit. Technische Analyse ist für kürzere Bewegungen ziemlich verlässlich, auf längere Sicht kommen viele unangenehme Überraschungen.
- Positionstrades oder Investments werden in Monaten, manchmal Jahren gehalten. Swingtrades wenige Tage, manchmal Wochen. Daytrades Minuten, selten Stunden.
- Ohne klares Ziel wird der Anfänger umso zufriedener, je höher die Aktie steigt, und umso niedergeschlagener, je tiefer sie fällt. Das verführt dazu, oben weiter zu halten und aufzustocken und unten angeekelt zu verkaufen.
- Der schriftliche Plan nennt das Gewinnziel zusammen mit Einstieg, Stop und Größe.
- Die Kanalhöhe am Einstiegstag, zwischen oberer und unterer Linie, ist das realistische Maximum eines Swingtraders. Ein gut gezogener Kanal enthält 90 bis 95 Prozent der Preise der letzten 100 Bars. Auf dieses Maximum zu zielen, ist sehr gefährlich. 30 Prozent oder mehr der Kanalhöhe gelten bereits als A-Trade.
- Auf dem Long-Tradebill ist das A-Ziel 30 Prozent der Höhe des Tageskanals, addiert zum Einstiegspreis.
- Einstieg, Ziel und Stop sind die drei Pflichtzahlen jedes Trades. Sie werden festgelegt, sobald der Trade-Apgar 7 oder höher ist und keine Zeile null hat.
- Ein Ausstiegsgrund ist, dass der Trade sein Ziel erreicht hat. Nach dem Einstieg wird eine Gewinnmitnahme-Order gesetzt und auf dem Tradebill abgehakt.
- Vor dem Engagement wird berechnet, welche Gewinnmöglichkeiten bestehen, wenn die Aktie das Urteil bestätigt und in die gewünschte Richtung läuft.
- Selbst ein Gewinn von 3 Punkten sollte selten in einen Verlust laufen gelassen werden. Das gilt für Anlagen ebenso wie für Trades.
- 10 Punkte Gewinn sind bei den meisten Aktien mehr, als das Halten über ein volles Jahr an Dividende bringt. Wer 15 oder 20 Punkte mitnimmt, kann schließen und nötigenfalls drei Jahre draußen bleiben, bevor die Dividende diesen Gewinn einholt.
- Eine erste Bewegung von 10 Punkten zugunsten, die an der Akkumulation oder Distribution begonnen hat, wird gewöhnlich von einer Gegenbewegung von 3 bis 5 Punkten gefolgt. Diese Gegenbewegung muss in die Lage des Stops eingeplant werden. Je größer die erste Bewegung, desto größer die erwartete Rally oder Reaktion.
- Selbst wer eine wahrscheinliche Bewegung von 20 Punkten erwartet, sichert einen Teil der 10 Punkte, die auf dem Papier stehen. Die Bewegung kann ein Strohfeuer gewesen sein. Ein Anstieg von 60 auf 70 garantiert nicht, dass die nächste Bewegung nicht auf 50 geht.
- Eine berechnete Bewegung von 15 Punkten wird nicht bis zum letzten Punkt ausgesessen. Stehen 10 oder 12 Punkte auf dem Papier, wird der Stop dicht hinter den Kurs gezogen, sobald Zögern oder erste Umkehrzeichen erscheinen. Je mehr die Aktie zögert, desto näher rückt der Stop.
- Manchmal ist es besser, von einem engen Stop ausgestoppt zu werden, als selbst zu schließen. Wer selbst schließt, schneidet weiteren Gewinn ab. Ein Stop innerhalb etwa eines Punkts oder auf dem Kurs, den das Verhalten der Aktie selbst anzeigt, lässt weiteren Gewinn zu und sichert das meiste von dem, was schon aufgelaufen ist.
- Zeigt die Aktie zehn oder fünfzehn Punkte an, wird dem ein Risiko von drei Punkten gegenübergestellt. Der voraussichtliche Gewinn muss ein Mehrfaches des Risikos sein.
- Es ist schlechte Praxis, eine Position viele Tage oder Wochen zu halten, ohne dass etwas herauskommt. Gesucht werden die Aktien, die anzeigen, dass sie am ehesten, am schnellsten und am weitesten laufen. Das Geld soll nahezu sofort Arbeit bekommen, nicht weil die Aktie laufen muss, nur weil man sie gekauft oder verkauft hat.
- Zwei Wall-Street-Axiome schützen vor übermäßiger Gier: nicht auf das letzte Achtel warten, und einen Bullenmarkt als Long oder einen Bärenmarkt als Short nicht überziehen.
- Eine Position, die 30 Prozent vorangekommen ist und von der man dann verlangt, sie müsse sich verdoppeln, ist ein Fall von Gier.
- Verluste kurz schneiden und Gewinne laufen lassen darf nicht eine unbegründete Haltungsänderung rechtfertigen, sobald ein Anstieg oder Rückgang weit fortgeschritten ist.
- Die wünschenswerteste Ausstiegsstrategie nimmt Gewinne und räumt die Position bei klimaktischer Aktion in der Kurszielzone.
- Sie wird nicht automatisch, indem in der Mitte der Zone eine Order liegt; klimaktisches Volumen muss die Preisbewegung anhalten.
- Die zweite Strategie steigt aus, wenn wiederholte Belege zeigen, dass der Trend nicht weitergeht und umkehren kann, und sie verlangt die Diagnose von Preis und Volumen.
- Kauf-Test 9 und der entsprechende Reakkumulationstest verlangen, dass das geschätzte Gewinnpotenzial mindestens dreimal so groß ist wie der Verlust beim schützenden Stop; das Ziel kommt vom Figure-Chart.
- Ein Stepping-stone confirming count bestätigt das ursprüngliche Basisziel, wenn die seitliche Ursache dieselben Ziele projiziert, und dieses bestätigte Ziel ist ein Grund, bis dorthin zu halten und dort auszusteigen.
- Erste Überzeugung zur Gewinnmitnahme: Ändern sich die Bedingungen so, dass der Grund des Trades entfällt, werden die Gewinne genommen. Gier wird vermieden, es wird nur auf die Signale des Marktes reagiert.
- Zweite Überzeugung: Gewinne werden genommen, wenn der Markt das Ziel erreicht. In den meisten Fällen ändern sich die Bedingungen schon vorher, und man steigt auf dieses Signal aus.
- Trifft der Markt das Ziel, wird der Stop immer näher an den Kurs gezogen, und der Markt nimmt einen heraus. Läuft der Kurs danach weiter schnell in die eigene Richtung, gibt es keinen Grund, Gewinne zu nehmen.
- Dritte Überzeugung: Ändert sich die Volatilität dramatisch und damit die Risikoparameter, werden Gewinne genommen. Sie steigt typischerweise, wenn der Markt populär wird und Massenhysterie herrscht, und das Risiko ist dann viel größer als der mögliche Gewinn.
- Vierte Überzeugung: Bärenmarktbewegungen sind oft klimaktisch, und dieser Abschnitt kann über das Ziel hinauslaufen. Wartet man das Ende des Klimax ab, droht sofort danach ein Whipsaw in die Gegenrichtung. Bei einer solchen Bewegung werden die Gewinne sofort genommen.
- Ausstiegsstrategie 1 verlangt klimaktische Volumenaktion, die eine Preisbewegung anhält. Ausstiegsstrategie 2 überwacht Preis- und Volumenhinweise auf Trenderschöpfung. Ihr diskretionärer Charakter kann die Fähigkeit belasten, überhaupt zu handeln.
- Bärenmarktbewegungen sind oft klimaktisch, und der klimaktische Teil kann über das Ziel hinauslaufen. Wartet man sein Ende ab, droht sofort danach ein Whipsaw in die Gegenrichtung. Dann werden die Gewinne sofort genommen.
- Steigt die Volatilität nach dem Einstieg dramatisch, ist das ein Grund, Gewinne mitzunehmen, weil das Risiko dann viel größer sein kann als der mögliche Gewinn.
- Nach einem 4-R-Gewinn kann der Volatilitäts-Trailing-Stop vom Dreifachen auf das 1,6-Fache der Average True Range verengt werden, damit wenig Gewinn zurückgegeben wird.
- Trader 1 hat ein anfängliches Gewinnziel von mindestens 10 R. Entweder wird er mit Verlust ausgestoppt oder er erreicht 10 R. Danach gilt ein Retracement-Stop von 30 Prozent: 30 Prozent des Gewinns werden zurückgegeben, bevor ausgestiegen wird. Die Gewinne sind gewöhnlich 20 R oder größer.
- Trader 3 ist mit dem 0,6-Fachen der Average True Range der letzten 5 Tage als Gewinnziel zufrieden, weil dieses Ziel in mindestens 60 Prozent der Fälle erreicht wird. Entweder greift der Stop mit Verlust oder das Gewinnziel wird genommen.
- Calvin und sein Assistent legten fest, dass jeder Trade ein konkretes Ziel, einen Stop und eine Größe hat. Geändert werden durfte das nur, wenn beide konkrete Entwicklungen benannten, die ihre Marktsicht änderten.

## Risiken und Grenzen

- Angst lässt einen guten Trade verlassen, bevor er die Gelegenheit hatte, sein Kursziel zu erreichen.
- Wer auf hohe Volatilität geeicht bleibt, legt die Gewinnziele relativ weit. In der niedrigeren Volatilität erreicht der Markt sie im gehandelten Zeitrahmen nicht. Trades, die zunächst in die Richtung laufen, drehen und bleiben weit hinter den Erwartungen. Im Vergleich Januar zu Mai 2008 halbierte sich die mediane 30-Minuten-Spanne im S&P-E-Mini von 0,60 Prozent auf 0,28 Prozent.
- Leistungsangst schneidet Gewinntrades ab, bevor Ideen ihr volles Potenzial erreichen.
- Eine 12-Punkte-Bewegung des S&P-E-Mini am Morgen lag am äußersten oberen Ende der jüngsten Erwartungen und war ein Grund, Gewinne auf einer Short-Position mitzunehmen statt die Bewegung zu jagen.
- Wer mit steigenden Buchgewinnen zuversichtlicher, selbstzufriedener oder übermütig wird, hebt die Gewinnziele auf unrealistische Niveaus. Das Beharren auf dem letzten Achtel ist oft unabsichtlich und unbewusst.
- Je weiter man sich von der ursprünglichen Unterstützungszone entfernt und dem Widerstand nähert, an dem logisch eine Reaktion zu erwarten ist, desto kühner statt zaghafter wird man und erwartet die Fortsetzung.
- In der Guyon-Studie wurde, was als vernünftiger Gewinn galt, im Lauf des Bullenmarkts angehoben, und größere prozentuale Gewinne wurden die Regel.
- Langfristige Preisprognosen in Märkten, die nur wegen Angebotsknappheit steigen, werden im Allgemeinen überschätzt.
- Gewinne in Panik zu früh mitzunehmen, kann den aus echten Trades gerechneten Erwartungswert auf 15 Cent je riskiertem Dollar oder weniger drücken.

## Beispiele

- Bei Tau gleich 0,01 kann die realisierte Bar-Volatilität in der Nachtsitzung 0,0001 und um die Eröffnung 0,01 betragen.
- Unter einer solchen festen Schwelle wird die große Mehrheit der Labels 0, auch wenn die Rendite vorhersehbar und statistisch signifikant war.
- In der schlechtesten Region bei Prognose minus 5 und Halbwertszeit 5 liegen die Sharpe Ratios um minus 12.
- Bei Prognose minus 5 und Halbwertszeit 10 liegen die Sharpe Ratios etwa bei minus 9.
- Im Rechenbeispiel ist das Gewinnziel 0,005, die Verlustschwelle minus 0,01, die Frequenz 260 Wetten pro Jahr und die Trefferwahrscheinlichkeit 0,7.
- Beim XAU ist das Ziel der kurzfristigen Unit der Ausstieg auf einem Retracement des vorherigen Rückgangs, falls nur eine korrektive Rally entsteht, und das Ziel der langfristigen Unit ein bullischer Trend bis zu einem neuen Hoch.
- Handelt das XAU 179,15 oder macht das Tagesmomentum eine bärische Umkehr, wird der Stop der verbleibenden Unit einen Tick unter dem täglichen Ein-Bar-Tief nachgezogen. Der Ausstieg brachte 46,11 Punkte, 178,45 minus 132,34, drei Tage nachdem das Preisziel erreicht war.
- Das Mindestziel der langfristigen S&P-Unit ist eine Korrektur von 50 Prozent oder mehr des Fünf-Wellen-Rückgangs. Das 50-Prozent-Retracement liegt bei 1501,75.
- Die kurzfristige S&P-Unit wurde mit 35 Punkten geschlossen, Ausstieg 1466,25 bei Einstieg 1431,25.
- Die langfristige S&P-Unit wurde bei 1507,00 ausgestoppt. Der Text nennt den Einstieg vom 27. November dafür mit 1431,75 und einen Gewinn von 75,25 Punkten, denselben Einstieg zuvor auch mit 1431,25.
- OIH: Ziel der kurzfristigen Unit 145,59 bis 146,70, darin die 100-Prozent-Alternate-Price-Projection und das 78,6-Prozent-Retracement, falls nur eine dreiteilige Korrektur entsteht. Allgemeines Ziel der langfristigen Unit ist die Fortsetzung über das Dezember-Hoch.
- Eine bloße Korrektur des EUR/USD sollte etwa das 61,8-Prozent-Retracement bei 1,3657 erreichen. Die ideale Welle-C-Zone ist 1,3636 bis 1,3656.
- Wird 1,3636 erreicht, wandert der Stop der kurzfristigen EUR/USD-Unit auf das 60-Minuten-Ein-Bar-Tief. Am 24. August wurde 1,3636 erreicht, der Ausstieg erfolgte ein paar Bars später bei 1,3625, einen Tick unter dem nachgezogenen Ein-Bar-Tief.
- Die kurzfristige EUR/USD-Unit gewann 156 Pips, Einstieg 1,3469, bei 18 Pips anfänglichem Kapitalrisiko.
- Das Ziel der langfristigen EUR/USD-Unit war ein bullischer Abschnitt über das Juli-Hoch bei 1,3852, und nach den jüngsten Abschnitten viel höher. Ausgestoppt bei 1,4030 mit 561 Pips, Einstieg 1,3469.
- Die zweite S&P-Unit wurde laut Abbildungsunterschrift nahe dem 61,8-Prozent-Retracement auf einem Tr-1BH ausgestoppt. Der Gewinn betrug 75,25 Punkte, Ausstieg 1507,00, Einstieg am 27. November bei 1431,75. Danach lief der Markt bis 1527,00 am 11. Dezember.
- Im EUR/USD wurde die erste Einheit bei 1,4387 geschlossen, 46 Pips, die zweite lief auf 246 Pips; das ausgewiesene Ergebnis war 292 Pips.
- Beim GBP lag das Ziel für die halbe Position am kleineren 50-Prozent-Retracement bei 2,0200; geschlossen wurde bei 2,0217 mit 37 Pips, die zweite Einheit bei 2,0172 mit 82 Pips, zusammen 119 Pips.
- Beim Yen wurden auf einer Einheit 35 Pips am kleineren 50-Prozent-Retracement mitgenommen, als das 60-Minuten-Momentum überverkauft war; die zweite Einheit brachte 26 Pips, zusammen 61 Pips.
- Für das Goldhoch wurden 955 und schließlich 1005 im Februar-Future genannt, 946 und 997 im kontinuierlichen Kontrakt und 1038 im Monatschart; die Gewinnmitnahme sollte um 1000 Dollar liegen.
- Beim ES sollte die erste Einheit bei 1360 aussteigen, knapp unter dem 38,2-Prozent-Retracement, die zweite bei 1390, knapp unter dem 50-Prozent-Retracement; eine Einheit wurde bei 1360 mit 38,75 Punkten Gewinn geschlossen.
- ES-Swing: Einheit 1 bei 1360 mit 38,75 Punkten, das sind 1937,50 Dollar je Future-Kontrakt oder 3,0 Prozent im SPY; Einheit 2 mit 45 Punkten, 2250 Dollar oder 3,4 Prozent im SPY; zusammen 83,75 Punkte und im Schnitt 3,2 Prozent in zwei Tagen, ungehebelt.
- Sojabohnen: Hälfte am 4. Juni an der Medianlinie, Rest am 13. Juli an der Zwei-Standardabweichungs-Obergrenze; Einheit 1 brachte 4287,50 Dollar je Kontrakt, Einheit 2 9100,50 Dollar.
- ES-Tagesshort: Ausstieg an der 100-Prozent-APP, 10 Punkte oder 500 Dollar je Kontrakt, ohne Teilausstiege.
- USD/CAD: erste Einheit bei 1,0119 mit 114 Pips, kurz nach der 100-Prozent-APP bei 1,0145; zweite Einheit bei 0,9980 mit 245 Pips; zusammen 359 Pips.
- Die Porto Rican-American Tobacco 6s fällig 1942 waren in verpfändete Congress-Cigar-Aktien wandelbar, zu 80 Dollar vor dem 2. Januar 1929, zu 85 in den nächsten drei Jahren und danach zu 90. Der Höchstkurs von Congress Cigar 1928 war 87,25, nur eine mäßige Prämie über dem Wandlungspreis. Eine Reihe von Inhabern wandelte noch vor Jahresende wegen der bevorstehenden Erhöhung. Die Aktie fiel 1929 auf 43, das Tief der Anleihen lag bei 89. Die Wandlungen waren sehr unratsam.
- Die Hiram Walker-Goderham and Worts 4,25s, 8.000.000 Dollar fällig 1945, waren zu 40 Dollar je Aktie für den ersten Block von 2.000.000 Dollar wandelbar, zu 45 für den nächsten Block von 2.000.000 Dollar, der dritte Block zu 55 und der letzte zu 60. 1936 zu pari begeben, notierten sie 1936 bis 1939 zwischen 100 und 111,25, die Aktie zwischen 26,125 und 54. Wäre der anfängliche Wandlungspreis von 40 durchgehend gültig gewesen, hätten die Anleihen bei einem Aktienkurs von 54 mindestens 135 bringen müssen. Durch fortlaufende Wandlung, teils nach Teilkündigungen, wurde 1937 die Stufe von 55 erreicht, und die Anleihen stiegen nicht im Gleichschritt mit der Aktie.
- Die Commercial Investment Trust 6,5-Prozent-Preferred von 1925 trug Warrants auf Stammaktien zu einem Anfangspreis von 80 Dollar. 1929 notierten die Warrants bis 69,50 Dollar je Vorzugsaktie. Der Inhaber konnte die spekulative Komponente teuer verkaufen und die Vorzugsaktie behalten. Sie blieb durch die Depression ein Anlagetitel und wurde am 1. April 1933 zu 110 gekündigt. Die Stammaktie notierte damals umgerechnet bei etwa 50 Dollar je alte Aktie. Wäre die Vorzugsaktie wandelbar gewesen, hätten viele Inhaber gewandelt und die Stammaktien behalten und statt eines großen Gewinns einen erheblichen Verlust getragen.
- Im Beispiel ist das unmittelbare Ziel 51 Dollar je Aktie, der Kauf liegt bei 49 Dollar und der Stop bei 48 Dollar, also zwei Punkte Ziel gegen einen Punkt Risiko.
- Liegt der Kurs bei derselben Nachricht schon bei 50 Dollar, bleibt ein Punkt Ziel gegen zwei Punkte mögliches Risiko.
- Bei p = 0,51, Ziel Verdopplung, n = 10.000 ist die genäherte Wahrscheinlichkeit, das Ziel irgendwann zu berühren, 0,9142 beim Bruch 0,0117 und 0,9214 beim Kelly-Bruch 0,02.
- Die Wahrscheinlichkeit, nach n Versuchen über dem Ziel zu liegen, beträgt in demselben Beispiel 0,7947 für den Hecht-Bruch 0,0117 und 0,7433 für den Kelly-Bruch 0,02.
- Extremfall n = 1 und Ziel 2: liegt das Startkapital unter 1, ist die Erfolgswahrscheinlichkeit 0; liegt es zwischen 1 und 2, muss mindestens der Bruch (2 − X_0)/X_0 gesetzt werden, und die Erfolgswahrscheinlichkeit ist p.
- Extremfall n = 10, Ziel 1.024, Start 1: nur der Bruch 1 in jedem Versuch kann Erfolg haben, mit Wahrscheinlichkeit p hoch 10; für Kelly und jeden anderen Bruch ist sie 0, sofern p < 1.
- Silber: Gewinnziel nahe 23 Dollar, auf halbem Weg vom EMA zur oberen Kanallinie, bei einem Kauf nahe 21,415 Dollar.
- Weizen: Gewinnziel nahe 680 Cent, nahe der oberen Kanallinie, bei einem Einstieg nahe 658 Cent.
- E-Mini: beim Short bei 1810 liegt das Gewinnziel bei 1790.
- VRSN-Swing: Einstieg nahe einer Kanallinie, Gewinnmitnahme in der Value Zone zwischen den zwei gleitenden Durchschnitten. Das ist Kaninchenjagd statt Elefantenjagd und deutlich verlässlicher. 82 Cent auf 3.000 Stück brachten 2.460 Dollar vor Kommissionen. Länger halten hätte mehr gebracht. Im Swingtrading sind schnelle Vierteldollar besser als langsame Dollar, weil die Value Zone Unsicherheit und die Zeit unter Risiko senkt.
- EGO-Daytrade: Einstieg 9,51 Dollar, erstes Ziel 9,75 Dollar an der oberen Kanallinie des 25-Minuten-Charts, Stop 9,37 Dollar. Die Order bei 9,75 Dollar war das Tageshoch und wurde nicht gefüllt. Nach bärischen Divergenzen wurde bei 9,70 Dollar verkauft: 19 Cent auf 2.000 Stück, 380 Dollar in wenigen Stunden.
- IGOI als Langfristtrade knapp über 3 Dollar, steigender EMA. Erstes Ziel nahe 15 Dollar, nächstes nahe 22 Dollar, den gescheiterten Zwischenrallyes. Das alte Hoch lag über 60 Dollar. Jede der zwei früheren Rallyes holte etwa die Hälfte des vorigen Bärenmarkts zurück. Der Weg kann Monate bis mehrere Jahre dauern, das Volumen ist niedrig, und ein Stop nahe dem Tief bei 2 Dollar macht das Risiko je Aktie hoch.
- SLB: Gewinne wurden begonnen, als der Kurs sich der oberen Kanallinie und dem vorherigen Top näherte. 1.000 von 2.000 Stück zu 66,55 Dollar, der Rest am nächsten Tag zu 67 Dollar. Der Einstieg lag bei 60,80 Dollar.
- ADSK am 10. Februar 2014: oberer Kanal 53,87 Dollar, unterer 47,61 Dollar. Verkauf bei 53,78 Dollar nach Kauf bei 51,77 Dollar entsprach 32 Prozent der Kanalhöhe.
- Bei der San Francisco Company ergab der Count entlang 22 Dollar von Punkt 16 zurück über Punkt 4 eine Ursache von 27 Punkten und Ziele von 47 bis 49 Dollar, addiert zum Tief bei 20 und zur Count-Linie bei 22.
- Der Count entlang 25 Dollar an Punkt 18 erlaubte Projektionen bis 57 Dollar.
- Ein Count von 14 Punkten entlang 35 Dollar projizierte 49 und bestätigte damit das Maximum des ursprünglichen Basis-Counts.
- Der Count entlang 31 an Punkt 23 projizierte nur 37 bis 39 und bestätigte 47 bis 49 nicht.
- Der Ausstieg erfolgte bei 49 Dollar, der maximalen Wirkung des Counts entlang 35 von Punkt 22 bis 31, obwohl 51 bis 57 offen waren, weil eine weitere Konsolidierung erwartet wurde und die letzten acht Punkte das Risiko nicht rechtfertigten; die Aktie lief danach auf 54.
- Zusätzlich machten das relativ hohe Volumen in der Zone um 49 und die einsetzende Schwäche des Marktindex, der vom höheren Preis der Aktie divergierte, den Ausstieg attraktiv.
- Am Punkt 3 können die Aufwärtsziele erschöpft sein, und das Volumen bestätigt das neue Hoch bei 35 Dollar nicht. Nach dem Rückfall in die Range wird um 32 Dollar short gegangen, Ziele zwischen 24 und 21 Dollar.
- Am Punkt 4 steigt das Volumen relativ, während der Kurs die Zone um 20 Dollar testet und am Tageshoch bei 22 Dollar schließt. Das ist die Gewinnmitnahme, nahe dem Schluss des Selling-Climax-Tages selbst oder früh am nächsten Tag.
- Ausstiegsstrategie 1 zeigt sich, wenn das Volumen extrem groß wird, während die Aktie die Zielzone um 49 Dollar erreicht. Der Lauf von 43 auf 49 Dollar auf dem Balkenchart macht auf die näherrückende Gewinnmitnahme aufmerksam, bei beschleunigender Preisvolatilität.
- Der Ausstieg um 49 Dollar wird in der täglichen Nachbesprechung und in der mentalen Probe geprobt, einschließlich des Streichens der Trailing-Stop-Orders und der Aufzeichnung im Journal.
- O’Neils Grundregel nimmt 20 Prozent Gewinn mit. Bei etwa 8 Prozent Stop ist das ein 2,5-R-Ziel.
- Ein Stop von nur 1 Dollar auf einer teuren Aktie verliert auf 100 Aktien 100 Dollar. Fünf solche Verluste kosten 500 Dollar. Eine Bewegung von 20 Dollar im Basiswert bringt 2.000 Dollar, netto 1.500 Dollar. Richtig ist man einmal von sechs Mal. Dafür dürfen nur der anfängliche 1-R-Stop und das Gewinnziel gelten.
- Goldkauf bei 400 Dollar, Stop bei 390, Anfangsrisiko 10 Punkte oder 1.000 Dollar. Bei 420 Dollar, 2 R, wird nur noch ein Retracement von 30 Prozent des Gewinns erlaubt, 600 Dollar, Ausstieg bei 414. Bei 440 Dollar, 4 R und 4.000 Dollar Gewinn, wird nur noch 10 Prozent riskiert, der Stop geht auf 436 und erlaubt einen Rückgang von etwas über 400 Dollar. Die Prozentsätze sind eine Methode, keine Vorgabe.
- Kaufman nimmt Gewinn mit, sobald die Effizienz ein vorgegebenes hohes Niveau erreicht, zum Beispiel 0,8.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- A Complete Guide to Volume Price Analysis.pdf, S. 96–115 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-006-p096-p115|S. 96–115]]
- Advances in Financial Machine Learning.pdf, S. 58–77 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 210–229 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-012-p210-p229|S. 210–229]]
- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 286–305 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-016-p286-p305|S. 286–305]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 177–196 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-014-p177-p196|S. 177–196]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 196–214 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-015-p196-p214|S. 196–214]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 215–234 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-016-p215-p234|S. 215–234]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 234–250 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-017-p234-p250|S. 234–250]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 229–248 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-013-p229-p248|S. 229–248]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 343–362 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-019-p343-p362|S. 343–362]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-003-p039-p058|S. 39–58]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 324–343 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-018-p324-p343|S. 324–343]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 343–362 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-019-p343-p362|S. 343–362]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 362–381 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-020-p362-p381|S. 362–381]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-039-p723-p742|S. 723–742]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 53–72 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-005-p053-p072|S. 53–72]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 72–86 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-006-p072-p086|S. 72–86]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 87–106 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-007-p087-p106|S. 87–106]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 106–118 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-008-p106-p118|S. 106–118]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 119–138 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-009-p119-p138|S. 119–138]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 138–150 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-010-p138-p150|S. 138–150]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 170–182 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-012-p170-p182|S. 170–182]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The New Trading For a Living.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-013-p229-p248|S. 229–248]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-015-p267-p286|S. 267–286]]
- The New Trading For a Living.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-016-p286-p305|S. 286–305]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- The New Trading For a Living.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-018-p324-p343|S. 324–343]]
- The New Trading For a Living.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-019-p343-p362|S. 343–362]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-019-p343-p362|S. 343–362]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-020-p362-p381|S. 362–381]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 58–77 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-004-p058-p077|S. 58–77]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 172–191 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-010-p172-p191|S. 172–191]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 191–210 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-011-p191-p210|S. 191–210]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 210–229 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-012-p210-p229|S. 210–229]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 39–40 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-003-p039-p040|S. 39–40]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 362–381 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-020-p362-p381|S. 362–381]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 381–400 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-021-p381-p400|S. 381–400]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 400–419 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-022-p400-p419|S. 400–419]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 59–78 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-004-p059-p078|S. 59–78]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-009-p153-p172|S. 153–172]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-010-p172-p191|S. 172–191]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 411–430 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-024-p411-p430|S. 411–430]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 430–449 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-025-p430-p449|S. 430–449]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-012-p144-p163|S. 144–163]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 163–175 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-013-p163-p175|S. 163–175]]

## Verwandte Themen
