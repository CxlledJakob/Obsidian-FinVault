---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Look-Ahead Bias


## Kurzdefinition

- Look-ahead Bias heißt, Information zu nutzen, die im Zeitpunkt der simulierten Entscheidung nicht öffentlich war.
- In diesem Kapitel heißt Look-ahead Bias, dass das Backtest-Programm die Preise von morgen benutzt, um die Handelssignale von heute zu bestimmen.
- Look-ahead Bias, auch Leakage of Future Information genannt, liegt im historischen Test vor, wenn Information als bekannt gilt, die zum unterstellten Signalzeitpunkt nicht wirklich verfügbar war.
- In der Kritik der Fallstudie heißt Look-ahead Bias auch Leck zukünftiger Information und liegt vor, wenn eine Regelstudie Information unterstellt, die beim Ein- oder Ausstieg der Marktposition noch nicht wirklich verfügbar ist.
- Ein postdiktiver Fehler liegt vor, wenn im Test Information verwendet wird, die erst im Nachhinein verfügbar wäre.

## Kernaussagen

- Fundamentaldaten werden mit Zeitverzug berichtet.
- Die Analyse darf einen Datenpunkt erst verwenden, nachdem er öffentlich verfügbar war.
- Die Annahme, diese Daten seien am Ende der Berichtsperiode veröffentlicht worden, ist ein Anfängerfehler und trifft nie zu.
- Bloomberg indiziert Fundamentaldaten mit dem letzten Datum im Bericht und weist die Werte damit einem Zeitpunkt zu, an dem sie noch nicht bekannt waren.
- Backfilling weist fehlenden Daten einen Wert zu, auch wenn dieser damals unbekannt war.
- Ein nachträglich berichtigter Wert war am Tag der ersten Veröffentlichung nicht bekannt.
- Häufig wird der endgültige Wert auf den Zeitpunkt der ersten Veröffentlichung oder sogar auf den letzten Tag der Berichtsperiode gelegt.
- Nach korrekter zeitlicher Zuordnung lässt sich ein erheblicher Teil der Befunde in der Faktorliteratur nicht mehr reproduzieren.
- Informationsleckage in der Kreuzvalidierung ist eine Falle, und die genannte Lösung sind Purging und Embargoing in den Kapiteln 7 und 9.
- Dieser Zuordnungsfehler und seine Folgen werden bei den Backtesting-Fehlern in Kapitel 11 wieder behandelt.
- Dieselben Daten für die Parameteroptimierung, etwa die beste Hedge Ratio, und für den Backtest zu verwenden, führt Look-ahead Bias ein.
- Kapitel 1 hat vor diesem Fehler und vor dem Weglassen der Transaktionskosten gewarnt; die Prototypen lassen ihn nur der einfacheren Darstellung wegen stehen, und eigene Umsetzungen sollen ihn entfernen.
- Look-ahead Bias, im Text auch Informationsleck aus der Zukunft genannt, kann Backtests profitabler erscheinen lassen, als es im tatsächlichen Handel möglich wäre.
- Ein extremes Beispiel wäre die Annahme, Zugang zum Wall Street Journal einen Tag vor seinem Erscheinen zu haben.
- Beim Backtest des Schulter-Kopf-Schulter entsteht das Leck, wenn die Zigzag-Schwelle in Prozent größer ist als der prozentuale Abstand zwischen dem Hoch der rechten Schulter und der Nackenlinie.
- Ein Leerverkaufssignal wegen Nackenlinienpenetration ist erst zulässig, wenn die rechte Schulter, Punkt E, erkannt wurde; der Preis kann die Nackenlinie kreuzen, bevor der Zigzag diese Schulter identifiziert.
- Liegt die rechte Schulter nur 4 Prozent über der Nackenlinie und die Schwelle bei 10 Prozent, wäre ein Einstieg nur 4 Prozent unter der Schulter günstiger als das Warten auf einen Preis 10 Prozent unter der Schulter.
- Es wäre nicht zulässig anzunehmen, ein Händler habe von der Nackenlinienpenetration gewusst, denn erst ein Rückgang von 10 Prozent ab der rechten Schulter identifiziert diese Schulter.
- Chang und Osler setzten den Einstieg erst an, nachdem der Zigzag die rechte Schulter objektiv erkannt hatte; der Preis war in manchen Fällen ungünstiger, der Backtest aber frei von Look-ahead Bias.
- Allgemeiner heißt Look-ahead Bias, zukünftige Information für eine Prognose zum aktuellen Zeitpunkt zu verwenden.
- Ein häufiges Beispiel ist, Tageshoch oder Tagestief als Einstiegssignal noch am selben Tag zu verwenden; vor dem Schluss sind Hoch und Tief des Tages unbekannt.
- Look-ahead Bias ist im Wesentlichen ein Programmierfehler und kann nur das Backtest-Programm befallen, nicht das Live-Programm, weil dieses keine Zukunftsinformation erhalten kann.
- Im Backtest der linearen Mean-Reversion auf USD.CAD entsteht Look-ahead Bias, weil Halbwertszeit und damit Lookback auf denselben In-Sample-Daten bestimmt werden, auf denen die Strategie bewertet wird.
- Die Backtests der Prototypstrategien benutzen teilweise dieselben Daten zur Parameteroptimierung, etwa für die beste Hedge Ratio, und für die Bewertung. Das ist Look-ahead Bias, hingenommen nur damit Darstellung und Code einfach bleiben, und soll vor dem Einsatz entfernt werden.
- Der Lookback von 20 Handelstagen für GLD gegen USO und die Kalman-Parameter δ gleich 0,0001 und Ve gleich 0,001 sind mit Wissen im Nachhinein gesetzt.
- Die erste Sortierung verwendet das tatsächlich gemeldete Gewinnwachstum der nächsten zwölf Monate, so als könnte man die Zukunft perfekt vorhersagen, und setzt damit eine Obergrenze, keine zum Entscheidungszeitpunkt öffentliche Information.
- Getrennt davon wird das KGV durch die von Analysten prognostizierte Wachstumsrate ersetzt und die Prognose mit dem späteren Ergebnis verglichen.
- Dieser Prognosetest beginnt 1988 und umfasst 17 Jahre, weil Analystenprognosen in der weiter zurückreichenden Historie fehlen.
- In den Prognoseregressionen zum Konjunkturzyklus werden die Renditen verzögert, sodass sie nur die Information abbilden, die zum Zeitpunkt der erforderlichen Prognose verfügbar war.
- Dieselbe Verzögerung gilt für die Sektorrotation: verwendet wird nur, was bei der Prognose schon bekannt war.
- Nach GIPS sollen Benchmarks und Composites ex ante gebildet oder gewählt werden, nicht im Nachhinein. Die Standards stützen sich auf die Integrität der Eingangsdaten.
- Für die Attribution relativer Rendite und relativen Risikos muss eine zur Strategie passende Benchmark verwendet werden. Sie soll im Voraus festgelegt sein und die Kriterien Investierbarkeit, Transparenz und Messbarkeit erfüllen.
- Hat sich die Benchmark geändert, sind die alte Benchmark und das Datum der Änderung offenzulegen. Wird die Risikoattribution zusammen mit der Renditeattribution gezeigt, soll dieselbe Benchmark verwendet werden; bei einer anderen ist die Begründung offenzulegen.
- Liegt der Attribution keine Benchmark zugrunde, ist die Begründung offenzulegen. Anlagen außerhalb von Umfang oder Profil der Benchmark verlangen die Offenlegung, wie ihre Wirkung behandelt wird.
- Oft zeigt sich der Look-ahead Bias erst beim Start des Paper Tradings: ein entscheidendes Datum war vor der Order gar nicht zu beschaffen. Dann geht der Entwurf zurück an den Anfang.
- Paper Trading deckt Look-ahead Bias auf, weil die Strategie mit Daten laufen muss, die im Entscheidungszeitpunkt wirklich vorliegen.
- Theoretisch nutzt die Optimierung über alle Regeln und alle Parameter in einem rückwärts blickenden gleitenden Fenster für den Backtest keinerlei ungesehene künftige Daten.
- In der gezeigten GS-Illustration mit Alphacet Discovery wurde die Optimierung so nicht umgesetzt. Der Anspruch, ohne künftige Daten auszukommen, gilt dort als Grundhaltung der Plattform und nicht als durchgeführter Schritt dieses Beispiels.
- Die Identifikation von Katastrophenbewegungen in Vergangenheitsdaten ist weit einfacher als online, weil jeder Kandidat durch spätere Daten bestätigt werden kann, bevor er klassifiziert und in der Untersuchung von Identifikations- und Charakterisierungsregeln verwendet wird.
- Online müssen Entscheidungen getroffen und Handelsentscheidungen ausgeführt werden, bevor eine solche Bestätigung möglich ist; die Bestätigung folgt erst, nachdem bereits Gewinn oder Verlust entstanden ist.
- Die theoretischen Benchmarks Qtheo und Qbtrue verwenden die bekannte Steigung vor und nach der Änderung, darunter den Wechsel bei t gleich 21 von β gleich 0,5 auf β gleich 1,5, also Information, die ein operativer Detektor nicht hat.
- Das Zielvermögen S* ist das beste konstant rebalancierte Portfolio, gewählt nachdem die gesamte Kursfolge bekannt ist. Es übertrifft auch die beste Buy-and-hold-Strategie eines Anlegers, der eine Zeitung n Tage im Voraus sieht.
- Das universelle Portfolio b_k darf nur x_1, …, x_{k−1} verwenden. Obwohl S* mit diesem Vorauswissen gebildet wird, gilt für beschränkte Folgen (1/n) ln(S*/S_n) → 0.
- Eine feindliche Kursfolge darf künftige Vektoren gegen die aus der Vergangenheit gebildeten Gewichte richten. Die exponentielle Rate von S* bleibt für das nicht antizipierende Portfolio trotzdem erreichbar.
- S* hängt nicht von der Reihenfolge der Kursvektoren ab. Das realisierte universelle Vermögen S_n ebenfalls nicht, obwohl die Gewichte b_k selbst von der Reihenfolge abhängen.
- Die abgebildeten Vermögenspfade unterstellen, dass der Investor setzen kann, nachdem alle anderen gesetzt haben; in der Praxis kann er nur versuchen, einer der letzten Wetter zu sein.
- Zu frühes Setzen erhöht die Ungenauigkeit, zu spätes Eintreffen am Schalter verpasst die Wette.
- Kurz vor dem Start fallen viele Wetten an, darunter Smart-Money-Wetten ganz nah am Start, deren Wirkung auf die übrigen Wetter klein gehalten werden soll.
- In Santa Anita endet das Wetten exakt zur Postzeit, wenn die elektrischen Totalisatoren abgeschaltet werden; in Exhibition Park endet es, wenn die Pferde in die Startbox gehen, und das können zwei oder drei Minuten nach der Postzeit sein.
- Sobald alle Wetten liegen, hängt die Auszahlung nur noch vom Rennausgang ab; ein Test, der die Endpools als bekannt voraussetzt, verwendet Beträge, die zum Entscheidungszeitpunkt noch nicht feststehen.
- Das Modell rechnet mit den Wettständen am Ende der Wettperiode; selbst mit den Näherungen braucht das Berechnen und Platzieren etwa 1 bis 1,5 Minuten, sodass nur der Stand von etwa 1,5 Minuten vor Schluss verfügbar ist.
- Ein bei T optimaler Einsatz kann bei t weniger profitabel sein.
- Ritter findet Hinweise, dass die Quote des späteren Favoriten von T bis t oft fällt, sodass eine bei T optimale Wette bei t eine schlechte Wette sein kann.
- Ein Vorteil von 15 Prozent schrumpft auf minus 1 Prozent, wenn die Show-Wette von T mit einem Zufallsschock bis t bewertet wird, an 95 Rennen in Hawthorne mit Schwelle 0,65.
- Ritters Versuch nutzt einen Zufallsschock statt einer Schätzung der üblichen Bewegung von T nach t, nur 2-Dollar-Wetten und eine kleine Stichprobe.
- Im Sommer 1980 wurden die Daten bei t minus 2 Minuten aufgenommen und bis zum Wettende nachgeführt; viele Systemwetten von t minus 2 Minuten waren bei t keine Systemwetten mehr, hatten aber alle noch eine Regressionserwartung über eins.
- In Santa Anita endet das Wetten exakt zur Postzeit mit dem Abschalten der Totalisatoren; in Exhibition Park endet es beim Einlaufen in die Startbox, zwei oder drei Minuten nach der Postzeit.
- Dieser Fehler ist beim Testen von Systemen sehr häufig und leicht zu machen.
- In mancher Software kann man, wenn man nicht aufpasst, die Daten von heute im Test verwenden. Das ist immer ein postdiktiver Fehler.
- Den heutigen Schluss zu benutzen, um vorherzusagen, was die Preise heute tun, ist ein postdiktiver Fehler.
- Weil die höchsten Preise in den Daten fast immer von niedrigeren Preisen gefolgt werden, lassen sich hohe Preise in eine Regel schmuggeln, die dann großartig funktioniert, aber nur im Nachhinein.
- Sind die Testergebnisse zu gut, um wahr zu sein, sind sie es wahrscheinlich, und sie kommen dann durch postdiktive Fehler.
- Wer den heutigen Schluss in die Analyse einbezieht, schneidet im Test wahrscheinlich sehr gut ab, besonders wenn der Ausstieg vor dem Schluss liegt.
- Repainting heißt, dass der Indikator den Chart nachträglich neu zeichnet, die Linien also nach dem Ereignis neu zieht.
- Eine Kreuzung exponentieller gleitender Durchschnitte sieht funktionierend aus, wenn Ein- und Ausstiege auf dem Chart eingezeichnet werden, und scheitert in der Durchrechnung, weil der Indikator repaintet und die niedrigeren Timeframes außer Acht lässt.
- Repainting liegt vor, wenn der Indikator einen bestimmten Einstieg zeigte und später einen anderen anzeigt. Er hat in die Zukunft gesehen.
- Peeking into the future erzeugt unrealistisch gute Strategieresultate.

## Funktionsweise

- Der Abschlusscheck speichert die Positionen eines Laufs auf allen historischen Daten als Datei A. Dann werden die jüngsten N Tage abgeschnitten, N von 10 bis 100. Endet das Original bei T, endet der Schnitt bei T−N. Ein zweiter Lauf speichert die Positionen als B. Die jüngsten N Zeilen von A werden abgeschnitten, sodass A und B gleich viele Zeilen haben und beide bei T−N enden. Sind A und B nicht identisch, steckt Look-ahead Bias im Programm: die Unterschiede zeigen, dass der abgeschnittene Teil nach T−N die Positionen in A mitbestimmt hat.
- Im GLD-GDX-Programm wird dieser Check mit einem Schnitt von 60 Tagen ausgeführt. Die Meldung, das Programm habe Look-forward-Bias, erscheint nicht. Der Algorithmus besteht den Test.
- Im Rückblick zeigt der Indikator nur die Signale zum Kerzenschluss, nicht die Signale während der Kerze.
- Er stiehlt in jeder Kerze Information aus der Zukunft, und die daraus gerechnete Profitabilität ist falsch.
- Solange die letzte Kerze einbezogen wird, zeigen Indikatoren nicht den Endwert; manche berechnen mit ihr etwas für frühere Kerzen und zeigen dann auch für diese falsche Information.
- Während der offenen Kerze wird die Linie auf einen anderen Wert umgezeichnet; das heißt Repainting.
- Zeichnet der Indikator die Information nicht neu, repaintet er nicht, und vor der Nutzung muss man wissen, welche der beiden Arten vorliegt.
- Pine-Script-Bedingungen werden am Bar-Close berechnet, sodass Einstiege und Ausstiege, die im echten Handel auslösen würden, im Skript fehlen können.
- Es fehlt die Intrabar-Rechnung, ob der Preis vom Open zuerst zum High oder zuerst zum Low gelaufen ist. Beides führt zum Repainting.
- Forward-Testing mit calc_on_every_tick umgeht die Beschränkung auf die Berechnung am Bar-Close.
- Zu den Fallstricken gehört auch der Test mit anderen Kerzentypen.

## Voraussetzungen


## Anwendung im Trading

- Die Fallstudie vermied Look-ahead Bias, indem sie Ein- und Ausstiege zum Eröffnungskurs des Tages nach einem Signal zur Positionsumkehr annahm.
- Außerdem unterlag keine der verwendeten Datenreihen einem Meldeverzug oder Revisionen.
- Paper Trading deckt häufig Look-ahead-Fehler im Programm auf.

## Regeln und Kriterien

- Für jeden Datenpunkt ist der Zeitstempel sicher zu bestimmen, und Veröffentlichungsdaten, Verteilungsverzögerungen sowie Backfill-Korrekturen sind zu berücksichtigen.
- Sind Backtest- und Live-Programm dasselbe und unterscheiden sich nur die zugeführten Daten, historische Daten gegen Live-Marktdaten, kann im Programm kein Look-ahead Bias entstehen.
- Welche Plattformen denselben Quellcode für Backtest und Live-Ausführung erlauben, wird später im Kapitel gezeigt.
- Eine Plattform, die dasselbe Programm für Backtest und Live-Ausführung nutzt, kann Look-ahead Bias beseitigen.
- Spezialplattformen speisen historische Marktdaten Tick für Tick oder Bar für Bar in die Trade-Engine, genau wie Live-Marktdaten. Zukunftsinformation kann dadurch nicht als Eingabe verwendet werden.
- Das ist ein Hauptvorteil einer Spezial-Handelsplattform.
- Die früheste zulässige Ausführung ist dann der Eröffnungskurs des folgenden Tages, bei Information mit täglicher Frequenz.
- Alle in Teil 2 getesteten Regeln verwenden Daten, die zum Schluss des Handelstags bekannt sind, und die Tests nehmen die Ausführung zum Eröffnungskurs des nächsten Tages an.
- Die Tagesrendite der Regel für den Tag day0 ist der Ausgabewert +1 oder −1 zum Schluss von day0, multipliziert mit der Marktänderung vom Eröffnungskurs des nächsten Tages, open day+1, zum Eröffnungskurs des Tages danach, open day+2.
- Diese Preisänderung ist der Logarithmus des Verhältnisses aus dem Eröffnungskurs von day+2 und dem Eröffnungskurs von day+1, also Log(O+2 / O+1) mal Pos0; Pos0 ist die Position zum Schluss von day0, O+1 der S&P-500-Eröffnungskurs an day+1 und O+2 der an day+2.
- In der detrendeten Fassung wird zusätzlich die durchschnittliche Log-Rendite über den Backtest, ALR, abgezogen: Log(O+2 / O+1) × Pos0 − ALR.
- Wird eine Eingabereihe mit Verzögerung veröffentlicht oder unterliegt sie Revisionen, sind die Signale so zu verschieben, dass nur die zum Zeitpunkt wirklich verfügbare Information eingeht.
- Keine der in diesem Buch getesteten Regeln verwendet Information, die mit Zeitverzug berichtet wird oder die Revisionen unterliegt.
- Wird der Schlusskurs gebraucht, um die Signale einer Regel zu berechnen, ist es nicht zulässig, einen Ein- oder Ausstieg zu ebendiesem Schluss anzunehmen; der erste zulässige Preis ist der nächste Preis.
- Bei Daten täglicher Frequenz, wie in der Fallstudie, fällt der erste zulässige Ausführungspreis erst auf die Eröffnung des Marktes am Tag nach dem Signal.
- Look-ahead Bias entsteht auch, wenn eine Regel Datenreihen mit Meldeverzug nutzt, etwa Cash-Statistiken von Fonds, oder Reihen, die Revisionen unterliegen, etwa staatliche Wirtschaftsstatistiken.
- In diesen Fällen müssen verzögerte Werte verwendet werden, die Meldefristen oder Revisionen berücksichtigen.
- Sind Backtest und Live dasselbe Programm und unterscheidet sich nur die Datenquelle, historische gegen Live-Daten, kann im Programm kein Look-ahead Bias entstehen.
- Eine Plattform, die dasselbe Programm für Backtest und Live nutzt, beseitigt Look-ahead Bias, weil sie historische Marktdaten Tick für Tick oder Bar für Bar einspeist, genau wie Live-Daten, sodass zukünftige Information nicht eingehen kann.
- Dieselbe Programmquelle beseitigt auch Abweichungen beim Übertragen eines Backtests in eine Live-Strategie, die Programme in einer allgemeinen Sprache wie C++ oder MATLAB oft befallen.
- Alle Optimierungen müssen in einem rückwärts gerichteten gleitenden Fenster liegen und dürfen keine künftigen ungesehenen Daten einbeziehen.
- Die Wirkung dieser Optimierung muss fortlaufend an eben diesen künftigen, beim Optimieren ungesehenen Daten gezeigt werden.
- Vermieden wird der Bias, indem jedes Signal aus gelaggten Daten kommt. Gleitende Durchschnitte, Hochs, Tiefs und auch das Volumen werden nur bis zum Schluss der vorigen Handelsperiode berechnet. Das Laggen entfällt, wenn die Strategie nur zum Ende der Periode einsteigt.
- In Excel ist der Bias leichter zu vermeiden als in MATLAB, weil jede Formel nur Zeilen über der aktuellen Zeile benutzen soll. Ein Doppelklick auf die Formelzelle hebt die verwendeten Zellen hervor, sodass die Nutzung des laufenden Tages sichtbar wird.
- In MATLAB ist auf die für Signale genutzten Reihen eine Lag-Funktion anzuwenden. Auch bei sorgfältigem Programm kann subtiler Look-ahead Bias zurückbleiben, besonders in MATLAB.
- Defaktorisierte Renditen müssen mit dem jüngsten vergangenen Satz von Ladungsschätzungen berechnet werden, nicht mit dem gleichzeitigen Satz, damit die Reihe immer out of sample defaktorisiert ist.
- Das verschlechtert die Simulationsergebnisse und ist für die Umsetzung entscheidend; in einem verwickelten Schätzverfahren wird diese sonst anerkannte Regel leicht vergessen.

## Risiken und Grenzen

- Look-ahead Bias ist die zweite der sieben Sünden des quantitativen Investierens bei Luo et al. 2014, und die meisten in Zeitschriften veröffentlichten Arbeiten begehen solche Grundfehler routinemäßig.
- Look-ahead Bias ist im Wesentlichen ein Programmierfehler. Er kann nur ein Backtest-Programm befallen, kein Live-Handelsprogramm, weil ein Live-Programm keine Zukunftsinformation beschaffen kann.
- Look-ahead Bias meint hier, künftige, zum damaligen Zeitpunkt unwissbare Information fälschlich als Teil der historischen Dateneingabe in die Backtest-Engine aufzunehmen.
- Der leichte Wechsel zwischen Backtest und Live-Ausführung beseitigt auch Abweichungen beim Übertragen einer Backtest-Strategie in eine Live-Strategie, wie sie Programme in allgemeinen Sprachen von C++ bis MATLAB oft plagen.
- Wegen dieses Look-ahead Bias, fehlender Transaktionskosten und unbegrenzten Kapitals empfiehlt der Autor das Beispiel nicht als praktische Handelsstrategie.
- Der Fehler kann subtil sein und, unerkannt, die gemessene Performance von Regeltests ernsthaft überzeichnen.
- Nutzt eine Regel den Schlusskurs oder eine andere Eingabe, die erst zum Handelsschluss bekannt wird, ist die Annahme unzulässig, Ein- oder Ausstieg seien zum Schlusskurs möglich gewesen.
- Look-ahead Bias ist in Excel unwahrscheinlich, solange keine Makros verwendet werden, weil sich die Tage mit den Datenspalten und den Signalen auf dem Blatt ausrichten lassen. Makros heben auf, dass alles Sichtbare auch das Programm ist.

## Beispiele

- Bei Bloomberg liegt das letzte im Bericht enthaltene Datum oft etwa 1,5 Monate vor dem Veröffentlichungstag.
- Für eine vierteljährliche BIP-Meldung liegen typischerweise drei Werte vor: der ursprünglich veröffentlichte Wert und zwei monatliche Revisionen.
- Ein häufiges Beispiel ist, das Tageshoch oder Tagestief zu benutzen, um das Einstiegssignal noch am selben Tag im Backtest zu setzen. Vor Handelsschluss sind Hoch und Tief des Tages nicht bekannt.
- In der linearen Mean-Reversion-Strategie auf USD.CAD entsteht Look-ahead Bias, weil die Halbwertszeit und damit der Lookback an denselben Daten bestimmt werden, auf denen die Strategie ausgewertet wird.
- Der Lookback von 20 Handelstagen für die Hedge Ratio von GLD und USO ist mit dem Wissen im Nachhinein nahe am Optimum gesetzt.
- δ gleich 0,0001 und Ve gleich 0,001 des Kalman-Filters sind mit demselben Wissen im Nachhinein gewählt, obwohl das optimale δ aus Trainingsdaten kommen soll.
- Cash-Statistiken von Publikumsfonds, die mit zwei Wochen Verzögerung veröffentlicht werden, verlangen, dass die Signale um diese zwei Wochen verzögert werden.
- Die Einstiegsregel, zu kaufen, wenn die Aktie innerhalb von 1 Prozent des Tagestiefs liegt, nutzt das Tagestief, das erst zum Schluss dieses Tages bekannt ist.
- Regressionskoeffizienten aus der gesamten Historie zweier Preisreihen, die danach die täglichen Signale steuern, führen Look-ahead Bias ein.
- Im MA3 auf dem Vierstundenchart ist nach 30 Minuten der laufende Schluss 8 und der MA3 gleich 6; eine Kaufregel bei MA3 von mindestens 6 gibt dann ein Signal.
- Schließt dieselbe Kerze bei 2, fällt der MA3 auf 4, und das Kaufsignal verschwindet vom Chart.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 39–58 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-003-p039-p058|S. 39–58]]
- Advances in Financial Machine Learning.pdf, S. 115–134 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-007-p115-p134|S. 115–134]]
- Advances in Financial Machine Learning.pdf, S. 134–153 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-008-p134-p153|S. 134–153]]
- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 57–76 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-004-p057-p076|S. 57–76]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 153–172 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-009-p153-p172|S. 153–172]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 438–457 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-024-p438-p457|S. 438–457]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 324–343 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-018-p324-p343|S. 324–343]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 590–609 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-032-p590-p609|S. 590–609]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 286–305 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-016-p286-p305|S. 286–305]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 53–72 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-005-p053-p072|S. 53–72]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 77–96 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-005-p077-p096|S. 77–96]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-013-p229-p248|S. 229–248]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-012-p210-p229|S. 210–229]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 685–704 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-037-p685-p704|S. 685–704]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-002-p020-p039|S. 20–39]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 96–115 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-006-p096-p115|S. 96–115]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]

## Verwandte Themen
