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
aktualisiert: 2026-12-18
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
- Ein Preis über dem Erwartungswert garantiert dem Anbieter Gewinn nur, wenn er die lange Frist im Geschäft bleibt. Über lange Zeit gleichen sich Glück und Pech aus.
- Vor der langen Frist muss die kurze Frist überlebt werden. Dass die Zahl eines Spielers zwanzigmal nacheinander trifft, ist sehr unwahrscheinlich, nach den Wahrscheinlichkeitsgesetzen aber möglich. Geht der Anbieter dadurch aus dem Geschäft, erreicht er die lange Frist nie.
- Auch ein richtig berechneter theoretischer Optionswert lässt offen, wie das kurzfristige Pech beherrscht wird, das zu jeder Wahrscheinlichkeitsrechnung gehört. Risikosteuerung ist mindestens so wichtig wie die Berechnung des theoretischen Werts.
- Ist das Kasino nur mit 50.000 Dollar hinterlegt, ruiniert ein Verlust von 70.000 Dollar auf eine Wette von 2.000 Dollar den Betrieb. Die Auszahlung ist 72.000 Dollar abzüglich des Einsatzes. Mit dem Ende des Betriebs entfällt der 5-Prozent-Vorteil, weil diese Erwartung nur langfristig gilt.
- Zwei sich ausschließende Wetten von je 1.000 Dollar begrenzen den schlimmsten Verlust auf 34.000 Dollar, bei derselben möglichen Einnahme von 2.000 Dollar wie bei der einzelnen Wette von 2.000 Dollar.
- Wer kurzfristig aus dem Spiel ausscheidet, kann die langfristige Wahrscheinlichkeit nicht mehr nutzen. Spreading ist das Mittel, dieses Ausscheiden durch kurzfristiges Pech zu vermeiden.
- Bei der Größe 400 mal 100 wird aus einem erhofften Gewinn von 200,00 ein Verlust von 200,00, wenn die zu 4,00 verkauften Calls bei einer Volatilität von 45 statt 35 Prozent 4,50 wert sind.
- Eine Strategie, die in der Hälfte der Fälle 7000 Dollar Gewinn und in der anderen Hälfte 5000 Dollar Verlust macht, hat langfristig im Schnitt 1000 Dollar Gewinn. Verliert sie beim ersten Mal 5000 Dollar und sind nur 3000 Dollar Kapital da, kann der Händler die späteren Gewinnfälle nicht mehr erleben.
- Kein Händler geht eine Strategie ein, bei der kurzfristiges Pech die Handelskarriere beenden kann. Glück und Pech gleichen sich nur über lange Zeiträume aus. Jeder Händler muss seine Finanzen so führen, dass die unvermeidlichen Pechphasen ihn nicht ruinieren, auch wenn er geschickt handelt.
- Wer eine vernünftige Fehlermarge lässt, soll selbst mit seinen Verlusten nicht im finanziellen Ruin enden.
- Wer eine Position nur dadurch anpasst, dass er immer weiter überteuerte Optionen verkauft, vergrößert sie, im Beispiel von 20 auf 48 mal 31. Eine sehr schnelle Bewegung kann er dann nicht überleben. Einem neuen Händler wird geraten, Anpassungen zu vermeiden, die die Größe erhöhen.
- Manchmal ist die richtige Antwort, den Spread zu verkleinern und dabei Theoretical Edge aufzugeben. Wer das nicht über sich bringt, etwa verkaufte Optionen billiger zurückzukaufen, riskiert eine kurze Handelskarriere.
- Die Maximierung der langfristigen zusammengesetzten Wachstumsrate schließt den Ruin ein, also Eigenkapital null oder darunter durch einen Verlust. Ist der Ruin irgendwann mit positiver Wahrscheinlichkeit erreichbar, sind langfristiger Reichtum und langfristige Wachstumsrate sicher null.
- Der eingesetzte Hebel ist der kleinere aus Half-Kelly und dem Hebel, den der schlimmste historische Einperiodenverlust bei dem noch hingenommenen Einperioden-Drawdown erlaubt.
- Ein historisch noch nie beobachtetes Szenario bleibt in den theoretischen Modellen stumm.
- Überhebeln kann das Eigenkapital auslöschen. Bei Amaranth Advisors 2006 löschte ein Verlust von 6 Milliarden Dollar auf einem einzigen Natural-Gas-Kalenderspread das Eigenkapital des Fonds.
- Eine Anlage verlangt das Versprechen der Kapitalsicherheit; ein hoher Grad an Gewissheit ist vorausgesetzt, auch wenn manche Anlagen Geld verlieren.
- Selbst bei stark günstigen Chancen ist es unklug, alles auf einen einzigen Dreh zu setzen; die kleinen Vorteile zählen wenig, wenn das ganze Geld auf einer Zahl liegt.
- Zu viel Risiko, um Aufmerksamkeit und Interesse zu erzwingen, setzt übergroßen Verlusten und potenziellem Ruin aus.
- Nach der Gewöhnung an ein Risikoniveau braucht es ein höheres, um Aufmerksamkeit zu greifen, wie Süchtige größere Dosen brauchen, um ein Hoch zu erreichen. Der Trader, der die Aufregung des Risikos braucht, um das Interesse am Handel zu halten, muss irgendwann hochgehen. Das ist Sucht, nicht Leidenschaft für die Märkte.
- Aggressiver zu handeln, um verlorenes Geld am selben Tag zurückzuholen, kann aus demselben Verlust ein Bündel an zusätzlichem Tagesverlust machen.
- Bei häufigem und langem Im-Markt-Sein trifft man sicher auf Phasen, in denen Märkte länger irrational bleiben, als man solvent bleiben kann, weil Bewegungen von mehreren Standardabweichungen hinreichend wahrscheinlich sind.
- In einer Serie von Verlusten arbeitet ein hoher Hebel gegen den Trader, bis er sich aufbläst.
- Unterkapitalisierte Trader, die vom Handel leben wollen, nehmen Risiko, bei dem Gewinne und Verluste einen großen Teil des Kontowerts ausmachen.
- Viele Trader verloren Stelle und Karriere durch fehlerhaftes Risikomanagement und fehlende Anpassung an Marktverschiebungen.
- Ein einzelner Trade, den ein junger Trader nach einer zu schnellen Größenerhöhung davonlaufen ließ, blies ihn auf; er erholte sich nie und musste woanders neu anfangen.
- Thorp (1969): Ein günstiges Spiel besitzt eine Strategie, für die die Wahrscheinlichkeit eins beträgt, dass das Kapital WN bei N gegen unendlich positiv bleibt.
- MacLean, Ziemba und Blazenko (1992): Mehr zu setzen als das Kelly-Portfolio senkt die Sicherheit und das langfristige Wachstum. Das Kelly-Portfolio ist bereits die aggressivste noch nutzbare Nutzenfunktion. Mit Schätzfehler ist der Log-Nutzen noch riskanter.
- Wer auf dem verrauschten Binärkanal jedes Mal sein ganzes Kapital setzt, maximiert den Erwartungswert des Kapitals, ist bei großem N aber wahrscheinlich pleite und bei unbegrenzter Fortsetzung mit Wahrscheinlichkeit eins ruiniert.
- Der Anteil, der die exponentielle Wachstumsrate maximiert, liegt in einem nicht endenden Spiel mit Wahrscheinlichkeit eins schließlich dauerhaft vor jedem anderen Anteil.
- Endet das Spiel nach endlich vielen Wetten, ist nicht mehr die Wahrscheinlichkeit eins die Entscheidungsregel. Ob dann alles gesetzt werden soll, hängt davon ab, wie der Spieler Pleite gegen ein Vermögen bewertet.
- Beim Münzwurf mit p größer als 1/2 führt der Einsatz des ganzen Vermögens bei jedem Wurf fast sicher in den Bankrott.
- Nach Dubins und Savage führt ein fester Bruchteil oberhalb des kritischen Werts fast sicher zu Vermögen 0 und ein Bruchteil darunter fast sicher zu unendlichem Vermögen.
- Wird das geometrische Mittel G maximiert und stimmen die Wahrscheinlichkeitsüberzeugungen des Vermögenden, besteht keine Ruinchance.
- Dass ein oft genug wiederholtes Risiko des ganzen Vermögens fast sicher ruiniert, leitet eine einmalige Entscheidung dieser Art nicht.
- Wer mit 1 Dollar verzweifelt 10 Dollar braucht, kann ein Spiel nehmen, das den Maximum-Chance-Test nicht besteht, soll das aber nicht oft tun, wenn er sein Vermögen aufbauen will.
- Der Mindesteinsatz im Blackjack gibt jedem Spieler, der unbegrenzt weiter setzt, eine positive Wahrscheinlichkeit des schließlichen Ruins. Der Höchsteinsatz verhindert, dass ein Martingal das Kasino schlägt.
- Ohne Höchsteinsatz kann ein Spieler mit unendlichen Mitteln ein endliches Kasino fast sicher ruinieren, indem jeder Einsatz so groß ist, dass ein Verlust des Kasinos es vernichtet.
- Die klassischen Gesetze der großen Zahlen sichern beim Roulette mit negativer Erwartung, dass der Spieler mit Wahrscheinlichkeit eins zurückfällt und zurückbleibt und auf lange Sicht nahe an der Erwartung seiner Wetten verliert.
- Baccarat ist trotz der Ähnlichkeit zum Blackjack und trotz perfekten Kartenzählens im Allgemeinen kein günstiges Spiel.
- Wer bei p größer als 1/2 den erwarteten Gewinn durch Einsatz des ganzen Kapitals maximiert, ist nach einem einzigen Verlust ruiniert, und die Wahrscheinlichkeit dafür ist 1 minus p hoch n und geht gegen 1.
- Für einen festen Bruchteil über fc geht das Vermögen fast sicher gegen 0. Bei fc sind Limes superior unendlich und Limes inferior 0 fast sicher. Unterhalb fc wird jede feste Schranke schließlich dauerhaft überschritten, mit Wahrscheinlichkeit eins.
- Gibt es ein Ergebnis mit positiver Wahrscheinlichkeit, bei dem das gewichtete Vermögen nicht positiv ist, tritt der Ruin mit Wahrscheinlichkeit 1 ein.
- Wer wiederholt ein effizientes Portfolio auf der Strecke von (1/3, 1/3) nach (1, 0) im Beispiel mit den beiden Zwei-Punkt-Anlagen wählt, wird mit Wahrscheinlichkeit eins ruiniert. Einige effiziente Markowitz-Strategien haben negative Wachstumsrate und führen nach wiederholten Versuchen in den Ruin, während die Kelly-Strategie eine positive Wachstumsrate hat.
- Die den Ruin minimierende schüchterne Strategie minimiert zugleich den erwarteten Gewinn.
- Logarithmischer Nutzen schließt jedes Portfolio aus, das eine positive Wahrscheinlichkeit des Totalverlusts der Assets hat.
- Ist der Nutzen nach unten unbeschränkt, ist beim optimalen Mix die Wahrscheinlichkeit eins, dass der Wachstumsfaktor strikt positiv bleibt.
- Die Solvenzbedingung verlangt Wahrscheinlichkeit eins dafür, dass das Kapital am nächsten Entscheidungspunkt mindestens minus Y beträgt, also die Schulden den Barwert des Nichtkapitaleinkommens nicht übersteigen.
- Für nach unten unbeschränkte Nutzen muss der Tod einen endlichen negativen Nutzen erhalten. Sonst wäre jeder erwartete Nutzen negativ unendlich, weil ein wenn auch kleines Todesrisiko immer vorhanden ist.
- Zählt man die Person als Kapitalgut, ist der Verlust des gesamten Bargelds kein Totalverlust. Ein Anhänger von E log X kann dadurch in manchen Lagen alles Bargeld riskieren, ohne die Ausschlussregel für den Totalverlust zu verletzen.
- Unter der Definition Wachstum gleich erwarteter Kapitalanstieg kann das Kapital mit einer gegen 1 gehenden Wahrscheinlichkeit unter den Startwert fallen. Die verwendete Definition verlangt deshalb, dass die Wahrscheinlichkeit, später darüber zu liegen, gegen 1 geht.
- Bei zeitlich unabhängigen Renditen können mean-variance-effiziente Portfolios nach einer unendlichen Folge von Wiederanlagen vollständig ruinieren. Solche Folgen können erwartungsnutzenoptimal bleiben, wenn der Horizont endlich ist und je Periode konsumiert wird.
- x gleich minus Y ist ein absorbierender Fangzustand: nichts wird konsumiert, nichts produktiv angelegt, der Kredit beträgt Y, und das gesamte Nichtkapitaleinkommen dient dem Zins. In den Modellen II und III ist er bei Start darüber in endlicher Zeit unerreichbar, weil der Wachstumsfaktor mit Wahrscheinlichkeit 1 positiv ist.
- Im Kreditbeispiel ist das Endvermögen mit Wahrscheinlichkeit 1/2 negativ, sobald Kredit aufgenommen wird. Bei dem Ausgang, der den Aufzinsungsfaktor auf null setzt, verliert der Gläubiger das gesamte Darlehen.
- Growth-Optimum-Portfolios maximieren die Wahrscheinlichkeit, ein gegebenes Vermögen in fester Zeit zu überschreiten. In Modell IV ist asymptotisches Wachstum an α mal r größer als 1 gebunden; ohne diese Bedingung ist Nichtrückgang gesichert, Wachstum aber nicht.
- Beim Münzwurf mit Gewinnwahrscheinlichkeit p > 1/2 führt der volle Einsatz y = 1 mit Wahrscheinlichkeit 1 − p hoch n in n oder weniger Versuchen zum Ruin, und diese Wahrscheinlichkeit geht mit n gegen 1.
- Breiman nennt ein Spiel günstig, wenn eine Strategie das Vermögen fast sicher gegen unendlich wachsen lässt. Er zeigt, dass das gleichwertig dazu ist, dass der maximale erwartete Log-Zuwachs φ(γ*) positiv ist.
- Eine feste stetige Entnahme c > 0 erzeugt eine Gefahrenzone mit positiver Ruinwahrscheinlichkeit und eine sichere Zone ohne Konkurschance. Die sichere Zone ist vor dem Bankrott nicht mit Wahrscheinlichkeit eins erreichbar, aber für jedes ε > 0 ε-optimal.
- Eine voll optimale Politik für das Erreichen der sicheren Zone vor dem Bankrott existiert nicht. Grund ist, dass die Varianz des Vermögens bis auf null steuerbar ist; genau diese Eigenschaft verletzt die Existenzbedingungen verwandter Modelle.
- Für jedes Zwischenziel b strikt unter c/r existiert dagegen eine optimale Politik, die die Wahrscheinlichkeit maximiert, b vor dem Bankrottpunkt a zu treffen, und die einen festen Anteil des Abstands zu c/r investiert.
- Die minimierte erwartete abgezinste Strafe bei Bankrott, gleichwertig mit der minimierten erwarteten abgezinsten Zeit bis zum Bankrott, hat eine explizite optimale Politik. Auch sie investiert einen festen Anteil des Abstands zur sicheren Region, mit anderem Proportionalitätsfaktor.
- Majumdar und Radner (1991) haben keine risikofreie Anlage und keine sichere Region; ihre Bedingungen scheitern hier, weil die Varianz bis null steuerbar ist. Browne (1995) hat stochastische Entnahmen ohne sichere Region. Roy (1995) ist diskret, ohne Kredit und mit beschränktem Träger der riskanten Rendite.
- Die Drift kann wegen c > 0 bei niedrigem Vermögen negativ sein und ist nicht vollständig steuerbar; die Varianz ist es.
- Solange das Ziel b streng unter dem sicheren Punkt c/r liegt, existiert eine optimale Politik, die die Wahrscheinlichkeit maximiert, b vor dem Ruinpunkt a zu treffen. Für das Ziel c/r selbst existiert keine optimale Politik, die die sichere Region vor dem Bankrott in endlicher Zeit erreicht.
- Unter der ruinminimierenden Politik ist c/r eine anziehende Schranke, die in endlicher erwarteter Zeit unerreichbar bleibt. Der Investor wird in eine Asymptote gezogen, die auf c/r zutreibt, überschreitet sie aber nicht.
- Mit r gleich 0 ist die einzige Überlebensmöglichkeit, stets in die riskante Aktie zu investieren, und die Ruinwahrscheinlichkeit bleibt für jedes endliche Vermögen positiv.
- Die Kelly-Strategie von MacLean, Ziemba und Blazenko schneidet auf den Sicherheitsmaßen ungünstig ab und lässt im Allgemeinen ein erhebliches Risiko, einen wesentlichen Teil des Vermögens zu verlieren.
- Ein Sicherheitsmaß ist die Wahrscheinlichkeit, ein höheres Ziel U zu erreichen, bevor das Vermögen auf ein tieferes Niveau L fällt. Für U gleich dem Doppelten und L gleich der Hälfte des Startvermögens ist das die Wahrscheinlichkeit, zu verdoppeln, bevor man halbiert.
- Mehr als den Kelly-Einsatz zu wetten ist im Wachstum-Sicherheit-Sinn dominiert. Beim Blackjack fallen oberhalb des optimalen Anteils 0,02 Wachstumsrate und die Chance, zu verdoppeln bevor man halbiert, gemeinsam.
- Trotz positiver Edge können Lotto-Spieler mit unpopulären Zahlen verlieren, aus den Gründen, die Chernoff nennt: Rückkehr zum Mittel und Gambler's Ruin.
- Für eine einzige 1-Dollar-Karte im mittleren Carryover-Fall braucht die Kelly-Rechnung eine Bankroll von 1 Million Dollar, im extremen Fall über 150.000 Dollar. Darunter ist der wissenschaftlich bemessene Einsatz nicht zu rechtfertigen.
- Nicht bereits Reiche können das Lotto auf diesem Weg außer in gepoolten Syndikaten nicht mit Zutrauen schlagen. Die mittleren Zeiten bis zum Ziel liegen bei Millionen bis Hunderten von Millionen Jahren.
- Beim Pferdebeispiel hat die 10-Prozent-Strategie, die über dem Kelly-Bruch liegt, zugleich weniger Wachstum und weniger Sicherheit als die Kelly-Strategie.
- Bei erheblicher Renditeunsicherheit ist unter der Capital-Growth-Strategie die Wahrscheinlichkeit hoch, dass das Vermögen irgendwann vernachlässigbar klein wird.
- In der Simulation mit Startvermögen 1.000 Dollar und 700 unabhängigen Wetten zum Erwartungswert 1,14 Dollar je Dollar liegt das minimale Endvermögen des Kelly-Spielers bei 18 Dollar, während in 166 von 1.000 Wiederholungen mindestens 1.000.000 Dollar erreicht werden.
- Die Kontrolle dieses Abwärtsrisikos wird neben der Varianz und dem VaR über eine periodenweise Drawdown-Schranke geführt, weil ein großer Zwischenverlust den Investor praktisch aus dem Spiel werfen kann.
- Unter der wachstumsoptimalen Politik ist die Wahrscheinlichkeit, ein oberes Ziel zu erreichen, bevor das Vermögensverhältnis auf 0 fällt, gleich 1. Die erwartete Zeit, die Schranke 0 zu treffen, ist unendlich, weil der Drift des Verhältnisses positiv ist.
- Für die verlangte Erfolgswahrscheinlichkeit p gleich 1 wird b gleich minus l, und die untere Schranke ist unerreichbar, entsprechend Portfolio-Insurance-Modellen (Browne 1997).
- Bei 14 Prozent Vorteil auf jedes Spiel kann ein Anleger, der den erwarteten Logarithmus maximiert, 98 Prozent des Anfangsvermögens verlieren. Mit ziemlich hoher Wahrscheinlichkeit ist zugleich das Zehn- oder Hundertfache möglich.
- Günstige Renditen Periode für Periode schützen nicht davor, fast das gesamte Vermögen zu verlieren. In der reinen Theorie tritt das auf; Hedgefonds und andere Anleger können Verluste mit Financial Engineering begrenzen.
- Wie günstig die Gelegenheiten und wie lang der endliche Horizont auch sind, eine Folge schlechter Szenarien kann den größten Teil des Anfangskapitals vernichten.
- Voller Kelly dominiert Fractional Kelly nicht stochastisch. Der Arrow-Pratt-Index nahe null erzeugt wilde Schwünge des Vermögens. Um das Risiko zu senken, muss der Kelly-Bruchteil gesenkt werden; Half Kelly kann immer noch große Verluste bringen.
- Proebstings Paradox: Eine Serie günstiger Wetten kann asymptotisch ruinieren, wenn die Wetten zu verschiedenen Zeitpunkten korreliert sind. Unabhängige oder schwach abhängige Wetten bei vollem Kelly oder einem festen Bruchteil darunter erzeugen weiterhin exponentielles Wachstum.
- Selbst eine lange Folge sehr guter Wetten kann einen großen Verlust erzeugen; die meiste Zeit ist der Gewinn groß. Es kann lange dauern, bis Kelly eine wesentlich andere Strategie mit hoher Wahrscheinlichkeit überholt.
- Werden schwarze Schwäne als Extremszenario mit angegebenen Folgen in die Optimierung aufgenommen, sinkt der Kelly-Einsatz.
- Die Solvenzbedingung verlangt, dass Anfangskapital plus kapitalisiertes künftiges Einkommen in jeder Periode mit Wahrscheinlichkeit eins nicht negativ ist. Der Investor bleibt damit mit Sicherheit solvent.
- No-easy-money schließt eine riskante Mischung aus, die mit Wahrscheinlichkeit eins den risikofreien Satz schlägt, und eine Long-Short-Mischung, die einen Verlust über den risikofreien Leihsatz hinaus ausschließt.
- Ist (1+r*)^γ größer als 1+ρ, divergiert das Problem der ewigen Lebenszeit: Die Wertfunktion geht gegen unendlich und ist nicht wohldefiniert. Für γ ≤ 0 und positive Zeitpräferenz kann das nicht auftreten.
- Für nach oben unbeschränkten Potenznutzen ist eine Schranke an Nutzenparameter, riskante Renditen und Diskontfaktor nötig, damit die Wertfunktion im unendlichen Horizont endlich bleibt.
- Eine sonst risikofreie Anleihe kann plötzlich wertlos werden. Die optimale Aktienquote steigt mit dieser Ausfallwahrscheinlichkeit. Der Tod wird als stationärer Poisson-Prozess modelliert.
- Bei unsicherer Lebenszeit und ohne Vermächtnis ist das Konsum-Investitions-Problem identisch mit einem Modell unendlicher Lebenszeit, dessen subjektive Zeitpräferenz der Kehrwert der Lebenserwartung ist.
- Die erwartete Zeit bis zu einem vorgegebenen Vermögensziel ist unter der Expected-Log-Strategie asymptotisch am kürzesten. Gegenüber einer wesentlich anderen Strategie wird das Vermögensverhältnis mit Wahrscheinlichkeit eins unendlich.
- Maximales E log verfehlt bei nichtlogarithmischem Nutzen selbst für beliebig große Horizonte den erwarteten Nutzen des Endvermögens. Bei beschränktem Nutzen gilt das nur eingeschränkt, im Sinn der Einschränkung von Markowitz (1976).
- Kelly vermeidet eine positive Wahrscheinlichkeit des Totalverlusts. Ein Bruch von 1 wäre bei einem Totalverlust der Anlage der Ruin, deshalb liegt der Kelly-Bruch unter 1. Bei zwei gleichen unabhängigen Anlagen liegt jeder Einzelbruch unter 1/2.
- Ist das Kapital unendlich teilbar, sind beliebig kleine Einsätze erlaubt und wird nur günstig gewettet, tritt weder absoluter Ruin ein, Kapital gleich null, noch asymptotischer Ruin, Kapital gegen null mit positiver Wahrscheinlichkeit.
- Ohne Hebel und bei unendlich teilbarem Kapital erreicht proportionales Kelly nie den vollständigen Ruin, weil nie das gesamte Vermögen gesetzt wird, sofern ein Verlust möglich ist. Bei diskretem Kapital bleibt mindestens eine Einheit, dann wird nicht mehr gesetzt.
- Mit geliehenem Geld über das eigene Vermögen hinaus kann mehr als das Anfangskapital verloren gehen. Hebeln über volles Kelly hinaus wird durch eine wachsende Bankrottwahrscheinlichkeit aufgezehrt.
- Langfristig vermeidet Kelly den Bankrott. Eine endliche Folge schlechter Ergebnisse kann dennoch den größten Teil des Anfangskapitals vernichten.
- Der E-log-Wetter riskiert nie den Ruin (Hakansson und Miller 1975). Für eine endliche Folge kann dennoch jede Strategie, auch Kelly, erheblich verlieren.
- Überwetten führte bei Long Term Capital in die Katastrophe. Jenseits des Kelly-Einsatzes fällt das langfristige Wachstum, und beim weiteren Überschreiten des doppelten Kelly wird es negativ.
- Viele risikoscheue Investoren mit monoton steigendem Nutzen laufen auf Politiken zu, die langfristig fast sicher den Ruin riskieren, obwohl Politiken erreichbar sind, die fast sicher wachsen.
- Die Solvenzbedingung ist, dass das Vermögen in jeder Periode mit Wahrscheinlichkeit 1 nicht negativ ist. Ist die erwartete logarithmische Wachstumsrate durch eine negative Zahl nach oben begrenzt, geht das Vermögen gegen null.
- Beim Münzwurf liegt jede feste Bruchteilstrategie zurück, wenn Gewinne und Verluste gleich häufig sind.
- Kelly und anteiliges Kelly sind für endliche Folgen nie ein sicherer Gewinn. Die Zeit bis zur Dominanz einer wesentlich anderen Strategie kann 157 Jahre oder zwei Millionen Versuche betragen, sodass mittelfristig ein starkes Zurückbleiben möglich ist.
- Die wachstumsoptimale Strategie riskiert nie den Ruin: die Wahrscheinlichkeit, dass die Periodenbruttorendite des optimalen Portfolios null ist, ist null.
- Das schließt nicht aus, dass die Solvenzbedingung bindet. Der erwartete Logarithmus kann existieren, obwohl die Rendite die null berührt, wenn der untere Schwanz sehr dünn ist.
- Ist der erwartete Logarithmus der Bruttorendite negativ, geht das Vermögen bei stationärer Politik gegen null. Für einen positiven Potenzexponenten kann die langfristige Wachstumsrate negativ sein, sodass das Kapital fast sicher verschwindet, während der Erwartungsnutzen wächst.
- Risikoaversion und ein günstiges Spiel genügen nicht, um Kapitalwachstum zu sichern.
- Die Solvenz im Grundmodell verlangt, dass das Vermögen in jeder Periode mit Wahrscheinlichkeit 1 nicht negativ ist. Im Konsummodell mit Arbeitseinkommen darf es mit Wahrscheinlichkeit 1 nicht unter den negativen Barwert des künftigen Arbeitseinkommens fallen.
- MacLean, Ziemba und Blazenko (1992, S. 1564): Die Kelly-Strategie riskiert nie den Ruin, birgt aber im Allgemeinen ein beträchtliches Risiko, einen erheblichen Teil des Vermögens zu verlieren.
- Dieses Verlustrisiko motiviert Kriterien auf Basis von Shortfall-Wahrscheinlichkeiten, darunter die Arbeiten von Browne (1995, 1999a, 1999b) und von Bielecki, Pliska und Sherris (2000).
- Die Wahrscheinlichkeit, das Wachstumsziel zu verfehlen, fällt für T gegen unendlich nur dann gegen null, wenn die erwartete Logrendite des Portfolios über log r liegt.
- Ist das Ziel höchstens der konstante risikolose Satz, lässt sich die Unterperformance ausschließen, indem das gesamte Vermögen in dieses Papier gelegt wird.
- Abbildung 1 zeigt selbst für das am schnellsten abklingende Portfolio noch fast 20 Prozent Wahrscheinlichkeit, nach 50 Jahren unter dem Ziel von 8 Prozent zu liegen, obwohl der risikolose Satz 7 Prozent und die instantane erwartete Aktienrendite 15 Prozent beträgt.
- Investoren mit höherem Wachstumsziel tragen eine höhere Wahrscheinlichkeit, dieses Ziel zu verfehlen, weil sie aggressivere Portfolios brauchen, damit die Unterperformance asymptotisch überhaupt gegen null geht.
- Bodie (1995, S. 19) hält die Shortfall-Wahrscheinlichkeit für ein mangelhaftes Risikomaß, weil sie die Größe des möglichen Fehlbetrags vollständig ignoriert.
- Basak und Shapiro (2001) führen die Schwächen eines VaR-beschränkten Agenten darauf zurück, dass er die Wahrscheinlichkeit eines Verlusts steuert und nicht dessen Höhe; die Zielwachstumsrate übernimmt im horizontfreien Decay-Rate-Kriterium eine vergleichbare Funktion.
- Im Blackjack-Beispiel kann nicht mehr als das Anfangsvermögen verloren werden.
- Aucamp (1993) hält es für praktisch möglich, dass die asymptotische Outperformance erst nach Hunderten von Jahren mit hoher Wahrscheinlichkeit eintritt.
- Die Wahrscheinlichkeit, einen konstanten Wachstumspfad von 1 Prozent je Wette zu verfehlen, geht für die Einsätze 8, 14,1 und 20 Prozent gegen null, aber langsam; am schnellsten beim Einsatz 14,1 Prozent.
- MacLean, Ziemba und Blazenko definieren Sicherheit entweder zu einem festen T oder zugleich für alle kleinen und großen T; der Aufsatz betont dagegen die Sicherheit nach hinreichend großem T und stellt fest, dass der dafür beste Einsatz in den untersuchten Problemen meist auch bei kleinerem T vergleichsweise sicher ist.
- Browne (1995) behandelt optimale Anlage bei einem zufälligen Risikoprozess mit Exponentialnutzen und Minimierung der Ruinwahrscheinlichkeit.
- Ferguson (1965): Geht die Ruinwahrscheinlichkeit exponentiell gegen null, wenn das Vermögen gegen unendlich geht, dann ist die Maximierung des erwarteten Exponentialnutzens für einen passenden Koeffizienten bei großem Vermögen näherungsweise gültig.
- Die Unterperformance-Wahrscheinlichkeiten selbst fallen exponentiell gegen null, sobald die erwartete Logrendite über der Benchmark-Wachstumsrate liegt.
- Full Kelly ist kurzfristig sehr riskant: bei einem Edge von 1 Prozent kann ein Blackjack-Spieler nach wenigen Stunden im Minus sein.
- Der Log-Nutzen schließt Wetten mit nennenswerter Wahrscheinlichkeit eines Endvermögens nahe null aus, weil der Nutzen dort minus unendlich wird.
- Linearer Nutzen führt zu sehr großen Einsätzen und ist sehr riskant.
- Ein fehlerhaft zu hoch geschätzter Mittelwert macht Überwetten leicht.
- Die Einsatzgröße hängt weitgehend von der Verlustwahrscheinlichkeit ab, und Überwetten ist zu vermeiden.
- Nach Breiman 1961 verhindert das Kelly-Kriterium den Bankrott.
- Dieselbe Theorie minimiert die erwartete Zeit bis zu einem vorgegebenen Vermögensziel, wenn dieses Ziel wächst.
- Die Familie der Potenznutzen reicht bis zu unendlicher Risikoaversion bei γ gegen minus unendlich.
- Leerverkäufe sind ausgeschlossen, und die Kreditaufnahme ist durch Initial Margins nach oben begrenzt.
- Maximieren des erwarteten Vermögens durch Vollsetzen hat die Ruinwahrscheinlichkeit 1 − p^n, und die geht gegen 1.
- Bei festem Bruch streng zwischen 0 und 1 ist die Wahrscheinlichkeit, exakt null zu erreichen, null.
- Ist der Wachstumskoeffizient negativ, geht das Vermögen trotzdem fast sicher gegen null; ist er null, oszilliert das Vermögen fast sicher zwischen null und unendlich.
- Der kritische Bruch fc liegt über f* und unter 1. Im Beispiel p = 0,53 ist f* = 0,06 und fc etwa 0,12; dauerhaft mehr als etwa 12 Prozent führt fast sicher in den Ruin.
- Mit einem Mindesteinsatz ist Ruin im üblichen Sinn immer möglich. Ist dieser Einsatz klein gegenüber dem Startkapital, ist diese Wahrscheinlichkeit vernachlässigbar.
- Bei einem fairen Münzwurf, wobei fair ohne Drift bedeutet, ist die erwartete Zeit bis zum Ruin für einen Spieler mit endlichem Kapital unendlich.
- Feller gibt die Spieldauer D = z(a − z) an, wobei z das Anfangskapital ist, der Ruin bei 0 liegt und a das Ziel ist.
- Der Grenzwert dieser Spieldauer D(a) ist unendlich, wenn das Ziel a gegen unendlich geht.
- Konten werden entweder durch eine Verlustserie oder durch einen einzigen abgrundtief schlechten Trade zerstört.
- Eine Serie schlechter Trades wirft einen sicher aus dem Geschäft, wenn die Risiken für die Kontogröße zu groß sind, unabhängig von der Güte des Systems.
- Ein Verlierer kann ein großes Konto fast so schnell zerstören wie ein kleines.
- Die meisten Trader ertragen den Schmerz schwerer Verluste nicht, sterben als Trader nach dem Tiefpunkt und werden aus den Märkten gespült; die wenigen Überlebenden erkennen, dass das Hauptproblem nicht ihre Methode ist, sondern ihr Denken.
- Das erste unerwartete Ereignis lässt ein Konto abstürzen, das einem automatischen System ohne menschliches Urteil überlassen wurde.
- Keine Verlustserie darf einen aus dem Spiel werfen.
- Mit wenig Geld zu handeln ist dann falsch, wenn die Art des Handelns den wahrscheinlichen Ruin garantiert. Kleine Beträge gehen, wenn dieser Ruin nicht garantiert wird. Die meisten kleinen Trader können das nicht.
- Bei 50.000 Dollar und fünf oder mehr Rohstoffen zugleich kann das hohe Risiko hohe Renditen bringen und das Konto schließlich ruinieren.
- Im Experiment von Ralph Vince bleiben nach drei Verlusten zu je 100 Dollar und einem nächsten Einsatz von 400 Dollar 300 Dollar, und die Chance, das Startkapital zurückzuholen, ist fast nicht vorhanden.
- Den Einsatz von 20 Prozent des jeweils neuen Eigenkapitals, der im Spiel den Maximalgewinn gebracht hätte, empfiehlt Tharp nicht.
- Wer 30 Prozent oder mehr nur zum Überleben aus dem Trading braucht, ist kaum haltbar. Ein Drawdown von 30 Prozent am Anfang, der durchaus möglich ist, macht die Lage sehr dünn.
- Drei Prozent des Eigenkapitals auf eine einzelne Position gelten Seykota und Basso schon als Gunslinger. Die meisten nehmen mehr, und die Risikoschätzung ist wegen der extremen Ränder zu niedrig.
- Viele kleine Anleger gehen pleite, weil sie Verluste nicht nehmen können.
- Für Bassos Kunden ist ein Drawdown über 15 Prozent oder länger als ein Jahr tödlich. Viele würden das Mandat entziehen.
- Eine unpassende Positionsgröße führt in den Ruin, ob Ruin als Verlust von 50 Prozent des Kapitals oder als Verlust des gesamten Kapitals verstanden wird.
- Die Positionsgröße kann den Bankrott verursachen, unabhängig davon, wie gut das System ist.
- Ein einzelner großer Verlust kann das ganze kurzfristige System ruinieren und den Händler psychologisch zerstören.
- Ist das Kapital zu klein, können wenige Verlusttrades es zerstören, und man kann nicht weiter handeln.
- Viele sind an einem soliden System gescheitert, weil sie überhebelt oder unterkapitalisiert waren oder die Verteilung der Trades nicht ausgehalten haben.
- Ein System, mit dem man in 90 Prozent der Fälle recht hat, kann das ganze Kapital verlieren, wenn der durchschnittliche Verlust 2.700 Dollar und der durchschnittliche Gewinn 275 Dollar beträgt, Erwartung minus 22,5.
- In einem Spiel mit positivem Erwartungswert verloren 95 Prozent von 40 Doktoren, weil sie zu viel riskierten. Die mathematischen Verluste kamen vom zu hohen Einsatz, die psychischen Gründe waren Gier, das Verkennen der Chancen und in manchen Fällen sogar der Wunsch zu scheitern.
- Die Chance von vier Verlusten in Folge beträgt 0,0256 und ist in einem Spiel mit 100 Versuchen trotzdem nahezu sicher mindestens einmal. Danach können 150 oder 300 Prozent nötig sein, nur um wieder auf den Ausgang zu kommen, und die volle Erholung ist sehr unwahrscheinlich.
- Erhöht eine Martingale-Strategie den Einsatz in der Verlustserie, kommt irgendwann eine Serie, die bankrott macht. Bei einer Gewinnchance unter 50 Prozent können die Serien erheblich sein.
- Ein Schneeball größer als die Mauer zerstört die Mauer, unabhängig vom Verhältnis der Farben.
- Konten unter 50.000 Dollar sind klein, typische Konten nur 1.000 bis 10.000 Dollar. Die mathematischen Chancen des Scheiterns sind allein wegen der Kontogröße sehr hoch.
- Verluste über 50 Prozent Drawdown brauchen riesige, unwahrscheinliche Gewinne für den Ausgleich. 40 Prozent Drawdown brauchen 66,7 Prozent, 50 Prozent brauchen 100 Prozent. Bis 20 Prozent genügt ein mäßig größerer Gewinn, höchstens 25 Prozent größer.
- Mit wenig Eigenkapital löscht die Positionsgröße sehr leicht aus. Ist die Schneewand zu klein, löscht die erste große schwarze Schneekugel aus, gleich wie gut das System ist und wie gut man vorbereitet ist.
- Wer Gewinne weiter hebelt, statt mit wachsendem Kapital zu diversifizieren und den Hebel zu senken, riskiert den vollständigen Verlust.
- Die 50-Jahre-Regel vergleicht das mit Deichen gegen das größte Hochwasser von 50 Jahren. Ein sorgfältig gebautes System kann einmal im Leben extremen Preisbewegungen begegnen, die es auslöschen.
- Gallacher: das Risiko steigt mit Exposure und mit der Zeit. Wer eine einzige Einheit mit allem Geld der Welt handelt, kann schließlich alles verlieren. Das gilt wahrscheinlich für die meisten Trader, nicht für alle.
- N Positionen über ein Jahr entsprechen einer Position über N Jahre beim möglichen Equity-Drawdown.
- Die Prozentsätze, bei denen das System zusammenbricht, unterscheiden sich stark zwischen dem Risiko auf dem 21-Tage-Extrem und der 20-Tage-Average-True-Range, weil die Basiszahl vor der Prozentrechnung verschieden groß ist.
- Ein System, das immer recht hat, große Gewinne macht und nie einen Drawdown erleidet, existiert nicht.
- Selbst mit einer guten Handelsstrategie kann das Konto bankrottgehen, wenn das Risiko nicht richtig kontrolliert wird.
- Trader verwerfen Verhältnisse unter 1 in dem Glauben, das könne langfristig zum Ruin führen; niedrige Verhältnisse bleiben bei hoher Trefferquote langfristig profitabel möglich.
- Ein Drawdown von 50 Prozent ist nahezu sicher nicht aufholbar und deutet auf eine Strategie ohne Vorteil.
- Beim Martingale kann bis zum Erscheinen eines Gewinntrades nicht mehr genug Kapital für eine ausreichend große Position vorhanden sein, und das Konto geht bankrott.
- Ohne wirklich unendliches Kapital ist eine Verlustserie von 10 Trades und mehr sehr möglich; das Konto kann dann so geschmälert sein, dass kein weiterer Trade versucht werden kann.
- Startet man mit 0,2 Prozent, zwingt eine Serie von 7 Verlusten zu mindestens 25,6 Prozent des gesamten Kapitals im nächsten Trade, und nach 10 Verlusten ist man draußen.
- Befürworter argumentieren, unendlich viele Verlusttrades seien unmöglich; statistisch mag das stimmen, aber das behebt nicht das Kapitalproblem vor dem nächsten Gewinntrade.
- Diese Art Management kann eine verlierende Strategie ohne Vorteil und ohne Logik künstlich in eine Gewinnstrategie verwandeln.
- Studien zur Machbarkeit des Martingale und seiner Langfristergebnisse über eine ausreichende Zahl von Trades enden damit, dass das Konto immer in den roten Zahlen landet.
- Beim Exponentialmodell ist ein vollständiger Bankrott mathematisch unmöglich, weil die Größe proportional zur Equity bleibt; das Konto soll dennoch aktiv geführt und vor dieser Lage geschlossen werden.
- Viele der besten auf solchen Plattformen sichtbaren Strategien, in die man wie bei professionellen Managern investieren kann, nutzen diese Art Management; sie zu erkennen vermeidet ein unannehmbares Risiko.
- Diese Strategie ist weit entfernt von dem, was professionelle Manager tun.
- Bei der weicheren Variante kompensiert ein Gewinntrade die vorherigen Verluste nicht.
- Im linearen Modell steigt in einer Verlustserie der Risikoprozentsatz, obwohl der Geldbetrag konstant bleibt, weil das Konto sinkt.
- Alles auf eine einzelne Wette zu setzen sucht den Ruin, weil die Zufälligkeit des Pfades aus dem Spiel nehmen kann.
- Mäßige Einsätze bei konstantem Edge lassen mehr Wetten den Zufall überwinden.
- Über 100 oder mehr Trades wird ein Edge tendenziell sichtbar, besonders wenn keine Strategie mit hoher Trefferquote und hohem Blowup gefahren wird, wie das nackte Verkaufen von Optionen.
- Selbst bei konstantem Edge und relativ konstantem Endpunkt können die Pfade über 100 Trades äußerst verschieden sein. Viele Läufe von Carstens' Forecaster zeigen, wie viele solche Wege es gibt.
- Solange die Voraussicht unvollkommen ist, darf man bei keiner einzelnen Gelegenheit ein Ruinrisiko eingehen.
- Ein überlegener Edge kann durch einen einzigen katastrophalen Verlust vollständig zunichtegemacht werden.
- Ein probabilistischer Edge arbeitet über die Zeit, kann aber jederzeit Verlustserien erzeugen, die bei zu großer Größe das Konto ruinieren.
- All-in auf einen einzelnen Trade ist unklug, auch wenn die Chancen günstig sind. Drei Könige im Poker kann man aggressiv setzen und trotzdem gegen ein Full House verlieren.
- Bei aktivem Handel mit Dutzenden Trades im Monat oder Quartal tritt ein adverses Ereignis, das man sich als eines von zwanzig vorstellt, garantiert ein.
- Eine adverse Overnight-Excursion von 1 Prozent kann bei einer hoch gehebelten S&P-Futures-Position lähmend sein.
- Verliert man die Hälfte des Geldes, muss man das verbleibende Kapital verdoppeln, nur um zum Start zurückzukehren.
- Bei einer Trefferquote von 50 Prozent betragen die Chancen zwei aufeinanderfolgender Verlusttrades 25 Prozent, drei 12,5 Prozent, vier 6,25 Prozent und fünf etwas über 3 Prozent.
- Bei 50 Trades im Jahr trifft man fast sicher Serien von vier und fünf aufeinanderfolgenden Verlierern. Dieses Ruinrisiko muss man überleben können.
- Zehn Prozent des Anfangskapitals je Trade führen wahrscheinlich dazu, dass man das verbleibende Geld verdoppeln muss, nur um breakeven zu sein.
- Höchstens 1 Prozent je Trade lässt eine erwartbare Verlustserie Konto und Psyche wahrscheinlich unversehrt.
- Drei Monate am unteren Verlustlimit von 10 Prozent würden über 40 Prozent auf dem verbleibenden Kapital zum Breakeven verlangen.
- Man kann das Spiel nicht gewinnen, wenn man nicht im Spiel bleibt.
- Zwei oder mehr Methoden mit positiver erwarteter Rendite und relativ unkorrelierten Renditeströmen puffern die Verlustserie einer einzelnen Methode.
- Die Kelly-Strategie hat ein Ruinrisiko von null.
- Mehr als das Doppelte der Kelly-Quote macht die Wachstumsrate negativ, und das Kapital schmilzt mit größerem Einsatz weiter.
- Den Einsatz nach jedem Verlust zu verdoppeln, bis ein Gewinn kommt, beendet viele Läufe mit einer Einheit Gewinn und verliert irgendwann die ganze Bankroll. Die Erwartung der Verteilung bleibt unverändert.
- Proportionales Setzen erreicht bei unendlich teilbarer Währung nie die Null.
- Theoretisch gibt es unter Kelly und jedem proportionalen Schema keinen Bankrott. Praktisch kostet ein Drawdown von 90 Prozent die Stelle so schnell wie einer von 100 Prozent.
- Eine negative Progression, die nach Verlusten erhöht, kann durch eine schlechte Verlustserie schnell auslöschen.
- Julian Braun simulierte Oscars System mit Hauslimit 500 Einheiten und Trefferwahrscheinlichkeit 244/495. In 280.000 Versuchen gab es 66 Katastrophen am Limit, mit einem mittleren Verlust von 13.000 Einheiten.
- Unter beiden Lesarten von Kelly, Wachstum und logarithmischer Nutzen, ist der Totalverlust unendlich schlecht, ein Zurück gibt es nicht. Auffüllbares Kapital aus anderem Einkommen oder von einem Geldgeber passt nicht in diese Lesart. Leib (1995) rät Amateuren deshalb zu aggressiverem Einsatz als Profis.
- Die Mathematik lässt sich nicht betrügen. Katastrophen lassen sich in die Zukunft schieben, statt sie fortlaufend zu erleben, und bis zu einem Grad lässt sich wählen, wann die unvermeidlichen Verluste anfallen. Eine Progression macht aus einer negativen Edge keine positive.
- Zu viel Einsatz aus einer überschätzten Erfolgswahrscheinlichkeit führt ins Verderben.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Ein Stop-Loss über dem maximalen Intraday-Drawdown des Backtests kann ein künftiges Black-Swan-Ereignis am Weg in den Ruin hindern.
- Ohne diesen Schutz kann ein Wechsel von Mean Reversion zu einem anhaltenden Trend einen Verlust von 100 Prozent erzeugen.
- Bei CPPI wird die Strategie aufgegeben, wenn das Handels-Subkonto vollständig verloren ist; der Drawdown des Gesamtkontos ist dann auf minus D begrenzt.
- Stetige Gewinne sind psychisch besser als wilde Schwankungen, auch bei gleichem Endertrag.
- Die Rendite je Risikoeinheit hält eher in der Leistungszone als extreme Renditemuster.
- Mit umsichtiger Positionsgröße können die eigenen Renditen stabil bleiben, auch wenn die Märkte dicke Ränder haben.
- In Modell IV ist die geschlossene Lösung an die Bedingung geknüpft, dass das Kapital mit Wahrscheinlichkeit 1 von Periode zu Periode nicht fällt. α mal r mindestens 1 ist notwendig, aber nicht hinreichend.

## Risiken und Grenzen

- Bernoulli: Das gesamte Vermögen in einem Glücksspiel zu riskieren ist das Verhalten eines Einfaltspinsels, wie groß der mögliche Gewinn auch sei. Schon ein absolut faires Spiel erzeugt wegen der konkaven Nutzenkurve einen erwarteten Verlust, und die Unklugheit steigt mit dem ausgesetzten Anteil.
- Im Beispiel mit zwei Spielern zu je 100 Dukaten und einem Einsatz von je 50 beträgt der erwartete Verlust mehr als 13 Dukaten.
- Die wachstumsoptimale Politik minimiert die erwartete Zeit bis zum Ziel und trägt zugleich eine Wahrscheinlichkeit, vorher eine positive Shortfall-Schranke l zu treffen. Diese Wahrscheinlichkeit ist vom Benchmark und von den übrigen Modellparametern unabhängig.
- Proebsting zeigt eine Ausnahme bei verketteten Quoten auf dasselbe Ereignis: eine Folge günstiger Wetten kann asymptotischen Ruin erzeugen, weil die Summe der Kelly-Einsätze beliebig nahe an das ganze Kapital rückt. Bei Quoten 2 hoch n zu 1 ist diese Summe genau 1.
- Bei einer einzelnen Wette auf eine faire Münze setzt Kelly nie mehr als die Hälfte, wie hoch die Quote auch ist.
- Fractional Kelly mit c zwischen 0 und 1 umgeht diese Verführung voraussichtlich.
- Dass Kelly und jeder feste Bruch unter 1 exponentiell wachsen und damit vom Ruin wegführen, wird unter unabhängigen Wetten oder begrenzter Abhängigkeit hergeleitet. Die Verkettung auf ein Ereignis widerlegt diese Wachstumseigenschaft nicht.
- Ein zu günstig angesetztes Szenario führt zu einem Einsatz über dem Kelly-Bruch und damit zu mehr Risiko und weniger Rendite.
- Steigt eine Aktie über den Ausübungspreis eines nackten Calls, ist der Schreiber dem Ruinrisiko ausgesetzt.
- Der nackte Schreiber hat unbegrenztes Risiko, wenn die Position gegen ihn läuft, bei begrenzter Belohnung. Eine weit aus dem Geld liegende Option mit kurzer Restlaufzeit verfällt sehr wahrscheinlich wertlos, sodass das Chance-Risiko-Verhältnis besser ist, als es aussieht. Es gibt Techniken, die Wirkung einer seltenen adversen Bewegung zu mindern.
- Ein Übernahmeziel, das am nächsten Morgen 50 Dollar höher eröffnet, muss der Verkäufer nackter Calls trotzdem beliefern. Ein Put kann am nächsten Tag in einen Crash laufen.
- Schreiber werden ausgeblasen, wenn sie keine Reserve gegen eine große adverse Bewegung haben. Je länger gehandelt wird, desto größer das Risiko eines katastrophalen Ereignisses.
- Neun von zehn neuen Future-Händlern sollen in den ersten Monaten ausbrennen. Ein Rücksetzer von 50 Dollar je Unze löscht mehrere Goldkontrakte auf je 7.500 Dollar Margin aus, obwohl der Anstieg von 1.500 auf 1.575 Dollar danach kommen kann.
- Leichte Margins ziehen Adrenalin-Junkies an, die schnell verpuffen. Vor 1929 zwang eine Aktien-Margin von 10 Prozent bei fallenden Kursen zur Liquidation.
- Der mentale Stop auf der Option schneidet den Verlust, bevor er ins Unbegrenzte läuft: Verkauf zu 1,50 Dollar, Rückkauf bei 3 Dollar. Zusätzlich wird ausgestiegen, bevor die nackte Option ins Geld läuft, im Beispiel eines April-80-Calls bei einem Aktienkurs von 70 an einem mentalen Stop von 75.
- Zehn Prozent jedes Schreibgewinns gehen auf ein Versicherungskonto, das einen katastrophalen Verlust decken kann.
- Die australische Aufsicht ASIC hält CFDs für riskanter als Wetten auf Pferde oder in Kasinos. In den USA sind sie verboten, auch wegen der Bucket Shops der Jahrhundertwende.
- Auf einen sehr billigen, weit aus dem Geld liegenden Put lässt sich kein Stop setzen. Liegt man falsch, verpufft die gesamte Prämie. Er verfällt wahrscheinlich wertlos. Der Einsatz zielt auf einen zehnfachen Gewinn oder besser, damit eine große Umkehr mehrere Verluste ausgleicht.
- Ohne ausreichende Mittel lässt sich keine angemessene Positionsgröße praktizieren, und viele verlieren allein deshalb Geld.
- Zieht eine Kundin das Geld nach Verlustmonaten ab und nach Gewinnserien wieder ein, verliert sie fortlaufend, während der Verwalter verdient. Die Abzüge unterbrechen das Verbleiben im System.
- Wenige Marktteilnehmer sprengen ihre Bücher mit kleinen Einsätzen und Trades niedriger Überzeugung. Die schlechteste Kohorte enthält die hohen Risikonehmer ebenso wie die Spitze der absoluten Rendite.
- Risiko, das der Überzeugung folgt, unterbricht Gewinnphasen mit übergroßen Drawdowns, weil die größten Positionen in die Phase der größten Überkonfidenz fallen.
- Joes vergrößerte Positionen nach einer Serie kleiner Gewinner wurden herausgepickt und löschten die früheren Gewinne aus.
- Erreichten seine Orders einen bestimmten Anteil des durchschnittlichen Ein-Minuten-Volumens, stiegen die Chancen dramatisch, dass der Markt gegen ihn lief.

## Beispiele

- Im Monte-Carlo-Beispiel ist bei Hebel 31 die Wachstumsrate minus 1, weil die schlechteste Periodenrendite minus 0,0331 beträgt und jeder Hebel über 1 geteilt durch 0,0331 gleich 30,2 in dieser Periode zum Totalverlust führt.
- Die dreifach gehebelten ETFs BGU und TNA liegen über dem Kelly-Hebel von etwa 1,8 der Russell-Indizes; ihr Nettoinventarwert kann auf null gehen.
- Wer die scheinbare Überbewertung des S&P 500 durch einen Leerverkauf ausnutzen wollte, ist voraussichtlich nicht mehr im Geschäft: ein Short Anfang 1998 bei einem Kurs-Gewinn-Verhältnis von 24 verlor bis Jahresende 28,6 Prozent, ein Short Anfang 1997 verlor 33,4 Prozent und danach weitere 28,6 Prozent, und der Hedge long Russell 2000 verlor 30,8 Prozent.
- Ein Arbitrageur, der Mitte 1983 Royal Dutch bei 10 Prozent Abschlag kaufte und Shell leerverkaufte, sah den Abschlag in sechs Monaten auf nahezu 25 Prozent steigen; war er gehebelt oder musste er die Verluste erklären, hat er sie vielleicht nicht überlebt und die Position zwangsweise geschlossen.
- Hebel auf die etwa 7 Prozent pro Jahr aus der 30-prozentigen Fehlbewertung hätte die Durchschnittsrendite erhöht und zugleich das Risiko einer Liquidation bei weiterer Ausweitung mitgebracht.
- Am 19. Oktober 1987 verlor der S&P 500 etwa 20,47 Prozent an einem Tag. Wer nur 20 Prozent Tages-Drawdown auf das Eigenkapital hinnimmt, hat einen Höchsthebel von etwa 1. Half-Kelly von 1,26 hätte Black Monday nicht überstanden.
- Im August 2007 fiel Goldman Sachs Global Alpha um 22,5 Prozent. Renaissance Technologies verlor in der ersten Augusthälfte 8,7 Prozent und holte das meiste später auf. Mehrere Milliarden Dollar verschwanden in einer Woche. Kaum ein betroffener Fonds hielt Mortgage-backed Securities. Der Verkauf liquider Aktien eines angeschlagenen Fonds drückte die Kurse, andere Statistical-Arbitrage-Fonds ohne solche Papiere verloren mit und verkauften ebenfalls, sodass der Ausverkauf vom Hypothekenmarkt auf den Aktienmarkt übersprang.
- LTCM wurde ausgelöscht, weil es hoch gehebelt weit mehr riskierte, als es verlieren konnte, und weil alle Wetten fielen, als eine fiel.
- WaMu setzte auf einen steigenden Immobilienmarkt, gab das Subprime-Geschäft Ende 2007 auf, entließ Tausende, wies im vierten Quartal fast 2 Milliarden Dollar Verlust aus, und die Aktie verlor über das Jahr rund 70 Prozent.
- Internet Capital Group fiel von einer Bewertung von 46 Milliarden Dollar auf 25 Cent je Aktie.
- Federated meldete Insolvenz an, und die Anleihen stürzten.
- Nach 700 unabhängigen Wetten mit je 14 Prozent Vorteil enden bei vollem Kelly 12,4 Prozent der 2000 Szenarien nicht über dem Startkapital von 1000 Dollar, im Minimum bei 4 Dollar. Bei 1/8-Kelly sind es 1,1 Prozent, und das Minimum liegt bei 587 Dollar.
- In Bicksler-Thorp Fall II gehen die aggressiven Strategien im schlechtesten Pfad schnell bankrott. Das Minimum bei 1,57-Kelly beträgt −102513723,8 Dollar aus 1000 Dollar, wenn Leerverkäufe bis zum Horizont zulässig bleiben. Ab dem Anteil 0,78 sind die Minima negativ.
- In Fall I bleiben alle Anteile unter vollem Kelly, und das Minimum bleibt über null: 728,45 Dollar bei 0,14-Kelly, 425,57 bei 0,28, 197,43 bei 0,42, 70,97 bei 0,56, 18,91 bei 0,70 und 3,46 bei 0,84-Kelly.
- Bei 700 Wetten mit je 14 Prozent Vorteil können aus 1000 Dollar 18 Dollar werden. Halbes Kelly kann auf 145 Dollar fallen (Ziemba und Hausch 1996).
- Im Wurzel-Beispiel ist der optimale Anteil 1,5792, und die Wachstumsrate geht gegen minus 0,00756. Das Kapital verschwindet fast sicher.
- Im Beispiel mit 5 Prozent risikolos und minus 60 oder plus 100 Prozent mit gleichen Chancen fällt die Wachstumsrate bei vollem Einsatz im riskanten Asset auf minus 10,55 Prozent, obwohl die erwartete Rendite 20 Prozent beträgt. Median und Modus gehen gegen null, die Wahrscheinlichkeit, unter 1 Dollar zu liegen, geht gegen 1, und der Erwartungswert geht gegen unendlich.
- Ein Bekannter verlor an einem Tag über 200 Millionen Dollar.
- Ein Plan, von 6.000 Dollar Handelskapital zu leben, ist nach Elder selbstmörderisch, weil die nötigen großen Positionen von der kleinsten Bewegung ausgelöscht werden.
- Jemand verdiente fast jeden Tag und hatte fast zwei Jahre keine Verlustwoche, bis ein einzelner Tag den Gewinn dieser zwei Jahre vollständig zurücknahm.
- Durchzuspielen sind ein Preisstoß von ein oder zwei Tagen gegen die Position, ein einmaliger Move wie ein Dow-Fall von 500 Punkten, der in zehn Jahren zweimal vorkam, ein Rohölschock wie im Golfkrieg, stabilisierte Währungen, eine gemeinsame europäische Währung, ausgefallene Kommunikation und gestohlene Rechner.
- Im 60-Prozent-Spiel mit 100 Dollar löscht der Einsatz des gesamten Stake das Konto, sobald die erste Murmel schwarz ist, Wahrscheinlichkeit 40 Prozent. Danach lässt sich der Erwartungswert von 20 Cent je Dollar nicht mehr realisieren.
- Drei Verluste in Folge bei einem Einsatz von jeweils 50 Prozent des Restes sind in einem System, das nur 60 Prozent gewinnt, etwa eine Chance von eins zu fünf. Aus 100 Dollar werden 12,50 Dollar, und zum Breakeven fehlt ein Anstieg von 700 Prozent.
- Wer konstant 1,0 Prozent gegen den Erwartungswert setzt, verliert 37 Prozent des Startkapitals, obwohl er in 64 Prozent der Fälle richtig liegt. Ein Verlust von 10.000 Dollar ist auf einem Konto von 20.000 Dollar bereits 50 Prozent.
- Zehn Martingale-Verluste ab 1 Dollar kosten 2.047 Dollar, der nächste Einsatz ist 2.048 Dollar, um den ursprünglichen Dollar zurückzuholen. Man riskiert über 4.000 Dollar für 1 Dollar Gewinn, und das Tischlimit stoppt die Reihe, an einem 1-Dollar-Tisch wahrscheinlich bei 100 Dollar.
- Beim 55/21-Breakout mit einem Kontrakt je 20.000 Dollar bricht das System zusammen. Bei 30.000 Dollar liegt der Drawdown bei 80 Prozent. Das beste Verhältnis von Gewinn zu Risiko bei etwa 25 Prozent Risiko je Position verlangt einen Drawdown von 84 Prozent.
- Die meisten Floor Trader gehen innerhalb eines oder zweier Jahre bankrott oder verlieren ihr Kapital, weil sie ihren Vorteil nicht verstehen oder ihn nicht kapitalisieren.
- Im Murmelspiel mit 10.000 Dollar, 100 Zügen, 40 Prozent Verlustmurmeln und einer Murmel, die 5 zu 1 verliert, gehen viele pleite. Gewöhnlich verliert die Hälfte Geld.
- Die Ursache dieser Pleiten ist schlechtes Money Management, nicht die Person, die die Verlustserie gezogen hat.
- Roberts Annahme, man brauche wenig Geld und handle nur einen Kontrakt, lässt viele handeln und erweckt den Anschein geringen Risikos.
- Ein Positionsgrößenalgorithmus fehlt bei Roberts, sodass eine Position genommen werden kann, die die meisten Algorithmen ablehnen würden.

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
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-006-p096-p115|S. 96–115]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-007-p115-p134|S. 115–134]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 87–106 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-007-p087-p106|S. 87–106]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 215–234 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-015-p215-p234|S. 215–234]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-002-p020-p039|S. 20–39]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-003-p039-p058|S. 39–58]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-004-p058-p077|S. 58–77]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-005-p077-p096|S. 77–96]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-007-p115-p134|S. 115–134]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-008-p134-p153|S. 134–153]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-014-p248-p267|S. 248–267]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-022-p400-p419|S. 400–419]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-027-p495-p514|S. 495–514]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-029-p533-p552|S. 533–552]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-031-p571-p590|S. 571–590]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 856–875 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-046-p856-p875|S. 856–875]]
- The New Trading For a Living.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-002-p020-p039|S. 20–39]]
- The New Trading For a Living.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-015-p267-p286|S. 267–286]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-002-p020-p039|S. 20–39]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 362–381 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-020-p362-p381|S. 362–381]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 335–354 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-020-p335-p354|S. 335–354]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 354–373 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-021-p354-p373|S. 354–373]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-012-p144-p163|S. 144–163]]

## Verwandte Themen
