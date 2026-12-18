---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Strategien und Ausführung"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Market Making


## Kurzdefinition

- Market Maker, bei Ney die Specialists oder Insider, sind lizenzierte Großhändler, die beide Seiten des Marktes sehen und in den Aktien einen Markt machen.
- Ein langfristiges Gleichgewicht von null entspricht dem Geschäft von Market Makern, die Liquidität bereitstellen und erwarten, dass Abweichungen vom aktuellen Preisniveau sich im Zeitverlauf korrigieren.
- Market Maker sind in diesen Modellen die Liquiditätsanbieter, die den informierten Position Takern gegenüberstehen.
- Manche Teilnehmer handeln als Mittler. Sie kaufen und verkaufen als Entgegenkommen für andere Marktteilnehmer und wollen an der Differenz zwischen Bid-Preis und Ask-Preis verdienen.
- Ein Market Maker ist ein unabhängiger Händler oder eine Handelsfirma, gewöhnlich von einer Börse bestellt, bereit, in einem bestimmten Markt Kontrakte zu kaufen und zu verkaufen. Er muss in seinem Kontrakt sowohl einen Bid als auch einen Offer quotieren.
- Ein Specialist ist ein Market Maker mit ausschließlichem Recht, in einem bestimmten Kontrakt oder einer Kontraktgruppe den Markt zu stellen. Er darf für eigene Rechnung handeln oder als Broker für andere auftreten und muss einen fairen und geordneten Markt aufrechterhalten.
- Ein Local ist ein unabhängiger Händler an einer Rohstoffbörse. Locals erfüllen Funktionen, die denen von Market Makern an Aktien- und Aktienoptionsbörsen ähnlich sind.
- Ein Order Book Official ist ein Börsenbeamter, der Market- oder Limit-Orders für Publikumskunden ausführt.
- Market Maker sind Finanzinstitute, die von den Aufsichtsbehörden des Marktes benannt werden, dem sie dienen.
- Market Maker sind hier Firmen, die mit automatischen Algorithmen Limit-Orders ins Orderbuch einer zentralen Krypto-Börse legen und damit Liquidität stellen, damit Market Taker mit Market Orders ausgeführt werden.

## Kernaussagen

- Jeder Markt ist auf irgendeine Weise manipuliert, Aktien verdeckt durch Market Maker, Devisen durch Zentralbanken, die regelmäßig und teils öffentlich intervenieren.
- Im Kassenmarkt wird jede Order ausgeführt, weil Market Maker Kauf und Verkauf erfüllen und ihr Inventar führen müssen.
- Ohne diese Großhändler würde der Markt nicht funktionieren.
- Ein einzelner Market Maker kann den gesamten Aktienmarkt nicht allein steuern.
- Sie nutzen jede Nachricht, ob sie relevant ist oder nicht, um Preise zu bewegen, sodass Märkte auf gute Nachrichten fallen und auf schlechte steigen können.
- Sehen die Specialists zugleich ein Überangebot und liefert eine Nachricht einen Verkaufsanlass, handeln sie weitgehend gleichzeitig, weil ihre Lager ähnlich stehen.
- An NYSE, AMEX und NASDAQ wirken Specialists als Market Maker, darunter Barclays und Getco.
- Laut Bloomberg Business 2012 versuchen US-Börsen, Market Maker zu aggressiveren Quotes zu bewegen, um Volumen anzuziehen, und mehr Firmen für diese Rolle zuzulassen.
- An der LSE gibt es für viele Titel offizielle Market Maker; die größten und meistgehandelten Aktien laufen über das elektronische System SETS.
- Das Einzige, was die Insider nicht verbergen können, ist das Volumen.
- Insidergeschäfte von Außenstehenden werden bestraft, die lizenzierte Tätigkeit der Market Maker im Markt dagegen zugelassen.
- Im Aktien- und Indexhandel sind es die Market Maker, in Futures die großen Operatoren, im Forex wieder die Market Maker und in Anleihen die großen Operatoren.
- Hochfrequentes Market Making versucht, wie traditionelles Market Making, auf beiden Seiten des Buchs Liquidität zu stellen und den Spread zu verdienen.
- Specialists unterstehen nach dem zitierten SEC-Gespräch von 1975 der Börse, nicht direkt der Kommission, und arbeiten unter Selbstregulierung.
- Je kleiner die Halbwertszeit, desto kleiner ist der autoregressive Koeffizient.
- Ein kleiner autoregressiver Koeffizient zusammen mit einem erwarteten Gewinn von null lässt die meisten Paare aus Stop und Gewinnziel bei einer Performance von null.
- Die optimale Regel hält das Inventar, bis ein kleiner Gewinn entsteht, auch auf Kosten nicht realisierter Verluste vom Fünf- oder Siebenfachen.
- Viele Market Maker handeln so, im Einklang mit dem asymmetrischen Auszahlungsdilemma bei Easley, López de Prado und O’Hara 2011.
- Die schlechteste Regel, ein enger Stop mit hohem Gewinnziel, wird in diesem Geschäft gemieden.
- Symmetrische Gewinn- und Stop-Schwellen auf der Diagonalen lassen die Performance am nächsten bei null.
- In der PIN-Theorie verkaufen Market Maker die Option, advers selektiert zu werden, und der Bid-Ask-Spread ist die dafür verlangte Prämie.
- Im Kyle-Modell können Market Maker informierte Orders nicht von Noise-Orders unterscheiden.
- Im Gleichgewicht dieses Modells ist ihre Preisanpassung linear im gesamten Orderflow.
- Kyle verlangt von ihnen ein Gleichgewicht zwischen Gewinnmaximierung und Markteffizienz.
- Sequenzielle Handelsmodelle sind unter Market Makern verbreitet, weil sie die Unsicherheitsquellen der Liquiditätsanbieter enthalten.
- Diese Quellen sind die Wahrscheinlichkeit eines Informationsereignisses, die Wahrscheinlichkeit dass die Nachricht negativ ist, sowie die Ankunftsraten von Noise Tradern und informierten Händlern.
- Mit diesen Größen müssen Market Maker ihre Quotes dynamisch nachführen und ihre Bestände steuern.
- Die Wahrscheinlichkeiten α und δ werden nach jedem eintreffenden Trade bayesianisch aktualisiert.
- Veröffentlichte Quotes geben nicht immer die Niveaus wieder, zu denen Market Maker Liquidität stellen wollen, etwa bei Corporate-, Municipal- und Agency-Bonds.
- Unter normalen Bedingungen erzeugen ihre Prognosen einen niedrigen Cross-Entropy-Verlust.
- Predatory Algorithms versuchen, Market Maker über Quotestornierungen und Ordertypen advers zu selektieren.
- Am kurzen Ende der Zeitskala stützen sich Market-Making-Strategien auf Preise, die in Sekunden zum Mittel zurückkehren.
- Eine kurze Zeitskala bedeutet mehr Trades pro Jahr, daraus höhere statistische Sicherheit und eine höhere Sharpe Ratio in Backtest und Live-Handel und schließlich eine höhere zusammengesetzte Rendite.
- Gesucht werden auch hier Mittelpreis und Standardabweichung für den Mean-Reversion-Handel, nicht die Hedge Ratio zwischen zwei kointegrierenden Reihen.
- Viele traditionelle Market Maker quoten keine großen Sizes mehr, weil High-Frequency-Strategien große Bids oder Asks frontrunnen; die NBBO-Sizes sind deshalb über viele Märkte gesunken.
- Selbst bei AAPL betragen die NBBO-Sizes oft nur ein paar hundert Aktien, bei SPY auf ARCA oft weniger als 10.000.
- High-Frequency-Händler verdienen nur an langsameren Händlern; bleiben nur sie übrig, ist der durchschnittliche Nettogewinn aller null.
- Market-Making-Strategien stehen am kurzen Ende der Mean-Reversion-Zeitskalen und setzen auf Preise, die sich innerhalb von Sekunden zurückbilden.
- Paarhändler wirken wie eine Art Market Maker. Durch die Dezimalisierung verengten sich die Bid-Ask-Spreads drastisch, und ihre Market-Making-Gewinne sanken mit (Serge, 2008).
- Market Maker zögern, große Ordergrößen anzuzeigen, damit Hochfrequenzhändler sie nicht ausnutzen. Das trägt dazu bei, dass die NBBO-Größen sehr klein geworden sind.
- Market Maker lesen aus dem Orderflow fundamentale Information und setzen Bid und Ask entsprechend.
- Große gleichgerichtete Market Orders in Sekundenbruchteilen zeigen informierte Händler; der Market Maker passt die Quotes sofort an, und die Dringlichkeit zeigt, dass die Information neu und nicht weit bekannt ist.
- Bei AAPL sind die NBBO-Größen oft nur wenige hundert Aktien, bei SPY an ARCA oft weniger als 10.000 Stück.
- Erst nach Füllung dieser kleinen Orders wird zu denselben Preisen neu quotiert, um nicht von High-Frequency-Händlern ausgenutzt zu werden.
- Große Quotes werden auch vermieden, weil ihre Füllung große Inventare erzeugt.
- Ein erstklassiger OTC-Market-Maker konnte ein Profitcenter sein, unter anderem weil die Bid/Offer-Spreads von OTC-Papieren manchmal sehr groß waren.
- Harris Upham hatte eine der besten OTC-Abteilungen; Smith Barney behielt sie nach der Übernahme, weil OTC-Market-Making ohne elektronischen Marktplatz ein eigenes Geschäft war.
- In einem Wettbewerbsmarkt entsteht die Optionsprämie durch Angebot und Nachfrage. Käufer und Verkäufer stellen konkurrierende Bids und Offers; fallen sie zusammen, kommt der Handel zustande.
- Ein Scalper liest aus der Aktivität einen Gleichgewichtspreis zwischen Käufern und Verkäufern, quotet darum einen Bid-Ask-Spread und versucht, zum Bid zu kaufen und zum Offer zu verkaufen, ohne längere Zeit long oder short zu sein. Den theoretischen Wert des Kontrakts bestimmt er nicht.
- Ein Market Maker in einem Spread hat weniger Risiko, wenn er alle Kontrakte auf einmal ausführt, und stellt deshalb oft einen für den Händler günstigeren Preis. Im Beispiel wird aus 9 Bid und 16 Ask der Einzelmärkte ein Spreadmarkt von 11 Bid und 14 Offer.
- Ein Market Maker bemüht sich, für einen ganzen Spread immer einen Bid und einen Ask zu nennen. Bei Straddle, Strangle, Butterfly oder Kalender geht das gewöhnlich schnell. Bei mehreren verschiedenen Optionen in ungewöhnlichen Verhältnissen kann die Berechnung mehrere Minuten dauern.
- Im Beispiel ist der Straddle 6,25 zu 6,75. Die Aufteilung auf Call und Put ist den Parteien gleich, solange die Summe dem Spreadpreis entspricht, etwa 3,75 und 3,00 oder 2,00 und 4,75 für einen Kauf zu 6,75.
- Spreadorders sind an fast allen Optionsmärkten üblich, elektronisch und im Präsenzhandel. Elektronische Plattformen nehmen meist die häufigsten Typen an. Komplexere Spreads gehen im Open Outcry an einen oder mehrere Market Maker.
- Ein erfahrener Händler, besonders ein Market Maker, arbeitet oft lieber in weniger liquiden Märkten. Dort ist weniger Handelsaktivität, die Geld-Brief-Spanne aber viel weiter, und jeder Abschluss hat mehr Theoretical Edge.
- Ein Fehler in so einem Markt bleibt lange bestehen. Von einem erfahrenen Händler wird erwartet, dass er Fehler selten hält.
- Neuen Händlern wird geraten, in liquiden Märkten zu beginnen, damit sich ein verlustbringender Fehler relativ leicht schließen lässt und der Verlust klein bleibt.
- Ein Market Maker garantiert fortlaufend Bid und Offer und ist Käufer oder Verkäufer letzter Instanz. Der Kunde darf zum besseren Preis anderer handeln.
- Drei Fragen steuern Preis und Risiko: Was hält der Markt die Option wert, was hält der Market Maker sie wert, und welche Positionen trägt er.
- Die einfachste Technik verdient nur den Spread, ohne Preistheorie, um einen Gleichgewichtspreis mit gleich vielen Käufern und Verkäufern. Solch ein Händler heißt Scalper und ist im Open Outcry üblich.
- Der Gleichgewichtspreis ändert sich ständig. Im sehr schnellen Markt kann er falsch liegen, dann kauft oder verkauft der Market Maker mehr, als er will.
- Die zweite Gewinnquelle ist theoretische Fehlbepreisung. Arbitrage wird geschlossen. Liegt der Markt unter oder über dem Modellwert, wird dynamisch bis zum Verfall oder bis zur Rückkehr zum theoretischen Wert gehedgt.
- Sein wiederkehrendes Geschäft ist, einen Edge zu holen und das Risiko zu steuern, immer wieder.
- Nach einem positiven Edge wäre das Ideal, alle Risiken auf null zu bringen, ohne Gewinn aufzugeben. Bei einem großen komplexen Buch ist das praktisch unmöglich.
- Praktisch fragt er, welche Änderung die größte unmittelbare Gefahr ist. Die Antwort hängt von Risikobereitschaft, Kapital, Erfahrung und Marktkenntnis ab.
- Ein Market Maker setzt die Preise nicht dauerhaft. Kurz zu Tagesbeginn bei wenig Information können Quotes den Preis bestimmen. Danach folgen sie der Aktivität, wie ein Thermometer die Temperatur anzeigt.
- Ein Options-Market-Maker verdient typischerweise an höherem Optionshandelsvolumen, und höheres Volumen ist oft die Folge höherer Volatilität. Bei größerer Volatilität ist die Nachfrage nach Optionen größer. Er hat damit indirekt eine Long-Volatilitäts-Position, ohne sie absichtlich eingegangen zu sein.
- Um diese indirekte Long-Position abzusichern, nehmen Market Maker manchmal eine Short-Volatilitäts-Position in Volatilitätskontrakten, am häufigsten im VIX. Abgesichert wird eigentlich das Handelsvolumen. Die VIX-Position darf nicht so groß sein, dass sie die Aufmerksamkeit von der eigentlichen Market-Making-Tätigkeit abzieht.
- Statistical Arbitrageure handeln überwiegend als Market Maker und ziehen ihre Gewinne aus Reibungen und Ineffizienzen der Preisfindung. So Andrew Sterge, Columbia, Januar 2008, im Seminar Where Have All the Stat Arb Profits Gone?.
- Die Dezimalisierung seit dem 9. April 2001 verringert diese Reibungen und trifft die Profitabilität der Statistical Arbitrage deshalb besonders.
- Backtests von Statistical-Arbitrage-Strategien vor 2001 sind deshalb voraussichtlich weit besser als die heutige Performance.
- Die meisten profitablen Strategien mit niedriger Kapazität handeln als Market Maker.
- Sie stellen kurzfristig Liquidität bereit, wenn sie gebraucht wird, und nehmen schnelle Gewinne mit, sobald der Liquiditätsbedarf verschwindet.
- Mit Milliarden zu verwalten kehrt die Rolle um: man wird selbst zur Partei, die Liquidität braucht, und muss dafür zahlen.
- Viele einfache profitable Strategien dieses Typs wären für Hedgefonds völlig ungeeignet. Das ist die Nische unabhängiger Händler.
- Die Konsolidierung der Floor-Specialists auf die nun fünf großen Häuser plus zwei kleine Unabhängige führte dazu, dass ein Großteil der Intraday- und der Tag-zu-Tag-Preisreversion von diesen Specialists internalisiert wurde.
- Diese Specialists hatten Forschungsbudgets, Rechner und Personal, die die meisten Statistical-Arbitrage-Fondsmanager überstiegen, und den unfairen Vorteil der Sicht auf den Orderflow.
- Die Hochfrequenz-Gelegenheit wurde rasch aus dem öffentlichen Bereich entfernt und von wenigen Bevorzugten monopolisiert.
- Die europäischen Märkte sind voll elektronisch und darin näher an der NASDAQ als an der NYSE.
- Der Market Maker versucht, auf jedem Trade den Bid-Ask-Spread zu bekommen. Im Beispiel sind das etwa 8 Cent Gewinn in etwa 90 Prozent der Fälle, kleine Verluste von etwa 8 Cent in 5 Prozent und große Verluste von etwa 1 Dollar in den letzten 5 Prozent, wenn der Markt ihn mitreißt.
- Die Erwartungswertformel liefert etwa 1,8 Cent je riskiertem Dollar, nach Transaktionskosten etwa 1,2 Cent. Er lebt von der Gelegenheit: 500 Trades am Tag. Der Gesamtvorteil beim Dollarvolumen gehört ihm, und ein kluger Market Maker sollte selten einen Verlusttag haben.
- Der Market Maker muss seinen Vorteil bekommen. Ist er nicht sicher, die Position mit Gewinn weiterzugeben, weil der Markt läuft, steigt die Ausführungskosten typischerweise, um sein Risiko zu decken.
- Market Making ist etwas ganz anderes als globales Makro-Portfoliomanagement, und beides ist etwas ganz anderes als der Handel von Optionsvolatilität. Trading ist wie die Medizin eine breite Menge von Tätigkeiten und Spezialgebieten mit sehr verschiedenen Fertigkeiten.
- Market-Making-Algorithmen überwachen und modellieren das Orderbuch fortlaufend, erkennen Ungleichgewichte von Angebot und Nachfrage schnell und nutzen sie auf sehr kurzen Zeitebenen aus.
- Eine große ruhende Order von vielen hundert ES-Kontrakten oder mehr ist für solche Market Maker eine leichte Beute.
- Floor-Trader gerieten in Schwierigkeiten, als ein wachsender Teil des Market Making elektronisch wurde. Anblicke und Geräusche der Pits gaben Hinweise auf Volumen und Kauf- und Verkaufsinteresse. Vor dem Bildschirm ohne diese Hinweise verloren sie ihr Gefühl für die Märkte.
- In Steenbargers Bild einer Ausbildung, die durch viele Märkte und Stile rotiert, tendieren Trader mit gut entwickelten intuitiven Fähigkeiten zum Market Making und zum kurzfristigen Handel.
- Market Maker verdienen den Großteil ihres Geldes, indem sie den Bid-Ask-Spread in den Optionen einsammeln.
- Sie setzen ihre Quotierungen bereitwillig etwas zu hoch, um das Geschäft zu schützen, und kaufen damit Versicherung in Form eines leichten Long-Volatilitäts-Exposures besonders auf der Unterseite.
- Diese Quotierungspraxis drängt die implizite Volatilität nach oben.
- Varianzswaps werden nur bilateral im OTC-Markt gehandelt; die Märkte sind tendenziell weiter als Börsenmärkte, und die Zahl der Gegenparteien ist begrenzt.
- Dynamisches Hedgen, das zum Handel von Volatilität über Optionen nötig ist, verursacht Transaktionskosten und erheblichen Overhead bei der Überwachung des Risikos.
- Smile-Geschäfte sind vor allem für Market Maker relevant, die mehrbeinige Positionen eingehen können, ohne die gesamte Geld-Brief-Spanne im Optionsmarkt zu kreuzen.
- Sind die Kunden lang Puts und kurz Calls, sind die Market Maker kurz Puts und lang Calls. Die Kunden hedgen typischerweise nicht, weil die Optionen ihr Hedge sind, die Market Maker hedgen. Zumindest ein Teil dieses Hedgings ist dynamisch.
- Fällt der Markt auf die Shorts der Market Maker zu, erhöht der Market Impact ihres Hedgings die Volatilität. Läuft der Markt auf ihre Longs zu, geschieht das Gegenteil. Das Smile ist in diesem Sinn eine sich selbst erfüllende Vorhersage der Abhängigkeit der Volatilität vom Niveau des Basiswerts.
- Parametrisiert man das Smile über das Delta und teilt alle Volatilitäten eines Monats durch die am Geld liegende Volatilität desselben Monats, entsteht eine über die Zeit bemerkenswert konstante Kurve. Der Autor kennt keinen Grund, warum das so sein muss. Es kann ein Artefakt davon sein, wie Market Maker ihre Volatilitäts-Smiles immer durch die Zeit fortgeschrieben haben.
- Market Maker konzentrieren sich typischerweise auf Orderflow und Risiken in den kürzeren Laufzeiten. Das ist ein sinnvoller Einsatz ihrer Mittel. Dort liegt das meiste Volumen, und dort können Trades das Gesamtrisiko am schnellsten verändern.
- Genau diese Aufmerksamkeit auf die Frontmonate, neben anderem, schafft für andere eine Handelsgelegenheit. Die impliziten Volatilitäten der hinteren Monate bewegen sich in der Praxis viel stärker, als ein Modell rationaler Erwartungen aus der Mean Reversion vorhersagen würde. Sie überreagieren.
- Der Effekt wurde zuerst von Stein (1989) dokumentiert und besteht mehr als 20 Jahre später noch. Das legt eine psychologische Komponente im Verhalten der Market Maker nahe, weil sich Ausführung, Anpassung der Volatilitätsfläche und Risikomanagement in dieser Zeit dramatisch geändert haben.
- Stein spielte die praktische Folge herunter. Bei einem langfristigen Mittel von 0,15 und einem Frontmonat von 0,25 wäre die längere Option bei der theoretischen Proportionalität 0,85 bei 0,235 und bei der beobachteten 0,95 bei 0,245. 1989 war die Differenz wirtschaftlich unbedeutend, 2012 ist sie es.
- Das Hedgen auf ein Delta-Band wird häufig von Market Makern oder von Händlern weniger Produkte benutzt. Ein festes toleriertes Delta wird gewählt, und gehedgt wird, sobald das Delta dieses Delta überschreitet.
- Macht man in Optionen den Markt, kommt der Edge aus der vereinnahmten Geld-Brief-Spanne. Um möglichst viel davon zu behalten, ist so viel Volatilitätsexposure wie möglich über andere Optionen zu hedgen, vorzugsweise indem auch dort die Spanne vereinnahmt wird. Praktisch bei Baird (1992) und Taleb (1997), formaler bei Carr, Ellis und Gupta (1998) sowie Hua und Wilmott (1999).
- Wer dagegen bewusst die Spanne zwischen realisierter und impliziter Volatilität handeln will, kann das Volatilitätsexposure in der Regel nicht auf diese Weise weghedgen.
- Die Sicht auf Transaktionskosten ist eine Mikrostrukturfrage und fällt je Teilnehmer anders aus. Fidelity sieht sie anders als ein Market Maker, der in der Rohöl-Pit der NYMEX steht.
- Teilt man eine Kauforder in kleinere Blöcke, können neue Verkaufsorders in den Markt kommen. Theoretisch soll ein Specialist genau das tun.
- Es gibt Hinweise, dass Optionskunden teilweise informiert sind. Dann wird ein neues Optionsgeschäft sofort auf das BSM-Delta gehedgt. Das spätere Nachhedgen folgt dem Band. Die Eröffnung nicht auf das Richtungsrisiko des Kunden überhedgen, außer Größe und Dauer dieser Fähigkeit sind bekannt.
- Wird man als Market Maker auf dem Bid getroffen, werden die Preise nach mehreren Kriterien nach unten angepasst: nach der Größe des Trades und ihrer Wirkung auf das Inventar, danach, wie der Trade andere bestehende Risiken ausgleicht, und danach, ob die Gegenseite nützliche Information hergibt.
- Die Preisanpassung wird von Inventar und Information getrieben. Das Inventar ist relativ eindeutig, den Informationsgehalt eines Trades zu deuten ist schwer.
- Gute Market Maker lesen den Informationsgehalt besser als der Zufall. Die Fähigkeit ist wahrscheinlich nicht extrem, aber ein kleiner Edge kann große Gewinne bringen, wenn er oft genug wiederholt wird.
- In einer Glückssträhne schreiben Market Maker die Gewinne leicht der Fähigkeit zu, den Informationsgehalt von Trades zu lesen, obwohl Glück wahrscheinlicher ist. Das führt zu zu aggressivem Handel und zu Quotes, die stärker auf vermeintliche Information reagieren und die Wirkung auf das Inventar vernachlässigen.
- Dagegen hilft zu prüfen, dass nach Erfolgsphasen nicht mehr Risiko genommen wird, als die Kontogröße rechtfertigt.
- Viele Market Maker verkauften Puts mit 20 bis 30 Delta und hedgeten das Gesamtexposure durch Kauf von at-the-money- oder Upside-Optionen.
- Option Market Making von Allen Jay Baird (John Wiley & Sons, 1992) handelt davon, wie man Parketthändler wird, und behandelt Ausführung und Risikomanagement.
- Option Market Making von Allen Jay Baird ist überhaupt nicht quantitativ.
- Mit der abnehmenden Bedeutung des Parketthandels wird die Anwendbarkeit von Option Market Making von Allen Jay Baird begrenzter.
- Trotzdem sollten alle Optionshändler Option Market Making von Allen Jay Baird lesen.
- Option Market Making von Allen Jay Baird wäre das beste Buch über Options-Market-Making, selbst wenn es nicht das einzige wäre.
- Die angesprochene Leserschaft, kleine Options-Market-Maker, musste sehr robuste, modellfreie Techniken des Risikomanagements lernen.
- Baird stellt diese robusten, modellfreien Risikomanagement-Techniken so dar, dass sie für jeden in der Finanzwelt zugänglich sind.
- Der Autor fände es schwer, Personen als Optionshändler ernst zu nehmen, die Option Market Making von Allen Jay Baird nicht gelesen haben.

## Funktionsweise

- Albert Labos beschrieb die Market Maker und ihre Tricks als die Seite, deren Inventarzyklen von Akkumulation und Distribution zu lesen sind.
- Der kurzfristige Trend ist nach Richard Ney der Rahmen, in dem der Specialist seine täglichen Inventarprobleme löst, während die mittleren und langen Ziele im Blick bleiben.
- Die Feature-Matrix für die Entscheidung, Liquidität zu stellen oder passive Quotes zurückzuziehen, kann unter anderem VPIN, Kyle’s Lambda und Stornierungsraten enthalten.
- Eine Neubeurteilung kann zum Beispiel nach jeweils 10.000 gehandelten Kontrakten oder bei einer deutlichen Preisänderung erfolgen.
- Beobachtungen werden mit 1 gelabelt, wenn das Market Making einen Gewinn brachte, und mit 0 bei einem Verlust.
- Das Informationsmaß φτ ist der Wert der Verteilungsfunktion der negativen Cross-Entropy-Verluste an der aktuellen Prognose und liegt in (0, 1).
- Als Market-Making-Modell schätzt der Kalman-Filter nur eine mean-reverting Preisreihe: der verborgene Zustand ist der Mittelpreis m(t), die beobachtbare Größe ist der Preis y(t).
- Die Messgleichung ist y(t) gleich m(t) plus Rauschen, und der Zustandsübergang ist m(t) gleich m(t−1) plus Rauschen.
- Das Update lautet m plus Kalman-Gain mal (y minus m), der Gain ist R geteilt durch (R plus Ve), die Prognosevarianz ist die Varianz von m plus Ve, und die neue Zustandsvarianz ist (1 minus Gain) mal R.
- Ein favorisiertes Modell, mit dem Market Maker ihre Schätzung des mittleren Preises eines Assets aktualisieren, ist der Kalman-Filter; darauf hat Euan Sinclair 2010 hingewiesen.
- Dabei werden der mittlere Preis und die Standardabweichung einer einzelnen mean-reverting Preisreihe geschätzt, nicht die Hedge Ratio zwischen zwei kointegrierenden Reihen.
- Die Unsicherheit des beobachteten Transaktionspreises wird so angesetzt, dass eine große Trade-Größe gegenüber einer Benchmark eine kleine Unsicherheit bedeutet und umgekehrt.
- Ist die Trade-Größe gleich der Benchmark, ist der Kalman-Gain 1 und die neue Mittelpreis-Schätzung genau der beobachtete Preis.
- Die Benchmark kann ein Bruchteil des Vortagesvolumens sein und wird mit Trainingsdaten optimiert.
- Größere Trades und jüngere Preise erhalten mehr Gewicht, vergleichbar mit einem volumen- und zeitgewichteten Durchschnittspreis.
- Market Maker ziehen aus dem Orderflow wichtige fundamentale Information und setzen Bid und Ask danach.
- Große gleichgerichtete Market Orders in Sekundenbruchteilen deuten auf informierte Händler hin; der Market Maker passt Bid und Ask sofort zum eigenen Schutz an.
- Die Dringlichkeit von Market Orders zeigt, dass die Information neu und nicht weit bekannt ist.
- Nach der Füllung kleiner Quotes stellt der Market Maker dieselben Preise nach, um nicht von High-Frequency-Händlern ausgenutzt zu werden.
- Market Maker aktualisieren den geschätzten Mittelpreis eines Assets bevorzugt mit diesem Kalman-Filter, nach Sinclair (2010).
- Die Unsicherheit des beobachteten Transaktionspreises wird an die Handelsgröße gekoppelt: große Trades gegenüber einer Benchmark bedeuten kleine Unsicherheit.
- Ist die Handelsgröße gleich der Benchmark, ist der Kalman-Gain 1 und der neue Mittelwert gleich dem beobachteten Preis.
- Die Benchmark kann ein an Trainingsdaten optimierter Bruchteil des Handelsvolumens vom Vortag sein.
- Neben der Größe werden jüngere Preise stärker gewichtet, analog zu einem volumen- und zeitgewichteten Durchschnitt.
- Vor dem elektronischen Marktplatz erforderte der Handel in OTC-Papieren Anrufe bei verschiedenen Brokern, um die Bid/Offer-Spreads ihrer Market Maker zu prüfen.
- Die besten OTC-Market-Maker verdienten an großen Lagerbeständen und konnten Bids und Offers so neigen, dass sie in bevorzugten Aktien größere Positionen und in ungeliebten Aktien kleinere oder Short-Positionen aufbauten.
- Führende institutionelle Anleger handelten mit einem Spitzen-OTC-Market-Maker, um seine Einschätzung zu erfahren und in seinen großen, liquiden Beständen auszuführen.
- Ihre Funktion ist, Liquidität bereitzustellen, indem sie fortlaufend Kauf- und Verkaufspreise quotieren, damit alle Teilnehmer eine Gegenpartei haben.
- Sie bestehen für festverzinsliche Papiere, variable Einkommenstitel, Derivate und Devisen.
- Sie verantworten einen erheblichen Teil der Liquidität und ermöglichen großen Händlern die Teilnahme, ohne dass deren Handeln den Preis wesentlich beeinflusst.
- In extremer Volatilität, wenn typischerweise keine Gegenpartei im Markt ist, sollen sie die Preise stabilisieren.
- Sie verdienen gewöhnlich am Spread, der Differenz zwischen Bid- und Ask-Preis.
- Sie können als Hedger gelten, weil sie je nach Bedarf in den Markt gehen, um das Risiko aller Positionen zusammengenommen neutral zu halten.
- Verfall nahe am Strike verstärkt die Rückkopplung aus dem dynamischen Hedging der Market Maker. Sind sie long Gamma, kaufen sie unter dem Strike und verkaufen darüber und komprimieren so die realisierte Volatilität. Diese niedrige Volatilität schadet den Optionsinhabern. Das Liegen am Strike kann ihre Ursache sein.

## Voraussetzungen


## Anwendung im Trading

- An den Hochs der Impliziten wollen Market Maker ihre Positionen gewöhnlich erleichtern; ein Positionstrader kann genau dort selektiv einsteigen.
- Beim Listing fängt der Market Maker den Kaufdruck der Anhänger und den Verkaufsdruck der Investoren ab, damit der Tokenpreis steigen kann.
- Wer Orders ins Buch legt, ist Market Maker und zahlt die niedrigere Gebühr; wer Orders aus dem Buch füllt, ist Market Taker. Post-only stellt die Order ins Buch, ohne sie zuerst zu matchen.
- Klassische Broker verdienen am Spread, indem Market Maker die Liquidität stellen; Krypto-Börsen geben den Kunden meist direkten Buchzugang, verdienen den Spread gewöhnlich nicht und nehmen Handelsgebühren.

## Regeln und Kriterien

- Specialists verkaufen zu Einzelhandelspreisen, was sie zu Großhandelspreisen gekauft haben.
- Je länger sie im Geschäft sind, desto mehr Kapital sammeln sie für Käufe zu Großhandelspreisen und den späteren Verkauf zu Einzelhandelspreisen.
- Mehr Medien bringen mehr Teilnehmer in den Markt und erhöhen die Volatilität, weil sie Angebot und Nachfrage verstärken.
- Um große Mengen zu handeln, suchen Börsenmitglieder neue Verkaufstechniken über die Massenmedien.
- Um wachsende Mittel einzusetzen, müssen Specialists immer tiefere Rückgänge erzeugen, damit genug Aktien herausgeschüttelt werden.
- Anstiege müssen auf der Oberseite dramatischer werden, um das öffentliche Interesse für den Absatz der gewachsenen Lager zu wecken.
- Die aktivsten Aktien brauchen längere Zeit für ihre Distribution.
- Die Wirtschaft wird nach Ney zunehmend dramatischen Einbrüchen ausgesetzt, mit Inflation, Arbeitslosigkeit, hohen Zinsen und Rohstoffknappheit.
- Bei Höchstweite 2,00 folgt aus Bid 63,00 ein Offer von höchstens 65,00 und aus Offer 47,00 ein Bid von mindestens 45,00. Enger ist erlaubt.
- Ist das Minimum 100 Kontrakte, muss er mindestens 100 handeln. Die Größe darf größer und unbalanciert sein, etwa 500 mal 200.
- Die Weitenregel gilt für diese Mindestgröße. Für 1.000 Kontrakte darf er etwa 62,00 bis 66,00 stellen.
- Als Gegenleistung sind sehr niedrige Gebühren oder Vorrang möglich, etwa 50 Prozent einer Order gegen je 25 Prozent für zwei andere auf derselben Seite.
- Er begrenzt Delta, Gamma, Theta, Vega und Rho. Nahe am Limit verschiebt er den Spread, bei zu negativem Gamma etwa von 63,00 bis 65,00 auf 63,50 bis 65,50 bei einem Wert von 64,00, damit Käufe wahrscheinlicher werden.
- Ein Clearinghaus kann Kapital für 20 Prozent Kursbewegung in beide Richtungen oder für eine Verdopplung der impliziten Volatilität verlangen.

## Risiken und Grenzen

- Am Flash Crash vom 6. Mai 2010 erwarteten Market Maker, passive Bids ausführen und teurer zurückverkaufen zu können.
- Der Crash entstand durch die Anhäufung tausender Prognosefehler.
- Sie stellten weiter Liquidität zu übermäßig großzügigen Kursen, bis der Stop-out eine Liquiditätskrise auslöste.
- Ein weiterer Bid-Ask-Spread hätte den verkaufsseitigen Orderflow stoppen können, weil die Verkäufer diese Abschläge nicht mehr akzeptiert hätten.
- Ein weiterer Grund, große Quotes zu vermeiden, ist, dass aus ihrer Füllung große Inventare entstehen, die Market Maker nicht halten wollen.
- Wird das Risiko zu groß, kann er nicht mehr frei handeln oder die Quotierungspflicht erfüllen und aus dem Geschäft gedrängt werden.
- Hat er positives Speed, wird negatives Gamma bei weiter steigendem Kurs weniger negativ. Den zwischenzeitlichen Verlust kann er hinnehmen, weil das Gamma-Risiko danach sinkt.
- Gesamtgamma 0 bei minus 2.388 allein im Strike 95 ist ein Warnzeichen. Inventar mit geballtem Risiko an einem Strike, einem Verfall oder in einer Sensitivität soll gestreut werden.
- Drei Planungsfragen: Was tun, wenn der Markt gegen die Position läuft, was tun, wenn er für sie läuft, und was jetzt tun, damit ein späterer Gegenlauf weniger schadet.
- Keine noch so genaue Analyse deckt jede Lage. Die implizite Volatilität kann sich anders ändern als erwartet, dann muss die Handlung unter den neuen Bedingungen Verlust begrenzen oder Gewinn sichern.
- Monroe Trout brauchte sehr geringe Slippage, führte über viele Broker aus und ersetzte einen Broker, wenn die Slippage zu hoch wurde. Schließlich kaufte er eine eigene Brokerfirma, um die richtige Ausführung sicherzustellen.
- Am Dealing Desk führen Market Maker die Verhandlungen selbst und sind die Gegenpartei der Kunden; die Kundenorders erreichen nicht den echten Markt.
- Der Gewinn dieses Brokers hängt von der Performance des Traders ab: Gewinnt der Trader, verliert der Broker, und umgekehrt.
- Das kann Interessenkonflikte erzeugen, weil der Broker bei drohenden großen Verlusten unethische Geschäfte an den Preisbewegungen ausführen könnte.
- No-Dealing-Desk-Broker matchen die Kundenorders direkt am Markt als Intermediäre, und ihr Gewinn hängt nicht vom Handelsergebnis der Kunden ab.
- ECN-Broker verbinden Trader mit allen Marktteilnehmern, STP-Broker verbinden sie direkt mit ihren Liquiditätsanbietern.
- Volatility Cones sind für Market Maker oft ärgerlich: meldet der Cone eine historisch hohe Implizite, sind sie sie gewöhnlich schon short, weil sie sie auf dem gesamten Anstieg verkauft haben und nun auf einer Verlustposition sitzen.
- Ein solches Allzeithoch ist dann kein guter Zeitpunkt, die Short-Position einzudecken; Market Maker verlieren in diesen Lagen ohnehin, und Unwissenheit ändert das nicht.

## Beispiele

- In der Parabel von Onkel Joe streut der einzige Widget-Händler Knappheit, hebt die Preise, leert das Lager und kauft in der Panik über das Gerücht eines größeren Konkurrenten zu fallenden Preisen zurück.
- Die SEC-Konzeptveröffentlichung von Ende 2012 nennt neben Market Making noch Arbitrage aus Fehlbewertungen, strukturelle Strategien wie Latency Arbitrage und Quote Stuffing sowie direktionale Strategien wie Order Anticipation und Momentum Ignition.
- Für Prognose 0, Halbwertszeit 5 und Sigma 1 erreichen die Sharpe Ratios etwa 3,2.
- Ein Floor Trader im Supertrader-Programm startet jedes Jahr mit 100.000 Dollar Handelskapital, Ziel Lebensunterhalt plus so viel wie möglich, und machte 1997 in etwas über drei Monaten 1,7 Millionen Dollar.
- Die meisten Floor Trader schaffen es nicht. Sie gehen innerhalb eines oder zweier Jahre bankrott oder verlieren zumindest ihr Kapital, weil sie ihren Vorteil nicht verstehen oder nicht wissen, wie sie ihn kapitalisieren.
- Automatisiertes Market Making ließ den Eigenhandel absinken und machte Einzeltrader weniger dominant. Mit weniger Gegenspielern, die an offensichtlichen Chartniveaus überreagierten, sank Maxwells Profitabilität langsam und stetig. Früher konnte er auf ein Chartniveau zeigen und vorwegnehmen, wie der Markt sich bei Berührung verhielte. Diese Tage waren vorbei.
- Seine Rückschläge begannen in niedrigvolatilen Märkten, die zunehmend von Market-Making-Algorithmen dominiert waren. Er versuchte, sich anzupassen, indem er Haltedauern verlängerte und strategischer statt taktischer handelte, und verließ damit seine Zone.
- Als er Market Maker auf seine Kosten verdienen sah, fühlte er sich als der Idiot. Die Ausführung großer Firmen über Algorithmen zum besten Preis ließ die Preise sich anders bewegen, und die alten Kauf- und Verkaufsniveaus funktionierten nicht mehr.
- Ein starker Turnier-Pokerspieler gab das Onlinespiel auf, weil sein Edge das Lesen der Tells am Tisch war. Online waren diese Hinweise begrenzt, und allein aus den Wahrscheinlichkeiten der Blätter fand er keinen Edge. Er glich den Floor-Tradern, die ohne die Hinweise der Pits ihr Gefühl verloren.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- A Complete Guide to Volume Price Analysis.pdf, S. 1–20 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-001-p001-p020|S. 1–20]]
- A Complete Guide to Volume Price Analysis.pdf, S. 58–77 → [[Trading/Pilot/blocks/a-complete-guide-to-volume-price-analysis-pdf/a-complete-guide-to-volume-price-analysis-pdf-block-004-p058-p077|S. 58–77]]
- Advances in Financial Machine Learning.pdf, S. 191–210 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-011-p191-p210|S. 191–210]]
- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 1–20 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-001-p001-p020|S. 1–20]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-003-p039-p058|S. 39–58]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 267–286 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-015-p267-p286|S. 267–286]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 179–198 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-013-p179-p198|S. 179–198]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 96–115 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-006-p096-p115|S. 96–115]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-007-p115-p134|S. 115–134]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 83–102 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-007-p083-p102|S. 83–102]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 102–107 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-008-p102-p107|S. 102–107]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 131–143 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-011-p131-p143|S. 131–143]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 199–218 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-016-p199-p218|S. 199–218]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 263–269 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-044-p263-p269|S. 263–269]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]

## Verwandte Themen
