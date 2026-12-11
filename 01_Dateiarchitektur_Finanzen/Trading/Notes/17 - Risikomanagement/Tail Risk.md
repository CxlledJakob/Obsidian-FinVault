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
- Quantitatives Risikomanagement muss unerwartete, abnormale oder extreme Ausgänge behandeln und nicht nur die erwarteten, normalen oder durchschnittlichen Ausgänge vieler klassischer Anwendungen.
- Greenspan sagte 1995, aus Sicht der Zentralbank seien die Folgen einer unangebrachten Normalverteilungsannahme noch ernster, weil die Politik des Lender of Last Resort oft auf den linken Rand der Verteilung schauen müsse; die bessere Beschreibung der Verteilung extremer Werte sei von größter Bedeutung.
- John Meriwether sagte dem Wall Street Journal am 21. August 2000, mit zunehmender Globalisierung werde man mehr Krisen sehen; der ganze Fokus liege nun auf den Extremen, also dem Schlimmsten, das in einer Lage passieren könne.
- Das Buch widmet Modellen für finanzielle Risikofaktoren jenseits des normalen oder gaußschen Modells viel Raum, um schwere Ränder, Volatilität und Extremwerte zu erfassen.
- Ein besonderes Problem der multivariaten Modellierung ist die Abhängigkeit zwischen extremen Ausgängen, wenn viele Risikofaktoren sich gleichzeitig gegen die Position bewegen.
- Business Week schrieb im September 1998, extreme synchronisierte Anstiege und Einbrüche kämen selten, aber doch vor, und die Modelle hätten diesem Perfect-Storm-Szenario keine ausreichend hohe Wahrscheinlichkeit gegeben.
- Solvency 2 verwendet für das Zielkapital den Expected Shortfall statt des Value at Risk, weil Aktuare Erfahrung mit schiefen und schwerschwänzigen Auszahlungsfunktionen haben.
- Ein Straddle, short Call und short Put mit demselben Ausübungspreis, hat erhebliches Verlustpotenzial, wenn der Basiswert sich um einen großen Betrag nach unten oder oben bewegt.
- Der VaR auf dem Konfidenzniveau α gibt keinerlei Auskunft über die Schwere von Verlusten, die mit einer Wahrscheinlichkeit kleiner als 1 minus α eintreten; das ist ein klarer Nachteil des VaR als Risikomaß.
- In der abgebildeten Verlustdichte ist der rechte Rand im Vergleich zum linken ziemlich lang; der mittlere Verlust beträgt minus 2,6 und der 95-Prozent-VaR ungefähr 2,2, sodass eine Chance von 5 Prozent besteht, mindestens diesen Betrag zu verlieren.
- Verluste mit einer Normalverteilung zu modellieren, obwohl die wahre Verteilung schwerschwänzig ist, ist ein Beispiel für Fehlspezifikation; ebenso das Übersehen von Tail Dependence bei der Verteilung der Risikofaktoränderungen.
- Der größtmögliche Verlust ist das Infimum aller Verluste, an denen die Verteilungsfunktion den Wert 1 erreicht, und ist in der Rückversicherung wichtig; in den meisten interessierenden Modellen ist der Träger der Verlustverteilung unbeschränkt, sodass der maximale Verlust unendlich ist.
- Der VaR ersetzt die Idee des maximalen Verlusts durch den maximalen Verlust, der mit einer vorgegebenen hohen Wahrscheinlichkeit nicht überschritten wird.
- Eine t-Verteilung mit 4 Freiheitsgraden ist symmetrisch und hat schwere Ränder, sodass große Absolutwerte viel wahrscheinlicher sind als im Normalmodell. Sie passt in vielen empirischen Studien gut.
- Beim VaR zu 95 und 97,5 Prozent erscheint das Normalmodell für die Aktienposition von 10 000 mindestens so riskant wie dieses t-Modell. Erst oberhalb von 99 Prozent wird das höhere Randrisiko der t-Verteilung im VaR sichtbar. Der Expected Shortfall zeigt es schon bei niedrigerem α.
- Der VaR auf 99 Prozent zu heben behebt diesen Mangel nicht, weil das höhere Risiko in anderen Beispielen erst jenseits von 99 Prozent sichtbar wird.
- Für α gegen 1 geht ESα / VaRα bei der Normalverteilung gegen 1 und bei der t-Verteilung mit ν > 1 gegen ν/(ν − 1) > 1. Bei schweren Rändern klaffen Expected Shortfall und VaR stärker auseinander.
- Eine Gauß-Annahme für die Risikofaktoren unterschätzt den Rand der Verlustverteilung. Die bedingte Verteilung der nächsten Änderung ist meist ebenfalls schwerer schwänzig als multivariat normal.
- Die multivariate Normalverteilung hat für empirische Renditen drei Hauptmängel: die univariaten Ränder sind zu dünn und geben Extremen zu wenig Gewicht, die gemeinsamen Ränder geben gemeinsamen Extremen zu wenig Gewicht, und die Verteilung hat die starke elliptische Symmetrie.
- Normale Varianzmischungen behalten die elliptische Symmetrie, können aber die zu dünnen Einzelränder und die gemeinsamen Extreme adressieren. Mean-Variance-Mischungen fügen Asymmetrie hinzu.
- Die multivariate t hat im Vergleich zur multivariaten Normalen schwerere Ränder der Randverteilungen und eine ausgeprägtere Neigung, gleichzeitige Extremwerte zu erzeugen.
- Die Konturen gleicher Dichte der t steigen im Zentrum schneller an und fallen an den unteren Hängen langsamer ab als bei der Normalverteilung mit demselben Mittel und derselben Kovarianz.
- Der QQplot der Disney-Tagesrenditen 1993 bis 2000 gegen die Normalverteilung ist eine invertierte S-Kurve: die empirischen Quantile sind größer als die der Normalverteilung.
- Multivariate t und symmetrische multivariate NIG beschreiben tägliche und wöchentliche US-Aktienrenditen weit besser als die multivariate Normalverteilung. Deren univariate Ränder sind zu dünn und geben Extremen zu wenig Gewicht.
- Die allgemeineren asymmetrischen Versionen verbessern diese symmetrischen Modelle kaum. Gruppen von Renditen ähnlicher Art wirken oft ungefähr elliptisch.
- Bei den Wochenrenditen von Intel ist der linke Rand, also die Verlustseite, schwerer als der rechte. Die asymmetrische t passt dort nach der Likelihood am besten.
- Bei schweren Rändern, im Simulationsbeispiel eine t-Verteilung mit drei Freiheitsgraden, liefert der Pearson-Korrelationskoeffizient teilweise sehr schlechte Schätzungen. Beobachtungen mit großem Mahalanobis-Abstand verzerren Lage- und Dispersionsschätzungen am stärksten. M-Schätzer setzen sie herab.
- Die Gauß-Verteilung wird bei den zehn Aktien und bei den vier Wechselkursen, täglich und wöchentlich, im Likelihood-Quotienten-Test gegen das verallgemeinerte hyperbolische Modell verworfen.
- Renditereihen sind leptokurtisch oder heavy-tailed: die Normalverteilung ist für tägliche und längere Renditen, univariat wie multivariat, ein schlechtes Modell und erzeugt nicht die Spanne extremer Werte der DAX-Logrenditen von 1985 bis 1994.
- Die an die DAX-Daten angepasste Student-t-Verteilung kann vergleichbare Extremwerte erzeugen, nicht aber die Cluster, in denen die extremen DAX-Renditen auftreten.
- Die Ränder täglicher oder anderer kurzfristiger Renditen fallen oft nach einem Potenzgesetz langsam ab, nicht exponentiell schnell wie bei der Normalverteilung, sodass mehr Extremwerte auftreten als unter der Normalverteilung erwartet.
- Extreme Renditen treten in Clustern auf: die Wartezeiten zwischen den 100 größten DAX-Tagesverlusten sind zu oft kurz, um zur Exponentialverteilung der Wartezeiten iid extremer Werte zu passen.
- Ein multivariates stilisiertes Faktum ist, dass extreme Renditen einer Reihe oft mit extremen Renditen mehrerer anderer Reihen zusammenfallen.
- Beim Verlängern des Renditeintervalls von täglich über wöchentlich und monatlich bis jährlich werden die Ränder weniger schwer und die Cluster extremer Renditen schwächer.
- Tail Dependence wird als Konzept für alle Leser hervorgehoben, weil sie gemeinsame Extremwerte mehrerer Risikofaktoren beschreibt, eine der Hauptsorgen im finanziellen Risikomanagement.
- Copulas drücken Abhängigkeit auf der Quantilskala aus und eignen sich damit für die Abhängigkeit extremer Ausgänge, in einem Umfeld, in dem der Value at Risk Risiko bereits als Quantil der Verlustverteilung denken lässt.
- Im Beispiel 5.11 erzeugt die Gumbel-Copula mit θ = 2 obere Tail Dependence der Meta-Verteilung mit Standardnormalrändern: es besteht eine deutlich stärkere Neigung, dass X2 extrem ist, wenn X1 extrem ist, und umgekehrt. Als finanzielle Verluste gelesen ist das beunruhigend.
- Dieselbe Beispielreihe zeigt für die Clayton-Copula mit θ = 2,2 untere Tail Dependence.
- Die vier Copulas des Beispiels werden so parametrisiert, dass die zugehörigen Meta-Verteilungen mit Standardnormalrändern alle eine lineare Korrelation von grob 70 Prozent haben. Die Unterschiede der gemeinsamen Extreme stammen damit aus der Copula, nicht aus der Korrelationszahl.
- Der Koeffizient der oberen Tail Dependence ist der Limes für q gegen 1 von unten der bedingten Wahrscheinlichkeit, dass X2 sein q-Quantil überschreitet, gegeben X1 überschreitet seins, sofern der Limes in [0, 1] existiert. Ein Wert in (0, 1] heißt obere Tail Dependence; der Wert 0 heißt asymptotische Unabhängigkeit im oberen Rand.
- Der Koeffizient der unteren Tail Dependence ist der analoge Limes für q gegen 0 von oben der Wahrscheinlichkeit, dass X2 unter seinem q-Quantil liegt, gegeben X1 liegt unter seins.
- Bei stetigen Rändern ist der untere Koeffizient der Limes von C(q, q) / q für q gegen 0, und der obere der Limes von Ĉ(q, q) / q, wobei Ĉ die Survival-Copula ist. Für radialsymmetrische Copulas sind oberer und unterer Koeffizient gleich.
- Für die Gumbel-Copula ist der obere Koeffizient 2 − 2^{1/θ}, sofern θ > 1. Er geht gegen 1, wenn θ gegen unendlich geht, passend dazu, dass die Gumbel-Copula gegen die Komonotonie geht. Für die Clayton-Copula ist der untere Koeffizient 2^{−1/θ} für θ > 0.
- Die Gauß-Copula ist für ρ < 1 in beiden Rändern asymptotisch unabhängig. Mit X2 gegeben X1 = x normalverteilt mit Mittel ρx und Varianz 1−ρ² wird der Koeffizient zu 2 mal dem Limes von Φ an der Stelle x mal Quadratwurzel aus (1−ρ)/(1+ρ), und dieser Limes für x gegen minus unendlich ist 0.
- Die t-Copula ist für ρ > −1 in beiden Rändern asymptotisch abhängig, mit Koeffizient 2 t_{ν+1} an der Stelle minus der Quadratwurzel aus (ν+1)(1−ρ)/(1+ρ). Die bedingte Rechnung nutzt, dass die passend skalierte Größe (X2 − ρx) / Quadratwurzel(1−ρ²), multipliziert mit der Quadratwurzel aus (ν+1)/(ν+x²), eine t-Verteilung mit ν+1 Freiheitsgraden hat.
- Tabelle 5.1: bei ν = 4 ist der Koeffizient 0,01 bei ρ = −0,5, 0,08 bei ρ = 0, 0,25 bei ρ = 0,5 und 0,63 bei ρ = 0,9. Bei ν = 2 lauten die Werte 0,06, 0,18, 0,39 und 0,72; bei ν = 10 sind sie 0,00, 0,01, 0,08 und 0,46. Die Zeile der Gauß-Copula, ν unendlich, ist 0 außer bei ρ = 1, wo der Koeffizient 1 ist. Bei festem ρ steigt die Tail Dependence, wenn ν fällt; bei festem ν steigt sie mit ρ.
- Selbst bei Korrelation null oder negativ hat die t-Copula Tail Dependence. Das passt dazu, dass die t-Verteilung eine Normalmischung mit inverse-gamma-verteilter Mischungsvariablen W ist: ein großes |X1| spricht für ein großes W und erhöht damit die Wahrscheinlichkeit eines großen |X2|.
- Ob die Copula einer Normal-Varianz-Mischung Tail Dependence hat, entscheidet der Rand von W. Ein Potenzrand erzeugt Tail Dependence, sonst asymptotische Unabhängigkeit. Copulas der symmetrischen hyperbolischen Verteilung und der NIG fallen wie die Gauß-Copula in die asymptotisch unabhängige Klasse.
- Die Gumbel-Copula hat obere, die Clayton-Copula untere Tail Dependence; die t-Copula hat wegen ihrer Radialsymmetrie beide in gleicher Stärke, die Gauß-Copula keine. In der rechten oberen Ecke ähneln die Konturen der Gauß-Copula eher der Unabhängigkeitscopula als der Komonotonie.
- Die Dichte der bivariaten t-Copula legt deutlich mehr Wahrscheinlichkeit in die Ecken des Einheitsquadrats als die Dichte der Gauß-Copula. Die Abbildungen zeigen das für ρ = 0,3 und, bei der t-Copula, ν = 4.
- In Abbildung 5.9, je 5000 Punkte, ν = 4 und ρ = 0,5, ist die Zahl der Punkte, die gemeinsam unter beiden 0,005-Quantilen oder über beiden 0,995-Quantilen liegen, bei den Meta-t-Verteilungen klar größer als bei den Meta-Gauß-Verteilungen. Das theoretische Verhältnis beträgt 2,79, ablesbar aus Tabelle 5.2.
- C(u, u) ist die Wahrscheinlichkeit, dass zwei Zufallsvariablen mit dieser Copula beide unter ihrem u-Quantil liegen, und zugleich die Wahrscheinlichkeit, dass beide über ihrem (1−u)-Quantil liegen. Tabelle 5.2 setzt das Verhältnis der Gauß- zur t-Copula für u = 0,05, 0,01, 0,005 und 0,001 an und gibt damit den Aufschlag der gemeinsamen Quantilüberschreitungen beim Wechsel von der Gauß- zur t-Copula.
- Tabelle 5.3 dehnt den Vergleich auf höhere Dimensionen aus und betrachtet nur gemeinsame Überschreitungen des 1-Prozent- oder 99-Prozent-Quantils. Das Verhältnis ist das der Gauß-Copula zur t-Copula an der Stelle (u, …, u), mit einer Äquikorrelationsmatrix, in der jede Korrelation gleich ρ ist.
- Die Survival-Copula ist von der Tail-Funktion der Copula zu unterscheiden. Die Tail-Funktion ist selbst keine Copula. Für die Survival-Copula Ĉ gilt die Tail-Funktion von C an u gleich Ĉ an 1−u. Bivariat ist Ĉ(1−u1, 1−u2) = 1 − u1 − u2 + C(u1, u2).
- Die bivariate Pareto-Verteilung mit Überlebensfunktion ((x1+κ1)/κ1 + (x2+κ2)/κ2 − 1)^{−α} hat als Survival-Copula die Clayton-Copula (u1^{−1/α} + u2^{−1/α} − 1)^{−α}.
- Die Tail Dependence der t-Copula macht gemeinsame Quantilunterschreitungen häufiger als bei der Gauß-Copula. Bei ρ = 0,5, vier Freiheitsgraden und dem Quantil 0,005 ist das theoretische Verhältnis 2,79. Bei fünf Aktien, paarweiser Korrelation 50 Prozent und dem 1-Prozent-Quantil ist das gemeinsame Ereignis unter der Gauß-Verteilung etwa ein 51,4-Jahres-Ereignis und unter der t-Verteilung mit vier Freiheitsgraden etwa ein 6,7-Jahres-Ereignis, Faktor 7,68.
- Die Aufschlagsfaktoren der t- gegenüber der Gauß-Copula für gemeinsame 1-Prozent-Quantilunterschreitungen wachsen bei fallender Korrelation, fallenden Freiheitsgraden und steigender Dimension. In fünf Dimensionen bei ρ = 0,5 beträgt der Faktor 3,82 bei 8 Freiheitsgraden, 7,68 bei 4 und 10,34 bei 3.
- Tabelle 5.5: Die Gumbel-Copula hat untere Tail Dependence 0 und obere 2 − 2 hoch 1/θ. Die Clayton-Copula hat obere Tail Dependence 0 und untere 2 hoch −1/θ für θ > 0, sonst 0. Die Frank-Copula hat beide Koeffizienten 0. Die verallgemeinerte Clayton-Copula hat obere Tail Dependence 2 − 2 hoch 1/δ und untere 2 hoch −1/(θδ), also Abhängigkeit in beiden Rändern.
- Die schiefe t-Copula kann in entgegengesetzten Ecken unterschiedliche Tail Dependence ansetzen. Im Marktrisiko wird oft behauptet, gemeinsame negative Aktienrenditen zeigten mehr Tail Dependence als gemeinsame positive. Der Koeffizient der Tail Dependence der t-Copula wurde zuerst in Embrechts, McNeil und Straumann (2002) hergeleitet; ein allgemeineres Resultat für elliptische Copulas geben Hult und Lindskog (2002), erörtert in Abschnitt 7.3.3.
- Verteilungen im Fréchet-Anziehungsbereich haben Potenzschwänze. Für eine nichtnegative Zufallsvariable mit Form ξ > 0 ist E(X hoch k) unendlich, sobald k > 1/ξ. Ein ξ knapp über 1/2 bedeutet unendliche Varianz, ein ξ knapp über 1/4 ein unendliches viertes Moment. Schwellenmodelle nutzen die knappen Extrembeobachtungen effizienter als Block-Maxima.
- Die Lognormalverteilung liegt im Gumbel-Anziehungsbereich, hat aber viel schwerere Ränder als die ebenfalls dort liegende Normalverteilung. Ohne viele Daten ist dieser Schwanz von einem Fréchet-Schwanz kaum zu unterscheiden. Die Annahme, nur Potenzschwänze seien für Renditen interessant, lässt die schweren, aber nicht regulär variierenden Gumbel-Schwänze aus, darunter hyperbolische Verteilungen außer dem Randfall Student-t.
- Bei einem Extremalindex θ < 1 klumpen Extreme. Die Verteilung des Maximums von n Beobachtungen entspricht dann ungefähr dem Maximum von nθ unabhängigen Beobachtungen, und θ ist der Kehrwert der mittleren Clustergröße. θ = 1 heißt, dass hohe Werte nicht klumpen.
- Operationelle Verluste lassen sich nach Abschnitt 10.1.4 vernünftig mit schwerschwänzigen Pareto-Verteilungen unendlicher Varianz modellieren. Bei bis zu 56 Risikoklassen und unbekannten Abhängigkeiten ist der VaR der Summe auf dem Niveau 99 Prozent oder höher ein unbeschränktes Fréchet-Problem. Pfeifer (2004) zeigt, dass seltene Extreme bei einer Allokation nach Expected-Shortfall-Beiträgen zu absurden Kapitalbeträgen führen können.
- Für eine verallgemeinerte Pareto-Verteilung mit ξ > 0 ist das k-te Moment unendlich, sobald k ≥ 1/ξ. Der Erwartungswert ist für ξ < 1 definiert und beträgt β / (1 − ξ).
- Die an 28 jährliche Maximalverluste des S&P von 1960 bis zum 16. Oktober 1987 angepasste Verteilung ist eine heavy-tailed Fréchet-Verteilung mit ξ̂ = 0,27 und unendlichem viertem Moment. Das spricht dafür, dass die zugrunde liegende Verlustverteilung heavy-tailed ist.
- Bei 56 halbjährlichen S&P-Maxima ist der geschätzte Formparameter ξ̂ = 0,36 und der Rand noch schwerer als bei den Jahresmaxima.
- Unter der Annahme einer exakten verallgemeinerten Pareto-Verteilung der Exzesse über u gilt für x ≥ u die Schwanzwahrscheinlichkeit gleich der Schwanzwahrscheinlichkeit über u mal (1 + ξ(x − u) / β) hoch −1/ξ.
- Der Tail-Schätzer von Smith (1987) ersetzt ξ und β durch ihre Schätzer und die Schwanzwahrscheinlichkeit über u durch Nu / n. Er gilt nur für x ≥ u.
- Die dänischen Feuerversicherungsdaten umfassen 2156 Schäden über 1 Million Kronen von 1980 bis 1990 einschließlich, inflationsbereinigt auf 1985, als kombinierter Schaden von Gebäude, Inhalt und teilweise Betriebsausfall. Über der Schwelle von 10 Millionen Kronen sind ξ̂ = 0,50 und β̂ = 7,0 mit Standardfehlern 0,14 und 1,1, also ein sehr heavy-tailed Modell mit unendlicher Varianz.
- Bei den 521 vollständigen Wochen prozentualer AT&T-Verluste von 1991 bis 2000 liegen über der Schwelle 2,75 % genau 102 Überschreitungen. Die Schätzungen sind ξ̂ = 0,22 und β̂ = 2,1 mit Standardfehlern 0,13 und 0,34, nahe an einem unendlichen vierten Moment.
- Für ξ ≥ 0 geht das Verhältnis von Expected Shortfall zu Value at Risk gegen 1 / (1 − ξ), für ξ < 0 gegen 1, wenn die Quantilwahrscheinlichkeit gegen 1 geht.
- Ein linear ansteigender Mean-Excess-Plot spricht für einen positiven Formparameter, ein zur Horizontalen tendierender Plot für einen Formparameter nahe 0 und damit näherungsweise exponentielle Exzesse, ein linear fallender Plot für einen negativen Formparameter.
- Der Hill-Ansatz setzt einen Fréchet-Rand der Form langsam variierende Funktion mal x hoch −α mit Tail-Index α > 0 voraus. Für großes u verhält sich die mittlere Exzessfunktion von ln X wie 1/α.
- Die Standardform des Hill-Schätzers ist das Reziproke des Mittelwerts der Logarithmen der k größten Ordnungsstatistiken minus des Logarithmus der k-ten, für 2 ≤ k ≤ n.
- Bei den dänischen Feuerschäden liegen die Hill-Schätzungen von α zwischen 1,5 und 2 und damit ξ zwischen 0,5 und 0,67, sämtlich Modelle mit unendlicher Varianz. Die Pareto-Schätzung derselben Daten war ξ̂ = 0,50.
- Bei den positiven AT&T-Wochenverlusten liegen die Hill-Schätzungen von α für k von 2 bis 60 meist zwischen 2 und 4, also ξ zwischen 0,25 und 0,5, höher als die Pareto-Schätzungen über verschiedene Schwellen.
- Der Hill-Tail-Schätzer unter dem Modell C mal x hoch −α für x ≥ u lautet (k / n) mal (x / Xk,n) hoch −α̂. Ihm fehlt gegenüber dem Pareto-Tail-Schätzer ein freier Skalenparameter β.
- Die Maximum-Domain der Fréchet-Verteilung besteht aus den heavy-tailed Verteilungen mit regulär variierendem Rand vom Tail-Index α > 0. Ab einer bestimmten Ordnung existieren die Momente nicht mehr. Der Formparameter der Grenzverteilung ist ξ = 1/α, für Maxima wie für die Exzesse über hohe Schwellen.
- Die t-Verteilung mit ν ≥ 1 Freiheitsgraden hat den Tail-Index ν und liegt in der Maximum-Domain der Fréchet-Verteilung mit Formparameter 1/ν. Eine t-Verteilung mit vier Freiheitsgraden hat damit ξ = 0,25.
- Die inverse Gammaverteilung hat den Tail-Index α und liegt in der Fréchet-Domain mit Formparameter 1/α.
- Gammaverteilung und verallgemeinerte inverse Gauß-Verteilung mit ψ > 0 liegen in der Gumbel-Domain. Für ψ = 0 ist die verallgemeinerte inverse Gauß-Verteilung invers gamma und damit Fréchet.
- Univariate verallgemeinerte hyperbolische Verteilungen haben keine Potenzränder, außer dem Grenzfall der t-Verteilung, weil ihre Mischverteilung in der Gumbel-Domain liegt.
- Nach Breiman bestimmt bei einem Produkt unabhängiger nichtnegativer Faktoren der regulär variierende Faktor den Tail-Index des Produkts, sofern der andere Faktor ein etwas höheres Moment besitzt. Die Schwanzwahrscheinlichkeit des Produkts verhält sich wie dieses Moment mal der Schwanzwahrscheinlichkeit des schweren Faktors.
- Hat der radiale Anteil einer sphärischen Verteilung einen regulär variierenden Rand mit Index α, dann auch jede Komponente im Absolutbetrag. Endliche Momente aller Ordnungen von R schließen einen regulär variierenden Rand der Komponenten aus.
- In einer normalen Varianzmischung verdoppelt die Quadratwurzel den Tail-Index: ist die Mischvariable regulär variierend mit Index α, haben die Komponenten den Index 2α. Die inverse Gammaverteilung mit Parametern ν/2 erzeugt so den Tail-Index ν der t-Verteilung. Liegt die Mischverteilung in der Gumbel-Domain, haben die Komponenten keinen Potenzrand.
- Der Tail-Index κ der stationären Verteilung eines GARCH(1,1) löst den Erwartungswert von (α1 Z² + β) hoch κ/2 gleich 1. Bei α1 = 0,2 und β = 0,75 beträgt er ungefähr 4,4 für gaußsche Innovationen, 3,5 für eine t-Verteilung mit 8 und 2,7 für eine mit 4 Freiheitsgraden. Bei α1 = 0,1 und β = 0,85 sind es 9,1; 5,8 und 3,4, bei α1 = 0,05 und β = 0,95 sind es 21,1; 7,9 und 3,9.
- Schwerere Innovationsverteilungen machen bei festen GARCH-Parametern den stationären Rand schwerer. Ein kleinerer ARCH-Koeffizient und ein größerer GARCH-Koeffizient machen ihn bei fester Innovation leichter.
- Ist der radiale Anteil einer elliptischen Verteilung regulär variierend mit Tail-Index α > 0, ist der Koeffizient der oberen und unteren Tail Dependence das Verhältnis zweier Integrale von cos hoch α, im Zähler ab π/2 minus arcsin der Korrelation und im Nenner ab 0, jeweils bis π/2.
- Bei der multivariaten t-Verteilung ist dieser Tail-Index des radialen Anteils gleich der Freiheitsgradzahl ν.
- Bei den AT&T-Wochenverlusten ist ein Verlust über 15 % im angepassten Poisson-Modell ein Ereignis mit Rate 2,5 je Zehnjahreszeitraum, grob ein Vierjahresereignis. Das Zehnjahresniveau, definiert als ein Verlust je zehn Jahre, ist ein Wochenverlust von rund 20 %.
- Der Hill-Schätzer ist für positive Formparameter gebaut. Die Schätzer von Pickands und von Dekkers, Einmahl und de Haan schätzen ein allgemeines ξ. In empirischen Vergleichen schneidet der zweite besser ab als der Pickands-Schätzer.
- Kommen die Daten nicht aus einem regulär variierenden Rand, ist die Hill-Methode ungeeignet. Serielle Abhängigkeit kann den Hill-Schätzer verderben, ebenso den Pareto-Schätzer.
- Im selbstanregenden Modell mit vorhersagbaren Marken steigen in einer Anregungsphase sowohl die Intensität der Schwellenüberschreitungen als auch die Größe der Exzesse. Die bedingte Exzessverteilung ist verallgemeinert Pareto mit Skala β + α v*(t).
- Der bedingte Erwartungswert dieser Exzessverteilung ist (β + α v*(t)) / (1 − ξ) und folgt derselben Selbstanregung wie die Intensität.
- Gaußsche Vektoren haben paarweise keine Tail Dependence. Ihre komponentenweisen Maxima werden im Limes unabhängig, die Konvergenz ist extrem langsam. Die multivariate t-Verteilung hat strikt positive Tail Dependence, sodass die gemeinsamen Maxima abhängig bleiben und die univariaten Ränder gegen Fréchet-Verteilungen mit Parameter 1/ν gehen.
- Ist die obere Tail Dependence 0, ist die Grenzcopula der Maxima die Unabhängigkeitscopula. Der Koeffizient bleibt beim Übergang in die Extremwertcopula erhalten und beträgt 2 mal (1 − A(1/2)). Für die austauschbare Galambos-Copula ist er 2 hoch −1/θ.
- Die bivariate Pareto-Verteilung mit Clayton-Survival-Copula hat als Grenzstruktur der Maxima die Galambos-Copula zwischen zwei Fréchet-Rändern. Die limitierende obere Schwellen-Copula der austauschbaren Galambos-Copula ist die Clayton-Survival-Copula.
- Austauschbare archimedische Copulas, deren Generator bei 0 regulär variierend mit negativem Index ist, haben die Clayton-Copula mit diesem Index als limitierende untere Schwellen-Copula. Die Clayton-Survival-Copula ist die entsprechende obere Grenze.
- Für hohe, ungefähr gleich wahrscheinliche Schwellen lässt sich die bedingte Verteilung oberhalb beider Schwellen durch eine Clayton-Survival-Copula auf zwei verallgemeinerten Pareto-Rändern annähern, unterhalb tiefer Schwellen durch eine Clayton-Copula auf zwei Pareto-Überlebensfunktionen.
- Bei den Dollarkursen gegen Euro und Yen, 1996 bis 2003, 2008 Tagesrenditen, ist die geschätzte Wahrscheinlichkeit eines gleichzeitigen Tagesfalls um mehr als 2 % gegen beide Währungen 0,000315, etwa ein 13-Jahres-Ereignis bei 250 Handelstagen. Die Randwahrscheinlichkeiten sind 0,0014 gegen den Euro und 0,0061 gegen den Yen. Die bedingte Wahrscheinlichkeit des Yen-Falls gegeben den Euro-Fall ist 0,23.
- Die marginalen Formparameter dieses Tail-Modells sind −0,049 mit Standardfehler 0,066 für den Dollar gegen den Euro und 0,095 mit Standardfehler 0,11 für den Dollar gegen den Yen, bei Schwellen 0,75 % und 1,00 % mit 189 und 126 Überschreitungen. Die Pareto-Skalen sind 0,33 und 0,38.
- Ein Stress auf den vierteljährlichen Maxima kann ein Tagesfall des Dollars um 4 % gegen den Euro oder um 5 % gegen den Yen sein. Die Wahrscheinlichkeit, dass im Quartal mindestens eines dieser Ereignisse eintritt, kommt aus der gemeinsamen Extremwertverteilung der Blockmaxima. Gleichzeitigkeit am selben Tag erfordert das schwellenbasierte Modell.
- Breymann, Dias und Embrechts (2003) bestätigen an hochfrequenten Wechselkursrenditen, dass die Clayton-Copula und ihre Survival-Copula die Abhängigkeit in den Rändern bivariater finanzieller Renditen beschreiben.
- Die Abhängigkeitsfunktion der t-Extremwertcopula ist für Freiheitsgrade 2, 4, 10 und 20 und für Korrelationen von −0,5 bis 0,9 in Schritten von 0,1 dargestellt. Für die Korrelation gegen 1 geht sie gegen die Komonotonie, für die Korrelation gegen −1 oder die Freiheitsgrade gegen unendlich gegen die Unabhängigkeit.
- Typische Kreditverlustverteilungen sind stark schief und haben einen relativ schweren oberen Rand: über die Jahre häufig kleine Gewinne und gelegentlich große Verluste.
- Das ökonomische Kapital eines Kreditportfolios wird oft mit dem 99,97-Prozent-Quantil der Verlustverteilung gleichgesetzt.
- Selbst eine Ausfallkorrelation von etwa 0,5 Prozent macht bei 1000 Krediten mit Ausfallwahrscheinlichkeit etwa 1 Prozent den rechten Rand wesentlich schwerer als Unabhängigkeit und verschiebt den Modus nach links.
- Bestimmt außerhalb der multivariaten Normalverteilung die Korrelation der kritischen Variablen die Ausfallkorrelation nicht vollständig, hat das ernsthafte Folgen für den Rand der Verteilung der Ausfallzahl M.
- Für Tail-Maße wie VaR und Expected Shortfall ist zu fürchten, dass ein fehlspezifiziertes Kreditmodell den Rand der Portfolioverlustverteilung unterschätzt.
- Eine Gauß-Copula kann die Wahrscheinlichkeit gemeinsamer großer Faktorausschläge unterschätzen. Bei 10 Freiheitsgraden statt der Normalverteilung steigt das 99-Prozent-Quantil der Ausfallzahl bei 10 000 Firmen in Gruppe A von 21 auf 118, in Gruppe B von 157 auf 589 und in Gruppe C von 2206 auf 3067.
- In großen Einfaktor-Bernoulli-Mischungen wird der Rand des Kreditverlusts im Wesentlichen vom Rand der Mischungsvariable getrieben.
- Bei gleichen ersten beiden Momenten π = 0,049 und π2 = 0,00313 unterscheiden sich Probit-Normal, Beta, Logit-Normal und Clayton erst nach dem 99-Prozent-Quantil deutlich. Logit-Normal hat den schwersten Rand.
- Eine höhere Asset-Korrelation verlängert den Rand ebenfalls: bei π = 0,50 Prozent und 10 000 Gegenparteien steigt q0,99(M) von 133 bei ρ = 2,58 Prozent auf 250 bei ρ = 9,21 Prozent.
- Systematisches Recovery-Risiko kann in einem schweren Abschwung den Loss Given Default nahezu verdoppeln und das ökonomische Kapital ähnlich erhöhen. Modelle der ersten Generation enthalten es nicht.
- Bei der Schätzung von Überschreitungswahrscheinlichkeiten und des Expected Shortfall eines Kreditportfolios entsteht das Problem seltener Ereignisse. Bei Niveau 0,99 verfehlen 99 Prozent der gewöhnlichen Monte-Carlo-Züge die Region über dem Quantil.
- Importance Sampling macht das seltene Ereignis unter der neuen Verteilung wahrscheinlicher. Beim Exponential Tilting wird der Kippparameter so gewählt, dass der Mittelwert unter der gekippten Verteilung gleich der hohen Schwelle ist.
- Für große abhängige Kreditportfolios stammt der größte Teil der Variation des Verlusts aus den Schwankungen der ökonomischen Faktoren. Importance Sampling muss deshalb auch die Faktorverteilung verschieben, nicht nur die bedingten Ausfälle.
- Der Rand der Ausfallzahl reagiert empfindlich auf die Ausfallwahrscheinlichkeit und besonders auf die Ausfallkorrelation, und diese Parameter sind nicht leicht zu schätzen. Die parametrische Form der Mischung ist dagegen von geringerer Bedeutung, sobald diese beiden Größen festliegen.
- Nach Frye (2000) kann der Loss Given Default in einem schweren Abschwung nahezu 100 Prozent über dem Normaljahr liegen, mit ähnlicher Wirkung auf das ökonomische Kapital. Modelle der ersten Generation enthalten dieses systematische Recovery-Risiko nicht.
- Die Skalierungsresultate aus Abschnitt 8.4.3 erlauben näherungsweise Risikomaße für große Portfolios von Firmen, die im S&P-System geratet sind, wie Beispiel 8.17 zeigt.
- Ausfallkorrelationen sind entscheidend für den Rand der Kreditverlustverteilung; weil sie die Verlustverteilung spürbar beeinflussen, wird untersucht, welche Korrelationen bedingt unabhängige Modelle überhaupt erzeugen können.
- Ein Motiv, Ausfallansteckung zu modellieren, ist die in den Daten beobachtete Häufung von Ausfällen um wirtschaftliche Rezessionen.
- Das, Duffie und Kapadia (2005) testen an etwa 2000 Firmen, ob bedingt unabhängige Modelle mit beobachtbaren makroökonomischen Faktoren den Grad der Häufung in großen Portfolios erklären, und finden keine wesentliche Häufung darüber hinaus; die Ergebnisse gelten als vorläufig.
- Ist die Schwellen-Copula C elliptisch, führt eine stärkere Abhängigkeit im Rand von C oder die Wahl höherer Asset-Korrelationen zu einer schwererschwänzigen Verteilung des Portfolioverlusts, der Summe der Ausfallindikatoren zum Horizont T.
- Importance Sampling ist besonders nützlich bei der Simulation seltener Ereignisse, etwa der Bewertung von CDO-Tranchen mit hohen Attachment Points.
- Beim Base-Correlation-Skew ist die implizite Asset-Korrelation für Senior-Mezzanine- und Senior-Tranchen recht hoch.
- Bei m = 500 und einem Jahr Horizont erhält die Verteilung des Ausfallanteils für positiven Interaktionsparameter a1 mehr Masse in den Rändern, weil eine ungewöhnlich hohe oder niedrige Ausfallzahl die Intensität der übrigen Firmen weiter erhöht oder senkt.
- Bei nahezu fester Einjahres-Ausfallwahrscheinlichkeit von 0,03199 steigt das 0,99-Quantil des Ausfallanteils von 0,054 bei a1 = 0 auf 0,072 bei a1 = 1 und auf 0,19 bei a1 = 3. Die Quantile q0,9, q0,95 und q0,975 steigen von 0,044, 0,046 und 0,05 auf 0,096, 0,128 und 0,156.
- Ein stilisiertes Faktum operationeller Verluste ist, dass die Schadenhöhen heavy-tailed sind. Weitere stilisierte Fakten sind zeitlich zufälliges Auftreten und eine über die Zeit stark schwankende Häufigkeit.
- Der fortgeschrittene Messansatz verlangt, dass potenziell schwere Tail-Verluste erfasst werden, bei einem Soliditätsstandard von einem Jahr und 99,9 Prozent Konfidenz, vergleichbar dem IRB-Ansatz für Kreditrisiko.
- Ein Sammelfenster von einem Jahr gibt besonders bei seltenen, aber bedeutenden Tail-Ereignissen ein unvollständiges Bild.
- Bei Moscadelli (2004) haben sechs der acht Geschäftsfelder einen geschätzten Tail-Index ξ größer als 1, das Modell hat dann einen unendlichen Mittelwert. ξ reicht von 0,85 für Asset Management bis 1,39 für Commercial Banking.
- Die Normalapproximation unterschätzt das Verlustpotenzial jenseits des 90-Prozent-Quantils. Für schwerere Ränder als die Exponentialverteilung, etwa Lognormal oder Pareto, reicht auch die übersetzte Gamma-Approximation nicht; dann kommen übersetzte F-, inverse Gamma- oder verallgemeinerte Pareto-Verteilungen in Betracht.
- Genügen die Schäden der zusammengesetzten Poisson-Annahme, passt die verallgemeinerte Pareto-Verteilung hohe Quantile besser als Normal- und Gamma-Approximation, gezeigt für λ = 100 mit Lognormal(1, 1) und mit Pareto(4, 1).
- Operationelles Risiko hat für eine Bank keine Upside. Die Definition umfasst Rechtsrisiko sowie Betrug, IT-Ausfälle, Abwicklungsfehler, Rechtsstreitigkeiten und externe Ereignisse wie Flut, Feuer, Erdbeben oder Terror und schließt strategisches und Reputationsrisiko aus.
- Theorem 10.21: Unter einer exponentiellen Momentenbedingung an die Zählverteilung, endliche Summe von (1 + ε) hoch k mal pN(k) für ein ε > 0, erbt die zusammengesetzte Summe das potenzartige Randverhalten einer regulär variierenden Schadenverteilung mit Index α ≥ 0. Der Quotient der Überlebensfunktionen strebt gegen λ.
- Das gilt allgemeiner für subexponentielle Verteilungen.
- Bei Pareto-Schäden bleibt der Rand der aggregierten Verteilung asymptotisch Pareto mit demselben Index.
- Für die negative Binomialverteilung verhält sich der Rand der zusammengesetzten Summe asymptotisch wie (α/β) mal dem Schadenrand, wenn der Schadenrand die Form x hoch −α mal einer langsam variierenden Funktion hat.
- Bei λ = 100 und lognormalen Schäden Lognormal(1, 1) fällt der aggregierte Rand wie ein Lognormal-Rand. Die verallgemeinerte Pareto-Verteilung erfasst die Randmerkmale in diesem Fall und bei Pareto-Schäden.
- Die Panjer-Rekursion für λ = 100 und Lognormal(1, 1) schätzt das 99,9-Prozent-Quantil mit 735, sehr nahe an der GPD-Schätzung. Jenseits von 0,999 werden Rundungsfehler wichtig und der geschätzte Rand driftet ab.
- Für α < 1 ist die stabile Verteilung St(α, 1, γ, 0) eine Verteilung auf der positiven Halbachse, eine positive stabile Verteilung.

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
- Für nicht-repetitive Verluste mit niedriger Wahrscheinlichkeit und hoher Schwere ist vor der statistischen Analyse besondere Vorsicht nötig. Eine typische Erfassungsschwelle liegt bei etwa 10 000 Euro.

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
- Bei α gleich 0,90, 0,95, 0,975, 0,99 und 0,995 liegt das t-VaR bei 137,1, 190,7, 248,3, 335,1 und 411,8, das normale VaR bei 162,1, 208,1, 247,9, 294,3 und 325,8. Der t-Expected-Shortfall liegt bei 223,4, 286,3, 356,7, 465,8 und 563,5, der normale bei 222,0, 260,9, 295,7, 337,2 und 365,8.
- Bei EK erreicht die Stichprobenkurtosis täglich 31,20 und wöchentlich 14,40. Tages-, Wochen- und Monatsdaten der zehn Dow-Jones-Titel scheitern an den Tests auf multivariate Normalität.
- BMW und Siemens hatten am 19. Oktober 1987, am 16. Oktober 1989 und am 19. August 1991 gleichzeitig große negative Renditen, jeweils in volatilen Marktphasen.
- In der Clayton-Copula mit m = 100, marginaler Intensität 0,02 und erstem Ausfall nach vier Monaten ist der Ansteckungseffekt auf die Intensität bei einer Einjahres-Ausfallkorrelation von 2 Prozent stärker als bei 0,5 Prozent.
- Die Mean-Excess-Plots von Typ 1, n = 162, und Typ 2, n = 80, steigen ungefähr linear. Typ 3, n = 175, läuft ab einer Schwelle von eins aus. Die gepoolte Reihe hat n = 417 und überdeckt die Unterschiede. Der abgebildete Zeitraum ist 1992 bis 2001.
- Genannte Verlustfälle sind der Rogue-Trading-Verlust von 691 Millionen Dollar bei Allfirst Financial, der Vergleich von 484 Millionen Dollar bei Household Finance wegen irreführender Verkaufspraktiken und der auf 140 Millionen Dollar geschätzte Verlust der Bank of New York aus den Anschlägen vom 11. September.
- Schätzungen des für operationelles Risiko allokierten Kapitals großer internationaler Banken liegen bei 2 bis 7 Milliarden Dollar, nach deFontnouvelle und Koautoren (2003).
- Barings verband unzureichende interne Kontrollen, Betrug und ein externes Ereignis, das Erdbeben von Kobe.
- Abbildung 10.6, n = 100 000 Ziehungen von λ = 100 und Pareto(4, 1), zeigt lineares Randverhalten; die GPD-Schwelle ist u = 50. Abbildung 10.5 verwendet Lognormal(1, 1), n = 100 000 und die Schwelle u = 650.
- Der Rekordprozess der Schadenhöhen ist ein inhomogener Poisson-Prozess mit Intensität gleich der Hazardrate der Schadenverteilung. Als Rekorde nennt der Text den größten Tagesverlust von Dollar gegen Yen, den teuersten Hurrikan, den zweitgrößten Verlust durch internen Betrug und die größte Tagesänderung eines Credit Spreads.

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
