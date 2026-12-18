---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/11 - Indikatoren/11 - Indikatoren|11 - Indikatoren]]"
weitere_hauptthemen: ["[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"]
unterthema: "Kanalindikatoren"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Average True Range


## Kurzdefinition

- Bei den Turtle Tradern ist N der 20-Tage-exponentielle gleitende Durchschnitt der True Range und steht für die durchschnittliche Preisbewegung des Assets über 20 Tage, also seine Volatilität.
- Die Average True Range mittelt die True Ranges über eine gewählte Periode, zum Beispiel 13 Tage, und macht die Volatilität sichtbar.
- Die Average True Range nach Wells Wilder ist der Durchschnitt der True Range über die letzten X Tage.
- Die Average True Range stammt von J. Welles Wilder Jr. aus New Concepts in Technical Trading Systems und schätzt, wie volatil der Markt ist.
- Kurz gefasst ist sie der Durchschnitt aus Hoch minus Tief, geglättet, sodass jüngere Werte mehr Gewicht haben, und sie zeigt die Schwankung zwischen diesen beiden.

## Kernaussagen

- Faktoren der Average True Range gehören zu den Ansätzen, mit denen über 20 Jahre versucht wurde, Zyklushochs und -tiefs automatisch zu erkennen, neben prozentualer Preisänderung, Gann-Swing-Charts und Momentumzyklen.
- Keiner dieser Ansätze erwies sich als zufriedenstellend. Jeder verfehlt relevante Pivots oder schließt irrelevante ein.
- Faktoren der Average True Range gehören zu den über etwa 20 Jahre getesteten automatischen Verfahren für Zyklushochs und -tiefs, zusammen mit prozentualer Preisänderung, Gann-Swing-Charts und Momentumzyklen. Keines erwies sich als zufriedenstellend.
- Jeder dieser Ansätze hat Schwächen, die relevante Pivots verfehlen oder irrelevante einschließen.
- Volatilität ist in den meisten Fällen nur die Differenz zwischen Tageshoch und Tagestief. Die Average True Range berücksichtigt zusätzlich Gap-Eröffnungen.
- Über das Jahr vor dem Schreiben betrug die Korrelation zwischen dem SPY-Volumen und der Average True Range für SPY 0,82.
- Damit lassen sich über 64 Prozent der Schwankung der Tagespreisbewegung auf Änderungen des Volumens zurückführen.
- Das durchschnittliche Tagesvolumen in SPY lag über dieses Jahr etwas über 122 Millionen Aktien, bei einer Standardabweichung von fast 43 Millionen Aktien.
- Steigt das Volumen, sorgt die höhere Volatilität dafür, dass Stops vom zufälligen Rauschen getroffen werden.
- Trocknet das Volumen aus, sorgt die fehlende Volatilität dafür, dass Gewinnziele nie erreicht werden.
- Steve Ryans Finviz-Scan für den nächsten Tag verlangt eine Average True Range von 1,5 oder höher.
- Daneben verlangt der Scan ein durchschnittliches Tagesvolumen von 1 Million oder mehr, einen Kurs über 20 Dollar und die Lage von Preis und SMA 20 zur SMA 50.
- Durchschnittliches Tagesvolumen, Preisschwelle oder ATR lassen sich ändern, um mehr Aktien zu erhalten.
- Der Scan liefert nachts gewöhnlich 150 bis 210 Aktien. Danach werden Tages-, Stunden-, 15-Minuten- und 5-Minuten-Charts auf die besten Werte für den nächsten Tag geprüft.
- Volatilität und Liquidität stehen im Scan zusammen mit dem Trend, damit Größe und Richtung der Bewegungen in der Tagessession wahrscheinlicher erfasst werden.

## Funktionsweise

- Die Dynamic-Trader-Software hat einen Auto-Swing-Modus, der Hochs und Tiefs entweder nach prozentualer Preisänderung oder nach Faktoren der Average True Range auswählt.
- Der Modus spart beim ersten Durchlauf Zeit. Fast immer muss die Swing-Datei danach bearbeitet werden, weil nicht alle relevanten Pivots erfasst wurden.
- Er spart beim ersten Durchlauf Zeit. Fast in jedem Fall muss die Swing-Datei danach bearbeitet werden, weil nicht alle relevanten Pivots gewählt wurden.
- Die True Range ist das Maximum aus Tageshoch minus Tagestief, Tageshoch minus Schluss des Vortags und Schluss des Vortags minus Tagestief.
- N wird fortgeschrieben als 19 mal N des Vortags plus die heutige True Range, das Ganze geteilt durch 20.
- N gilt als die Volatilität einer Bewegung von einer Standardabweichung.
- Die Mitte einer hohen Wide-Range-Bar dient tendenziell als kurzfristige Unterstützung.
- Weil Volatilität ein Schlüsselfaktor ist, werden ATR-Linien über und unter einem gleitenden Durchschnitt gezeichnet, um die aktuelle Volatilität für Entscheidungen sichtbar zu machen.
- Kerry Lovvorn legt nicht einen, sondern drei Kanäle um einen gleitenden Durchschnitt. Ihre Breite kommt von der Average True Range, gesetzt auf eine, zwei und drei ATRs Abstand.
- Normale Bewegungen bleiben tendenziell im 1-ATR-Kanal. Nur extreme Bewegungen gehen über drei ATRs hinaus, und das zeigt eine nahe Umkehr an.
- Wilder empfiehlt, die Average True Range mit der Konstanten 3,0 zu multiplizieren, genannt ARC, und das Ergebnis als Trailing Stop vom Schluss zu nutzen. Dieser Punkt ist zugleich Ausstieg aus der laufenden Position und Einstieg in eine neue Position.
- Dieser Ausstieg ist nahezu derselbe wie der Ausstieg des Random-Entry-Systems, nämlich das Dreifache der Average True Range.
- ATR = (PrevATR * (n - 1) + TR) / n; PrevATR ist die ATR der Vorperiode, n die Periode, typischerweise 14, und TR die True Range der aktuellen Periode.
- Die True Range ist der größte von drei Werten: aktuelles Hoch minus aktuelles Tief, der Betrag aus aktuellem Hoch minus vorherigem Schluss und der Betrag aus aktuellem Tief minus vorherigem Schluss.
- Die erste ATR ist (1/n) mal der Summe der True Ranges von i = 1 bis n.
- Bei Volatilität und einer Börse mit Handel rund um die Uhr entfallen die beiden Abstände zum vorherigen Schluss, weil dieser Schluss das aktuelle Open ist und schon zwischen Hoch und Tief liegt; auf Binance ist die True Range Hoch minus Tief.
- ATR = (PrevATR * (n - 1) + TR) / n; n steht typischerweise auf 14 Perioden.
- Bei Volatilität und einer Börse mit 24-Stunden-Handel ist auf Binance die True Range Hoch minus Tief, weil der vorherige Schluss das aktuelle Open ist und schon zwischen Hoch und Tief liegt.
- Kurz gefasst ist die ATR der Durchschnitt aus Hoch minus Tief, geglättet zugunsten der jüngeren Werte, und sie zeigt die Schwankung zwischen Hoch und Tief.
- ATR Bands von TheTrdFloor zeichnen zwei Bänder, eines über und eines unter dem Preis, auf Basis der Average True Range.
- Im gesetzten Beispiel wird die ATR über 14 Kerzen berechnet, das Ergebnis mit 2 multipliziert und auf beide Seiten des Close geplottet.
- Zusätzlich lässt sich ein Take-Profit-Band auf Basis der ATR anzeigen. Der Autor nutzt es zunächst nicht.

## Voraussetzungen


## Anwendung im Trading

- Ein Stop bei 1N hat an einem Tag etwa 16 Prozent Wahrscheinlichkeit auszulösen, nur die linke Seite der Verteilung als Verluste gezählt, ungefähr einmal alle 6,25 Tage.
- Ein Stop bei 2N, zwei Standardabweichungen, hat nur rund 2 Prozent Chance, 2,3 von 100 Tagen oder einmal alle 43,5 Tage.
- Kerry Lovvorn zeichnet drei Linienpaare um einen gleitenden Durchschnitt: bei einer, zwei und drei ATRs über und unter einem EMA. Sie dienen Einstiegen, Stops und Gewinnzielen.
- Normale Rückläufe laufen nahe der Marke minus eine ATR unter dem EMA aus; gekauft wird unter dem Wert, also unter dem EMA, und die Frage ist, wie weit darunter.
- Der Stop soll mindestens eine ATR vom Einstieg entfernt liegen. Alles Nähere steht im normalen Marktrauschen und wird leicht von einer zufälligen Kurzbewegung getroffen. Weiter weg wird er eher nur von einer echten Umkehr getroffen.
- Nach dem Kauf werden, je nach bullischer Einschätzung, Gewinnorders bei +1, +2 oder sogar +3 ATR gelegt. Kerry steigt in Schritten aus: ein Drittel bei 1 ATR, ein weiteres Drittel bei 2 ATR, der Rest bei 3 ATR.
- Es ist sehr ungewöhnlich, dass ein Markt längere Zeit außerhalb von drei ATRs handelt; das sind Extrembewegungen. Außerhalb der drei ATRs, aufwärts oder abwärts, ist ein Rücksetzer zu erwarten.
- ATR-Kanäle umschließen nicht nur Preise, sondern auch technische Indikatoren, um Extremniveaus zu finden, an denen Trends wahrscheinlich umkehren. Elder nutzt ATR-Kanäle auf den Wochencharts des Force Index.
- Die durchschnittliche Tagesspanne der letzten 10 Tage, zum Beispiel die Average True Range, gilt in diesem Schutzstop-Beispiel als das Rauschen des Marktes.
- Läuft der Preis um diesen Betrag oder um ein Vielfaches davon gegen die Position, ist das ein Anlass auszusteigen, weil das Konzept nicht zu arbeiten scheint.
- Im Beispiel eines Volatility-Breakout-Signals hat die durchschnittliche Tagesspanne der letzten 10 Tage, zum Beispiel die Average True Range, 4 Punkte betragen.
- Das Signal kann das 1,5-Fache dieser Spanne sein, also 6 Punkte. Eingestiegen wird bei einem Move von 6 Punkten ab dem Schluss des Vortags.
- Als optionales Zeichen hoher Volatilität bei einem Gap-Climax gilt, dass die Average True Range der letzten 5 Tage das Zwei- bis Dreifache der Average True Range der letzten 50 Tage ist. Dieses Kriterium muss nicht erfüllt sein.
- Im Zufallseinstiegssystem wird die Volatilität als exponentieller gleitender 10-Tage-Durchschnitt der Average True Range gemessen. Der anfängliche Stop liegt beim Dreifachen dieser Volatilitätszahl.
- Derselbe Stop beim Dreifachen der Volatilität wird vom Schluss nachgezogen und darf sich nur zugunsten der Position bewegen. Er rückt näher, wenn der Markt in die gewünschte Richtung läuft oder wenn die Volatilität schrumpft.
- Unter den besten Einstiegen nennt der Text einen Volatility Breakout an einem einzelnen Tag von etwa dem 0,8-Fachen der Average True Range, besonders für Marktprognostiker.
- Ein nützlicher Stop ist die Average True Range der letzten 30 Tage plus ihrer Standardabweichung: eine Stufe ist diese Summe plus 10 Prozent Korrektur, eine andere die Average True Range plus zwei Standardabweichungen plus 20 Prozent Korrektur.
- Ein großer Volatilitätsmove gegen die Position, im Beispiel das Zweifache der durchschnittlichen Tagesvolatilität an einem Tag, ist ein Ausstieg. Bei IBM, Schluss 145 Dollar und Tagesvolatilität 1,50 Dollar, liegt der Ausstieg am nächsten Tag bei 142 Dollar. Als alleiniger Ausstieg taugt er nicht, weil er mit jedem tieferen Schluss nachzieht und der Kurs theoretisch bis null laufen kann.
- Ein skizziertes System nutzt das Dreifache der Volatilität als Worst-Case-Stop und als täglich vom Schluss nachgezogenen Trailing Stop, zusätzlich den Ausstieg beim Zweifachen der Tagesvolatilität gegen die Position an einem einzigen Tag, und verengt den Trailing Stop nach einem 4-R-Gewinn auf das 1,6-Fache der Average True Range.
- Der Standard-Trendfolger im Beispiel nutzt einen adaptiven gleitenden Durchschnitt als Einstieg und einen Trailing Stop beim Dreifachen der Volatilität, sowohl zum Schutz des Anfangskapitals als auch zur Gewinnmitnahme. Das Anfangsrisiko ist viel größer, weil es das Dreifache der durchschnittlichen Tagesspanne ist.
- Beim Volatility-Breakout-Einstieg wird ein- oder ausgestiegen, wenn der Markt um das 0,7-Fache der Average True Range der letzten 5 Tage steigt oder fällt. Die Maximum Adverse Excursion lag in den Tests selten über dem 0,4-Fachen, das deshalb der Anfangsstop wird. Das Gewinnziel ist das 0,6-Fache und wird in mindestens 60 Prozent der Fälle erreicht.
- Die meisten langfristigen Trendfolger nutzen ziemlich weite Trailing Stops, ein Mehrfaches der durchschnittlichen Tagesspanne, und verdienen in 40 bis 50 Prozent der Fälle bei einem Verhältnis von Gewinn zu Risiko von 2,0 bis 2,5.
- Sind die Stops kleiner als die Tagesspanne, sollen die Risiko-Prozentsätze etwa halb so groß sein wie die hier genannten, oder noch kleiner. Wer sehr enge Stops nutzt, sollte das Volatility-Modell für die Positionsgröße erwägen.
- Im Goldbeispiel mit 50.000 Dollar, Gold bei 400 Dollar je Unze und einer Tagesrange von 3 Dollar über die letzten 10 Tage ist das Volatilitätsmaß ein 10-Tage-einfacher gleitender Durchschnitt der Average True Range. Der Kontrakt umfasst 100 Unzen, ein Punkt ist 100 Dollar wert, die Tagesvolatilität also 300 Dollar je Kontrakt.
- Bei höchstens 2 Prozent des Eigenkapitals als Volatilität, also 1.000 Dollar, ergeben 300 Dollar je Kontrakt 3,3 Kontrakte. Das Modell erlaubt den Kauf von 3 Kontrakten.
- In Tabelle 12-6 zum 55/21-System über zehn Rohstoffe und elf Jahre ist die Volatilität der 20-Tage-Durchschnitt der Average True Range.
- Ein Risiko von 5 Prozent auf den Stop am 21-Tage-Extrem entspricht nach dem Vergleich der Tabellen etwa 1 Prozent des Eigenkapitals auf der 20-Tage-Average-True-Range. Diese Basiszahlen sind vor der Wahl der Prozentsätze entscheidend.
- Beim Dow-30-Portfolio bestimmt die Average True Range der letzten 10 Tage die Aktienvolatilität. Bei 0,5 Prozent Volatilität auf eine Million Dollar bleibt die Exposure auf die laufende Marktvolatilität je Position bei 5.000 Dollar.
- Betrug die Average True Range 5 Dollar, also 500 Dollar je 100 Aktien, dürfen bei diesem 0,5-Prozent-Limit anfangs 1.000 Aktien gekauft werden.
- Ein Volatility Breakout von 1,5 ATR steigt ein, wenn der Markt vom heutigen Eröffnungskurs um mehr als das 1,5-Fache der Average True Range der letzten X Tage nach oben oder unten läuft.
- Manche Trader setzen den Trailing Stop mit gleitenden Durchschnitten oder mit fortgeschritteneren Volatilitätswerkzeugen wie dem ATR.
- Den idealen Abstand eines Trailing Stop automatisch festzulegen ist nicht leicht, weil es wegen der ständig wechselnden Märkte und Kursbewegungen keinen idealen Abstand gibt; der ATR ist in dieser Anwendung besonders nützlich.
- Feste Stop-Methoden passen sich den laufenden Verschiebungen in der Aktivität der Marktspekulanten nicht an.
- Ein adaptiver Trader braucht eine Berechnung von Preiszielen und Stop-Niveaus, die zu den sich entwickelnden Marktbedingungen passt; jede einheitliche Methode neigt dazu, schlechter abzuschneiden, wenn sich die Bedingungen ändern.
- Der Autor nutzt sie vor allem, um Stop-Losses so zu setzen, dass die Volatilität den Stop nicht auslöst, bevor der Trade Zug bekommt.
- In seiner Volatilitätskategorie stehen unter anderem Keltner-Kanäle, Bollinger-Bänder, die Average True Range, die Standardabweichung, Volatility Channels, der Rate of Change und Donchian-Kanäle.
- Eine Prognose bestätigt er gewöhnlich mit Information aus mindestens drei Kategorien, die einander wenig beeinflussen; zwei Indikatoren auf demselben Teil der Tickerdaten liefern kaum mehr als einer.
- Eine Ausstiegsregel schließt den Trade mit Verlust, sobald der Kurs um das Zweifache der Average True Range unter den Einstieg fällt; das heißt ein Stop bei 2 ATRs.
- Der Standard-ATR liegt als rote Linie im unteren Fenster, und die ATR Trailing Stops von HPotter legen ATR-Vielfache auf den Hauptchart, wo ein Stop-Loss sitzen kann.
- Stellt man das Smoothing auf SMA, ändert das die Formel; ein externer ATR aus Python-Bibliotheken bekommt dieses Smoothing nicht noch einmal auf das Ergebnis.
- Der anfängliche Stop kann auf einem Vielfachen der Average True Range liegen, neben Unterstützung oder Widerstand, einem Fibonacci-Niveau, einer runden Zahl oder einer Bedingung aus dem Orderbuch.
- Im Beispiel steht der Stop 2,5 ATR vom Einstieg entfernt.
- Der Autor hält die ATR sowie Unterstützung und Widerstand für die besten Grundlagen gewöhnlicher Stop-Losses.
- Mit gleitendem Durchschnitt, RSI, ATR und On-Balance Volume soll vertraut gehandelt werden, bevor ein Indikator außerhalb dieser Gruppe hinzukommt.
- Die ATR liefert die Volatilitätsdaten einer Strategie; die übrigen Kategorien sind Trendanalyse, Trendindikatoren, Momentum und Volumen, und drei Trendindikatoren zugleich sollen nicht verwendet werden, weil sie dieselben Daten dasselbe sagen lassen.
- Die ATR-Bänder helfen bei der Platzierung des Stop-Loss. Der Stop liegt mindestens beim Doppelten des ATR-Volatilitätsbands.
- Beim DATA/BUSD-Trade wurde ein Chance-Risiko-Verhältnis von 1,6 angestrebt, der Abstand vom Take-Profit zum Einstieg geteilt durch den Abstand vom Einstieg zum Stop, bei einem Stop von mindestens dem Doppelten des ATR-Bands.

## Regeln und Kriterien

- Ein Stich über plus 3 ATRs ist eine Warnung: Der Aufwärtstrend hat ein Extrem erreicht. Danach ist zu beobachten, ob plus 2 ATRs halten.
- Können die Preise nicht über plus 2 ATRs halten, werden Long-Positionen mit Gewinn geschlossen.
- Ein Rückgang, der bei minus 2 ATRs stoppt, ist ein Zeichen der Bodenbildung. Halten die Preise danach über minus 2 ATRs, wird der Boden aufgebaut.
- Ein falscher Abwärtsausbruch, der minus 3 ATRs erreicht und dieses Tief verwirft, ist ein Kauf.
- Kerry Lovvorn setzt ATR-Stops: Wird während eines Preisbars eingestiegen, liegt der Stop mindestens eine Average True Range vom Extrem dieses Bars entfernt. Ein Stop bei zwei ATR ist noch sicherer.
- Derselbe ATR-Abstand kann als Trailing Stop bei jedem neuen Bar nachgezogen werden. Das Prinzip ist, den Stop außerhalb des Marktrauschens zu legen.
- Der gezeigte 2-ATR-Stop am S&P 500 ist ein Close-only-Stop. Intraday-Kreuzungen zählen nicht. Der Markt muss unter dem Stop schließen, damit er greift.
- Ein Spike Bounce liegt vor, wenn der 20-Tage-New-High-New-Low-Index unter minus 500 fällt und danach wieder über dieses Niveau steigt. Die rote Linie läuft zwei ATR unter den Hochs der S&P-Bars, solange das Signal gilt.
- Die Spike-Bounce-Signale A, B und C waren sehr ergiebig, E war zur Zeit der Niederschrift noch aktiv, D endete mit Verlust. Es gibt keine universell profitablen Signale.
- Wird das Rauschen als die Aktivität des Tages genommen, nähert ein 10-Tage-Durchschnitt der Average True Range dieses Tagesrauschen. Mal einer Konstanten zwischen 2,7 und 3,4, ein Vorschlag von J. Wells Wilder, liegt der Stop weit genug außerhalb des Rauschens und ist wahrscheinlich ein guter Stop für die meisten langfristigen Trendfolger.
- Volatilitätsstops setzen voraus, dass die Volatilität zum Teil Marktrauschen ist. Ein Stop beim Mehrfachen der Average True Range, im Beispiel das Dreifache, liegt wahrscheinlich jenseits des unmittelbaren Rauschens. Nach der Erfahrung des Autors gehören Volatilitätsstops zu den besten Stops.
- Der Volatilitäts-Trailing-Stop, den Wilder als Erster vertrat, soll irgendwo zwischen dem 2,7- und dem 3,4-Fachen der Average True Range der letzten 10 Tage liegen. Im Random-Entry-System wurde 3,0 benutzt. Das Dreifache der Tagesvolatilität hält den Stop aus dem Rauschen.
- Wer die Wochenvolatilität nutzt, kommt wahrscheinlich mit einem Stop zwischen dem 0,7- und dem 2-Fachen der Wochenvolatilität aus.
- Die Zahl rechts vom Ersteller, hier 3467 bei ATR Bands, zählt, wie viele Nutzer den Indikator hinzugefügt haben. Eine größere Zahl spricht gewöhnlich für einen besseren Indikator. Bei kleiner Zahl finden sich meist Indikatoren mit Fehlern, gelegentlich auch brauchbare Ausnahmen.

## Risiken und Grenzen

- Eine Linie bei 2,5 ATRs unter dem Kurs wirft die Frage auf, wie oft sie berührt wird und ob die ATR den Trade vor normalen Preisschwankungen schützt.

## Beispiele

- Abbildung 41.2 zeigt RSOL im Tageschart mit 21-Tage-EMA, Kanälen bei 1, 2 und 3 ATR, MACD-Histogramm 12-26-9 und dem Impulse-System. Die Flächen A bis I setzen Warnung, Verkauf, Bodenalarm und den Kauf am falschen Abwärtsausbruch genau auf diese ATR-Abstände.
- Liegt die Average True Range bei etwa 3 Punkten, ist das 0,8-Fache 2,4 Punkte. Schließt der Markt bei 35, liegt ein Aufwärts-Volatility-Breakout bei 37,4 und ein Abwärts-Breakout bei 32,6.
- Bei Mais ist die Tagesvolatilität etwa 3 Cent. Mal 5.000 Bushel je Kontrakt sind das 150 Dollar. Ein Stop beim Dreifachen dieser Volatilität liegt bei 450 Dollar. Ist der durchschnittliche Verlust nur die Hälfte, 0,5 R, liegt er bei etwa 225 Dollar.
- Die Aktie ABCD steht bei 48 Dollar, die Tagesvolatilität bei etwa 50 Cent. Der Stop von 1,50 Dollar verkauft bei 46,50 Dollar und verliert 150 Dollar auf 100 Aktien.
- Im Gewinntrade der Abbildung 9-1 beträgt die Maximum Adverse Excursion 812 Dollar, der nicht eingezeichnete Drei-ATR-Stop liegt 3.582 Dollar entfernt. Die Excursion ist damit weniger als 25 Prozent des Stopwerts.
- Britische Pfund 1985 bis 1992, Channel-Breakout und Drei-ATR-Stop: Kein Gewinntrade hatte eine Maximum Adverse Excursion über dem 1,5-Fachen der Average True Range, und nur 3 von 24 Gewinntrades, 12,5 Prozent, lagen über einer Average True Range. 66,7 Prozent der Verlusttrades lagen darüber, fast die Hälfte über 1,5, der Mittelwert aller Verlusttrades war 1,44 Average True Ranges.
- T-Bonds bei 112 Dollar haben eine Tagesspanne von etwa 0,775. Das Dreifache davon macht oder verliert 2.325 Dollar. Mais macht oder verliert bei drei Tagesspannen etwa 550 Dollar. Das Portfolio hängt dann zu etwa 80 Prozent an den Bonds und zu etwa 20 Prozent am Mais.
- Im S&P ist die Tagesvolatilität 10 Punkte, der Stop beim Dreifachen 30 Punkte, der mögliche Verlust 7.500 Dollar, die Hälfte eines Kontos von 15.000 Dollar.
- Schließt IBM bei 139 und schwankt der Kurs am nächsten Tag zwischen 141 und 143 3/4, beträgt die Spanne ohne Gap 2,5 Punkte. Die True Range einschließlich der Gap-Eröffnung von etwa 2 Punkten reicht von 139 bis 143 3/4 und beträgt 4 3/4 Punkte.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 125–144 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-010-p125-p144|S. 125–144]]
- High Probability Trading Strategies_ Entry to Exit Tactics for the Forex, Futures, and Stock Markets.pdf, S. 144–152 → [[Trading/Pilot/blocks/high-probability-trading-strategies/high-probability-trading-strategies-block-011-p144-p152|S. 144–152]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-002-p020-p039|S. 20–39]]
- The New Trading For a Living.pdf, S. 134–153 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-008-p134-p153|S. 134–153]]
- The New Trading For a Living.pdf, S. 248–267 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-014-p248-p267|S. 248–267]]
- The New Trading For a Living.pdf, S. 305–324 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-017-p305-p324|S. 305–324]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 41–50 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-004-p041-p050|S. 41–50]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 64–74 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-006-p064-p074|S. 64–74]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 93–112 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-009-p093-p112|S. 93–112]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 112–126 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-010-p112-p126|S. 112–126]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 127–146 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-011-p127-p146|S. 127–146]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 159–178 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-013-p159-p178|S. 159–178]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 178–183 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-014-p178-p183|S. 178–183]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 362–381 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-020-p362-p381|S. 362–381]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 59–78 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-004-p059-p078|S. 59–78]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 96–115 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-006-p096-p115|S. 96–115]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 115–134 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-007-p115-p134|S. 115–134]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 172–191 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-010-p172-p191|S. 172–191]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 229–248 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-013-p229-p248|S. 229–248]]

## Verwandte Themen
