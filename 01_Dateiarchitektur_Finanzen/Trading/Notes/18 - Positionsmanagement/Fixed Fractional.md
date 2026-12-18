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
aktualisiert: 2026-12-18
---

# Fixed Fractional


## Kurzdefinition

- Das maximale Kapitalrisiko wird als Prozentsatz des verfügbaren Kontokapitals festgesetzt: 3 Prozent auf einen einzelnen Trade und 6 Prozent auf alle offenen Trades sind der akzeptierte Standard.
- Proportionales oder Fixed-Fraction-Setzen heißt, je Versuch den festen Bruchteil f des aktuellen Kapitals zu setzen, mit f zwischen 0 und 1.
- Eine Constant-Proportions-Strategie ist ein Vektor λ mit strikt positiven Komponenten, die sich zu eins summieren. In jeder Periode wird der konstante Anteil λk des aktuellen Vermögens in das k-te Asset investiert.
- Fixed Fraction heißt, in jedem Versuch den festen Bruch f des dann aktuellen Kapitals zu setzen: B_i = f X_{i−1} mit 0 ≤ f ≤ 1.
- Im Exponentialmodell bleibt der riskierte Betrag proportional zur Equity, im Anstieg wie im Fall.
- Fixed Fractional Position Sizing, hier auch Fixed-Risk-Position-Sizing genannt, rechnet nur den Verlust, der entstünde, wenn der Trade am Stop-Loss schließt, und eignet sich damit für Futures; es misst das Risiko des einzelnen Trades und ist auch außerhalb von Krypto nutzbar.

## Kernaussagen

- Es gibt viele komplizierte Verfahren, die Positionsgröße zu bestimmen, aber das einfachste ist das beste.
- Als der Autor Mitte der 1980er-Jahre zu handeln begann, war W. D. Gann sein Hauptleitfaden. Eine oft wiederholte Gann-Regel lautete, nie mehr als 10 Prozent des Kontokapitals auf eine Position zu riskieren.
- Teure Lektionen zeigten, dass 10 Prozent auf einen einzelnen Trade viel zu viel sind. Professionelle Trader riskieren nur einen sehr kleinen Betrag auf einen Trade und einen kleinen Höchstbetrag auf alle offenen Trades.
- Erfahrene Trader denken ihr Risiko in Prozent des Portfolios, nicht in absoluten Dollar, und erwägen, es zu kürzen, wenn sie auf das Jahr 5 Prozent im Minus sind.
- Wer sich in Dollar kalibriert, tut sich schwer, die Handelsgröße mit wachsendem Portfolio zu erhöhen.
- Wird die Handelsgröße verkleinert, standardisiert die Prozentkalibrierung das Risikomanagement. In Dollar werden Verluste laufen gelassen, weil sie absolut klein wirken. Ein Verlust von 20.000 Dollar auf 2.000.000 Dollar entspricht gefühlt 500 Dollar auf 50.000 Dollar, wenn in Prozent gedacht wird.
- Bei den N Bernoulli-Versuchen wird jedes Mal derselbe Vermögensanteil f gesetzt. Nach M Gewinnen und N − M Verlusten ist das Vermögen (1+f) hoch M mal (1−f) hoch (N−M) mal das Anfangsvermögen.
- Der optimale feste Anteil ist f* = p − q, der erwartete Gewinn je Versuch, sofern p ≥ q > 0. Ohne Edge ist der Anteil null.
- Bei Auszahlung +B im Gewinn und −1 im Verlust ist der optimale feste Anteil f* = (Bp − q)/B, also der Edge geteilt durch die Quote B.
- Kelly lässt jedes Mal einen festen Kapitalanteil f setzen. Ist p die Fehlerwahrscheinlichkeit und q die Wahrscheinlichkeit der korrekten Übertragung, dann maximiert der Anteil mit (1+f) = 2q und (1−f) = 2p die exponentielle Wachstumsrate, also f = q − p.
- Im nicht endenden Spiel liegt dieser Anteil mit Wahrscheinlichkeit eins schließlich dauerhaft vor jedem anderen festen Anteil. Den ganzen Einsatz zu wählen, f = 1, maximiert nur den Erwartungswert des Kapitals und führt mit Wahrscheinlichkeit eins zum Ruin, wenn das verrauschte Spiel unbegrenzt weitergeht.
- Im allgemeinen Fall ist der Anteil a(s|r) auf den s-ten Ausgang nach dem r-ten empfangenen Symbol gleich der bedingten Wahrscheinlichkeit q(s|r). Ohne Track Take gilt das auch dann, wenn die Quoten nicht fair sind: die ausgehängten Quoten werden bei der Aufteilung ignoriert.
- Breimans optimale Strategie A* setzt feste Bruchteile des jeweils verfügbaren Vermögens; Geld wird als unendlich teilbar angenommen.
- Beim Münzwurf mit p größer als 1/2 führt der Einsatz des ganzen Vermögens fast sicher in den Bankrott, während ein kleiner fester Bruchteil bei jedem Wurf das Vermögen nach dem Gesetz der großen Zahlen fast sicher gegen unendlich wachsen lässt.
- Dubins und Savage untersuchen Fractionalizing-Strategien, die bei jedem Spiel einen festen Bruchteil setzen, und beschreiben den kritischen Bruchteil, unterhalb dessen das Vermögen fast sicher gegen unendlich und oberhalb dessen es fast sicher gegen 0 geht.
- Kelly verlangt, dass der Spieler bei jedem Empfang eines bestimmten Symbols denselben Anteil setzt. Die gezeigte Überlegenheit gilt gegenüber anderen festen, von Zeit und Vergangenheit unabhängigen Aufteilungen; Strategien mit veränderlichem Anteil bleiben offen.
- Asymptotisch ist das Vermögen unter A* mindestens so groß wie unter jeder anderen Strategie, und ist die Strategie auf lange Sicht nicht nahe an A*, ist A* unendlich viel größer. Das gilt, ob das Spiel günstig ist oder nicht.
- Für eine nicht abbrechende Strategie, bei der kein Einsatzmultiplikator null wird, geht das Verhältnis des eigenen Vermögens zu dem unter A* genau dann fast sicher gegen 0, wenn die Summe der bedingten Wachstumsdefizite gegen unendlich divergiert.
- Bei festem n und Ziel, die Wahrscheinlichkeit zu maximieren, nach n Münzwürfen eine Schranke zu erreichen, ist die beschriebene optimale Strategie unabhängig von p, solange p größer als 1/2 ist. A* setzt dagegen bei jedem Wurf den festen Bruchteil p minus q.
- Satz 4: Der Unterschied zwischen der optimalen Wahrscheinlichkeit, das Ziel in n Würfen zu erreichen, und der Wahrscheinlichkeit unter A* geht mit n gleichmäßig über die Ausgangsquote gegen 0.
- Breiman vermutet für die minimale erwartete Zeit bis zu einem festen endlichen Ziel eine Schwelle: unterhalb davon A*, ab dort ein Einsatz, der bei Gewinn das Vermögen genau auf das Ziel hebt.
- Für f kleiner als 1 wird das Kapital bei Bernoulli-Versuchen nie exakt null. Ruin wird neu gedeutet: für jedes s größer als 0 geht die Wahrscheinlichkeit, dass Xn größer als s bleibt, gegen 0. Kapital wird als unendlich teilbar angenommen; das ist in praktischen Anwendungen keine ernste Einschränkung.
- Bellman und Kalaba zeigen, dass f* gleich p minus q den Erwartungswert von log Xn nicht nur unter festen Bruchteilen maximiert, sondern in der Klasse aller Strategien.
- Satz 7: Hängt die Auszahlung Qi nur vom i-ten Versuch ab und gibt es ein fi zwischen 0 und 1 mit positivem E log(1 plus fi Qi), dann gibt es ein fast sicher eindeutiges fi*, das E log(1 plus Fi Qi) maximiert. Für Bernoulli-Versuche mit pi größer als 1/2 ist fi* gleich pi minus qi.
- Breiman: Unter beliebigen Strategien gibt es eine Fixed-Fraction-Strategie, die E log Xn maximiert. Eine feste Quote heißt, dass der Anteil an der Anlage Xn,j nicht von der Periode n abhängt.
- Der Definitionsbereich von G ist der Schnitt des Simplex der Anteile, die sich zu höchstens 1 summieren und nicht negativ sind, mit den Halbräumen, in denen das Vermögen bei jedem Ergebnis positiv bleibt. Gibt es keine positive Wahrscheinlichkeit des Totalverlusts auf einer Anlage, ist der ganze Simplex zulässig.
- Mossin: Die optimalen Strategien für log x und für x hoch γ durch γ, γ ungleich 0, sind feste Bruchteile, und nur für diese Nutzenfunktionen.
- In den Modellen I bis III ist der optimale Betrag in jeder riskanten Chance proportional zu x plus Y, dem Kapital plus dem Barwert des Nichtkapitaleinkommens: z tief i Stern von x gleich (1 minus B) mal v tief i Stern mal (x plus Y).
- Der optimale Mix der riskanten Anlagen ist unabhängig von Vermögen, Nichtkapitaleinkommen, Alter und Ungeduld zu konsumieren. Er hängt nur von den Renditeverteilungen, dem Zinssatz und der Einperioden-Nutzenfunktion des Konsums ab.
- Bei logarithmischem Nutzen ist B gleich 1 minus α, der investierte Anteil von x plus Y also gleich dem Geduldfaktor α, und die Aufteilung dieses Anteils auf die riskanten Titel ist v-Stern. Die Konsumquote ist in jeder Hinsicht unabhängig von den Investitionsmöglichkeiten.
- Ist das Nichtkapitaleinkommen null, ist in jedem der vier Modelle das Verhältnis des riskanten Portfolios zum Gesamtportfolio unabhängig vom Vermögen.
- In Modell IV, negativ-exponentieller Nutzen, ist das Portfolio der produktiven Anlagen auf allen Vermögensstufen nach Mix und Betrag konstant und unabhängig vom Nichtkapitaleinkommen und von der Ungeduld.
- Ohne Kredit und Leerverkauf ist der optimale Betrag in der riskanten Chance nur oberhalb einer positiven Schwelle b tief j proportional zu Kapital plus d. Diese Schwelle hängt von den Verteilungen aller künftigen Perioden ab und wächst mit dem Abstand zum Horizont nach b tief j gleich d plus 2 mal b tief j plus 1, mit b am Horizont gleich null.
- Bei J gleich 11 und d gleich 1.000 ist b tief 1 gleich 1,023 Millionen. Liegt der Horizont zehn Perioden entfernt, ist der optimale Betrag in der riskanten Chance nur dann proportional zu Kapital plus d, wenn das Anfangsvermögen 1 Million Dollar deutlich übersteigt. Darunter, etwa x tief 2 unter 511.000 Dollar, ist die induzierte Nutzenfunktion keine positive lineare Transformation des Endnutzens.
- Ist die absolute Kreditgrenze mindestens d geteilt durch 2, wird die Hälfte von (Kapital minus d) risikofrei gehalten, negativ also Kredit, und die Hälfte von (Kapital plus d) riskant angelegt. Diese Brüche sehen vermögensunabhängig aus, die Zulässigkeit der Grenze hängt aber von den künftigen Verteilungen ab.
- Bei μ gleich null ist vollständige Myopie, und damit ein von künftigen Verteilungen freier fester Anteil, in den Fällen mit Margin-Schranke und mit Solvenzschranke optimal, bei einer absoluten Kreditobergrenze dagegen nicht.
- Ein konstant rebalanciertes Portfolio stellt das Vermögen an jedem Handelstag auf dieselben Anteile der verfügbaren Assets zurück. Alles in ein einzelnes Asset zu legen und zu halten ist ein Spezialfall.
- Sind die Marktrenditen von Tag zu Tag unabhängig und identisch verteilt, maximiert ein konstant rebalanciertes Portfolio den erwarteten Nutzen für eine weite Klasse von Nutzenfunktionen, einschließlich der Log-Nutzenfunktion.
- Die Turnpike-Theorie findet eine noch breitere Klasse von Nutzenfunktionen, für die konstantes Rebalancing optimal wird, wenn der Anlagehorizont gegen unendlich geht, wegen ihres Verhaltens bei großem Vermögen (Huberman und Ross 1983, Cox und Huang 1992).
- Das optimale konstant rebalancierte Portfolio hängt von der zugrunde liegenden Verteilung ab, die in der Praxis unbekannt ist. Das für die tatsächliche Marktfolge im Nachhinein berechnete beste konstant rebalancierte Portfolio ist ein Weg, mit diesem Mangel an Information umzugehen.
- Eine Fixed-Fraction-Strategie setzt in jeder Runde denselben Bruch γ_k des Kapitals auf Situation k. Die Strategie γ* ist diejenige, die E(log F_m) maximiert.
- Zulässig sind nichtnegative Brüche mit Summe höchstens 1. Anders als bei Breiman wird kein sicherer Einsatz mitgeführt, der die Summe der Brüche auf 1 zwingt.
- Der Verlust übersteigt den Einsatz nicht, also X_k ≥ −1, und E des Betrags von X_k ist endlich. Das ist die einzige Einschränkung an die Zufallsvariablen und umfasst eine deutlich größere Klasse als Breimans diskrete Variablen.
- Short-Verkäufe und Warenterminkontrakte lassen sich einbeziehen, weil die Haftung real durch das Gesamtvermögen begrenzt ist und der Ausdruck Betrag des Einsatzes entsprechend weit gelesen wird.
- Der Spieler kann wiederholt reinvestieren und die Anteile ändern. Der Vektor der Brüche in Runde m darf Borel-messbar von allen bisherigen Ausgängen abhängen.
- Die wiederholten Einheitswetten auf dieselbe Situation sind unabhängig und jeweils verteilt wie X_k.
- φ ist konkav. Liegt die Summe der Brüche unter 1, existiert die partielle Ableitung nach γ_i und ist gleich E(X_i / (1 + γ · X)).
- Die Kelly-Breiman-Strategie wiederholt in jeder Periode denselben Bruchvektor γ*, der E(log F_m) maximiert.
- φ ist dort stetig, wo es endlich ist, und nimmt auf der zulässigen Menge ein Maximum an. Eine auf endlich viele Dezimalen gerundete Näherung von γ* liegt deshalb nahe an der optimalen Leistung.
- Es gibt stets ein optimales γ*. Ein Spiel, bei dem jeder etwas größere Einsatz besser wäre und der Volleinsatz zugleich am schlechtesten, tritt nicht auf.
- Auf eine einzelne uniforme Variable auf dem Intervall von −1 bis b wird für kein b das ganze Vermögen gesetzt. Auf zwei unabhängige Kopien wird das ganze Vermögen gesetzt, sobald b groß genug ist.
- Ist die Summe der optimalen Brüche gleich 1, bleibt F_n/F* nur dann ein Martingal mit Erwartung 1, wenn auch die Vergleichsstrategie in jeder Periode voll investiert ist.
- Ist die Rendite das Produkt aus einem zeitlichen Mittelpfad αi(t) und einem unabhängigen Fehler, ist die log-optimale Strategie proportional. Ist αi zeitlich konstant, ist sie ein fester, zeitunabhängiger Anteil und heißt Kelly-Strategie.
- Variiert der Mittelpfad mit der Zeit, wird der feste log-optimale Anteil durch den Kehrwert von αi(t) skaliert und bei 1 gekappt.
- Wie jede Regel mit festem Anteil erreicht die Kelly-Strategie das Vermögen null nicht.
- Die extreme Sicherheitsstrategie, alles in Cash, ist ebenfalls eine feste Anteilsstrategie.
- Kelly-Strategie und Cash-Strategie sind feste Anteilsstrategien. Ihre Konvexkombination, Fractional Kelly, ist ebenfalls festanteilig.
- Strategien auf der Effizienzgrenze abseits dieser beiden Punkte sind typischerweise nicht festanteilig, sondern hängen vom aktuellen Vermögen oder von der Zeit ab.
- Im Pferdevergleich werden neben Kelly und Half Kelly feste Brüche von 1, 5 und 10 Prozent gesetzt, verteilt im Verhältnis 0,1, 0,3, 0,3, 0,2 und 0,1. Diese festen Brüche sind keine Fractional-Kelly-Strategien.
- Bei Startvermögen 1.000 und 700 Perioden betragen die Medianvermögen 17.497 Dollar für Kelly, 8.670 für Half Kelly, 2.394 für 1 Prozent, 10.464 für 5 Prozent und 1.176 für 10 Prozent. Der Median wird verwendet, weil das Vermögen näherungsweise lognormal ist.
- Constant-Proportions-Strategien sind selbstfinanzierend, weil der Portfoliowert nach dem Rebalancing gleich dem Wert des alten Portfolios zu den neuen Preisen ist.
- Leerverkäufe sind ausgeschlossen: Alle Stückzahlen im Portfolio sind nichtnegativ.
- Die Wachstumsrate hängt nicht vom Anfangsportfolio ab, solange es positiv ist und dasselbe λ verwendet wird. Zwei solche Strategien wachsen exponentiell gleich schnell.
- Fixed-Mix verallgemeinert Constant Proportions. Eine Matrix mit strikt positiven Einträgen und Spaltensumme eins verschiebt in jeder Periode den festen Anteil Akj der j-ten Position in die k-te. Constant Proportions ist der Spezialfall, in dem der Anteil nicht von der Herkunftsposition abhängt.
- Jede Fixed-Mix-Strategie ist selbstfinanzierend. Im deterministischen Fall konvergiert das zugehörige Portfolio stets gegen einen stationären Zustand; das folgt aus Resultaten über positive Matrizen.
- Im Münzwurfbeispiel erzeugt jede feste Mischung beider Assets eine höhere Wachstumsrate als das Halten nur eines Assets. Anteile nahe 100:0 oder 0:100 bleiben negativ, liegen aber über der Rate der Einzelassets.
- Für isoelastischen Periodennutzen ist die optimale Portfolioentscheidung unabhängig vom aktuellen Vermögen und von allen Konsum-Spar-Entscheidungen: In jeder Periode wird ein fester Anteil des aktuellen Vermögens angelegt.
- Bei logarithmischem Nutzen zerfällt die Entscheidung in zwei unabhängige Teile. Das Ramsey-Sparproblem ist von der Portfolioauswahl über die Lebenszeit getrennt.
- Im Binomialbeispiel hält die Strategie 50 Prozent des Vermögens in jedem der beiden Titel und setzt dieses Verhältnis jede Periode zurück. Kosten fallen nur auf dem riskanten Titel an.
- Das Wachstumsresultat hängt entscheidend davon ab, dass auf eine beliebige feste Mischung rebalanciert wird. Jede solche Mischung legt fest, welche relativen Größen der Einzelrenditen aus der Volatilität realisiert werden.
- Wird der Kelly-Bruchteil gesenkt, fließt ein größerer Teil in die risikolose Kasse. Wachstum wird gegen mehr Sicherheit getauscht.
- Bei isoelastischem Grenznutzen U′(C) = C^{γ−1} mit γ < 1, einschließlich des Logarithmus als Grenzfall γ gegen null, ist die optimale Portfolioquote w* in jeder Stufe unabhängig vom Vermögen und von allen Konsum-Spar-Entscheidungen.
- Der optimale Konsum im Modell ohne Vermächtnis ist ein Bruchteil des Periodenanfangsvermögens. Der Bruchteil hängt vom subjektiven Diskontfaktor, vom risikofreien Satz, von der Verteilung der riskanten Rendite und vom Index der relativen Risikoaversion ab.
- Beim Logarithmus hängt die Konsumquote nur vom subjektiven Diskontfaktor ab. Im Abschnitt vor dem Ende gilt C* = (1+ρ)/(2+ρ) mal dem Vermögen, und die riskante Quote ist unabhängig vom Vermögen.
- Bei Hakansson wird ein fester Bruchteil von Anfangsvermögen plus kapitalisiertem künftigem Einkommen konsumiert, und feste Anteile derselben Größe werden in die riskanten Assets gelegt. Diese Assetanteile sind unabhängig von Zeit, Vermögen, Einkommen und Ungeduld. Beim Logarithmus hängt die Konsumquote allein vom Ungeduldsfaktor ab.
- Für Potenz- und Log-Nutzen zerlegt sich der erwartete Nutzen des Endvermögens, weil Endvermögen gleich Anfangsvermögen mal Rendite ist. Bei exponentiellem Nutzen mit konstanter absoluter Risikoaversion gibt es diese Zerlegung nicht.
- Sind die Renditen unabhängig, aber nicht identisch verteilt, bleibt der Konsum bei konstanter relativer Risikoaversion proportional zum Vermögen. Die Assetanteile zur Zeit t hängen nur vom Kapitalmarkt zur Zeit t ab. Die Konsumquote zur Zeit t verlangt die Lösung aller künftigen Konsum- und Portfolioprobleme.
- Im multiplikativen Modell ist die Konsumneigung bei gegebener Ungeduld und gegebener Restlebensdauer für alle Mitglieder der Familie gleich und unabhängig von den Anlagegelegenheiten. Im unendlichen Horizont wird jede Periode ein konstanter Vermögensbruchteil konsumiert, während sich die Portfolioauswahl über die Zeit ändert.
- Das optimale Portfolio braucht weder vergangene noch künftige realisierte Ergebnisse. Vergangene Ergebnisse beeinflussen den heutigen Konsum nur, indem sie das verfügbare Vermögen festlegen.
- Das Kelly-Kriterium für ein günstiges Doppel-oder-nichts-Spiel mit festem Vermögensbruchteil je Periode ist gleich der Maximierung des erwarteten Logarithmus des Vermögens.
- Dieselbe feste Quote in jeder Runde hat eine streng höhere erwartete Wachstumsrate als eine von Runde zu Runde wechselnde Quote mit demselben Durchschnitt. Das folgt aus der strengen Konkavität des Logarithmus. Gleichheit gilt nur, wenn alle Quoten gleich dem Durchschnitt sind.
- Jeder solche Durchschnittsbruch lässt sich als ein Vielfaches c des Kelly-Bruchs schreiben.
- Bei einem identisch verteilten Prozess und einer myopischen Politik aus logarithmischem oder negativem Potenznutzen ist das Ergebnis eine feste Bruchteilstrategie. Anteiliges Kelly umfasst alle diese Politiken.
- Der absolute Einsatzbetrag des E-log-Wetters steigt monoton mit dem Vermögen.
- Anteiliges Kelly mischt den Kelly-Einsatz mit Cash. Halbes Kelly und Viertel-Kelly sind bei lognormalen Renditen die festen Bruchteile zu Delta gleich −1 und Delta gleich −3.
- Die wachstumsoptimale Strategie ist linear und proportional zum Periodenanfangsvermögen. Beide Eigenschaften teilt nur eine kleine Familie von Modellen.
- Bei isoelastischem Endnutzen und unabhängigen Renditen ist die optimale Politik myopisch und proportional: der Betrag in jeder Anlage ist eine Konstante mal dem aktuellen Vermögen (Mossin 1968).
- Anteiliges Kelly ist eine stationäre Mischung aus Cash und dem wachstumsoptimalen Portfolio. In einer stationären Umgebung fällt das Wachstum und steigt die Sicherheit, wenn der riskante Anteil sinkt. Diese Tausche sind leicht berechenbar, maximieren die Sicherheit bei vorgegebenem Mindestwachstum aber im Allgemeinen nicht.
- Bei Potenz-Konsumnutzen sind optimaler Konsum und optimale Anlage proportional zum Vermögen plus dem Barwert des Arbeitseinkommens, nicht zum Vermögen allein. Diese Summe heißt permanentes Einkommen. Bei logarithmischem Konsum wird das investierte Geld wachstumsoptimal angelegt.
- Im Normalfall wird ein konstanter Anteil p des Vermögens in eine einzelne lognormal verteilte Aktie gelegt und der Rest in ein risikoloses Papier mit stetig verzinstem konstantem Satz i.
- Der Aktienanteil, der die Wahrscheinlichkeit maximiert, die Zielwachstumsrate zu übertreffen, maximiert (E[log Rp] minus log r) geteilt durch die Wurzel aus Var[log Rp] und hängt nicht von T ab.
- Äquivalent wird für Portfolios mit E[log Rp] > log r die Größe (1/2) mal (E[log Rp] minus log r) zum Quadrat geteilt durch Var[log Rp] maximiert.
- Für die geometrische Brownsche Bewegung mit m = 15 Prozent, v = 30 Prozent und i = 7 Prozent ist der wachstumsoptimale Anteil (m minus i) geteilt durch v² gleich 89 Prozent; der Decay-Rate-Anteil zum Ziel 8 Prozent ist 47 Prozent.
- Zum Ziel 7,01 Prozent, einen Basispunkt über dem risikolosen Satz, beträgt der Decay-Rate-Anteil nur 5 Prozent; zum Ziel 10,6 Prozent fällt er mit dem Kelly-Anteil von 89 Prozent zusammen.
- Die empirische Schätzung verwendet fortlaufend rebalancierte konstante Gewichte: Die Portfoliorendite ist die gewichtete Summe der Einzelrenditen, und die Gewichte summieren sich zu 1.
- Ein fester Prozentsatz des Vermögens in Treasury Bills ist wie jede andere riskante Anlage, weil Treasury Bills kein Papier mit konstantem risikolosem Satz sind.
- Im wiederholten Wetten wird in jeder Runde ein fester Bruchteil p des angesammelten Vermögens gesetzt: Die Bruttorendite ist 1 plus p mit Wahrscheinlichkeit π größer als 1/2 und 1 minus p mit Wahrscheinlichkeit 1 minus π.
- Bei 500 Dollar Anfangsvermögen und p = 5 Prozent werden in der ersten Runde 25 Dollar gewonnen oder verloren; nach einem Gewinn steht die nächste Runde über 26,25 Dollar, nach einem Verlust über 23,75 Dollar.
- Dasselbe Schema entspricht einem binomialen Aktienportfolio im Wert von anfangs 500 Dollar, das in jeder Periode plus oder minus 5 Prozent rendiert.
- Das Vermögen nach T Runden ist das Produkt der Bruttorenditen mal dem Anfangsvermögen; mehr als das Anfangsvermögen kann nicht verloren werden.
- Bei der illustrativen Gewinnwahrscheinlichkeit 0,60, also einem Vorteil von 20 Prozentpunkten, ist der wachstumsoptimale Bruchteil 20 Prozent des Vermögens.
- Gegen ein Ziel von 1 Prozent je Wette ist der Bruchteil 14,1 Prozent sicherer als 20 Prozent und auch sicherer als 8 Prozent; zulässig, damit die Fehlwahrscheinlichkeit asymptotisch gegen null fällt, sind näherungsweise 5,9 bis 33,6 Prozent.
- Gegen das niedrigere Ziel 0,1 Prozent je Wette sinkt der optimale Bruchteil auf 4,5 Prozent, bei einem zulässigen Bereich von näherungsweise 0,507 bis 38,5 Prozent.
- Tabelle 3: Zum Ziel 2,01 Prozent ist der Einsatz 20 Prozent, zum Ziel 1 Prozent 14,1 Prozent, zum Ziel 0,5 Prozent 10 Prozent und zum Ziel 0,1 Prozent 4,5 Prozent.
- Ein konstantes Wachstum von 1 Prozent je Wette verdoppelt das Geld etwa alle 70 Wetten, weil log 2 geteilt durch 0,01 näherungsweise 70 ist; bei 0,1 Prozent dauert die Verdoppelung etwa 700 Wetten.
- Beim üblichen CRRA-Potenznutzen mit exogenem γ hängt der optimale Bruchteil nicht von der Zahl der Wetten T ab.
- Ein Agent mit exogener relativer Risikoaversion über 3,76 würde den Bruchteil 10,8 Prozent ablehnen, unabhängig von T und vom Anfangsvermögen.
- Mit dem Ziel 0,6 Prozent je Wette nimmt das endogene Kriterium den Bruchteil 10,8 Prozent an; nach 10 000 solcher Wetten ist das Vermögen mit Beinahe-Sicherheit mindestens um den Faktor e hoch (0,006 mal 10 000) vervielfacht, etwa 10 hoch 26.
- Der optimale Bruch des jeweils aktuellen Vermögens ist bei Even-Money-Bernoulli-Versuchen f* = p − q.
- Bei einem Edge von 0, 2, 20, 60, 80 und 98 Prozent betragen die optimalen Einsätze 0, 2, 20, 60, 80 und 98 Prozent des Vermögens.
- Bei einem Edge von 98 Prozent wird 98 Prozent des Vermögens gesetzt; bei längeren Quoten sind die Einsätze niedriger.
- Fractional-Kelly-Strategien mischen den Log-Bruch des Vermögens mit Cash.
- Nach n Versuchen mit S Gewinnen und F Verlusten ist das Kapital X_0 (1 + f)^S (1 − f)^F.
- Für 0 < f < 1 ist die Wahrscheinlichkeit, exakt bei null anzukommen, gleich null; der Ruin im technischen Sinn des Gambler’s-Ruin-Problems tritt nicht ein.
- Ruin wird danach neu gefasst: für jedes noch so kleine positive ε geht die Wahrscheinlichkeit, dass das Kapital unter ε liegt, gegen 1. In diesem Sinn ist Ruin möglich.
- g(f) hat auf [0, 1) ein eindeutiges Maximum bei f* = p − q, mit g(f*) = p log p + q log q + log 2 > 0.
- Es gibt genau ein fc mit 0 < f* < fc < 1 und g(fc) = 0. Für 0 < f < fc wächst das Kapital fast sicher ins Unendliche, für f > fc fällt es fast sicher gegen null, und bei f = fc schwankt es fast sicher zwischen null und unendlich.
- Die Aussage, das Kapital kehre bei f = fc zum Start zurück, wird von diesem Oszillationssatz widerlegt.
- Ein kleinerer Bruch als f* wächst ebenfalls fast sicher ins Unendliche, nur langsamer; dasselbe gilt zwischen f* und fc.
- Ändern sich die Erfolgswahrscheinlichkeiten von Versuch zu Versuch, maximiert auf jedem Versuch der Bruch p_i − q_i den erwarteten Logarithmus.
- Kapital wird als unendlich teilbar angenommen. Mit einem Mindesteinsatz ist Ruin im üblichen Sinn immer möglich, bei kleinem Mindesteinsatz relativ zum Startkapital aber vernachlässigbar.
- Im stetigen Grenzfall ist g∞(f) exakt parabolisch, g∞(f) = r + f(m − r) − s² f²/2, und f muss nicht mehr zwischen 0 und 1 liegen.
- Der Vergleich fester Brüche läuft über c mit f = c f*. Bei r = 0 ist das relative Wachstum c(2 − c), das relative Risiko c und die relative Zeit bis zum selben erwarteten Gesamtzuwachs 1/(c(2 − c)) für 0 < c < 2.
- Die relative Spannweite um einen gegebenen erwarteten Zuwachs ist 1/(2 − c). Selbst ein sehr kleines c kann diese Spannweite nicht unter die Hälfte drücken.
- Wer der Politik f folgt, muss den Bestand im Ideal stetig nachführen und in der Praxis in winzigen Schritten bei jeder kleinen Änderung von V; dieselbe Idealisierung steht in der Optionstheorie und verhindert die praktische Anwendung nicht.
- Jede beschränkte Zufallsvariable mit demselben Mittel m und derselben Varianz s² führt auf dieselbe stetige Wachstumsfunktion.
- Das absolute Maximum, das ein Trader auf einen einzelnen Trade riskieren darf, sind zwei Prozent des Kontoguthabens.
- Bei 30.000 Dollar auf dem Konto sind höchstens 600 Dollar je Trade erlaubt, bei 10.000 Dollar höchstens 200 Dollar.
- Weniger als diese zwei Prozent zu riskieren ist erlaubt, mehr nie.
- Ein akzeptables Geschäftsrisiko hängt zuerst von der Kontogröße ab, außerdem von der Handelsmethode und der Schmerztoleranz; einen Standard-Dollarbetrag gibt es nicht.
- Das Prozent-Risiko-Modell gibt allen Trades dasselbe Risiko und erlaubt ein stetiges Portfoliowachstum. Tharp empfiehlt es als bestes Modell für langfristige Trendfolger.
- Es gibt ein Mindestmaß an Risiko je Trade. Manche Trades werden abgelehnt, weil sie zu riskant sind. Das kann ein Nachteil sein.
- Jede Positionsgröße, die auf dem eigenen Eigenkapital beruht, ist eine Antimartingale-Strategie. Die Größe steigt nach Gewinnen.
- Das Risiko als Prozentsatz des Kapitals auf dem Konto zu bestimmen ist die einfachste und empfohlene Form.
- In die Positionsgröße gehen der Wert der Schwankungseinheiten dieses Marktes, der Abstand von Einstieg und Stop Loss und der riskierte Prozentsatz des Kontos ein.
- Die Mittel, die man dem Konto zuteilt, hängen vom gehandelten Markt, den Kosten seiner Punkte und den verlangten Margins ab.
- Bei 1 Prozent Risiko je Trade sind 23 Verlusttrades in Folge möglich, bis der Drawdown 20,6 Prozent erreicht.
- Bei 2 Prozent ist diese Marke nach 12 Trades erreicht, bei 5 Prozent überschreiten schon 5 Verlusttrades das gesetzte Limit.
- Weil die Tradegröße proportional zur Equity bleibt, ist es mathematisch unmöglich, das Konto vollständig bankrottgehen zu lassen.
- Das Konto soll trotzdem aktiv geführt und geschlossen werden, bevor diese Lage eintritt.
- Das Exponentialmodell gehört zu den am weitesten verbreiteten, wegen seiner Einfachheit und weil es das Risiko relativ optimal zuteilt.
- Bei niedrigem Kapital ist die Wirkung der Serien auf die Ertragskurve geringer; mit wachsendem Kapital beeinflussen die Trades die Equity Curve stärker.
- Vlad, ein diskretionärer Trader von Devisen, Gold und DAX, setzt das maximale Verlustlimit auf 1,0 Prozent je Tag, 2,5 Prozent je Woche und 10 Prozent je Monat.
- Diese Grenzen haben nach seiner Erklärung einen großen Teil des Stresses genommen, weil kein einzelner Trade und keine Serie von Trades ihn zu Fall bringen können.
- Wer für Hedgefonds mit gehebeltem Kapital handelt, setzt fast sicher andere Prozentsätze. Ein Monatsverlust von 10 Prozent wäre an den meisten Orten, an denen Steenbarger gearbeitet hat, völlig unakzeptabel.
- Drei Monate am unteren Verlustlimit würden verlangen, auf dem verbleibenden Kapital über 40 Prozent zu machen, nur um breakeven zu sein. Das will Steenbarger persönlich nicht.
- Bei einer Trefferquote von 50 Prozent betragen die Chancen auf zwei aufeinanderfolgende Verlusttrades 25 Prozent, auf drei 12,5 Prozent, auf vier 6,25 Prozent und auf fünf etwas über 3 Prozent.
- Setzt man 50 Trades im Jahr, trifft man fast sicher Serien von vier und fünf aufeinanderfolgenden Verlierern.
- Erlaubt man sich, je Trade 10 Prozent des Anfangskapitals zu verlieren, kommt man wahrscheinlich an den Punkt, das verbleibende Geld verdoppeln zu müssen, nur um breakeven zu sein.
- Erlaubt man sich, je Trade nicht mehr als 1 Prozent des Kapitals zu verlieren, beeinträchtigt eine erwartbare Verlustserie Konto und Psyche wahrscheinlich nicht.
- Im Münzbeispiel mit 550 Treffern von 1.000 endet der feste Bruch von 5 Prozent der Bankroll je Wette bei 5.207 Dollar, der feste Satz von 5 Dollar bei 620 Dollar.
- Proportionales Setzen kann ein weit größeres Endvermögen erzeugen. Bei unendlich teilbarer Währung fällt das Vermögen nie auf null. Die Ergebnisse sind deutlich volatiler als beim festen Einsatz.
- Nach einem Gewinn ist das Kapital das Startkapital mal (1 plus f mal w), nach einem Verlust mal (1 minus f mal l), Gleichungen 8.1 und 8.2. Über n Gewinne und m Verluste ist der Gewinnfaktor (1 plus f w) hoch n mal (1 minus f l) hoch m.
- Im stetigen Fall wird je Periode der Bruch f des dann aktuellen Vermögens gesetzt: das neue Kapital ist das alte plus f mal altes Kapital mal dem Erlös g(x), Gleichung 8.7. Nach n Trades ist es das Startkapital mal dem Produkt von (1 plus f mal g), Gleichung 8.8. Die Trades werden dabei als unabhängig und identisch verteilt vorausgesetzt.
- Bei einem festen Vermögensbruch lässt ein Verlust, auf den ein Gewinn folgt, das Kapital hinter dem Ausgang zurück.
- Abbildung 8.3: dieselbe Edge von 55 Prozent, drei weitere Versuche, die Endvermögen streuen wild, und die Wahl des Bruchs macht einen großen Unterschied.

## Funktionsweise

- Zuerst werden 3 Prozent des verfügbaren Kontosaldos als maximales Kapitalrisiko des Trades berechnet, dann das Kapitalrisiko je Einheit aus objektivem Einstiegspreis und anfänglichem Schutzstop.
- Die maximale Positionsgröße ist dieses maximale Kontorisiko geteilt durch das Kapitalrisiko je Einheit. Die Formel lautet: verfügbares Kapital mal 3 Prozent, geteilt durch das Kapitalrisiko je Einheit.
- Bei 20.000 Dollar verfügbarem Eigenkapital sind 3 Prozent 600 Dollar je Trade und 6 Prozent 1.200 Dollar auf alle offenen Trades.
- Breiman (1961): Bei festem Chancenraum gibt es eine feste Anteilsstrategie, die E log des Vermögens maximiert und nicht von der Zahl der Perioden N abhängt. Das verallgemeinert die Bernoulli-Versuche auf intertemporal unabhängige und stationäre Renditen.
- Der logarithmische Nutzen ist myopisch: die periodenweise Maximierung allein auf Basis des aktuellen Kapitals ist optimal.
- Hakansson: Die optimalen Anlageanteile sind unabhängig von Vermögen, Nichtkapitaleinkommen, Alter und Ungeduld zu konsumieren. Die Mischung hängt nur von der Verteilung der Renditen, dem Zinssatz und der Einperioden-Nutzenfunktion des Konsums ab.
- In jeder Periode werden die Einsätze als Anteile am Vermögen zu Beginn der Periode festgesetzt. Die Summe der Anteile ist 1, und das Vermögen der nächsten Periode ist das aktuelle Vermögen mal der anteiligen Summe der Renditen je Dollar.
- Dieselbe Strategie in allen Perioden bedeutet konstante Anteile. Das Vermögen ist dann das Produkt unabhängiger, identisch verteilter Wachstumsfaktoren.
- Dieselbe wiederholte Aufteilung ist genau für eine Nutzenfamilie optimal, nämlich x hoch γ durch γ mit γ ungleich 0 und log x mit γ gleich 0. Für alle anderen Nutzenfunktionen ist in jeder Zwischenperiode ein anderer Anteilsvektor nötig.
- Die untersuchten Strategien entstehen, indem der Anteil des Anlagekapitals variiert wird, der dem Kelly-Portfolio zugeteilt wird. Gesetzt wird dieser Anteil des Anfangsvermögens und danach des jeweils aktuellen Vermögens an jedem Entscheidungspunkt.
- Riskiert man einen konstanten Prozentsatz des Eigenkapitals, zum Beispiel 1 Prozent, wird jedes 1-R-Risiko gleichgesetzt, auch wenn das R der einzelnen Trades verschieden ist.
- Bei 100.000 Dollar sind 1 Prozent 1.000 Dollar Risiko je Position. Ist 1 R ein Dollar, werden 1.000 Aktien gekauft; ist 1 R 10 Dollar, werden 100 Aktien gekauft. In beiden Fällen bleibt das 1-R-Risiko 1 Prozent des Eigenkapitals.
- Ein Prozent-Risiko-Algorithmus riskiert fortlaufend einen konstanten Prozentsatz des jeweils aktuellen Kontokapitals. Ein 1-R-Risiko ist dann dasselbe, unabhängig vom Zeitpunkt und vom Markt, weil die Positionsgröße immer derselbe Prozentsatz des Eigenkapitals ist, egal wie groß das anfängliche R ist.
- Das Prozent-Risiko-Modell steuert die Größe als Funktion des Worst-Case-Verlusts der Position. Gold bei 380 Dollar, Ausstieg bei 370, Risiko 1.000 Dollar je Kontrakt. Bei 50.000 Dollar Konto und 2,5 Prozent, also 1.250 Dollar zulässigem Risiko, ergeben 1.000 Dollar je Kontrakt 1,25 Kontrakte, gekauft wird einer.
- Dieselbe Rechnung für Short-Mais bei 4,03 Dollar mit Stop bei 4,08 Dollar: 5 Cent mal 5.000 Bushel sind 250 Dollar je Kontrakt. 1.250 geteilt durch 250 ergibt 5 Kontrakte.
- Das Modell ist das erste, das ein 1-R-Risiko für jedes gehandelte Instrument gleich bedeuten lässt.
- Das Risiko steigt, wenn Gewinne das Kapital erhöhen, und sinkt, wenn Verluste das Kapital verringern.
- Nach jedem Verlust wird die Positionsgröße kleiner, weil das Risiko in jedem einzelnen Trade neu an die Equity angepasst wird.
- Anders als beim Martingale, das das Risiko mit den Verlusttrades erhöht, gilt dieses Modell deshalb als Anti-Martingale.
- Es berücksichtigt Gewinnserien: Verluste in einer Verlustserie werden minimiert, Gewinne in einer Gewinnserie maximiert.

## Voraussetzungen

- Die Unabhängigkeit der Anteile vom Vermögen steht unter stochastisch konstanten Skalenerträgen: der doppelte Einsatz bringt die doppelte Rendite. Die gemeinsamen Verteilungen sind bekannt und stationär; die Stationarität lässt sich verallgemeinern, und dieselben Ergebnisse bleiben erhalten.

## Anwendung im Trading


## Regeln und Kriterien

- Eine Unit wird auf 25 Basispunkte des Portfolios gesetzt. Auf 100 Millionen Dollar sind 100 Basispunkte 1 Million Dollar und 25 Basispunkte 250.000 Dollar.
- Eine Unit heißt, dass der Trade 25 Basispunkte verlieren darf, bevor er ausgestoppt wird. Das begrenzt das Downside.
- Bei stärkerer Überzeugung können 75 Basispunkte riskiert werden, eine Unit Size von 3.
- Die Turtles haben eine eigene Methode der Unit Size. Das Buch wählt der Einfachheit halber einen leicht anderen Weg.
- Eine der geprobten Regeln bemisst den Trade so, dass ein fester, kleiner Prozentsatz des Portfoliowerts auf die einzelne Idee riskiert wird.
- Diese Regel wird zusammen mit Ziel und Stop in der Konfrontationsübung wiederholt.
- Der Wiederaufbau nach einem Trauma steigert die Größe erst nach Erfolg von klein auf das normale Risikoniveau.
- Auf jeder neuen Größenstufe wird dieselbe Selbstkontrollübung mitgeführt.
- Bei chaotischem Marktgefühl wird die Größe vorübergehend gesenkt; das Engagement bleibt, und der Druck fällt.
- Ohne Track Take darf die Summe der Anteile als 1 angesetzt werden, weil sich Kapital durch sich aufhebende Wetten zurückhalten lässt. Mit Track Take ist das nicht mehr zulässig. Der nicht gesetzte Anteil beim r-ten Symbol ist br = 1 minus die Summe der a(s|r).
- Bei Bernoulli ist der Einsatz, der in einem Spiel mit zwei gleich wahrscheinlichen Ausgängen keinen erwarteten Verlust erzeugt, das Produkt aus Vermögen und möglichem Gewinn geteilt durch ihre Summe, und stets kleiner als der Gewinn. Die Unklugheit wächst mit dem ausgesetzten Vermögensteil.
- Bei wiederholten unabhängigen Versuchen einer zweiwertigen Zufallsvariablen und ebenso bei einer lognormalen Diffusion wird jede zulässige Strategie von einer konstanten Fractional-Kelly-Quote dominiert, deren c zwischen 0 und 1 liegt: die Wachstumsrate ist nicht niedriger, die Varianz der Wachstumsrate nicht höher.
- Eine einperiodige Nutzenfunktion wählt eine konstante Quote c mal Kelly. Liegt c über 1, liegt diese Quote nicht auf der effizienten Grenze des Zinseszinswachstums.
- Liegt der logische Stop so, dass mehr als zwei Prozent des Eigenkapitals im Risiko wären, wird der Trade ausgelassen.
- Bei kleinem Konto weniger Aktien, billigere Futures oder Minikontrakte handeln, damit der Verlust innerhalb der zwei Prozent bleibt.
- Verliert man auch nur einen Dollar mehr als das festgelegte Geschäftsrisiko, einschließlich Kommissionen und Slippage, gilt man als Verlierer.
- Der Abstand vom Einstieg zum Schutzstop, multipliziert mit der Positionsgröße, darf nie mehr als 2 Prozent des Kontokapitals betragen.
- Wie attraktiv der Trade auch wirkt: er wird ausgelassen, wenn er mehr als 2 Prozent des Kontos riskieren würde.
- Die 2-Prozent-Regel verbietet, auf einen einzelnen Trade mehr als 2 Prozent des Kontokapitals zu riskieren. Das ist nicht die Positionsgröße, sondern der Betrag, der zwischen Einstieg und Stop auf dem Spiel steht.
- Das Kontokapital wird am ersten Tag jedes Monats gemessen. Aus 100.000 Dollar werden 2.000 Dollar Risiko je Trade. Steigt das Kapital auf 105.000 Dollar, sind es im nächsten Monat 2.100 Dollar. Fällt es auf 95.000 Dollar, sind es 1.900 Dollar. Die Regel koppelt die Größe an Kapital und Leistung.
- Die 2 Prozent gelten nur für das Handelskonto, nicht für Ersparnisse, Hauseigenkapital, das Altersvorsorgekonto oder einen Christmas Club. Getrennte Konten für Aktien, Futures und Optionen werden getrennt gerechnet.
- 2 Prozent sind die Obergrenze, nicht das Ziel. Gute Trader bleiben deutlich darunter. Ein Hedgefonds-Manager riskierte nie mehr als 0,5 Prozent und wollte sich beibringen, 1 Prozent zu riskieren. Wer sich eines Trades besonders sicher ist, darf den Satz nicht anheben.
- In einem Schulkonto von 40.000 Dollar war das maximale Risiko je Trade 1 Prozent, also 400 Dollar.
- Mit wachsendem Konto kann die genutzte Fraktion unter der Obergrenze variieren: etwa ein Drittel des Maximums für normale Trades, zwei Drittel für besonders starke und der volle Betrag für außergewöhnliche. Das Maximum selbst bleibt die Grenze.
- Das Gesamtrisiko hängt von der Stopgröße und vom Erwartungswert ab. Die meisten langfristigen Trendfolger nutzen weite Trailing Stops, ein Mehrfaches der durchschnittlichen Tagesspanne, verdienen in 40 bis 50 Prozent der Fälle und haben ein Verhältnis von Gewinn zu Risiko von 2,0 bis 2,5. Liegt das eigene System außerhalb dieser Bereiche, sind die Prozentsätze selbst zu bestimmen.
- Wer fremdes Geld handelt, sollte je Position weniger als 1 Prozent riskieren. Mit eigenem Geld ist alles unter 3 Prozent wahrscheinlich in Ordnung. Wer über 3 Prozent riskiert, ist ein Gunslinger und muss das gesuchte Verhältnis von Risiko zu Gewinn verstehen.
- Stops, die kleiner sind als die Tagesspanne, brauchen Richtwerte von etwa der Hälfte der genannten Prozentsätze oder weniger. Liegen Zuverlässigkeit über 50 Prozent und das Verhältnis von Gewinn zu Risiko bei 3 oder besser, kann ein höherer Prozentsatz ziemlich sicher riskiert werden.
- Mit einer Million Dollar und 1 Prozent Risiko entsprechen die Einsatzgrößen dem Handel eines Kontos von 100.000 Dollar mit 10 Prozent Risiko. Der Text folgert, dass man dieses System wohl nicht handeln sollte, ohne mindestens 100.000 Dollar zu haben.
- Bei 10.000 Dollar und den genannten klassischen 2 Prozent stehen im ersten Trade 200 Dollar im Risiko; begonnen werden soll konservativ bei 1 Prozent und erst bei Vertrauen in die eigenen Trades erhöht werden.
- Zusätzlich wird das Risiko je Monat auf etwa 6 Prozent des Portfolios begrenzt, im Beispiel höchstens drei gleichzeitige Trades zu je 200 Dollar Risiko.
- Die Max Heat dieser Methode ist ein Prozentsatz des aktuellen Saldos, nicht der Ersteinlage; die verbleibende Heat ist diese Max Heat abzüglich des Risikos aller offenen Trades, das feste Risiko ist ein Prozentsatz des aktuellen Saldos, und die Zahl der noch möglichen Positionen ist die verbleibende Heat geteilt durch das feste Risiko.
- Bei 10.000 Dollar, 6 Prozent Max Heat gleich 600 Dollar und 1,5 Prozent festem Risiko gleich 150 Dollar sind höchstens vier Positionen offen.
- Die Profit-Risk-Methode ist eine genannte Alternative: sie startet wie Fixed Fractional und riskiert mehr, sobald mehr gewonnen wurde.
- Der Autor nutzt diese Methode, weil sie statistisch zu seiner Performance passt; ihr Problem ist, dass dabei viel Geld zugleich in Trades und auf zentralen Börsen liegen kann.

## Risiken und Grenzen

- Wer diese Grenzen überschreitet, stellt die Erfolgschancen gegen sich und führt das Tradinggeschäft nicht verantwortungsvoll.
- Begrenztes Kapitalrisiko auf einen einzelnen Trade garantiert keinen Erfolg, gibt aber die Möglichkeit zum Erfolg.
- Die Minimax-Regel der Spieltheorie trifft unter festen Bruchteilen keine wünschenswerte Unterscheidung: für unendlich viele Versuche behandelt sie alle f oberhalb fc als gleich und alle f unterhalb fc als gleich und wählt die zweite Klasse; bei festem n bevorzugt sie kleinere f.
- Ist der Nutzen nach oben beschränkt und bei Vermögen null endlich, kann keine uniforme, also in der Quote feste Strategie optimal sein. Das Optimum ist nichtuniform, gewöhnlich riskanter als die Strategie des geometrischen Mittels bei niedrigem Vermögen und weniger riskant bei hohem Vermögen.
- Bei Nutzen minus e hoch minus bX ist der optimale riskante Betrag ein festes Z* in Dollar und kein fester Anteil des Vermögens. Der Anteil fällt deshalb, wenn das Vermögen steigt.
- Unendlich viele Mischungen aus der geometrischen Strategie und einer schlechteren uniformen Strategie, mit hinreichend kleinem positivem Gewicht auf der geometrischen Strategie, sind für großes T nahezu gleich gut, wenn der Nutzen auf den nichtnegativen Zahlen beschränkt ist.
- Ist das Kapital unendlich teilbar und wird nicht gehebelt, kann der Kelly-Wetter nicht bankrottgehen, weil nie das gesamte Vermögen gesetzt wird, außer die Wahrscheinlichkeit irgendeines Verlusts ist null und die Gewinnwahrscheinlichkeit ist positiv.
- Ist das Kapital diskret, werden die Kelly-Einsätze abgerundet, um Überwetten zu vermeiden. Mindestens eine Einheit bleibt ungesetzt. Im schlechtesten Fall bleibt eine Einheit, dann endet das Wetten. Weil anteiliges Kelly weniger setzt, gilt dasselbe für alle solchen Strategien.
- Bei gehebelten Wetten, also bei Einsätzen über das eigene Vermögen hinaus mit geliehenem Geld, kann der Investor mehr als das Anfangsvermögen verlieren und bankrottgehen.
- Beim Münzwurf liegt der Wetter bei jeder festen Bruchteilstrategie zurück, sobald die Zahl der Gewinne gleich der Zahl der Verluste ist.
- Ein Trader, der das Risiko auf 3 Prozent des Eigenkapitals begrenzt, konnte den Yen-Trade nicht nehmen. Sein Konto hatte 100.000 Dollar, das Exposure lag über der Grenze. Er hatte keinen profitablen Monat, während der Trader mit einem Kontrakt je 50.000 Dollar den größten Monatsgewinn der Firmengeschichte machte, 20 Prozent. Umgekehrt hätte derselbe Trade gegen ihn ein großer Verlust sein können.
- Auf einem Konto von 30.000 Dollar, das vielleicht drei Maiskontrakte, einen S&P und einen Bond handeln könnte, können das Prozent-Risiko-Modell und das Prozent-Volatilitätsmodell S&P und Bond ablehnen.
- Das Modell eine Einheit je festem Geldbetrag lehnt S&P und Bond auf diesem Konto nicht ab.
- Das am Stop riskierte Geld ist nicht das tatsächliche Risiko. Gallacher hält die Exposure für ungleich: 3 Prozent Risiko können je nach Lage des Stops eine oder 30 Einheiten sein.
- Den Einsatz nach jedem Verlust zu verdoppeln, bis ein Gewinn kommt, beendet viele Läufe mit einer Einheit Gewinn und verliert irgendwann die ganze Bankroll. Die Erwartung bleibt, es entsteht eine große Schiefe: Häufigkeit der Gewinne gegen Größe der Verluste. Der Einsatz in Prozent der Bankroll wächst im Verlust und ist damit riskanter als Kelly.

## Beispiele

- Im Zahlenbeispiel bleibt der optimale riskante Betrag auf allen tabellierten Kapitalstufen bei 79.502 Dollar, während die Kreditvergabe von minus 102.488 Dollar am unteren Rand bis 862.597 Dollar bei einem Kapital von 1.000.000 Dollar steigt.
- Beim Blackjack mit etwa 2 Prozent gewichtetem Vorteil ist der optimale Einsatz ebenfalls 2 Prozent des Vermögens. Professionelle Teams nutzen oft einen Kelly-Bruchteil zwischen 0,2 und 0,8.
- Die Größe des optimalen Einsatzes reicht über die Anwendungen von über der Hälfte bis zu weniger als einem Millionstel des Vermögens. Bei günstigen Lottozahlen ist der Kelly-Einsatz extrem klein. Oft braucht es ein siebenstelliges Anfangsvermögen, um den Kauf eines einzelnen 1-Dollar-Tickets zu rechtfertigen.
- Bei p = 0,53 ist f* = 0,06 und fc etwa 0,1197. Oberhalb von etwa 12 Prozent treiben die Schwankungen das Kapital unausweichlich gegen null, auch wenn der Pfad zwischendurch schneller gewinnt. g(0,06) = 0,001801, die erwartete Verdopplungszeit liegt bei etwa 385 Versuchen.
- Abbildung 6-3 setzt im Murmelspiel konstant 1,0, 1,5 und 2,0 Prozent des aktuellen Eigenkapitals je Trade. Über 60 Versuche bei 1,0 Prozent lag die Rendite bei 40,1 Prozent und der Peak-to-Trough-Drawdown bei 12,3 Prozent.
- Dieselbe konstante 1,0 Prozent gegen den Erwartungswert gesetzt führen dazu, dass man in 64 Prozent der Fälle richtig liegt und trotzdem 37 Prozent des Startkapitals verliert.
- Im 60-Prozent-Spiel mit 100 Dollar ist ein Einsatz von 100 Prozent des Stake zu groß: Eine schwarze Murmel, Wahrscheinlichkeit 40 Prozent, löscht das Konto im ersten Zug. Ein fester Anteil von 50 Prozent je Zug lässt nach drei Verlusten in Folge nur 12,50 Dollar übrig.
- Dieselbe 55/21-Tage-Breakout-Prüfung mit Risiko als Prozentsatz des Eigenkapitals, Start wieder eine Million Dollar: Das beste Verhältnis von Gewinn zu Risiko liegt bei etwa 25 Prozent Risiko je Position, verlangt aber einen Drawdown von 84 Prozent. Margin Calls, zu aktuellen und nicht historisch genauen Sätzen, beginnen bei 10 Prozent Risiko.
- IBM bei etwa 141 Dollar, Konto 50.000 Dollar, Ausstieg bei 137 Dollar, also 4 Dollar je Aktie. 2,5 Prozent sind 1.250 Dollar, geteilt durch 4 sind 312,5 Aktien. 312 Aktien zu 141 Dollar kosten 43.992 Dollar, über 80 Prozent des Kontos, und das geht nur zweimal, ohne den beleihbaren Wert zu überschreiten.
- Wäre der Stop nur 1 Dollar, auf 140 Dollar, ergäbe das Modell 1.250 Aktien. Die kosten 176.250 Dollar und sind selbst bei voller Margin nicht machbar. Das Risiko bleibt trotzdem auf 2,5 Prozent begrenzt, gerechnet aus Kaufkurs und anfänglichem Stop.
- Ein Aktienportfolio von einer Million Dollar, volle Margin, 1 Prozent Risiko: 10.000 Dollar je Position. Die Tabelle zeigt nur fünf Aktien, weil der Dollarwert nahe an das Margin-Limit von 2 Millionen Dollar kommt und es mit Transaktionskosten sogar überschreiten kann. Werden die Stops strikt eingehalten, ist das Portfoliorisiko nur 50.000 Dollar plus Slippage und Kosten.
- Beim Dow-30-Portfolio von Januar 1992 bis Juni 1997, eine Million Dollar, 0,5 Prozent Kosten und denselben 595 Signalen, begrenzt 1 Prozent Risiko die anfängliche Risikoexposure je Aktie auf 10.000 Dollar und sagt nichts über den Aktienwert.
- Dieses 1-Prozent-Risiko brachte 1.840.493 Dollar Gewinn, 20,92 Prozent jährliche zusammengesetzte Rendite und 14,14 Prozent maximalen Drawdown.
- Tabelle 12-5 setzt 10.000 Dollar Risiko so um: ATT bei 61,625 Dollar, Stop 2 Punkte, 5.000 Aktien, Positionswert 308.125 Dollar.
- Lucent steht in Tabelle 12-5 bei 106,250 Dollar, Stop 3 Punkte, 3.300 Aktien, Positionswert 350.625 Dollar.
- Merck steht in Tabelle 12-5 mit einem Stop von 2,5 Punkten, 4.000 Aktien und einem Positionswert von 499.500 Dollar.
- Long auf CAS bei 10 Dollar mit Stop bei 9 Dollar, also 1 Dollar Verlust je Token: bei 50.000 Dollar Portfolio und 1,5 Prozent festem Risiko, 750 Dollar, dürfen 750 CAS gekauft werden, der Maximalverlust ist 750 Dollar oder 1,5 Prozent.
- Short auf DAB bei 230 Dollar mit Stop bei 240 Dollar, 10 Dollar Risiko je Token und 150 Dollar festem Risiko: 15 Tokens, Einsatz 3.450 Dollar, Steuern ignoriert. Danach Saldo 6.550 Dollar, Max Heat 393 Dollar, verbleibende Heat 243 Dollar, festes Risiko 98,25 Dollar, noch zwei Positionen.
- Long auf CAF bei 15 Dollar mit Stop bei 13 Dollar, 2 Dollar Risiko je Stück und festem Risiko 98,25 Dollar: 49,13 Stück für 736,95 Dollar. Danach Saldo 5.813,05 Dollar, Max Heat 348,78 Dollar, verbleibende Heat 100,53 Dollar nach Abzug von 150 und 98,25 Dollar, festes Risiko 87,20 Dollar, noch eine Position.
- Schließt die erste Position mit 600,95 Dollar Gewinn und fließen 4.050,95 Dollar zurück, steht der Saldo bei 9.864 Dollar, die Max Heat bei 591,84 Dollar, die verbleibende Heat bei 493,59 Dollar nach Abzug der noch offenen 98,25 Dollar, das feste Risiko bei 147,96 Dollar und es bleiben drei Positionen; gerundet wird auf zwei Dezimalstellen.

## Unterschiedliche Quellenpositionen

- Gallacher: ein Konto mit einem Kontrakt und 500 Dollar Risiko ist deutlich weniger riskant als ein Konto mit zwei Kontrakten desselben Rohstoffs und 250 Dollar Risiko je Kontrakt. Tharp nennt diese Aussage wahr.
- Der Stop ist nur der Preis, den der Broker nennen soll, und garantiert ihn nicht. Bei engen Stops empfiehlt Tharp deshalb das Prozent-Volatilitätsmodell.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 172–176 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-013-p172-p176|S. 172–176]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 106–118 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-008-p106-p118|S. 106–118]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 234–246 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-016-p234-p246|S. 234–246]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-002-p020-p039|S. 20–39]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-003-p039-p058|S. 39–58]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-004-p058-p077|S. 58–77]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-005-p077-p096|S. 77–96]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-007-p115-p134|S. 115–134]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-008-p134-p153|S. 134–153]]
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
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-025-p457-p476|S. 457–476]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-026-p476-p495|S. 476–495]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-027-p495-p514|S. 495–514]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-028-p514-p533|S. 514–533]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-029-p533-p552|S. 533–552]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-031-p571-p590|S. 571–590]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 590–609 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-032-p590-p609|S. 590–609]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-036-p666-p685|S. 666–685]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 723–742 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-039-p723-p742|S. 723–742]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 761–780 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-041-p761-p780|S. 761–780]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 818–837 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-044-p818-p837|S. 818–837]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 837–856 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-045-p837-p856|S. 837–856]]
- The New Trading For a Living.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-006-p096-p115|S. 96–115]]
- The New Trading For a Living.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-016-p286-p305|S. 286–305]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 76–92 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-008-p076-p092|S. 76–92]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 343–362 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-019-p343-p362|S. 343–362]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 362–381 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-020-p362-p381|S. 362–381]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 354–373 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-021-p354-p373|S. 354–373]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-012-p144-p163|S. 144–163]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 153–172 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-009-p153-p172|S. 153–172]]

## Verwandte Themen
