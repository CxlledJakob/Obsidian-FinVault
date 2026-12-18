---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Stress Test


## Kurzdefinition


## Kernaussagen

- Hat das Modell im Backtest frühere Stressphasen überstanden, gibt es nach der Erfahrung des Autors keinen Grund, den Hebel vor einer kommenden Krise zu senken.
- Besser ist ein von Anfang an konservativerer Hebel in guten Zeiten als eine Senkung in schlechten, weil die unbekannten Unbekannten schaden und das Modell vor ihnen nicht abgeschaltet werden kann.
- Ein Stresstest soll über das VaR hinausgehen und die möglichen Worst-Case-Szenarien finden. Der Text nennt zwei brauchbare Wege.
- Der erste Weg backtestet den eigenen Gewinn und Verlust über die letzten 500 Handelstage. Bei etwa 252 Handelstagen im Jahr sind das rund zwei Jahre.
- Die Tage werden vom besten zum schlechtesten sortiert. Angesehen werden der Durchschnitt der fünf schlechtesten Tage, also das schlechteste eine Prozent aller Tage, und der schlechteste Tag. Diese Zahl liegt über dem VaR.
- So wird sichtbar, was in Bewegungen von drei Standardabweichungen oder in Tail-Ereignissen verloren werden kann.
- Große Bewegungen kommen häufiger vor, als man erwartet. Politische und wirtschaftliche Umbrüche, wissenschaftliche Durchbrüche, Naturkatastrophen und Übernahmen können Märkte dramatisch verschieben.
- Optionen, die unmöglich ins Geld laufen sollten, sind dann genau das geworden.
- Die Netto-Kontraktposition zeigt, was bleibt, wenn bei einem dramatischen Fall alle Puts wie kurze Basiswerte wirken oder bei einem dramatischen Anstieg alle Calls wie lange Basiswerte.
- Wer sehr weit aus dem Geld verkauft hat und die Optionen für wertlos hält, stellt der Clearingstelle trotzdem Margin je kurzer Option. Zurückkaufen lohnt, wenn der Preis unter dieser Margin liegt und das Kapital anders besser arbeitet.
- Viele Börsen erlauben ein Cabinet Bid von gewöhnlich einer Währungseinheit. Ist das Mindestpreis an einer US-Börse 5,00 Dollar, kann das Cabinet Bid 1,00 Dollar sein, damit als wertlos geltende Long- oder Short-Optionen aus dem Konto genommen werden. Die Bedingungen setzt jede Börse.
- Ein Clearinghaus kann Kapital für eine Bewegung des Basiswerts um 20 Prozent in beide Richtungen verlangen oder für eine Verdopplung der impliziten Volatilität. Sonst wird nachgeschossen oder die Position verkleinert.
- Die Analyse soll vorab festlegen, wie Gewinne bei günstigem Verlauf vergrößert und Verluste bei ungünstigem begrenzt werden.
- Bei schnellem Fall kann das Überleben vor der Theorie stehen: Puts zum Markt kaufen, auch zu überhöhten Preisen und bei steigender impliziter Volatilität.
- Ist die Firma ein Übernahmeziel, ist wenigstens ein Teil des Aufwärtsrisikos zu decken, etwa durch höhere Calls, auch wenn diese wegen der bekannten Übernahme teuer sind.
- Die Analyse deckt nicht jede Lage. Ändert sich die implizite Volatilität anders als erwartet, ist die Analyse falsch und die Handlung muss sich den neuen Bedingungen anpassen.
- Die Schranken für ein Risikomaß eines aggregierten Verlusts, wenn nur die Randverteilungen bekannt sind, lassen sich als Stresstest des Risikomaßes bezüglich der Abhängigkeitsstruktur lesen. Der obere Wert ist die schlimmstmögliche Risikoausprägung der Position. Scharf heißt eine Schranke, wenn jede engere Schranke von irgendeinem Zufallsvektor verletzt wird, der mit den gegebenen Rändern vereinbar ist.
- Typische Aggregate in diesem Stresstest sind die Summe der Verluste, der maximale Einzelverlust, ein Excess-of-Loss-Vertrag als Summe der positiven Überschüsse über Schwellen, ein Stop-Loss auf die Summe und eine kombinierte Position, die den größten Verlust nur zahlt, wenn die Summe ihr hohes Quantil überschreitet. Im Kreditrisiko kann die letzte Position einem Korb entsprechen, der den größten Verlust nur bei einem sehr hohen Gesamtverlust auszahlt.
- Verallgemeinerte Szenarien erzeugen das kohärente Maß als Supremum der Erwartungswerte von L unter allen Wahrscheinlichkeitsmaßen einer Menge P, eingeschränkt auf Verluste mit endlichem Erwartungsbetrag unter jedem dieser Maße. Auf einem endlichen Zustandsraum ist jedes kohärente Risikomaß von dieser Form. Szenariobasierte Maße werden an der Chicago Mercantile Exchange verwendet.
- Die oberen VaR-Schranken bei gegebenen Rändern sind der Abhängigkeitstresstest. Bei zwei standardnormalen Risiken liegt der schlimmstmögliche VaR der Summe bei 95 Prozent bei 3,92, der komonotone Vergleichswert bei 3,29. Abbildung 6.1 zeigt die Worst-Case-Kurve über der komonotonen Kurve.
- Für identische Pareto-Ränder Pa(1,5, 1) mit Erwartungswert 2 gibt Tabelle 6.1 die dualen Oberschranken und die komonotonen Werte der Summe in Tausend. Bei 56 Risiken und α = 0,99 stehen 3,32 gegen 1,15, bei 1000 Risiken und α = 0,999 stehen 294,47 gegen 99,00. In jedem Feld der Tabelle, Dimensionen 8, 56, 100 und 1000 sowie Niveaus 0,90, 0,95, 0,99 und 0,999, liegt die duale Schranke über dem komonotonen Wert. Die Größen 8 und 56 gehören zum operationellen Risiko mit bis zu 56 Klassen und VaR bei 99 Prozent oder höher, 100 und 1000 zu typischen Kreditportfolios.
- Ein angepasstes Modell der verallgemeinerten Extremwertverteilung für Blockmaxima dient der Analyse von Stressverlusten auf zwei Wegen: die Häufigkeit des Stressereignisses festlegen und seine Größe schätzen, das Return-Level-Problem, oder die Größe festlegen und die Häufigkeit schätzen, das Return-Period-Problem.
- Das k-n-Block-Return-Level ist das (1 − 1/k)-Quantil der Verteilung des n-Block-Maximums und wird grob als das Niveau gelesen, das im Mittel in einem von k Blöcken überschritten wird. Der Zehn-Handelsjahr-Return-Level rechnet mit 260 Handelstagen je Jahr, nur als Durchschnitt.
- Die Return Period des Ereignisses, dass das n-Block-Maximum die Schwelle u überschreitet, ist 1 geteilt durch die Überlebensfunktion von H an der Stelle u. Sie ist so definiert, dass das zugehörige Return-Level gleich u ist. Bei starker Clusterneigung können innerhalb dieses einen Blocks mehrere Überschreitungen von u auftreten.
- Aus den S&P-Daten bis zum Abend des 16. Oktober 1987 ist das Zehnjahres-Return-Level 4,3 % mit 95-Prozent-Konfidenzintervall (3,4; 7,1), das 20-Semester-Return-Level 4,5 % mit Intervall (3,5; 7,4).
- Der S&P-Fall vom 19. Oktober 1987 um 20,5 % an einem Tag liegt außerhalb des 95-Prozent-Intervalls für einen Zehnjahresverlust. Die Punktschätzung eines 50-Jahres-Return-Levels ist 7,0 % mit Intervall (4,7; 22,2), sodass der Crash nahe der Obergrenze des Intervalls für dieses seltenere Ereignis liegt.
- Die Return Period eines Verlusts von 20,5 % hat aus den Jahresmaxima die Punktschätzung 2100 Jahre, das 95-Prozent-Intervall reicht von 45 Jahren bis im Wesentlichen nie. Aus den Halbjahresmaxima ist die Punktschätzung 1400 Semester, das Intervall reicht von 100 bis 1,6 Millionen Semestern.
- Am 16. Oktober 1987 ließ sich über ein Ereignis dieser Größenordnung mit den vorhandenen Maxima nichts Sinnvolles sagen. 28 Maxima sind zu wenige für ein 50-Jahres-Ereignis.
- Bei den dänischen Feuerschäden von 1980 bis 1990 lässt sich mit der angepassten verallgemeinerten Pareto-Verteilung die erwartete Schadenhöhe schätzen, gegeben dass der Schaden eine vorgegebene Schicht erreicht, etwa die Schwelle von 10 Millionen Kronen oder eine höhere Schwelle, über die lineare mittlere Exzessfunktion.
- Die Fähigkeit, die Verpflichtungen zu erfüllen, soll unter Depressionsbedingungen gemessen werden, nicht unter Prosperität.
- Jede Anleihe kann sich gut entwickeln, wenn die Bedingungen günstig sind. Erst die Bewährungsprobe der Depression macht den Vorteil starker gegenüber schwachen Papieren sichtbar und entscheidend.
- Die Jahre 1931 bis 1933 lassen sich als Labortest der Anlagestandards betrachten, mit Belastungen, die in den gewöhnlichen Wechselfällen der Zukunft nicht zu erwarten sind. Selbst wenn jene Bedingungen sich nicht wiederholen, wirft das damalige Verhalten der verschiedenen Papiere Licht auf Anlagefragen.
- Nahezu alle Eisenbahn- und Versorgeranleihen, die Anfang 1937 einigermaßen strenge quantitative Tests erfüllten, kamen durch den Einbruch 1937 bis 1938 mit vergleichsweise kleinem Kursrückgang und ohne Beeinträchtigung der inneren Stellung. Papiere beider Gruppen mit unterdurchschnittlicher Gewinnabdeckung für 1936 erlitten meist einen wirklich schweren Kursverlust, der in manchen Fällen der Vorbote finanzieller Schwierigkeiten war.
- Bei Industrieanleihen unterscheiden sich 1937 bis 1938 und 1931 bis 1933 so deutlich, dass die Haltung davon abhängen kann, ob der Anleger sich gegen den schwereren oder den leichteren Depressionsgrad schützen will. Der schwerere Test zeigt, dass eine hohe Marge in guten Zeiten gegen lange Betriebsverluste wirkungslos sein kann. Der leichtere weist eher darauf, dass durch vergangene Gewinne stark abgestützte Papiere Depressionen überstehen.
- Eine Best Practice sind historisch fundierte Stresstests, damit man weiß, wie weit der Markt in der gewählten Haltedauer und bei absehbaren Volatilitätsniveaus gegen einen laufen kann.
- Für eine über Nacht gehaltene S&P-Futures-Position sind Worst-Case-Szenarien von Overnight-Bewegungen im aktuellen Volatilitätsregime zu prüfen.
- Diese Szenarien können eine adverse Excursion von 1 Prozent sein.
- Eine einfache historische Prüfung der Trefferwahrscheinlichkeit eines gegebenen Abwärtsniveaus zeigt, dass ein Verhältnis von 5:1 nicht attraktiv ist, wenn die Chance des vorherigen Ausstoppens 8:1 beträgt.
- Der Leitsatz, vor allem anderen keinen Schaden anzurichten, gilt für Trader wie für Ärzte.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Für die VaR-Berechnung nennt der Text als interessierende Wahrscheinlichkeit p = 0,01 im Risikomanagement und p = 0,001 im Stresstest.
- Im fortgeschrittenen Messansatz müssen Banken Stressszenarien sowohl für die Verlusthöhe, als Parameterschocks auf die Modellparameter, als auch für die Korrelation zwischen Verlustarten ergänzen.
- Diese Stressszenarien treten neben interne Daten repetitiver Hochfrequenzverluste über drei bis fünf Jahre und relevante externe Daten nicht-repetitiver Niederfrequenzverluste.
- Festwertanlagen sind vom Standpunkt des Unglücks zu wählen.
- Der Härtetest eines Anleiheemittenten ist nach Graham die Erfüllung der Verpflichtungen in einer Depression, nicht in mittlerem Wohlstand.
- US Savings Bonds lösen das Problem für den Kleinanleger, weil das Rückgaberecht nach Wahl des Inhabers sie gegen einen niedrigeren Preis schützt; diese Baby Bonds haben die Lage der meisten Wertpapierkäufer revolutioniert.
- Die logischste Reaktion auf die unsichere Zinslage sei eine Vorliebe für Laufzeiten von nicht länger als etwa fünfzehn Jahren ab Kauf.
- Umsichtige Anleger haben stets die Verpflichtungen alteingeführter Unternehmen bevorzugt, die gezeigt haben, dass sie schlechte Zeiten ebenso wie gute überstehen.
- Vertrauen in das Durchstehen einer Depression kann entweder darauf ruhen, dass das Geschäft gegen eine drastische Schrumpfung der Ertragskraft immun ist, oder darauf, dass die Sicherheitsmarge eine solche Schrumpfung ohne Gefahr trägt.
- Anleihen auf der Grundlage ihrer Fähigkeit auszuwählen, eine Depression zu überstehen, verlangt bei Eisenbahnen in normalen Zeiten eine größere Sicherheitsmarge, als früher für nötig gehalten wurde.
- Bei jeder Änderung des Buchs wird das Portfolio durch Stresstests geschickt.
- Die Stresstests schätzen, wie viel das Portfolio in vergangenen Marktszenarien verloren hätte.
- Allen dimensioniert die einzelnen Positionen und das Gesamtportfolio so, dass sie die vom Stresstest ausgewiesenen Marktbedingungen und Risiken überstehen.

## Risiken und Grenzen

- In langen Phasen niedriger Volatilität ist noch mehr Vorsicht nötig. Waren die letzten 500 Handelstage vergleichsweise zahm, zeigen selbst die fünf schlechtesten Tage und der schlechteste Tag nicht, wie viel verloren werden kann.
- Dann wird der Gewinn und Verlust des Portfolios an extremen Tagen angesehen, etwa am Crash im Oktober 1987, am Japan-Erdbeben 2011 und an der Herabstufung der USA. So werden Minen sichtbar, die im VaR oder im Stresstest einer ruhigen Phase fehlen.
- Graham hielt 1940 ein Rekordhoch der Anleihen zusammen mit zwei katastrophalen Einbrüchen in 20 Jahren und einem laufenden großen Krieg für keinen Grund zu luftiger Zuversicht.
- Erweisen sich die beispiellos niedrigen Anleiherenditen als vorübergehend und steigen sie auf frühere Niveaus, können langfristige Anleihekurse 25 Prozent oder mehr ihres Marktwerts verlieren, gleich dem Verlust von vielleicht zehn Jahreszinsen.
- 1934 nahm Graham das ernst, weil die niedrigen Zinsen ein Phänomen unterdurchschnittlicher Konjunktur sein konnten; ihr Anhalten über viele Jahre und trotz der Expansion 1936–1937 spricht dafür, sie als Folge von Kapitalfülle, staatlicher Fiskalpolitik oder beidem zu akzeptieren.
- Der Erste Weltkrieg brachte einen scharfen Zinsanstieg und einen entsprechend schweren Fall hochwertiger Anleihekurse; die Gefahr eines erheblichen Kursverfalls von den Niveaus Anfang 1940 bleibt real, eine Prognose aus dem Vergleich von 1914 und 1939 ist zu riskant.
- Erweisen sich die niedrigen Zinsen als vorübergehend, können langfristige Anleihekurse 25 Prozent oder mehr verlieren, gleich etwa zehn Jahreszinsen.

## Beispiele

- Tabelle 2.1 nennt als Stresstage den 6. Oktober 1973, Beginn des Jom-Kippur-Kriegs und der Ölkrise 1973, den 19. Oktober 1987, Black Monday, den 2. August 1990, Beginn des Golfkriegs, den 22. Dezember 1994, Peso-Krise und Aufgabe des Zielbandes, den 2. Juli 1997, Asienkrise und Abwertung des thailändischen Baht, und den 17. August 1998, russischer Default und Abwertung des Rubel.
- Weitere Tage derselben Tabelle sind der 23. September 1998, LTCM, der 23. Dezember 2001, Argentinien fällt auf 132 Milliarden Dollar aus, der 19. März 2003, Einmarsch in den Irak, der 29. September 2006, Kollaps von Amaranth, und der 17. März 2008, JPMorgan Chase bietet 2 Dollar für Bear Stearns.
- Die Tabelle nennt außerdem den 15. September 2008, Lehman-Pleite, den 6. Mai 2010, Flash Crash, den 11. März 2011, Japan-Erdbeben, den 18. März 2011, koordinierter G7-Verkauf des Yen, und den 5. August 2011, S&P stuft die Bonität der USA herab.
- Im Risk Reversal wirken sehr tiefe Kurse wie short 5 Basiswerte: 10 lange 95-Puts zusammen mit 5 langen Basisverträgen. Sehr hohe Kurse wirken ebenfalls wie short 5, weil 10 kurze 105-Calls plus 5 lange Basiswerte bleiben. Das Delta läuft in beide Richtungen gegen minus 500.
- Die größte Gefahr der Aktienposition ist ein heftiger Anstieg. Über 85 wird das Delta negativ, danach verliert weiterer Anstieg Geld. Die Aufwärts-Kontraktposition ist minus 76.
- Springt der Basiswert des anderen Buchs auf 150, kollabieren die Puts gegen null und die Calls wirken wie Basiswerte. Netto short 7 Calls plus 13 lange Basiswerte ergeben long 6 und potenziell unbegrenzten Gewinn.
- Abwärts ist die Kontraktposition plus 8: netto long 5 Puts plus 13 lange Basiswerte. Ein heftiger Fall lässt den Händler long 8 Basiswerte, mit potenziell verheerendem Ergebnis.
- Wohnimmobilien-Verbriefungen tun sich nach Klarman schon mit dem bescheideneren Test mittlerer Prosperität schwer.
- Vom Hoch 1929 bis zum Tief 1932 verlor der Dow Jones 87 Prozent; von August 1937 bis März 1938 fielen die Indizes um 50 Prozent, und die Industrieproduktion sank in neun Monaten um 34,5 Prozent, schärfer als 1920 bis 1921.
- General Electric verlor binnen zwölf Monaten mehr als die Hälfte der Marktbewertung, von 1,87 Milliarden auf 784 Millionen Dollar, ohne dass der Gewinnrückgang 1937 auf 1938 dauerhafte Bedeutung gehabt hätte.
- Federated stand nach Campeau bei 600 Millionen Dollar Jahreszinsen gegen 400 Millionen Dollar Gewinn und war nicht zwei Jahre später insolvent.
- AT&T fiel von 494 Dollar 1929 auf 36 Dollar im Depressionstief.
- Gulf States Steel bestand einen strengen historischen Deckungstest, mindestens dreieinhalbmal die Zinslasten von 1929 in jedem Jahr von 1922 bis 1929, und geriet 1930 und 1931 durch Betriebsverluste dennoch in eine die Zahlungsfähigkeit bedrohende Lage.
- Graham und Dodd nutzen die Marktreaktion von 1932 als schweren Test ausländischer Staatsanleihen. Von 42 Ländern hatten über die zwölf Jahre bis 1932 nur Kanada, Holland und die Schweiz ein unbestrittenes Anlagerating. Frankreich und Großbritannien galten 1921 bis 1922 als spekulativ. Auf Anlagebasis notierten 1932 Kanada, Frankreich, Großbritannien, die Niederlande und die Schweiz. Grenzländer waren Belgien, Irland, Italien, Norwegen und Schweden.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 199–214 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-015-p199-p214|S. 199–214]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 343–362 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-019-p343-p362|S. 343–362]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-003-p039-p058|S. 39–58]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 248–267 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-014-p248-p267|S. 248–267]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 267–286 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-015-p267-p286|S. 267–286]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-016-p286-p305|S. 286–305]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 476–495 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-026-p476-p495|S. 476–495]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 39–58 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-003-p039-p058|S. 39–58]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 58–77 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-004-p058-p077|S. 58–77]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 77–96 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-005-p077-p096|S. 77–96]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 191–210 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-011-p191-p210|S. 191–210]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 210–229 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-012-p210-p229|S. 210–229]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 219–238 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-013-p219-p238|S. 219–238]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 335–354 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-020-p335-p354|S. 335–354]]

## Verwandte Themen
