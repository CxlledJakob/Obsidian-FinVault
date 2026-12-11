---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/14 - Marktzyklen/14 - Marktzyklen|14 - Marktzyklen]]"
weitere_hauptthemen: []
unterthema: "Zyklusstruktur"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-11
---

# Konjunkturzyklus


## Kurzdefinition

- Komplexe charakteristische Wurzeln eines AR(2) erzeugen das Verhalten stochastischer Konjunkturzyklen und sind in ökonomischen Zeitreihenmodellen deshalb üblich.
- Die saisonbereinigte vierteljährliche zivile US-Arbeitslosenquote von 1948 bis 1993 bewegt sich gegenzyklisch zu den US-Konjunkturzyklen: sie steigt schnell und fällt langsam.
- Aktien mit ausgeprägter Volatilität von Umsatz, Gewinn und Dividenden heißen zyklische Aktien; die gesamtwirtschaftliche Aktivität wirkt deutlich auf ihre Performance, und ihre Bewertung hängt von einer genauen Prognose des Konjunkturzyklus ab.

## Kernaussagen

- Hamilton (1989) modelliert aperiodische Übergänge zwischen Zuständen einer Volkswirtschaft mit einer verborgenen Markov-Kette.
- Im Markov-Switching-AR(4) des realen US-GNP entspricht Zustand 1 Quartalen mit positivem Wachstum, also Expansionen, und Zustand 2 Quartalen mit negativem Wachstum, also Kontraktionen.
- Die mittlere Wachstumsrate beträgt 0,965 in der Expansion und −1,288 in der Kontraktion.
- Eine Kontraktion dauert im Mittel etwa 3,69 Quartale, rund ein Jahr, eine Expansion etwa 11,31 Quartale, rund drei Jahre.
- Der Austritt aus einer Kontraktion, Wahrscheinlichkeit 0,286, ist wahrscheinlicher als der Eintritt, Wahrscheinlichkeit 0,118.
- Die Dynamik unterscheidet sich zwischen Expansion und Kontraktion. Der AR-Koeffizient von x_{t−2} liegt bei 0,029 beziehungsweise 0,628.
- Die Reihe ist die saisonbereinigte vierteljährliche Wachstumsrate des realen US-GNP vom zweiten Quartal 1947 bis zum ersten Quartal 1991. Die Mehrheit der Wachstumsraten ist positiv, negative Quartale sind selten, und die Posterior-Standardabweichungen der Kontraktionsparameter sind deshalb groß.
- Im TAR-Modell entspricht ein Sprung der Quotenänderung Δx_{t−2} um 0,1 oder mehr typischerweise der Kontraktionsphase, in der staatliche Eingriffe und industrielle Umstrukturierung wahrscheinlich sind.
- Das AR(2) dieses Kontraktionsregimes hat komplexe charakteristische Wurzeln und damit mögliches zyklisches Verhalten; die Chance eines Wendepunkts steigt, und Kontraktionsphasen bleiben tendenziell kürzer als Expansionsphasen.
- Im Markov-Switching-Modell steht s_t = 1 für die expansiven Phasen und s_t = 2 für die Kontraktionen; die bedingten Mittel der Quotenänderung sind −0,10 und 0,31.
- Die Wahrscheinlichkeit, aus der Expansion in die Kontraktion zu wechseln, ist 0,084, die Wahrscheinlichkeit der Rückkehr aus der Kontraktion in die Expansion 0,126.
- Der Prognosevergleich trennt die Ursprünge danach, ob die US-Wirtschaft zum Prognosezeitpunkt in einer Kontraktion oder in einer Expansion ist.
- Der Prognosegewinn der nichtlinearen Modelle für die vierteljährliche US-Arbeitslosenquote gegenüber dem linearen Modell konzentriert sich auf Ursprünge, an denen die Wirtschaft in der Kontraktion ist.
- In Expansionen schlägt das lineare Modell sowohl das TAR als auch das Markov-Switching-Modell.
- Während der Kontraktionen sind staatliche Eingriffe und industrielle Umstrukturierung am wahrscheinlichsten und können die Nichtlinearität der Arbeitslosenquote erzeugen.
- Diese Phasen wiegen für die Prognose besonders, weil ökonomische Prognosen in Kontraktionen mehr beachtet werden.
- Graham und Dodd rieten 1934, das Kurs-Gewinn-Verhältnis mit einem Gewinnmittel von mindestens fünf, besser sieben oder zehn Jahren zyklisch zu bereinigen, damit der Konjunkturzyklus die Bewertung nicht hin- und herwirft.
- Schreiben Anleger die Vergangenheit fort, sind sie im Boom zu optimistisch und im Abschwung zu pessimistisch; ein Gewinnmittel, das länger ist als der Geschäftszyklus, soll auf die wahre Ertragsfähigkeit lenken.
- Der zehnjährige Durchschnitt der ausgewiesenen Gewinne dient dazu, vom Geschäftszyklus zu abstrahieren.
- Graham hält fest, dass der Markt aus Maulwurfshügeln Berge mache, gewöhnliche Wechselfälle zu großen Rückschlägen übersteigere und dass schon mangelndes Interesse Kurse absurd tief drücken könne.
- Anleger versuchen weiterhin, den Zyklus zu prognostizieren, statt ihn aus dem Kurs-Gewinn-Verhältnis herauszurechnen, obwohl die zyklische Bereinigung seit 1934 vorliegt.
- Historisch hat der Konjunkturzyklus in den USA weder die absolute Aktienrendite noch die Überrendite von Aktien gegenüber Anleihen vorhergesagt; in Seitwärtsmärkten mit niedriger Inflation wird er deutlich wichtiger, und seine eigentliche Kraft liegt in der Sektorrotation.
- Theoretisch beeinflusst der Zyklus die Gewinne und die Gewinne die Aktien; die Empirie 1984–2003 stützt das für die Assetklasse nicht.
- A priori ist aus der vergangenen Wirtschaftsleistung wenig Vorhersagbarkeit zu erwarten, weil der Aktienmarkt als vorausschauend gilt. Der ISM als Wachstumsproxy hat auf 1, 3 und 12 Monaten adjustierte R² von 0,00.
- Nachlaufendes Gewinnwachstum erklärt immerhin etwa 5 Prozent der Einjahres-Aktienrendite, t = 1,80, aber nichts Signifikantes bei der Überrendite; das spricht für adaptive Gewinnerwartungen.
- Ohne Befund blieben Zinskurvensteigung, OECD-Frühindikator, Konsens-BIP, DrKW-MCI, prognostiziertes Gewinnwachstum und Earnings Momentum. Von 36 Regressionen war nur der OECD-Frühindikator bei der Dreimonats-Überrendite signifikant, R² 0,02, und das gilt als Data-Mining-Artefakt.
- Eine Verlängerung einzelner Variablen zurück bis 1960 ändert diese Schlüsse nicht.
- Japan 1984–2003 zeigt keinen zyklischen Einfluss. Nach der Blase erklären die Indikatoren bis zu 20 Prozent der Einjahresrenditen; negative Koeffizienten wirken als Mean-Reversion-Proxy, also Kauf von Aktien gegen Anleihen bei einbrechendem Wachstum.
- Konsensprognosen des BIP erklären in Japan 1991–2003 die Einjahres-Überrendite mit t = −2,7 und adjustiertem R² 0,21, die Einjahres-Aktienrendite mit t = −2,1 und 0,14.
- In den dismal years, einem Seitwärtsmarkt über 17 Jahre, im Text 1964–1982 und in der Tabelle 1964–1981, erklärt die Zinskurvensteigung 15 Prozent der Einjahres-Aktienrendite, t = −3,01; der ISM bleibt bei t = −0,79 und R² 0,08 ohne nutzbaren Befund.
- Aus dem Zyklus allein folgt kein automatisches Übergewichten von Aktien gegenüber Anleihen. Innerhalb des Aktienmarkts erklären ISM und MCI je über 20 Prozent der relativen Einjahresrendite von US-Grundstoff gegen US-Versorger.
- Für Japan nach der Blase wird beschrieben, dass der Markt aufhört, anleihengetrieben zu sein, und gewingetrieben wird; viele Rallys fielen mit Aufschwüngen zusammen. Gleichlaufende Indikatoren taugen wenig, weil die Regressionen die Renditen verzögern.
- Wer US-Aktien wegen eines zyklischen Aufschwungs kauft, hat in der untersuchten Stichprobe keine Grundlage.
- Benner beobachtete, dass Geschäftshochs einem wiederholten Muster von 8, 9 und 10 Jahren folgen.
- Für die Tiefs unterscheiden sich zwei Folgen, und Rezessionen und Depressionen wechseln sich ab. Die Panikjahre 1819, 1837, 1857 und 1873 folgen 16-18-20. Benner legte auf die weniger schweren schlechten Zeiten 20-18-16; weniger schwere Aktienmarkttiefs scheinen aber dasselbe 16-18-20 zu folgen wie die großen Paniktiefs.
- Die Serie 8-9-10 erzeugt Fibonacci-Zahlen bis 377, mit höchstens einem Punkt Differenz: 8 gegen 8, 35 gegen 34, 54 gegen 55, 89 gegen 89, 143 gegen 144, 233 gegen 233 und 378 gegen 377.
- Benners Prognosen in Business Prophecies of the Future Ups and Downs in Prices von 1875 stützen sich vor allem auf Zyklen der Roheisenpreise und die Wiederkehr finanzieller Paniken.
- Auf Dow-Hochs ab 1902 im Rückblick, nicht als frühere Benner-Prognose, fallen 24. April 1902, 2. Januar 1910, 3. November 1919, 3. September 1929, 10. März 1937, 29. Mai 1946, 6. April 1956, 4. Februar 1965 und 11. Januar 1973, mit den Intervallen 8, 9, 10, 8, 9, 10, 8 und 9. Die Jahresspalte zum Hoch am 4. Februar 1965 ist mit 1964 bezeichnet.
- Dieselbe Zykluskonfiguration wie zur Zeit des Textes gab es zuletzt in den 1920ern, parallel zum letzten Auftreten einer fünften Elliott-Welle vom Cycle-Grad. Es sind feste Zyklen, nicht Elliott, und ob sie künftige Hochs immer treffen, bleibt offen.
- Brown und Hopkins: über ein Jahrhundert oder länger gehorchen die Preise einem allmächtigen Gesetz, dann gilt ein neues. Ein Krieg, der den Trend in einer Ordnung auf neue Höhen geworfen hätte, lenkt ihn in einer anderen nicht ab. Dieses Gesetz ist für die Autoren die Beziehung des Goldenen Schnitts.
- Die Commercial Revolution 950–1350 ist die erste neue Sub-Millennium-Welle nach dem Millennium-Bärenmarkt. 1350–1520 ist Welle zwei. Die erste Grand-Supercycle-Welle fällt mit der Capitalist Revolution 1520–1640 zusammen, der Hochpunkt der Preise um 1650 ist Grand-Supercycle-Welle zwei. Die dritte beginnt bei Rohstoffen um 1760 und fällt mit der Industrial Revolution 1750–1850 zusammen.
- Rohstoffpreistrends gehen ähnlichen Aktienpreistrends nach Gertrude Shirk im Allgemeinen um etwa ein Jahrzehnt voraus. Deshalb passen der Rohstoffbeginn um 1760 und der Aktienmarktbeginn um 1789 zusammen.
- Der Index von Brown und Hopkins, von Warsh erweitert, beruht auf einem Warenkorb menschlicher Bedürfnisse von 950 bis 1954. An Industrieaktien ab 1789 gespleißt, zeigt er ein Fünf-Wellen-Muster.
- Hat die etwa 200-jährige Grand-Supercycle-Welle ihren Lauf fast vollendet, können drei Supercycle-Wellen, zwei abwärts und eine aufwärts, über ein oder zwei Jahrhunderte eine Phase geringen Wachstums bilden. Das Wellenprinzip legt die Wahrscheinlichkeit und den relativen Grad nahe, nicht exakte Bedingungen.
- Der menschliche Fortschritt bewegt sich in Stößen, nicht im glatten Uhrwerk Newtons, und diese Stöße treten auf allen Graden auf. Sie sind selbst Teil des Uhrwerks, gebunden an wiederholte Form und nicht an eine zeitliche Periodizität.
- Sektorrotation bezeichnet zyklische Muster im Aktienmarkt in verschiedenen Wirtschaftsregimen. Für die Aktienpositionierung ist entscheidend, ob die Wirtschaft in Kontraktion, Erholung, Expansion oder nachlassendem Wachstum steht.
- In einer Rezession fährt man den Industriesektor zurück und geht long Basiskonsum, etwa Procter & Gamble und Coca-Cola. In einer Wachstumsphase geht man long Industrie, weil das Land wahrscheinlich Ressourcen zum Aufbau nutzt.
- Abbildung 8.3 ordnet der Kontraktion Gesundheit, Telekommunikation, Basiskonsum und Versorger zu.
- Der Erholung ordnet sie Finanzwerte, Grundstoffe, zyklischen Konsum und Technologie zu.
- Der Expansion ordnet sie Industrie, Energie, Grundstoffe und Technologie zu.
- Dem nachlassenden Wachstum ordnet sie Finanzwerte, Telekommunikation, Basiskonsum und Versorger zu.
- Die Gewinne zyklischer Firmen schwanken mit der Wirtschaft: Sie steigen im Boom und sind in der Rezession gedrückt. Autofirmen berichten in schlechten Zeiten niedrige oder negative Gewinne.
- Solange die Gewinne nicht negativ sind, kann man das kurzfristige Gewinnwachstum anheben, wenn Firma und Wirtschaft gedrückt sind und eine schnelle Erholung erwartet wird, und es senken, wenn ein Boom die Gewinne aufbläht und eine Abschwächung erwartet wird.
- Die Genauigkeit des Werts hängt dann an der Treffsicherheit der Makroprognose. Das lässt sich kaum vermeiden, weil eine zyklische Firma ohne Annahmen über das künftige Wirtschaftswachstum schwer zu bewerten ist.
- Das Gewinnwachstum in Wendepunktjahren lässt sich an der Erfahrung dieser Firma oder ähnlicher Firmen in früheren Rezessionen schätzen.
- Friedman vertrat, dass Änderungen der Geldmenge die meisten Schwankungen der Wirtschaft erklären, die er den Konjunkturzyklus nennt, in der Zeit nach der industriellen Revolution.
- Änderungen der Wachstumsrate der Geldmenge beeinflussen den Konjunkturzyklus und damit Kurse und Renditen der Wertpapiere. Konjunkturzyklen können von den Märkten vorweggenommen werden und schlagen sich deshalb in den Wertpapierkursen nieder.
- Die Große Depression war nach Friedman nicht die Folge eines Börsenkrachs oder fallender Nachfrage. Das seien Symptome, nicht die Ursache. Der Fehler war die Geldpolitik: die Geldmenge sank infolge von Bankenzusammenbrüchen, und die Fed erhöhte die Geldbasis nicht, obwohl sie es hätte tun müssen.
- Keynesianer hielten die Fiskalpolitik für wirksamer gegen Rezessionen als die Geldpolitik, weil die IS-Kurve steil ist und Zinsänderungen die Unternehmensinvestition kaum treffen. Zusätzliche Bundesausgaben können eine träge Wirtschaft oder eine Rezession anregen, und auch Defizite können nötig sein.
- Eine höhere Geldmenge hebt das Einkommen, und das ist ein realer Gewinn, soweit Arbeitslosigkeit bestand. Gemeinsame lockere Geldpolitik und expansive Fiskalpolitik heben das Realeinkommen, soweit das neue Einkommen unter dem Produktionsniveau bei Vollbeschäftigung liegt.
- Die geldpolitische Übertragung kann in der Depression reißen, wenn eine Liquiditätsfalle besteht oder die Investition auf den Zins nicht reagiert. Deshalb bevorzugten die Anhänger von Keynes für eine schnelle Erholung die Fiskalpolitik.
- Der Renditeabstand zwischen hoch- und niedriggradigen Anleihen verengt sich nahe dem Hoch des Zyklus und weitet sich im Tief.
- Die Verengung am Hoch wird entweder damit erklärt, dass das gute Geschäft die marginale Firma erreicht und die Zinszahlung sicherer macht, oder damit, dass euphorische Anleger alles kaufen; die Weitung im Tief folgt aus den entgegengesetzten Gründen.
- Die gesamtwirtschaftliche Aktivität hat einen deutlichen Einfluss auf zyklische Aktien, und ihre Bewertung hängt von einer zutreffenden Prognose des Konjunkturzyklus ab.
- Typische zyklische Aktien, deren Bewertung am Konjunkturzyklus hängt, sind die meisten Stahl-, Luftfahrt-, Automobil-, Eisenbahn- und Investitionsgüterwerte.
- Empirische Ausfallraten schwanken mit der Wirtschaft: sie sind in Rezessionen hoch und in Expansionsphasen niedrig.
- Ein erheblicher Teil dieser zeitlichen Variation lässt sich durch Schwankungen der BIP-Wachstumsraten erklären, mit steigenden Ausfallraten in Rezessionen und fallenden in der Erholung.
- Die von Standard & Poor’s oder Moody’s geschätzten Übergangsraten sind historische Durchschnitte über längere Zeiträume, die mehrere Konjunkturzyklen umfassen.
- Ratingagenturen setzen das Rating auf die durchschnittliche Kreditqualität durch den Konjunkturzyklus. Die Ausfallwahrscheinlichkeiten des Migrationsansatzes schätzen deshalb die durchschnittliche Ausfallwahrscheinlichkeit, unabhängig vom aktuellen wirtschaftlichen Umfeld.
- Für Point-in-Time-Schätzungen, die das aktuelle makroökonomische Umfeld abbilden, etwa bei der Bepreisung eines kurzfristigen Kredits, sind Anpassungen dieser langfristigen Durchschnitte nötig. Aktienkurse können dafür wie im KMV-Ansatz als zusätzliche Information dienen.
- Die Expected Default Frequency von KMV bildet das aktuelle makroökonomische Umfeld ab. Die Distance to Default steigt in Expansionsphasen, im Wesentlichen wegen höherer Aktienkurse, und fällt in Rezessionen.
- Die historischen Übergangswahrscheinlichkeiten von Moody’s und Standard & Poor’s reagieren relativ unempfindlich auf das aktuelle makroökonomische Umfeld. Die EDFs von KMV können deshalb über kurze Horizonte die besseren Prädiktoren der Ausfallwahrscheinlichkeit sein.

## Funktionsweise

- Bei einem Paar komplexer charakteristischer Wurzeln ist die mittlere Länge der stochastischen Zyklen k gleich 2π geteilt durch den Arkuskosinus von phi1 geteilt durch (2 mal der Wurzel aus minus phi2), mit dem Arkuskosinus im Bogenmaß.
- Schreibt man die komplexen Lösungen als a plus oder minus b i, dann gilt phi1 gleich 2a und phi2 gleich minus (a zum Quadrat plus b zum Quadrat), und k gleich 2π geteilt durch den Arkuskosinus von a geteilt durch den Betrag von a plus oder minus b i.
- Sind beide charakteristischen Wurzeln reell, lässt sich das AR(2) als ein AR(1) auf einem weiteren AR(1) lesen, und die Autokorrelation ist eine Mischung zweier exponentieller Abfälle; ist phi1 zum Quadrat plus 4 phi2 kleiner als 0, sind die Wurzeln ein konjugiert komplexes Paar und die Autokorrelation zeigt gedämpfte Sinus- und Kosinuswellen.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Die Aktienbewertung beginnt wie die Anleiheanalyse mit gesamtwirtschaftlichen Projektionen, danach folgt eine umfassende Bewertung der Branche, und schließlich wird die künftige Gewinnlage der Firma so weit wie möglich prognostiziert.
- Die meisten Blue Chips werden ähnlich wie zyklische Aktien beurteilt; die Probleme der Kursbestimmung zum Endzeitpunkt sind bei ihnen weniger bedeutsam, und auch zyklische Blue Chips zeigen keine weiten Bewegungen im ausgewiesenen Gewinn je Aktie.

## Risiken und Grenzen

- Künftige Rezessionen und Erholungen in die Cashflows einzubauen ist gefährlich: Der Fehler solcher Prognosen ist groß, Ökonomen sind sich selten einig, wann eine Erholung bevorsteht, und die meisten Rezessionszuordnungen erfolgen erst im Nachhinein.
- Eine Bewertung auf konkreten Makroprognosen macht es schwer zu trennen, wie viel der Empfehlung aus einer Fehlbewertung der Firma und wie viel aus dem Optimismus oder Pessimismus des Analysten über die Gesamtwirtschaft stammt.
- Der andere Weg führt die Ertragsschwankung über den Diskontsatz ein: Zyklische Firmen sind riskanter und erhalten höhere unlevered Betas oder höhere Fremdkapitalkosten.
- Für die Normalisierung der Gewinne geht man weit genug zurück, um einen ganzen Konjunkturzyklus zu decken, etwa fünf bis zehn Jahre.

## Beispiele

- Das angepasste AR(3) der saisonbereinigten vierteljährlichen Wachstumsrate des realen US-Bruttosozialprodukts von 1947.II bis 1991.I lautet rt gleich 0,0047 plus 0,348 rt−1 plus 0,179 rt−2 minus 0,142 rt−3 plus at, mit Residualstandardabweichung 0,0097.
- Die charakteristische Gleichung faktorisiert ungefähr als (1 plus 0,521 B) mal (1 minus 0,869 B plus 0,274 B zum Quadrat) gleich 0; für den quadratischen Faktor ist phi1 zum Quadrat plus 4 phi2 gleich minus 0,341 und damit kleiner als 0, was stochastische Konjunkturzyklen bestätigt.
- Die mittlere Länge dieser stochastischen Zyklen beträgt ungefähr 10,62 Quartale, also etwa 3 Jahre; die Rechnung mit den Beträgen der Wurzeln ergibt 10,65638.
- Trennt ein nichtlineares Modell Expansion und Kontraktion, dauern die Kontraktionen im Mittel etwa drei Quartale und die Expansionen etwa 3 Jahre; 10,62 Quartale sind ein Kompromiss zwischen diesen beiden Dauern.
- Dasselbe periodische Merkmal ist bei Wachstumsraten nationaler Volkswirtschaften verbreitet und findet sich ähnlich bei vielen OECD-Ländern.
- Das Modell (1 minus 0,6 B plus 0,4 B zum Quadrat) rt gleich at hat phi1 zum Quadrat plus 4 phi2 gleich minus 1,24 und damit zwei komplexe charakteristische Wurzeln; seine Autokorrelation zeigt gedämpfte Sinus- und Kosinuswellen.
- Die Lösungen des charakteristischen Polynoms des BSP-AR(3) sind 1,590253 plus 1,063882 i, minus 1,920152 und 1,590253 minus 1,063882 i, mit Beträgen 1,913308, 1,920152 und 1,913308.
- Typische zyklische Aktien sind die meisten Stahl-, Luftfahrt-, Automobil-, Eisenbahn- und Investitionsgüterproduzenten.
- Stabile und relativ rezessionssichere Aktien heißen defensive Aktien; Nahrungs- und Pharmafirmen gelten als defensiv, ihre Dividendenrenditen sind gewöhnlich niedrig, und ihre Aktien haben Wachstumspotenzial.
- Goldbergbau- und Brennereiaktien werden typischerweise ebenfalls als defensiv eingeordnet, und viele, besonders die Goldbergbauaktien, zahlen keine Dividenden.
- Die risikoarmen Income Shares amerikanischer Versorger sind gewöhnlich auch in Rezessionen stabil und relativ sicher; sie können Gewinne einbehalten und Kurssteigerungen zeigen, ihre Wachstumsraten bleiben aber durch die regulierte Rendite begrenzt.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-004-p058-p077|S. 58–77]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-012-p210-p229|S. 210–229]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-013-p229-p248|S. 229–248]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 590–609 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-032-p590-p609|S. 590–609]]
- Elliott Wave Principle_ Key to Market Behavior.pdf, S. 96–115 → [[Trading/Pilot/blocks/elliott-wave-principle/elliott-wave-principle-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 628–647 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-034-p628-p647|S. 628–647]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 96–115 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-006-p096-p115|S. 96–115]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 229–248 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-013-p229-p248|S. 229–248]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-016-p286-p305|S. 286–305]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 343–362 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-019-p343-p362|S. 343–362]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 343–362 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-019-p343-p362|S. 343–362]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 134–153 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-008-p134-p153|S. 134–153]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 305–324 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-017-p305-p324|S. 305–324]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 400–419 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-022-p400-p419|S. 400–419]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 419–438 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-023-p419-p438|S. 419–438]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 438–457 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-024-p438-p457|S. 438–457]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 514–533 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-028-p514-p533|S. 514–533]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 704–723 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-038-p704-p723|S. 704–723]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-039-p723-p742|S. 723–742]]

## Verwandte Themen
