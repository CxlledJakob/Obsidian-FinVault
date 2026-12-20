---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Drawdown Control


## Kurzdefinition

- Das Drawdown-Maß für einen Abschlagsfaktor b zwischen 0 und 1 ist die Wahrscheinlichkeit, dass das Vermögen in jeder Periode auf höchstens das b-fache des Vermögens der Vorperiode fällt.
- Ein Drawdown ist ein Rückgang des Kontowerts durch Verlusttrades oder durch Buchverluste, die entstehen, weil offene Positionen an Wert verlieren.
- Offene Positionen werden über Marked to Market gutgeschrieben oder belastet, auf Basis des Schlusskurses dieser Position am Tag.

## Kernaussagen

- Manchmal zwingt die Realität, den maximalen Drawdown eines Kontos zu begrenzen.
- Ein Weg ist der Stop-Loss, der oft problematisch ist; der andere ist Constant Proportion Portfolio Insurance, die neben der Begrenzung großer Drawdowns die Upside maximieren will.
- Kunden oder Arbeitgeber geben oft vor, dass der Betrag des Drawdowns vom historischen Höchststand ein Maximum nie überschreitet.
- Diese Vorgabe ist eine zusätzliche Nebenbedingung der Hebeloptimierung.
- Sie lässt sich nicht umsetzen, indem der unbeschränkte Optimalhebel einfach mit dem Verhältnis aus erlaubtem und ursprünglichem maximalem Drawdown multipliziert wird.
- Im Simulationsbeispiel ist der maximale Drawdown minus 0,999 beim unbeschränkten optimalen Hebel 19,2. Der halbe Hebel 9,6 erzeugt immer noch minus 0,963; erst eine Kürzung um den Faktor 7 auf etwa 2,7 senkt den Betrag auf etwa 0,5. Die Zahlen hängen von der simulierten Reihe ab und sind nicht genau reproduzierbar.
- Auf den historischen Strategierenditen genügt eine Kürzung des unbeschränkten optimalen Hebels um den Faktor 1,5 auf 13, um den maximalen Drawdown unter minus 0,49 zu drücken.
- Simulierte Renditen ähneln dem Value-at-Risk großer Banken und Hedgefonds und haben höhere Signifikanz. Der simulierte Drawdown kann so selten sein, dass er in einer Million Jahren kaum eintritt, und serielle Korrelationen der Historie fehlen, die den realen Drawdown senken können.
- Historische Renditen erfassen diese Korrelationen und eine realistische Lebensdauer, enthalten aber zu wenig Daten für den Worst Case; ein Kompromisshebel liegt zwischen beiden Schätzungen.
- In einer Simulation mit D gleich 0,5 bleibt der Drawdown von CPPI konstruktionsbedingt unter 0,5, während das alternative Schema ohne Stop-Loss selbst mit halbem Optimalhebel 0,9 erreicht.
- Durch den Kelly-Hebel auf dem Unterkonto senkt CPPI die Ordergröße so schnell, dass das Konto sich dem maximalen Drawdown minus D fast nicht nähern kann.
- CPPI gilt nur für ein Konto mit einer Strategie. Bei mehreren Strategien können profitable die unprofitablen subventionieren, sodass der Drawdown nie groß genug wird, um das ganze Bündel abzuschalten, außer die verlierende Strategie gesundet wieder.
- Es gibt zwei Stop-Loss-Gebräuche zur Drawdown-Begrenzung: der übliche verlässt nur die Position, wenn der unrealisierte Gewinn und Verlust unter eine Schwelle fällt, und erlaubt später einen neuen Einstieg; der seltenere verlässt die ganze Strategie einmalig, wenn der Drawdown unter eine Schwelle fällt, und CPPI ist für diesen Schutz vorzuziehen.
- Am Flash Crash des 6. Mai 2010 zogen die Liquiditätsanbieter zugleich die Liquidität ab; moderne Market Maker mussten nur ein Bid von 0,01 Dollar halten, und eine Sell-Stop-Order auf Accenture wurde zu 0,01 Dollar je Aktie ausgeführt.
- Beim S&P 500 fällt der maximale Drawdown durch zwölfmonatiges absolutes Momentum von über 50 Prozent auf unter 30 Prozent, bei mehr als 200 Basispunkten höherer Jahresrendite und mehr als 3 Prozent niedrigerer Standardabweichung.
- Auf den ACWI senkt absolutes Momentum den maximalen Drawdown um mehr als 60 Prozent und die Standardabweichung um 3,6 Prozent, bei 381 Basispunkten höherer Rendite.
- GEM hat über den 40-Jahres-Zeitraum 1974 bis 2013 einen maximalen Drawdown von 22,7 Prozent, fast zwei Drittel weniger als der ACWI.
- In jeder der vier Dekaden hatte GEM höhere Sharpe Ratios und niedrigere maximale Drawdowns als der ACWI.
- Bärenmarktverluste nicht aufholen zu müssen trug stark zu den außergewöhnlichen Renditen bei.
- Alle GEM-Lookbacks von 3 bis 12 Monaten sind dem ACWI bei Sharpe Ratio und maximalem Drawdown überlegen.
- Die rollierenden 12-Monats-Renditen zeigen, dass GEM konsistenter positive Renditen erzielt und weniger extreme Abwärtsausschläge hat als der ACWI.
- Das niedrige Risikoprofil macht emotional begründete Ausstiege zu ungünstigen Zeitpunkten weniger wahrscheinlich.
- Zwölfmonatiges absolutes Momentum auf dem 60/40 senkt den Maximum Drawdown um mehr als 70 Prozent und behält dieselbe Rendite wie der normale MSCI-US-Index bei nur halber Volatilität, 1974 bis 2012.
- MSCI US mit absolutem Momentum senkt den Drawdown besser als das einfache 60/40 und liefert zugleich höhere Renditen. Seine Korrelation zum S&P 500 beträgt 0,74 gegenüber 0,92 für das 60/40.
- Von 1900 bis 2012 lag der reale Maximum Drawdown des traditionellen 60/40 bei 66 Prozent. Die Wahrscheinlichkeit einer negativen Realrendite betrug 35 Prozent in einem Jahr, 20 Prozent über fünf Jahre und 10 Prozent über zehn Jahre.
- Das Overlay aus zwölfmonatigem absolutem Momentum bringt das 60/40 auf Marktrenditen bei einem vernünftigeren Abwärtsrisiko.
- Das Parity-Portfolio mit absolutem Momentum hat über die gesamten Daten und je Dekade den niedrigsten Drawdown. Die Abschwächung des Abwärtsrisikos erlaubt Risk Parity, obwohl Festverzinsliche auf höchstens 40 Prozent begrenzt bleiben.
- Abbildung B.13 zeigt den maximalen Drawdown über 1, 3, 6 und 12 Monate für MSCI US und die 60/40-Portfolios, mit und ohne zwölfmonatiges absolutes Momentum. Abbildung B.14 zeigt den rollierenden Fünfjahres-Maximum-Drawdown, 1979 bis 2012.
- Jedes einzelne Asset hat über 1974 bis 2012 mit zwölfmonatigem absolutem Momentum einen niedrigeren maximalen Monats-Drawdown.
- Jede Strategie hat Drawdowns. Sie dauern Minuten oder Jahre. Das Risiko ist so zu führen, dass die Drawdowns erträglich bleiben und der Hebel zugleich das langfristige Vermögenswachstum maximiert.
- Für Verluste außerhalb der Gauß-Verteilung liefert der Backtest eine grobe Schätzung des größten historischen Einperiodenverlusts. Die Periode ist diejenige, an deren Ende nach Kelly rebalanciert wird, also Woche, Tag oder Stunde.
- Der größte noch hingenommene Einperioden-Drawdown des Eigenkapitals, geteilt durch diesen historischen Maximalverlust, zeigt, ob selbst Half-Kelly zu groß ist. Genutzt wird stets der kleinere Wert aus Half-Kelly und dem Hebel aus dem schlimmsten historischen Verlust.
- Der S&P 500 verlor am 19. Oktober 1987, Black Monday, an einem Tag etwa 20,47 Prozent. Wer nur 20 Prozent Tages-Drawdown auf das Eigenkapital hinnimmt, kommt auf einen Höchsthebel von etwa 1. Half-Kelly liegt bei 1,26 und hätte Black Monday nicht überstanden.
- Das wirklich gefährliche Szenario ist eines, das historisch noch nicht vorgekommen ist. Darüber schweigen die theoretischen Modelle.
- Ein Stop-Loss verhindert einen katastrophalen Portfolioverlust nicht. Bei einem Katastrophenereignis springen die Kurse unstetig, und die Stop-Orders werden zu viel schlechteren Preisen gefüllt. Der Ausstieg realisiert den Verlust.
- Jeder Trader braucht einen Plan fürs Verlieren.
- Jeder geplante Verlust ist eine Erfahrung von Kontrolle.
- Jeder Drawdown, aus dem man sich zurückkämpft, ist eine Erfahrung von Meisterschaft. Wer aus Verlusten zurückkommt, verstärkt seine emotionale Widerstandskraft.
- Man kontrolliert nicht, ob man einen bestimmten Trade gewinnt oder verliert, aber wie viel man verliert und wie man es verliert.
- Einen Slump als normalen Teil des Handels zu akzeptieren verhindert, dass er Leistungsangst erzeugt. Oft sind es die Slumps, die dazu drängen, neue Gelegenheit zu finden und sich an wechselnde Marktbedingungen anzupassen.
- Große Gewinne anzustreben bringt unausweichlich große Drawdowns. Innerhalb der eigenen Risikotoleranz zu handeln soll verhindern, dass die Schwankungen die Sicht auf die Märkte und die Entscheidungen ändern.
- Trader verlieren erhebliche Summen allein dadurch, dass sie in gesunkener Volatilität die Gewinnziele der hohen Volatilität beibehalten und aus der Frustration Positionen verdoppeln, während die Gelegenheit austrocknet.
- Frustration nach einer Serie von Verlusttrades mit mehr und größeren Trades zu beantworten setzt maximales Risiko genau dann, wenn der Markt am wenigsten klar gesehen wird, und ist eine Formel für katastrophale Drawdowns.
- Erfahrene Trader denken Renditen in Prozent und erwägen, das Risiko zu kürzen, wenn sie auf das Jahr 5 Prozent im Minus sind.
- Wer in Prozent kalibriert, standardisiert beim Verkleinern der Handelsgröße das Risikomanagement. Wer in absoluten Dollar kalibriert, lässt Verluste laufen, weil sie klein wirken.
- Große Drawdowns, weil Änderungen unvorbereitet mit vollem Risiko gelaufen sind, schaden der Handelsperformance und dem Selbstcoaching. Der schlimmste psychologische Fehler ist, sich selbst zu traumatisieren.
- Der Änderungsprozess soll häufige Erfolge und keine emotional schädigenden Verluste vorsehen. Das erhält Vertrauen und Selbstwirksamkeit, auch während Fehler gemacht werden.
- In den schlimmsten Drawdowns wird der Handel und das Risiko minimiert, die Arbeit an den Märkten aber maximiert. Viele ziehen sich bei Problemen vom Schirm zurück und verringern so ihre Erfahrung.
- Nachdem der Autor Positionsgröße und risikoadjustierte Renditen zu verfolgen begann, hatte er größere Profitabilität bei kleineren Drawdowns.
- Stetige Gewinne sind für die psychische Leistung besser als wilde Auf- und Abschwünge, auch wenn der Endertrag derselbe ist.
- Viele Trader verloren Stelle und Karriere durch fehlerhaftes Risikomanagement und die Unfähigkeit, sich an Marktverschiebungen anzupassen.
- Ein junger Trader blies sich an einem einzigen Trade auf, den er davonlaufen ließ, erholte sich von diesem Verlust nie und musste bei einer anderen Firma neu anfangen.
- Die Erhöhung seines Risikos hätte abgestufter sein müssen.
- Unterkapitalisierte Trader, die vom Handel leben wollen, nehmen hohes Risiko, sodass Gewinne und Verluste einen großen Teil des Kontowerts ausmachen.
- Underperformance soll so früh wie möglich erkannt werden, bevor sie große Drawdowns erzeugt; dazu muss man die durchschnittlichen Größen und Dauern der Drawdowns und die Streuung um diese Mittel kennen.
- Wer den Durchschnitt der eigenen Performance und die erwartbare Abweichung nicht kennt, kann normale Drawdowns nicht von problematischen Einbrüchen unterscheiden.
- Die Variabilität der Tagesrenditen formt die Größe der Drawdowns: bei Serien von Verlusttagen sind die Drawdowns größer, wenn die Läufe je 2 Prozent statt je 0,5 Prozent betragen.
- Wer die Gesamtdrawdowns des Portfolios unter 10 Prozent halten will, kann keine durchschnittlichen täglichen Schwankungen von 2 Prozent riskieren.
- Wer Drawdowns unter 10 Prozent hält, kann nicht erwarten, 50 Prozent oder mehr pro Jahr zu machen, weil Risiko und Ertrag proportional bleiben.
- Erfahrene Trader haben neben dem Verlustplan je Trade einen Gesamtplan für Drawdown-Phasen; das Self-Coaching soll Verluste antizipieren und steuern, nicht vermeiden.
- Ray Barros ist in einer starken Gewinnserie wachsamer als im Drawdown, weil gerade der gute Lauf zu Disziplinbrüchen verleitet.
- Passen die aktuellen Marktbedingungen nicht zum Plan, kürzt er die Größe oder legt eine Pause ein; ist die Ausführung im Ebb, senkt er das Risiko, im Flow handelt er aggressiver.
- Fällt seine Disziplinbewertung unter 85 Prozent der möglichen Punkte, setzt er den Handel aus.
- Er verfolgt Drawdowns und die Erholungsdauer nach Drawdowns zusammen mit Gewinn- und Verlustgrößen, Raten, Standardabweichungen, Serien, Haltedauern und der Expectancy Ratio.
- Verhalten sich Märkte historisch abnormal, können die üblichen Methoden ihre üblichen Ergebnisse verfehlen; dann ist der Handel abzuschalten.
- Außergewöhnliche Gelegenheiten können auch für längere Zeithorizonte nur einen Tag oder eine Woche dauern.
- Browne (1997) trennt bei stetiger Entnahme mit fester Rate eine Gefahrenzone mit positiver Ruinwahrscheinlichkeit von einer sicheren Zone ohne Konkurschance. Die sichere Zone ist vor dem Bankrott nicht mit Wahrscheinlichkeit eins erreichbar, aber ε-optimal für jedes ε > 0.
- Die optimale Wachstumspolitik in der sicheren Zone ist eine den Logarithmus maximierende Kelly-Politik, die einen konstanten Anteil des Vermögens über einem stochastischen Floor investiert, eine Form von Constant Proportion Portfolio Insurance.
- MacLean, Sanegre, Zhao und Ziemba (2004) maximieren den erwarteten Logarithmus unter der Nebenbedingung, mit hoher Wahrscheinlichkeit über einem vorgegebenen Vermögenspfad zu bleiben. Das ist eine VaR-Nebenbedingung; die Lösung ist nicht notwendig Fractional Kelly.
- Bei geometrischer Brownscher Bewegung in stetiger Zeit ist Fractional Kelly optimal für VaR und für CVaR, wenn Renditen in den VaR-Rändern linear bestraft werden.
- Das VaR-Modell begrenzt den Verlust nur am Horizont. Die strengere Drawdown-Nebenbedingung begrenzt den Verlust in jeder Periode, mit exogen vorgegebener jährlicher Entnahme und exogenem Sicherheitsniveau.
- Bei schwacher Risikokontrolle ist die volle Kelly-Strategie optimal. Schärfere Vorgaben machen sie konservativer, besonders nahe am Planungshorizont.
- MacLean, Zhao und Ziemba (2009) bestrafen Unterschreitungen des exogenen Pfads konvex; eine Anwendung entlang dieser Linie geben Mulvey, Bilgili und Vural (2010).
- Browne (2000) maximiert die erwartete Zeit bis zu Zielen relativ zu einer Benchmark unter einer Nebenbedingung an die Shortfall-Wahrscheinlichkeit, im stetigen Rahmen von Merton (1971).
- Black und Perold (1992) erhalten CPPI für maximalen Konsum-Nutzen bei Konsum mindestens c_min; ihre Analyse gilt nur über dem Floor, wo diese Politik keinen Bankrott zulässt. Unter dem Floor ist Ruin möglich, und das behandeln sie nicht.
- In der Gefahrenzone a < x < c/r gibt es keine voll optimale Politik für die Wahrscheinlichkeit, c/r vor a zu erreichen; für jedes ε > 0 gibt es eine explizite ε-optimale Politik.
- Für ein Zwischenziel b mit a < b < c/r existiert eine optimale Politik: sie investiert an jedem Vermögen x den Betrag 2(c minus r x) geteilt durch (μ minus r), also einen konstanten Anteil des Abstands zum sicheren Punkt c/r, unabhängig von b und von a.
- Dieser Anteil des Abstands ist im Ein-Titel-Fall unabhängig von Sigma zum Quadrat. Er ist größer als eins, wenn μ/r kleiner als 3 ist, und kleiner als eins, wenn μ/r größer als 3 ist. Am Bankrottpunkt a wird höchstens 2(c minus r a) geteilt durch (μ minus r) investiert.
- Die wachstumsoptimale Politik in der sicheren Region lässt die untere Grenze c/r von oben unerreichbar. Der Investor bleibt damit fast sicher dauerhaft oberhalb dieses Bodens.
- Diese Politik legt c/r dauerhaft in das sichere Asset und investiert nur den Kelly-Anteil des Überschusses. Sie entspricht der CPPI-Vorschrift von Black und Perold (1992) und ist optimal für die minimale erwartete Zeit bis zu einem Vermögensziel.
- Das Sicherheitsmaß für den Pfad ist die Wahrscheinlichkeit, dass das Vermögen durchgehend über einer vorgegebenen Bahn bleibt. Ein Anleger kann sich damit davor schützen, zu irgendeinem Zeitpunkt mehr als 10 Prozent des jeweils aktuellen Vermögens zu verlieren.
- Ein Sicherheitsmaß des Pfads ist die Wahrscheinlichkeit, dass das Vermögen in jeder Periode über einer vorgegebenen Bahn bleibt. Damit lässt sich begrenzen, zu irgendeinem Zeitpunkt mehr als 10 Prozent des aktuellen Vermögens zu verlieren.
- Auf dem Fractional-Kelly-Pfad fällt dieses Pfadsicherheitsmaß, wenn der Kelly-Anteil λ steigt, und das Wachstumsmaß steigt.
- Weil der Logarithmus des Vermögens ein arithmetischer Random Walk ist, ist diese Wahrscheinlichkeit gleich der Wahrscheinlichkeit, dass der Logarithmus der Portfoliorendite in jeder Periode höchstens ln b beträgt.
- Die VaR-Bedingung beschränkt den Verlust nur am Horizont. Der Drawdown beschränkt den Bruchteil, der in jeder einzelnen Periode verloren werden darf, und ist die strengere Kontrolle.
- Mit b(w) = (w/W0) hoch 1/T ist die inakzeptable VaR-Menge in der inakzeptablen Drawdown-Menge enthalten, sodass das Drawdown-Maß mindestens so groß ist wie das VaR-Maß.
- Im Vergleich ähnlicher Anforderungen, gesicherte jährliche Wachstumsrate 0,97 bei Sicherheitsniveau 0,85 gegen Drawdown-Faktor 0,97 bei Sicherheitsniveau 0,75, bleibt unter der VaR-Schranke die reine Aktien-Kelly-Strategie optimal, während der Drawdown in der zweiten und dritten Periode eine erhebliche Anleihenquote verlangt.
- Steigen Drawdown-Faktor oder Sicherheitsniveau, steigen die Quoten in Anleihen und Cash, und die Strategie wird zum Horizont hin konservativer. Die Drawdown-Kontrolle verlangt die sicheren Assets früher und schwerer als das VaR.
- Aktives Portfoliomanagement betrifft hier das Übertreffen eines Benchmarks. Risiko ist die Wahrscheinlichkeit eines Shortfalls gegenüber dem Benchmark, Rendite die erwartete Zeit bis zum Anlageziel gegenüber dem Benchmark. Die optimale Politik ist zustandsabhängig.
- Das Performanceziel u ist erreicht, wenn das Vermögen gleich u mal dem Benchmarkvermögen ist, der Shortfall der Höhe l, wenn es gleich l mal dem Benchmarkvermögen ist. Das Startvermögen liegt strikt zwischen l mal Benchmark und u mal Benchmark.
- Die gewöhnliche wachstumsoptimale Politik minimiert die erwartete Zeit, bis der Benchmark um einen beliebigen vorgegebenen Prozentsatz geschlagen wird, und zwar für jeden Benchmark. Die Wahrscheinlichkeit, das Ziel vor dem Shortfall zu erreichen, hängt weder vom Benchmark noch von anderen Assetparametern ab.
- Für die untere Schranke l gleich 0 ist diese Erfolgswahrscheinlichkeit 1, und die erwartete Austrittszeit fällt auf die optimale erwartete Erstpassagezeit zur oberen Schranke. Für l größer als 0 ist die erwartete Zeit, die untere Schranke zu treffen, unendlich, weil der Drift des Vermögensverhältnisses positiv ist.
- Unter der wachstumsoptimalen Politik ist die Erfolgswahrscheinlichkeit, vom Verhältnis z aus u vor l zu treffen, gleich u mal (z minus l) geteilt durch z mal (u minus l). Für das Verdoppeln vor dem Halbieren, u gleich 2z und l gleich 0,5z, ist sie daher 2/3 und frei von allen Modellparametern.
- Praktiker, die Kapitalerhalt über alles stellen, senken das Risiko scharf, sobald ihr Drawdown zunimmt.
- MacLean, Sanegre, Zhao und Ziemba (2004) zeigen, wie der Nutzenkoeffizient zu wählen ist, damit das Vermögen an diskreten Zeitpunkten mit vorgegebener Wahrscheinlichkeit über einem Wachstumspfad bleibt oder ein gegebener Drawdown mit einem Konfidenzlimit eingehalten wird.
- MacLean, Zhao und Ziemba (2009) bestrafen Pfadverletzungen mit einer konvexen Kostenfunktion. Stutzer (2009) gibt ein verwandtes, aber anderes Modell solcher Sicherheit.
- Wachstum wird gegen Sicherheit getauscht, wenn anteiliges Kelly oder eine negative Potenznutzenfunktion benutzt wird. Der Logarithmus maximiert die langfristige Wachstumsrate. Wer mehr als Kelly setzt, hat mehr Risiko und weniger Wachstum.
- Stutzer (2010) erhöht die Sicherheit gegen Underperformance über endliche Horizonte gegenüber einem exogenen Benchmark, weil es lange dauert, bis Kelly-Strategien verlässlich dominieren, und weil Kelly ein erhebliches Risiko hat, das Ziel zu verfehlen oder sehr niedrige Renditen zu liefern.
- Die Zielfunktion ist zwischen Aufwärts- und Abwärtsseite asymmetrisch: ein erheblicher Teil der besten Perioden wird aufgegeben, wenn dafür das Kapital in Drawdown-Phasen geschützt wird.
- Das ist der Alternative entgegengesetzt, den Risikoaversionsparameter γ über den ganzen Horizont einfach anzuheben.
- Im Herbst 2008 wurde der Drawdown sehr groß, und der Risikoschutz war zu diesem Zeitpunkt wichtig.
- Ein Profi mit einem mechanischen System kennt den Unterschied zwischen einem normalen Drawdown und einer Phase, in der das System aus dem Tritt gerät und aufs Regal muss.
- Kein Marktsignal arbeitet in 100 Prozent der Fälle. Risikomanagement ist deshalb für Überleben und Erfolg wesentlich. Das Spike-Signal versagte im Oktober und November 2008.
- Ein Drawdown gilt als überwunden, wenn die Kapitalkurve das Hoch vor dem Rückgang wieder erreicht.
- Neben der prozentualen Tiefe ist die Dauer ein wichtiger Faktor bei der Analyse des Drawdowns.
- Ein potenziell aufholbarer Maximalverlust eines Systems wäre ein Drawdown von 20 oder bis zu 30 Prozent.
- Ein Verlust von 50 Prozent des Kapitals verlangt eine Verdopplung des Kontos und gilt als nahezu sicher unmöglich, weil ein solcher Verlust darauf hindeutet, dass die Strategie keinen Vorteil ausnutzt und langfristig verliert.
- Bei 1 Prozent Risiko je Trade sind 23 Verlusttrades in Folge möglich, bis der Drawdown 20,6 Prozent erreicht; bei 2 Prozent ist diese Marke nach 12 Trades erreicht, bei 5 Prozent überschreiten schon 5 Verlusttrades das gesetzte Limit.
- Fünf Verlusttrades in Folge sind hochwahrscheinlich; ohne richtiges Risikomanagement wird die Lage sehr schwer aufholbar.
- Handelskosten und Gebühren verschlechtern diese Zahlen zusätzlich.
- Optimales Risikomanagement verlangt eine statistische Denkweise und objektive Daten, an denen diese Zusammenhänge geprüft werden.
- Beim vollen Kelly-Einsatz werden die Schwankungen der Equity unangenehm groß. Die Chance, dass sich das Kapital halbiert, bevor es sich verdoppelt, ist ein Drittel.
- Gegen extreme Drawdowns handeln Anhänger von Kelly häufig mit einem Bruch der Kelly-Quote. Das ist kein kostenloser Schutz: die kleinere Größe verlängert die Zeit bis zum Oberziel stark.
- Tabelle 8.1: beim Bruch 0,2 ist die Wahrscheinlichkeit, zu verdoppeln bevor halbiert wird, 0,998, bei vollem Kelly 0,667.
- Mehr als das Doppelte der Kelly-Quote dreht die Wachstumsrate ins Negative, und das Kapital schmilzt, je größer gesetzt wird. In Abbildung 8.4, Gewinne doppelt so groß wie Verluste und Trefferquote 45 Prozent, liegt der Gipfel bei der Kelly-Quote 0,175.
- Ein Drawdown von 90 Prozent kostet einen Händler die Stelle so schnell wie ein Drawdown von 100 Prozent. Das theoretische Nie-pleite unter proportionalen Schemata deckt das nicht.
- Auf einem Privatkonto, das niemand wegen eines Drawdowns schließt, kann Kelly genutzt und die Volatilität über einen Bruchteil justiert werden. Institutionell bindet die Drawdown-Vorgabe stärker.
- Brownes dynamische Strategie lässt sich auf einen Stopp der Bankroll zusätzlich zu einem Oberziel hin denken.
- Abbildung 8.8: Handel mit dem Doppelten der Kelly-Quote zieht die Wahrscheinlichkeitsdichte des Kapitals mit der Zeit gegen null.
- Trader und Kapitalgeber sollten Drawdowns mehr beachten als jedes andere Performancemaß. In der Erholung von einem Drawdown wird man nicht bezahlt; es zählt nur die zusätzliche Leistung.
- Man ist selten am Hoch der Equity-Kurve. Wann immer man im Drawdown ist, wird man nicht bezahlt.
- Drawdowns sind eine Tatsache des Geschäfts und ein Grund, Money-Management-Verfahren und Parameter festzulegen, bevor der Handel beginnt. Im Loch zu sitzen ist immer schlecht; ein vorher beschlossener Plan für den Ausweg hilft.

## Funktionsweise

- Bei CPPI wird der Anteil D des Anfangskapitals für den Handel reserviert und mit dem Kelly-Hebel f gehebelt; 1 minus D bleibt Cash.
- Damit ist der Drawdown des Gesamtkontos auf minus D begrenzt, und bei null im Handels-Subkonto wird die Strategie aufgegeben.
- Erreicht das Gesamtkonto ein neues High Water Mark, wird das Subkonto wieder auf den Anteil D aufgefüllt; bei Verlusten fließt kein Cash zwischen Cash- und Handelskonto.
- Das ist ein geordneter Weg, eine verlierende Strategie herunterzufahren, statt über den emotionalen Zusammenbruch des Managers.
- Solange ein Drawdown besteht, senkt CPPI die Ordergröße viel schneller als der gesenkte Hebel auf dem Gesamtkonto.
- Absolutes Momentum verlässt Aktien früh im Bärenmarkt und parkt das Kapital im Barclays US Aggregate Bond Index, der sich seit 1976 in jedem Aktienbärenmarkt gehalten hat.
- In Bullenmärkten bleibt die Regel ruhend wie ein Stop und steigt wieder ein, sobald der Trend positiv wird, statt auf kurze Korrekturen wie im Oktober 1987 zu reagieren.
- Vor den Ausstiegen 1981, 1989, 2000 und 2007 wurde relativ wenig der aufgelaufenen Gewinne zurückgegeben.
- Der wirksamste Aufbau emotionaler Resilienz ist, wiederholte normale Drawdowns zu durchleben und aus eigener Erfahrung zu sehen, dass man sie überwindet und danach neue Equity-Hochs erreicht. Dann ist bei normalen Performance-Rücksetzern nichts zu fürchten.
- Ein Verlust von 20.000 Dollar auf einem Portfolio von 2.000.000 Dollar fühlt sich bei Prozentkalibrierung nicht wesentlich anders an als ein Verlust von 500 Dollar auf 50.000 Dollar.
- Henry Carstens' erstes Prognosetool auf www.verticalsolutions.com/tools.html zeigt, wie der Renditepfad mit der Volatilität variiert und wie viel Drawdown zu einem gegebenen Volatilitätsniveau gehört; das hilft, die eigene Toleranz einzuschätzen.
- Weicht die aktuelle Equity-Kurve in Richtung überdimensionierter Verluste von der historischen Performance ab, kann das Risiko gekürzt werden, indem die Trade-Größe sinkt und die Probleme diagnostiziert werden.
- Das Ziel ist das Supremum aus α mal der Wahrscheinlichkeit, u zu treffen, minus β mal der erwarteten Zeit bis zum Verlassen des Intervalls (l, u), mit nichtnegativen Konstanten α und β. Die optimale Politik ist dann zustandsabhängig und moduliert die riskanten Anteile hyperbolisch mit dem Verhältnis aus Vermögen und Benchmark.
- Die optimale Politik lautet f(z) gleich π* plus (π* minus η) mal (b geteilt durch z). Das Vorzeichen von b ist das Vorzeichen von C*(l) minus α/β, wobei C*(l) die minimale erwartete Zeit von der Shortfall-Schranke l zum Ziel u ist. b ist positiv, wenn α/β kleiner als diese Zeit ist, und negativ, wenn α/β größer ist. Stets gilt b mindestens minus l.
- Unter dieser Politik ist die Wahrscheinlichkeit, u vor l zu erreichen, (z minus l) mal (u plus b) geteilt durch (z plus b) mal (u minus l). Sie liegt über der Erfolgswahrscheinlichkeit der wachstumsoptimalen Strategie, wenn b negativ ist, und darunter, wenn b positiv ist.
- Ist die Shortfall-Wahrscheinlichkeit auf höchstens 1 minus p beschränkt, mit p zwischen 0 und 1, wird die erwartete Zeit bis zum Schlagen des Benchmarks unter der Nebenbedingung minimiert, dass die Erfolgswahrscheinlichkeit mindestens p ist. Die Nebenbedingung wird mit Gleichheit erfüllt. Das Problem ist mit dem Wettmodell von Gottlieb (1985) verwandt.
- Zulässig ist diese risikobeschränkte Aufgabe nur für ein Start-p größer als (Z hoch 0 minus l) geteilt durch (u minus l). Das zugehörige b ist [p mal Z hoch 0 mal (u minus l) minus u mal (Z hoch 0 minus l)] geteilt durch [(Z hoch 0 minus l) minus p mal (u minus l)].
- Für p gleich 1 wird b gleich minus l, und die untere Schranke ist unerreichbar, wie in vielen Portfolio-Insurance-Modellen (Browne 1997). Liegt die verlangte Erfolgswahrscheinlichkeit über derjenigen der wachstumsoptimalen Strategie, ist b negativ: der Manager nimmt weniger Risiko und investiert weniger.

## Voraussetzungen


## Anwendung im Trading

- Ein Umgang mit diesem Drawdown ist, die fundamentale Idee technisch umzusetzen: beim Kauf auf ein relatives Schnäppchen achten, in überbewerteten Zonen Gewinne mitnehmen und in den unvermeidlichen Rücksetzern zurückkaufen.
- Dieser Plan verlangt hohe Aufmerksamkeit, Fokus und Ausdauer, und in einem großen Aufwärtstrend ist mehr als einmal zu kaufen und zu verkaufen.
- Swing-Trades erzeugen keine zermürbenden Drawdowns von Positionstrades.
- Je Underlying werden Betrag und Dauer des maximalen Drawdowns festgehalten. Das erfasst eine Pfadabhängigkeit des Ergebnisses, die im Histogramm der Tagesrenditen nicht sichtbar ist.
- Eine Trendfolge lässt sich mit einer Mean-Reversion-Strategie ergänzen, die negativ zu ihr korreliert. Alternativ wird Rendite geopfert, um das Risiko zu senken, oder Positionen werden im Drawdown langsam geschlossen. Dieselbe Ergänzung kann Overfitting sein.

## Regeln und Kriterien

- Für diskretionäre Trader kann ein festes Drawdown-Limit zum Prozess gehören. Im Beispiel schließen sie bei 5 Prozent Drawdown alle Positionen und nehmen eine Auszeit.
- Im Backtest einer erfolgreichen Strategie soll der maximale Drawdown bekannt sein, damit der maximal mögliche Verlust feststeht.
- Bei CTAs, die mit Trendfolge über die Zeit verdienen, aber großen Drawdowns ausgesetzt sind, ist es nützlich, mögliche Drawdowns aus Vergangenheitsdaten zu projizieren.
- Der Stop-Loss ist der Plan für einen verlierenden Trade.
- Nach einer Serie verlustreicher Tage die Größe kürzen und die Anstrengung auf die Trades mit der höchsten Wahrscheinlichkeit konzentrieren. Das ist der Plan für eine Drawdown-Periode.
- Im Voraus festlegen und mental proben, wie ein erheblicher Verlusttrade, ein erheblicher Verlusttag, eine Verlustwoche und ein Verlustmonat gehandhabt werden, damit die Stärken verfügbar bleiben.
- Veränderung ist eine Funktion von Vorbereitung und Training. Die richtigen Reaktionen so drillen, dass sie zweite Natur sind, wenn ein Marktdesaster droht. Gemeinden zeichnen für Hurrikane und Tornados nicht nur Katastrophenpläne, sie halten auch Übungen ab.
- Wer die Ergebnisse eng über die Zeit verfolgt, kennt die typischen Slumps und Drawdowns, wie lange sie dauern und wie tief sie werden. Zu wissen, wie ein Slump aussieht, und zu akzeptieren, dass sie ab und zu entstehen, nimmt ihnen den Bedrohungswert.
- Oft erkennt man einen Slump, während er sich entfaltet, und kann den Handel rasch zurückfahren und die Vorbereitung erhöhen. Das minimiert Drawdowns.
- Wenn Märkte sich nicht wie erwartet verhalten und der Edge verloren geht, wird der Handel auf A-Trades zurückgeschnitten. Laufen die A-Trades nicht, wird die Größe gekürzt und Märkte sowie Trends werden neu bewertet.
- Slumps beginnen oft mit Überkonfidenz und dem Verlassen der eigenen Nische.
- Zu den Regeln für den Selbstcheck gehören Verlustgrenzen je Trade, je Tag und je Woche sowie Regeln, wann der Handel gestoppt oder Größe und Risiko begrenzt werden, und wann Größe und Risiko je Trade und je Tag erhöht werden.
- Die Variabilität der Renditen wird so intensiv verfolgt wie die Gesamtprofitabilität und ist der Absolutbetrag der täglichen oder wöchentlichen Änderung des Portfoliowerts.
- Mehr Variabilität ist erwünscht, wenn man gut handelt und viele solide Ideen hat.
- Risiko und damit die Variabilität werden gekürzt, wenn man die Märkte nicht gut sieht und gute Ideen knapp sind.
- Ausreißer der Gewinn- und Verlustschwankungen gegenüber der eigenen historischen Norm sind ein Alarm, dass das Risiko große emotionale Schwankungen erzeugen kann.
- Märkte dürfen Fat Tails haben; mit umsichtiger Positionsgröße können die eigenen Renditen stabil bleiben.
- Die Aufgabe ist ein Notfallplan, der erklärt, wie und wann Handelsgröße und Risiko gekürzt werden, wenn schlecht gehandelt wird, und wie man wieder aufsteht und mit den besten Ideen aus dem Drawdown heraus arbeitet.
- Die besten Trader ziehen die Hörner schnell ein, wenn sie nicht gut handeln, geben den Handel aber nicht schnell auf.
- Unsicherheit lässt sich nicht aufheben; ein befolgter Notfallplan vermeidet die schlechten Entscheidungen, die aus Panik und fehlender Vorbereitung kommen.
- Geliehen wird nur für x kleiner als 2c geteilt durch (μ plus r). Darüber bis c/r ist der investierte Betrag kleiner als das Vermögen. Das folgt aus μ > r.
- Näher am Ziel b wird weniger investiert. Näher am Bankrott wird der Einsatz nicht panisch erhöht, sondern der genannte Höchstbetrag eingehalten.
- Dynamic Portfolio Tactics stellen den Schutz des Kapitals oder des Zielkapitals an die erste Stelle und sollen große Verluste unter allen Umständen verhindern.
- Der Drawdown dt ist die Differenz zwischen dem High-Water-Mark, dem Maximum des Vermögens von Beginn bis t−1, und dem aktuellen Vermögen.
- Zwei Schwellen, D1 gleich 12 Prozent und D2 gleich 16 Prozent, zusammen mit einer stückweisen Näherung, haben sich in den empirischen Tests als robust erwiesen; wird der Drawdown überschritten, kommt über Strafterme zusätzliche Risikoaversion auf die isoelastische Nutzenfunktion.
- Nimmt der Drawdown zu, muss das Risiko gesenkt werden, sonst sind die Einsätze in den meisten Fällen zu groß; die Straffunktion ist bei Anlagen mit positiver Risikoprämie, etwa Aktien oder Unternehmensanleihen, in turbulenter Zeit besonders wichtig.
- Die 6-Prozent-Regel begrenzt den monatlichen Drawdown. Erreichen die realisierten Verluste des Monats plus die Risiken der offenen Trades 6 Prozent des Kapitals vom Monatsanfang, werden bis zum Monatsende keine neuen Trades eröffnet, außer die offenen Trades laufen so, dass die Stops angehoben werden können.
- In einer Gewinnserie dürfen die Stops auf Einstand und die Größe darf steigen, weil verfügbares Risiko frei wird. In einer Verlustserie wird früh aufgehört, damit der Großteil des Kontos für den nächsten Monat bleibt.
- Nach einem Drawdown wird die Größe in Schritten zurückgeholt. Zwei profitable Zeiteinheiten berechtigen zu einer Stufe mehr, eine verlierende Einheit setzt eine Stufe zurück. Die Einheit ist je nach Handelsfrequenz eine Woche oder ein Monat. So bleibt die Rückkehr ohne Angstschub.
- Der Tagestrader mit 13 Verlusttagen in Folge durfte bis 700 Stück handeln und hatte freiwillig auf 500 reduziert. Er musste auf 100 Stück zurück, bis eine Woche mehr Gewinn- als Verlusttage hatte und insgesamt profitabel war. Nach zwei solchen Wochen in Folge 200 Stück, nach weiteren zwei profitablen Wochen 300. Eine einzige Verlustwoche setzt auf die vorige Stufe zurück. Klein starten, langsam erhöhen, im Trouble schnell senken.
- Steigt das Risiko, sinkt die Leistungsfähigkeit. Dieselbe Balanceaufgabe ist auf dem Tisch für 10 Dollar machbar und zwischen zwei Dächern für 1.000 Dollar nicht, weil der Sturz dann tödlich wäre. Anfänger verdienen auf kleiner Größe, erhöhen sie und verlieren, weil sie steif und weniger beweglich werden.
- Ein institutioneller Manager setzt je Trader einen maximalen Monats-Drawdown. Wird er erreicht, ruht die Handelserlaubnis für den Rest des Monats. Das bricht die Verlustserie von außen. Private Trader müssen sich diese Pause selbst auferlegen. Die meisten können eine Verlustserie nicht beenden, bevor es zu spät ist.
- Nahe am 6-Prozent-Limit kann ein offener Trade mit Gewinn geschlossen oder ein Stop enger gezogen werden, um Risiko freizumachen. Der Stop darf dabei nicht zu eng werden.
- Kaufman kontrolliert das Worst-Case-Risiko über die Standardabweichung des Risikos auf dem gewählten Hebel. Bei 40 Prozent Rendite und 10 Prozent als einer Standardabweichung der Drawdowns besteht in einem Jahr eine Chance von 16 Prozent auf 10 Prozent Drawdown, von 2,5 Prozent auf 20 Prozent und von 0,5 Prozent auf 30 Prozent.
- Diese Chancen setzen normalverteilte Renditen voraus. 68 Prozent der Variabilität liegen zwischen plus und minus einer Standardabweichung, 95 Prozent zwischen plus und minus zwei, 99 Prozent zwischen plus und minus drei.
- Kaufman nimmt für diese Chancen an, dass die Renditen normalverteilt sind. Weil die Marktpreise nicht normalverteilt sind, müssen die Renditen es nicht sein.
- Wer bei einem Verlust von 20 Prozent oder mehr in ernste Schwierigkeiten gerät, soll nach Kaufman nur einen Teil der zugeteilten Mittel handeln.
- Gallacher legt den größten erwarteten Equity-Rückgang fest, den man erträgt, vielleicht 25 oder 50 Prozent, und verlangt, diesen LEED als morgen eintretend anzunehmen.
- Aus Systemerwartung und Verteilung der Tagesranges leitet Gallacher Mindesthandelsbeträge je Rohstoff ab, damit kein Drawdown von 50 Prozent eintritt.
- Viele Trader begrenzen die Zahl offener Trades innerhalb eines Tages, einer Woche oder eines Monats, andere zugleich das übernommene Risiko; der Anlass ist meist emotional, nach einem schlechten Tag Schaden am Konto zu vermeiden und für diesen Zeitraum eine Pause einzulegen.
- Der Autor setzt solche Handelslimits nicht, weil jeder Trade vom vorigen unabhängig ist und ein Gewinntrade jederzeit erscheinen kann.
- Ein Limit von drei Verlusten in Folge im Kurzfristhandel würde den nächsten Trade auslassen, obwohl der Plan danach eine Gelegenheit zeigen kann, die den Tag ins Positive dreht; derselbe Trade kann auch erneut verlieren.
- Bei einer diskretionären Lesart aus Preis, VSA und Wyckoff können nach zwei Verlusten aus einer Fehllesung Ungleichgewichte in beide Richtungen eine klarere Gelegenheit erzeugen, die ein erreichtes Tageslimit ausschließen würde.
- Handelslimits sind sinnvoll, wenn eine quantitativ geprüfte Strategie zeigt, dass das Limit die langfristige Systemleistung gegenüber dem Handel ohne dieses Limit verbessert, und in der Frühphase, wenn emotionale Kontrolle noch fehlt.
- Ein unter jeder Bedingung nützliches Limit ist der Punkt, an dem die Strategie gestoppt wird, weil der gesuchte Vorteil, falls es ihn gab, woandershin gewandert oder verschwunden ist.
- Ein passendes Limit, die Strategie zu stoppen und das ganze System neu zu bewerten, kann 30 Prozent Drawdown sein: bei ordentlichem Risikomanagement ist das groß genug, um Außergewöhnliches anzuzeigen.
- An diesem Punkt wird ein Fehler im System gesucht; lässt er sich nicht beheben, ist es voraussichtlich besser, die Strategie ganz zu verwerfen.
- Ein plötzlicher Einbruch der Profitabilitätskurve kann von geänderten Marktbedingungen oder von schlechter Umsetzung des Tradingplans kommen; ungewöhnliches Verhalten ist Grund, anzuhalten und die Lage neu zu bewerten.
- Eigene Grenzen lassen sich setzen, etwa wenn die Kurve um einen erheblichen Prozentsatz wie 15 oder 20 Prozent fällt.
- Vorher ist der Punkt festzulegen, an dem das System endgültig gestoppt wird, zum Beispiel bei einem Drawdown von 30 Prozent.
- Ein Nettogewinn bei enormen Drawdowns und/oder niedrigem Recovery Factor zeigt eine sehr schlechte, wenn auch positive Performance.
- Als grobe Faustregel, abhängig von vielen Variablen, wirft ein Drawdown von 10 Prozent Vermarktungsprobleme und unangenehme Fragen auf, und ein Drawdown von 30 Prozent stellt die Frage des Überlebens.
- Es muss bekannt sein, wie viele Verlusttage in Folge typisch sind, weil das die schwersten Arbeitsphasen sind. Ähnliche frühere Perioden anzusehen hilft zu sehen, dass das aktuelle Elend nicht das Ende bedeuten muss.
- Der Autor hält den Drawdown im Backtest unter 20 Prozent und erhält damit im Live-Handel weniger als 30 Prozent Drawdown. Das ist keine Regel.
- Es gibt High-Risk-High-Reward-Strategien mit größerem Drawdown.

## Risiken und Grenzen

- Der aus der Simulation abgeleitete Höchsthebel verhindert nur, dass der simulierte Drawdown das Maximum überschreitet, nicht der künftige.
- Garantieren, dass der künftige Drawdown das Maximum nicht überschreitet, lässt sich nur mit CPPI oder mit einem Stop-Loss.
- CPPI ist nicht dasselbe wie der Hebel f mal D auf dem Gesamtkonto; selbst ein Stop bei minus D erzeugt nicht dieselbe zusammengesetzte Rendite, außer jede Periode ist positiv.
- CPPI gilt nur für ein Konto mit einer Strategie; bei mehreren können profitable Strategien unprofitable so subventionieren, dass der Drawdown das Bündel nie abschaltet.
- CPPI und Stop-Loss verhindern einen großen Drawdown über das Overnight-Gap oder bei ausgesetztem Handel nicht; Out-of-the-Money-Optionen vor einem erwarteten Schluss können einen Teil dieses Risikos beseitigen.
- Zu viele Trader springen bei jedem Drawdown von einem versprochenen Heiligen Gral zum nächsten; ein großer Teil der Richtungswechsel im Portfolio geht auf Zufall zurück, und hart erarbeitete Erfahrung soll deshalb nicht aufgegeben werden.
- Nach einem Verlust von 50 Prozent des Kapitals muss das verbleibende Geld verdoppelt werden, nur um zum Ausgangspunkt zurückzukehren; ein unterkapitalisierter Trader übersteht nicht viele adverse Ereignisse, besonders bei großen und häufigen Risiken.
- Die wachstumsoptimale Politik erreicht jedes vorgegebene Ziel in minimaler erwarteter Zeit und maximiert damit in diesem Sinn die erwartete Rendite, lässt aber einen Shortfall der Größe l mit der Gegenwahrscheinlichkeit 1 minus der Erfolgswahrscheinlichkeit zu. Weil diese Wahrscheinlichkeit vom Benchmark unabhängig ist, gibt sie dem aktiven Manager keinen Anhalt für die Wahl des Benchmarks.
- Der Nachteil langfristigen Tradings oder Investierens ist, dass Drawdowns unerträglich schwer werden können.
- Große Trends sehen auf langfristigen Charts klar aus, wirken in Echtzeit aber unsicher, besonders wenn die Aktie in einen Drawdown läuft.
- Die 50-Jahre-Regel: Deiche am Mississippi schützen vor dem größten Hochwasser der letzten 50 Jahre. Das Wasser steigt darüber, aber selten, vielleicht einmal im Leben. Ebenso können extreme Preisbewegungen ein sorgfältig gebautes System einmal im Leben auslöschen.
- Sicherheit hängt direkt von der Eigenkapitalhöhe und dem riskierten Hebel ab. Wächst das Kapital, wird es sicherer, wenn man diversifiziert und den Hebel senkt. Weiteres Hebeln der Gewinne riskiert den Totalverlust.
- Das Risiko steigt mit der Exposure und mit der Zeit. Je länger man handelt, desto größer die Chance auf einen gewaltigen Preisschock.
- Wer eine Einheit mit allem Geld der Welt handelt, kann nach Gallacher schließlich alles verlieren. Das gilt wahrscheinlich für die meisten Trader, nicht für alle.
- N Positionen über ein Jahr zu handeln entspricht beim möglichen Equity-Drawdown dem Handel einer Position über N Jahre.
- Der Stop ist nur der Preis, zu dem der Broker verkaufen soll, und garantiert diesen Preis nicht. Drei Prozent Risiko können je nach Stop eine oder 30 Einheiten sein.
- Ein Kontrakt mit 500 Dollar Risiko ist deutlich weniger riskant als zwei Kontrakte mit je 250 Dollar Risiko. Deshalb empfiehlt Tharp bei engen Stops das Prozent-Volatilitätsmodell.
- Ein System, das den Markt perfekt folgt, immer recht hat, große Gewinne macht und einen Drawdown von null hat, existiert nicht.
- Ein profitabler Backtest mit riesigem Drawdown kann live genau in eine Verlustserie fallen. Dann braucht es 100 Prozent Gewinn, um 50 Prozent Verlust aufzuholen, und 400 Prozent Gewinn, um 80 Prozent Verlust aufzuholen.
- Ein Drawdown von 25 Prozent im ersten Monat senkt 10.000 Dollar auf 7.500 Dollar und verlangt 34 Prozent Rendite nur für den Breakeven.
- Ein Drawdown gleich zu Beginn des Tests senkt das Startguthaben und macht das Aufholen der Verluste schwerer.
- Tage im Drawdown oder Wochen ohne Trades können die Psyche im Live-Handel belasten.

## Beispiele

- Im Simulationsbeispiel ist der maximale Drawdown bei unbeschränktem f von 19,2 gleich minus 0,999; der halbe Hebel 9,6 erzeugt noch minus 0,963.
- Erst eine Senkung um den Faktor 7 auf etwa 2,7 drückt den Betrag auf etwa 0,5; die Zahlen hängen von der simulierten Reihe ab und sind nicht exakt reproduzierbar.
- An historischen Strategierenditen reichte der Faktor 1,5, also Hebel 13, für einen maximalen Drawdown unter minus 0,49.
- Nach 100.000 Tagen bleibt der CPPI-Drawdown bei D gleich 0,5 betragsmäßig unter 0,5, während die Alternative ohne Stop-Loss selbst mit halbem Optimalhebel auf 0,9 kommt.
- Ein Trader verlor viel mehr, als er sollte und als sein Plan vorsah, weil er gleichzeitig drei Positionen in voller Größe handelte, die hoch korreliert waren. Er lag falsch und wurde ausgeblasen.
- Chris Czirnich startete mit einem Futures-Konto von 3.000 Dollar und fiel mindestens fünfmal unter 2.000 Dollar, die Grenze, um weiterhandeln zu dürfen.
- Über sieben Jahre schoss er etwa 20.000 Dollar nach und holte alles innerhalb von drei Monaten zurück, als es endlich stimmte.
- Er entnimmt inzwischen Geld für den Lebensunterhalt und hat weiter Tage, an denen er sich wieder aufbauen muss.
- Sein Erfolg kam aus der Widerstandskraft: er verlor viele Male kleine Beträge, bevor er gut handelte und größer handelte.
- Als Benchmarks dienen vielen Fonds der S&P 500, Rohstofffonds der Goldman Sachs Commodity Index und Rentenfonds der Lehman Brothers Bond Index. Gewöhnliche Anleger versuchen, Inflation, Wechselkurse oder andere Indizes zu schlagen; bei Pensionsfonds kann die Verbindlichkeit der Benchmark sein (Litterman und Winkelman 1996). Passive Verwaltung bildet einen Benchmark nur nach (Sharpe, Alexander und Bailey 1995).
- Die Vermögenpfade von Keynes und Buffett waren holprig bei guten Langfristergebnissen. Keynes entspricht etwa einem 80-Prozent-Kelly-Wetter mit der Nutzenfunktion minus W hoch −0,25 (Ziemba 2003 und 2005).
- Vom 1. Juli 1999 bis 30. Juni 2009 beträgt der maximale Drawdown der kombinierten DPT-Strategien 12,99 Prozent, gegen 50,80 Prozent beim S&P 500, 54,24 Prozent bei EAFE, 23,77 Prozent bei der 30-jährigen Anleihe, 54,50 Prozent beim AIG-Rohstoffindex und 61,03 Prozent beim GS-Rohstoffindex.
- Beim kapitalisierungsgewichteten Index sind die besten Zeitabschnitte viel größer als bei DPT, die schlechtesten Abwärtsabschnitte dagegen bei DPT deutlich besser.
- Das Verhältnis Rendite zu maximalem Drawdown liegt Juli 1999 bis Juni 2009 bei 0,61 für DEO und bei 0,90 für PUI.
- Eine Volatilitätsallokation von 2 Prozent im 55/21-System erzeugt Gewinne von 67 bis 86 Prozent je Jahr und Drawdowns von 69 bis 86 Prozent je Jahr. Je nach Ziel liegt die Allokation eher zwischen 0,5 und 1,0 Prozent je Position.
- Das beste Chance-Risiko-Verhältnis dieses Systems bei 2,5 Prozent hat einen Drawdown von 86 Prozent, den wenige ertragen.

## Unterschiedliche Quellenpositionen

- Manche argumentieren, ein Anleger müsse voll investiert bleiben, um die langfristige Performance zu verbessern; Mulvey, Bilgili und Vural halten wegen der veränderten Marktstruktur eine konservativere Strategie als die klassischen Capital-Growth-Modelle für nötig.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 96–115 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-006-p096-p115|S. 96–115]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 42–52 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-004-p042-p052|S. 42–52]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 72–86 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-006-p072-p086|S. 72–86]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 106–118 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-008-p106-p118|S. 106–118]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 138–150 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-010-p138-p150|S. 138–150]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 215–234 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-015-p215-p234|S. 215–234]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 281–300 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-019-p281-p300|S. 281–300]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 300–319 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-020-p300-p319|S. 300–319]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-018-p324-p343|S. 324–343]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-019-p343-p362|S. 343–362]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-020-p362-p381|S. 362–381]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-021-p381-p400|S. 381–400]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-022-p400-p419|S. 400–419]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- The New Trading For a Living.pdf, S. 172–191 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-010-p172-p191|S. 172–191]]
- The New Trading For a Living.pdf, S. 191–210 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-011-p191-p210|S. 191–210]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 438–457 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-024-p438-p457|S. 438–457]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-012-p144-p163|S. 144–163]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 176–195 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-014-p176-p195|S. 176–195]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]

## Verwandte Themen
