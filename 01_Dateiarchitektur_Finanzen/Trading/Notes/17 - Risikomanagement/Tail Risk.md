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
aktualisiert: 2026-12-11
---

# Tail Risk


## Kurzdefinition

- Mit Extremen einer Renditereihe sind die großen positiven oder großen negativen Renditen gemeint.
- Tail Risk ist das Risiko, sich um mehr als drei Standardabweichungen vom aktuellen Preis zu entfernen.
- Fat-tailed heißt, dass die Wahrscheinlichkeit einer extremen Bewegung größer ist als unter einer Normalverteilung, und verweist auf Leptokurtosis.

## Kernaussagen

- Monte-Carlo-Simulationen auf simulierten statt historischen Daten schätzen das Tail Risk einer Strategie.
- Dieselben Simulationen prüfen die statistische Signifikanz eines Backtests.
- Das Risikomanagement bezieht schwarze Schwäne ein und mildert damit die Kelly-Formel, zusammen mit Constant Proportion Portfolio Insurance und Stop-Losses.
- Je häufiger Black-Swan-Ereignisse auftreten, desto wahrscheinlicher profitiert eine Momentum-Strategie.
- Je dicker die Ränder der Renditeverteilung oder je höher ihre Kurtosis, desto besser ist der Markt für Momentum-Strategien.
- Beispiel 1.1 erzeugt mit der Kurtosis der TU-Futures und ohne serielle Autokorrelation in 12 Prozent der Ziehungen dieselben Renditen wie die TU-Momentum-Strategie.
- Momentum kann in Risiken gedeihen, schnitt aber in der Folge riskanter Ereignisse schlecht ab.
- Das Abwärtspotenzial einer Mean-Reversion-Strategie kann unbegrenzt sein, das einer einzelnen Momentum-Position ist durch Zeitausstieg oder Stop begrenzt.
- Momentum-Modelle haben nicht dasselbe Tail Risk wie Mean-Reversion-Modelle, weil ein fortlaufend aktualisiertes Momentum-Signal als faktischer Stop-Loss wirkt.
- Ein Stop-Loss über dem maximalen Intraday-Drawdown des Backtests lässt die Backtest-Performance unverändert und kann ein künftiges Black-Swan-Ereignis am Weg in den Ruin hindern.
- Die Pearson-Simulation erfasst nur die ersten vier Momente; die wahre Verteilung kann unendliche höhere Momente haben wie die Pareto-Levy-Verteilung.
- Bei Hebel 31 wird die Wachstumsrate minus 1, weil die schlechteste Periodenrendite von minus 0,0331 jeden Hebel über 30,2 in den Totalverlust dieser Periode führt.
- Der simulierte maximale Drawdown kann so selten sein, dass er in einer Million Jahren kaum eintritt; das ist eine beliebte Entschuldigung von Fondsmanagern nach einem Verlust.
- Ein plötzlich stark negativer Orderflow eines riskanten Assets, etwa Aktien, Rohstoffe oder riskante Währungen, und ein positiver Orderflow bei US-Treasuries, USD, JPY oder CHF kann ein kurzfristiger führender Indikator des Tail-Risikos sein, bevor die Information den Preis weiter bewegt.
- Zusammenbrüche großer Finanzinstitute in der Krise zeigen, dass Extremereignisse in Clustern auftreten und nicht unabhängig sind.
- Der Extremal Index in Kapitel 7 behandelt diese Abhängigkeit in den Extremen und ihren Einfluss auf den Value at Risk.
- Kapitel 7 behandelt Extreme-Value-Theorie, Verteilungen mit schweren Rändern und ihre Anwendung im Risikomanagement, insbesondere die Berechnung von Value at Risk und Expected Shortfall einer Finanzposition.
- Eine Verteilung mit positiver Exzess-Kurtosis legt mehr Masse auf die Ränder als eine Normalverteilung, und eine Zufallsstichprobe daraus enthält tendenziell mehr Extremwerte; sie heißt leptokurtisch.
- Die Exzess-Kurtosis der täglichen einfachen IBM-Renditen ist hoch und zeigt schwere Ränder.
- Tabelle 1.2 zeigt, dass Minimum und Maximum einer Renditereihe erheblich sein können.
- Negative Extremrenditen sind für das Risikomanagement wichtig, positive Extremrenditen für das Halten einer Short-Position.
- Kapitel 7 untersucht Eigenschaften und Anwendungen extremer Renditen: die Häufigkeit ihres Auftretens, die Größe eines Extremums und den Einfluss ökonomischer Variablen auf die Extreme.
- Die Kapitel 2 bis 4 konzentrieren sich auf die ersten vier Momente einer Renditereihe, Kapitel 7 auf das Verhalten von Minimum und Maximum.
- Die empirische Dichte der monatlichen IBM-Renditen von 1926 bis 2008 hat dickere Ränder und einen höheren Gipfel als die Normaldichte mit dem Stichprobenmittel und der Stichprobenstandardabweichung.
- Die Cauchy-Verteilung, ein Beispiel einer nichtnormalen stabilen Verteilung, ist symmetrisch bezüglich ihres Medians, hat unendliche Varianz und dickere Ränder als die in Abbildung 1.1 gezeigte endliche Normalmischung.
- Die aus dem Sprungdiffusionsprozess abgeleitete Renditeverteilung hat dickere Ränder und einen höheren Gipfel als die Normalverteilung mit Mittel 0 und Varianz 2,0572×10^−4.
- Die Wahrscheinlichkeit genau eines Sprungs im Intervall (t, t + Δt] ist λ Δt; die Wahrscheinlichkeit mehrerer Sprünge ist o(Δt) und wird für kleines Δt vernachlässigt.
- Bei λ = 10, κ = −0,02 und η = 0,02 werden etwa 10 Tagessprünge pro Jahr mit mittlerer Sprunggröße −2 Prozent und Standardfehler der Sprunggröße 2 Prozent unterstellt; diese Werte gelten als vernünftig für eine US-Aktie.
- Bei Sprüngen ist der Markt unvollständig, und die Standard-Hedge-Argumente gelten für die Optionsbewertung nicht.
- Extreme Kursbewegungen sind selten, aber wichtig; genannt werden der Börsenkrach an der Wall Street im Oktober 1987, Long-Term Capital Management und die Insolvenz von Lehman Brothers.
- Der VaR beschreibt den oberen Schwanz der Verlustverteilung nicht vollständig und unterschätzt den tatsächlichen Verlust tendenziell, wenn ein Extremereignis eintritt.
- Zwei Positionen können denselben VaR haben und bei Überschreitung dennoch unterschiedliche Verluste erleiden.
- Schwere Ränder führen dazu, dass die Normalannahme den VaR oft unterschätzt.
- Für das Risikomanagement interessiert vor allem die Fréchet-Familie, weil sie schwere Schwänze wie stabile Verteilungen und die Student-t enthält; Gumbel umfasst die dünnen Schwänze von Normal- und Lognormalverteilung.
- Der Tail-Index ξ beziehungsweise α = 1/ξ hängt nicht vom Zeitintervall der Rendite ab und ist unter Zeitaggregation invariant.
- Die empirische Quantilmethode kann keinen Verlust prognostizieren, der größer ist als der größte historische Verlust, obwohl der VaR gerade die Schwanzwahrscheinlichkeit betrifft.
- Blockmaxima übersehen das Volatility Clustering und können den VaR der täglichen IBM-Logrenditen bei 5 und 1 Prozent unter das empirische Quantil drücken. Peaks over Thresholds verwendet die Höhe der Überschreitung über eine hohe Schwelle.
- Bei kleiner Schwanzwahrscheinlichkeit zeigt sich der schwere Schwanz: Student-t und Extremwertverteilung liefern dann einen höheren VaR als die Normalannahme.
- Der Effekt extremer Werte, also schwerer Ränder, auf den VaR ist stärker, wenn die verwendete Tail-Wahrscheinlichkeit klein ist.
- Im inhomogenen Poisson-Modell der IBM-Logrenditen hat der Formparameter einen negativen Jahrestrend; die Logrenditen entfernen sich damit im Zeitverlauf von der Normalität. Lage- und Skalenparameter der Intensität steigen über die Zeit.
- Finanzmarktrenditen sind gewöhnlich nicht normalverteilt, während Aufwärts- und Abwärtsvolatilität nur bei Normalverteilungen ungefähr gleich sind.
- Aktienrenditen sind oft negativ schief, mit einem asymmetrischen linken Tail zu negativeren Werten, und dieses Tail-Risiko kann größere Verluste als erwartet erzeugen.
- Positive Schiefe ist vorzuziehen, weil Überraschungen dann zugunsten des Anlegers wirken sollten.
- Die akademische Forschung ignoriert Tail-Risiko oft.
- Linkes Tail-Risiko, also negative Schiefe, ist für Praktiker unerwünscht, weil es große Kapitalabschmelzungen, emotionalen Stress und unzeitige Abzüge verursachen kann.
- Conditional Value at Risk, der Expected Shortfall, bestimmt aus der tatsächlichen Verteilung den erwarteten Verlust, gegeben dass ein Verlust eintritt, ist aber schwer zu rechnen und wenig intuitiv.
- Der Autor bevorzugt Boxplots mit Median, Interquartilsabstand und erwarteten Extremwerten.
- Ein einfacher Tail-Risiko-Indikator ist der maximale Drawdown, hier der maximale kumulative Peak-to-Valley-Rücksetzer auf Monatsendbasis.
- Der maximale Drawdown steigt mit der Länge der Historie und erfasst nur ein einzelnes Ereignis.
- Fat-Tail-Risiko gehört zu den Risikoarten eines gehebelten Portfolios, neben Illiquidität, Gegenpartei, Basis und konvergierender Korrelation.
- Negative Schiefe ist ein Indikator für linkes Tail Risk.
- Die Schiefe über die gesamte Datenperiode beträgt −1,05 für den ACWI, −0,93 für Absolute Momentum, −0,54 für relatives Momentum und −0,61 für GEM.
- Eine Lognormalverteilung hat dickere Ränder als eine Normalverteilung und bildet den dicken linken Rand der Aktienkurse besser ab.
- Trendfolgemethoden können negative Schiefe und das zugehörige linke Tail Risk verringern (Rulle 2004).
- Absolute Momentum kann negative Schiefe verringern oder beseitigen.
- Absolute Momentum kann eine attraktive Alternative zu teurem Tail-Risk-Hedging sein.
- Ein Anstieg der Nominalzinsen auf historisch normale 6 Prozent könnte lange Anleihen um 50 Prozent im Kurs fallen lassen und gilt als großes künftiges Risiko von Risk-Parity-Programmen mit deutlich über 50 Prozent Festzins.
- Leptokurtosis bedeutet ein spitzes Mittel mit dicken Rändern und eine hohe Wahrscheinlichkeit extremer Ereignisse.
- Kurtosis beschreibt die Flachheit einer Verteilung und die Dicke der Ränder; höhere Kurtosis bedeutet eine größere Wahrscheinlichkeit extremer Renditen.
- Downside Risk ist die Chance sehr schlechter Renditen, grob mehr als zwei Standardabweichungen unter dem Mittel. Das Aufwärtspotenzial von Aktien liegt in der Größenordnung von 100 Prozent und mehr.
- Die Wahrscheinlichkeit, in die Ränder zu fallen, ist bei Aktienrenditen höher als unter der Normalverteilung. Modelle, die auf der Normalverteilung aufsetzen, sind deshalb mit Vorsicht zu verwenden.
- 1930 fiel der Markt um 25 Prozent, 1931 um 43 Prozent, 1937 um 35 Prozent und 1974 um 26 Prozent. Am Black Monday im Oktober 1987 fiel er an einem Tag um 29 Prozent. 2008 verlor der S&P 500 auf das Jahr 37,0 Prozent.
- Auf der anderen Seite rentierte der Markt 1933 mit 54 Prozent, 1935 mit 48, 1954 mit 53, 1958 mit 43, 1995 mit 38 und 1997 mit 34 Prozent.
- 2002 rentierten alle Titel im schlechtesten 2,5 Prozent der 1.000 größten US-Firmen schlechter als minus 69 Prozent, 2001 schlechter als minus 66 Prozent und 2000 schlechter als minus 74 Prozent.
- Diversifikation beseitigt die Chance großer positiver und negativer Renditen nicht, und diese Chance ist größer, als die Normalverteilung vorhersagt.
- Das Zusammenwirken von Umsatz-, Margen-, Umschlags- und Finanzierungsrisiko erhöht die Wahrscheinlichkeit extremer Renditen und kann erhebliche Notlage oder Scheitern erzeugen.
- Die hier entwickelte Value-at-Risk-Analyse der fundamentalen Szenarien ist nicht das VaR eines Handelportfolios.
- Extreme Tail-Ereignisse werden selten beobachtet. Ihr Effekt auf den Aktienkurs lässt sich mit Szenarien modellieren, auch über Horizonte von drei oder fünf Jahren.
- Eine fettsschwänzige Verteilung hat eine höhere Wahrscheinlichkeit extremer hoher und niedriger Ausgänge als die Normalverteilung.
- Downside-Risiko ist die Wahrscheinlichkeit, extrem niedrige Renditen zu erhalten. Upside-Potenzial ist die Wahrscheinlichkeit, extrem hohe Renditen zu erzielen.
- Anpassungsoptionen begrenzen das Downside-Risiko. Wachstumsoptionen erzeugen Upside-Potenzial.
- Das Value-at-Risk-Profil von Firma A ähnelt der fettsschwänzigen, rechtsschiefen Verteilung der Aktienrenditen. Fundamentalanalyse legt die Treiber offen, statt eine Normalverteilung anzunehmen.
- Standardabweichung und Asset-Pricing-Modelle erfassen das Risiko extremer Renditen nicht, das die Fundamentalanalyse anzeigt und das in Aktienrenditen beobachtet wird.
- Operating Leverage und die Flexibilität des Asset Turnover bestimmen das Downside-Risiko und belohnen es zugleich mit Upside-Potenzial.
- Bei dauerhaft negativer operativer Rendite und beschränkter Haftung ist der Verlust auf 100 Prozent der Investition begrenzt. Der negative Wert entspricht dem eingesetzten Nettobetriebsvermögen.
- Die Webseite des Kapitels vertieft extreme Renditen, Tail Risk und die Frage, wie Downside-Risiko mit Upside-Potenzial belohnt wird.
- Eine Anpassungsoption ist die Fähigkeit, das Geschäft nach einem schlechten Ausgang zu ändern, etwa durch Liquidation oder Wechsel in andere Produkte. Eine Wachstumsoption ist die Fähigkeit, Vermögen und Gewinne auszuweiten, wenn eine Chance entsteht.
- Tail Risks gehören zu den unterliegenden Risikofaktoren, zusammen mit Handelskosten, und werden vor dem Summieren von Value, Trend, Carry und Fundamentals berücksichtigt, neben Illiquidität, Wachstum und Inflation.
- Risikoprämien-Strategien sind großen Drawdowns ausgesetzt.
- Seit diese Strategien beliebter und voller geworden sind, ist wahrscheinlich größeres Tail Risk vorhanden, das Backtests nicht erfassen.
- Komponenten systematisierter Modelle haben Risikoprämien eingebettet.
- Währungs-Carry ähnelt short Volatilität und long Risikoassets und läuft in Abverkäufen schlecht: minus 11 Prozent im Oktober 1987, minus 12 Prozent im Oktober 1998 nach Russland-Default und LTCM, minus 11 Prozent im Oktober 2008.
- Crashes lassen sich nicht vorhersagen, und in der Krise schadet Illiquidität zusätzlich, weil Bid-Offers sich weiten und das Volumen fällt.
- Der Kollaps von LTCM zeigt die Grenzen quantitativen Investierens.
- Der Verkauf von Aktienvolatilität auf lange Sicht ist ein bekanntes Beispiel einer Risikoprämie und trägt dieses Tail Risk.
- Der Kauf von CDS-Schutz auf 10.000.000 Dollar Nominal kostet bei einem Spread von 100 Basispunkten 100.000 Dollar im Jahr und hat ein fast unbegrenztes Aufwärtspotenzial bis zu 10.000.000 Dollar. Dieser asymmetrische Payoff ist der Kern von Nassim Talebs Black-Swan-Strategie.
- Dicke Ränder sprechen nach Mandelbrot für Power-Law-Verteilungen statt für die Normalverteilung. Ein Exponent zwischen 1 und 2 ergibt stabile Pareto-Verteilungen mit unendlicher Varianz. Fama schätzte 1965 den Aktienexponenten auf 1,7 bis 1,9. Volatilität und Beta unterschätzen das Risiko großer Bewegungen.
- Bei 15 Prozent Standardabweichung und 10 Prozent Durchschnitt unterstellt die Normalverteilung, dass 40 Prozent Rendite nur einmal in 44 Jahren, 55 Prozent einmal in 740 Jahren und 85 Prozent einmal in 3,5 Millionen Jahren vorkommen. Ein Power Law mit Exponent 2 setzt Überschreitungen von 25, 50 und 100 Prozent auf einmal in 6, 24 und 96 Jahren.
- Gabaix, Gopikrishnan, Plerou und Stanley finden 2003 für 500 Aktien von 1929 bis 1987 einen Exponenten von etwa 3, höher als Famas frühe Spanne.
- Press modelliert 1967 Aktienkurse als stetige Preisverteilung plus Poisson-Verteilung, in der Preise in unregelmäßigen Abständen springen. Die Parameter sind die erwartete Sprunggröße, die Varianz dieser Größe und die Wahrscheinlichkeit eines Sprungs in der betrachteten Periode. Er schätzt sie für 10 Aktien. Beckers 1981 und Ball und Torous 1983 verfeinern die Schätzung.
- Jarrow und Rosenfeld leiten 1984 ein CAPM mit Sprungkomponente ab. Sie erfasst die Wahrscheinlichkeit von Marktsprüngen und die Korrelation der einzelnen Anlage mit diesen Sprüngen.
- Sprungmodelle haben in der Optionsbewertung etwas Fuß gefasst, an Aktienmärkten wenig, weil sich die Parameter kaum präzise schätzen lassen. Einigkeit besteht, dass Kurse springen. Wenig Einigkeit besteht darüber, wie oft, ob die Sprünge diversifizierbar sind und wie sie in Risikomaße eingehen.
- Die Kurtosis der Renditen steht für die Sprungneigung. Ein volleres Risikomaß soll die großen Sprünge aufnehmen, aber nur den nicht diversifizierbaren Teil, die Co-Kurtosis.
- Selbst relativ sichere Anlagen haben eine kleine Wahrscheinlichkeit von Abwärtsrisiko; umsichtige Diversifikation mildert die Wirkung solcher unwahrscheinlichen Ereignisse, und schon zehn bis fünfzehn Positionen genügen gewöhnlich.
- Schlecht gemachte Anlagen in angeschlagenen und insolventen Papieren können desaströs enden, und nachrangige Papiere können vollständig ausgelöscht werden.
- Die Stammaktie insolventer Firmen hat einen Reorganisationswert, der oft nahe null liegt, und unkundige Anleger haben mit überteuerten Aktien viel Geld verloren, selbst nachdem der ungünstige Plan bekannt war.
- Verliert ein Geschäft operativ Cash schon vor Zinsen, beschleunigen sich die Verluste bei hoher Hebelung; kommt die Wende nicht schnell, kommt sie vielleicht gar nicht.
- In einer Panik kann Liquidität, die im Aufschwung meilenweit schien, nur zolltief sein.
- Große Bewegungen treten real häufiger auf, als man erwartet. Politische und wirtschaftliche Umbrüche, wissenschaftliche Durchbrüche, Naturkatastrophen und Firmenübernahmen können Märkte dramatisch verschieben.
- Dabei laufen Optionen ins Geld, von denen der Händler annahm, das sei unmöglich.
- Die Netto-Kontraktposition am Rand ist das Restexposure nach einem solchen Lauf.
- Wer sehr weit aus dem Geld verkauft hat, zahlt weiter Margin je kurzer Option, auch wenn er sie für wertlos hält. Er kauft nur zurück, wenn der Preis unter dieser Margin liegt.
- Viele Börsen erlauben ein Cabinet Bid, meist eine Währungseinheit, unter dem normalen Mindestpreis. Bei einem Minimum von 5,00 Dollar an einer US-Börse kann das Gebot 1,00 Dollar sein. Die Bedingungen setzt die Börse.
- Ein scheinbar begrenztes Buch kann an einem Rand unbegrenzten Gewinn und am anderen ein verheerendes Ergebnis haben, sobald alle Optionen wie Basiswerte wirken.
- Bei dramatisch hoher Volatilität dreht ein zunächst negatives Delta ins Positive, sodass Aufwärtsbewegung erwünscht wird. Dafür müssten die Optionsdeltas sich 50 nähern.
- Fallen Volatilität oder vergeht Zeit, laufen die Deltas von 50 weg. Im Extrem will die Position dann Abwärtsbewegung.
- Über einem Aktienkurs von 85 wird das Delta der Beispielaktienposition negativ. Ein Übernahmeziel zwingt zur teilweisen Deckung durch höhere Calls, auch wenn diese teuer sind.
- Die Histogramme täglicher Preisänderungen von S&P 500, Rohöl, Euro und Bund, Januar 2003 bis Dezember 2012, zeigen mehr große Moves, als die Ränder einer Normalverteilung vorhersagen, dazu mehr kleine und weniger mittlere Moves. Händler nennen das Fat Tails. Studien finden dasselbe bei fast allen börsengehandelten Basiswerten, nicht nur beim S&P 500 und nicht nur wegen 2008.
- Beim S&P 500, Standardabweichung 1,31 Prozent, ist der größte Anstieg 11,58 Prozent am 13. Oktober 2008 ein 8,84-Standardabweichungs-Ereignis mit etwa 1 Chance in 2.000.000.000.000.000.000. Der größte Rückgang, 9,03 Prozent am 15. Oktober 2008, ist im Fließtext ein 6,75-Standardabweichungs-Ereignis mit etwa 1 in 350.000.000.000 und in der Tabelle eines mit 6,89 Standardabweichungen und 1 in 358.000.000.000. Taleb nennt solche unter der Normalverteilung praktisch unmöglichen Fälle Black Swans.
- Bei 2.500 bis 2.600 Tagen treten diese größten Moves in der Stichprobe auf, während eine Normalverteilung sie nur einmal in vielen Millionen Fällen erwarten ließe.
- Rohöl: +14,27 Prozent am 31. Juli 2008, 6,34 Standardabweichungen, 1 in 8.700.000.000; –10,80 Prozent am 7. Januar 2009, 4,80 Standardabweichungen, 1 in 1.260.000. Euro: +3,52 Prozent am 18. März 2009, 5,41 Standardabweichungen, 1 in 31.700.000; –2,40 Prozent am 24. Oktober 2008, 3,69 Standardabweichungen, 1 in 8.900. Bund: +1,98 Prozent am 1. November 2011, 5,40 Standardabweichungen, 1 in 30.000.000; –1,50 Prozent am 2. September 2003, 4,10 Standardabweichungen, 1 in 48.000.
- Fette Ränder bedeuten eine größere Chance großer Moves in beide Richtungen und damit mehr Nachfrage nach aus dem Geld liegenden Optionen. Am Skew zeigt sich das als positive Kurtosis, eine stärkere Krümmung mit aufgeblähten Flügeln.
- An börsengehandelten Märkten ist der Kurtosis-Koeffizient c im Skew-Polynom fast immer positiv, weil die Wahrscheinlichkeitsverteilungen stets etwas Fat-Tail-Charakter aufweisen.
- Ein einmaliges dramatisches Ereignis, das die Volatilität über die Berechnungsperiode auf 50 treibt, bringt dem Käufer eines Variance Swaps im Beispiel mit 250 Dollar je Varianzpunkt und Preis 20 einen Gewinn von 250 mal (2.500 minus 400) gleich 525.000 Dollar. Der Verkäufer erleidet denselben Verlust und ist oft nicht bereit, dieses Risiko zu tragen.
- Viele Variance Swaps begrenzen den Verfallswert durch einen Cap. Bei einem Preis von 20 und einem Volatilitäts-Cap von 40, Varianz 1.600, können Gewinn und Risiko nie größer werden als 300.000 Dollar.
- Caps sind am häufigsten bei Variance Swaps auf Einzelaktien, wo ein einmaliges Ereignis die Volatilität drastisch heben kann, und seltener bei breiten Indizes, wo ein Ereignis in einer Komponente die Volatilität des gesamten Index kaum entsprechend stark trifft.
- Gegenüber einer Lognormalverteilung impliziert der Optionsmarkt des FTSE 100 am 16. März 2012 eine größere Wahrscheinlichkeit einer großen Abwärtsbewegung und eine kleinere Wahrscheinlichkeit einer großen Aufwärtsbewegung.
- Der Weizenoptionsmarkt am 27. Januar 2012 impliziert gegenüber einer echten Lognormalverteilung etwas mehr große Aufwärtsbewegungen und etwas weniger mittlere Aufwärtsbewegungen.
- Der VaR sagt nichts über die Form des Randes und nichts über die erwartete Verlustgröße jenseits des Konfidenzniveaus. Conditional VaR, Expected Shortfall, Tail VaR und Tail Loss berücksichtigen die Form des Randes.
- Aktienmärkte haben tendenziell dicke Ränder, also eine höhere Wahrscheinlichkeit extremer Ereignisse, als die Normalverteilung nahelegt. Tracking Error und VaR unter Normalannahmen können das Risiko unterschätzen.
- Der Tracking Error ist ein Ein-Standardabweichungs-Maß und deckt etwa 68 Prozent der Renditen. Innerhalb einer Standardabweichung um den Mittelwert kann eine Strategieänderung den Tracking Error senken und zugleich den VaR in den Rändern erhöhen.
- Anleger suchen tendenziell dünnere Ränder, also niedrigere Kurtosis.
- Der modifizierte VaR passt Schiefe und Kurtosis per Cornish-Fisher-Entwicklung an und arbeitet schlechter bei extremerer Schiefe und Exzess-Kurtosis.
- Historische Simulation ohne Normalannahme eignet sich besonders für den Conditional VaR.
- Der Value at Risk misst die Unterseite; das Upside Potential misst den entsprechenden besterwarteten Gewinn.

## Funktionsweise

- Der Verlust jenseits des VaR, gelesen am Durchschnitt der fünf schlechtesten Tage und am schlechtesten Tag eines Backtests über 500 Handelstage, soll zeigen, was in Bewegungen von drei Standardabweichungen oder in Tail-Ereignissen verloren werden kann. Diese Zahl liegt über dem VaR.
- Fünfhundert Handelstage sind bei etwa 252 Handelstagen im Jahr rund zwei Jahre. Die fünf schlechtesten Tage sind das schlechteste eine Prozent aller Tage.

## Voraussetzungen


## Anwendung im Trading

- In der Anwendung spielt die Volatilität eine wichtige Rolle in der Optionsbewertung und im Risikomanagement; die negativen Extreme einer Renditereihe sind der für das Risikomanagement wesentliche Teil der Extreme.

## Regeln und Kriterien


## Risiken und Grenzen

- Ohne Berücksichtigung des Extremalindex, also der Clusterbildung extremer Renditen, wird der VaR tendenziell unterschätzt.
- In langen Phasen niedriger Volatilität können die letzten 500 Tage zu zahm sein. Dann zeigen selbst der schlechteste Tag und der Durchschnitt der fünf schlechtesten nicht, wie groß der Tail-Verlust werden kann.
- Dafür wird der Gewinn und Verlust an extremen historischen Tagen angesehen, etwa am Crash im Oktober 1987, am Japan-Erdbeben 2011 und an der Herabstufung der USA.

## Beispiele

- Tabelle 1.2, Minimum und Maximum der täglichen einfachen Renditen in Prozent: S&P −20,47 und 11,58, value-weighted −17,13 und 11,52, equal-weighted −10,39 und 10,74, IBM −22,96 und 13,16, Intel −29,57 und 26,38, 3M −25,98 und 11,54, Microsoft −30,12 und 19,57, Citigroup −26,41 und 57,82.
- Tägliche Logrenditen, Minimum und Maximum: S&P −22,90 und 10,96, IBM −26,09 und 12,37, Intel −35,06 und 23,41, Microsoft −35,83 und 17,87, Citigroup −30,66 und 45,63.
- Monatliche einfache Renditen, Minimum und Maximum: equal-weighted −31,28 und 66,59, Intel −44,87 und 62,50, Microsoft −34,35 und 51,55, Citigroup −39,27 und 26,08. Monatliche Logrenditen: Intel −59,54 und 48,55, Citigroup −49,87 und 23,18, Microsoft −42,09 und 41,58.
- Im IBM-Beispiel erhöht eine Student-t mit 5 Freiheitsgraden gegenüber der Normalverteilung den 1-Prozent-VaR einer Long-Position von 10 Millionen Dollar von 409.738 auf 475.943 Dollar.
- Bei 0,1 Prozent beträgt der VaR von 10 Millionen Dollar long in IBM 836.341 Dollar mit Student-t und 5 Freiheitsgraden und 666.590 Dollar mit der klassischen Extremwerttheorie bei Blocklänge 21, gegenüber 546.641 Dollar im gaußschen AR(2)–GARCH(1,1) und 566.443 Dollar bei RiskMetrics.
- Am 31. Dezember 1998 beträgt das VaR einer IBM-Long-Position von 10 Millionen Dollar bei Tail-Wahrscheinlichkeit 0,05 genau 303.756 Dollar und bei Tail-Wahrscheinlichkeit 0,01 genau 497.425 Dollar.
- Am 30. Dezember 1998, nach einem Tag mit großer Bewegung, beträgt dasselbe 5-Prozent-VaR 269.139 Dollar und das 1-Prozent-VaR 448.323 Dollar.
- Mit Extremalindex 0,823 liegt das 1-Prozent-VaR der negativen IBM-Logrenditen bei Teilperiode n gleich 63 bei 3,2714, ohne Extremalindex bei 3,0497.
- Venture-Capital-Verluste sind oft vollständige Auslöschungen, und ein großer Teil der Anlage steht auf dem Spiel.
- Japanische Institute hielten einen ernsthaften Rückgang für unwahrscheinlich und verkauften Puts sehr billig; bis Mitte 1990 fiel der Markt um 40 Prozent, und die Käufer der Puts verdienten ein Vielfaches des Einsatzes.
- Die Streuung von Junk Bonds über mehrere Branchen schützte nicht vor einem breiten wirtschaftlichen Abschwung oder einer Kreditkontraktion.
- Im Beispiel ist die Kontraktposition an beiden Rändern short fünf. Das Delta nähert sich in beide Richtungen minus 500.
- Bei sehr tiefen Kursen wirken 10 lange September-95-Puts plus 5 lange Basiswerte wie short 5. Bei sehr hohen Kursen wirken 10 kurze September-105-Calls plus 5 lange Basiswerte ebenfalls wie short 5.
- Springt der Basiswert auf 150, ist die Aufwärtsposition long 6: netto short 7 Calls wirken wie kurze Basiswerte, 13 lange Basiswerte bleiben. Der Gewinn ist potenziell unbegrenzt, weil das Gamma positiv wird und das Delta schließlich positiv.
- Abwärts ist die Position long 8: netto long 5 Puts wirken wie kurze Basiswerte, dazu 13 lange Basiswerte. Ein heftiger Fall ist potenziell verheerend.
- Im Extrem hoher Volatilität ist das Delta minus 7 mal 50, plus 5 mal minus 50, plus 1.300 aus 13 Basisverträgen, zusammen plus 700. Vorher wird das Delta von minus 297 weniger negativ und dann positiv.
- Im Extrem sinkender Volatilität oder vergehender Zeit, netto short 2 im Geld liegende Calls und netto long 20 im Geld liegende Puts, wird das Delta minus 200 minus 2.000 plus 1.300 gleich minus 900.
- Die Aufwärts-Kontraktposition der Aktienposition, alle Calls plus Aktien, ist minus 76.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 1–18 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-001-p001-p018|S. 1–18]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 1–20 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-001-p001-p020|S. 1–20]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 20–39 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-002-p020-p039|S. 20–39]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-003-p039-p058|S. 39–58]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-018-p324-p343|S. 324–343]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-020-p362-p381|S. 362–381]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 381–400 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-021-p381-p400|S. 381–400]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 400–419 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-022-p400-p419|S. 400–419]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 172–191 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-010-p172-p191|S. 172–191]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 685–704 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-037-p685-p704|S. 685–704]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 77–96 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-005-p077-p096|S. 77–96]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 96–115 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-006-p096-p115|S. 96–115]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 20–39 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-002-p020-p039|S. 20–39]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-003-p039-p058|S. 39–58]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 58–77 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-004-p058-p077|S. 58–77]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 77–96 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-005-p077-p096|S. 77–96]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 96–115 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-006-p096-p115|S. 96–115]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 134–153 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-008-p134-p153|S. 134–153]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 191–210 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-011-p191-p210|S. 191–210]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 210–229 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-012-p210-p229|S. 210–229]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 229–248 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-013-p229-p248|S. 229–248]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 267–286 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-015-p267-p286|S. 267–286]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-016-p286-p305|S. 286–305]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 305–324 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-017-p305-p324|S. 305–324]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 324–343 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-018-p324-p343|S. 324–343]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 343–362 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-019-p343-p362|S. 343–362]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 362–381 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-020-p362-p381|S. 362–381]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 381–400 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-021-p381-p400|S. 381–400]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 438–457 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-024-p438-p457|S. 438–457]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 457–476 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-025-p457-p476|S. 457–476]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-026-p476-p495|S. 476–495]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 495–514 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-027-p495-p514|S. 495–514]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 117–136 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-009-p117-p136|S. 117–136]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 175–178 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-012-p175-p178|S. 175–178]]

## Verwandte Themen
