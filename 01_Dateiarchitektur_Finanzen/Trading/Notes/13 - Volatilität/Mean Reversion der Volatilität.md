---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Volatilitätsdynamik"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Mean Reversion der Volatilität


## Kurzdefinition


## Kernaussagen

- Volatilität ist mean-reverting; genauer ist der VIX-Index mean-reverting, und ein ADF-Test zeigt ihn mit 99 Prozent Sicherheit als stationär.
- Daraus folgt nicht, dass der Handel der VX-Futures eine gute Mean-Reversion-Strategie ist: die back-adjustierten Front-Month-Preise mean-reverten laut ADF definitiv nicht.
- Mean Reversion in VX tritt erst auf, nachdem die Volatilität um den 20. November 2008 in der Kreditkrise, um den 20. Mai 2010 nach dem Flash Crash und erneut am 3. Oktober 2011 ihren Höhepunkt erreicht hatte; sonst fällt die Reihe unaufhaltsam.
- Der Unterschied zwischen VIX und dem Front-Month-VX ist vollständig die Roll-Rendite.
- Der VX-Future war etwa drei Viertel der Zeit in Contango, und die durchschnittliche Roll-Rendite ist annualisiert sehr negativ, minus 50 Prozent (Simon und Campasano, 2012).
- Dieses anhaltende Contango ist der Grund, warum eine Momentum-Strategie auf VX ziemlich gut funktioniert, wie Kapitel 6 zeigt.
- VX-Kalenderspreads sind mean-reverting, obwohl der VX-Future selbst nicht mean-reverting ist.
- Gleichung 5.7 erklärt das nicht, weil sie nur für einen Future gilt, dessen Basiswert gehandelt wird, und VIX ist kein gehandeltes Asset; die Log-Preise der VX-Futures gegen die Restlaufzeit liegen nicht auf einer Geraden.
- Auch die alternativen Formeln, etwa von Dupoyet, Daigler und Chen 2011, erklären diese Mean Reversion der Kalenderspreads nicht.
- Ein ADF-Test auf dem Verhältnis Back zu Front von VX zeigt Stationarität mit 99 Prozent Wahrscheinlichkeit.
- Die lineare Ratio-Strategie auf dem VX-Kalenderspread hat in diesem Abschnitt eine Sharpe Ratio von 1,5, und Abbildung 5.8 zeigt ihre kumulierten Renditen.
- Saisonalität kann dazu führen, dass an einem Markt nur Kalenderspreads bestimmter Monate und bestimmter Abstände mean-reverten; der Text verfolgt diese marktabhängigen Einzelheiten nicht weiter.
- Die Mehrschrittprognosen der Volatilität eines GARCH(1,1) laufen gegen die unbedingte Varianz von at, wenn der Horizont gegen unendlich geht und alpha 1 plus beta 1 kleiner als 1 ist, die Varianz also existiert.
- Die geschlossene Form ist alpha 0 mal [1 minus (alpha 1 plus beta 1) hoch (ell minus 1)] durch (1 minus alpha 1 minus beta 1) plus (alpha 1 plus beta 1) hoch (ell minus 1) mal der Ein-Schritt-Prognose.
- Beim IGARCH mit alpha 1 plus beta 1 gleich 1 bleibt die Wirkung der Ein-Schritt-Prognose dauerhaft, und die Varianzprognosen bilden eine Gerade mit der Steigung alpha 0: sigma h von ell gleich sigma h von 1 plus (ell minus 1) mal alpha 0.
- Ist in diesem IGARCH(1,1) zusätzlich alpha 0 gleich 0, bleibt die Varianzprognose auf allen Horizonten gleich der Ein-Schritt-Prognose.
- Für die S&P-500-Überschussrenditen liegt die prognostizierte bedingte Standardabweichung am Ursprung Dezember 1991 bei 0,0536 im ersten Monat und bei 0,0560 im Unendlichen, nahe der unbedingten Varianz 0,00314 des stationären GARCH(1,1).
- Die Mehrschrittprognosen des EGARCH(1,1) für die monatlichen IBM-Logrenditen am Ursprung t = 864 konvergieren allmählich zur Stichprobenvarianz 4,37×10⁻³ des Schockprozesses: 6,05×10⁻³, 5,82×10⁻³, 5,63×10⁻³ und 4,94×10⁻³ an den Horizonten 1, 2, 3 und 10.
- Die univariaten GARCH(1,1)-Gleichungen der Tageslogrenditen von Hang Seng und Nikkei 225 liegen nahe an IGARCH(1,1). Hongkong hat die Koeffizienten 0,143 und 0,855, Japan 0,127 und 0,861. Das wird mit der durch die Subprime-Krise erhöhten Volatilität begründet.
- Im Constant-Correlation-GARCH(1,1) hat das bivariate ARMA(1,1) der quadrierten Schocks einen endlichen Erwartungswert und der Renditeschock eine positiv definite unbedingte Kovarianz, wenn alle Eigenwerte von alpha1 plus beta1 positiv und kleiner als 1 sind.
- Für die Aktienrenditen von IBM und Dell im Vier-Asset-DCC ist die Summe der GARCH-Parameter 0,0372 plus 0,9603 gleich 0,9975. Ihre Volatilitätsreihen zeigen IGARCH-Verhalten, und die Konstanten unterscheiden sich nicht signifikant von null. Die Wechselkursvolatilitäten von Euro und Yen haben einen von null verschiedenen konstanten Term und hohe Persistenz.
- Die Hebeleffekte derselben Aktien sind ebenfalls in IGARCH-Form. Bei einem gemeinsamen Persistenzkoeffizienten von 0,9600 betragen die Hebelkoeffizienten 0,0159 für IBM und 0,0114 für Dell.
- Die univariate Varianzgleichung des gemeinsamen Faktors aus IBM und S&P 500 hat die Koeffizienten 0,110 und 0,825. Die des S&P 500 allein, Tagesdaten 1991 bis 1999, hat 0,092 und 0,894.
- Der Posteriormittelwert von α1 für die monatlichen S&P-500-Logrenditen, Januar 1962 bis Dezember 2009, beträgt 0,837 bei Standardfehler 0,025 und bestätigt starke serielle Abhängigkeit der Volatilitätsreihe.
- Dieser Wert liegt unter dem von Jacquier, Polson und Rossi (1994), die Tagesrenditen des S&P 500 verwendeten.
- Im bivariaten Modell betragen die Posteriormittel α11 = 0,80 und α21 = 0,81, jeweils mit Standardfehler 0,03.
- Die Rückwärtsprognose benutzt η = α0/(1 − α1) mit |α1| < 1 als Niveau der zeitumgekehrten Logvolatilität.
- Im Gauß-GARCH(1,1) derselben Monatsreihe beträgt der Koeffizient von ht−1 0,837, bei t-Ratios aller Koeffizienten über 2,56.
- Die Volatilitätsprognosen eines GARCH(1,1) für die monatlichen S&P-500-Logrenditen steigen mit dem Horizont allmählich zur unbedingten Varianz 3,349/(1 − 0,086 − 0,735) = 18,78.
- Beim GE-GARCH sind die charakteristischen Wurzeln (1 − 0,945B) und (1 − 0,820B) reell und vom Betrag kleiner als 1, deshalb ist die unbedingte Varianz der Rendite endlich.
- Im Markov-Switching-GARCH-M für GE erreicht der Persistenzparameter αi1 + αi2 in Zustand 1 häufig die Grenze 1,0, in Zustand 2 nicht; im Gibbs-Lauf wird αi1 + αi2 < 1 erzwungen.
- Bei scharfem Ausverkauf und Spike des VIX-Spot handeln die VIX-Futures typischerweise in Backwardation, in Erwartung, dass der VIX-Spot schließlich zurückkommt.
- Sonst handeln VIX-Futures typischerweise in Contango. Basisgeschäfte kaufen einen Monat und verkaufen einen anderen, sodass die Basis enger oder weiter wird, und vereinnahmen zusätzlich Carry.
- Abbildung 8.4, CBOE und Bloomberg, zeigt die durchschnittlichen täglichen VIX-Schlüsse der Jahre 2004 bis 2011 in der gedruckten Reihenfolge bei 15,5, 12,8, 12,8, 17,5, 32,7, 31,5, 22,5 und 24,2. Abbildung 8.5 zeigt den historischen VIX-Spot von 1990 bis 2013.
- Volatilität scheint mean-reverting: eine Bewegung zum Mittel ist wahrscheinlicher als eine Bewegung davon weg.
- Liegt die Volatilität über dem Mittel, fällt sie schließlich zurück. Liegt sie darunter, steigt sie schließlich. Sie kreist durch dieses Mittel.
- Mean Reversion der Volatilität ist eine gemeinsame Eigenschaft fast aller gehandelten Basiswerte.
- Anders als der Basispreis, der lange in eine Richtung laufen kann, kehrt die Volatilität zu einem Gleichgewicht zurück.
- Mit längerem Rechenfenster konvergieren Minimum, Maximum und Durchschnitt der realisierten Volatilität zu diesem Mittel.
- Deshalb ist langfristige Volatilität oft leichter zu prognostizieren als kurzfristige. Volatilität ist eine durchschnittliche Schwankung; über lange Fristen gleichen sich große und kleine Bewegungen aus.
- Das wirkt widersinnig, weil man über lange Fristen größere Schwankung erwartet als über kurze.
- Für sehr lange Optionen ist die vernünftigste Prognose die langfristige mittlere Volatilität, weil die Rückkehr kurze Schwankungen entwertet.
- Das EWMA ignoriert diese Rückkehr. GARCH enthält eine Komponente, die angibt, wie schnell die Volatilität zum Mittel zurückkehrt.
- Über lange Fristen ist die Rückkehr wahrscheinlicher als über kurze. Die implizite Volatilität entfernter Verfälle bleibt deshalb näher am Mittel, und selbst eine große Änderung der kurzen impliziten bewegt die lange weniger.
- Bei Optionen auf Natural-Gas-Futures 2009 ist erkennbar, dass die langfristige implizite Volatilität zu einem Mittel zurückkehrt, vielleicht um 40 Prozent.
- Zusätzlich hebt ein saisonaler Faktor einzelne Monate dauerhaft von diesem Mittel ab.
- Der Oktober handelt wegen der Hurrikansaison unabhängig von der sonstigen Termstruktur zu erhöhter impliziter Volatilität.
- Der VIX wird von der Mean-Reversion-Eigenschaft der Volatilität beeinflusst. Auf sehr niedrigem Niveau ist ein Anstieg wahrscheinlicher, auf sehr hohem Niveau ein Rückgang.
- Über einen gegebenen Zeitraum gibt es praktische Grenzen, jenseits derer die implizite Volatilität kaum geht. Ein Händler wäre überrascht, die implizite Volatilität eines Aktienindex unter 5 Prozent oder über 100 Prozent zu sehen, ganz gleich wie lange er den Markt beobachtet.
- Deshalb unterscheiden sich die Erwartungen an VIX-Preise von den Erwartungen an herkömmliche Basiswerte. Diese Erwartungen zeigen sich im Volatilitätsskew der VIX-Optionen.
- Im GARCH(1, 1) sind Phasen hoher Volatilität tendenziell persistent, weil der Betrag von Xt groß ausfallen kann, wenn der vorige Betrag oder die vorige Volatilität groß war; im simulierten Beispiel bleibt die Volatilität länger hoch und fällt danach auf niedrigere Niveaus.
- Im Vergleich mit einem ARCH(1) mit α0 = α1 = 0,5 hält ein GARCH(1, 1) mit α0 = 0,5, α1 = 0,1 und β = 0,85 die Volatilität länger auf hohem Niveau, bevor sie abfällt.
- Ein kovarianzstationäres GARCH(1, 1) hat die endliche unbedingte Varianz α0/(1 − α1 − β), und das gilt genau dann, wenn α1 + β < 1.
- IGARCH ist der Grenzfall, in dem die Summe der ARCH- und GARCH-Koeffizienten gleich 1 ist; die Varianz ist dann unendlich, und der Prozess ist nicht kovarianzstationär. Bei täglichen oder höherfrequenten Renditen liegt die geschätzte Summe oft sehr nahe bei eins, manchmal knapp darüber.
- Ist diese Summe mindestens 1, bleibt die Varianz unendlich. Für den ARCH(1) ist die endliche unbedingte Varianz α0/(1 − α1) genau bei α1 < 1.
- Im kovarianzstationären GARCH(1,1) konvergiert die Prognose der quadrierten Volatilität für wachsenden Horizont fast sicher gegen die unbedingte Varianz α0 / (1 − α1 − β).
- Die Analogie der EWMA-Prognose zu einem IGARCH mit α0 = 0 trägt diese Rückkehr zur unbedingten Varianz nicht: solche Modelle sind nicht wohldefiniert, und IGARCH ist nicht kovarianzstationär.
- Abbildung 4.12 zeigt für die Microsoft-Renditen neben der geschätzten Volatilität der letzten Tage des Jahres 2000 und der GARCH(1,1)-Prognose der ersten zehn Tage 2001 auch die geschätzte unbedingte Volatilität; das Modell ist ohne Leverage-Term.
- Volatilität ist ein mean-reverting Prozess. Die Methode der Positionsgröße muss das einbeziehen. Simulationen führen dann zu einfachen Skalierungsregeln, die Market Makern vertraut sind.
- Volatilität ist nicht konstant: sie kehrt zum Mittel zurück, bildet Cluster und besitzt langes Gedächtnis; der Befund ist unter anderem bei Akgiray (1989) und Turner und Weigel (1992) dokumentiert und robust gegenüber der genauen Schätzmethode.
- Weil die positiven Autokorrelationen schließlich abklingen, kehrt die kurzfristige Volatilität zum langfristigen Mittel zurück.
- Mean Reversion liegt im Variance-Ratio-Test vor, wenn die aus Tagesrenditen gemessene Volatilität größer ist als die aus längeren Renditen gemessene, weil der Markt schwankt, über die längere Frist aber nicht vorankommt.
- Der VIX hat von 1990 bis 2011 eine annualisierte Tagesvolatilität von 0,96, eine annualisierte Wochenvolatilität von 0,84 und eine annualisierte Monatsvolatilität von 0,59; die realisierte Volatilität verhält sich ähnlich.
- Obwohl Volatilität mean-reverting ist, ist der aktuelle Wert des Mittels oft nicht offensichtlich; kurzfristige Schwankungen oszillieren um ein sich langsam änderndes Mittel.
- Das Zusammenspiel von Clustering, also positiver Autokorrelation, und Mean Reversion dominiert die Dynamik der Volatilität.
- Volatilität scheint zumindest lokal mean-reverting zu sein und wird zu ihrem langfristigen Mittel gezogen.
- Volatilität hat mehr große Bewegungen nach oben als nach unten.
- Das GARCH(1,1) lässt hohe Varianz kurzfristig hoch bleiben und führt sie mit E[σ²_{t+τ}] = V + (α + β)^τ (σ²_t − V) exponentiell zur langfristigen Varianz V zurück.
- GARCH-Termstrukturen können nur exponentiell zum langfristigen Mittel laufen und keine gehöckerten Strukturen erzeugen, in denen etwa die Zweimonatsvolatilität über Einmonats- und Dreimonatsvolatilität liegt.
- Bei hohem VIX werden die prozentualen Volatilitätsspannen enger, möglicherweise weil die Händler dann erwarten, dass Mean Reversion dominiert; von Januar 1990 bis Mai 2012 liegt die durchschnittliche Spanne bei VIX über 50 bei minus 11,52 Prozent und bei VIX unter 20 bei 27,75 Prozent.
- Dieser Mean-Reversion-Druck auf die Spanne fehlt im Modell von Bakshi und Madan (2006).
- Händler und Analysten sagen oft, Volatilität sei mean-reverting, unter anderem deshalb wurde GARCH dem exponentiell gewichteten gleitenden Durchschnitt bei der Prognose der realisierten Volatilität vorgezogen. Was damit gemeint ist, bleibt oft ungenau. Dieselbe Unschärfe gibt es bei Trends: Im Rückblick scheint ein Trend offensichtlich, im Voraus ist er schwer zu definieren.
- Die informelle Definition lautet: Eine Zeitreihe ist mean-reverting, wenn sie nach einem Maximum fällt und nach einem Minimum steigt. Sie ist selbsterfüllend. Dass eine Reihe nach ihrem Maximum niedriger liegt, gilt für jede Reihe und ist nicht falsifizierbar. Nach dieser Lesart war der Aktienmarkt Anfang der 1980er-Jahre klar unterbewertet und Mitte 1987 drastisch überbewertet.
- Die formale Definition lautet: Eine Zeitreihe ist mean-reverting, wenn ihre Renditen negative Autokorrelation haben. Eine unterdurchschnittliche Rendite wird später durch eine überdurchschnittliche ausgeglichen. Der VIX erfüllt das. Autokorrelation täglich −0,04, wöchentlich −0,21, monatlich −0,12. Das Modell ist R_t = ρ (R_{t−1} − µ) + µ + σ Z_t.
- Die Händlerdefinition lautet: Eine Zeitreihe ist mean-reverting, wenn sie sich profitabel mit Methoden handeln lässt, die davon ausgehen, dass Bewegungen sich umkehren statt fortsetzen. Das ist viel weiter als negative Autokorrelation. Der VIX besteht auch diesen Test.
- Eine Bollinger-Strategie, die zwei Standardabweichungen über einem EWMA verkauft oder zwei darunter kauft und am nächsten Tagesschluss aussteigt, war seit Januar 1990 ein solider Gewinner: 62,2 Prozent Gewinntrades, durchschnittlicher Gewinner 1,05 Punkte, durchschnittlicher Verlierer 0,93 Punkte. Das System ist in der Praxis unbrauchbar, weil der Kassa-VIX nicht handelt.
- Große Bewegungen der impliziten Volatilität kehren sich oft um. Das ist zu beachten, wenn Optionspositionen eingegangen werden.
- Am VIX von Anfang 1990 bis Ende Juli 2007 sind sofort grobe Züge sichtbar. Zwei Regime, eines hoch und volatil zwischen 20 und 40, eines ruhiger zwischen 10 und 20. Die Volatilität des Index hängt positiv mit dem Niveau zusammen. Große Bewegungen nach oben sind häufiger als nach unten. Zumindest lokal scheint er mean-reverting.
- Die Wochenrenditen des VIX 1990 sind kein Beweis, legen aber nahe, dass diese Form der Mean Reversion zumindest über kurze Zeiträume gilt. Formalere Zeitreihenmodelle bleiben als Handelswerkzeug von begrenztem Nutzen, auch wo Prognoseerfolg beansprucht wird (Ahoniemi 2006; Brooks und Oozeer 2002).
- Weil Volatilität mean-reverting ist, sollte eine Änderung um einen Volatilitätspunkt in den Frontmonatsoptionen von einer etwas kleineren Änderung in den hinteren Monaten begleitet sein. In der Praxis bewegen sich die hinteren impliziten Volatilitäten viel stärker, als ein Modell rationaler Erwartungen vorhersagt. Sie überreagieren.
- Stein (1989) dokumentierte das zuerst. Der Effekt besteht mehr als 20 Jahre später noch.
- Seine Hypothese: Die langfristige implizite Volatilität ist der Durchschnitt aus der kurzfristigen impliziten Volatilität und dem erwarteten künftigen Wert der kurzfristigen impliziten Volatilität. Gleichung 5.22: σ_l minus dem langfristigen Mittel ist ein halb mal (kurzfristige Abweichung plus erwartete künftige kurzfristige Abweichung).
- Nach Erwartungswert und Umstellen soll (künftige kurzfristige Volatilität minus heutige kurzfristige) minus 2 mal (langfristige minus kurzfristige) gleich null sein. Gleichung 5.23. Unter rationalen Erwartungen ist der Prognosefehler nur Rauschen. Stein zeigte, dass das nicht stimmt.
- Unter der Annahme, die instantane Volatilität folge einem AR(1), ist die Proportionalitätskonstante zwischen vorderem und hinterem Niveau zu hoch. Theoretisch etwa 0,85, tatsächlich etwa 0,95. Die hinteren Volatilitäten überreagieren deutlich auf Bewegungen der kürzeren Optionen.
- Beispiel von Stein: langfristiges Mittel 0,15, Frontmonat 0,25. Bei 0,85 sollte die längere Option bei 0,15 + 0,85 mal (0,25 − 0,15) = 0,235 liegen. Bei 0,95 liegt sie bei 0,245. 1989 war das wirtschaftlich unbedeutend, 2012 ist es bedeutsam. Stein spielte die praktische Folge herunter.
- In Kapitel 5 ist die implizite Volatilität ein mean-reverting Prozess.
- Der VIX ist mean-reverting, neigt aber zu größeren Bewegungen nach oben als nach unten.
- Beim Handel von Volatilität muss man bereit sein, anfangs mehr zu tun, wenn ein Trade gegen einen läuft. Dass die Volatilität gegen die Position läuft, zeigt nicht notwendig, dass man falsch liegt.
- Liegen die VIX-Futures über dem Cash-VIX, tendieren sie zu fallen, liegen sie darunter, zu steigen; das widerspricht der Hypothese rationaler Erwartungen, nach der die Futures unverzerrte Prognosen des künftigen Cash-VIX wären und die Basis dann keine Prognosekraft hätte.
- Simon und Campasano (2012) untersuchen den VIX von 2006 bis 2011.
- Weil die Volatilität mean-reverted, war die Spanne der Futures kleiner als die des VIX: der Frontmonat lief von 10,3 bis 69,0, der VIX von einem Tief bei 9,9 bis zu einem Hoch bei 81,1.
- In dieser Stichprobe mittelte der VIX 23,7, der erste Future 23,8 und der zweite 24,4.
- Die Frontmonats-Basis mittelte 0,66, der Future lag also im Mittel um diesen Betrag über dem Cash; das untere Dezil war −1,40 und das obere 2,01.
- Ist der VIX hoch, fällt die Futures-Kurve in der Regel, ist er niedrig, steigt sie; unter 20 war sie dennoch in 22 Prozent der Zeit fallend, zwischen 40 und 50 in 46 Prozent der Zeit steigend.
- Der größte Teil des Gewinns im Basishandel kommt aus dem erwarteten Roll: die Futures laufen in dem erwarteten Tempo auf den Cash-Index zu.
- Hohe Volatilität wird als vorübergehend erwartet.
- Weil hohe Volatilität als vorübergehend erwartet wird, ist es keine gute Idee, sich nach jedem Schub hoher Volatilität herausstoppen zu lassen.
- Um Volatilität handeln zu können, muss besonders das Zusammenspiel von Clustering und Mean Reversion verstanden werden.
- Der größte Teil der Vorhersagbarkeit der Volatilität geht auf Clustering oder Mean Reversion zurück.

## Funktionsweise

- Für ein GARCH(1,1) mit φ = α1 plus β1 < 1 und ohne MA-Teil ist die Varianzprognose der k-Perioden-Rendite [α0 / (1 minus φ)] mal [k minus (1 minus φ hoch k) / (1 minus φ)] plus [(1 minus φ hoch k) / (1 minus φ)] mal der Ein-Schritt-Varianz.
- Die mehrstufige Prognose folgt der Rekursion, dass jede weitere Varianzprognose α0 plus (α1 plus β1) mal der vorherigen Varianzprognose ist.
- Ein robuster Test auf Mean Reversion ist der Variance-Ratio-Test von Campbell, Lo und MacKinlay (1997).

## Voraussetzungen


## Anwendung im Trading

- Die lineare Mean-Reversion-Strategie mit dem Ratio als Signal und einem Lookback von 15 Tagen für Durchschnitt und Standardabweichungen erzielt vom 27. Oktober 2008 bis zum 23. April 2012 eine annualisierte Rendite von 17,7 Prozent bei einer Sharpe Ratio von 1,5.
- Vor Oktober 2008 schnitt diese Strategie deutlich schlechter ab, und der Text hält einen Regimewechsel von VIX und seinen Futures um die Finanzkrise 2008 für einen möglichen Zusammenhang.

## Regeln und Kriterien

- Liegt der Front-Future über dem Cash und ist die erwartete tägliche Konvergenz größer als 0,1 VIX-Punkte, wird der Future verkauft.
- Der Trade wird fünf Tage gehalten.

## Risiken und Grenzen

- Gleichung 5.7 gilt nur, wenn der Basiswert des Futures ein gehandeltes Asset ist; der VIX ist keines, und die Log-VX-Preise gegen die Restlaufzeit fallen nicht auf eine Gerade.
- Vorgeschlagene alternative Formeln für VX, darunter Dupoyet, Daigler und Chen 2011, erklären nach dem Befund des Autors die mean-reverting Eigenschaft der VX-Kalender-Spreads nicht.
- Langfristige Optionen haben größeres Vega als kurzfristige. Je nach Restlaufzeit kann ein Fehler von zwei oder drei Volatilitätspunkten bei einer langen Option mehr wirken als ein Fehler von fünf oder sechs Punkten bei einer kurzen.
- Bei einem Mittel von 25 Prozent können zu einem März von 30 Prozent ein Juni von 28 und ein September von 26 Prozent gehören. Fällt der März auf 20, können Juni 22 und September 24 Prozent stehen.
- Das EWMA ignoriert die Mean Reversion: die Prognosevarianz für morgen ist dieselbe wie für alle späteren Tage.
- Ein realer Prozess weicht vom idealen Normalmodell in drei Punkten ab: dicke Ränder, unterschiedliches Verhalten von Anstiegen und Rückgängen, und eine Standardabweichung, die nicht konstant ist. Der VIX ist das Beispiel für größere Bewegungen nach oben als nach unten.
- In einen mean-reverting Volatilitätstrade hineinzuskalieren verkauft, wie der Verkauf impliziter Volatilität, eine Versicherung gegen Ereignisse, die noch nie eingetreten sind. Man muss bereit sein, das Skalieren zu stoppen, auch wenn der Trade besser aussieht als je zuvor.

## Beispiele

- Ab dem Prognoseursprung Dezember 1999 lauten die GARCH-Volatilitätsprognosen der Horizonte 1 bis 5: 17,98, 18,12, 18,24, 18,34 und 18,42.
- Gold 2001 bis 2010: der Preis stieg von unter 300 auf über 1400 Dollar je Unze. Die Volatilität schwankte von 9 bis über 40 Prozent und kehrte in den Bereich 10 bis 20 Prozent zurück.
- Die Dreimonatsvolatilität des S&P 500 aus Tagesrenditen 2001 bis 2010 kehrt zu einem Mittel irgendwo zwischen 15 und 20 Prozent zurück.
- Beim deutlich ruhigeren Bund liegt dieses Mittel um 5 Prozent.
- Über alle Zweiwochefenster des S&P 500 von 2001 bis 2010 lag das Minimum bei etwa 5 Prozent, das Maximum knapp über 100 Prozent und der Durchschnitt bei etwa 18 Prozent.
- Über alle 300-Wochen-Fenster lagen Minimum, Maximum und Durchschnitt bei etwa 14, 24 und 19 Prozent.
- Gold-Futures und Bund-Futures zeigen über Fenster von 2 bis 300 Wochen dasselbe Zusammenlaufen. Gold- und Bund-Volatilität in den Abbildungen wurden aus den Settlementkursen des Frontmonats gerechnet.
- Im Aktienbeispiel ist die mittlere Volatilität, zu der die implizite zurückkehrt, 30 Prozent. April ist der Primärmonat.
- Juni ändert sich mit 75 Prozent der April-Änderung, August mit 50 Prozent. April 34,27 liegt 4,27 über dem Mittel, Juni 33,20 liegt 3,20 darüber, August 32,14 liegt 2,14 darüber.
- Abbildung 3.1 zeigt die 30-Tage-Schluss-zu-Schluss-Volatilität von SPY von 2000 bis 2011.
- Die Abbildungen 3.5 und 3.6 zeigen den VIX und sein Mittel von 2000 bis 2003 und von 2004 bis 2006; beide Abschnitte sind mean-reverting, aber zu einem sehr verschiedenen Mittel.
- Ungehedgt war der mittlere Gewinn der Shorts 656 Dollar bei 53 Gewinnern und 29 Verlierern, der der Longs 1040 Dollar bei 22 Gewinnern und 20 Verlierern.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 153–172 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-009-p153-p172|S. 153–172]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 362–381 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-020-p362-p381|S. 362–381]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 533–552 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-029-p533-p552|S. 533–552]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 552–571 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-030-p552-p571|S. 552–571]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 666–685 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-036-p666-p685|S. 666–685]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-037-p685-p704|S. 685–704]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 153–172 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-009-p153-p172|S. 153–172]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 172–191 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-010-p172-p191|S. 172–191]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 1–19 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-001-p001-p019|S. 1–19]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 53–65 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-005-p053-p065|S. 53–65]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 102–107 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-008-p102-p107|S. 102–107]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 163–175 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-013-p163-p175|S. 163–175]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 235–242 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-027-p235-p242|S. 235–242]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 258 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-042-p258-p258|S. 258]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 259–262 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-043-p259-p262|S. 259–262]]

## Verwandte Themen

- CGARCH zerlegt die Varianz in eine kurzfristige und eine langfristige Schockreaktion und kann damit langes Gedächtnis abbilden (Engle und Lee 1999; Ding und Granger 1996).
