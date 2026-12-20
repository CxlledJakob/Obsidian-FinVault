---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/16 - Quantitative & statistische Konzepte/16 - Quantitative & statistische Konzepte|16 - Quantitative & statistische Konzepte]]"
weitere_hauptthemen: []
unterthema: "Statistik"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Schiefe


## Kurzdefinition

- Die Schiefe der Renditen ist ein Eingang der Probabilistic Sharpe Ratio.
- Die Schiefe ist das normierte dritte zentrale Moment S(x) = E[(X − µx) hoch 3 geteilt durch σx hoch 3]; das dritte zentrale Moment misst die Symmetrie von X bezüglich seines Mittelwerts.
- Schiefe betrifft die Symmetrie der Renditeverteilung: Positive Schiefe bedeutet eine größere Varianz der positiven Renditen, negative Schiefe eine größere Varianz der negativen Renditen.
- Schiefe misst die Symmetrie einer Verteilung: Ist der linke Schwanz ausgeprägter, liegt negative Schiefe vor, ist der rechte ausgeprägter, positive Schiefe.
- Eine schiefe Verteilung von Ausgängen hat in einem Extrem eine höhere Wahrscheinlichkeit als im anderen.
- Negative Schiefe des Volatilitätsskews heißt, dass niedrigere Ausübungspreise höhere implizite Volatilitäten tragen. Positive Schiefe heißt, dass höhere Ausübungspreise höhere implizite Volatilitäten tragen. Schiefe null heißt, dass der Skew symmetrisch ist.
- Fishers Momentenschiefe ist S gleich (1 geteilt durch n) mal der Summe von ((ri minus r quer) geteilt durch σP) hoch 3. Eine Normalverteilung hat die Schiefe 0.

## Kernaussagen

- Positive Schiefe erhöht die Probabilistic Sharpe Ratio.
- Die abgebildete Fläche zeigt die Probabilistic Sharpe Ratio in Abhängigkeit von Schiefe und Stichprobenlänge bei Kurtosis 3, beobachteter Sharpe Ratio 1,5 und Benchmark 1,0.
- Wer die Gauß-Verteilung verlässt, weil sie Extremereignisse nicht erfasst, kann mit der Student-t-Verteilung Schiefe und Kurtosis der Renditen abbilden.
- Im zweiten Hypothesentest haben die simulierten Tagesrenditen dieselbe Schiefe wie die beobachteten Futures-Renditen, neben Mittelwert, Standardabweichung und Kurtosis, aber nicht dieselben eingebetteten Korrelationen.
- Performancestatistiken, die Verhältnisse sind, können lang gezogene rechte Schwänze haben. Genannt werden die Sharpe Ratio, das Verhältnis der mittleren Rendite zum Ulcer Index und der Profit Factor.
- Für Statistiken mit solch einem langen rechten Schwanz sind die Verfahren zur Stichprobenverteilung des Mittelwerts nur begrenzt brauchbar. Der Logarithmus des Verhältnisses verkürzt den rechten Schwanz und mildert das.
- Widersprüchliche Schlüsse von Hypothesentest und Konfidenzintervall entstehen, wenn die Stichprobenverteilung nicht symmetrisch, also nach rechts oder links schief ist.
- In der nach links schiefen Abbildung liegt weniger als 5 Prozent des rechten Schwanzes über der mittleren Backtest-Rendite, der Test ist zum Niveau 0,05 signifikant, und die Untergrenze des 90-Prozent-Intervalls liegt unter einer Rendite von null.
- Der Zentrale Grenzwertsatz sichert, dass die Stichprobenverteilung des Mittelwerts bei großer Stichprobe nicht ernsthaft schief ist und mit wachsender Stichprobe zu einer symmetrischen Glocke tendiert.
- Andere Leistungskennzahlen müssen sich nicht so verhalten.
- Ist die Verteilung nicht symmetrisch, können Bootstrap-Verfahren sie schwenken, um den Widerspruch zu mildern; diese Methoden können eigene Probleme haben.
- Weil der Mittelwert sich so verhält, ist die mittlere Rendite eine attraktive Kennzahl für Regeltests.
- Die dritte Auflage führt schiefe Verteilungen für die Volatilitätsmodellierung in Kapitel 3 ein.
- Unter Normalität ist die Stichprobenschiefe asymptotisch normal mit Mittelwert null und Varianz 6/T.
- Die Schiefe ist nach den deskriptiven Statistiken in Tabelle 1.2 weder bei Tages- noch bei Monatsrenditen ein ernstes Problem.
- In R beträgt die Schiefe der prozentualen täglichen einfachen IBM-Renditen 0,06139878, die Teststatistik 2,487093 und der p-Wert 0,01287919.
- In S-Plus beträgt die Schiefe derselben Reihe 0,06141, die Teststatistik 2,487851 und der p-Wert 0,01285177.
- Empirische Renditeverteilungen können neben dicken Rändern auch schief sein; die Student-t wird dafür zu einer schiefen Student-t abgeändert.
- Fernández und Steel (1998) führen Schiefe in jede stetige, unimodale und um null symmetrische Verteilung ein; Lambert und Laurent (2001) wenden das auf die standardisierte Student-t der ARCH-Innovationen an.
- Xi ist der Schiefeparameter, und xi quadrat ist das Verhältnis der Wahrscheinlichkeitsmasse oberhalb zur Masse unterhalb des Modus, also ein Maß der Schiefe.
- Die Parameter rho und omega dieser Dichte hängen von den Freiheitsgraden v größer als 2 und von xi ab.
- Im Paket fGarch stehen die schiefe Student-t, die schiefe Normalverteilung und die schiefe verallgemeinerte Fehlerverteilung als sstd, snorm und sged bereit.
- Die Schiefe der standardisierten Residuen wird zusammen mit Kurtosis und QQ-Plot benutzt, um die Verteilungsannahme eines ARCH-Modells zu prüfen.
- Die Schiefe der täglichen Logpreis-Range von Apple vom 4. Januar 1999 bis 20. November 2007 beträgt 1,3, bei einer Exzess-Kurtosis von 2,13.
- Die Schiefe der täglichen IBM-Logrenditen 1998 beträgt −0,464 bei einem asymptotischen Standardfehler von 0,153.
- Die vom Sprungdiffusionsmodell von Kou implizierten Renditen sind bezüglich null asymmetrisch und zugleich leptokurtisch.
- X = ln(J) folgt einer doppelten Exponentialverteilung mit Dichte (1/(2η)) e^{−|x−κ|/η}, 0 < η < 1, auch Laplace-Verteilung genannt; E(X) = κ.
- X − κ ist mit Wahrscheinlichkeit 0,5 gleich ξ und mit Wahrscheinlichkeit 0,5 gleich −ξ, wobei ξ exponentialverteilt ist mit Mittel η und Varianz η².
- Im numerischen Beispiel ist κ = −0,02, also eine mittlere Sprunggröße von −2 Prozent; die Dichtevergleiche zeigen den linken und den rechten Rand getrennt.
- Der Text schließt aus den Hill-Plots der IBM-Tageslogrenditen, dass der Formparameter für die negativen Extreme größer wirkt und der linke Schwanz schwerer sein kann als der rechte.
- Aktienmarktrenditen sind oft negativ schief, mit einem asymmetrischen linken Tail, der weiter in Richtung negativer Werte reicht.
- Die negative Schiefe von Aktienrenditen erzeugt Tail-Risiko, das zu größeren Verlusten als erwartet führen und die Animal Spirits verschärfen kann.
- Positive Schiefe ist deutlich vorzuziehen, weil Überraschungen dann zugunsten des Anlegers wirken sollten.
- Der Unterschied zwischen Aufwärts- und Abwärtsvolatilität ist besonders problematisch, wenn die Renditen stark schief, also unsymmetrisch, sind.
- Bei Normalverteilungen sind Aufwärts- und Abwärtsvolatilität ungefähr gleich, Finanzmarktrenditen sind aber gewöhnlich nicht normalverteilt.
- Die Sharpe Ratio unterscheidet nicht zwischen Aufwärts- und Abwärtsvolatilität und bestraft beide gleich.
- Die Sortino Ratio nutzt nur die Volatilität unter dem Mittel und verwirft damit die gesamte Information zur Aufwärtsvolatilität und zum rechten Tail, die Gewinnchancen anzeigen kann.
- Für die interne Arbeit bevorzugt der Autor eine schiefeadjustierte Sharpe Ratio, die leicht zu rechnen ist und zusätzliche nützliche Information liefert.
- Linkes Tail-Risiko, also negative Schiefe, ist aus Praktiker-Sicht unerwünscht, weil es große Kapitalverluste, emotionalen Stress und unzeitige Mittelabzüge erzeugen kann.
- Die Schiefe über die gesamte Datenperiode beträgt −1,05 für den ACWI, −0,93 für Absolute Momentum, −0,54 für relatives Momentum und −0,61 für GEM.
- Negative Schiefe ist ein Indikator für linkes Tail Risk.
- Trendfolgemethoden neigen oft zu positiver Schiefe.
- Trendfolgemethoden können negative Schiefe und das zugehörige linke Tail Risk verringern (Rulle 2004).
- Negative Schiefe kann bei Hebel besonders problematisch sein.
- Absolute Momentum kann negative Schiefe verringern oder beseitigen.
- Eine Lognormalverteilung hat dickere Ränder als eine Normalverteilung und passt besser zur Verteilung der Aktienkurse, die einen dicken linken Rand und negative Schiefe haben.
- Aktienrenditen können wegen der beschränkten Haftung nicht unter minus 100 Prozent fallen, weil der Kurs nicht unter null sinkt, können aber deutlich über plus 100 Prozent steigen. Die Verteilung ist deshalb rechtsschief.
- Ohne beschränkte Haftung können Renditen unter minus 100 Prozent fallen, weil Gläubiger auf Vermögen außerhalb des Geschäfts zugreifen können.
- Mittelwert und Standardabweichung erfassen Schiefe und die dicken Ränder nicht vollständig. Für das Abwärtsrisiko kann eine höhere Prämie verlangt werden, für das Aufwärtspotenzial eine niedrigere.
- Die geforderte Rendite einer Biotech-Neugründung mit erheblicher Chance, 100 Prozent zu verlieren, und erheblicher Chance, 200 Prozent zu gewinnen, kann sich von der einer reifen Konsumgüterfirma wie Procter & Gamble unterscheiden, die beide Extreme kaum hat.
- First Solar rentierte 2007 mit 795,2 Prozent. Amazon rentierte 2007 mit 134,8 Prozent und 2000 mit minus 80,2 Prozent.
- Operating Leverage und ein unflexibler Asset Turnover erzeugen zugleich mehr Abwärtsrisiko und mehr Aufwärtspotenzial. Im BIP-Beispiel hat die gehebelte Firma eine höhere Wahrscheinlichkeit niedriger und eine höhere Wahrscheinlichkeit hoher Werte.
- Das Value-at-Risk-Profil von Firma A ähnelt der typischerweise beobachteten fettsschwänzigen, rechtsschiefen Verteilung der Aktienrenditen.
- Fundamentalanalyse deckt die Treiber dieser Verteilungen auf, statt eine Normalverteilung anzunehmen. Renditeverteilungen und die zugehörigen Value-at-Risk-Profile müssen nicht normalverteilt sein.
- Operating Leverage und Asset-Turnover-Risiko können zusammen die Chance großer Renditen und die Chance sehr schlechter Renditen erzeugen. Deshalb erfasst die Standardabweichung nicht alle Aspekte des Risikos.
- Firma A hat durch höheres Margen- und Asset-Turnover-Risiko eine höhere Wahrscheinlichkeit niedriger und hoher Werte als Firma B. Der Vergleich zeigt den Tradeoff zwischen Upside und Downside.
- Die Schiefe misst die Neigung der Renditeverteilung zu positiven oder negativen Ausgängen. Die abgebildete Verteilung einer riskanten Aktie ist positiv schief, weil große positive Renditen wahrscheinlicher sind als große negative.
- Normalverteilungen sind symmetrisch und haben keine Schiefe. Dann genügen erwartete Rendite und Varianz.
- Anleger bevorzugen positiv schiefe Verteilungen gegenüber negativ schiefen und wägen diese Schiefe zusammen mit der erwarteten Rendite gegen Varianz und Kurtosis ab.
- Aktienrenditen sind nicht symmetrisch. Sie haben dicke Ränder und eher extreme positive als extreme negative Werte, weil die Rendite nicht unter minus 100 Prozent liegen kann. Daraus folgt positive Schiefe.
- Bei symmetrischen Verteilungen ist der Unterschied von Aufwärts- und Abwärtsrisiko belanglos, weil beide Seiten gleich sind. Das Mean-Variance-Rahmenwerk gewichtet beide gleich. Bei asymmetrischen Verteilungen können sie auseinanderfallen. Berücksichtigt werden soll nur die nicht diversifizierbare Co-Schiefe.
- Verliererportfolios bieten eher stark schiefe Renditen: die Überschussrenditen stammen von wenigen Aktien mit außerordentlichen Renditen und nicht von beständiger Leistung.
- Diese Portfolios enthalten eher niedrigpreisige Aktien, die für weniger als 5 Dollar gehandelt werden und zudem höhere Transaktionskosten verursachen.
- Multiples wie das Kurs-Gewinn-Verhältnis können nicht kleiner als null sein und sind nach oben unbeschränkt. Ihre Verteilungen sind deshalb zu den positiven Werten schief, die Durchschnitte liegen über den Medianen, und der Median bildet die typische Firma besser ab. Beim Median liegt die Hälfte der Firmen der Gruppe darunter und die Hälfte darüber.
- Im Januar 2011 lag bei US-Firmen der Durchschnitt des Current-KGV bei 49,82 gegen einen Median von 19,50, beim Trailing-KGV bei 38,19 gegen 17,79 und beim Forward-KGV bei 21,40 gegen 16,16. Die Asymmetrie ist in den Schiefewerten festgehalten. Für diese Kennzahlen wurde ein KGV über 200 auf 200 gesetzt.
- Ausreißer mit einem KGV von 500, 2.000 oder 10.000 entstehen auch, wenn der Gewinn auf den Bruchteil eines Cent fällt, und ziehen den Durchschnitt von der Stichprobe weg. Perzentile sind nützlicher als Minimum und Maximum.
- Die Verteilung der PEG-Verhältnisse im Januar 2011 ähnelt der Verteilung der Kurs-Gewinn-Verhältnisse. Der Durchschnitt liegt in beiden Gruppen weit über dem Median: am Gesamtmarkt 6,82 gegen 2,13 bei einer Standardabweichung von 73,21 und 1.914 Firmen, bei Technologiefirmen 4,68 gegen 2,06 bei einer Standardabweichung von 12,8 und 116 Firmen. Das PEG ist bei 10 gedeckelt. Quelle Value Line.
- Sind die prozentualen Preisänderungen normalverteilt und wird die Volatilität stetig aufgezinst, ist die Preisverteilung bei Verfall lognormal und zur Oberseite schief. Aufwärtsänderungen sind im Betrag größer als Abwärtsänderungen.
- Bei der Normalverteilung liegen Modus und Mittelwert in der Mitte. Bei der Lognormalverteilung ist der rechte Schwanz offen und länger als der linke, der bei null endet. Mehr Gewicht rechts vom Gipfel legt den Mittelwert rechts vom Gipfel.
- Stetige plus 12 Prozent auf 1.000 Dollar ergeben nach einem Jahr 1.127,50 Dollar, also plus 127,50. Stetige minus 12 Prozent ergeben 886,92 Dollar, also minus 113,08. Ist die Volatilität 12 Prozent, ist eine Standardabweichung nach oben plus 127,50 Dollar und nach unten minus 113,08 Dollar.
- Bei einem Forward von 100, sechs Monaten und 30 Prozent Volatilität sind ein 90-Put und ein 110-Call unter der Normalverteilung beide 4,37 wert, weil beide 10 Prozent aus dem Geld liegen. Unter der Lognormalverteilung von Black-Scholes ist der 110-Call 4,74 und der 90-Put 4,00 wert. Der Call kann unbegrenzt steigen. Der Put kann höchstens 90 erreichen, weil der Kurs nicht unter null fallen kann.
- Nichts zwingt den 90-Put, billiger zu handeln als den 110-Call. Solche Preise kommen in vielen Märkten vor. Eine mögliche Erklärung ist, dass der Markt die Lognormalverteilung nicht für ein zutreffendes Bild der möglichen Kurse hält.
- Stetige Aufzinsung lässt den Wert nicht unter null fallen, weil nicht mehr als 100 Prozent einer Anlage verloren werden können. Die Lognormalverteilung ist deshalb nach unten durch null begrenzt.
- In einer perfekten Normalverteilung fallen Modus, Mittelwert und Median zusammen, genau in der Mitte. In der an eine Lognormalverteilung angenäherten Verteilung der Abbildung liegen sie auseinander: der Modus bei etwa 9,3, der Median bei etwa 10,5 und der Mittelwert bei etwa 12,7.
- Der Modus ist der Gipfel, die Stelle mit den meisten Ausgängen. Der Mittelwert ist der Balancepunkt des Werts, also Ausgänge je Trog mal Trognummer, mit der Hälfte des Werts links und der Hälfte rechts. Der Median halbiert die Zahl der Ausgänge.
- Eine Lognormalverteilung hat einen verlängerten rechten Schwanz, deshalb liegt der Mittelwert rechts vom Modus. Je höher die Standardabweichung, desto länger ist dieser Schwanz und desto weiter rückt der Mittelwert nach rechts. Die Verschiebung beträgt σ zum Quadrat mal t durch 2.
- Der Median einer Lognormalverteilung liegt links vom Mittelwert, und zwar um σ mal der Wurzel aus t. Deshalb ist d2 gleich d1 minus σ mal der Wurzel aus t.
- Eine vollkommen normale Verteilung hat die Schiefe 0. Die Lognormalverteilung ist positiv schief, ihr rechter Schwanz ist länger als der linke.
- Von Januar 2003 bis Dezember 2012 ist die Schiefe der täglichen Preisänderungen beim S&P 500 –0,536, bei Rohöl –0,188, beim Euro gegen den Dollar +0,0669 und beim Bund –0,0270. Der Euro ist positiv schief, die drei anderen negativ.
- Am Volatility Skew heißt die Neigung, der Unterschied der impliziten Volatilität niedriger gegen hoher Strikes, ebenfalls Skewness. Negative Schiefe, ein längerer linker Schwanz, bedeutet eine größere Chance großer Abwärtsmoves und mehr Nachfrage nach niedrigen Strikes, die dann höhere implizite Volatilität tragen. Positive Schiefe bedeutet das Spiegelbild bei den hohen Strikes. Schiefe null heißt, der Volatilitäts-Skew ist symmetrisch.
- Im Polynom y gleich a plus b mal x plus c mal x² steht b für die Schiefe des Volatilitätsskews. b kann positiv oder negativ sein, je nachdem ob höhere oder niedrigere Ausübungspreise aufgebläht sind. Heben oder Senken von b erhöht oder senkt die Schiefe.
- In den meisten Skew-Modellen ist der am Geld liegende Ausübungspreis der Drehpunkt. Eine genau am Geld liegende Option hat Schiefe-Sensitivität null. Im Geld und aus dem Geld liegende Optionen können eine positive oder eine negative Schiefe-Sensitivität haben.
- Steigt der Schiefe-Input, steigt die Volatilität der höheren Ausübungspreise und fällt die der niedrigeren. Höhere Ausübungspreise haben positive, niedrigere negative Schiefe-Sensitivität.
- In vielen Skew-Modellen haben Puts mit Delta minus 25 und Calls mit Delta plus 25 die größte Schiefe-Sensitivität. Ein übliches Maß der Schiefe ist die Differenz zwischen der impliziten Volatilität des Puts mit Delta minus 25 und des Calls mit Delta plus 25.
- Fällt der Optionswert um 0,15, wenn b um eine Einheit steigt, ist die Schiefe-Sensitivität minus 0,15. Liegt b üblicherweise zwischen 0,20 und 0,40, ist 0,01 eine sinnvolle Einheit. Mit Multiplikator 0,001 lautet das Modell y gleich a plus 0,001 mal b mal x plus c mal x², und eine Erhöhung des ausgewiesenen b um 1 hebt b real um 0,001.
- Händler meinen mit Schiefe typischerweise die Sensitivität der Option oder der Gesamtposition auf eine Einheitsänderung des Schiefe-Inputs.
- Wird der Skew flacher erwartet, verkauft der Händler in einem Investment-Skew die niedrigeren Ausübungspreise und kauft die höheren, in einem Demand-Skew verkauft er die höheren und kauft die niedrigeren. Wird er steiler erwartet, kehren sich beide Richtungen um.
- Umgesetzt wird das meist mit aus dem Geld liegenden Optionen, sehr oft Calls mit Delta 25 und Puts mit Delta minus 25, weil diese am empfindlichsten auf die Steigung des Skews reagieren.
- Die aus Black-Scholes-Butterfly-Preisen bei Basis 100, drei Monaten, 20 Prozent Volatilität und Zins null abgeleitete diskrete Verteilung ist rechtsschief, wie es die unterstellte Lognormalverteilung erwarten lässt.
- Gegenüber einer klassischen Lognormalverteilung impliziert der FTSE-100-Markt am 16. März 2012 mehr kleine bis mittlere Aufwärtsbewegungen, mehr große Abwärtsbewegungen, weniger kleine bis mittlere Abwärtsbewegungen und weniger große Aufwärtsbewegungen. Das ist typisch für die meisten Aktienindexmärkte.
- Die Schiefe ist m3 geteilt durch (m2 mal die Wurzel aus m2).
- Eine vollkommen normale Verteilung hat die Schiefe 0.
- Anleger suchen tendenziell positive Schiefe und niedrigere Kurtosis. Ob positive oder negative Schiefe vorzuziehen ist, hängt von der gewünschten Art der Renditereihe ab.
- Hedgefonds-Anleger sollen hohe Durchschnittsrenditen, niedrigere Varianz, positive Schiefe und niedrigere Kurtosis bevorzugen.
- Die Volatility Skewness nach Rom und Ferguson (2001) ist die Upside-Varianz geteilt durch die Downside-Varianz. Werte über 1 zeigen positive Schiefe, Werte unter 1 negative Schiefe.
- Die Volatility Skewness belohnt extreme positive Ereignisse und bestraft extreme negative Ereignisse. Wer einmalige extreme positive Ereignisse nicht überbelohnen will, nimmt eher die Upside-Potential-Ratio.
- Die Variability Skewness ist das Upside-Risiko geteilt durch das Downside-Risiko, also die Quadratwurzel der Volatility Skewness. Die Rangfolge bleibt dieselbe.
- Die Adjusted Sharpe Ratio von Pézier und White (2006) bestraft negative Schiefe über den Term (S geteilt durch 6) mal SR.
- Die Skewness-Kurtosis-Ratio von Watanabe (2006) ist S geteilt durch K und wird zur Sharpe Ratio addiert, statt Portfolios allein nach der Sharpe Ratio zu ordnen. Höhere Werte sind besser.
- Positiv schiefe Renditen erzeugen niedrigere d-Ratios.
- Werden mäßig riskante und stark riskante Anleihen bis zur Endfälligkeit gehalten, sind ihre Renditeverteilungen stark schief: Der Erhalt der Nominalrendite ist in der Regel das beste Ergebnis, manchmal erhöht eine Kündigung über pari die Rendite, und Ausfälle verschiedener Grade ziehen sich nach links.
- Die Verteilung der Renditen wird symmetrischer, je kürzer die betrachtete Haltedauer ist; bei einem Jahr Haltedauer liegt sie wahrscheinlich nahe an der Normalverteilung.
- Die theoretische Rechtfertigung dafür, dass die erwartete Rendite riskanter Anleihen über dem risikolosen Satz liegt, ist die Abneigung der Anleger gegen Risiko im Allgemeinen und besonders gegen die Richtung der Schiefe.
- Eine nicht schiefe Verteilung heißt symmetrisch. Positive Werte des Schiefemaßes SK werden negativen im Allgemeinen vorgezogen.
- Positive Schiefe ist eine notwendige, aber nicht hinreichende Bedingung der Präferenz, ceteris paribus, für alle Familien von Nutzenfunktionen, die die Voraussetzungen stochastischer Dominanz dritten Grades erfüllen.
- Die Normalverteilung ist vollkommen symmetrisch, deshalb fallen Mittelwert, Median und Modus zusammen.
- Die Varianz unterscheidet nicht zwischen positiven und negativen Abweichungen vom Mittel und ist als Risikomaß nur für Verteilungen brauchbar, die ungefähr symmetrisch um den Mittelwert liegen, etwa die Normalverteilung oder eine Student-t mit endlicher Varianz.
- In Kredit- und operationellem Risikomanagement sind die Verlustverteilungen stark schief. Dort versagt die Varianz als Risikomaß aus diesem konzeptionellen Grund.
- Obere partielle Momente gewichten nur den oberen Teil der Verlustverteilung. Je größer der Exponent k, desto konservativer das Maß, weil große Abweichungen vom Referenzpunkt q stärker zählen.
- Elliptische Symmetrie erzwingt starr symmetrische eindimensionale Ränder. Das widerspricht der häufigen Beobachtung bei Aktienrenditen, dass negative Renditen, also Verluste, schwerere Ränder haben als positive Renditen.
- Mean-Variance-Mischungen erzeugen Asymmetrie, indem Normalverteilungen mit unterschiedlichen Mitteln und unterschiedlichen Varianzen gemischt werden. Mit γ = 0 entfällt die Asymmetrie und es bleibt eine Varianzmischung.
- Die schiefe t-Verteilung ist der Grenzfall λ = −ν/2, χ = ν und ψ = 0 der verallgemeinerten hyperbolischen Familie. Für γ gegen 0 geht ihre Dichte in die gewöhnliche multivariate t-Dichte über.
- Elliptische Symmetrie macht alle eindimensionalen Ränder starr symmetrisch. Für Gruppen ähnlicher Renditen wirken multivariate Daten oft ungefähr elliptisch, und die asymmetrischen GH-Versionen verbessern die symmetrischen Modelle bei den US-Aktien kaum.
- Ein Likelihood-Quotienten-Test zeigt eine signifikante Verbesserung, p < 0,05, eines asymmetrischen t-, NIG- oder hyperbolischen Modells gegenüber dem symmetrischen nur bei den Wochenrenditen von Citigroup und Intel und bei keiner der Tagesreihen.
- Bei Intel-Wochenrenditen ist der linke Rand, der den Verlusten entspricht, schwerer. Nach der Likelihood ist die asymmetrische t die beste Anpassung. Die Log-Likelihood steigt von 611,0 beim symmetrischen t mit ν = 5,2 auf 614,2 beim asymmetrischen t mit ν = 6,3. Die p-Werte betragen in allen drei Fällen 0,01.
- Bei Citigroup betragen die p-Werte der asymmetrischen Erweiterung 0,06 für die t, 0,04 für die NIG und 0,04 für die hyperbolische Verteilung.
- Im zehndimensionalen Tagesmodell ist die schiefe t der beste Spezialfall. Ihre Log-Likelihood 52174,62 wird vom allgemeinen GH-Modell mit einem zusätzlichen Parameter nicht erkennbar verbessert, p = 1,00. Alle anderen nicht elliptisch symmetrischen Untermodelle werden verworfen.
- Wöchentlich liegen NIG mit Log-Likelihood 7638,59 und p = 0,23 und die schiefe t mit 7638,56 und p = 0,22 vorn. Hyperbolisch wird mit p = 0,02 verworfen, Varianz-Gamma mit p = 0,00.
- Bei den vier Wechselkursen hat die schiefe t auf Tagesdaten p = 0,09 gegen das allgemeine Modell und wird zum 10-Prozent-Niveau verworfen. Auf Wochendaten ist die Log-Likelihood 2890,65 gleich der des allgemeinen Modells, p = 1,00.
- Eine schiefe Normal-Mischungs-Copula ist die Copula einer Normal-Mischung, die nicht elliptisch symmetrisch ist. Ein Zufallsvektor mit schiefer t-Verteilung und ν Freiheitsgraden wird X ~ GHd(−ν/2, ν, 0, µ, Σ, γ) geschrieben; die Ränder sind Xi ~ GH1(−ν/2, ν, 0, µi, Σii, γi), und die Copula hängt von ν, P = ℘(Σ) und γ ab.
- Der Hauptvorteil der schiefen t-Copula gegenüber der gewöhnlichen t-Copula ist die Asymmetrie: entgegengesetzte Ecken können unterschiedliche Tail Dependence tragen. Im Marktrisiko wird oft behauptet, gemeinsame negative Aktienrenditen zeigten mehr Tail Dependence als gemeinsame positive.
- Abbildung 5.11 zeigt 10 000 Punkte der bivariaten schiefen t-Copula bei ν = 5 und ρ = 0,8 für neun Kombinationen der Schiefeparameter aus −0,8, 0 und 0,8. Nur γ = (0, 0) ist die gewöhnliche t-Copula. Austauschbar sind die drei Fälle gleichen Vorzeichens (0,8, 0,8), (0, 0) und (−0,8, −0,8); die übrigen sechs sind nicht austauschbar. Alle außer (0, 0) sind nicht radialsymmetrisch.
- Die Simulation der schiefen t-Copula transformiert eine Ziehung aus GHd(−ν/2, ν, 0, 0, P, γ) mit den Randverteilungsfunktionen der schiefen univariaten t-Verteilung GH1(−ν/2, ν, 0, 0, 1, γi). Deren Auswertung erfordert die numerische Integration der schiefen univariaten t-Dichte.
- Für eine zusammengesetzte Poisson-Verteilung ist die Schiefe E((SN − E(SN)) hoch 3) geteilt durch (var(SN)) hoch 3/2 gleich E(X1 hoch 3) geteilt durch die Quadratwurzel aus λ mal (E(X1 hoch 2)) hoch 3, und dieser Wert ist positiv, weil die Schadenhöhe fast sicher nichtnegativ ist.
- Eine Approximation durch eine Verteilung mit positiver Schiefe verbessert die Normalapproximation besonders im Rand. Die übersetzte Gamma-Approximation setzt SN gleich k plus einer Gamma-Zufallsvariable und gleicht Mittelwert, Varianz und Schiefe an.
- Die Anpassungsgleichungen lauten k + α/β = λ E(X1), α/β zum Quadrat = λ E(X1 hoch 2) und 2 geteilt durch die Quadratwurzel aus α gleich der Schiefe der zusammengesetzten Poisson-Summe.
- Ein ausgeprägter rechter Schwanz der Verteilung der Anleiherenditen ist für die Eigenschaft Mean Reversion unerheblich.
- Eine reversionäre Reihe braucht keine symmetrische Randverteilung. Der Trockenfluss ist stark asymmetrisch und kehrt dennoch immer zu null zurück.
- Oft nähert eine Gamma-Verteilung den Trockenfluss an, mit Spielraum für die Nullen. Eine quadrierte Gauß-Variable ist chi-quadrat-verteilt und damit ebenfalls gamma-verteilt.
- Zwei Begriffe von Nähe zum Zentrum, der Betrag der Abweichung auf der Preisskala und der Abstand in Perzentilen, sind nur bei Verteilungen mit symmetrischer Dichte gleichwertig.
- Die erwartete Abwärtsreversion von über dem Median und die erwartete Aufwärtsreversion von unter dem Median sind nur bei symmetrischer Verteilung gleich. Sonst sind sie im Allgemeinen verschieden.
- Bei symmetrischer Dichte heben sich in der reinen Reversion die direkten Terme im heutigen Preis auf, und die beiden Summanden sind gleich. Für die Normalverteilung folgt das aus f(m minus ε) gleich f(m plus ε) und F(m minus ε) gleich 1 minus F(m plus ε).
- Roll (1973): In den meisten Fällen teilt das Wachstumsoptimum die Aussage, dass die erwartete Rendite genau dann über dem risikofreien Satz liegt, wenn die Kovarianz mit der Marktrendite positiv ist, und dass sie bei Kovarianz null gleich dem risikofreien Satz ist. Bei manchen stark schiefen Verteilungen folgt diese Aussage für das Wachstumsoptimum nicht.
- Dass eine positive Kovarianz mit dem Markt eine erwartete Rendite über dem risikofreien Satz erzwingt, folgt im Growth-Optimum-Modell bei stark schiefen Verteilungen nicht. Gegenbeispiele lassen sich für solche Verteilungen angeben.
- Für logarithmische Normalverteilungen, einen speziellen asymmetrischen Fall, stimmt das Growth-Optimum-Modell vollständig mit Sharpe-Lintner überein: die erwartete Rendite ist linear im systematischen Risiko.
- Die Approximationen des geometrischen Mittels durch Mittel und Varianz bei Young und Trent verlangen einen geringen Betrag an Schiefe. Sie entsprechen der nach zwei Gliedern abgebrochenen Taylor-Reihe von log(1 plus R).
- Assets mit viel stärker schiefen Renditen als gewöhnliche Aktien, genannt werden Warrants, könnten einen Test erlauben, der Growth-Optimum und Sharpe-Lintner empirisch trennt. Auf den wenig schiefen Wochen- und auch auf den Vier- und Sechsundzwanzigwochenrenditen der Aktien bleiben die Modelle deckungsgleich.
- Samuelsons fundamentaler Approximationssatz von 1970 zeigt die enge Übereinstimmung von Mean-Variance mit jeder korrekten Portfoliotheorie, wenn die gemeinsame Verteilung kleine Streuung hat, und er ist in Mittel, Varianzen und höheren Momenten formuliert.
- Das Endvermögen ist nicht normalverteilt. Mit steigendem Kelly-Anteil wird der rechte Schwanz länger, zugleich steigt das Abwärtsrisiko.
- Bei 700 Entscheidungspunkten beträgt die Schiefe des Endvermögens 35 bei vollem Kelly, 11 bei 3/4-Kelly, 13 bei halbem Kelly, 2 bei 1/4-Kelly und 1 bei 1/8-Kelly. Halbes Kelly ist in dieser Stichprobe schiefer als 3/4-Kelly.
- Bei T = 40 steigt die Schiefe mit dem Anteil von 0,49 bei 0,25-Kelly über 1,12, 1,61, 1,94, 3,49 und 4,72 auf 6,42 bei 1,75-Kelly.
- In Bicksler-Thorp Fall I steigt die Schiefe von 1,90 bei 0,14-Kelly auf 15,63 bei 0,84-Kelly. In Fall II steigt sie von 1,54 bei 0,26-Kelly auf 45,45 bei 1,57-Kelly.
- Die Normalplots des Log-Vermögens sind im Ziemba-Hausch-Lauf und in Fall I nahezu linear, was für annähernde Lognormalität spricht. In Fall II ist die Oberseite nahezu lognormal, die Unterseite außer bei 0,52-Kelly viel extremer.
- Bei der wachstumsoptimalen Lösung zählen alle Momente der Renditeverteilung, und positive Schiefe wird besonders begünstigt.
- Sind die Renditen der riskanten Assets normalverteilt und damit ohne Schiefe, legt die Strategie 100 Prozent in das risikofreie Asset, wie günstig Mittelwerte und Varianzen auch sind.
- Für einen positiven Potenzexponenten hebt der längere, sehr dünne obere Schwanz den Erwartungsnutzen über den der Kelly-Verteilung, obwohl die Vermögensverteilung fast ganz links von der Kelly-Verteilung liegt.
- Für einen negativen Potenzexponenten ist der untere Schwanz der risikoscheueren Politik kürzer und dünner als der begrenzte linke Schwanz der wachstumsoptimalen Verteilung. Sehr kleine Verschlechterungen dort überwiegen den Wert der fast sicher höheren zusammengesetzten Rendite.
- Bei ziemlich symmetrischen Renditen liegt das wachstumsoptimale Portfolio im Allgemeinen nahe der Mittelwert-Varianz-Grenze. Die optimalen Langfristpolitiken der Potenzfamilie sind nicht mittelwert-varianz-effizient, kommen bei halbwegs symmetrischen Verteilungen aber nahe heran.
- Das Modell kann Assets mit schiefen Renditen wie Optionen und andere Derivate abbilden (Mulvey und Vladimirou 1992).
- Weil die endogene relative Risikoaversion größer als 1 ist, ist die dritte Ableitung des Potenznutzens positiv, und das Decay-Rate-Kriterium hat eine endogene Präferenz für positive Schiefe.
- In der Kumulantenentwicklung steigt die Decay Rate in den Kumulanten ungerader Ordnung, also auch in der dritten, und fällt in den Kumulanten gerader Ordnung, weil θmax(p) negativ ist.
- Bei normalverteilten Logrenditen sind alle Kumulanten ab Ordnung 3 null; bei nichtnormalen Renditen erhöht zusätzliche Schiefe die Decay Rate über die dritte Kumulante.
- In der Branchenanwendung 1927 bis 2000 hat das Sharpe-Portfolio fast keine Schiefe, etwa minus 0,02; die Decay-Rate-Portfolios und das erwartete-Log-Portfolio haben eine Schiefe von etwa 1, in der Tabelle 1,05, 1,07, 1,06 und 1,05.
- Die beiden Branchen mit der positivsten Schiefe sind Dauerhafte Konsumgüter und Chemie; das Decay-Rate-Portfolio zum Ziel 10 Prozent hält darin zusätzlich zu den Sharpe-Schwergewichten erhebliche Long-Positionen.
- Kraus und Litzenberger (1976) argumentieren, dass die Präferenz für positiv schiefes Vermögen die Koschief mit dem Markt zu einem weiteren Faktor macht, der negativ mit der erwarteten Rendite zusammenhängen soll, und erweitern damit das CAPM.
- Harvey und Siddique (2000) ergänzen die bedingte Koschiefe und schließen, dass ein Modell mit Koschiefe die Querschnittsstreuung der Renditen miterklärt.
- Bekaert, Erb, Harvey und Viskanta (1998, S. 113) erzeugen bei einem Potenznutzen-Agenten mit Risikoaversion nahe 10 nur einen Unterschied von zwei Prozentpunkten in einem Gewicht, wenn sie die Schiefe der Rendite von minus 1 bis 2,0 variieren.
- Daraus schließt der Text, dass Wachstumsziel und Log-Bruttorenditen statt der höheren Momente den größten Teil der Gewichtungsunterschiede zwischen Decay-Rate- und Sharpe-Portfolios erklären.
- Die relative Gewichtung von Mittelwert, Varianz und Schiefe in der Kumulantenentwicklung hängt von deren Größe, von den höheren Kumulanten, vom Ziel log r und vom zugehörigen negativen θmax(p) ab.
- Die Sharpe Ratio beruht auf der Mean-Variance-Theorie und gilt im Wesentlichen nur bei quadratischen Präferenzen oder bei Normalverteilung; schiefe Anlagerenditen können deshalb zu irreführenden Schlüssen führen.
- Das gilt besonders für überlegene Anleger mit vielen hohen Renditen.
- Ziembas einfache Änderung der Sharpe Ratio unterstellt, dass die Upside-Abweichung gleich dem Downside-Risiko ist, und liefert damit realistischere Ergebnisse.
- Die Sharpe Ratio beruht auf Mean-Variance und gilt im Wesentlichen nur bei quadratischer Präferenz oder Normalverteilung; schiefe Renditen können zu irreführenden Schlüssen führen.
- Das gilt besonders für überlegene Investoren mit vielen hohen Renditen, die Capital-Growth-Ideen nutzen und dadurch höheres Wachstum bei höherer Vermögensschwankung haben.
- Die symmetrische Downside-Sharpe setzt die Aufwärtsabweichung gleich dem Abwärtsrisiko und verwendet die tatsächlichen Gewinne nicht, damit hohe positive Ausreißer die Kennzahl nicht verschlechtern.
- Berkshire Hathaway zeigt in den Monatsrenditen fette Ränder auf der Gewinnseite und auf der Verlustseite.
- Bei einer Normalverteilung der Kurse erfasst eine Standardabweichung der Kursänderung in beide Richtungen etwa 67 Prozent der Kurse, zwei Standardabweichungen etwa 97 Prozent.
- Marktkurse sind nicht normal. Sie sind nach rechts schief, deshalb braucht die Standardabweichung eine Korrektur für diese Schiefe.
- Die Korrektur beträgt etwa 10 Prozent auf der ersten Standardabweichung und etwa 20 Prozent auf der zweiten Standardabweichung.
- Die Herleitung ignoriert höhere Momente und setzt damit normalverteilte Renditen oder lognormale Preise. Dass das in realen Märkten falsch ist, erzeugt das Volatility Smile. Die implizite Schiefe zu quantifizieren ist ein Weg, das zu korrigieren.
- Die Renditen von Finanzinstrumenten sind nicht normalverteilt; sie sind gewöhnlich negativ schief und haben fette Ränder.
- Die Verteilung der Volatilität ist stark rechtsschief, mit viel mehr Phasen hoher Volatilität, als eine Normalverteilung erwarten ließe, und die Volatilität verbringt viel mehr Zeit in niedrigen als in hohen Zuständen.
- Von 2000 bis 2011 war die durchschnittliche negative Tagesrendite von SPY mit 0,01007 etwas über 13 Prozent größer als die durchschnittliche positive Tagesrendite von 0,008891.
- Bei QQQ betrugen die Durchschnitte 0,01504 für negative und 0,013418 für positive Tagesrenditen, ein Abstand von über 12 Prozent.
- Von den 24 Jahren dieser Stichprobe fehlte das Muster nur in drei Jahren: SPY 2000 sowie QQQ 2003 und 2004.
- Jensen, Johansen und Simonsen (2003) zeigen, dass die erste Austrittszeit aus einem Preiskorridor bei Abwärtsbewegungen kleiner ist als bei Aufwärtsbewegungen.
- Volatilität hat mehr große Bewegungen nach oben als nach unten.
- Bakshi und Madan (2006) erwarten positive Volatilitätsspannen, wenn die Händler risikoavers sind und die physische Renditeverteilung negativ schief und fettsschwänzig ist.
- In Gleichung 4.18 geht die Schiefe als −γ σ × Schiefe in die prozentuale Varianzspanne (σ²_rn − σ²) / σ² ein.
- Am 3. August 2012 betrug die geschätzte Schiefe von SPY −0,1 und die von EEM −0,05.
- Die Schätzungen der Schiefe sind zusammen mit der Kurtosis so verrauscht, dass sie keine subtilen Entscheidungen tragen, welcher Index-Volatilität reicher ist.
- Das Volatilitätsniveau kann mit diesen höheren Momenten korreliert sein.
- Die Varianz der aus einer Stichprobe der Größe N geschätzten Schiefe ist ungefähr 6/N. Gleichung 5.11.
- Im Callpreis von Corrado und Su (1996) ist µ_3 die Schiefe der Renditen: C = C_BSM + µ_3 Q_3 + (µ_4 − 3) Q_4. Die Parameter der Gram-Charlier-Entwicklung der Renditeverteilung sind zeitlich invariant, außer die Verteilung ändert ihre Form wirklich.
- Die Schiefe wird zunächst als rein implizit behandelt, ohne direkten Bezug zur Renditeverteilung des Basiswerts. Aus allen Optionen eines Verfalls folgen gemeinsam eine implizite Volatilität, eine implizite Schiefe und eine implizite Kurtosis.
- Jarrow und Rudd (1982) arbeiten mit der Preisverteilung. Deren höhere Momente sind über die Laufzeiten nicht konstant, selbst wenn die wahre Verteilung sich nicht ändert.
- Die Ergebnisverteilung des langen Straddles vor Gewinnmeldungen hat die Schiefe 5,4, die des kurzen Straddles über die Meldung die Schiefe −2,1. Stichprobe 73 Aktien, erstes Quartal 2005 bis drittes Quartal 2010.
- Die tatsächlichen Renditen des Basiswerts sind nicht normalverteilt. Sie weisen Schiefe und Kurtosis auf. Das ist einer der Gründe, warum Smiles existieren, und der einzige in der genannten Liste, der nicht am Kauf- oder Verkaufsdruck im Markt der impliziten Volatilität hängt.
- Im Call von Corrado und Su ist µ_3 die Schiefe der Renditen, C = C_BSM + µ_3 Q_3 + (µ_4 − 3) Q_4. Alle Optionen eines Verfalls liefern eine gemeinsame implizite Schiefe.
- GameStop, Oktober-Verfall, 5. September 2007, am Geld liegender Strike 49,67: Die Minimierung der quadrierten Preisdifferenz ergibt µ_3 = −0,701, neben σ = 0,508 und µ_4 = 4,42.
- Händler denken Schiefe als lineare Steigung der impliziten Kurve. Hält man die Volatilität fest und setzt die Kurtosis auf null, σ = 0,50 und µ_3 = −0,70, liefert Corrado und Su eine Kurve äquivalenter BSM-Impliziter, die dieser Intuition nicht entspricht. Abbildung 5.14.
- Die Wirkungen von Schiefe und Kurtosis sind verflochten. Eine Formänderung lässt sich nicht direkt nur der Schiefe zuschreiben.
- Bei Schiefe −0,7, Kurtosis 0, Basis 50, 50 Tagen, Zins 5 Prozent und Volatilität 50 Prozent wird der 65-Call mit −0,21 bepreist. Rubinstein (1998) gibt ungefähre Kombinationen an, in denen keine negativen Preise entstehen. Nur milde Abweichungen von der Normalverteilung halten die Gram-Charlier-Entwicklung als Dichte positiv, Abbildung 5.16.
- Implizite Schiefe lässt sich wie implizite Volatilität führen: normale Spannen, Termstruktur der Schiefe, Vergleich mit der realisierten Schiefe und ein Schiefe-Kegel.
- Zunächst ist die implizite Schiefe nur im Optionsmarkt sinnvoll und hat keinen direkten Bezug zur Renditeverteilung des Basiswerts.
- Das Modell stellt die implizite Schiefe auf denselben Fuß wie die implizite Volatilität und gilt direkt nur für europäische Optionen.
- Den Einsatz nach jedem Verlust zu verdoppeln ändert die Erwartung nicht und erzeugt eine große Schiefe: die Häufigkeit der Gewinne wird gegen die Größe der Verluste getauscht.
- Bei der vollen Kelly-Quote ist die Verteilung der Ergebnisse stark schief. Der Gipfel der Dichte liegt unter dem Startkapital eins, Abbildung 8.6.
- Halbes Kelly behält die Schiefe, die große Gewinne möglich macht, und verschiebt den Gipfel der Dichte nach rechts, Abbildung 8.7.
- Oscars System erzeugt viele kleine Gewinne und seltene sehr große Verluste. In der Simulation verlieren die 66 Katastrophen im Mittel 13.000 Einheiten, bei einem Ziel von einer Einheit.
- Auch der Bruchteil von Kelly tauscht, wie das Verdoppeln nach Verlusten, die Form der Auszahlungsverteilung: niedrigere Rendite gegen kleinere Drawdowns.
- Der Skew Swap ist ein modellfreier Schiefe-Kontrakt, dessen Auszahlung der Differenz zwischen realisierter Schiefe und impliziter Schiefe entspricht.
- Kozhan, Neuberger und Schneider (2011) untersuchten die Profitabilität des Verkaufs von Skew Swaps.
- Indizes haben typischerweise einen deutlich steileren impliziten Volatilitätsskew als Einzelaktien, teilweise ebenfalls infolge eines Korrelationseffekts.
- Ein Großteil der Varianzprämie stammt aus dem Verkauf aus dem Geld liegender Puts, die zu Volatilitäten handeln, die deutlich über dem Niveau am Geld liegen.
- Bei S&P-500-Optionen von 1996 bis 2009 geht etwa die Hälfte der Überschussrendite aus dem Verkauf aus dem Geld liegender Puts auf die Korrelation zwischen Renditen und Volatilität zurück, also auf die realisierte Schiefe.
- Der Optionsverkauf erzeugt Renditen mit deutlich negativer Schiefe und Exzess-Kurtosis.
- Ein Kontrakt, der sich ähnlich wie Variance Swaps aus einem Portfolio von Vanilla-Optionen replizieren lässt, ermöglicht es, die in der impliziten Schiefe enthaltene Risikoprämie zu untersuchen, ohne die Fehlspezifikation eines bestimmten Optionspreismodells berücksichtigen zu müssen.
- Anleger können wegen Agency-Effekten eine Präferenz für negative Schiefe entwickelt haben (Taleb 2004).
- Das Verlangen nach regelmäßigen Gewinnen und damit regelmäßigen Boni kann Fondsmanager und Hedgefonds-Händler dazu bringen, die normale Präferenz für Long Skewness umzukehren.
- Für die genaueren Gründe der Varianzprämie sind drei Fälle zu trennen: die Varianzprämie am Geld, die Varianzprämie aus dem Geld liegender Puts und die Varianzprämie aus dem Geld liegender Calls.
- Bei der Varianzprämie aus dem Geld liegender Puts begünstigt die für den Abwärtsschutz verlangte Versicherungsprämie die Volatilitätsverkäufer.
- Die Varianzprämie breiter Indizes beruht wahrscheinlich auf einer Kombination aus Schiefe- und Korrelationsprämien.
- Entgegen Talebs Argumenten scheinen die Käufer weit aus dem Geld liegender Calls Schiefe zu suchen, und das hebt die Preise dieser Optionen.
- Ni (2009) sowie Hodges, Tompkins und Ziemba (2003) zeigen, dass die Renditen long Calls umso schlechter werden, je weiter aus dem Geld der Strike liegt.
- Das Blatt Corrado-Su Skew Curve extrahiert mit kleinsten Quadraten und Solver aus den quotierten Call-Preisen die Schiefe, die zusammen mit der impliziten Volatilität und der Kurtosis zum Corrado-Su-Modell passt.

## Funktionsweise

- Die Stichprobenschiefe ist 1/((T − 1) σ̂x hoch 3) mal der Summe der dritten Potenzen der Abweichungen vom Stichprobenmittel.
- Stichprobenmomente für die Schiefe lassen sich durch Teilen durch n − 1 statt durch n bilden.
- Extreme Werte erhalten größeres Gewicht, weil sie kubiert werden und dabei ihr Vorzeichen behalten.
- Die Schiefe weicht von null in die Richtung der größeren Abweichungen vom Mittel ab und erlaubt ein Urteil über die Möglichkeit großer negativer oder positiver Ausreißer beim Vergleich von Portfoliorenditen.
- Solver minimiert die Summe der Quadrate der Differenzen zwischen den Marktpreisen der Calls und den Corrado-Su-Preisen, indem die Zellen C5 bis C7 verändert werden.

## Voraussetzungen


## Anwendung im Trading

- Cynthia Kase nennt den entsprechend korrigierten Stop Dev-Stop. Eine Stufe ist die Average True Range der letzten 30 Tage plus eine Standardabweichung plus 10 Prozent, eine andere plus zwei Standardabweichungen plus 20 Prozent.
- Betrachtet wird der Verkauf des 30-Delta-Risk-Reversal auf QQQ, also Put verkaufen, Call kaufen und delta-hedgen; die Ergebnisse zeigt Abbildung 11.8.
- Der Verkauf des 30-Delta-Risk-Reversal im zweiten Verfall der QQQ-Optionen erbrachte eine annualisierte durchschnittliche Wochenrendite von 13,5 Prozent, eine annualisierte Gesamtrendite von 22,2 Prozent, eine Sharpe Ratio von 0,69 und einen größten prozentualen Drawdown von 26,9 Prozent.

## Regeln und Kriterien

- Getestet wird H0: S(r) = 0 gegen Ha: S(r) ≠ 0 mit t = Stichprobenschiefe / Wurzel(6/T). Verworfen wird zum Niveau α, wenn der Betrag von t das obere 100(α/2)-Quantil der Standardnormalverteilung übersteigt oder der p-Wert kleiner als α ist.
- Die Stichprobenschiefe ist die Summe von ((ri minus r quer) geteilt durch die Stichproben-Standardabweichung) hoch 3, mal n geteilt durch ((n minus 1) mal (n minus 2)).
- Die Excel-Funktion mit dem Namen Schiefe ist tatsächlich die Stichprobenschiefe.
- Die Stichprobenschiefe √b ist der Betrag des mittleren dritten zentralen Moments, geteilt durch das mittlere zweite Moment hoch 3/2. Sie schätzt √β = E(Z − μ)³/σ³, das für eine normalverteilte Größe null ist. Werte weit weg von null können die Normalität im Jarque-Bera-Test ablehnen.
- Mardias multivariate Schiefe bd mittelt die dritten Potenzen der Mahalanobis-Winkel Dij. Asymptotisch ist n bd / 6 chi-quadrat-verteilt mit d(d + 1)(d + 2)/6 Freiheitsgraden. Für d = 1 fällt bd auf das univariate Maß zurück. Der Test ist einseitig.

## Risiken und Grenzen

- Negative Schiefe heißt, negative Renditen sind vom Betrag größer als positive, und kann zusammen mit Hebel besonders schädlich sein.
- Risk-Parity-Anleger, die hebeln, um die niedrigere Anleiherendite auszugleichen, tauschen Aktienrisiko möglicherweise gegen Kurtosis, Illiquidität, Gegenpartei- und Ansteckungsrisiko sowie negative Schiefe.
- Die Lognormalverteilung im Black-Scholes-Modell kann die Wahrscheinlichkeit riskanter Ereignisse um den Faktor 10 unterschätzen.

## Beispiele

- Für die täglichen einfachen IBM-Renditen liefert die Schiefe 0,0614 die Statistik t = 0,0614 / 0,0247 = 2,49 und einen p-Wert von etwa 0,013; die Reihe ist auf dem 5-Prozent-Niveau signifikant rechtsschief. Im R-Output steht die Schiefe 0,061399.
- Tabelle 1.2, Schiefe der täglichen einfachen Renditen: S&P −0,73, value-weighted −0,62, equal-weighted −0,77, IBM 0,06, Intel −0,15, 3M −0,36, Microsoft −0,13, Citigroup 1,80.
- Tägliche Logrenditen: S&P −1,17, value-weighted −0,94, equal-weighted −1,00, IBM −0,27, Intel −0,54, 3M −0,78, Microsoft −0,63, Citigroup 0,22.
- Monatliche einfache Renditen: S&P 0,32, value-weighted 0,15, equal-weighted 1,52, IBM 0,44, Intel 0,32, 3M 0,22, Microsoft 0,66, Citigroup −0,47. Monatliche Logrenditen: S&P −0,52, value-weighted −0,58, equal-weighted 0,25, IBM −0,07, Intel −0,55, 3M −0,08, Microsoft 0,10, Citigroup −1,09.
- Bei q = 190, 200 und 210 liegen die Hill-Schätzer für die positiven IBM-Renditen bei 0,300, 0,299 und 0,305 und für die negativen bei 0,290, 0,292 und 0,289.
- Die Maximum-Likelihood-Formparameter der Minima sind ab einer Blocklänge von 63 etwa 0,33; die der Maxima sind kleiner und weniger stabil, bleiben aber signifikant von null verschieden.
- Die monatlichen prozentualen Logrenditen von Januar 1926 bis Dezember 2008 haben die Schiefe minus 0,068 für IBM und minus 0,521 für den S&P 500.
- Die Schiefe der Tagesrenditen von Euro-Kurs, Yen-Kurs, IBM und Dell, Januar 1999 bis Dezember 2004, 1496 Beobachtungen, beträgt 0,0342, minus 0,1674, minus 0,0530 und minus 0,0383.
- Die Verteilung der Enterprise-Value-zu-EBITDA-Multiples US-Firmen im Januar 2011 ist stark rechtsschief: Der Durchschnitt liegt bei 54,8, der Median näher bei 10. Positive Ausreißer schieben den Mittelwert über den Median. Dieselbe Schiefe zeigen die Verteilungen in Europa, in den Schwellenländern und in Japan.
- Die Verteilung der Kurs-Buchwert-Verhältnisse US-Firmen im Januar 2011 ist ebenfalls stark rechtsschief. Der Durchschnitt liegt bei 4,59, der Median bei 1,79.
- Dieselbe rechtsschiefe Form gilt für die Verteilung der Kurs-Gewinn-Verhältnisse, an der die EBITDA-Verteilung gemessen wird.
- Im Pinball-Beispiel ist die Schiefe 1,1095 / (9,0291 mal die Wurzel aus 9,0291) = +0,0409, mit m3 = 1,1095 und m2 = 9,0291.
- Bei der Schiefe +0,0409 ist der rechte Rand der Verteilung nur ganz geringfügig länger als der linke.
- Im Beispiel beträgt die Schiefe 0,08 und die Stichprobenschiefe 0,09, bei Summe der kubierten Abweichungen 114,99 und n gleich 24.
- Im Dynamo-Beispiel summieren sich die gewichteten dritten Potenzen der Abweichungen auf −0,0408, und SK = −0,0404 / 0,0730 = −0,56. Die Verteilung ist negativ schief.
- Im Dow-Jones-Beispiel beträgt Mardias b10 9,31 täglich, 9,91 wöchentlich, 21,10 monatlich und 50,10 vierteljährlich, mit p-Werten 0, 0, 0 und 0,02. Der Schiefetest verwirft auch bei Quartalsrenditen.
- Die Tages-Schiefe reicht von −1,93 bei EK bis 0,21 bei C, die Wochen-Schiefe von −1,13 bei EK bis 0,44 bei C. Alle zehn Reihen scheitern täglich und wöchentlich am univariaten Normalitätstest.
- Für λ = 100 und standard-exponentiales X1 werden die Gleichungen zu k + α/β = 100, α/β zum Quadrat = 200 und 2 geteilt durch die Quadratwurzel aus α = 0,2121, mit Lösung α = 88,89, β = 0,67 und k = −32,72.
- Das Histogramm von n = 100 000 Ziehungen dieser zusammengesetzten Poisson-Summe zeigt eine leichte Schiefe und zugleich einen deutlichen Effekt des zentralen Grenzwertsatzes.
- Die Mischung aus der zweigipfligen Normalverteilung und 200 auf [10, 14] gleichverteilten Punkten hat einen schweren rechten Schwanz und bleibt als Zeitreihe reversionär, auch nach Zufallspermutation.
- Die zu starke Stützung durch Hotellings Test wurde auf die dicken Ränder der Aktienrenditen geprüft, auf die Fama 1965 und Blume 1970 hingewiesen haben. Friedmans verteilungsfreier Mehrstichprobentest an derselben Stichprobe stützt das Growth-Optimum-Modell ebenfalls zu stark.
- Im Beispiel mit minus 60 oder plus 100 Prozent bei gleichen Chancen entsteht ein langer dünner oberer Schwanz, der den Erwartungswert auf eine Rendite von 20 Prozent hebt, während der typische Pfad mit minus 10,55 Prozent je Periode schrumpft.
- Lotto und exotische Pferdewetten sind Anwendungen mit stark schiefen Auszahlungen. In einem Rennen mit zehn Pferden gibt es 120 mögliche Show-Ausgänge.
- Abbildung 3.10 zeigt die rechtsschiefe Verteilung der 30-Tage-Volatilität des S&P 500 von 1990 bis 2011.
- Abbildung 3.7 stellt die täglichen prozentualen S&P-500-Renditen der Normalverteilung gegenüber.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 229–248 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-013-p229-p248|S. 229–248]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 191–210 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-011-p191-p210|S. 191–210]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 248–267 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-002-p020-p039|S. 20–39]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-003-p039-p058|S. 39–58]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-008-p134-p153|S. 134–153]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-017-p305-p324|S. 305–324]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-018-p324-p343|S. 324–343]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-020-p362-p381|S. 362–381]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 419–438 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-023-p419-p438|S. 419–438]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-030-p552-p571|S. 552–571]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 39–58 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-003-p039-p058|S. 39–58]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 685–704 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-037-p685-p704|S. 685–704]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 77–96 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-005-p077-p096|S. 77–96]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 476–495 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-026-p476-p495|S. 476–495]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 495–514 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-027-p495-p514|S. 495–514]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 514–533 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-006-p096-p115|S. 96–115]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 362–381 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-020-p362-p381|S. 362–381]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 571–588 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-031-p571-p588|S. 571–588]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 77–96 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-005-p077-p096|S. 77–96]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 229–248 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-013-p229-p248|S. 229–248]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-020-p362-p381|S. 362–381]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 533–552 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-029-p533-p552|S. 533–552]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 77–96 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-005-p077-p096|S. 77–96]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 96–115 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-006-p096-p115|S. 96–115]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 229–248 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-013-p229-p248|S. 229–248]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-026-p476-p495|S. 476–495]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-007-p115-p134|S. 115–134]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-008-p134-p153|S. 134–153]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-002-p020-p039|S. 20–39]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-009-p153-p172|S. 153–172]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 571–590 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-031-p571-p590|S. 571–590]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-033-p609-p628|S. 609–628]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 647–666 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-035-p647-p666|S. 647–666]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 780–799 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-042-p780-p799|S. 780–799]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 799–818 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-043-p799-p818|S. 799–818]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 20–31 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-002-p020-p031|S. 20–31]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 53–65 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-005-p053-p065|S. 53–65]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 102–107 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-008-p102-p107|S. 102–107]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 144–163 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-012-p144-p163|S. 144–163]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 230–231 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-023-p230-p231|S. 230–231]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 232 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-024-p232-p232|S. 232]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 233 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-025-p233-p233|S. 233]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 234 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-026-p234-p234|S. 234]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 285 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-049-p285-p285|S. 285]]

## Verwandte Themen

- Der Bera-Jarque-Test setzt für Normalität eine Schiefe nahe 0 voraus. Bei 5 Prozent Konfidenz wird verworfen, wenn BJ 5,99 überschreitet, bei 1 Prozent wenn BJ 9,21 überschreitet.
- Fette Ränder und die Asymmetrie schlagen sich in der Struktur der impliziten Volatilitätsfläche nieder, behandelt in Kapitel 5.
