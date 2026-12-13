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
aktualisiert: 2026-12-13
---

# Position Sizing


## Kurzdefinition

- Die Bet Size mi,t einer Strategie i zum Zeitpunkt t liegt in [−1, 1]; −1 ist eine volle Short-Position und 1 eine volle Long-Position.
- Die Zielposition zu Prognose fi ist der ganzzahlige Wert von m[ω, fi − pt] mal Q, wobei Q die maximale absolute Positionsgröße und pt der Marktpreis ist.
- Die maximale Positionsgröße ist das für das verfügbare Kontokapital erlaubte maximale Kapitalrisiko, geteilt durch das Kapitalrisiko je Einheit.
- Die Positionsgröße ist die Zahl der gehandelten Einheiten, also Kontrakte, Aktien oder Lots.
- Die Positionsgröße ist die Zahl der Handelseinheiten, also Kontrakte, Aktien oder Lots, für den Trade.

## Kernaussagen

- Ein ML-Algorithmus kann eine hohe Accuracy erreichen, und doch verliert die Strategie zwangsläufig Geld, wenn die Einsätze nicht richtig bemessen werden.
- Bet Sizing hat eine enge Parallele zu Texas Hold’em, und einige der besten Portfoliomanager, mit denen der Autor gearbeitet hat, sind eher starke Pokerspieler als Schachspieler.
- Positionen sollen so bemessen werden, dass Kasse bleibt für den Fall, dass das Handelssignal erst stärker wird, bevor es schwächer wird.
- Je stärker das Signal, desto kleiner die Wahrscheinlichkeit, dass es noch stärker wird, und desto größer die Bet Size.
- Sagt eine ML-Strategie einen Kauf mit hoher Wahrscheinlichkeit voraus, wird eine große Long-Position eingegangen, als Funktion der Konfidenz der Strategie.
- Im sample-gewichteten Cross-Entropy-Loss steht die vorhergesagte Wahrscheinlichkeit für die Positionsgröße.
- Die Kelly-Formel bestimmt die optimale Kapitalallokation und den optimalen Hebel und wägt Renditen gegen Risiken ab.
- Unterhebeln ist immer besser als Überhebeln, besonders wenn fremdes Geld verwaltet wird.
- Der optimale Hebel wird für Fälle gesucht, in denen die Renditen nicht mehr als gaußverteilt gelten können.
- Schwarze Schwäne, Constant Proportion Portfolio Insurance und Stop-Losses mildern die praktische Anwendung dieser Allokation.
- Risikoindikatoren werden daraufhin geprüft, ob sie ein nützlicher Teil eines umfassenden Risikomanagements sind.
- Kapitel 6 lehrt zwei vollständig objektive Einstiegsstrategien und wie die maximale Positionsgröße für jeden Trade schnell bestimmt wird.
- Die richtige Positionsgröße für jedes Trade-Setup auf jedem Zeitrahmen ist einer der wichtigsten Schlüssel zum langfristigen Erfolg im Geschäft des Tradings; das wissen alle erfolgreichen Trader.
- Die Strategien in Kapitel 6 sollen jedes Raten beseitigen, zu welchem Preis ein Markt betreten wird und welcher Stop-Loss-Preis gelten soll.
- Die maximale Positionsgröße für jeden Trade ist ein Schlüsselfaktor des Handelserfolgs.
- Für jeden Trade, jede Bedingung und jeden Markt werden der maximale Kapitaleinsatz und die maximale Positionsgröße objektiv festgelegt.
- Das Risiko des Setups wird nicht gesteuert. Gesteuert wird, ob das Risiko akzeptiert wird, und die Positionsgröße.
- Ist der Einsatz zu groß, wird nicht gehandelt oder die Position in einem gering oder nicht gehebelten Markt kleiner gefasst, etwa in einem ETF oder Fonds statt im Future.
- Auf einen einzelnen Trade oder eine Gruppe offener Trades wird nie mehr als ein kleiner Kapitalanteil riskiert. Jeder Trade kann ein Verlierer sein.
- Große Positionen mit der Aussicht auf große Gewinne sind ein Wunschbild und können Verluste erzeugen, die sich schwer erholen lassen.
- Das Kapitalrisiko je Einheit ist für sich nicht relevant. Relevant ist nur das gesamte Kapitalrisiko der Positionsgröße im Verhältnis zum Konto.
- Kein Trade, wenn dieses gesamte Risiko größer als 3 Prozent ist. Klein oder groß ändert daran nichts, solange die Regel befolgt wird.
- Die Schönheit der objektiven maximalen Positionsgröße ist genau diese Unabhängigkeit vom Risiko je Einheit.
- Eine kleinere Zeitebene senkt das Risiko je Kontrakt oft und erlaubt damit bei demselben Konto die Position, ohne die 3-Prozent-Grenze zu verletzen. Nicht immer, aber oft.
- In der linearen Mean-Reversion ist die Stückzahl negativ proportional zur normalisierten Abweichung vom gleitenden Durchschnitt. Der Lookback ist die Halbwertszeit.
- Bei einem Währungspaar USD.X ist der Marktwert einer Einheit gleich dem Kurs. Die Strategie setzt deshalb den Portfoliomarktwert von USD.CAD auf den negativen Z-Score. Ohne Obergrenze kann unbegrenzt Kapital nötig sein.
- Beim Portfolio ist die Zahl der Einheitsportfolios proportional zum negativen Z-Score seines Preises. Die Stückzahlen je Bestandteil bestimmt der Johansen-Eigenvektor.
- Linear heißt hier nur, dass die Zahl der gehaltenen Einheiten proportional zum Z-Score ist, nicht dass der Marktwert der Anlage proportional zum Z-Score ist.
- In der einfachsten Form ist das maximale benötigte Kapital vorher unbekannt, und infinitesimale Stückzahlen lassen sich bei infinitesimalen Preisbewegungen nicht handeln.
- numUnits ist das Vielfache des Einheitsportfolios und negativ, wenn dieses geshortet wird. Die Dollarposition je ETF ist dieses Vielfache mal Eigenvektor-Stückzahl mal Preis.
- Die lineare Strategie kennt keine Obergrenze der Kapitalbindung, weil die Abweichung vom Mittel unbegrenzt sein kann, und sie verlangt fortlaufend infinitesimale Stückzahlen. Bollinger hält jederzeit null oder genau eine Einheit und macht die Kapitalzuteilung dadurch einfach.
- Beim Scaling-in über die Bänder 1, 2, …, N wächst die Stückzahl mit der Abweichung. N wird auf Trainingsdaten optimiert.
- Bei der Ratio GLD-USO haben Long- und Short-Seite dasselbe Dollarkapital. Die Position ist das Vielfache mal minus 1 und plus 1, nicht mal den Preisen. Beim Preisspread ist die Dollarposition je ETF Stückzahl mal Hedge-Gewicht mal Preis.
- Im Vergleich von Schoenberg und Corwin reicht die Kaufkraft für zwei Kontrakte. All-in setzt beide auf einmal, average-in einen bei L1 und den zweiten bei L2.
- Die Kelly-Allokation nach dem Eigenkapital des Gesamtportfolios lässt gute Strategien schlechte kurzfristig subventionieren; Kelly auf jede Strategie einzeln senkt den Hebel der zuletzt schlechten schnell.
- Mathematisch ist die erste Lösung optimal, sofern erwartete Renditen und Volatilitäten unverändert bleiben.
- Die Erfahrung des Autors bevorzugt die zweite Lösung, damit eine underperformende Strategie schnell eingeht, besonders nach einem schweren Drawdown.
- Die Positionsgröße wird von vielen Marktteilnehmern übersehen und ist wohl wichtiger als die Frage, was gekauft oder verkauft wird.
- Position Sizing passt jede Position an die Volatilität an, damit Verluste vorhersagbarer werden und bei gleicher Volatilitätsgewichtung statistisch dieselbe Eintrittswahrscheinlichkeit haben.
- Das erlaubt Positionen in einer breiten Spanne von Märkten und ein Maß, an dem das Risiko überwacht wird.
- Das Konzept stammt von den Turtle Traders und hat viele Manager und CTAs beeinflusst. Die Positionsgrößenmethode der meisten CTAs kommt von dort und wird in diesem Buch genutzt.
- Relative Value braucht größeren Hebel und größere Positionsgrößen als direkte Directional-Trades, ist aber über die Zeit wünschenswerter, um Faktoren einzufangen.
- Wenn der kurzfristige Trend gegen den langfristigen läuft und Value wie Trend attraktiv sind, soll die Positionsgröße steigen.
- Zeigen Trend und Value beide long oder beide short, ist das ein sehr attraktiver Punkt, die Positionsgröße zu erhöhen, um die Bewegung zu fangen.
- Liegt man falsch, steht der kurzfristige Trend wieder im selben Vorzeichen wie der langfristige, das Modell justiert sich und senkt die Positionsgröße.
- Der Erfolg hängt davon ab, die Bewegung genau bei ihrem Beginn zu erwischen.
- Selbst wenn das Modell einen bestimmten Betrag handelt, wird die Größe über Risikofaktoren optimiert, etwa wenn eine Schwellenländerwährung sehr weit handelt.
- Risk Parity rebalanciert die Portfoliogrößen anhand einer festen Risikoallokation, statt die Gewichte statisch zu lassen.
- Wegen des Risikos, dass sich der Abschlag eines Closed-End-Fonds nach Aufbau der Arbitrage weitet, nehmen Arbitrageure nur begrenzte Positionen gegen die Noise Trader ein, und die Fehlbewertung kann fortbestehen.
- Der theoretische Vorteil von 2,00 aus vier Calls gegen einen Basiswert wird bei 40 mal 10 zu 20,00 und bei 400 mal 100 zu 200,00. Dieselbe Vergrößerung macht aus dem Gewinn einen Verlust von 200,00, wenn die Volatilität 45 statt 35 Prozent wird und die zu 4,00 verkauften Calls dann 4,50 wert sind.
- Die Größe richtet sich nach dem Fehlerspielraum, den der Händler überlebt. Hält er nur bis 40 Prozent Volatilität aus, 5 Prozentpunkte über der Schätzung von 35 Prozent, macht er den Spread vielleicht nur 40 mal 10. Kann er die Breakeven-Volatilität auf 45 Prozent heben, kann er 400 mal 100 vertreten.
- Eine theoretisch profitable Strategie beliebig oft zu wiederholen ist auch dann nicht vernünftig, wenn der Markt die Größe aufnehmen kann. Potenzieller Gewinn und Risiko werden zusammen betrachtet.
- Die gehandelte Größe eines erfahrenen Optionshändlers hängt von seinen Mitteln ab und davon, auf wie viele Arten er das Risiko über andere Optionen, Futures und Kassakontrakte verteilen kann.
- Butterflies werden oft viel größer gehandelt als Straddles, weil 300 Butterflies im Verhältnis 300 mal 600 mal 300 weniger riskant sein können als der Verkauf von 100 Straddles. Stückzahl und Risiko gehen im Optionshandel nicht immer zusammen.
- Das Verhältnis eines Butterfly ist immer 1 mal 2 mal 1 und ändert sich nie. Das Verhältnis eines Condor ist immer 1 mal 1 mal 1 mal 1.
- Ratio-Spreads werden als einzelner Trade meist in einfachen Verhältnissen eingereicht, am häufigsten 2 zu 1, daneben 3 zu 1, 4 zu 1 oder 3 zu 2.
- Kalenderspreads sind meist eins zu eins. Sie können im Verhältnis gestellt werden, um eine bullische, bärische oder neutrale Haltung abzubilden.
- Für zehn Call-Kalender mit Deltas nahe 50 werden fünf Futures je Seite gehandelt: fünf der kürzeren Futures gekauft und fünf der längeren verkauft.
- Die Delta-Grenze, ab der eine Anpassung erfolgt, hängt von der typischen Positionsgröße, der Kapitalisierung und der Erfahrung ab. Ein neuer unabhängiger Händler kann schon 200 Deltas long oder short als unangenehm empfinden. Eine große Handelsfirma kann mehrere tausend Deltas noch als näherungsweise delta-neutral behandeln. Eine im Text genannte selbst gesetzte Grenze sind 500 Deltas.
- Fünf verkaufte Straddles können ein maximales Delta von plus oder minus 500 annehmen. Wer gar nicht anpasst, akzeptiert dieses Richtungsrisiko und spart die späteren Transaktionskosten.
- Bei Gamma minus 200 wird eine vorher delta-neutrale Position nach einem Fall des Basiswerts von 50,00 auf 48,00 ungefähr 400 Deltas long. An dieser Schätzung wird die eigene Anpassungsgrenze geprüft.
- Die Richtungswirkung einer Optionsposition hängt an zwei Größen: dem Delta des gewählten Spreads und der Stückzahl, in der er ausgeführt wird.
- Fünfhundert Deltas long entstehen durch zehnmal einen Spread mit Delta 50 oder durch zwanzigmal einen Spread mit Delta 25.
- Wer sehr sicher ist, nimmt eine große Richtungsposition, wer weniger sicher ist, nur eine begrenzte. Bevor die Stückzahl feststeht, bestimmt der Zeithorizont die Fälligkeit: ist im Mai ein Anstieg innerhalb von zwei Monaten unwahrscheinlich, passen Juni- oder Juli-Optionen schlecht; bei langfristiger Erwartung können September oder Dezember nötig sein, wobei die Liquidität mit der Laufzeit zum Problem werden kann.
- Die Stückzahl soll von der Riskanz der Position abhängen, und die Riskanz davon, wie viel schiefgehen darf, bevor die Strategie gegen den Händler dreht.
- Auch der Spread mit dem besten Chance-Risiko-Profil wird klein gehandelt, wenn die Fehlermarge klein ist. Ist die Fehlermarge sehr groß, darf er deutlich größer gehandelt werden. Größe ist relativ: für ein gut kapitalisiertes, erfahrenes Konto kann selbst 100 mal 50 ein kleiner Trade sein.
- Spread 2 wird zum Vergleich von 10 mal 20 auf 35 mal 70 vergrößert, der Edge von 1,80 auf 6,30. Spread 3 wird auf 100 mal 200 mal 100 vergrößert, der Edge von 0,60 auf 6,00. Spread 1 bleibt bei minus 15 Mai-48-Calls und minus 20 Mai-48-Puts mit Edge 6,65.
- Conversions und Reversals werden wegen ihres geringen Risikos oft in sehr großer Stückzahl gemacht. Wer beim Pin-Risiko falsch liegt, steht am Tag nach dem Verfall nicht mit einem oder zwei, sondern mit vielen ungedeckten Basiskontrakten long oder short.
- Nähert sich der Verfall und liegt der Basiswert nahe 100, ist bei einer großen Zahl von Juni-100-Conversions oder Reversals der vernünftige Weg, das Pin-Risiko durch eine kleinere Position zu senken. Wer nicht verkleinert, gerät unter wachsenden Druck, viele riskante Kontrakte noch vor dem Verfall zu schließen.
- Zwei Deltas long oder short beunruhigen unter normalen Umständen wenige Händler. 300 der Beispiel-Conversions haben ein Deltarisiko von 300 × +2 = +600, entsprechend sechs zusätzlichen Long-Futures. Das Risiko sind die Zinsen auf Gutschrift oder Belastung aus der Bewegung des Futures.
- Eine der schwierigsten Fragen ist, wie viel Risiko man eingeht; dazu gehört, wie groß eine Position sein darf und was das für die Streuung bedeutet.
- Value-Investoren sollen die Bestände in den besten Ideen konzentrieren.
- Greenberg findet selten eine Aktie, die seinen Kriterien genügt; findet er eine, baut er eine große Position, nie weniger als 5 Prozent des Vermögens und oft bis zu 25 Prozent.
- Sorgfältige Recherche ergibt selten einen klaren Fall, eine große Position zu kaufen.
- Nach dem Fall von LabCorp von 34 auf bis zu 18 Dollar verdreifachte Chieftain die Position zu Preisen, die sich als Schnäppchen erwiesen.

## Funktionsweise

- Ein strategieunabhängiger Weg bildet ct als Zahl der gleichzeitigen Long-Wetten minus Zahl der gleichzeitigen Short-Wetten.
- Diese Bet-Concurrency wird je Seite analog zur Label-Concurrency aus Kapitel 4 über überlappende Zeitspannen bestimmt.
- Auf die Reihe {ct} wird eine Mischung zweier Normalverteilungen angepasst, etwa nach dem Verfahren von López de Prado und Foreman 2014.
- Die Bet Size ist (F[ct] − F[0]) / (1 − F[0]), wenn ct mindestens 0 ist, und (F[ct] − F[0]) / F[0], wenn ct negativ ist; F ist die Verteilungsfunktion der angepassten Mischung.
- Ein zweiter Weg folgt einem Budget: Die Bet Size ist die Zahl gleichzeitiger Long-Wetten geteilt durch ihr Maximum minus die Zahl gleichzeitiger Short-Wetten geteilt durch ihr Maximum.
- Das Ziel dieses Budgets ist, dass die Maximalposition nicht erreicht wird, bevor das letzte gleichzeitige Signal ausgelöst wurde.
- Ein dritter Weg ist Meta-Labeling: Ein Klassifikator wie SVC oder Random Forest bestimmt die Wahrscheinlichkeit einer Fehlklassifikation, und daraus wird die Bet Size abgeleitet.
- Der Algorithmus, der die Bet Size entscheidet, ist vom Primärmodell unabhängig und kann Merkmale aufnehmen, die Fehlalarme vorhersagen.
- Die vorhergesagte Wahrscheinlichkeit lässt sich bei diesem Weg unmittelbar in eine Bet Size übersetzen.
- Für zwei Ausgänge x in {−1, 1} wird die Nullhypothese p[x = 1] = 1/2 geprüft; die Prüfgröße z = (p[x = 1] − 1/2) / √(p[x = 1](1 − p[x = 1])) ist standardnormal, und die Bet Size ist m = 2Z[z] − 1 in [−1, 1].
- Dieselbe Prüfgröße lässt sich als (2p[x = 1] − 1) / (2 √(p[x = 1](1 − p[x = 1]))) schreiben.
- Bei mehr als zwei Ausgängen wird One-versus-Rest verwendet; die Labels sind die zugehörigen Bet Sizes, und für jedes Label wird eine Wahrscheinlichkeit geschätzt, die sich zu 1 summieren.
- Mit p̃ als größter dieser Wahrscheinlichkeiten wird die Nullhypothese p̃ = 1/‖X‖ geprüft; z = (p̃ − 1/‖X‖) / √(p̃(1 − p̃)) liegt in [0, +∞), und die Bet Size ist m = x (2Z[z] − 1) in [−1, 1].
- Z[z] regelt dabei die Größe der Prognose x, und die Seite steckt in x.
- Die Unsicherheit ist absolut, wenn alle Ausgänge gleich wahrscheinlich sind.
- Snippet 10.1 übersetzt Wahrscheinlichkeiten in ein Signal, mittelt gleichzeitig offene Wetten und diskretisiert den Wert; stammt die Prognose aus einem Meta-Labeling, wird zusätzlich mit der Seite multipliziert.
- Eine alte Wette durch eine neu eintreffende zu ersetzen, führt leicht zu übermäßigem Turnover.
- Sinnvoller ist, zu jedem Zeitpunkt die Größen aller noch aktiven Wetten zu mitteln.
- Aktiv ist eine Wette, wenn sie vor oder bei dem Zeitpunkt eröffnet wurde und der Zeitpunkt vor ihrem Ende liegt oder das Ende noch unbekannt ist; gibt es keine aktive Wette, ist das Signal 0.
- Auch nach der Mittelung würden kleine Prognoseänderungen unnötige Mini-Trades auslösen, deshalb wird die Bet Size diskretisiert als m* = round(m/d) · d mit d in (0, 1].
- Nach der Diskretisierung werden Werte über 1 auf 1 gedeckelt und Werte unter −1 auf −1 gesetzt.
- Die Triple-Barrier-Prognose zum Bar i impliziert einen prognostizierten Preis, der zu den Barrieren passt, und bis zum Ausgang können weitere Prognosen für denselben Endpreis entstehen.
- Die Sigmoid-Bet-Size ist m[ω, x] = x / √(ω + x²), wobei x = fi − pt die Abweichung zwischen Prognose und Marktpreis ist und ω die Breite der Sigmoidfunktion steuert.
- Für eine reelle Preisabweichung x gilt −1 < m[ω, x] < 1, und die ganzzahlige Zielposition ist durch −Q < Zielposition < Q begrenzt.
- Die Zielposition lässt sich dynamisch anpassen, während sich pt ändert; geht pt gegen fi, geht die Zielposition gegen 0, weil der Algorithmus die Gewinne realisieren will.
- Daraus folgt ein Break-even-Limitpreis für die Ordergröße Zielposition minus aktueller Position, damit keine Verluste realisiert werden.
- Dieser Limitpreis ist der Durchschnitt der inversen Preise über die ganzzahligen Positionsstufen zwischen aktueller Position und Zielposition.
- Die Inverse von m bezüglich des Preises ist L[fi, ω, m] = fi − m · √(ω / (1 − m²)).
- Der Text sagt, der Fall m² = 1 müsse nicht behandelt werden, weil der Betrag der Zielposition kleiner als 1 sei.
- Weil diese Funktion monoton ist, kann der Algorithmus keine Verluste realisieren, während pt gegen fi läuft.
- Zu einem vorgegebenen Paar aus Preisabweichung x und gewünschter Bet Size m* kalibriert man ω als x² mal (m* hoch −2 minus 1).
- Als Alternative zur Sigmoidfunktion kann die Potenzfunktion Vorzeichen von x mal Betrag von x hoch ω dienen, mit ω mindestens 0 und x in [−1, 1], sodass das Ergebnis in [−1, 1] liegt.
- Diese Alternative erreicht an den Rändern −1 und 1 die Bet Sizes −1 und 1, die Krümmung lässt sich direkt über ω steuern, und für ω > 1 wechselt sie von konkav zu konvex und ist um den Wendepunkt nahezu flach.
- Die Herleitung der Gleichungen für die Potenzfunktion bleibt eine Übung.
- Um Overtrading zu vermeiden, wird die Bet Size als round(m/d) · d diskretisiert, wobei d in (0, 1] den Grad der Diskretisierung bestimmt.
- Nach der Rundung werden Werte über 1 auf 1 und Werte unter −1 auf −1 gesetzt.
- Die lineare Strategie hält eine Stückzahl, die negativ proportional zum Z-Score ist, also zu Preis minus gleitendem Durchschnitt, geteilt durch die gleitende Standardabweichung.
- Bei USD.X ist der Marktwert einer Einheit der Kurs selbst, deshalb ist der Portfoliomarktwert gleich dem negativen Z-Score.
- Beim Portfolio werden Vielfache des Einheitsportfolios proportional zum negativen Z-Score seines Preises gehalten; die Stücke des Einheitsportfolios setzt der Johansen-Eigenvektor.
- Die Zahl der Einheiten des Einheitsportfolios ist der negative Z-Score seines Preises; linear bezieht sich auf diese Stückzahl, nicht auf eine Proportionalität des Anlage-Marktwerts.
- Die Dollarposition jedes ETF ist das Produkt aus diesem Vielfachen, den Eigenvektor-Stücken und dem Kurs.
- Die ausgewiesene Rendite teilt die P&L durch den Bruttomarktwert, die Summe der absoluten Positionsmarktwerte.
- Die lineare Strategie setzt die Stückzahl proportional zur Abweichung vom Mittel und hat deshalb keine bekannte Obergrenze der Kapitalbindung.
- Die Bollinger-Strategie hält zu jedem Zeitpunkt null oder eine Einheit und macht die Kapitalzuteilung dadurch einfach.
- Scaling-in erhöht das investierte Kapital, je weiter der Preis vom Mittel abweicht, weil der mögliche Gewinn aus der Rückkehr mitwächst.
- Beim Verhältnis erhalten Long- und Short-Seite dasselbe Dollarkapital.
- Beim Log-Preis-Portfolio werden die Kapitalgewichte konstant gehalten, und die Differenz zur Marktwertänderung sitzt in der Kasse.
- Bei der Fractional-Position-Regel ist die Positionsgröße proportional zum Nettoanteil der einfachen Regeln, die long oder short sind: Zahl long minus Zahl short, geteilt durch die Gesamtzahl der Regeln.
- Im On-Balance-Volume-Beispiel von Hsu und Kuan mit 2.040 Regeln, davon 1.158 short und 882 long, wird eine Short-Position von 0,135 Einheiten gehalten, weil (882 minus 1.158) geteilt durch 2.040 gleich −0,135 ist.
- Beim Voting wird unabhängig davon, wie groß die Mehrheit ist, nur eine Position von einer Einheit in Richtung dieser Mehrheit genommen.
- Ein Diffusionsindikator auf Basis der Fractional Position hält eine anteilige Long- oder Short-Position und passt sie an, wenn sich der Nettoanteil von long zu short ändert.
- Eine gewichtete lineare Kombination weist jeder einfachen Regel einen Koeffizienten ai zu, der von ihrer Vorhersagekraft abhängt.
- Der Satz der Gewichte, der nach einem Gütemaß wie minimalem Prognosefehler oder maximaler finanzieller Leistung am besten ist, wird durch Optimierung gesucht.
- Die einfachste lineare Kombination gibt jedem Bestandteil dasselbe Gewicht; zwei binäre Umkehrregeln ergeben dann −2, wenn beide short sind, 0, wenn eine short und eine long ist, und +2, wenn beide long sind.
- Viele Verfahren der Positionsgröße sind kompliziert, das einfachste ist das beste. Die maximale Positionsgröße ist eine Funktion des maximalen anfänglichen Kapitalrisikos je Handelseinheit.
- Zuerst werden 3 Prozent des verfügbaren Kontosaldos berechnet. Dann das Kapitalrisiko je Einheit aus objektivem Einstiegspreis und anfänglichem Schutzstop. Die Einheit kann ein Future-Kontrakt oder eine Aktie sein. Danach wird geteilt.
- Die Formel lautet: verfügbares Kapital mal 3 Prozent, geteilt durch das Kapitalrisiko je Einheit, gleich maximale Positionsgröße.
- Wer diese Rechnung nicht versteht, soll sofort aufhören zu handeln. Erfolgreiches Trading verlangt, einfache Begriffe und Mathematik zu verstehen.
- Der Autor benutzt seit Jahren ein einfaches Spreadsheet mit Einstiegspreis, Stoppreis, Wert je Tick und Kontosaldo. Eine MS-Excel-Fassung liegt unter www.highprobabilitytradingstrategies.com. In den meisten Fällen braucht man weder Spreadsheet noch Rechner.
- Eine verbreitete Risk-Parity-Konstruktion setzt die Positionsgröße jedes Assets mit dem Kehrwert seiner Volatilität an und normalisiert so die Risikoexposition über die Assetklassen.
- Ein Aktien-Anleihe-Portfolio bräuchte mindestens 70 Prozent des Kapitals in Anleihen, damit Anleihen und Aktien dieselbe Risikoexposition beitragen, weil mehr Kapital in die weniger volatilen Assets geht.
- Die einfachere Variante gibt jeder Assetklasse dasselbe Gewicht: MSCI US, lange Treasuries, REITs, Credit Bonds und Gold. Gold stellt wegen der höchsten Volatilität nur 20 Prozent des Portfolios, Anleihen 40 Prozent, weil sie zweimal enthalten sind.
- Credit Bonds erhöhen die Festzinsquote und liefern eine Kreditrisikoprämie bei geringerem Durationsrisiko als lange Treasuries. REITs verbinden reale Assets mit etwas Aktienrisiko. Gold ist ein reales Asset, verschieden von Immobilien.
- Absolutes Momentum wird auf dieses Portfolio gelegt und senkt sowie egalisiert die Risikoexposition, sodass Risk Parity bei höchstens 40 Prozent Festzins erreicht wird, ohne die Positionsgrößen aus einer Volatilitätsschätzung abzuleiten.

## Voraussetzungen


## Anwendung im Trading

- Ein Backtest ist unter anderem eine Plausibilitätsprüfung der Einsatzgröße.
- Die Berechnung der maximalen Positionsgröße steht in Kapitel 6; der Index verweist die Berechnung auf Seite 160 und ein Beispiel der Long-Position in Google auf die Seiten 161–162.
- Ein Plan mit mehreren Einheiten soll den Nettogewinn über die Zeit erhöhen.
- Ein Position-Sizing-Sheet listet die gehandelten Produkte, die Basispunkte im Risiko und die Zahl der Futures-Kontrakte je Risikobetrag.
- Wer am ES1, dem S&P E-Mini, zwei Units Risiko long gehen will, kauft die auf dem Sheet genannte Zahl E-Mini-Kontrakte. In schnellen Märkten vermeidet das Fehler, auch wenn ein Risikomanagementsystem dieselben Daten liefert.
- Thematische Trades sollen gegenüber kürzerfristigen Trades kleiner dimensioniert werden, weil sie oft große Bewegungen einpreisen.
- Auch bei einem thematischen Trade braucht es eine Vorstellung vom Downside und vom maximalen Schmerz, bevor die Position geschnitten wird. Solche Trades geraten leicht in Bias-Fallen.
- Je mehr vordefinierte Regeln die Positionsgröße auf Portfolioebene anpassen, desto erfolgreicher der Trade. Bei umgekehrt korrelierten Ausgleichspositionen können die Größen größer sein, und die gemeinsame N soll zusätzlich laufen.

## Regeln und Kriterien

- In der Modellrechnung reicht die Kaufkraft für genau zwei Kontrakte, egal ob sie bei L1, bei L2 oder erst bei F eingesetzt werden.
- All-in setzt beide Kontrakte auf einem einzigen Niveau, average-in einen Kontrakt bei L1 und den zweiten nur, wenn L2 erreicht wird.
- Buy-on-Gap kauft höchstens 10 Aktien, im Code topN gleich 10; ist die gefilterte Liste kürzer, wird sie ganz gekauft, und die Rendite des Backtests wird durch topN geteilt.
- Im SPY-Beispiel erhält jede kointegrierende Aktie gleiches Kapital; der Johansen-Eigenvektor auf Logpreisen setzt die Dollar-Allokation zwischen diesem Portfolio und SPY, nicht die Stückzahl.
- Die lineare Mean-Reversion-Strategie setzt die Zahl der Einheiten auf den negativen Abstand des Log-Marktwerts von seinem gleitenden Mittel, geteilt durch die gleitende Standardabweichung, bei Look-back 5.
- Im querschnittlichen Modell ist wi gleich minus (ri minus der Durchschnittsrendite) geteilt durch die Summe der absoluten Abweichungen, sodass jeden Tag dasselbe Bruttokapital von 1 Dollar investiert wird.
- Die maximale Positionsgröße soll eine Kapitalbindung von nicht mehr als 3 Prozent des Kontos darstellen; die Berechnung steht in Kapitel 6.
- Jeder Trade soll mit mindestens zwei Einheiten genommen werden, und die Ausstiegsstrategie ist je Einheit verschieden.
- Eine Einheit gilt als kurzfristig und wird geschlossen, wenn der Markt ein kleineres Korrekturziel erreicht; die zweite gilt als längerfristig und wird an einem Trendziel geschlossen.
- Ein Plan mit mehreren Einheiten soll den Nettogewinn über die Zeit erhöhen.
- Für die kurzfristige Einheit wird ein objektiver Ausstieg erwogen, für die Einheit der höheren Zeitebene eine Führung nach der sich entwickelnden Marktlage.
- Nicht mit zu großem Risiko für die Kontogröße überhandeln.
- Um mit Daytrading die Kosten zu decken, ist Größe nötig; zwei oder drei Future-Kontrakte lohnen die Zeit selbst bei hoher Trefferquote kaum.
- Die maximale Positionsgröße soll ein Kapitalrisiko von nicht mehr als 3 Prozent des Kontos darstellen.
- Jeder Trade soll mit mindestens zwei Einheiten eingegangen werden.
- Im Währungspaar ist die Stückzahl des Einheitsportfolios der negative Z-Score. Die Marktwerte in USD sind diese Stückzahl mal Hedge Ratio mal Preis.
- Die Tagesrendite teilt den Gewinn durch den gesamten Bruttomarktwert am Ende des Vortags.
- Beim Kalenderspread werden die Marktwerte beider Beine gleich gehalten, wenn der Spread die Differenz der Log-Preise ist. Die Tagesrendite ist der Tagesgewinn geteilt durch 2, weil zwei Kontrakte gehalten werden.
- Ein positiver Z-Score der Rollrendite dreht die anfängliche Stückzahl, long der ferne und short der nahe Kontrakt, im Vorzeichen um.
- Auf einem Portfolio von 100 Millionen Dollar sind 100 Basispunkte 1 Million Dollar und eine Unit 25 Basispunkte, also 250.000 Dollar Verlust, bevor der Stop greift.
- Bei stärkerer Überzeugung können 75 Basispunkte riskiert werden, eine Unit Size von 3.
- Die Turtles berechnen die Volatilität N als den 20-Tage-exponentiellen gleitenden Durchschnitt der True Range. Das Buch weicht bei der Unit Size der Einfachheit halber leicht von ihrer Methode ab.
- Ist N und die Unit Size berechnet, ist die Art der Volatilitätsanpassung Geschmackssache. Aus dem 2N-Abstand wird der Dollarverlust zurückgerechnet, und daraus folgen Kontrakte oder Nominal.
- Viele erfolgreiche diskretionäre Macro-Trader nutzen Stop-Orders, weil anders als in einem systematischen Fonds Menschen die Disziplin brauchen, Verluste zu nehmen.
- Die Furcht, eine Arbitrageposition vor der Preiserholung mit Verlust schließen zu müssen, soll den ursprünglichen Einsatz begrenzen.
- Ein Leerverkauf gegen bullische Noise Trader ist so zu bemessen, dass ein weiterer Kursanstieg bis zum Rückkauf verkraftet wird.
- Weil Arbitrageure in kurzen Abständen nach Performance bezahlt werden und bei fallenden Sicherheiten liquidiert werden können, ist ihre Toleranz gegenüber Noise-Trader-Risiko und damit ihre Positionsgröße geringer, als ein langer eigener Horizont erlauben würde.
- Die Arbitrageure als Gruppe haben eine endliche Risikotragfähigkeit; ihre aggregierte Fähigkeit, die Preise breiter Wertpapiergruppen auf Fundamentalwerte zu bringen, ist deshalb begrenzt.
- Wäre der Preis der nächsten Periode sicher, würden Noise Trader und Arbitrageure unendliche Wetten gegeneinander eingehen und ein Gleichgewicht existierte nicht; das Noise-Trader-Risiko begrenzt alle Positionen und hindert die Arbitrageure, die Preise ganz zum Fundamentalwert zu treiben.
- Die Nachfrage nach dem riskanten Asset ist proportional zur wahrgenommenen Überschussrendite und umgekehrt proportional zur wahrgenommenen Varianz, und diese Varianz stammt allein aus dem unsicheren Verkaufspreis an die nächste Generation.
- Am Rand wird der Ertrag aus einer größeren Position in einem Asset, das alle für fehlbewertet halten, durch das zusätzliche Preisrisiko aufgewogen.
- Je länger der Horizont, desto größer die Anfangsposition, weil Dividenden einen Teil des Wiederverkaufsrisikos versichern und mehrere Liquidationszeitpunkte das Risiko senken.
- Hebel auf den Royal-Dutch-Trade gegen Shell hätte die etwa 7 Prozent pro Jahr heben können, musste aber die Kosten des Hebels und eine mögliche Zwangsliquidation einpreisen; die Ausweitung eines Abschlags von 10 auf fast 25 Prozent in sechs Monaten hat gehebelte Positionen vielleicht geschlossen.
- Für eine vernünftige, nicht übertriebene Streuung kann ein Verwalter von 1 Milliarde Dollar 50 Millionen Dollar in jede von zwanzig Aktien legen.
- Um illiquide Positionen zu vermeiden, wird eine Anlage auf höchstens 5 Prozent der ausstehenden Aktien begrenzt. Zusammen mit 50 Millionen Dollar je Titel folgt eine Mindestmarktkapitalisierung von 1 Milliarde Dollar. Anfang 1991 kamen nur 559 Firmen infrage.
- Die meisten Geldverwalter werden nicht nach den Ergebnissen bezahlt, sondern mit einem Prozentsatz des verwalteten Vermögens. Der Anreiz ist, das Vermögen zu vergrößern. Gute Performance wird mit wachsendem Vermögen schwieriger, und der Konflikt wird typischerweise zugunsten des Verwalters gelöst.
- Gebühren neuer Kunden sind fast reiner Gewinn. Verlorene Gebühren treffen den Gewinn fast Dollar für Dollar, weil es wenige variable Kosten gibt, die sich kürzen ließen.
- Gute Ideen sind knapp, und die Rendite je investiertem Dollar sinkt mit der verwalteten Summe. Große Häuser schließen kleine und mittlere Firmen aus, weil dort nur bescheidene Beträge unterzubringen sind.
- Wenige institutionelle Verwalter legen eigenes Geld parallel zu den Kunden an. Täten sie es, würden sie die relative Orientierung aufgeben und die Rendite unter vernünftigen Risikogrenzen maximieren. Gekauft würde nur bei einer zwingenden Gelegenheit.
- Im Beispiel eines Portfolios von 1 Milliarde Dollar legt der Verwalter zur angemessenen, aber nicht übertriebenen Diversifikation 50 Millionen Dollar in jede von zwanzig Aktien.
- Um illiquide Positionen zu vermeiden, werden Anlagen auf höchstens 5 Prozent der ausstehenden Aktien einer Firma begrenzt.
- Zusammen ergeben diese Regeln eine Mindest-Marktkapitalisierung von 1 Milliarde Dollar. Die Portfoliogröße erzwingt diese Positionsgrenze.
- Anleger sollten gewöhnlich davon absehen, eine volle Position, den maximal beabsichtigten Dollareinsatz in einem Wertpapier, auf einmal zu kaufen.
- Wer das missachtet, muss einen folgenden Kursrückgang hilflos mitansehen und hat keine Kaufkraft in Reserve.
- Eine Teilposition lässt Reserven, um bei fallenden Kursen nachzukaufen und so die durchschnittlichen Kosten je Aktie zu senken.
- Eine volle Position ist so viel von einem Wertpapier, wie der Anleger zu halten bereit ist.
- Einsatzgrenzen begrenzen, wie viel ein einzelner Spieler auf ein Ergebnis setzen darf, damit ein einzelner Gewinn den langfristigen Vorteil des Kasinos nicht auslöscht.
- Ein Christmas Tree kauft oder verkauft eine Option und handelt je eine Option an zwei weiteren Ausübungspreisen. Alle Optionen sind vom selben Typ und verfallen gleichzeitig. Die Ausübungspreise werden meist so gewählt, dass die Position delta-neutral ist.
- Beim Condor darf der Abstand der beiden inneren Ausübungspreise variieren. Der Abstand der beiden niedrigsten und der Abstand der beiden höchsten müssen gleich sein. Butterflies und Condors heißen gemeinsam Wingspreads.
- Liegen alle Optionen nahe am Geld und verfallen gleichzeitig, ist das Spread-Delta umso größer, je weiter die Strikes auseinanderliegen. Bei sehr tief im Geld oder sehr weit aus dem Geld liegenden Spreads liegen beide Deltas nahe 100 oder 0, und der Strike-Abstand ändert das Gesamt-Delta kaum.
- Sind die Deltas weit aus dem Geld oder tief im Geld sehr klein, entsteht die gewünschte Richtung erst durch viele Durchführungen. Der 115/120-Call-Spread bei Basispreis 100 ist deshalb billig und oft wiederholbar; über 120 erreicht er 5,00.
- Die Stückzahl darf nicht allein den Theoretical Edge hochskalieren. Spread 2 von 10 mal 20 auf 50 mal 100 zu verfünffachen verfünffacht den Edge von 1,80 auf 9,00, ohne dass der Spread dadurch die bessere Strategie wäre.
- Die Stückzahl einer Order wird an die Liquidität gebunden. Als Faustregel bleibt jede Order bei höchstens 1 Prozent des durchschnittlichen Tagesvolumens.
- Zusätzlich wird die Größe mit der Marktkapitalisierung skaliert, nicht linear. Linear wäre das Gewicht der größten Large Cap etwa das 10.000-Fache der kleinsten Small Cap und nähme den Diversifikationsnutzen. Das Verhältnis soll bei erfüllter Volumengrenze nicht über etwa 10 liegen.
- Ein Kapitalgewicht proportional zur vierten Wurzel der Marktkapitalisierung hält diese Grenze.
- Institutionelle Händler handeln typischerweise keine Aktien unter 5 Dollar. Für festes Kapital sind mehr Stücke nötig, die Provision steigt, und der prozentuale Bid-Ask-Spread ist weiter.
- Risikomanagement verlangt, die Positionsgröße bei jedem Verlust zu senken, auch wenn der Verlust damit realisiert wird. Optimaler Hebel verlangt zugleich, die Positionsgröße zu erhöhen, wenn die Strategie Gewinne erzeugt.
- Bei SPY und Kelly-Hebel 2,528 werden aus 100.000 Dollar Cash 252.800 Dollar Position. Nach 10 Prozent Verlust, Eigenkapital 74.720 Dollar, ist die Position sofort auf 188.892 Dollar zu kürzen.
- Half-Kelly verkleinert die Verkäufe, die das Risikomanagement bei Verlusten auslöst.
- Wechselt die Zahl der Signale von Tag zu Tag, setzt Kelly die maximale Zahl der Positionen und das maximale Kapital. Darunter zu bleiben ist sicherer.
- Der Hebel ist der kleinere aus Half-Kelly und der Grenze aus erträglichem Einperioden-Drawdown geteilt durch den größten historischen Einperiodenverlust. Am 19. Oktober 1987 verlor der S&P 500 etwa 20,47 Prozent an einem Tag. Bei 20 Prozent erträglichem Tages-Drawdown liegt die Grenze bei etwa 1, Half-Kelly bei 1,26.
- Auf Retail-Konten deckelt der Gesamt-Hebel bei 2 über Nacht und bei 4 intraday die Summe der Positionshebel.
- Psychologische Vorbereitung beginnt mit kleinem Portfolio und skaliert erst danach gemäß Kelly. Bis dahin bleiben Modell, Software, operative Abläufe sowie Geld- und Risikomanagement vollständig zu testen.
- Die Portfoliogröße bleibt jederzeit unter Kontrolle. Gier schiebt nach ersten Erfolgen zu schnell Kapital nach, Verzweiflung schiebt frisches Kapital zur Verlustaufholung nach.
- Wie viel man selbst von den attraktivsten Gelegenheiten bequem besitzt, wird von der Furcht begrenzt, Pech zu haben oder falsch zu liegen, obwohl man von guten Ideen voll profitieren will.
- Wer gut von schlecht unterscheiden kann, kann auch großartig von gut unterscheiden.
- Selbst wenn die Chancen stark günstig sind, ist es unklug, das ganze Geld auf einen einzigen Dreh zu setzen.
- Bei einem Roulette von 19 zu 18 für den Kunden sind die Vorteile gering, wenn alles auf einer Zahl liegt.
- Zum vollen errechneten Wert zu kaufen enthält eine spekulative Komponente, analog zum Überqueren einer Brücke mit Höchstlast.

## Risiken und Grenzen

- Weil kein Maximum des Portfoliomarktwerts gesetzt wird, kann für die ausgewiesene P&L unbegrenzt Kapital nötig sein.
- Der Autor empfiehlt die unbegrenzte lineare Positionsgröße nicht als praktische Handelsstrategie.
- Das Höchstkapital ist im Voraus unbekannt, und infinitesimale Stückzahlen bei infinitesimalen Preisbewegungen sind nicht handelbar.
- Nach einer ungebrochenen Erfolgsserie wird die Strategie oft mit maximalem Leverage gehandelt, und der dann seltene Verlust kann katastrophal sein.
- Unter konstantem p ist keine Staffelung die erwartungsgemäß profitabelste Größe; entweder beide Kontrakte bei L1 oder beide bei L2 sind besser.
- Bei großen Größen senken Scaling-in und Scaling-out die Marktauswirkung von Ein- und Ausstieg.
- Ist die Volatilität nicht konstant, kann die Staffelung außer Stichprobe eine bessere realisierte Sharpe Ratio liefern.
- Buy-on-Gap handelt je Tag recht wenige Aktien und hat deshalb keine große Kapazität.
- Ein Backtest auf Trade- oder Quote-Preisen ist nur realistisch, wenn nur 100 Stück gehandelt werden oder erhebliche Transaktionskosten angesetzt sind; die NBBO-Größe von AAPL ist oft nur 100 Stück, die von EWC an einem typischen Tag etwa 5.000.
- Werden nach dem Signal nicht beide Seiten als Market Order geschickt, bleiben bei Teilausführung kleiner Orderbruchteile zeitweise kleine ungehedgte Positionen.
- Wer glaubt, den Markt zu kennen, die Risikosregeln bricht, das Konto mit weitem Stop bindet und gegen den Lauf nachkauft, verliert groß oder wird vom Broker aus der Margin genommen.
- Für die Kehrwert-der-Volatilität-Gewichtung müssen Lookback-Intervall und Messfrequenz festgelegt werden. Das führt Data-Snooping-Bias ein. Weil Volatilität und Korrelation instabil und nichtstationär sind, kommt Schätzrisiko und mögliche Portfolioinstabilität hinzu.
- Die Rendite je investiertem Dollar sinkt, wenn das verwaltete Vermögen steigt, vor allem weil gute Anlageideen knapp sind.
- Für große Verwalter fallen dadurch Tausende kleinere Firmen unabhängig vom einzelnen Wert aus der Anlageprüfung.
- Anpassungen, die nur den Theoretical Edge erhöhen, vergrößern die Position. Aus 20 verkauften 95/105-Strangles werden im Beispiel 48 Puts mal 31 Calls. Ein neues Konto soll solche vergrößernden Anpassungen vermeiden. Irgendwann muss die Größe sinken, auch wenn dabei Edge aufgegeben wird, oder die Anpassung erfolgt im Basiswert.
- Politische Instabilität sowie Währungs-, Zins- und Konjunkturrisiken begrenzen die Kapitalbindung in einzelnen Ländern, auch bei starker Unterbewertung.

## Beispiele

- Zwei Strategien auf demselben Instrument prognostizierten beide richtig, der Preis stieg von 1 über 0,5 auf 1,25 und damit um 25 %; die Einsatzfolge 0,5, 1, 0 verdiente 0,5, die Folge 1, 0,5, 0 verlor 0,125, weil sie die volle Anfangsposition verkleinern musste, als der Markt dagegen lief.
- Die Bet Size kann zum Beispiel 0,9 betragen, wenn die Wahrscheinlichkeit, ein noch stärkeres Signal zu beobachten, nur 0,1 ist.
- Abbildung 10.2 zeigt die Diskretisierung der Bet Size für d = 0,2.
- Abbildung 10.2 zeigt die Diskretisierung für d = 0,2.
- Im Beispiel wird die Sigmoidfunktion so kalibriert, dass sie bei einer Preisabweichung von 10 die Bet Size 0,95 liefert.
- Bei einer Maximalposition von 100, einem Prognosepreis von 115 und einem Marktpreis von 100 hat die Order die Größe 97, und ihr Limitpreis 112,3657 liegt zwischen Marktpreis und Prognosepreis.
- Setzt man den Prognosepreis auf 110, beträgt die Zielposition 95, im Einklang mit der Kalibrierung von ω.
- Abbildung 10.3 zeigt die Potenzfunktion Vorzeichen von x mal Betrag von x zum Quadrat, die von konkav zu konvex wechselt, und die Sigmoidfunktion x / √(0,1 + x²), die von konvex zu konkav wechselt.
- 24,75 Punkte je Kontrakt, von 1431,25 bis 1406,50, wären für einen stark gehebelten Future eher zu groß. Dieselbe Richtung lässt sich im SPY mit weniger oder ohne Hebel nehmen, oder nach dem 60-Minuten-Setup auf der 15-Minuten-Zeitebene mit wahrscheinlich kleinerem Einsatz.
- Im 15-Minuten-ES nach bullischer Umkehr liegt der Buy-Stop der Tr-1BH-Strategie bei 1441,75, einen Tick über dem Hoch des letzten abgeschlossenen Bars, der Schutz-Sell-Stop bei 1435,25, einen Tick unter dem Tief. Das Risiko ist 6,5 Punkte oder 325 Dollar, weil 6,5 mal 50 Dollar.
- Bei einem Konto von 20.000 Dollar sind 3 Prozent 600 Dollar. 600 geteilt durch 325, aufgerundet, ergeben zwei Kontrakte als Maximum. Ein Buy-Stop über zwei Kontrakte hinaus heißt, den Kapitalerhalt nicht verstanden zu haben.
- Bei Google und 50.000 Dollar verfügbarem Kapital ist das maximale Risiko 1.500 Dollar, das Risiko je Aktie 21,05 Dollar aus 526,83 minus 505,78. 1.500 geteilt durch 21,05 ergeben nach dem Text 72 Aktien. 73 Aktien brechen die Regel.
- 24,25 Punkte mal 50 Dollar sind 1.212,50 Dollar je S&P-Future-Kontrakt. Zwei Units sind 2.425 Dollar. Der Text verlangt dafür 80.800 Dollar verfügbares Kapital, gerechnet als 2.425 geteilt durch 0,03. Ist das Konto kleiner, wird der SPY genommen, der Tick für Tick mit dem S&P läuft.
- Auf dem ungehebelten SPY lag das anfängliche Kapitalrisiko unter 1,8 Prozent. Die erste Unit brachte ungefähr 2 Prozent in zwei Tagen, die zweite ungefähr 5,3 Prozent in weniger als zwei Wochen.
- Der 15-Minuten-Tr-1BH bei 1422,50 mit Stop 1411,25 hat 11,25 Punkte Risiko je Kontrakt, gegen 24,25 Punkte auf 60 Minuten.
- Beim EUR/USD wird in Pips gerechnet, weil ein Pip je nach gewählter Losgröße verschieden viel wert ist. Der zweite Einstieg hat 18 Pips Kapitalrisiko, der erste Versuch endete mit 21 Pips Verlust. Der wichtige Punkt ist, dass das anfängliche Kapitalrisiko sehr klein ist.
- Ein thematischer Trade ist der Short in zehnjährigen japanischen Staatsanleihen. Die Schuldenquote Japans ist nicht nachhaltig, und die Demografie arbeitet dagegen. Die Trader bekamen zuletzt recht, verloren aber jahrelang, weil die Anleihen stiegen und die Shorts zusätzlich Short Carry waren.
- Selbst nachdem Shinzō Abe gewählt wurde und ein höheres Inflationsziel ankündigte, stiegen die zehnjährigen JGBs zunächst noch.
- Wer in den zehn Jahren davor Gold long war, hat deutlich besser abgeschnitten als der Markt.
- Der delta-neutrale Call-Ratio kauft einen Juni-100-Call mit Delta 56 und verkauft zwei Juni-110-Calls mit Delta 28. Die bullische Größe kauft zwei und verkauft drei, Gesamtdelta plus 28. Der delta-neutrale Backspread kauft zwei Juni-110-Calls und verkauft einen Juni-100-Call. Die bullische Größe kauft drei und verkauft einen, ebenfalls Delta plus 28. Basis 101, zehn Wochen, Volatilität 30 Prozent, Zins 0.
- Diagonale Spreads werden oft eins zu eins gehandelt, eine langfristige Option je kurzfristiger. Sie können mit ungleicher Zahl langer und kurzer Kontrakte im Verhältnis gestellt werden.
- Bei einer Volatilitätsschätzung von 25 Prozent und einem 2-mal-1-Ratio-Spread mit impliziter Volatilität 23 Prozent, also nur zwei Prozentpunkten Fehlermarge, bleibt die Größe klein, etwa zehnmal, also 20 mal 10. Hat derselbe Spread eine implizite Volatilität von 18 Prozent, sieben Punkte Marge, und ist eine so niedrige Volatilität extrem selten, kann die Größe auf etwa 100 mal 50 steigen.
- Der Butterfly braucht für einen vergleichbaren Edge die Größe 100 mal 200 mal 100. Tragen die Mai-46-, 48- und 50-Puts diese Größe nicht, ist das Gewinnziel so nicht erreichbar; mit der Größe werden die Preise ungünstiger, und beim Retail-Kunden steigen die Transaktionskosten.
- LTCM riskierte weit mehr, als es sich leisten konnte zu verlieren, und wurde ausgelöscht.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 153–172 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-009-p153-p172|S. 153–172]]
- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 17–22 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-002-p017-p022|S. 17–22]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 153–172 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-012-p153-p172|S. 153–172]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 172–176 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-013-p172-p176|S. 172–176]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 196–214 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-015-p196-p214|S. 196–214]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 251–270 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-018-p251-p270|S. 251–270]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 270–289 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-019-p270-p289|S. 270–289]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 20–39 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-002-p020-p039|S. 20–39]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 58–77 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-004-p058-p077|S. 58–77]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 39–58 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-003-p039-p058|S. 39–58]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 58–77 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-004-p058-p077|S. 58–77]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 229–248 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-013-p229-p248|S. 229–248]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-011-p191-p210|S. 191–210]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 229–248 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-013-p229-p248|S. 229–248]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 286–305 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-016-p286-p305|S. 286–305]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-003-p039-p058|S. 39–58]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-006-p096-p115|S. 96–115]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-007-p115-p134|S. 115–134]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 438–457 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-024-p438-p457|S. 438–457]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 42–52 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-004-p042-p052|S. 42–52]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 53–72 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-005-p053-p072|S. 53–72]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 72–86 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-006-p072-p086|S. 72–86]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 87–106 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-007-p087-p106|S. 87–106]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 106–118 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-008-p106-p118|S. 106–118]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 119–138 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-009-p119-p138|S. 119–138]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 138–150 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-010-p138-p150|S. 138–150]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 151–170 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-011-p151-p170|S. 151–170]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 170–182 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-012-p170-p182|S. 170–182]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 183–202 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-013-p183-p202|S. 183–202]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 202–214 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-014-p202-p214|S. 202–214]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 215–234 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-015-p215-p234|S. 215–234]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 266–280 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-018-p266-p280|S. 266–280]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 281–300 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-019-p281-p300|S. 281–300]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-001-p001-p020|S. 1–20]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-002-p020-p039|S. 20–39]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-003-p039-p058|S. 39–58]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-004-p058-p077|S. 58–77]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-005-p077-p096|S. 77–96]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-007-p115-p134|S. 115–134]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-008-p134-p153|S. 134–153]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-009-p153-p172|S. 153–172]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-010-p172-p191|S. 172–191]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-011-p191-p210|S. 191–210]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-012-p210-p229|S. 210–229]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-014-p248-p267|S. 248–267]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-015-p267-p286|S. 267–286]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-016-p286-p305|S. 286–305]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-017-p305-p324|S. 305–324]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-022-p400-p419|S. 400–419]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-023-p419-p438|S. 419–438]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 438–457 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-024-p438-p457|S. 438–457]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-025-p457-p476|S. 457–476]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-027-p495-p514|S. 495–514]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-028-p514-p533|S. 514–533]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-029-p533-p552|S. 533–552]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-030-p552-p571|S. 552–571]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-031-p571-p590|S. 571–590]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-034-p628-p647|S. 628–647]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 742–761 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-040-p742-p761|S. 742–761]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 780–799 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-042-p780-p799|S. 780–799]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 856–875 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-046-p856-p875|S. 856–875]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 875–883 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-047-p875-p883|S. 875–883]]

## Verwandte Themen
