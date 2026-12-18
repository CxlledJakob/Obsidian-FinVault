---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Validierung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Paper Trading


## Kurzdefinition

- Paper Trading ist die Lebenszyklus-Stufe, in der die Strategie auf einem Live-Feed in Echtzeit läuft.
- Paper Trading heißt, Kauf- und Verkaufsentscheidungen aufzuzeichnen und wie echte Trades zu verfolgen, aber ohne riskiertes Geld.
- Demo-Trading ist der Handel mit echten Marktdaten und mit fiktivem Geld.

## Kernaussagen

- Die Performance erfasst Latenzen beim Einlesen der Daten, bei der Berechnung und bei der Ausführung sowie weitere Zeitabstände zwischen Beobachtung und Positionierung.
- Paper Trading dauert so lange, bis genug Evidenz vorliegt, dass die Strategie wie erwartet arbeitet.
- Die Stufe folgt auf das Embargo.
- Erst die anschließende Graduation lässt die Strategie eine echte Position führen, allein oder als Teil eines Ensembles.
- Paper Trading ist der ultimative Out-of-Sample-Test. Das Modell auf tatsächlich ungesehenen Daten laufen zu lassen, ist der verlässlichste Test außer dem echten Handel.
- Es erlaubt einen ehrlichen Out-of-Sample-Test, deckt oft Look-ahead-Fehler im Programm auf und macht auf operative Fragen aufmerksam. Die Ausführung steht in Kapitel 5.
- Nach dem Bau des automatischen Handelssystems ist es auf einem Paper-Trading-Konto zu testen, sofern der Broker eines bereitstellt.
- Der Hauptnutzen ist, Softwarefehler des ATS zu finden, ohne viel echtes Geld zu verlieren. Praktisch ist das der einzige Weg dazu.
- Oft tritt beim Paper Trading ein grober Look-ahead Bias zutage: ein entscheidendes Datum ließ sich vor der Order nicht beschaffen. Dann beginnt der Entwurf von vorn.
- Paper Trades und P&L werden mit den theoretischen Trades und dem P&L des Backtests auf den jüngsten Daten verglichen. Liegt die Differenz nicht an Transaktionskosten einschließlich erwarteter Ausführungsverzögerung, hat die Software wahrscheinlich Fehler.
- Paper Trading liefert Intuition über die P&L-Volatilität, das typisch gebundene Kapital, die Trades pro Tag und operative Schwierigkeiten einschließlich Datenproblemen. Ein Backtest zeigt die operativen Schwierigkeiten nicht.
- Paper Trading über einen Monat oder länger kann Data-Snooping-Bias aufdecken, weil es ein echter Out-of-Sample-Test ist.
- Die Beachtung des Paper-Systems lässt mit der Zeit nach. Vernachlässigung und Bedienfehler drücken die Performance, sodass Data-Snooping-Bias gewöhnlich erst mit wenig echtem Kapital erkannt wird.
- Paper Trading schätzt die Transaktionskosten realistischer.
- Vor dem Üben kommt das Spiel. Spiel zeigt, welche Tätigkeiten Spaß machen und welche nicht, und entdeckt ihren inneren Reiz. Die meisten Trader ohne Nische haben nie mit Märkten gespielt: verschiedene Stile, Instrumente und Zeitrahmen, Halten über Wochen oder nur wenige Minuten, schnelle Mustererkennung gegen rigorose Analyse.
- Elite-Performer hören nie auf zu spielen. Künstler skizzieren, Athleten spielen Scrimmages, Schauspieler improvisieren. Spiel ist ein Mittel der Selbstentdeckung, und manchmal zeigen sich Leidenschaften und Talente, die man nicht kannte.
- Wer andere Trader nachahmt oder den Weg des geringsten Widerstands geht und aus oberflächlichen Chart- oder Indikatormustern handelt, entwickelt in dieser Lernumgebung nie Elite-Fertigkeiten. Die Intentionalität verkümmert.
- Spiel mit dem Handel vermeidet Stillstand und entdeckt Nischen, die Intentionalität und Leistung tragen.
- Der Ort, eine konkrete Änderung zu beginnen, ist simuliertes Handeln, bei dem kein Kapital riskiert wird.
- Simulationssoftware erlaubt Orders und die Verfolgung von Gewinnen und Verlusten auf echten Marktdaten in Echtzeit ohne Kapitaleinsatz. So lassen sich viele Tageserfahrungen in einem Tag sammeln und die schwierigsten Marktlagen gezielt üben.
- Die einfache Chartprüfung rückt den Chart Balken für Balken vor und spricht Wahrnehmungen und Entscheidungen laut aus. Das verlangsamt die Entscheidung und ersetzt die Echtzeit-Erfahrung nicht.
- Radikale Änderungen brauchen eine ausgedehnte Phase aus Chartprüfung und Simulation, bevor Kapital riskiert wird. Wer diese sichere Übung überspringt, erzeugt Ablenkungen, die das Lernen stören.
- Markttage werden im Video oder über eine Simulationsplattform mit Replay wiederholt, auch außerhalb der Handelszeit. Ein gutes Ziel ist, jeden Tag zwei Tageswerte an Lernerfahrung zu erzeugen.
- Das Wiederabspielen des Handelstags lässt Muster unter verschiedenen Bedingungen wieder entstehen. Verpasste Bewegungen zu prüfen schärft für künftige Gelegenheiten.
- Viele sind zu erpicht auf echten Handel und tun sich schwer, im Beobachten, in der Simulation und mit reduziertem Risiko zu bleiben. Das kappt die Wiederholungen, die neue Muster festigen. Das Ziel ist, die richtigen Verhaltensweisen einzuprägen, nicht verlorenes Geld auf einmal zurückzuholen.
- Manche Kommentatoren spielen Paper Trading und simulationsbasiertes Handeln mit Live-Daten herunter, weil der psychologische Druck echten Geldverlusts und die Selbstüberschätzung bei Gewinnen fehlen; genau deshalb ist simuliertes Handeln für Trader früh in der Entwicklung passend.
- Die Simulation erlaubt dem Anfänger, sich auf die Mechanik des Handels und das Erkennen von Mustern zu konzentrieren, ohne das Startkapital zu gefährden.
- Wer im simulierten Handel nicht erfolgreich sein kann, wird es nicht sein, wenn diese psychologischen Drücke dazukommen.
- Mit Simulationsplattformen, wie in Enhancing Trader Performance besprochen, lassen sich Strategien realistisch testen und ein Gefühl für Märkte gewinnen, ohne Geld zu riskieren.
- Im Sommer 1980 an Exhibition Park wurde nicht wirklich gesetzt; die Einsätze wurden zwei Minuten vor Schluss berechnet, und die Rendite wurde auf den Enddaten bewertet.
- Bei angenommenen 2.500 Dollar Startvermögen ergeben 22 solcher Wetten ein Endvermögen von 3.716 Dollar und 1.216 Dollar Gewinn.
- Die zwei Minuten Vorlauf lassen 1,5 Minuten zum Platzieren und damit mehr Zeit als die reine Rechen- und Platzierdauer.
- Viele Wetten, die zwei Minuten vor Schluss Systemwetten waren, waren es am Ende nicht mehr.
- Anfänger dürfen damit starten, die meisten wenden sich ihm aber zu, nachdem der Markt sie geschlagen hat.
- Die Action Sequence lässt sich nur sehr grob als Paper Trading denken. Sie enthält ausführliches Feedback und spielt die ursprüngliche Folge erneut, unter Einbau der gelernten Lektion. Gerade der Replay trainiert die passende Reaktion auf künftige Marktumstände.
- Dieselbe Logik soll später beim Backtest oder beim Paper Trading einer Aktie, eines Rohstoffs, eines Futures oder eines anderen Instruments verwendet werden. Sie hilft außerdem bei der Nachbesprechung und der periodischen Überprüfung der Zehn Aufgaben.
- Das Feedback hat zwei Teile. Der stärkste ist das, was der Markt wirklich getan hat. Der zweite ist der Kommentar von jemandem, der die Wyckoff-Methode, das Life-Cycle-Modell und die Zehn Aufgaben lesen kann.
- Liegt man nicht im Takt mit dem Markt, wird die vorige Aktion erneut gespielt, bevor das nächste Blatt kommt.
- Die Action Sequence ist ein Paper-Trading-Spiel, bei dem die Zukunft des Charts abgedeckt wird und gehandelt wird, ohne zu wissen, was voraus liegt; danach wird ein Zukunftsabschnitt nach dem anderen aufgedeckt, mit Handlung, Rückmeldung und Anpassung.
- Mit Erfahrung wird Paper Trading zum Gefühlholen wertvoller, zusammen mit Analyse, Szenarienbau und Rollenspiel, statt sofort Positionen zu eröffnen.
- Canada verbringt dafür mehr Zeit in den ersten beiden Quadranten des 3-in-1-Trader-Modells.
- Für die Entwicklung als Trader hält Steenbarger nichts für wichtiger, als mehrere Märkte und Handelsstile zu studieren, sie auf dem Papier zu testen und dabei Talenten, Fähigkeiten und Interessen zu folgen.
- Steenbarger befürwortet Simulationstrading als Lernwerkzeug, mit echten Preisen und ohne riskiertes Kapital, damit sich entwickelnde Trader Strategien testen und aus Fehlern lernen.
- Paper Trading simuliert den emotionalen Druck des Handels mit echtem Kapital nicht. Genau deshalb ist es ein nützlicher Schritt im Lernen.
- Kann man einer Strategie im Simulationsmodus nicht folgen und damit kein Geld verdienen, folgen Gewinne unter den Anforderungen des echten Handels nicht.
- Hat man die Anfängerfehler im Paper Trading gemacht und kann die Profitabilität halten, ist der Übergang zu kleinen Positionen im echten Handel der natürliche Schritt.
- Der Sprung von der Simulation zu bedeutsamem Risiko ist für sich entwickelnde Trader oft eine Brücke zu weit.
- Bewusst zu kleine Positionen sind in dieser Phase sinnvoll, um sich beim echten Kapital allmählich die Füße nass zu machen.
- Nachdem Steenbarger seine Strategien simuliert ausgearbeitet hatte, handelte er eine ganze Weile sehr kleine Positionen in SPY, nur um sich an Gewinnen und Verlieren zu gewöhnen.
- Die Positionen wuchsen, als er in den Tritt kam, und schließlich wechselte er zu den ES-Futures und größerem Hebel.
- In der Entwicklungsphase suchte er nicht die maximale Rendite, sondern minimale Schocks und Zeit, um Konsistenz und Vertrauen zu entwickeln.
- Wer feste Arbeitszeiten halten muss, kann nach der Arbeit den Handelstag auf der Plattform nachspielen und mit echten Preisen üben.
- Dieses Nachspielen gibt ein Gefühl für die Märkte, ohne die Arbeit des Tages zu gefährden.
- Market Replay zum simulierten Handel übt neue Muster und lernt aus Fehlern, ohne das Kapital oder den Arbeitsplatz zu riskieren.
- Der Zeitrahmen lässt sich verlängern, sodass Entscheidungen am Marktschluss fallen, oder kürzerfristiges Trading wird per Replay geprobt, damit das Lernen in den bestehenden Job passt.
- Im Trading Panel von TradingView lässt sich Paper Trading wählen und damit Trades simulieren; dasselbe Panel verbindet TradingView mit Brokern, sodass direkt auf TradingView gehandelt werden kann.
- Paper Trading simuliert den Echtzeithandel, bevor die getestete Strategie in den Live-Markt geht.
- Der Live-Handel bringt Emotionen, die beim Testen fehlten: Thrill, Euphorie, Panik und Sucht. Sie sind zu steuern, während der Handelsplan eingehalten wird.

## Funktionsweise

- Das endgültige Modell wird zunächst im Demomodus und erst danach live eingesetzt.
- Dieser Einsatz folgt auf die Arbeitshypothese, die vollständig objektive Kodierung, den In-Sample-Test, die Parameteroptimierung und die Out-of-Sample-Validierung.
- Diese Phase testet die Strategien und schafft Vertrauen in die eigenen Fähigkeiten, ohne tatsächliches Kapital zu riskieren.
- Wer Paper Trading zuerst beherrscht, kann die Verluste klein halten und die Erfolgschancen vergrößern, wenn der Handel mit echtem Geld beginnt.
- Nach dem Anlegen des 3Commas-Kontos steht oben die Paper-Trading-Balance; ein Klick schaltet in eine Umgebung, in der ohne echtes Geld gehandelt und geübt wird, bis die Trades profitabel sind.
- Die Übungen, welche Order 3Commas beim Kauf oder Verkauf an die Börse schickt, sollen immer im Paper Trading laufen.
- Das Journal erlaubt Paper-Trading über ein bis zwei Monate ohne Geld: der Trade wird nur eingetragen und auf dem Chart verfolgt, als wäre er echt.
- Paper Trading, der Trockenlauf, folgt auf das Forward-Testing; 3Commas erlaubt dafür Handel mit Papiergeld, bis das Kapital durch die eigene Fähigkeit steigt.
- Neue Strategien werden auf Papier gehandelt, bis sie mindestens einen Monat profitabel sind; andere Trader nennen einen bis drei Monate.
- Forward-Testing berechnet nicht das R, sondern schärft die Strategie am echten Ablauf nach; das Paper-Trading ist die Stelle, an der das Ergebnis so nah wie möglich an das echte R kommt.
- Dieselbe Probe lässt das Journal über ein bis zwei Monate ohne Geld zu, indem der Trade nur eingetragen und auf dem Chart verfolgt wird.
- Der vorgeschriebene Ablauf ist mindestens 100 Backtest-Trades je Markt, 100 Forward-Trades und danach mindestens ein Monat Paper-Trading, bevor echtes Geld eingesetzt wird.
- Eine Strategie kann als noch im Paper-Trading markiert werden, neben den Ständen Backtesting, Forward-Testing und Ausführung.

## Voraussetzungen

- Die Beförderung aus dem Embargo setzt voraus, dass die Performance auf Daten nach dem Backtest-Ende mit den Backtest-Ergebnissen konsistent ist.
- Ohne Paper-Trading-Konto des Brokers lässt sich eine API kaum testen, ohne echte Verluste zu riskieren.
- Ohne API ist hochfrequenter quantitativer Handel unmöglich. Die API soll Live-Daten empfangen, Orders erzeugen und sie automatisch zur Ausführung ins Konto schicken.
- In den meisten Berufen sind Lernende von den Zwängen der Praxis abgeschirmt, bis ein anerkanntes Kompetenzniveau erreicht ist, etwa durch Darlehen im Medizinstudium, ein Gehalt in der Facharztausbildung oder einen Grundlohn in der Lehre; diese Abschirmung ist nötig, damit Expertise und Kreativität wachsen können.
- Der lernende Händler hat diese Abschirmung typischerweise nicht: Sehr wenige Proprietary-Firmen zahlen neuen Händlern Gehälter, und wer auf dem eigenen Konto lernt, steht von Anfang an unter realen Zwängen.

## Anwendung im Trading

- Ein Walk-Forward-Test kann in Form von Paper Trading durchgeführt werden.
- Besser wird das Modell mit echtem Geld bei minimalem Hebel gehandelt, damit auch die Aspekte geprüft werden, die selbst dem Paper Trading entgehen.
- Die meisten Trader wären zufrieden, wenn der Live-Handel eine Sharpe Ratio besser als die Hälfte des Backtest-Wertes erzeugt.
- Fürchtet man, das System werde nicht funktionieren, geht man zurück aufs Demo und baut dort das Vertrauen auf, das nötig ist, um damit zu handeln.
- Wer der eigenen Handelsmethode nicht vertraut, kehrt in die Simulationsstufe zurück und baut das Vertrauen dort auf.
- Ein sicheres Zeichen mangelnden Vertrauens ist, den Rat anderer zu suchen; fehlt das Vertrauen in die Methode, ist die Simulation der Ort, es aufzubauen.
- Mehrere Händler nahmen den Handel neben einer Vollzeitstelle auf, indem sie die meiste Entwicklungszeit auf die Recherche von Marktmustern verwendeten und diese auf einer Plattform für simulierten Handel testeten.
- Verschiedene Stile und Märkte auszuprobieren und aus Fehlern ohne finanziellen Druck zu lernen gab ihnen Zeit, ihre Stärken zu finden und daraus brauchbare Trade-Ideen zu erzeugen.
- Einer fand so Signale aus Breite und Volatilität für Momentum-Trades mit Kante, die nur wenige Male im Monat feuerten und dann recht verlässlich waren, und sucht weitere Signale, um sehr selektiv zu handeln und zugleich das Einkommen der Stelle zu halten.

## Regeln und Kriterien

- Wird eine veröffentlichte Strategie nur nachgerechnet und werden ihre Parameter auf der Spanne zwischen Veröffentlichung und eigenem Test nicht optimiert, ist diese Spanne ein echtes Out-of-Sample und so gut wie Paper Trading.
- Die Vorbereitung der Orders vor der Eröffnung ist eng bemessen. Im Beispiel dauerten Laden und Parsen aller historischen Daten etwa 20 Minuten und die Übermittlung aller Orders etwa 15 Minuten. Hängt die Strategie von Daten oder Nachrichten vor der Eröffnung ab, die höchstens 35 Minuten alt sein dürfen, braucht es eine andere Ausführungsumgebung oder eine geänderte Strategie. Diese Zeitgrenzen werden erst im Paper Trading sichtbar.
- Die Aufgabe ist, einen Markt, einen Handelsstil oder einen Zeitrahmen zu wählen, der vom üblichen abweicht, und parallel zum üblichen Handel Paper Trading zu betreiben.
- Das Paper Trading dokumentiert echte Trade-Ideen und die Echtzeit-Verfolgung des Gewinns und Verlusts.
- Die simulierten Trades werden wie echte geführt, mit Gewinnzielen, Stop-Losses und Entscheidungen, aufzustocken oder zu reduzieren.
- Die Regel lautet, konsistent Geld im Übungshandel zu verdienen, bevor bescheidenes Risiko mit 100 Aktien oder einem Futures-Los übernommen wird.
- Ein Anfänger, dessen Ziel Lernen, Muster und Übungen zu Ausführung und Risikomanagement sind, braucht einen Lernplan und eine Plattform, von der aus Märkte beobachtet und im Simulationsmodus gehandelt werden.
- Die historische Equity-Kurve aus Simulationshandel und Kleinhandel ist der Vergleichsmaßstab, bevor der Handel zum Einkommensgeschäft wird.
- Der einzige gute Grund für Paper Trading ist, die eigene Disziplin und das System zu testen.
- Wer am Tagesende die Daten lädt, die Hausaufgaben macht, die Orders für den nächsten Tag aufschreibt, die Eröffnung beobachtet, die Einstiege festhält, den Markt jeden Tag verfolgt und Ziele und Stops anpasst, und das mehrere Monate hintereinander ohne einen Tag auszulassen, hat die Disziplin für echtes Geld.
- Ein impulsiver Mensch, der zur Unterhaltung handelt, kann so nicht auf dem Papier handeln, weil es echte Arbeit verlangt.
- Man kann ein Konto bei einer der Websites für Paper Trading öffnen, die Orders eingeben, prüfen, ob sie ausgelöst wurden, die Fills notieren und alle Paper-Trades ins Spreadsheet und ins Trading-Tagebuch eintragen. Wer das mehrere Monate täglich durchhält, hat die Disziplin für erfolgreiches echtes Trading.
- Papierhandel ist der preiswerte Weg, Erfahrung zu sammeln und zu prüfen, ob das Gelernte sitzt, bevor mit wirklichen Dollar gehandelt wird. Erst wird studiert, dann folgt die Lehre, dann die Praxis.
- Manche lehnen ihn ab, weil er dem Poker ohne Einsatz gleiche. Der größere Ertrag kommt, wenn die erste Reihe wirklicher Geschäfte stimmt und danach keine großen Chancen und keine vernichtenden Verluste mehr vorkommen.
- Ist eine Aktie Kauf oder Leerverkauf, wird sie ins Buch geschrieben, als ginge die Order an den Broker. Der Ausführungskurs wird beim Broker erfragt oder am Abend oder nächsten Morgen in der Zeitung festgestellt. Im Zweifel wird der schlechtere Kurs genommen. Die Kommission kommt dazu. Beim Schließen werden Kommission und Steuer gerechnet, und in die Verlustspalte kommt bei einem Long zusätzlich Zins von 6 Prozent auf den Kaufbetrag, als wäre wirklich über einen Broker gekauft worden.
- Verlierende Papiertrades werden mit den gelungenen verglichen, die Ursache wird gesucht und bei der nächsten Reihe korrigiert. Nach fünfzig oder hundert solchen Trades ohne Risiko zeigt sich, ob die richtigen Aktien zur richtigen Zeit gewählt werden. Die schwachen Stellen werden studiert.
- Auch auf dem Papier liegt sofort ein Stop auf jeder Position, genau wie mit wirklichem Geld. Nur so zeigt sich, wann das Urteil falsch ist. Die Strafe für falsches Urteil ist der Verlust.
- Erst nach einem erfolgreichen Lehrgang auf dem Papier wird mit Geld gearbeitet, vorher nicht. Kapital ist zum Lernen am Anfang nicht nötig. Die Kenntnis der Markttechnik ist zu Beginn viel mehr wert als Kapital.
- Der Beginn mit wirklichem Geld erfolgt in Posten von zehn oder fünfzehn Stück, wie groß das Kapital auch ist. In diesem Stadium wird nicht versucht, Geld zu verdienen, sondern sich auszubilden.
- Sind die Ergebnisse mit Geld schlechter als auf dem Papier, geht es zurück aufs Papier und später wieder zu Geld. Das Kapital soll aus Gewinnen aufgebaut werden.
- Nichts und niemand darf zu überstürzten Verpflichtungen mit wirklichem Geld führen. Fehlt das Kapital, den Lehrgang durchzustehen, wird diese Lage hergestellt, bevor das erste Bargeschäft kommt.
- Auf Papier wird so lange leerverkauft, bis das mit demselben Gleichmut geschieht wie der Long. Wer nur die Long-Seite kann, ist nur ein halber Händler.
- Der Autor rät, nicht lange in der Demo zu bleiben und diese Phase so schnell wie möglich zu durchlaufen.
- Die Demo dient dazu, die Plattform zu prüfen: ihre Bedienung, ihre Eigenschaften, die Chart-Werkzeuge, den Ort der Funktionen sowie die Ordertypen und ihre Funktion.
- Sie dient der Eingewöhnung in die Arbeitsumgebung und ist der Zeitpunkt, zu merken, ob die Plattform den Erwartungen widerspricht, zu einfach oder zu komplex ist oder nicht gefällt.
- Zusätzlich wird in dieser Stufe das Marktverhalten gesucht und erkannt, auf dem der Tradingplan beruht, durch stundenlanges Studium historischer Preise und dessen, was man zum Ein- oder Ausstieg getan hätte.
- Dieses Studium historischer Chancen am angehaltenen Chart heißt Analyse im Hindsight und ist nach dem Autor kein Trading.
- Ziel der Stufe ist ein tieferes Verständnis der Plattform und mehr Erfahrung mit der Methode.
- Zum korrekten Test einer Strategie gehört die Frage, ob sie vorwärts getestet, per Paper Trading geprüft und live getestet wurde und wie lange.
- Mit echtem Geld soll erst gehandelt werden, wenn eine Paper-Trading-Phase von mindestens drei aufeinanderfolgenden Monaten erfolgreich abgeschlossen ist.
- Nach mindestens 100 Backtest-Trades je Markt und 100 Forward-Test-Trades wird mindestens einen Monat paper-getradet, bevor echtes Geld eingesetzt wird.
- Paper Trading und Forward-Test gleichzeitig erst, nachdem drei Strategien funktionieren und die Emotionen sowie die meisten Forward-Trading-Probleme schon durchgearbeitet sind.
- Für die ersten drei Strategien wird dieses Überspringen nicht empfohlen. Der volle Ablauf baut mentale Standfestigkeit und eine Gewinnhistorie auf.
- Nach dem Backtest eines einfachen profitablen Systems wird seine Leistung in einer Paper-Trading-Umgebung beobachtet, bevor weitere Regeln dauerhaft eingebaut werden.
- Der Arbeitsablauf ist theoretisches Handelssystem, Backtest, Änderung, erneuter Backtest, In-Sample und Out-of-Sample, dann Dry-Run.
- Eine Nachrichtenregel wird erst in die Praxis genommen, wenn vorher gezeigt ist, dass sie funktioniert.

## Risiken und Grenzen

- Selbst der sorgfältigste Backtest kann Probleme nicht zeigen, die nach einigen Monaten Paper Trading oder echtem Handel offensichtlich werden. Die Backtest-Fragen lassen sich nach dem Livegang erneut prüfen.
- Manche wechseln zwischen echten und Paper-Trades und verstehen nicht, warum sie auf dem Papier verdienen und mit echtem Geld verlieren.
- Erstens ist man bei Paper-Trades weniger emotional, und gute Entscheidungen fallen ohne Risiko leichter.
- Zweitens bekommt man auf dem Papier immer perfekte Fills, anders als im echten Handel.
- Drittens und am wichtigsten sehen gute Trades oft trüb aus. Die leicht aussehenden führen eher zu Problemen. Ein nervöser Anfänger springt in die offensichtlichen Trades und verliert, die schwierigeren handelt er nur auf dem Papier.
- Zwischen echten und Paper-Trades zu springen ist Unsinn. Man tut das eine oder das andere.
- Psychologie entscheidet stark über das Ergebnis, und dort versagt Paper Trading. Handeln ohne Risiko ist wie Segeln auf einem Teich und bereitet kaum auf stürmische See vor.
- Es gibt keinen Ersatz für echtes Geld, weil schon kleine Beträge die Emotionen stärker anheizen. Aus kleinen echten Trades lernt man mehr als aus Monaten Paper Trading.
- Der Handel mit echtem Geld hat mit dem Handel mit Spielgeld nichts zu tun.
- Viele Trader wechseln erst nach einem bestimmten Demogewinn zu echtem Geld; wer danach glaubt, alles unter Kontrolle zu haben, kann mit echtem Geld jeden Fehler machen und das Konto verlieren.
- Die Emotionen in der echten und in der simulierten Umgebung sind nicht vergleichbar; sobald echtes Geld riskiert wird, ändert sich die Lage deutlich.
- Ein schwebender Demoverlust von 10.000 Euro ist nicht dasselbe wie ein realer Verlust von 2 Euro.
- Unter dem Druck eines schnellen Gehaltsschecks lässt der Händler Lernen, Inkubation und den Aufbau eigener Expertise aus und richtet die Aufmerksamkeit auf die nächste Idee und den nächsten Trade.

## Beispiele

- Paper-Trading-Konten bieten nach Kenntnis des Autors Interactive Brokers, Genesis Securities, PFG Futures für Futures und Oanda für den Devisenhandel.
- Ein Simulator-Konto, Beispiel das Demo-Konto von Interactive Brokers, spielt vergangene Quotierungen so ab, als wären sie Echtzeit. Ein automatisches Programm kann zu jeder Tageszeit gegen diese Quotierungen handeln, um das Programm zu prüfen.
- Ein separates kleines Handelskonto für längerfristige Ideen testet Research und mögliche Edges mit sehr kleinen Beträgen im Risiko. Die Mehrheit der Ideen in diesem Skizzenkonto kann ohne Frucht bleiben; eine vielversprechende öffnet neue Türen. Es hält den Kontakt zum größeren Bild, während die kürzeren Brot-und-Butter-Trades laufen, und zeigt, welche Ideen Interesse und Vorstellungskraft wirklich fangen.
- Bei SpikeTrade.com werden die Gebühren für Mitglieder gesenkt, die Picks beisteuern, als Anreiz für die Hausaufgaben. Der wöchentliche Trade-Plan mit Einstieg, Ziel und Stop gewöhnt an Ordnung und Fokus. Wer in der Competition gut ist und im privaten Handel hinterherhinkt, sieht die Fähigkeiten einige Monate später in den echten Handel wandern, und der private Handel wird dann oft besser, weil echtes Geld mehr Aufmerksamkeit bekommt.
- Tina zeigte im simulierten Handel eine positive Lernkurve und begann daraufhin live zu handeln. Die Live-Renditen waren gemischt: Sie verlor nicht viel und verdiente nicht viel.
- Der erste Demo-Trade ist ein Short auf BTC/USDT im Abwärtstrend bei etwa 26.766,66 Dollar, über Smart Cover mit 2.482 Dollar zum damaligen Marktpreis von 26.759 Dollar, mit eingeschaltetem Take Profit und Stop Loss.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 20–39 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 91–100 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-007-p091-p100|S. 91–100]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 87–106 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-007-p087-p106|S. 87–106]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 138–150 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-010-p138-p150|S. 138–150]]
- The Daily Trading Coach_ 101 Lessons for Becoming Your Own -- Brett N_ Steenbarger -- Wiley Trading Series, 1_, Auflage, New York, NY, 2009 -- John -- isbn13 9780470398562 -- f9a2f175961ef21a1a312fda9ac0f3fc -- Anna.pdf, S. 247–266 → [[Trading/Pilot/blocks/the-daily-trading-coach/the-daily-trading-coach-block-017-p247-p266|S. 247–266]]
- The Kelly capital growth investment criterion _ theory and -- Leonard C_ Maclean, Edward O_ Thorp, W_ T_ Ziemba, Leonard -- World Scientific Handbook -- isbn13 9781283148344 -- bec576e26410d0c695fd5b867d08ec4f -- An.pdf, S. 704–723 → [[Trading/Pilot/blocks/the-kelly-capital-growth-investment-criterion/the-kelly-capital-growth-investment-criterion-block-038-p704-p723|S. 704–723]]
- The New Trading For a Living.pdf, S. 210–229 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-012-p210-p229|S. 210–229]]
- The Richard D.Wyckoff Method of Trading and Investing in Stocks.pdf, S. 362–381 → [[Trading/Pilot/blocks/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf/the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf-block-020-p362-p381|S. 362–381]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 229–248 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-013-p229-p248|S. 229–248]]
- The Three Skills of Top Trading_ Behavioral Systems Building, Pattern Recognition, and Mental State Management (Wiley Trading).pdf, S. 267–286 → [[Trading/Pilot/blocks/the-three-skills-of-top-trading/the-three-skills-of-top-trading-block-015-p267-p286|S. 267–286]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 134–153 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-008-p134-p153|S. 134–153]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 400–419 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-022-p400-p419|S. 400–419]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 457–476 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-025-p457-p476|S. 457–476]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-007-p115-p134|S. 115–134]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 257–276 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-015-p257-p276|S. 257–276]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 335–354 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-020-p335-p354|S. 335–354]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 392–411 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-023-p392-p411|S. 392–411]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 39–58 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-003-p039-p058|S. 39–58]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 58–77 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-004-p058-p077|S. 58–77]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 153–172 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-009-p153-p172|S. 153–172]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 172–191 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-010-p172-p191|S. 172–191]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 210–229 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-012-p210-p229|S. 210–229]]

## Verwandte Themen
