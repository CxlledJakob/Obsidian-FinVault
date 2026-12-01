---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Risikomessung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-01
---

# Volatilitätsrisiko


## Kurzdefinition


## Kernaussagen

- Wären die Preise so eng an die Fundamentalwerte gebunden, wie die Effizienzmarkthypothese behauptet, müsste das Ausmaß der Preisänderungen dem Ausmaß der Änderungen der Fundamentaldaten ähneln. Studien zeigen, dass die Preise weit volatiler sind als die Fundamentaldaten.
- Wird der Fundamentalwert als Barwert künftiger Dividenden definiert, können Änderungen dieses Fundamentalwerts die hohe Volatilität der Preise nicht erklären.
- Die Technologieaktienblase, die im Frühjahr 2000 platzte, und die Blase der japanischen Aktienkurse in den späten 1980er Jahren sind Beispiele für Preisbewegungen, die sich nicht durch Änderungen des Fundamentalwerts erklären lassen.
- Die Effizienzmarkthypothese sagt große Preisänderungen nur voraus, wenn wesentliche neue Information in den Markt kommt. Die Evidenz stimmt dem nicht zu.
- Der Börsenkrach vom Oktober 1987 war nicht von Nachrichten begleitet, die einen Kursrückgang von mehr als 20 Prozent gerechtfertigt hätten.
- Eine Studie von Cutler von 1991, die Shleifer zitiert, untersuchte die 50 größten Ein-Tages-Preisbewegungen seit dem Ende des Zweiten Weltkriegs. Viele dieser Ereignisse waren nicht mit wesentlichen Nachrichten verbunden.
- Roll zeigte, dass Schwankungen im Preis von Frozen-Orange-Juice-Futures oft ohne Entwicklungen beim Wetter auftraten, dem wichtigsten fundamentalen Einfluss dieses Markts.
- Roll zeigte außerdem, dass Bewegungen einzelner Aktien oft nicht mit Unternehmensnachrichten verbunden sind.
- Behavioral Finance bietet knappe Erklärungen der überschüssigen Marktvolatilität wie auch der Überschussrenditen von Strategien auf veralteter Information.
- Das Capital Asset Pricing Model verwendet nur einen Risikofaktor, die Volatilität einer Aktie relativ zum Marktindex. Fama und French ersetzen es durch ein Modell mit drei Risikofaktoren.
- Die Rendite eines Wertpapiers kann von seiner Volatilität abhängen; das GARCH-M-Modell setzt dafür eine Risikoprämie in die Mittelgleichung, M steht für GARCH in the mean.
- Ein einfaches GARCH(1,1)-M lautet rt gleich mü plus c mal sigma t quadrat plus at, mit derselben Varianzgleichung wie ein GARCH(1,1); c heißt Risikoprämienparameter.
- Ein positives c bedeutet, dass die Rendite positiv mit ihrer Volatilität zusammenhängt. Andere Formen sind c mal sigma t und c mal dem Logarithmus der bedingten Varianz.
- Für die monatlichen S&P-500-Überschussrenditen von Januar 1926 bis Dezember 1991 lautet die Schätzung rt gleich 0,0055 plus 1,09 mal sigma t quadrat plus at und sigma t quadrat gleich 0,0000876 plus 0,123 mal a, t minus 1, quadrat plus 0,849 mal sigma, t minus 1, quadrat.
- Die Standardfehler der beiden Mittelparameter sind 0,0023 und 0,818, die der Varianzparameter 0,0000251, 0,0205 und 0,0196; die Risikoprämie ist positiv, aber auf dem 5-Prozent-Niveau nicht signifikant.
- In S-Plus heißen die drei Prämienspezifikationen var.in.mean, sd.in.mean und logvar.in.mean.
- In Nelsons EGARCH für die täglichen CRSP-Überschussrenditen steht die bedingte Varianz ebenfalls als Regressor in der Mittelgleichung; die geschätzte Risikoprämie c ist minus 3,361 mit Standardfehler 2,026, negativ und statistisch insignifikant.
- Die serielle Abhängigkeit der bedingten Varianz schreibt über die Risikoprämie serielle Korrelationen in die Renditereihe.
- Diese Value-Manager meinen mit Risiko die Aussichten für Gewinnmargen und Bilanz, nicht die Preisvolatilität des Marktes.
- Sie richten sich auf das Geschäftsrisiko und behandeln die Aktienvolatilität mit der Geringschätzung, die sie nach Montier verdient.
- Keynes und Graham teilten den Glauben an wertbasiertes Investieren und erkannten zugleich die Gefahren übermäßiger Volatilität.
- Sie kennzeichnen den Markt insgesamt als bipolar, also als manisch-depressiv.
- Risikomanager arbeiten mit nachlaufender Korrelation und Volatilität und raten bei fallenden Märkten als Erste zum Verkauf der Positionen.
- Keynes und Graham waren sich der exzessiven Volatilität bewusst, die die Märkte plagt und den Anlegern Schmerz bereitet, und zugleich dessen, dass diese Preisvolatilität die Quelle der Outperformance ist.
- Keynes: Die Tagesschwankungen der Gewinne bestehender Anlagen, offensichtlich flüchtig und unbedeutend, haben einen völlig übertriebenen und sogar absurden Einfluss auf den Markt.
- Keynes: Eine konventionelle Bewertung aus der Massenpsychologie kann sich heftig ändern durch eine plötzliche Meinungsschwankung aus Faktoren, die den voraussichtlichen Ertrag kaum verändern.
- Keynes: Weitgehend sind es die Schwankungen, die die Schnäppchen hervorbringen, und die Unsicherheit aus den Schwankungen, die andere daran hindert, sie zu nutzen.
- Graham: Je weiter die Schwankungen und je länger sie in eine Richtung anhalten, desto schwerer ist es, den Anlagegesichtspunkt zu bewahren.
- Die Fußnote hält fest, dass das Thema exzessiver Volatilität später in früher Behavioral-Finance-Arbeit von Robert Shiller aufgenommen wurde, Shiller (1992).
- Graham setzt Beta nicht mit Risiko gleich: Preisvariabilität ja, Risiko nein; echtes Risiko ist der Verlust von Qualität und Ertragskraft durch wirtschaftliche Änderungen oder schlechteres Management, nicht der prozentuale Kursrückgang relativ zum Markt in einer Periode.
- Die bewährten Value-Manager sorgen sich um Geschäftsrisiko, nicht um Preisvolatilität.
- Der Anleger mit soliden Aktien soll nach Graham sizable Rückgänge und sizable Anstiege erwarten und die Notierungen nutzen oder ignorieren.
- Das US-Value-Portfolio hat seit 1988 eine Standardabweichung von 17,7 Prozent, das Portfolio mit hohem prognostiziertem Wachstum eine von 25,1 Prozent.
- Die CAGRs sind mit 13,7 Prozent und 14,0 Prozent fast gleich, sodass Value auf risikobereinigter Basis deutlich geschlagen hätte.
- Montier wendet das gegen die Behauptung, Value-Aktien seien riskanter.
- Keines der Value-Portfolios erzeugt eine negative absolute Rendite, global wie in den USA, in Europa und in Japan, was Montier als Schutz und nicht als höheres Risiko liest.
- Beta ist keine gute Beschreibung von Risiko: das CAPM unterschätzt Niedrig-Beta-Renditen, überschätzt Hoch-Beta-Renditen, und langfristig besteht im Wesentlichen kein Zusammenhang zwischen Beta und Rendite.
- Graham: Beta misst vergangene Kursschwankungen. Preisvariabilität ist nicht Risiko; echtes Anlagerisiko ist der Verlust von Qualität und Ertragskraft durch die Wirtschaft oder das Management.
- Unter den 600 größten US-Aktien seit 1963 und in Europa 1986 bis 2006 lieferte niedriges Beta höhere Renditen als hohes Beta.
- Ein Minimum-Varianz-Portfolio schlug den Marktindex mit höherer Rendite und niedrigerem Risiko.
- Die Fundamentalindizes hatten im Schnitt 53 Basispunkte weniger Volatilität und trotzdem 278 Basispunkte p.a. mehr Rendite als die kapitalisierungsgewichteten MSCI-Indizes.
- Die Branche ersetzt die Varianz der Renditen durch den Tracking Error; niedriges und hohes Beta verlieren darin ihre Bedeutung, und der Marktindex wird zum risikofreien Bezug.
- In Markturbulenz ist die historische Volatilität voraussichtlich ein schlechter Führer, weil die Modelle die jüngeren Bedingungen fortschreiben.
- Die Volatilitäten könnten sich gegenüber den aktuellen Niveaus leicht verdoppeln oder verdreifachen. Zusammen mit einer Unterschätzung aus unpassenden Korrelationen um 20 bis 30 Prozent droht ein Desaster.
- Die historische Volatilität des S&P 500 ist auf allen gezeigten Maßen gefallen. Die Unterschätzung des im Aktienmarkt gerade eingegangenen Risikos ist potenziell massiv.
- Alle Hedgefonds-Stile scheinen Geld zu verlieren, wenn die Volatilität steigt oder der Aktienmarkt fällt; ein gemeinsamer Treiber ist der Verkauf von Volatilität.
- Hohe Gebühren sind für Pensionsfonds schwer zu rechtfertigen, wenn der Verkauf von Volatilität der eigentliche Performancetreiber ist.
- Der Ausstieg aus diesen gleichgerichteten Positionen verheißt nichts Gutes, und Fonds von Hedgefonds liefern bei medianen Korrelationen von 0,65 keinen Diversifikationsnutzen.
- Unter den Rohstoffindizes 1991–2005 hat der GSCI mit 6,3 Prozent eine höhere Volatilität als der DJ-AIG mit 4,4 und der CRB mit 2,9 Prozent.
- Andrew Lo schrieb 2012, Buy and Hold funktioniere nicht mehr, die Volatilität sei zu bedeutend, und fast jedes Asset könne plötzlich viel riskanter werden.
- Berkshire Hathaway verlor seit 1998 zweimal fast 50 Prozent seines Marktwerts.
- Schwere Marktverluste können Anleger zur Überreaktion bringen und vorübergehende Rückschläge dauerhaft machen, wenn sie Positionen vorzeitig schließen.
- Wegen zunehmender Integration und Korrelation schützt eine Diversifikation über mehrere Anlageklassen nicht mehr vor schweren Verlusten; El-Erian sagte, Diversifikation allein reiche nicht mehr, um Risiko zu dämpfen.
- Mandelbrot: auch ohne Autokorrelation der Preise ist die Volatilität über die Zeit korreliert, große Ausschläge clustern, überdurchschnittliche Bewegungen werden wahrscheinlich, die Richtung bleibt unbekannt; CAPM und verwandte Modelle unterschätzen das Marktrisiko und das Kapital, das Institute halten sollten.
- Das größte Problem des Black-Scholes-Modells ist die Ungenauigkeit bei extremen Kursbewegungen: die zugrunde liegende Lognormalverteilung kann die Wahrscheinlichkeit riskanter Ereignisse um den Faktor 10 unterschätzen.
- Kandasamy und Koautoren zeigten 2014, dass steigende Marktvolatilität das Cortisol der Anleger anhaltend erhöht und sie risikoaverser macht; physiologische Verschiebungen der Risikopräferenz können Marktinstabilität mitverursachen.
- Preismodelle gaben manchen Nutzern ein falsches Sicherheitsgefühl; Merrill Lynch warnte nach LTCM 1998, mathematische Risikomodelle könnten mehr Sicherheit vortäuschen, als gerechtfertigt ist, und die Abhängigkeit solle begrenzt werden, damals hörte niemand darauf.
- Schwellenländer fügen vor allem zusätzliche Volatilität und Unsicherheit hinzu, was im Allgemeinen unerwünscht ist.
- Von Januar 1975 bis Dezember 2011 hatte der GSCI 6,1 Prozent Jahresrendite bei 19,3 Prozent Standardabweichung, fünfjährige Treasury Bonds 7,7 Prozent bei 4,3 Prozent.
- CTA-Anleger erzielten nach Gebühren wenig mehr als Treasury Bills und trugen dabei eine Volatilität wie bei Aktien.
- Buyout-Fonds waren deutlich riskanter als der S&P 500 und hatten historisch signifikant höhere Überschussrenditen.
- Nach Higson und Stucke (2012) gibt es über die 28 Jahre bis 2008 einen Abwärtstrend der absoluten Buyout-Renditen.
- Die Überschussrenditen der Buyout-Fonds wurden großteils von den besten 10 Prozent der Fonds getragen, die sich im Voraus schwer erkennen ließen.
- Venture-Capital-Fonds hatten über 40 Jahre 13,4 Prozent Jahresgewinn gegen 12,4 Prozent beim S&P 500 und 14,4 Prozent beim S&P SmallCap Growth, bei höherer Volatilität.
- Goetzmann und Kumar (2008) finden bei 60.000 US-Privatanlegern von 1991 bis 1996 unterdiversifizierte Portfolios, die hochvolatil sind.
- Die höhere Volatilität unterdiversifizierter Portfolios kann nach Goetzmann und Kumar (2008) die schlechten Timing-Entscheidungen der Anleger verschärfen.
- Kumar (2009) beschreibt Lotterieaktien als niedrig bepreist und mit hoher Volatilität oder hoher Schiefe.
- Privatanleger neigen dazu, überemotional auf Marktvolatilität zu reagieren.
- Aktien sind viel volatiler als Anleihen. Deshalb dominiert die Aktienbewegung das Risiko im 60/40, das mit einer Korrelation von 0,92 zum S&P 500 den größten Teil des Aktienmarktrisikos behält und aus Risikosicht überwiegend ein Aktienportfolio ist.
- Das 60/40 mit zwölfmonatigem absolutem Momentum behält dieselbe Rendite wie der normale MSCI-US-Index bei nur halber Volatilität.
- Volatilität und Korrelation sind von Natur aus instabil und nichtstationär. Eine Gewichtung mit dem Kehrwert der Volatilität übernimmt dieses Schätzrisiko.
- Gold hat im Parity-Portfolio die höchste Volatilität und wird deshalb nur mit 20 Prozent gewichtet, während Anleihen 40 Prozent erhalten.
- Die Differenz der Monatsrenditen des Parity-Portfolios mit und ohne absolutes Momentum zeigte 2008 bis 2009 etwas erhöhte Volatilität. Die durchschnittlichen Renditedifferenzen blieben über die Zeit konstant.
- Das einfache 60/40 senkt die Volatilität gegenüber einem reinen Aktieninvestment nur teilweise, weil die Aktienvariation den größten Teil der Portfoliovariation erklärt.
- Dividenden können ein Signal für die künftige Volatilität der Cashflows sein: Aufnahmen oder Erhöhungen gehen tendenziell einem Rückgang der Cashflow-Volatilität voraus, Kürzungen kündigen häufig höhere Volatilität an.
- Änderungen der Volatilität können die Kapitalkosten und damit den Aktienkurs beeinflussen; die akademisch dokumentierten Dividendensignale sind aber selten stark genug, um eine Erwartungsrevision auszulösen, die groß genug zum Handeln ist.
- Änderungen der Dividende hängen positiv mit der künftigen Profitabilität zusammen, was sinnvoll ist, wenn der Vorstand die Dividende als Quasi-Vertrag behandelt und sie nur bei Zuversicht in die künftigen Cashflows zusagt; die Evidenz für dieses Signal ist gemischt.
- Commodities sind die volatilste der vier Produktgruppen. Ohne die grundlegenden Treiber zu verstehen, kann man kurzfristig Geld verdienen; über die lange Frist ist das schädlich.
- Commodities haben eine höhere Volatilität als Devisen, Aktien und Festzins, und ihre Renditen waren höher. Relativ gesehen ist die Sharpe Ratio attraktiv, und vor der Finanzkrise 2008 bestand eine negative Korrelation.
- Von 1970 bis 2006 betrugen die annualisierten monatlichen stetigen Renditen und ihre Volatilität beim S&P GSCI 10,89 und 18,50, bei Aktien 10,39 und 15,20, bei Anleihen 8,42 und 10,34 und bei Cash 5,82 und 0,82.
- Spezialisierte Arbitrageure meiden unter Umständen extrem volatile Märkte. Diese bieten manchmal bessere Arbitragegelegenheiten, aber auch eine höhere Chance extremer adverser Ereignisse, deren Kosten für die Arbitrageure enorm sein können.
- Volatilität schreckt Arbitrage deshalb ab, selbst wenn sie mit erheblichen Gelegenheiten einhergeht. Arbitrageure wählen eher relativ ruhige Märkte.
- Diversifikation mildert dieses Problem nur begrenzt, wenn das Wissen spezialisiert ist. Zudem können die Korrelationen zwischen den Assetklassen, die Arbitrageure interessieren, in Krisen scharf steigen und den Schutz weiter schwächen.
- POs bewegen sich bei Zinsänderungen in dieselbe Richtung wie herkömmliche Hypotheken, aber mit größerer Volatilität, und eignen sich zur Zinsspekulation. IOs schwanken bei derselben Zinsänderung entgegengesetzt.
- Werden IOs oder POs durch Zinsschwankungen volatiler als erwartet, sind die Halter in Schwierigkeiten, weil sich die getrennten Stücke nicht zuverlässig wieder zur ursprünglichen Hypothek fügen lassen.
- Nach dem Oktober 1987 stoppt ein Fall des Dow Jones Industrial Average um 250 Punkte unter den Vortagesschluss den Handel für eine Stunde. Weitere 150 Punkte nach der Wiederaufnahme lösen einen zusätzlichen Halt von zwei Stunden aus. Für Anstiege jeder Größe gibt es keine entsprechende Regel. Die Bremsen reichen vom Halt des Futures-Handels bis zur Marktschließung und beschränken auch den Program Trading.
- Leerverkäufer tragen unbegrenztes Abwärtsrisiko. Nur wenige Anleger sind willens und fähig, es zu akzeptieren, und viele Institute, darunter alle Publikumsfonds, dürfen nicht leerverkaufen.
- Das Arbeitsministerium entschied 1979, der Prudent-Man-Standard aus ERISA von 1974 gelte für das ganze Portfolio und nicht für jedes einzelne Papier. Damit wurden Strategien möglich, die das Risiko Anlage für Anlage ignorieren.
- Risiko wird häufig fälschlich mit Volatilität gleichgesetzt. Betont wird dann das Risiko der Kursschwankungen, während das Risiko überteuerter, schlecht durchdachter oder schlecht geführter Anlagen außer Acht bleibt.
- Vorübergehende Kursschwankungen ohne Bezug zum inneren Wert sind nicht in derselben Weise ein Risiko wie dauerhafte Wertbeeinträchtigungen, und auch dann nur für bestimmte Anleger in bestimmten Lagen.
- Zufällige kurzfristige Marktvolatilität lässt sich nicht vermeiden. Anleger sollten mit Kursschwankungen rechnen und nicht in Papiere investieren, wenn sie etwas Volatilität nicht ertragen.
- Kauft man soliden Wert mit Abschlag, spielen kurzfristige Kursschwankungen auf lange Sicht nicht viel, weil der Wert sich letztlich im Kurs spiegelt. Die langfristige Wirkung der Schwankungen liegt der kurzfristigen Marktfolge entgegen: Kurzfristige Kursrückgänge erhöhen die Renditen langfristiger Anleger.
- Nahe Kursschwankungen zählen in drei Lagen: wer eilig verkaufen muss; Anleger in einem angeschlagenen Unternehmen, das kurzfristig Kapital aufnehmen muss; und die Opportunitätskosten, wenn man im Rückgang voll investiert ist und tiefer nicht nachkaufen kann.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien


## Risiken und Grenzen

- Steigen Volatilität und Korrelation, stoßen Fonds an ihre Limits und müssen verkaufen. Der Verkauf treibt die Volatilität weiter, ein VaR-Teufelskreis.
- Volatilität, die gemessen wird, während ein gemeinsamer Trade aufgebaut wird, ist fast sicher zu niedrig.
- Ändert sich die Volatilität zugleich mit der Korrelation, was äußerst wahrscheinlich scheint, ist die aus den Korrelationen berechnete VaR-Unterschätzung nur der Anfang.
- Ist die Marktvolatilität viel höher als erwartet, bricht die Theorie der Portfolio Insurance zusammen, weil sich Verluste von jeweils 3 Prozent wiederholen.
- Vergangene Börsenschwankungen sind kein nützlicher Leitfaden für die künftige Performance. Ein Rückgang von 3 Prozent bedeutet nicht, dass ein weiterer Rückgang bevorsteht.
- Der Markt bewegt sich nicht immer geordnet. Eröffnungskurse können mehrere Punkte über oder unter dem Vortagsschluss liegen, sodass sich die formula gesteuerten Futures-Geschäfte nicht ausführen lassen.
- Der Indexierungsboom fiel in einen Bullenmarkt. Von 1980 bis 1990 stieg das indexierte Vermögen von 10 Milliarden auf etwa 170 Milliarden Dollar. Dreht der Trend, wird das bloße Nachbilden des Marktes nicht mehr attraktiv erscheinen.

## Beispiele

- Am 19. Oktober 1987 fiel der S&P 500 um 22 Prozent an dem Tag und um über ein Drittel in anderthalb Tagen; der Brady Report schrieb ein Drittel der Verkäufe der Portfolio Insurance zu, die den Verkaufsdruck verstärkte.
- 1970 gab es fast keinen Handel in Finanzderivaten, 2004 betrugen ausstehende Kontrakte 273 Billionen Dollar; Derivate trugen zu LTCM, Orange County, Barings und der Krise 2007 bis 2008 bei.
- Praktiker ersetzten Black-Scholes längst durch ein realistischeres Binomialmodell; Akademiker zählen es weiter zu den großen Entdeckungen der modernen Finanztheorie.
- Eine fünfjährige Anleihe mit 10 Prozent Kupon, halbjährlicher Zinszahlung und Kauf zu pari 100 Dollar bringt 10 Prozent im Jahr, wenn die Zinsen unverändert bleiben und die Kupons zu 10 Prozent angelegt werden.
- Fallen die Zinsen sofort nach dem Kauf auf 5 Prozent, steigt diese Anleihe zunächst auf 121,88 Dollar, den Barwert der 10-Prozent-Kupons, diskontiert mit 5 Prozent über fünf Jahre. Der Verkauf brächte fast 22 Prozent Gewinn. Bis zur Fälligkeit gehalten liegt die annualisierte Rendite nur bei 9,10 Prozent, weil die Kupons zu 5 statt zu 10 Prozent wiederangelegt werden.
- Steigen die Zinsen sofort auf 15 Prozent, fällt der Kurs von pari auf 82,84 Dollar, ein Verlust von 17 Prozent. Über fünf Jahre gehalten steigt die Gesamtrendite auf 10,99 Prozent, weil die Kupons zu 15 Prozent wiederangelegt werden.
- In einem steigenden Markt fühlen sich viele wegen unrealisierter Kursgewinne reich. Langfristig sind sie voraussichtlich schlechter gestellt, als wenn die Kurse niedriger geblieben wären und die Renditen zusätzlicher Anlage höher.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 343–362 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-009-p153-p172|S. 153–172]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 286–305 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-016-p286-p305|S. 286–305]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 305–324 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-017-p305-p324|S. 305–324]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 324–343 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-018-p324-p343|S. 324–343]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 438–457 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-024-p438-p457|S. 438–457]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 609–628 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-033-p609-p628|S. 609–628]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 1–20 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-001-p001-p020|S. 1–20]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 39–58 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-003-p039-p058|S. 39–58]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 58–77 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-004-p058-p077|S. 58–77]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 153–172 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-009-p153-p172|S. 153–172]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 210–229 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-012-p210-p229|S. 210–229]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-007-p115-p134|S. 115–134]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-011-p191-p210|S. 191–210]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 96–115 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-006-p096-p115|S. 96–115]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 39–58 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-003-p039-p058|S. 39–58]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 58–77 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-004-p058-p077|S. 58–77]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-007-p115-p134|S. 115–134]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-006-p096-p115|S. 96–115]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-007-p115-p134|S. 115–134]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-008-p134-p153|S. 134–153]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-011-p191-p210|S. 191–210]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 229–248 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-013-p229-p248|S. 229–248]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 267–286 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-015-p267-p286|S. 267–286]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 343–362 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-019-p343-p362|S. 343–362]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 229–248 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-013-p229-p248|S. 229–248]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 286–305 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-016-p286-p305|S. 286–305]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 324–343 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-018-p324-p343|S. 324–343]]

## Verwandte Themen
