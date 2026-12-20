---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/14 - Marktzyklen/14 - Marktzyklen|14 - Marktzyklen]]"
weitere_hauptthemen: []
unterthema: "Zeitzyklen"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Saisonale Zyklen


## Kurzdefinition

- Eine Finanzzeitreihe mit zyklischem oder periodischem Verhalten heißt saisonale Zeitreihe; vierteljährliche Gewinne je Aktie sind ein Beispiel, und das Muster von Johnson & Johnson wiederholt sich jedes Jahr, die Periode ist also 4.
- Bei Monatsdaten, etwa den monatlichen Umsätzen von Wal-Mart, ist die Periode 12.
- Saisonalität ist der natürliche Rhythmus eines Marktes, die etablierte Tendenz, dass Preise jedes Jahr zu ähnlicher Zeit in dieselbe Richtung laufen. Sie ist ein gültiges Prinzip und in jedem Markt objektiv analysierbar.
- Saisonaler Handel nutzt konsistente, vorhersagbare Preisänderungen im Jahresverlauf, die von Produktionszyklen oder Nachfragezyklen kommen.

## Kernaussagen

- Die meisten Aktien zeigen unter normalen Umständen, also ohne Nachricht, kurzfristig Mean Reversion, obwohl sie langfristig geometrischen Random Walks folgen. Der Text nennt das saisonale Mean Reversion.
- Diese Umkehr sitzt im Intraday-Fenster und ist mit den üblichen Stationaritäts- oder Kointegrationstests schwer zu erkennen, kann aber sehr profitabel sein.
- Preisreihen ohne Mean Reversion auf Tagesbars können in bestimmten Perioden stark mean-reverten. Das ist Saisonalität auf kurzer Zeitskala.
- Das saisonale Muster der monatlichen einfachen Rendite von Decile 1 geht hauptsächlich auf den Januar-Effekt zurück: eine Januar-Dummy beseitigt die seriellen Restkorrelationen auf den Lags 12, 24 und 36 weitgehend.
- Ein saisonales Modell der Ordnung (1,0,0) mit saisonaler Ordnung (1,0,1) und Periode 12 schätzt mit Mittel ar1 gleich 0,1769, sar1 gleich 0,9882, sma1 gleich minus 0,9144 und Intercept 0,0118; sigma quadrat ist 0,004717, die Log-Likelihood 584,07 und das AIC minus 1158,14.
- Ohne Mittel lauten dieselben Koeffizienten ar1 0,1787, sar1 0,9886 und sma1 minus 0,9127, sigma quadrat 0,00472, Log-Likelihood 583,68, AIC minus 1159,36.
- Die bedingte Maximum Likelihood in SCA liefert für diese Reihe MA der Lag 12 gleich 0,7388, AR(1) gleich 0,1765 und saisonales AR gleich 0,8698, bei 455 Beobachtungen und einem Bestimmtheitsmaß von 0,199.
- Die exakte Maximum Likelihood hebt diese Werte auf 0,9968, 0,1884 und 0,9505 und das Bestimmtheitsmaß auf 0,328, bei einem residualen Standardfehler von 0,0631807.
- Bei saisonalem Verhalten kann serielle Restabhängigkeit auf höheren Lags liegen, deshalb reicht Durbin-Watson nicht und es wird die Ljung-Box-Statistik empfohlen.
- Der Sommereffekt der Aktienvolatilität wird mit der Indikatorvariable u_t gemessen, die in Juni, Juli und August 1 und sonst 0 ist. Ob die tägliche Volatilität im Sommer niedriger ist und um wie viel, hat praktische Folgen für die Bewertung von Aktienoptionen.
- Für die monatlichen IBM-Logrenditen von Januar 1926 bis Dezember 1999 ist der Sommereffekt auf dem 1-Prozent-Niveau signifikant, p = 0,0067. Das negative Vorzeichen bestätigt eine niedrigere Volatilität im Sommer.
- Das verfeinerte Modell lautet σ²_t = 4,539 + 0,113 a²_{t−1} + 0,816 σ²_{t−1} − 5,154 u_t. Im Sommer wird die Konstante 4,539 − 5,154 = −0,615. Das ist kontraintuitiv. Die Standardfehler der Schätzungen 4,539 und 5,154 sind aber relativ groß, sodass die Differenz nicht notwendig von null verschieden ist.
- Mit der Nebenbedingung einer Sommerkonstante von null gilt σ²_t = 0,114 a²_{t−1} + 0,811 σ²_{t−1} + 4,552(1−u_t).
- Auf Basis der Mediane von a²_t und σ²_t im Jahr 1999, 29,4 und 75,1, liefert dieses Modell 64,3 im Sommer und 68,8 in den übrigen Monaten. Das Verhältnis etwa 93 Prozent entspricht 7 Prozent geringerer Volatilität der monatlichen IBM-Logrendite im Sommer.
- Die zusätzlichen Koeffizienten, die auch Steigung und GARCH-Gewicht im Sommer ändern, waren auf dem 10-Prozent-Niveau nicht signifikant. Übrig bleibt allein die Verschiebung der Konstanten.
- Obwohl die US-Arbeitslosenquote saisonbereinigt ist, sind im ARIMA der ersten Differenz die saisonalen AR- und MA-Koeffizienten hoch signifikant, Standardfehler 0,049 und 0,035. Die Güte der Saisonbereinigung verdient weitere Prüfung.
- Das Modell enthält die saisonalen Faktoren (1 − 0,51 B¹²) auf der AR-Seite und (1 − 0,82 B¹²) auf der MA-Seite.
- Im TAR der Arbeitslosenänderung erscheint in beiden Regimes ein Lag-12-Term: −0,180 y_{t−12} unterhalb der Schwelle 0,1 und −0,127 y_{t−12} oberhalb.
- Die standardisierten TAR-Residuen zeigen nur eine geringe serielle Korrelation bei Lag 12.
- Obwohl die vierteljährliche US-Arbeitslosenquote saisonbereinigt ist, bleibt das lineare Modell (1 − 0,31 B⁴)(1 − 0,65 B) Δx_t = (1 − 0,78 B⁴) a_t saisonal.
- Die Standardfehler der Koeffizienten 0,31, 0,65 und 0,78 sind 0,11, 0,06 und 0,07, und die Residualvarianz beträgt 0,090.
- Das saisonale Modell zeigt, dass das verwendete Saisonbereinigungsverfahren die Saisonalität nicht erfolgreich entfernt hat.
- Dasselbe Modell dient als Benchmark für den Prognosevergleich mit dem TAR- und dem Markov-Switching-Modell.
- Das univariate strukturelle Komponentenmodell zerlegt yt in nicht beobachteten Trend μt, Saison γt, Zyklus und irreguläre Komponente et.
- Die Saison erfüllt (1 plus B plus bis plus B hoch s minus 1) γt gleich einem normalen Schock mit Varianz σ²ω. s ist die Zahl der Saisons im Jahr, also die Periode der Saisonalität.
- Ist die Varianz dieses Saisonschocks gleich 0, ist das Saisonmuster deterministisch.
- Der Zyklus ist eine gedämpfte Drehung mit Dämpfungsfaktor δ im Intervall (0, 1] und Frequenz λc gleich 2π geteilt durch q, q die Periode. Bei δ gleich 1 wird der Zyklus eine deterministische Sinus-Cosinus-Welle.
- Die beiden Zyklusinnovationen sind gemeinsam normal mit Mittel null und Kovarianz σ²ε mal (1 minus δ²) mal der 2-mal-2-Einheitsmatrix. Die beiden Startwerte sind unabhängig normal mit Varianz σ²ε.
- GetSsfStsm lässt bis zu zehn Zykluskomponenten zu, von Cycle0 bis Cycle9, jeweils mit σε, λc und δ. Für die Saison gibt es die Varianten seasonalDummy, seasonalTrig und SeasonalHS, jeweils mit σ und s.
- Seit 1970 waren die durchschnittlichen Überschussrenditen gegenüber Cash über eine breite Palette von Aktienmärkten zwischen Mai und Oktober negativ.
- Im Update für 1970 bis 2005 wären Anleger in den USA, in Großbritannien, in Deutschland und in Japan im Schnitt besser gefahren, von Mai bis Oktober Cash zu halten und nur von November bis April in Aktien investiert zu sein.
- Jacobsen und Visaltanachoti (2006) finden mit US-Daten von 1927 bis 2005 in 12 von 17 Sektoren einen statistisch signifikanten Renditeunterschied zwischen Sommer und Winter.
- Konsum- und Lebensmittelsektoren schlagen den Markt in den Sommermonaten. Gebrauchsgüter, Chemie, Bau und Maschinen schlagen ihn in den Wintermonaten. Die Kurzfassung nennt zusätzlich Basiskonsumgüter neben Lebensmitteln als Sommergewinner.
- Eine Rotationsstrategie, die diesen Sommer-Winter-Unterschied ausnutzt, würde den Markt deutlich schlagen. Die meisten Anleger stellen solche saisonalen Befunde auf eine Stufe mit dem Lesen von Hühnerinnereien.
- Viele Märkte haben saisonale Effekte; ein einfaches Bild sind Einzelhändler, die im Dezember wegen der Weihnachtsverkäufe höhere Umsätze haben als im Januar.
- Saisonale Variablen treffen jede Assetklasse und jedes Produkt anders.
- Im Handel meint Saisonalität eine allgemeine Bewegung eines Assets über eine gegebene Zeit, gewöhnlich die Performance eines Monats.
- Die saisonale Historie zu kennen ist kritisch, weil sie die Chance hebt oder senkt, mit einem Trade richtig zu liegen.
- Pflanzsaisons, industrielle Nachfrage, Feiertage, Wahljahre und viele weitere Faktoren können Saisonalität bestimmen.
- Während eines US-Präsidentschaftsrennens laufen Aktien typischerweise gut, das Jahr davor ebenfalls stark, das erste und zweite Jahr nach einer Wahl tendenziell schwächer.
- Für Mais von 1970 bis 2010 zählt ein positiver Monat als up und ein negativer als down, zusätzlich wird die durchschnittliche Monatsrendite gezeigt.
- März und Dezember sind in dieser Reihe die besten Monate, long Mais zu sein; Juni und Juli sind die schlechtesten, weil Mais in 59 Prozent der Fälle tiefer handelt.
- Selbst bei bullischer Sicht auf Mais soll man im Juni zweimal überlegen, long zu gehen, außer eine Dürre steht an wie im Sommer 2012.
- In der Landwirtschaft hat jede Kultur eine eigene saisonale Preisaktion.
- Viele Agrargüter haben nur ein oder zwei Anbauzyklen im Jahr, die Nachfrage läuft an 365 Tagen. Mais wird in den USA im Spätherbst und frühen Winter geerntet und das ganze Jahr über nachgefragt.
- Kurz vor der Ernte ist der Endbestand aufgezehrt und das kurze Angebot eng, der Frontkontrakt handelt dann voraussichtlich mit Prämie. Direkt nach der Ernte, wenn das Angebot am höchsten ist, ist der Future dieses Monats relativ zum späteren Erntejahr niedrig zu erwarten; im Jahresverlauf, wenn der Bestand schwindet, kehrt sich das um.
- Die Landwirtschaft ist für saisonales und unerwartetes Wetter empfindlich, und kaum eine Frucht ist immun. Die Zeitachsen dieses Wetters zu verstehen, soweit sie vorhersagbar sind, ist entscheidend. In Brasilien haben 1997 schwere Dürren und Frost die Kaffee-Ernte drastisch getroffen und den Kaffeepreis mehr als verdoppelt.
- Die Profitabilität schiebt die Anbaufläche zur gerade ertragreichsten Frucht, das Angebot der weniger profitablen sinkt. Das kann den Preis in die entgegengesetzte Richtung drehen, wenn dadurch eine Angebotsknappheit entsteht. Staatliche Programme, etwa Ethanol-Subventionen für Mais, ändern mit, was auf den Flächen steht.
- Im Agrarhandel haben die Kulturen Kalender, die die empfindlichsten Zeiten des Jahres zeigen. Produzenten und Wetterfaktoren sind entscheidend. Das Wetter lässt sich nicht genau vorhersagen.
- In den USA werden die meisten Kulturen in den Frühlingsmonaten gepflanzt. Im Sommer haben viele Kulturen, darunter Mais, ihre empfindlichste Phase, in der Regen und Temperatur am wichtigsten sind.
- Im Sommer 2012, von Juni bis August, lagen die Temperaturen in vielen Anbaustaaten auf Rekordhöhe bei wenig Regen. Für die Farmer ist das der schlimmste Fall: die Erträge fallen, die Angebotsprognosen sinken, die Preise steigen dramatisch.
- Weil die USA der größte Maisproduzent und -exporteur sind, ist das Wetter in der Silking-Phase, die im Juni beginnt, die kritischste Periode. In der Dürre Sommer 2012 waren die Erträge niedrig und die Maispreise stiegen deutlich.
- Weizen hat zwei Saisons, Winter und Frühjahr. Im Frühjahr gesäter Weizen ist tendenziell hart mit hohem Protein- und Glutengehalt, im Winter gesäter Weizen weich mit niedrigem Protein und hohem Stärkegehalt.
- Die empfindlichste Zeit im Weizenzyklus ist die Heading-Phase. Die USA bauen eine Frühjahrs- und eine Winterernte an, jede mit eigenem Kalender von der Aussaat bis zur Ernte.
- Sojabohnen brauchen vier bis sechs Monate bis zur Reife. In den USA ist die Aussaat im Mai oder Juni und die Ernte im Oktober oder November. In Brasilien ist die Aussaat im Oktober, November oder Dezember und die Ernte im März, April oder Mai. Am verwundbarsten sind sie in der Blüte.
- Baumwolle wird in den USA typischerweise von März bis Mai gepflanzt und von September bis Dezember geerntet. In China ist die Aussaat im April und Mai und die Ernte im September und Oktober. Am verwundbarsten ist sie in der Blüte, auch Blooming genannt, aber dürresistenter als andere Kulturen.
- Der saisonale Dürreausblick bildet großräumige Trends aus subjektiven Wahrscheinlichkeiten ab, gestützt auf kurz- und langfristige statistische und dynamische Prognosen. Einzelstürme lassen sich nicht genauer als wenige Tage im Voraus prognostizieren. Bei Kulturen, die davon betroffen sein können, ist Vorsicht geboten.
- Laufende Dürregebiete werden aus dem Drought Monitor der Intensität D1 bis D4 angenähert. Grüne Verbesserungsflächen bedeuten mindestens eine Kategorie Verbesserung und nicht schon das Ende der Dürre.
- Viele Kaffeebäume haben einen Zweijahreszyklus: ein Jahr einen starken Ertrag, das zweite Jahr eine leichtere Ernte. Das schwankt das Angebot. Die Schwankung ist prognostizierbar, und die Anbauer versuchen, die Ernten zu glätten.
- Der Lebenszyklus eines Kaffeebaums liegt bei etwa 20 Jahren, sodass unklar ist, wie lange der Baum trägt. Die gleichmäßigere Verteilung hoher und niedriger Ernten braucht mehrere Jahre.
- In der Blüte ist Wasser für Kaffee kritisch und bestimmt oft die Produktionsprognosen. In der Ernteperiode wird der Kaffee verfügbar.
- Abbildung 10.39 stellt ertragsstarke und ertragsschwächere Kaffeejahre von 2008–2009 bis zur Prognose 2013–2014 gegenüber. Quelle ist USDA Coffee World Markets and Trade 2013.
- In Agrarmärkten handeln Sommerverfälle wegen möglicher extremer Hitze und Dürren das ganze Jahr über zu höherer impliziter Volatilität als andere Monate.
- In Energiemärkten können sehr kalte Winter und sehr heiße Sommer einzelne Monate dauerhaft teurer machen, weil Brennstoff im Winter zum Heizen und im Sommer zum Kühlen gebraucht wird.
- In solchen Märkten ist ein verlässliches Modell der Volatilitätstermstruktur schwer zu bauen.
- Die glatte Termstruktur um das Mittel gilt, wenn nur die jüngste Basisvolatilität und das Mittel wirken. In manchen Märkten kommt ein saisonaler Volatilitätsfaktor hinzu.
- Bei Juli-Magerschweinen tendieren die Preise im August zu einem Minimum und steigen danach stetig bis zu einem Hoch im folgenden Mai.
- Der Kauf von August-Magerschweinen am 12. Februar und der Verkauf am 1. Mai war über 15 Jahre in mehr als 80 Prozent der Fälle profitabel; viele saisonale Strategien haben in 100 Prozent der Fälle Gewinne gezeigt.
- Rober Robens: Saisonale Preisbewegungen folgen normalen Marktbedingungen und Beziehungen, auf die Ökonomen und Analysten Empfehlungen stützen; verlässlich sind sie, wenn die treibenden Variablen feststehen, bei Rohstoffen oft Erzeugung und Ernte, freie Bestände und Lager, inländischer Verbrauch und Exportnachfrage.
- Obwohl die Preise selbst schwer prognostizierbar sein können, gilt der Spread zwischen Kalenderkontrakten oder verwandten Rohstoffkontrakten als besser prognostizierbar.
- Saisonale Handelsstrategien heißen auch Kalendereffekt. Sie kaufen oder verkaufen bestimmte Papiere jedes Jahr an einem festen Datum und schließen an einem anderen festen Datum. Genutzt wurden sie an Aktien- und an Rohstoff-Futures-Märkten.
- Nach der Erfahrung des Autors hat sich ein Großteil der Aktien-Saisonalität in den letzten Jahren abgeschwächt oder ist verschwunden, möglicherweise wegen der weiten Kenntnis der Gelegenheit. Manche saisonalen Rohstoff-Futures-Trades sind weiter profitabel.
- Das kann daran liegen, dass die saisonale Nachfrage nach manchen Rohstoffen aus realen ökonomischen Bedürfnissen kommt und nicht aus Spekulation.
- Eine Januar-Version nach Singal 2006: Small-Caps mit den schlechtesten Vorjahresrenditen haben im Januar höhere Renditen als Small-Caps mit den besten. Grund ist steuerliches Verkaufen der Verlierer im Dezember. Sie funktionierte 2006 bis 2007 nicht und im Januar 2008 sehr gut.
- Heston und Sadka 2007 kaufen jeden Monat die Titel, die im selben Monat ein Jahr zuvor am besten waren, und verkaufen die damals schlechtesten leer. Vor 2002 lag die durchschnittliche Jahresrendite über 13 Prozent vor Kosten. Der Autor findet den Effekt danach verschwunden.
- Sein Backtest, Universum der S&P 500 am 23. November 2007 und damit mit Survivorship Bias, ergibt minus 0,9167 durchschnittliche Jahresrendite und eine Sharpe Ratio von minus 0,1055. Die jüngsten fünf Jahre sind noch schlechter.
- Saisonale Rohstofftrades laufen typischerweise nur einmal im Jahr, deshalb ist Data-Snooping im Backtest schwer zu erkennen. Hilfreich ist, die Daten etwas zu variieren, und nur Trades zu nehmen, deren Saisonalität ökonomisch Sinn ergibt. Benzin und Erdgas erfüllen das.
- Saisonale Handelsstrategien für Aktien, also der Kalendereffekt, sind in den letzten Jahren unprofitabel geworden.
- Saisonale Handelsstrategien für Rohstoff-Futures sind weiterhin profitabel.
- Saisonale Handelsmodelle gehören neben Mean Reversion, Momentum, Regimewechseln, Stationarität, Kointegration, Faktormodellen und Hochfrequenzhandel zum beschriebenen Werkzeug der Statistical Arbitrage.
- Zuckergewinnung, Dünger und landwirtschaftliche Geräte gelten als von der Quartalsberichtspflicht ausgenommen oder nehmen sich selbst aus, weil ihre Ergebnisse saisonaler Natur sind.
- Saisonale Schwankungen lassen sich verbergen, indem quartalsweise ein gleitender Gewinn über zwölf Monate veröffentlicht wird. Das tut die Continental Can Company.
- Im März 1936 schlug die New Yorker Börse vor, alle notierten Gesellschaften sollten dieses Zwölfmonatsverfahren statt der üblichen Quartalsgewinne nutzen. Nach großem Widerstand wurde der Vorschlag im nächsten Monat zurückgezogen.
- Der bullischste Monat nach prozentualem Gewinn oder Verlust ist der Dezember, der bärischste der September.
- Die bullischsten Jahre sind Jahre, die auf 5 enden, die bärischsten Jahre, die auf 7 enden.
- Die bullischste Zeit des Monats sind die letzten zwei und die ersten drei Handelstage.
- Der bärischste Wochentag ist der Montag.
- Die schwächsten sechs Monate des Jahres sind Mai bis Oktober.
- Nach Sam Stovall bei S&P Capital IQ bieten Consumer Staples und Health Care im bärischen Mai-bis-Oktober-Zeitraum überdurchschnittliche Renditen; das sind defensive Gruppen, die in schwächeren Aktienumfeldern tendenziell besser abschneiden, und die Zahlen sind Durchschnitte, die sich nicht jedes Jahr wiederholen.
- Handelssitzungen vor Feiertagen neigen dazu, für Aktien bullisch zu sein; zwischen 1963 und 1982 war Thanksgiving der bullischste, vor Presidents’ Day, Independence Day und Weihnachten.
- Die Regel von Yale Hirsch, dass der Januar des S&P das ganze Jahr anzeigt, ist im Grund zutreffend und stimmt die meiste Zeit.
- Von 1897 bis 1986 brachten die vier Tage vor der dritten Handelssitzung eines neuen Monats bei Aktien höhere Renditen als der durchschnittliche Handelstag.
- Diese Monatswendung erlaubt den Kauf am letzten Handelstag und die Glattstellung am dritten Tag des Monats, verlangt vorher einen Blick auf die kurzfristigen Oszillatoren und gilt als ein Indikator im Weight-of-the-Evidence-Ansatz.
- Die meisten Rohstoffe schwanken mit den Jahreszeiten.
- Getreidepreise spitzen oft im Frühjahr und Sommer während Aussaat und Wachstum, wenn Trockenheit, Fluten und Schädlinge das Angebot bedrohen. Händler sagen, ein Farmer verliere seine Ernte dreimal, bevor er sie einbringe.
- Ist die Ernte eingebracht und das Angebot bekannt, wird die Nachfrage zur treibenden Kraft. Nachfragegetriebene Märkte haben engere Kanäle, kleinere Gewinnziele und niedrigere Risiken.
- Mit dem Wechsel der Saison müssen die Kanäle neu gezeichnet und die Taktik angepasst werden. Ein neuer Trader wundert sich, warum seine Werkzeuge nicht mehr arbeiten. Ein kluger Trader holt einen neuen Werkzeugsatz für die Saison hervor und legt den alten bis zum nächsten Jahr weg, wie er Sommer- und Winterreifen tauscht.
- Frostperioden in den USA sind bullisch für Heizöl-Futures.
- Orangensaft-Futures hatten früher wilde Anstiege in der Frostsaison Floridas und sind deutlich ruhiger geworden, weil die Orangenproduktion in Brasilien auf der Südhalbkugel zugenommen hat.
- Saisonale Trades nutzen solche Schwünge. Die Zyklen sind selten identisch, deshalb werden saisonale Trades durch den Filter der technischen Analyse geschickt.
- Trendfolger in Futures suchen angebotsgetriebene Märkte, Swing-Trader kommen in nachfragegetriebenen Märkten ebenso zurecht. In den kritischen Wachstums- und Erntemonaten agrarischer Waren gehört das Wetter zur Beobachtung.
- Saisonalität heißt, dass Tage oder Wochen der Stärke oder Schwäche im Marktpreis Jahr für Jahr mit deutlich besser als zufälligen Chancen wiederkehren.
- Für die saisonalen Zeichen verweist der Text auf Yale Hirschs Stock Trader's Almanac, New York, Wiley, 2006.
- Die drei komplementären Werkzeuge, künftige Wendepunkte zu datieren, sind Zyklen, Dauer und Saisonalität.
- Die Dauer ist eine Teilmenge der Zyklenanalyse; getrennte Aufmerksamkeit für die erwartete Dauer eines Anstiegs oder Rückgangs erhöht trotzdem die Vorhersagegenauigkeit und das Vertrauen in die Prognose.
- Jährliche Ereignisse erzeugen jährliche Angebots- und Nachfragezyklen: der Wetterwechsel, die US-Einkommensteuer jedes Jahr am 15. April, schrumpfende Getreidevorräte nach der Ernte, Heizölnachfrage vor der Kälte und Liquidität, die bei der Steuerzahlung sinkt und steigt, wenn die Fed die Mittel zurückführt.
- Die vier Hauptteile jedes Zyklus sind Tiefpunkt, Anstieg, Hochpunkt und Rückgang. Als Saisonmuster werden daraus saisonales Tief, saisonaler Anstieg, saisonales Hoch und saisonaler Rückgang.
- Das Muster zeigt die Tendenz, wiederkehrende Jahreslagen vorwegzunehmen: größtes Angebot bei geringster Nachfrage, steigende Nachfrage bei sinkendem Angebot, größte Nachfrage bei geringstem Angebot, sinkende Nachfrage bei steigendem Angebot.
- Saisonalität kann so eingeprägt sein, dass sie fast eine eigene Fundamentalbedingung wird, als hätte der Markt ein Gedächtnis. Produzenten und Konsumenten verlassen sich auf das Muster, und vested interests erhalten es.
- Preise bewegen sich, wenn Veränderung antizipiert wird, und passen sich an, wenn sie eintritt. Bei jährlichen Veränderungen entsteht ein wiederkehrender Zyklus aus Antizipation und Realisierung. Der saisonale Handel soll diese Trends antizipieren, einsteigen, einfangen und aussteigen, wenn sie realisiert sind.
- Die Saisonanalyse beruht auf den fundamentalen Eigenschaften bestimmter Produkte, zu manchen Zeiten im Jahr höher und zu anderen Zeiten niedriger bepreist zu sein.
- Das Ergebnis verbindet die Angebots-Nachfrage-Analyse der Fundamentalanalyse mit dem Timingwert der Trendfolge.
- Gefundene saisonale Tendenzen brauchen einen gültigen Grund, bevor sie gespielt werden.
- Bei Tagesrenditen gibt es Hinweise, dass Aktienvolatilitäten freitags niedriger und montags höher sind. Die Unterschiede sind sehr klein.
- In Hochfrequenzdaten gibt es zwei wichtige saisonale Effekte, die Overnight-Rendite und das Muster innerhalb des Handelstags.
- Die Intraday-Volatilität gipfelt zur Eröffnung, ebbt ab und lebt zum Schluss leicht auf. Das ist die mittlere Parkinson-Volatilität der 30-Minuten-Renditen von Microsoft, Citigroup und Genentech vom 23. April 2007 bis 4. Juni 2007 und ist ebenso für Währungen, Anleihen und Aktienindizes dokumentiert (Lequex 1999).
- Über mehr als ein paar Tage mittelt sich diese schnelle Intraday-Saisonalität heraus. Auf kürzeren Fristen überwiegt die Pfadabhängigkeit die Fehler der Volatilitätsprognose. Für den Optionshandel zählt die über einen langen Zeitraum gemittelte, integrierte Volatilität.
- Schnelle Intraday-Saisonalität mittelt sich heraus.
- Für kürzere Zeiträume überwältigen Pfadabhängigkeitseffekte Ungenauigkeiten der Volatilitätsprognose massiv.

## Funktionsweise

- Saisonales Differenzieren einer Reihe mit Periode s bildet yt minus y(t−s), also (1 minus B hoch s) yt; die gewöhnliche Differenz yt minus yt−1 heißt reguläres Differenzieren.
- Das Airline-Modell lautet (1 minus B hoch s) mal (1 minus B) mal xt gleich (1 minus θ B) mal (1 minus Θ B hoch s) mal at, mit Betrag von θ und Betrag von Θ jeweils kleiner als 1; der autoregressive Teil besteht nur aus regulärer und saisonaler Differenz, der Moving-Average-Teil hat zwei Parameter.
- Die Autokorrelation der so differenzierten Reihe ist an Lag 1 gleich minus θ geteilt durch (1 plus θ zum Quadrat), an Lag s gleich minus Θ geteilt durch (1 plus Θ zum Quadrat), und an s minus 1 sowie s plus 1 gleich dem Produkt dieser beiden Werte; alle anderen positiven Lags sind null.
- Bei Quartalsdaten ist diese Autokorrelation nur an den Lags 1, 3, 4 und 5 von null verschieden.
- Die Autokorrelation an s minus 1 und s plus 1 ist die Wechselwirkung von Lag-1- und Lag-s-Abhängigkeit; die Dynamik der regulären und der saisonalen Komponente ist näherungsweise orthogonal, deshalb heißt das Modell multiplikatives saisonales MA-Modell.
- Das nichtmultiplikative Modell wt gleich (1 minus θ B minus Θ B hoch s) mal at hat die Autokorrelation an s plus 1 gleich null; das multiplikative Modell ist sparsamer, weil es bei gleicher Parameterzahl mehr von null verschiedene Autokorrelationen hat.
- Ist Θ gleich 1, enthält das Airline-Modell eine deterministische Saisonkomponente; Dummy-Variablen liefern dann dieselben Prognosen, bei nicht deterministischem Muster aber schlechtere.
- Bei kleiner Stichprobe oder möglicher deterministischer Saison soll ein multiplikatives saisonales Modell mit der exakten Likelihood geschätzt werden.
- Im Komponentenmodell der logarithmierten Quartalsgewinne je Aktie von Johnson & Johnson, 1960 bis 1980, ist yt = µt + γt + et, wobei γt die Saisonkomponente ist.
- Die Saison erfüllt (1 + B + B² + B³)γt = ωt, also γt = −Summe der drei vorangegangenen Saisonwerte plus ωt, mit ωt ∼ N(0, σ²ω).
- Das Modell hat die drei Parameter σe, ση und σω und ist ein einfaches Modell unbeobachteter Komponenten in Zustandsraumform.
- Früher bauten wöchentliche oder monatliche Hochs und Tiefs grobe Studien. Rinderpreise im April lagen in 67 Prozent der Fälle höher als im März und in 80 Prozent der Fälle höher als im Mai.
- Computer leiten heute ein tägliches Saisonmuster aus dem Komposit der täglichen Preisaktivität über mehrere Jahre ab.
- Tägliche Saisonmuster sind selten vollkommene Zyklen. Auch bei klaren saisonalen Hochs und Tiefs wirken auf die Trends dazwischen widersprüchliche Kräfte. Ein saisonaler Rückgang kann von kurzen Rallyes unterbrochen sein, ein saisonaler Anstieg von kurzen Dips.
- Ein Cluster historisch zuverlässiger Trends mit ähnlichen Ein- oder Ausstiegsdaten senkt die Chance einer statistischen Abirrung. Das Saisonmuster zeigt nur den ausgetretenen Pfad, dem der Markt selbst gefolgt ist. Seine eigene Konsistenz ist die Grundlage, warum Saisonales funktioniert.

## Voraussetzungen


## Anwendung im Trading

- Saisonale Zeitreihenmodelle sind für die Bewertung wetterabhängiger Derivate und von Energiefutures nützlich, weil die meisten umweltbezogenen Reihen stark saisonal sind.
- Wo Saisonalität zweitrangig ist, wird sie entfernt, und die saisonbereinigte Reihe dient der Inferenz; die meisten von der US-Regierung veröffentlichten Wirtschaftsdaten, etwa BIP-Wachstum und Arbeitslosenquote, sind saisonbereinigt.
- Für Prognosen ist die Saisonalität so wichtig wie die übrigen Merkmale und bleibt im Modell.
- Mais-Futures am CBOT laufen auf die Liefermonate März (H), Mai (K), Juli (N), September (U) und Dezember (Z).
- Soja-Futures am CBOT laufen auf Januar (F), März (H), Mai (K), Juli (N), August (Q), September (U) und November (X).
- Baumwoll-Futures an der ICE laufen auf März (H), Mai (K), Juli (N), Oktober (V) und Dezember (Z).

## Regeln und Kriterien

- Benzin: den Future kaufen, der im Mai ausläuft, etwa Mitte April, und bis Ende April verkaufen. Der Trade war bis zum Schreiben im April 2008 in den letzten 11 Jahren profitabel und stützt sich auf die nahende Sommerfahrsaison in Nordamerika.
- Die konkrete Regel kauft einen Kontrakt RB, unverbleites Benzin an der NYMEX, zum Schluss am 13. April oder am nächsten Handelstag bei Feiertag und verkauft zum Schluss am 25. April oder am vorherigen Handelstag bei Feiertag.
- Erdgas: den Juni-Kontrakt gegen Ende Februar kaufen und bis Mitte April verkaufen. Die Nachfrage steigt zum Sommer, weil Kraftwerke Strom für Klimaanlagen brauchen. Der Fließtext nennt 13 aufeinanderfolgende profitable Jahre.
- Die Sidebar geht eine Juni-NG-Position an der NYMEX zum Schluss am 25. Februar ein, oder am nächsten Handelstag bei Feiertag, und aus am 15. April, oder am vorherigen Handelstag bei Feiertag.

## Risiken und Grenzen

- Zustandsraummodelle sind eine Alternative für saisonale Reihen, doch die geschätzten Komponenten sind nicht eindeutig und hängen von Spezifikation und Nebenbedingungen ab.
- seasonalTrig in SsfPack liefert eine andere Zerlegung derselben Reihe; für die Prognose ist die Wahl unerheblich, sofern die Zerlegung gültig ist.
- Der Mini-Benzin-Future QU hat die halbe Größe von RB und ist illiquide. Die Recherche ist von den monatlichen Saisontrades von Paul Kavanaugh bei PFGBest.com angeregt; weitere Muster stehen bei Fielden 2005 und Toepke 2004.
- Erdgas-Futures sind notorisch volatil. Amaranth Advisors verlor 6 Milliarden Dollar, die Bank of Montreal 450 Millionen. Der Text rät zu geringerem Kapital über den Mini QG mit halber Größe des vollen NG.
- Saisonmuster wiederholen sich nicht ausnahmslos. Timing und kontraseasonale Bewegung sind praktische Grenzen. Selbst sehr beständige Saisontrends brauchen gesunden Menschenverstand, einen einfachen technischen Indikator und aktuelle Fundamentaldaten für Selektivität und Timing.
- First-Notice-Day erzeugt regelmäßig künstlichen Verkaufsdruck, der Aufwärtstrends unterbricht. Diese Liquidation zur Liefervermeidung kann Gewinnmitnahme und Neueinstieg bieten.
- Brasiliens Aufstieg 1980 drehte die Sojamuster gegenüber den 1970ern fast um 180 Grad. Die deflationären Muster 1985 bis 1991 können in einem inflationären Umfeld schaden. Cashmärkte neutralisieren manche Übergänge, liefer- und verfallsgetriebene Futuresmuster gehen dabei verloren.
- Ein Muster in 14 der letzten 15 Jahre ist nicht notwendig gültig. Der Super-Bowl-Sieger und die Aktienmarktrichtung haben keine Ursache-Wirkung-Beziehung. Tharp warnt vor Saisoninformation ohne Bedeutung, etwa einem höheren Preis von X in 13 der letzten 14 Jahre am 13. April.

## Beispiele

- Buy-on-Gap kauft Aktien, die vom Tief des Vortags zur Eröffnung um mehr als eine Standardabweichung fallen und deren Open über dem 20-Tage-Durchschnitt liegt, und verkauft sie zum Schluss. Vom 11. Mai 2006 bis 24. April 2012 sind die annualisierte Rendite 8,7 Prozent und die Sharpe Ratio 1,5.
- Die Begründung ist der Tagesablauf: Panikverkäufe zur Eröffnung, wenn die Index-Futures vorher unten sind, ebbt ab, und die Aktie erholt sich über den Tag.
- Das Short-Spiegelbild, ein Gap nach oben um eine Standardabweichung bei einem Kurs unter dem 20-Tage-Durchschnitt, erzielt 46 Prozent annualisierte Rendite und eine Sharpe Ratio von 1,27, bei steilerem Drawdown.
- Die Quartalsgewinne von Johnson & Johnson von 1960.I bis 1980.IV wuchsen exponentiell, und ihre Schwankung nahm zu; der Logarithmus macht das Wachstum linear und stabilisiert die Varianz. Weil alle Gewinne positiv sind, ist vor dem Logarithmus keine Verschiebung nötig; sonst kann eine positive Konstante zu jedem Punkt addiert werden.
- Das mit exakter Likelihood angepasste Airline-Modell der Loggewinne lautet (1 minus B) mal (1 minus B hoch 4) mal xt gleich (1 minus 0,678 B) mal (1 minus 0,314 B hoch 4) mal at, mit Residualstandardabweichung 0,089; die Standardfehler der beiden MA-Parameter sind 0,080 und 0,101.
- Die Ljung-Box-Statistik der Residuen ist Q(12) gleich 10,0 mit p-Wert 0,44; das Modell wirkt angemessen.
- Neu geschätzt auf den ersten 76 Beobachtungen und bewertet an den letzten 8, zeigen die Ein- bis Acht-Schritt-Prognosen ab dem vierten Quartal 1978 ein starkes Saisonmuster und liegen nahe an den beobachteten Gewinnen; die Gewinnprognosen nutzen die Antilog-Transformation.
- Beim CRSP-Decile-1-Index von Januar 1970 bis Dezember 2008 geht das saisonale Verhalten der monatlichen einfachen Rendite hauptsächlich auf den Januar-Effekt zurück: nach einer Januar-Dummy verschwinden die Autokorrelationen bei den Lags 12, 24 und 36 weitgehend.
- Die Maximum-Likelihood-Schätzungen sind (σ̂e, σ̂η, σ̂ω) = (2,044516 × 10 hoch −6, 7,269655 × 10 hoch −2, 2,931691 × 10 hoch −2).
- Die geglättete Saison γt|T mit T = 84 verändert ihr Muster über die Zeit; Abbildung 11.6 zeigt Trend und Saison mit punktweisen 95-Prozent-Bereichen.
- Bei Optionen auf Natural-Gas-Futures 2009 liegt über der Rückkehr der langen Impliziten zu etwa 40 Prozent ein saisonaler Faktor.
- Die Oktober-Implizite ist 2009 in jeder gemessenen Termstruktur erhöht und im Durchschnitt höher als die jedes anderen Verfallmonats.
- Die atlantische Hurrikansaison läuft etwa von Anfang Juni bis Ende November, der Höhepunkt liegt im August und September.
- Die US-Erdgasförderung sitzt an der nördlichen Küste des Golfs von Mexiko. Ein großer Hurrikan kann den Betrieb stören.
- Oktober-Optionen verfallen gegen Ende September und erfassen die Volatilität auf dem Höhepunkt der Hurrikansaison. Deshalb handeln sie dauerhaft zu höherer impliziter Volatilität.
- Der Kauf von Juli-Magerschweinen und der Verkauf von Juni-Magerschweinen am 9. März, gehalten bis zum 8. Mai, war von 1993 bis 2008 in 100 Prozent der Fälle erfolgreich, nach dem CME Group Commodity Products, 2008 Moore Research Report, Pork.
- Benzin, Gewinn und maximaler Drawdown ab dem Einstieg in Dollar, 2007 und 2008 echte Trades als 2 mal QU: 1995 Gewinn 1037 Drawdown 0; 1996 Gewinn 1638 Drawdown minus 2226; 1997 Gewinn 227 Drawdown minus 664; 1998 Gewinn 118 Drawdown 0; 1999 Gewinn 197 Drawdown minus 588; 2000 Gewinn 735 Drawdown minus 315; 2001 Gewinn 1562 Drawdown 0; 2002 Gewinn 315 Drawdown 0; 2003 Gewinn 1449 Drawdown minus 38; 2004 Gewinn 361 Drawdown minus 907; 2005 Gewinn 6985 Drawdown minus 25; 2006 Gewinn 890 Drawdown 0; 2007 Gewinn 2286 Drawdown minus 9816; 2008 Gewinn 4741 Drawdown 0.
- Erdgas, Gewinn und maximaler Drawdown in Dollar, 2008 echter Trade als 4 mal QG: 1995 Gewinn 1970 Drawdown 0; 1996 Gewinn 3090 Drawdown minus 630; 1997 Gewinn 450 Drawdown minus 430; 1998 Gewinn 2150 Drawdown minus 1420; 1999 Gewinn 4340 Drawdown minus 370; 2000 Gewinn 4360 Drawdown 0; 2001 Gewinn 2730 Drawdown minus 1650; 2002 Gewinn 9860 Drawdown 0; 2003 Gewinn 2000 Drawdown minus 5550; 2004 Gewinn 5430 Drawdown 0; 2005 Gewinn 2380 Drawdown minus 230; 2006 Gewinn 2250 Drawdown minus 1750; 2007 Gewinn 800 Drawdown minus 7470; 2008 Gewinn 10137 Drawdown minus 1604.
- Heizöl Januar, 1982 bis 1996: Nachfrage und Preise typischerweise niedrig im Juli, dann Aufwärtsdruck durch Inventarnachfrage vor kühlerem Wetter. Der Anstieg gipfelt oft vor dem kältesten Wetter, weil die Nachfrage realisiert ist, Raffinerien hochfahren und die künftige Inventarliquidation in den Blick kommt.
- Benzin August, 1986 bis 1995: tiefere Preise im Winter, Aufwärtsdruck zur Antizipation der Sommerfahrsaison. Zum Memorial Day haben die Raffinerien genug Anreiz, die Nachfrage zu bedienen.
- Rinder fallen gewöhnlich von März und April nach Juni und Juli, rallyen aber Anfang Mai stark, weil der Lebensmitteleinzelhandel Rind für Memorial-Day-Grillfeste einlagert. Sojabohnen fallen von Juni und Juli in die Oktoberernte, zum Labor Day hat der Markt typischerweise eine Frostangst vorweggenommen.
- 30-jährige T-Bonds, September, 1981 bis 1995: Das US-Haushaltsjahr beginnt am 1. Oktober, die Liquidität steigt. Der Preisanstieg von dort gipfelt tendenziell mit der persönlichen Einkommensteuerpflicht. Der Rückgang in den Mai kann engere Liquidität bei der Steuerzahlung vorwegnehmen, der scharfe Endrückgang beginnt am 15. April, und nach dem 1. Juni steigt die Liquidität scharf, weil die Fed Mittel zurückführen kann.
- Bondpreise dippen deutlich in der ersten oder zweiten Woche des zweiten Monats jedes Quartals, also im November, Februar, Mai und August, und fallen tendenziell mindestens bis zum zweiten Tag eines vierteljährlichen Treasury-Refundings. Erste Lieferung gegen CBOT-Schuldtitel-Futures ist am 1. Dezember, 1. März, 1. Juni und 1. September.
- November-Sojabohnen 1981 bis 1995, seit Brasilien mit entgegengesetztem Erntezyklus Großproduzent ist: seitwärts bis tiefer im February Break. Zur März-Andienung stehen die Daten einer Frühlingsrallye. Ab Mitte Mai drücken Brasiliens Vermarktung und die neue US-Ernte. Kleine Gipfel Ende Juni und Mitte Juli markieren Ernteschrecken. Mitte August kann ein frühes Saisontief entstehen, öfter fällt der Preis weiter ins Erntetief im Oktober, nach einer Septemberrallye wegen erster New-Crop-Nachfrage oder früher Frostgefahr.

## Unterschiedliche Quellenpositionen

- Zum Benzin sagt der Fließtext, der Trade sei in den letzten 11 Jahren bis April 2008 profitabel gewesen. Die Sidebar sagt, historisch sei seit 1995 jedes Jahr ein Gewinn entstanden.
- Zum Erdgas nennt der Fließtext 13 aufeinanderfolgende profitable Jahre, die Sidebar 14 aufeinanderfolgende Jahre zum Zeitpunkt des Schreibens. Die Tabelle läuft von 1995 bis 2008.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 96–115 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-006-p096-p115|S. 96–115]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 115–134 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-007-p115-p134|S. 115–134]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 191–210 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-011-p191-p210|S. 191–210]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-013-p229-p248|S. 229–248]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 609–628 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-033-p609-p628|S. 609–628]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 628–647 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-034-p628-p647|S. 628–647]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 77–96 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-005-p077-p096|S. 77–96]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-005-p077-p096|S. 77–96]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-011-p191-p210|S. 191–210]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 229–248 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-013-p229-p248|S. 229–248]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-014-p248-p267|S. 248–267]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 267–286 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-015-p267-p286|S. 267–286]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 381–400 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-021-p381-p400|S. 381–400]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 156–175 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-011-p156-p175|S. 156–175]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 175–178 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-012-p175-p178|S. 175–178]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 134–153 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-008-p134-p153|S. 134–153]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 153–172 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-009-p153-p172|S. 153–172]]
- The New Trading For a Living.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-015-p267-p286|S. 267–286]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 96–115 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-006-p096-p115|S. 96–115]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 51–63 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-005-p051-p063|S. 51–63]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 32–51 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-003-p032-p051|S. 32–51]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 51–52 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-004-p051-p052|S. 51–52]]

## Verwandte Themen
