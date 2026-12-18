---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsmessung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-17
---

# Historische Volatilität


## Kurzdefinition

- Chang und Osler definieren die Volatilität V eines Marktes als die Standardabweichung der täglichen prozentualen Preisänderungen über die jüngsten 100 Handelstage.
- Volatilität ist mathematisch eine Standardabweichung, in Prozent, über ein Jahr.
- Volatilität ist ein statistisches Maß der Streuung der Renditen eines Assets und wird aus der Standardabweichung oder der Varianz dieser Renditen gewonnen.

## Kernaussagen

- Die herkömmliche Varianz ist σ²_t = E[(C_t − C_{t−1})² | F_{t−1}], mit C_t als Schlusskurs des t-ten Handelstags und F_{t−1} als der öffentlich verfügbaren Information.
- French, Schwert und Stambaugh (1987) schätzen die Volatilität niederfrequenter Renditen aus hochfrequenten Daten.
- Sind die Tages-Logrenditen weißes Rauschen, ist die bedingte Monatsvarianz n mal die Varianz einer Tagesrendite. Der Schätzer lautet σ̂²_m = [n/(n−1)] Σ_{i=1}^{n} (r_{t,i} − r̄_t)².
- Folgen die Tagesrenditen einem MA(1), kommt 2(n−1) Cov(r_{t,1}, r_{t,2}) hinzu. Geschätzt wird das durch die Summe der Produkte benachbarter, um den Monatsmittelwert zentrierter Tagesrenditen.
- Ein Monat hat grob 21 Handelstage. Die Stichprobe für Varianz und Kovarianz ist klein, und die Genauigkeit hängt von der Dynamik und der Verteilung der Tagesrenditen ab.
- Wird der Stichprobenmittelwert der Tagesrenditen null gesetzt, schätzt die Summe der quadrierten Tages-Logrenditen eines Monats die Monatsvolatilität.
- Für die Logrenditen des S&P 500 von Januar 1980 bis Dezember 1999 liegen die aus Tagesrenditen geschätzten Monatsvolatilitäten deutlich über denen eines GARCH(1,1) auf Monatsrenditen von Januar 1962 bis Dezember 1999. Für Oktober 1987 beträgt die Schätzung aus Tagesrenditen etwa 680.
- Garman und Klass (1980) definieren den Effizienzfaktor eines historischen Schätzers als das Verhältnis der Varianz des Schluss-zu-Schluss-Schätzers zur Varianz des jeweiligen Schätzers. Unter einem einfachen Diffusionsmodell ohne Drift beträgt er näherungsweise 2, 5,2, 6,2, 7,4 und 8,4 für ihre Schätzer i = 1, 2, 3, 5 und 6.
- Die gleichgewichtete Schätzung der Kovarianz vergangener Innovationen gibt jedem äußeren Produkt das Gewicht 1 durch (t minus 1) und setzt den Mittelwert der Innovationen auf null.
- Die exponentiell gewichtete Glättung verlagert das Gewicht auf die jüngeren Innovationen und dient als Benchmark der multivariaten Volatilitätsschätzung. Für Hang Seng und Nikkei 225 ist der Glättungsparameter etwa 0,9305. Die resultierenden Volatilitätsreihen sind glatter als die univariaten GARCH(1,1)-Reihen, bei ähnlichem Muster.
- Die rollierende Kovarianzschätzung im Beispiel von Euro, Yen, IBM und Dell benutzt ein Fenster von 69 Tagen, ungefähr die Zahl der Handelstage eines Quartals. Sie reagiert auf große Innovationen langsamer als das DCC-Modell: Anstieg und Abklingen der Modellvolatilität sind schneller.
- Die Stichprobenkorrelation der monatlichen Logrenditen von IBM und dem S&P 500 wird mit einem gleitenden Fenster von 120 Beobachtungen, also 10 Jahren, von Januar 1926 bis Dezember 1999 berechnet. Sie verändert sich über die Zeit und fällt in den jüngeren Jahren.
- Nach der Arbeit von Robert Shiller ist das Verhältnis der zehnjährigen Preisvolatilität zur zugrunde liegenden Fundamentalvolatilität um mehrere Größenordnungen größer als eins.
- Über die letzten zehn Jahre waren die Preise 14-mal so volatil wie die zugrunde liegenden Fundamentaldaten, die Dividenden. Die Fixierung auf die Kurzfrist erzeugt damit zu viel Volatilität.
- Diese übermäßige Volatilität setzt Fehlbewertungen und ist zugleich der Schmerz bei dem Versuch, sie auszunutzen.
- Die Suche nach einem Informationsvorsprung auf Tages-, Wochen-, Monats- oder Quartalsbasis treibt Anlagen zu extremen Hochs und Tiefs, weil Anleger Signal und Rauschen nicht trennen. Dieselbe Volatilität ist das, was langfristige Anleger zu nutzen suchen.
- Über den gemeinsamen Zeitraum 1991–2005 betragen Rendite und Standardabweichung: DJ-AIG 4,1 und 4,4 Prozent, GSCI 5,7 und 6,3, CRB 3,1 und 2,9.
- Der GSCI ist deutlich volatiler als die beiden anderen Indizes. Risikoadjustiert ist der CRB in dieser Stichprobe der beste Index, allerdings allein als Funktion des Zeitraums.
- Der GSCI ist zu 76 Prozent Energie, der DJ-AIG zu 33 Prozent und der CRB zu 18 Prozent; die höhere Volatilität des GSCI gehört zu dieser Energiekonzentration.
- Für Aktienoptionen ist der passende Input die Volatilität der künftigen Aktienrenditen; sie lässt sich aus historischen Aktienrenditen schätzen oder aus gehandelten Aktienoptionen ableiten.
- Die Aktienkursvolatilität ist eine vernünftige Schätzung der Wertspanne großer Projekte, die das aktuelle Geschäftsmodell nur ausweiten oder verlängern. Bei Projekten mit deutlich anderem Modell muss die Volatilitätsschätzung zur Wertspanne des neuen Geschäfts passen.
- Volatilität ist die Variabilität des künftigen Werts von S. Sie ist oft schwer präzise zu messen, aber ein inneres Merkmal des künftigen Projektwerts.
- Im Vertriebsbeispiel wird eine jährliche Volatilität von 50 Prozent angesetzt, bei zwei Jahren Restlaufzeit und einem risikolosen Zins von 0,15 Prozent.
- Als grobe Kalibrierung hat die durchschnittliche Large-Cap-Gesellschaft eine jährliche Aktienkursvolatilität von 35 bis 45 Prozent. Basiskonsumgüter liegen eher niedrig bei 30 bis 35 Prozent pro Jahr, Informationstechnologie oft bei 40 bis 50 Prozent pro Jahr, Biotechnologie und junge Technologieunternehmen bei 50 bis 100 Prozent pro Jahr.
- Für Shopify wurde die historische Aktienvolatilität von etwa 50 Prozent verwendet, weil die Realoptionen das aktuelle Geschäft ausweiten sollten. In der Sensitivität von S/X wird diese Volatilität nicht verändert, weil sie ein inneres Merkmal des Unternehmens ist.
- Die Aktienkursvolatilität kann die Wertspanne großer Projekte schätzen, die das aktuelle Geschäftsmodell nur ausweiten oder verlängern. Bei einem deutlich anderen Modell muss die Schätzung zur Wertspanne des neuen Geschäfts passen.
- Volatilität ist die Variabilität des künftigen Werts von S, oft schwer präzise zu messen und doch ein inneres Merkmal des künftigen Projektwerts. Für Aktienoptionen lässt sie sich aus historischen Aktienrenditen schätzen oder aus gehandelten Optionen ableiten.
- Höhere Volatilität erhöht den Optionswert, weil die Call-Option Abwärtsschutz hat: der Wert steigt mit dem möglichen S und fällt nicht entsprechend, wenn S zu niedrig für eine Ausübung ist.
- Branchen mit niedriger Volatilität haben wenig Realoptionswert. Beratungen tun sich schwer, große positive Überraschungen zu erzeugen, weil sie ihre Leistung im Wesentlichen stundenweise verkaufen.
- Die Nachschlagetabelle deckt nur Optionen mit zwei und drei Jahren ab, weil der Aufschub in kompetitiven Produktmärkten kurz ist.
- Risikobereinigter Carry berücksichtigt neben Carry und LIBOR-Differenz die Volatilität. Er schlägt einfache Carry-Trades tendenziell und ist in der Cross-Currency-Analyse nützlich. In jeder Gruppe will man das höchste Verhältnis von Carry zu Risiko.
- Tabelle 7.6, Bloomberg, Stand September 2013, Dreimonats-Carry aus LIBOR, 30-Tage-Volatilität und Carry-to-Risk. Zinsen und historische Volatilität ändern sich. Volatilität und Carry sind ständig in Bewegung, das Trading ist anzupassen.
- Unter den Neuseeland-Kreuzen hat NZD/EUR mit 0,26 das höchste Carry-to-Risk und ist im Korb der attraktivere Carry-Trade. Den Standardfehler der Stichprobe zu messen und die attraktivsten Paare im Ganzen zu finden, hilft in mean-reverting Carry-Strategien. Eine Regression kann die Renditen zusätzlich optimieren.
- AUD/USD: Carry 2,7 Prozent, 30-Tage-Volatilität 8,8 Prozent, Verhältnis 0,31. AUD/EUR: 2,8 Prozent, 9,2 Prozent, 0,31. AUD/JPY: 2,8 Prozent, 14,3 Prozent, 0,20. AUD/GBP: 2,4 Prozent, 8,7 Prozent, 0,28.
- NZD/USD: 2,6 Prozent, 11,8 Prozent, 0,22. NZD/EUR: 2,7 Prozent, 10,4 Prozent, 0,26. NZD/JPY: 2,7 Prozent, 15,6 Prozent, 0,17. NZD/GBP: 2,3 Prozent, 10,7 Prozent, 0,22.
- USD/BRL: 8,5 Prozent, 16,5 Prozent, 0,51. EUR/BRL: 8,6 Prozent, 20,3 Prozent, 0,42. JPY/BRL: 8,6 Prozent, 22,2 Prozent, 0,38. GBP/BRL: 8,2 Prozent, 20,3 Prozent, 0,40.
- USD/ZAR: 4,9 Prozent, 14,5 Prozent, 0,34. EUR/ZAR: 5,0 Prozent, 13,8 Prozent, 0,36. JPY/ZAR: 5,0 Prozent, 18,0 Prozent, 0,28. GBP/ZAR: 4,6 Prozent, 15,6 Prozent, 0,30.
- USD/RUB: 6,1 Prozent, 8,6 Prozent, 0,71. EUR/RUB: 6,2 Prozent, 6,2 Prozent, 1,00. JPY/RUB: 6,2 Prozent, 13,2 Prozent, 0,47. GBP/RUB: 5,8 Prozent, 7,0 Prozent, 0,83.
- Commodities haben eine höhere Volatilität als Devisen, Aktien und Festzins, und ihre Renditen waren höher. Die hohe Volatilität schreckt manche ab, relativ gesehen ist die Sharpe Ratio aber attraktiv.
- Von 1970 bis 2006, annualisierte monatliche stetige Renditen, betrugen Durchschnittsrendite und Volatilität bei Aktien 10,39 und 15,20, bei Anleihen 8,42 und 10,34, bei Cash 5,82 und 0,82 und beim S&P GSCI 10,89 und 18,50. Quelle: Goldman Sachs, Commodities as an Asset Class, 28. Juli 2007.
- Erwartete Renditen und Varianzen werden in der Praxis fast immer aus vergangenen Renditen geschätzt. Das unterstellt, dass vergangene Verteilungen künftige anzeigen. Haben sich die Eigenschaften der Anlage stark geändert, sind die historischen Schätzer keine guten Risikomaße.
- Folgen die Preise einer Power-Law-Verteilung, ist die Standardabweichung kein gutes Risikomaß und keine gute Basis für Wahrscheinlichkeiten. Volatilität und davon abgeleitete Maße wie das Beta unterschätzen das Risiko großer Bewegungen.
- Anlagen mit höherem Power-Law-Exponenten sind weniger riskant, weil Extremwerte seltener werden. Ein Exponent zwischen 0 und 2 erzeugt Extreme häufiger als eine Normalverteilung. Zwischen 1 und 2 entstehen stabile Pareto-Verteilungen mit unendlicher Varianz.
- Bei einer Normalverteilung mit 15 Prozent Standardabweichung und 10 Prozent Durchschnittsrendite im Jahr wird eine Rendite über 40 Prozent nur einmal in 44 Jahren erwartet, über 55 Prozent einmal in 740 Jahren und über 85 Prozent einmal in 3,5 Millionen Jahren. Tatsächlich werden diese Schwellen viel häufiger überschritten.
- Bei einem Power-Law-Exponenten von 2 liegt eine Rendite über 25 Prozent einmal in 6 Jahren, über 50 Prozent einmal in 24 Jahren und über 100 Prozent einmal in 96 Jahren. Verdoppelt sich die Renditeschwelle, vervierfacht sich der Abstand.
- Fama schätzte 1965 den Exponenten für Aktien auf 1,7 bis 1,9. Spätere Studien finden höhere Exponenten an Aktien- und Devisenmärkten. Gabaix, Gopikrishnan, Plerou und Stanley untersuchen 2003 in Nature 500 Aktien von 1929 bis 1987 und kommen auf einen Exponenten der Aktienrenditen von etwa 3.
- Die Varianz im Black-Scholes-Modell ist eine Jahresvarianz der Logarithmen der Assetpreise. Bei serieller Korrelation von null sind Varianzen linear in der Zeit: eine aus Monatspreisen geschätzte Varianz wird mit 12 annualisiert, eine aus Wochenpreisen mit 52.
- Die jährliche Standardabweichung der US-Aktienkurse von 1926 bis 2010 beträgt 20 Prozent. Daraus folgen die Standardfehler der historischen Risikoprämie: 5 Jahre 20 geteilt durch Wurzel 5 gleich 8,94 Prozent, 10 Jahre 6,32 Prozent, 25 Jahre 4,00 Prozent, 50 Jahre 2,83 Prozent. Für vernünftige Standardfehler braucht es sehr lange Renditehistorien; bei 10 und 20 Jahren ist der Standardfehler fast so groß wie oder größer als die Prämie selbst.
- Diese Standardfehler sind wahrscheinlich zu niedrig, weil sie unkorrelierte Jahresrenditen unterstellen. Empirisch sind Renditen über die Zeit korreliert, der Standardfehler also größer.
- Tabelle 7.4, Dimson, Marsh und Staunton, Credit Suisse Global Investment Returns Sourcebook 2011, 1970 bis 2010, Aktien minus langfristige Staatsanleihen, geometrisches Mittel, arithmetisches Mittel, Standardfehler und Standardabweichung in Prozent: Australien 5,9, 7,8, 1,9, 19,8; Belgien 2,5, 4,9, 2,0, 21,4; Kanada 3,7, 5,3, 1,7, 18,2; Dänemark 2,0, 3,4, 1,6, 17,2; Finnland 5,6, 9,2, 2,9, 30,3; Frankreich 3,2, 5,6, 2,2, 22,9; Deutschland 5,4, 8,8, 2,7, 28,4; Irland 2,9, 4,9, 1,9, 19,8; Italien 3,7, 7,2, 2,8, 29,6; Japan 5,0, 9,1, 3,1, 32,8; Niederlande 3,5, 5,8, 2,1, 22,2; Neuseeland 3,8, 5,4, 1,7, 18,1; Norwegen 2,5, 5,5, 2,7, 28,0; Südafrika 5,5, 7,2, 1,9, 19,6; Spanien 2,3, 4,3, 2,0, 20,8; Schweden 3,8, 6,1, 2,1, 22,3; Schweiz 2,1, 3,6, 1,7, 17,6; Großbritannien 3,9, 5,2, 1,6, 17,0; USA 4,4, 6,4, 1,9, 20,5; Welt ohne USA 3,8, 5,0, 1,5, 15,5; Welt 3,8, 5,0, 1,5, 15,5.
- Der Standardfehler jeder Schätzung in Tabelle 7.4 ist hoch, obwohl der Zeitraum sehr lang ist. In Schwellenländer-Aktienmärkten mit kurzer Historie und sehr großen jährlichen Standardabweichungen ist das Rauschen noch größer.
- Die historische realisierte Volatilität ist die realisierte Volatilität der Vergangenheit. Sie ist der übliche Start für die Schätzung der künftigen realisierten Volatilität, die in das Preismodell gehört.
- Lag die Volatilität eines Kontrakts über zehn Jahre nie unter 10 und nie über 30 Prozent, ist eine Schätzung von 5 oder 40 Prozent ohne außergewöhnliche Umstände kaum sinnvoll. Die Spanne von 10 bis 30 Prozent bleibt weit. Die Historie ist ein Start, keine Grenze des Möglichen.
- Die gebräuchlichste Rechnung bei börsengehandelten Kontrakten nimmt Settlement-zu-Settlement-Änderungen. Eine tägliche Standardabweichung von 1,04 Dollar meint 1,04 Dollar vom Settlement eines Tages zum Settlement des nächsten. Die High-Low- oder Open-Close-Spanne kann größer oder kleiner sein.
- Tägliche Intervalle bei börsengehandelten Kontrakten zählen in der Regel nur Geschäftstage, weil nur dann Kurse sich ändern. Bei fünf Handelstagen je Woche deckt eine 50-Tage-Volatilität etwa zehn Wochen ab.
- Die 250-Tage-Volatilität, die 52-Wochen-Volatilität und die 12-Monats-Volatilität decken je etwa ein Jahr ab, gerechnet aus täglichen, wöchentlichen und monatlichen Änderungen. Bei den meisten Underlyings ändert das Intervall das Ergebnis nicht stark. Große Tagesbewegungen bei unveränderter Woche sind die Ausnahme.
- Die 250-Tage-Volatilität des S&P 500 von 2003 bis 2012, gerechnet aus täglichen, wöchentlichen und vierwöchentlichen Änderungen, ergibt keine identischen Graphen, aber ähnliche Verläufe. Es gibt keinen klaren Beleg, dass ein Intervall durchgängig höhere oder niedrigere Volatilität liefert.
- Fünf Tage sind eine sehr kleine Stichprobe, analog zu fünf Münzwürfen. Händler wollen vor drastischen Schlüssen über die Volatilität eher 20, 50 oder 100 Tage sehen. Eine Feiertagswoche kann eine ruhige Stichprobe erklären, ohne dass die bisherige Volatilitätsschätzung falsch wird.
- Wenn der Handel stetig ist oder kein klares tägliches Settlement existiert, nennt Natenberg als andere Schätzer Parkinson 1980, Garman und Klass 1980 und Beckers 1983.
- Beim Gold war in den dreieinhalb Jahren bis Juli 2012 eine Änderung der Acht-Wochen-Historie, gerechnet über 40 Handelstage, um 4 Prozentpunkte nichts Ungewöhnliches.
- Unter den Eingaben eines theoretischen Optionsmodells ist nur die Volatilität nicht direkt am Markt beobachtbar. Liegt eine Datenbank historischer Kursänderungen der Aktie vor, lässt sich daraus eine Schätzung der Volatilität bilden.
- Im Black-Scholes-Modell ist diese Volatilität die jährliche Standardabweichung des Aktienkurses in Prozent. Einmal gewählt, bleibt sie über die Laufzeit der Option konstant.
- Weil die realisierte Volatilität über die Laufzeit einer Option Änderungen der impliziten Volatilität schließlich dominiert, beginnt eine Prognose der künftigen realisierten Volatilität oft bei der historischen Volatilität.
- Historische Volatilität soll meist eine künftige Volatilität schätzen und wird deshalb meist mit der Stichproben-Standardabweichung berechnet, also mit dem Nenner n minus 1 statt n.
- Ist die gesamte Grundgesamtheit bekannt, teilt die Populations-Standardabweichung durch n. Eine Stichprobe aus einer größeren Grundgesamtheit verfehlt eher extreme Punkte, deshalb wäre die Schätzung der Streuung der Grundgesamtheit zu niedrig. Der kleinere Nenner n minus 1 vergrößert die Schätzung.
- Die Datenpunkte sind Preisrenditen, entweder die prozentuale Änderung, neuer Preis minus alter Preis geteilt durch den alten Preis, oder häufiger die logarithmische Änderung, der Logarithmus des neuen Preises durch den alten.
- Die Periodenlänge darf beliebig sein. Bei börsengehandelten Kontrakten beruhen die Renditen gewöhnlich auf der Änderung von einem Tagessettlement zum nächsten.
- Die meisten Berechnungen der historischen Volatilität setzen den Mittelwert der Preisrenditen auf null, unabhängig vom tatsächlichen Mittelwert.
- Zwei Tagescharts über 80 Handelstage können dieselbe Close-to-Close-Volatilität von 28 Prozent haben und trotzdem Spiegelbilder sein: einmal fallen die Schwankungen, einmal steigen sie. Ein Preismodell rechnet in beiden Fällen mit denselben 28 Prozent.
- Anfangs- und Endpreis liegen in beiden Charts bei 100. Für die Rechnung werden 80 Kalendertage bis zum Verfall angesetzt und jeder Tag als Handelstag gezählt, also ohne Wochenenden und Feiertage.
- Über lange Zeiträume liegt die durchschnittliche historische Volatilität eines Basiswerts fast immer unter der durchschnittlichen impliziten Volatilität desselben Marktes.
- Der FTSE 100 kann über die 13 Wochen vom 16. März 2012 bis zum Juni-Verfall nur eine Volatilität haben. Sie lässt sich erst im Rückblick als historische Volatilität über dieses Fenster berechnen und ist vorher unbekannt.
- Die Histogramme täglicher prozentualer Preisänderungen von Januar 2003 bis Dezember 2012 weisen als Volatilität 20,81 Prozent für den S&P 500, 35,67 Prozent für Rohöl, 10,52 Prozent für den Euro gegen den Dollar und 5,81 Prozent für den Bund aus.
- Über die zehn Jahre 2003 bis 2012 erreichte die 50-Tage-Volatilität des VIX gelegentlich Höhen von fast 200 Prozent und fiel selten unter 50 Prozent. Abgebildet sind die 50- und die 250-Tage-Volatilität.
- Der VIX kann sich über kurze Zeiträume verdoppeln oder verdreifachen. VIX-Futures sind weniger volatil als der Index, weil sich Futurepreise langsamer ändern als der Indexpreis.
- Die 50-Tage-Volatilität des Frontmonats liegt selten so hoch wie die des Index. Die rückwärtigen Monate werden fortschreitend weniger volatil, im Einklang mit der zusammenlaufenden Termstruktur.
- Im Vergleich der 30-Tage-Preisänderung des S&P 500 mit der realisierten Volatilität derselben 30 Tage, Stichprobe 2003 bis 2012, liegen mehr Hochvolatilitätsfälle links der Nulllinie und mehr Niedrigvolatilitätsfälle rechts. Die Korrelation beträgt minus 0,3895.
- Ein theoretischer Händler, der dynamisch absichert, sollte seine Erwartung an die VIX-Volatilität an die historische Volatilität des absichernden Futures knüpfen, nicht an die des Index.
- Volatilität wird gewöhnlich als Stichprobenstandardabweichung berechnet, und es ist üblich, einen Mittelwert von null anzunehmen.
- Volatilität ist eine stetig verzinste Rendite; Exponential- und Logarithmusfunktion werden deshalb für gleichartige Rechnungen benutzt.
- Die geschätzte Standardabweichung ist stets größer als die Populationsstandardabweichung.
- Zwischen der Rechnung mit dem tatsächlichen Mittelwert und mit Mittelwert null besteht nur ein sehr kleiner Unterschied.
- Die Volatilität des CAL-AMR-Spreads ist von 2000 bis 2003 erheblich gesunken.
- Im Wendepunkt-Beispiel für General Motors wird die lokale Volatilität über ein Fenster von 20 Tagen definiert, mit einem Annualisierungsfaktor von 16.
- Ein lokales Maximum ist ein Wendepunkt, wenn der Kurs danach so weit fällt, dass der Betrag der negativen Rendite größer ist als ein festgelegter Bruchteil dieser lokalen annualisierten Renditevolatilität. Ein lokales Minimum ist ein Wendepunkt, wenn der anschließende Anstieg eine Rendite über diesem Bruchteil ergibt.
- Der voreingestellte Bruchteil ist 30 Prozent. Bei 25 Prozent der lokalen Volatilität kommen vier zusätzliche lokale Extrema gegenüber 30 Prozent hinzu, bei 20 Prozent acht zusätzliche gegenüber dem 30-Prozent-Kriterium, jeweils ohne den Reihenendpunkt.
- Zwei lokale Gipfel und Täler Mitte 1997, die das 30-Prozent-Kriterium nicht erkennt, liefern in wenigen Tagen etwa minus 4 Prozent, eine sehr hohe annualisierte Rate.
- Extreme des Spreads schwanken stark. Extreme zu projizieren ist deshalb mit großer Unsicherheit behaftet; daraus folgt der Bedarf an einer erheblichen Marge von 20 Prozent.
- Als die Volatilität in manchen Branchen sank, Versorger nach Gatev und anderen, wurden Regeln auf der rohen Standardabweichung unbrauchbar, weil die erwartete Rendite eines Trades unter die Transaktionskosten sank.
- Die Standardabweichung wird aus allen Daten gerechnet, und weil quadriert wird, erhalten die Extremwerte proportional mehr Gewicht als die übrigen Beobachtungen.
- Die für die Spread-Reversion maßgebliche Volatilität ist die Interstock-Volatilität, also die Volatilität der relativen Preisbewegungen zwischen den Aktien.
- Die Spread-Rendite ist die Rendite der gekauften Aktie minus die Rendite der verkauften Aktie, bei gleich großen Dollar-Einsätzen und Messung der Rendite nur auf die Long-Seite.
- Die Spread-Volatilität ist die Wurzel aus V[A] plus V[B] minus 2 V[A, B], mit A und B als den beiden Aktienrenditen.
- Die Kovarianz der beiden Aktienrenditen entscheidet, ob die Spread-Volatilität kleiner, größer oder gleich der Volatilität einer der beiden Aktien ist.
- Sind die beiden Aktien identisch, ist die Kovarianz gleich der Varianz und die Spread-Volatilität null, weil der Spread selbst identisch null ist.
- Sind die Aktien unkorreliert, Kovarianz null, ist die Spread-Volatilität die Wurzel aus V[A] plus V[B] und damit größer als jede der beiden Einzelvolatilitäten.
- Haben zwei unkorrelierte Aktien ähnliche Volatilität, liegt der Aufschlag bei etwa 40 Prozent, weil die Wurzel aus 2 ungefähr 1,414 ist.
- Für unkorrelierte Aktien liegt die Spread-Volatilität zwischen der Wurzel aus 2 mal der kleineren und der Wurzel aus 2 mal der größeren Einzelvolatilität.
- Bei perfekt positiver Korrelation ist der Spread konstant und die Spread-Volatilität null.
- Bei perfekt negativer Korrelation, A gleich minus B, ist die Spread-Varianz das Vierfache der Einzelvarianz und die Spread-Volatilität doppelt so groß wie die Einzelvolatilität; für Statistical Arbitrage ist das fast der Gral der Spread-Beziehungen.
- Eine um null pendelnde Preisdifferenz darf nicht als Preis behandelt werden, weil sie leicht unendliche Renditen zeigt. Die Spread-Volatilität wird aus der Reihe der Spread-Renditen gerechnet.
- Ohne aktienspezifische Ereignisse sollte höhere Interstock- oder Spread-Volatilität aus einem gut kalibrierten Modell höhere Renditen erzeugen.
- Für die Reversionschance, die man aus dem durchschnittlichen Niveau der Spread-Volatilität abliest, spricht die kürzere, lokalere Sicht. Ein längeres Fenster spiegelt eher die Amplitude eines fast vollständigen Zyklus.
- Ratsam ist, die lokale Volatilität über eine Spanne von Fenstern oder lokalen Gewichtungsschemata zu schätzen und sich auf kürzere Intervalle und das durchschnittliche Niveau zu konzentrieren. Alltägliche Schwankung der Schätzung kann weitgehend Artefakt sein.
- Für den Aktienpreis bei Warrant-Verfall setzt Thorp eine Lognormalverteilung an, deren Varianzparameter a aus vergangenen Preisänderungen geschätzt wird. Ein mittlerer Anstieg von 10 Prozent je Jahr wird durch 12 mal (m plus a zum Quadrat durch 2) gleich 0,1 angenähert, wenn die Zeit in Monaten gezählt wird.
- Eine historische Studie auslaufender Warrants an der American Stock Exchange findet, dass sie in den letzten etwa zwei Jahren vor Verfall viel zu teuer gehandelt werden: elf Warrants verloren vom Kauf 18 Monate vor Verfall bis 2 Monate vor Verfall im Schnitt 46,0 Prozent, eine Jahresrate von 34,5 Prozent.
- Eine gängige Annahme setzt den künftigen Aktienpreis lognormal um den heutigen Preis, mit Trend und Varianz proportional zur Zeit. Plausible Schätzungen dieser Parameter sind leicht zu beschaffen, und die Hedgesrendite ist vergleichsweise unempfindlich gegen Änderungen dieser Schätzungen.
- Für Kaufman and Broad ist eine Varianzrate von 0,45 plausibel, also a gleich der Wurzel aus 0,20, und damit m ungefähr 0, wenn 10 Prozent mittlerer Jahresanstieg angesetzt werden. Die Standardabweichung des Aktienpreises nach einem Jahr ist dann das 0,52-Fache des Erwartungswerts, und die des Warrants 0,921.
- Dass das Lognormalmodell für Aktienpreisreihen das passende ist, ist nicht gesichert. Die Ergebnisse des Beispiels bleiben im Wesentlichen dieselben, wenn stattdessen irgendeine Verteilung gewählt wird, die die Beobachtung ungefähr trifft.
- Sie bezieht sich auf einen bestimmten Zeitraum, in der Regel täglich, wöchentlich, monatlich oder jährlich.
- Sie wird gewöhnlich mit großen Marktschwankungen verbunden und ist deshalb ein Schlüsselfaktor im Optionsmarkt.
- Hohe Volatilität legt nahe, dass eine deutliche Wertänderung in kurzer Zeit möglich ist; niedrige Volatilität wird mit geringerem Risiko verbunden, weil die Bewegungen wenig schwanken.

## Funktionsweise

- µ und σ der geometrischen Brownschen Bewegung werden aus n + 1 gleichabständigen Preisen geschätzt; Δ wird in Jahren gemessen, und rt = ln(Pt) − ln(Pt−1) ist die stetig verzinste Rendite im t-ten Intervall.
- Unter der geometrischen Brownschen Bewegung ist rt normal mit Mittel (µ − σ²/2)Δ und Varianz σ²Δ und nicht seriell korreliert.
- Mit Stichprobenmittel r̄ und Stichproben-Standardabweichung sr gilt σ̂ = sr/√Δ; der Standardfehler dieser Schätzung ist ungefähr σ̂/√(2n).
- Der Drift wird geschätzt als µ̂ = r̄/Δ + σ̂²/2 = r̄/Δ + sr²/(2Δ); r̄ und sr sind konsistente Schätzer von Mittel und Standardabweichung der Rendite.
- Ist rt seriell korreliert oder folgt der Preis nicht der geometrischen Brownschen Bewegung, sind andere Schätzverfahren für Drift und Volatilität nötig.
- Die Varianz wird aus den Logarithmen der Assetpreise geschätzt und lässt sich annualisieren, weil Varianzen linear in der Zeit sind, wenn die serielle Korrelation null ist.
- Werden Monatspreise verwendet, wird die Varianz mit 12 multipliziert; werden Wochenpreise verwendet, wird sie mit 52 multipliziert.
- Die ins Black-Scholes-Modell eingegebene Varianz muss eine annualisierte Varianz sein.
- Die relative Standardabweichung eines Landes ist seine Aktienstandardabweichung geteilt durch die der USA und skaliert die US-Prämie zur gesamten Länderaktienprämie. Indonesien 35 Prozent gegen USA 20 Prozent, bei 4,31 Prozent US-Prämie, ergibt 7,54 Prozent.
- Für den gemischten Länderaufschlag wird die Aktienvolatilität an der Volatilität der Staatsanleihe gemessen. Brasilien: 17,65 Prozent Aktien gegen 7,32 Prozent dollardenominierte Anleihe.
- Historische Volatilität wird meist als Stichprobenstandardabweichung gerechnet, Nenner n minus 1, weil sie eine künftige Volatilität schätzen soll.
- Kennt man die ganze Population, teilt man durch n. Eine begrenzte Stichprobe verfehlt eher extreme Punkte und unterschätzt die Standardabweichung; der Nenner n minus 1 hebt die Schätzung an.
- Die Datenpunkte sind Preisrenditen, entweder die prozentuale Änderung (p_n minus p_{n-1}) geteilt durch p_{n-1} oder, häufiger, der logarithmische Zuwachs ln(p_n durch p_{n-1}).
- Bei börsengehandelten Kontrakten ist die Rendite meist die Änderung von einem Tagessettlement zum nächsten. Die Periode darf jede Länge haben.
- Steigt ein Kontrakt zehn Tage hintereinander um je 1 Prozent, ist die Volatilität über diese Spanne 0, weil die Änderung nie von ihrem Mittel abwich.
- Die meisten Rechnungen setzen dieses Mittel μ trotzdem auf 0, unabhängig vom tatsächlichen Mittel.
- Weil Volatilität immer auf Jahresbasis quotiert wird, wird die Standardabweichung mit der Wurzel aus der Zahl der Perioden im Jahr multipliziert. Für 365 Tage ist der Faktor näherungsweise 19,1.
- Bei Mittelwert null ist x_i = ln(p_n/p_{n−1}), der natürliche Logarithmus des aktuellen Preises geteilt durch den vorherigen Preis, und t das Zeitintervall in Jahren zwischen den Preisänderungen. Die geschätzte annualisierte Volatilität ist die Stichprobenstandardabweichung dieser x_i mit Teiler n − 1, annualisiert durch Teilen durch die Wurzel aus t.
- Zur Annualisierung wird durch die Wurzel aus t geteilt. Im Beispiel liegen die Preisänderungen im Abstand von sieben Tagen, also t = 7/365, und geteilt wird durch die Wurzel aus 7/365.
- Die gezeigte Beispielrechnung ist die Populationsstandardabweichung: geteilt wird durch n statt durch n − 1, und sie benutzt den tatsächlichen Mittelwert der Preisänderungen.

## Voraussetzungen

- In den Beispielen dieses Kapitels werden die Volatilitäten unter der üblichen Annahme lokal mittelwertfreier Renditen in einem nachlaufenden 20-Tage-Fenster gerechnet.

## Anwendung im Trading

- Für sehr lange Optionen ist die langfristige mittlere Volatilität die vernünftigste Prognose, weil die Rückkehr zum Mittel kurze Schwankungen entwertet. Die Gewichte hängen von der Restlaufzeit ab.
- Überlappende Fenster bilden keine echte Zeitreihe: die 52-Wochen-Volatilität überdeckt 26, 12 und 6 Wochen. Die zugrunde liegenden Renditen sind eine echte Zeitreihe, auf die sich ein Zeitreihenmodell anwenden lässt.
- Eine Preisspanne von n Standardabweichungen reicht von F mal e hoch (−nσ√t) bis F mal e hoch (nσ√t). F ist ein Forwardpreis nach der Zeit t, t die Zeit bis zum Verfall in Jahren und σ die jährliche Volatilität oder Standardabweichung.
- Die Zahl der Standardabweichungen bis zum Ausübungspreis X ist ln(X/F) geteilt durch σ√t.
- Die Spread-Betrachtung verallgemeinert sich vom Paar auf allgemeinere Statistical Arbitrages, einschließlich Aktienkörben.

## Regeln und Kriterien

- Die zehn Zigzag-Schwellen entstehen, indem V mit den Koeffizienten 1,5, 2,0, 2,5, 3,0, 3,5, 4,0, 4,5, 5,0, 5,5 und 6,0 multipliziert wird.
- Eine Schwellenmenge, die für ein Instrument gut ist, muss für ein anderes nicht gut sein, weil die Instrumente unterschiedliche Volatilität haben.
- Die Kopplung der Schwellen an V erlaubt, den Schulter-Kopf-Schulter-Algorithmus über Märkte mit verschiedener Volatilität zu verallgemeinern.
- Die Tauglichkeit der gewählten Koeffizienten wurde durch Sichtprüfung von Charts durch Praktiker der Technischen Analyse bestätigt, die übereinstimmten, dass die zehn Filter Schulter-Kopf-Schulter-Muster vernünftig erkennen.
- Üblich ist ein Handelsjahr von 250 bis 260 Tagen ohne Wochenenden und Feiertage.
- Mit allen 365 Tagen und der Preisänderung 0 an handelsfreien Tagen lassen sich Produkte an Börsen mit verschiedenen Handelskalendern vergleichen.
- Die beiden Kalender ergeben leicht verschiedene Werte. Dient die historische Volatilität nur als Anhalt für die künftige realisierte Volatilität, sind die Unterschiede kaum bedeutsam.
- Ist ein Kontrakt von Tag zu Tag volatil, ist er ebenso von Woche zu Woche und von Monat zu Monat volatil. Tagesrenditen werden vor allem genutzt, weil mehr Punkte die Schätzung glätten und genauer machen.
- Für die meisten Händler ändert die Methodenwahl wenig, weil die Ergebnisse sich kaum unterscheiden. Die Interpretation zählt mehr als die genaue Rechenart.
- Ist der Basiswert eine Aktie, sollen die Renditen x_i theoretisch den Forwardpreis von p_{n−1} über die jeweilige Periode abbilden. Außer bei sehr hohen Zinsen oder einer Dividende ändert der tatsächliche Preis statt des Forwardpreises das Ergebnis kaum.
- Ausreißer-Abgewichtung und Glättung sind typische Verfahren, um unrealistische Sprünge in indirekt gemessenen Größen wie der Volatilität zu dämpfen.

## Risiken und Grenzen

- Zu viele Risikomodelle schreiben die jüngeren Marktbedingungen fort. In turbulenten Phasen sind historische Volatilität und historische Korrelation voraussichtlich schlechte Führer.
- Die historische Volatilität des S&P 500 ist auf allen gezeigten Maßen gefallen, und das führt zu niedrigen VaR-Werten.
- Die Volatilitäten könnten von den aktuellen Niveaus leicht auf das Dreifache steigen. Ändern sich die Volatilitäten zugleich mit den Korrelationen, was äußerst wahrscheinlich ist, ist die Unterschätzung des VaR aus den Korrelationen nur der Anfang.
- Volatilität und Korrelationen, gemessen während ein gemeinsamer Trade aufgebaut wird, sind fast sicher zu niedrig.
- Optionswerte aus der historischen Varianz können von den Marktpreisen abweichen; die Varianz ist der einzige Black-Scholes-Input, über den Anleger erheblich uneins sein können.
- Sehr riskante, aber illiquide Schwellenmärkte können niedrige Standardabweichungen ausweisen; die darauf gestützte Prämie unterschätzt das Aktienrisiko. Zusätzlich verzerrt die Währung, solange die USA in Dollar und das andere Land in Landeswährung gemessen werden.
- Jeremy Siegel, Stocks for the Very Long Run (McGraw-Hill, 2007), stellt fest, dass die Standardabweichungen der Aktienmärkte mit dem Zeithorizont tendenziell sinken.
- Mit den Archetypen lässt sich die Größe reversionärer Bewegungen zeit-frequenz-analytisch quantifizieren. Reale Spread-Reihen sind weniger gefügig, belastet mit Nichtstationarität und verunreinigendem Rauschen.
- Die Kennzahlen beschreiben, wie sich Variation und der mögliche Gewinn einfacher Reversionsspiele schätzen lassen. Die tatsächliche Strategie muss direkt analysiert werden, an rauschfreien Sinusreihen wie an echten Spread-Historien.
- Kapitel 9 nimmt die Interstock-Volatilität im Zusammenhang mit dem Renditerückgang der Statistical Arbitrage seit 2002 wieder auf.

## Beispiele

- Für IBM 1998, 252 Tagesrenditen, r̄ = 0,002276 und sr = 0,01915, bei Δ = 1/252, ergeben sich σ̂ = 0,3040 und µ̂ = 0,6198, also 30,4 Prozent Standardabweichung und 61,98 Prozent erwartete Rendite pro Jahr.
- Für Cisco Systems 2007, 251 Beobachtungen, Mittel −3,81×10^−5 und Standardabweichung 0,0174, ergeben sich σ̂ = 0,0174 / √(1/251) = 0,275 und µ̂ = −0,0094.
- Für Cisco Systems 2007 beträgt die aus den Tages-Logrenditen geschätzte Standardabweichung 27,5 Prozent pro Jahr, bei einer geschätzten erwarteten Logrendite von −0,94 Prozent pro Jahr.
- Die Stichproben-Standardabweichung der stetig verzinsten Tagesrendite des Wechselkurses D-Mark/US-Dollar betrug im Juni 1997 etwa 0,53 Prozent und wird dort als Volatilität in die VaR-Rechnung eingesetzt.
- Für die täglichen IBM-Logrenditen 1997 gibt Übung 6.3 eine durchschnittliche Rendite von 0,00131 und eine Stichproben-Standardabweichung von 0,02215 an, bei 252 Handelstagen.
- Cisco Systems, 6. März 2001: die Standardabweichung aus den wöchentlichen Kursen des vorangegangenen Jahres beträgt 11,23 Prozent, die daraus angegebene annualisierte Standardabweichung 81 Prozent.
- Mit dieser historischen Standardabweichung von 81 Prozent wird der Cisco-Call mit Strike 15 Dollar auf 1,87 Dollar geschätzt, während er am Markt bei 2 Dollar liegt.
- AT&T, 6. März 2001: die annualisierte Standardabweichung der Log-Aktienkurse aus vergangenen Kursen wird auf 60 Prozent geschätzt.
- Avatek, März 2001: die Standardabweichung der ln(Aktienkurse) beträgt 93 Prozent.
- Im Aufgabenbeispiel Microsoft beträgt die Standardabweichung der ln(Aktienkurse) auf Basis historischer Daten 30 Prozent, bei Merck 20 Prozent, bei Go Video 60 Prozent und beim NYSE Composite Index 15 Prozent.
- Steigt ein Kontrakt an zehn aufeinanderfolgenden Tagen jeden Tag um 1 Prozent, ist seine Volatilität über diese zehn Tage null, weil die Änderung nie vom Mittelwert abweicht. Für die meisten Händler fühlt sich das falsch an, die Berechnung mit dem tatsächlichen Mittelwert ergibt trotzdem null.
- In Abbildung 20-1 sind die Dreimonatsvolatilitäten des S&P 500 von 2001 bis 2010 aus nur Handelstagen, etwa 252 im Jahr, und aus allen 365 Tagen kaum zu unterscheiden.
- In Abbildung 20-2 schwankt die Dreimonatsvolatilität von Gold 2001 bis 2010 aus Wochenrenditen etwas stärker als aus Tagesrenditen, bei 13 statt 91 Punkten.
- Aus 28, 22, 19 und 18 Prozent über 6, 12, 26 und 52 Wochen ergibt gleiches Gewicht 21,75 Prozent.
- Gewichte von 40 Prozent auf sechs Wochen und je 20 Prozent auf die drei längeren Fenster ergeben 23,0 Prozent. Die regressive Staffel 40, 30, 20 und 10 Prozent ergibt 23,4 Prozent.
- Für fünf Monate, näher an 26 Wochen, ergeben die Gewichte 15, 25, 35 und 25 Prozent auf 28, 22, 19 und 18 Prozent die Prognose 20,85 Prozent.
- Für drei Monate, größtes Gewicht auf zwölf Wochen, ergeben 25, 35, 25 und 15 Prozent die Prognose 22,15 Prozent.
- Für das Aktienoptionsbeispiel ergeben sich als annualisierte Volatilität: Populationsstandardabweichung mit tatsächlichem Mittelwert 37,62 Prozent, mit Mittelwert null 37,88 Prozent, geschätzte Standardabweichung mit tatsächlichem Mittelwert 39,65 Prozent und mit Mittelwert null 39,93 Prozent.
- Die Beispielrechnung ist (0,027140/10) geteilt durch die Wurzel aus 7/365 = 0,052096/0,138485 = 0,3762, also 37,62 Prozent. Die Summe der quadrierten Abweichungen ist 0,027140 bei zehn Renditen.
- Bei ENL und RUK, adjustierte Tagesschlüsse der ersten sechs Monate 1999, liegt die Spread-Volatilität im 20-Tage-Fenster durchgehend über beiden Einzelvolatilitäten.
- ENL und RUK sind Elsevier-Aktien und im Wesentlichen dasselbe Unternehmen. Langfristig gelten die Preise als gleich, auf Tagesbasis laufen sie selten parallel, und kurzfristig sind die Renditen negativ korreliert. Die negative Kovarianz erklärt die höhere Spread-Volatilität.
- Bei General Motors und Ford ist die Spread-Volatilität mal größer als beide Einzelvolatilitäten, mal kleiner als beide und mal dazwischen.
- Die durchschnittliche Korrelation von General Motors und Ford in den ersten sechs Monaten 1999 beträgt 0,58, die maximale 20-Tage-Korrelation 0,86 und die minimale minus 0,15.
- Ab Ende April lag die Spread-Volatilität von General Motors und Ford unter beiden Einzelvolatilitäten, ebenso in den meisten Märztagen. Im April, Mai und wieder im Juni war der Spread gegenüber den Zeiten außerhalb praktisch konstant.
- Die Spread-Volatilität von General Motors und Ford springt im April um 50 Prozent und fällt im Mai ähnlich stark. Das ist ein Artefakt der ungewöhnlich großen negativen Ein-Tages-Spread-Rendite am 7. April und des 20-Tage-Fensters.
- Die durchschnittliche lokale Volatilität paarweiser Spreads von S&P-500-Aktien, 20-Tage-Fenster, von 1995 bis 2003 war 2000 und 2001 auf Rekordhöhe. Beide Jahre waren herausragend für Statistical-Arbitrage-Renditen, 2000 höher in Spread-Volatilität und Rendite als 2001.
- 1999 war bei ebenso hoher Spread-Volatilität das schlechteste Statistical-Arbitrage-Jahr eines Jahrzehnts. Viele aktienspezifische, vor allem gewinnbezogene Ereignisse wirkten einheitlich negativ, so auffällig, dass die SEC Regulation Fair Disclosure erließ.
- Im gleichgewichteten 20-Punkte-Fenster ist das durchschnittliche Volatilitätsniveau zweier archetypischer Spreads ähnlich. Im 60-Punkte-Fenster zeigt der Spread mit größerer Amplitude die höhere Volatilität, weil das Fenster fast einen vollen Zyklus erfasst. Bei genau einem vollen Zyklus wäre die geschätzte Volatilität konstant.
- Eine dritte Archetypreihe mit der Amplitude der hochamplitudigen und der Frequenz der hochfrequenten Reihe hat häufigere und werthaltigere Reversionsgelegenheiten. Ihre durchschnittliche Volatilität im kurzen Fenster ist doppelt so hoch wie die der beiden ursprünglichen Reihen.
- Die in der Fortsetzung gezeigte Spread-Rendite von General Motors gegen Ford ist die Rendite von General Motors minus die Rendite von Ford.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 153–172 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-009-p153-p172|S. 153–172]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-011-p191-p210|S. 191–210]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-017-p305-p324|S. 305–324]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-018-p324-p343|S. 324–343]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 514–533 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-028-p514-p533|S. 514–533]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-029-p533-p552|S. 533–552]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-030-p552-p571|S. 552–571]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 381–400 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-021-p381-p400|S. 381–400]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 457–476 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-025-p457-p476|S. 457–476]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 609–628 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-033-p609-p628|S. 609–628]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 134–153 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-008-p134-p153|S. 134–153]]
- Expectations Investing_ Reading Stock Prices for Better -- Michael J_ Mauboussin; Alfred Rappaport -- Heilbrunn Center for Graham & Dodd Investing -- isbn13 9780231554848 -- f484613c09ae9440733e6de2b85f04a2 -- Anna’.pdf, S. 153–172 → [[Trading/Pilot/blocks/expectations-investing/expectations-investing-block-009-p153-p172|S. 153–172]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-007-p115-p134|S. 115–134]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 77–96 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-005-p077-p096|S. 77–96]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 96–115 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-006-p096-p115|S. 96–115]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-007-p115-p134|S. 115–134]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-006-p096-p115|S. 96–115]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 343–362 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-019-p343-p362|S. 343–362]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 381–400 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-021-p381-p400|S. 381–400]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 571–588 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-031-p571-p588|S. 571–588]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 39–58 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-003-p039-p058|S. 39–58]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-007-p115-p134|S. 115–134]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-008-p134-p153|S. 134–153]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-005-p077-p096|S. 77–96]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-006-p096-p115|S. 96–115]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 32–51 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-003-p032-p051|S. 32–51]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 51–52 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-004-p051-p052|S. 51–52]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 284 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-048-p284-p284|S. 284]]

## Verwandte Themen
