---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/21 - Algorithmischer Handel/21 - Algorithmischer Handel|21 - Algorithmischer Handel]]"
weitere_hauptthemen: []
unterthema: "Systementwicklung"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Survivorship Bias


## Kurzdefinition

- Survivorship Bias heißt, das heutige Anlageuniversum zu verwenden und damit zu ignorieren, dass Unternehmen auf dem Weg pleitegingen und Titel delisted wurden.
- Survival Bias entsteht, wenn Forscher vom heutigen Universum börsennotierter Firmen ausgehen und die Strategien rückwärts testen und damit Firmen ausschließen, die in der Periode gescheitert sind.
- Eine historische Kursdatenbank hat Survivorship Bias, wenn Aktien fehlen, die durch Insolvenz, Delisting, Fusion oder Übernahme verschwunden sind, und nur die Überlebenden bleiben.
- Derselbe Begriff gilt für Datenbanken von Publikumsfonds oder Hedgefonds, die Fonds auslassen, die das Geschäft aufgegeben haben.
- Daten ohne diesen Bias heißen manchmal Point-in-Time-Daten.

## Kernaussagen

- Survivorship Bias wirkte in der Behauptung, ein Stop-Loss senke immer die Performance von Mean-Reversion-Strategien.
- Reihen, die von Mean Reversion zu Momentum wechseln, erscheinen nicht im Katalog, weil gescheiterte Backtests nicht aufgenommen wurden.
- Jede erfolgreich gebacktestete Mean-Reversion-Strategie trägt diesen Bias und zeigt bei aufgezwungenem Stop-Loss niedrigere Performance.
- Genauer gilt: ein Stop-Loss senkt die Performance von Mean-Reversion-Strategien, solange die Preise mean-reverting bleiben, und verbessert sie, wenn die Preise das Regime wechseln und zu trenden beginnen.
- Die Behauptung, ein Stop-Loss senke immer die Performance, entstand, weil der Katalog nur Strategien enthält, die im Backtest mean-reverting geblieben sind; Wendereihen zum Momentum fehlen, da gescheiterte Backtests nicht aufgenommen wurden.
- Ein Stop über dem maximalen Intraday-Drawdown des Backtests hätte im Testzeitraum nie ausgelöst, die durch den Bias geprägte Backtest-Performance also nicht verändert, und kann ein späteres Black-Swan-Ereignis trotzdem am Ruin hindern.
- Survivorship Bias war in den frühen Studien zur Publikumsfonds-Performance ein erhebliches Problem.
- Bis 2012 hatten nur 51 Prozent der aktiv verwalteten Fonds die vorangegangenen zehn Jahre überlebt.
- Malkiel (1995) gehörte zu den ersten umfassenden Studien, die Survivorship Bias berücksichtigten, und fand, dass Aktienfonds von 1971 bis 1991 ihre Benchmarks in der Summe sowohl nach als auch vor Verwaltungskosten untertrafen.
- Morningstar berichtete Ende 2012 nach Bereinigung um Survivorship Bias, dass über 80 Prozent der Large-Blend-Fonds ihre Benchmarks über 3, 5, 10 und 15 Jahre untertrafen.
- Bhardwaj, Gorton und Rouwenhorst (2013) finden nach Bereinigung um Survivorship- und Backfill-Bias bei 930 CTAs von 1994 bis 2012 nur 1,8 Prozent jährliche Überschussrendite über Treasury Bills, nicht signifikant von null verschieden.
- Lack schätzt nach Abzug der Funds-of-Funds-Gebühren und nach Survivorship- und Backfill-Bias, dass Anleger von 1998 bis 2010 zusammen 308 Milliarden Dollar verloren, während die Branche 324 Milliarden Dollar Gebühren verdiente.
- Die durchschnittliche Lebensdauer eines Hedgefonds lag bei etwa fünf Jahren.
- Von schätzungsweise 7.200 Hedgefonds im Jahr 2010 schlossen 775 im Jahr 2011, 873 im Jahr 2012 und 914 im Jahr 2013, sodass innerhalb dieser drei Jahre rund ein Drittel verschwand.
- Nur 60 bis 75 Prozent der Venture-Capital-Fonds haben mehr als zehn Jahre überlebt.
- Shumway und Warther (1997) führen die Small-Cap-Anomalie wahrscheinlich auf einen Fehler bei der Behandlung fehlender Daten delisteter Aktien zurück, die überwiegend Small Caps waren.
- Kothari, Shanken und Sloan (1995) halten die Fama-French-Befunde für anfällig gegenüber einem möglichen Sample-Selection-Bias und finden mit einer anderen Datenquelle keinen signifikanten positiven Zusammenhang zwischen Buch zu Markt und Durchschnittsrendite.
- Der Ausschluss gescheiterter Firmen hat offenkundig negative Folgen für die gemessenen Renditen und kann die Rendite des Schemas überzeichnen.
- Besonders anfällig sind Schemata, die Firmen mit hohem Pleiterisiko wählen.
- Märkte mit langer Historie und ohne systematisch geänderte Risikoaversion, Damodaran nimmt den US-Markt als Beispiel, sind Survivor-Märkte. Hätte man 1928 in die zehn größten Aktienmärkte der Welt investiert, die USA darunter, hätten bis 2010 nur wenige andere Märkte eine so hohe Prämie erzielt wie der US-Markt.
- Manche dieser Märkte, etwa Österreich, hätten über 1928 bis 2010 wenig oder sogar negative Renditen gebracht.
- Der Survivor Bias lässt historische Prämien für Märkte wie die USA größer ausfallen als die erwarteten Prämien, selbst wenn Anleger rational sind und Risiko in die Preise einrechnen.
- Peer Groups leiden unter Survivorship Bias, weil schlecht laufende Portfolios geschlossen oder aus dem Universum genommen werden: der Assetmanager will ein schwaches Portfolio nicht in der Umfrage lassen.
- Dadurch wird die langfristige Performance der Peer Group immer besser, denn die schlechten Portfolios gehören der langfristigen Historie nicht mehr an.
- Mitte der 1980er Jahre in den USA zeigte die überwältigende Mehrheit der Managerpräsentationen überdurchschnittliche Performance. Ein Teil der unterdurchschnittlichen Manager wies dabei überdurchschnittliche Renditen aus.
- Manager stellten den Track Record selektiv dar: Sie zeigten die günstigste Periode und oft ein einzelnes repräsentatives Konto, das zu den besser laufenden Konten der Strategie gehörte. Lief dieses Konto schlecht, wurde ein Grund gefunden, ein neues zu wählen.
- GIPS verlangen, alle diskretionären Portfolios in mindestens einem Composite ähnlichen Stils oder ähnlicher Strategie zu führen und alle auf diese Strategie gemanagten Konten einschließlich verlorener Konten aufzunehmen. Das soll das Cherry-Picking gut laufender Konten beseitigen.
- Jedes Portfolio muss mindestens einem Composite angehören, damit der Performance-Nachweis eines schlecht laufenden Kontos nicht verloren geht. Composite-Definitionen dürfen sich deshalb überlappen.
- Die Firmendefinition muss sinnvoll, rational und fair sein und darf nicht eng dazu genutzt werden, schlecht laufende Produktbereiche aus dem Track Record auszuschließen. Empfohlen wird die breiteste sinnvolle Definition.
- Innerhalb einer Organisation dürfen mehrere Firmen definiert werden, und nicht alle müssen gleichzeitig compliant sein. Diese oft geografisch genutzte Flexibilität darf nicht dazu dienen, einen underperformenden Unternehmensteil auszuschließen.
- Die Möglichkeit, die Firma bis zum 1. Januar 2005 nur über die in einer oder mehreren Basiswährungen verwalteten Assets zu definieren, entfällt danach. Zuvor hatten britische Firmen erreicht, für die AIMR-Standards nur ihre US-Dollar-Assets einbeziehen zu müssen.
- GIPS verlangen anfangs mindestens fünf Jahre jährlich dargestellte Performancehistorie und den Aufbau auf zehn Jahre, sobald die Daten vorliegen. Das soll das Cherry-Picking von Zeiträumen vermeiden und etwas über die Stetigkeit der Performance zeigen.
- Beendete Portfolios müssen in den historischen Renditen des zuständigen Composites bis zur letzten vollen Messperiode enthalten bleiben, in der das Portfolio unter Verwaltung stand (3.A.4).
- Alle tatsächlichen, gebührenpflichtigen, diskretionären Portfolios müssen in mindestens einem Composite enthalten sein. Gebührenfreie diskretionäre Portfolios dürfen mit angemessener Offenlegung enthalten sein. Nichtdiskretionäre Portfolios dürfen nicht in die Composites einer Firma (3.A.1).
- Composites dürfen nur Assets under Management innerhalb der definierten Firma enthalten. Firmen dürfen simulierte oder Modellportfolios nicht mit der tatsächlichen Performance verknüpfen (3.A.8).
- Portfolios dürfen nur bei dokumentierten Änderungen der Kundenvorgaben oder bei Neudefinition des Composites von einem Composite in ein anderes wechseln. Der historische Track Record muss beim zuständigen Composite bleiben (3.A.5).
- Neue Portfolios müssen zeitnah und einheitlich aufgenommen werden, sobald sie unter Verwaltung kommen, sofern der Kunde nichts anderes vorschreibt (3.A.3).
- Prüfer müssen feststellen, dass alle tatsächlichen diskretionären gebührenpflichtigen Portfolios in einem Composite enthalten sind, dass die Discretion-Definition über die Zeit einheitlich gilt, dass jederzeit alle zugehörigen Konten enthalten und keine ausgeschlossen sind und dass die Richtlinien zur Bildung der Composites einheitlich angewandt werden.
- Setzt eine Firma eine Mindestvermögensgrenze, darf kein Portfolio darunter in das Composite. Änderungen dieser composite-spezifischen Grenze dürfen nicht rückwirkend angewandt werden (3.A.9).
- Enthält ein Composite nicht gebührenpflichtige Portfolios, muss zum Ende jeder Jahresperiode der Anteil der Composite-Assets ausgewiesen werden, der auf diese Portfolios entfällt (5.A.7).
- Alle Closed-End-Private-Equity-Investments, einschließlich Fund of Funds, Partnerships und Direct Investments, müssen in ein Composite nach Strategie und Vintage Year. Partnership- oder Fund-Investments, Direct Investments und Open-End-Private-Equity wie Evergreen Funds müssen in getrennten Composites stehen (7.A.6 und 7.A.7).
- Für alle geschlossenen, eingestellten Composites müssen Firmen das endgültige Realisierungs- oder Liquidationsdatum des Composites offenlegen (7.A.9).
- Ein Composite bündelt einzelne Portfolios mit ähnlichem Mandat, Ziel oder Strategie und ist das Hauptvehikel, um Performance gegenüber potenziellen Kunden zu zeigen. Alle tatsächlichen, gebührenpflichtigen, diskretionären Portfolios müssen in mindestens einem Composite sein. So können Firmen nicht ihre besten Portfolios herauspicken.
- Die Kriterien der Composite-Definition müssen einheitlich gelten. Die Firma darf nicht nur einzelne Portfolios auswählen, die die Definition erfüllen, sondern muss alle Portfolios aufnehmen, die die Aufnahmekriterien erfüllen.
- Ohne die Pflicht, jedes gebührenpflichtige diskretionäre Portfolio in mindestens einem Composite zu führen, könnten Firmen schwach laufende Portfolios aus dem passenden Composite ausschließen oder sie mit nicht vermarkteten Portfolios gruppieren. Die Standards sind ethische Leitlinien für faire Darstellung und volle Offenlegung, keine Marketingrichtlinien.
- Portfolios dürfen nur bei dokumentierten, kundengetriebenen Änderungen der Anlageziele oder Vorgaben oder bei einer Neudefinition des Composites hinein- oder herausbewegt werden. Die Historie bleibt beim zuständigen Composite. Dokumentation umfasst unter anderem Briefe, Faxe, E-Mails und interne Vermerke über Kundengespräche.
- Eingestellte Composites müssen noch fünf Jahre nach der Einstellung auf der Composite-Liste der Firma bleiben. Auf Anfrage ist für jedes Composite dieser Liste eine konforme Präsentation zu liefern.
- Wird ein Portfolio wegen Unterschreitens der Mindestvermögensgrenze entfernt, bleibt seine bisherige Historie im Composite. Die Firma muss festlegen, welcher Marktwert gegen die Grenze geprüft wird, zum Beispiel Anfangswert, Endwert oder Anfangswert plus Cashflows, und die Policy einheitlich anwenden. Eine neue Grenze darf nicht rückwirkend gelten. Zur Begrenzung von Wechseln kann eine Schwelle von 5 Prozent der Mindestgrenze und eine Mindestdauer von zwei Perioden über oder unter der Grenze vor Entfernung oder Aufnahme dienen.
- Fallen nach der Policy alle Portfolios eines Composites unter die Mindestgrenze und werden entfernt, endet der Performance-Record. Kommen später wieder Portfolios über die Grenze oder neue hinzu, soll die alte Historie gezeigt, aber nicht mit den laufenden Composite-Ergebnissen verknüpft werden.
- Die Performance eines Proprietary-, Seed- oder Incubator-Portfolios aus tatsächlichen verwalteten Assets darf in ein Composite. Wird es geschlossen, bleibt die Historie wie bei jedem beendeten Konto bis zur letzten vollen Messperiode im Composite und bleibt Teil der Historie, wenn weitere Portfolios derselben Strategie hinzukommen.
- Gebührenfreie Portfolios dürfen enthalten sein, unterliegen dann denselben Regeln und dürfen nicht ohne dokumentierte Änderung der Kundenvorgaben oder Neudefinition des Composites hinein- und herausbewegt werden. Ihr Anteil an den Composite-Assets ist zum Ende jeder Jahresperiode offenzulegen.
- Nichtdiskretionäre Portfolios dürfen nicht in die diskretionären Composites. Eine Zusammenfassung nichtdiskretionärer Portfolios ist nach den Standards kein Composite und darf nicht auf der Composite-Liste stehen.
- Discretion ist die Fähigkeit, die beabsichtigte Strategie umzusetzen. Dokumentierte Kundenvorgaben, die das wesentlich hindern, können das Portfolio nichtdiskretionär machen. Nicht jede Vorgabe tut das automatisch. Beispiele sind bedingte Handelsfreigabe, eine vom Kunden festgelegte Asset-Allokation, Steuerrücksichten, Verkaufsgrenzen bei einzelnen Titeln, Kaufverbote, regelmäßige große Cash-Ausschüttungen und rechtliche Schranken. Die Auslagerung von Performancemessung oder Buchführung macht Assets nicht nichtdiskretionär.
- Bei kundenbeschränkten Titeln, etwa Aktien mit niedriger Einstandsbasis oder Held-to-Maturity-Papieren, darf der beschränkte Teil als nichtdiskretionär, auch un-managed oder un-supervised, ausklammern werden. Der übrige Teil bleibt im Composite, wenn er die Strategie noch repräsentiert, und unterliegt allen Berechnungs- und Konstruktionspflichten.
- Änderungen an Composites dürfen nicht rückwirkend angewandt werden. Datum und Art einer Neudefinition sind offenzulegen. Strategieänderungen führen in der Regel zu einem neuen Composite, dessen Track Record erst beginnt, wenn Portfolios der neuen Definition hinzukommen. Bleibt das Anlageziel gleich und ändert sich nur der Prozess, entsteht kein neues Composite. Im Beispiel bleibt das quantitative Modell, und ein fundamentaler Portfolio-Manager wird nur als zusätzliche Schicht ergänzt.
- Ein Portfolio muss in jedem Composite stehen, dessen Kriterien es erfüllt, und kann deshalb in mehr als einem Composite sein. Erfüllt es All-Cap-Equity und Large-Cap-Equity, muss es in beide.
- Composites dürfen im Allgemeinen nicht allein nach dem Auflagedatum gebildet werden. Der Text nennt als sehr spezifische Ausnahmen Venture-Capital-Composites, After-Tax-Composites und Municipal-Bond-Composites.
- Allein die Rechtsstruktur, etwa Limited Partnerships und getrennt verwaltete Konten in öffentlich gehandelten Aktien derselben Strategie, rechtfertigt keine getrennten Composites. Führen die Rechtsstrukturen zu unterschiedlichen Ergebnissen, trennt der Manager sie.
- Änderungen in der Organisation einer Firma dürfen historische Composite-Ergebnisse nicht verändern.
- Änderungen von Anlagestil oder Personal sind kein gültiger Grund, die Firma neu zu definieren, es sei denn, sie tritt dadurch gegenüber der Öffentlichkeit wesentlich anders auf. Eine bloße Namensänderung genügt nicht, die Firma neu zu definieren und den Performance-Record neu zu starten. Wird die Firma neu definiert, sind Datum und Grund offenzulegen.
- In manchen Fällen ändert sich die Firmendefinition, ohne dass die Performancehistorie verloren geht. Der Text verweist dafür auf das Guidance Statement on Performance Record Portability.
- Die Firmendefinition darf nicht die Composite-Definition ersetzen, etwa indem die Firma so eng gefasst wird, dass sie nur ein Produkt umfasst. Die GIPS sind firmenweit anzuwenden. Empfohlen wird die breiteste, sinnvollste Definition, einschließlich aller geografischen Büros unter derselben Marke, unabhängig vom Namen der einzelnen Gesellschaft.
- Weder die Auslagerung von Buchführung oder Performancemessung an Dritte noch inkompatible Systeme sind ein gültiger Grund, Assets aus der Firmendefinition auszuschließen. Compliance kann nicht nur für die Assets beansprucht werden, die auf kompatiblen Systemen gemessen werden.
- Alle tatsächlichen, gebührenpflichtigen, diskretionären Portfolios müssen in mindestens einem Composite enthalten sein. Die gesamten Firm-Assets sind die Summe der Marktwerte aller diskretionären und nichtdiskretionären Assets unter Verwaltung innerhalb der definierten Firma, gebührenpflichtig und gebührenfrei, einschließlich Assets, die außerhalb, etwa von Subadvisors, verwaltet werden und über die die Firma Ermessen hat.
- Kann die Firma den Subadvisor einsetzen oder entlassen, muss sie dessen Performance für die von ihr zugewiesenen Assets als eigene Historie ausweisen und diese Assets in die Firm-Assets einbeziehen. Sie darf nur den Record dieser zugewiesenen Assets übernehmen. Ohne Ermessen über die Auswahl darf sie die Performance des Subadvisors nicht in ihre Historie aufnehmen. Ab dem 1. Januar 2006 sind Einsatz und Zeiträume eines Subadvisors offenzulegen.
- Assets, auf die die Standards nicht anwendbar sind, darunter Anlagevehikel auf Kosten- oder Buchwertbasis statt Marktwerten, bleiben bei der Compliance außen vor und zählen nicht zu den Firm-Assets. Geldmarktfonds, Certificates of Deposit und andere Cash-Substitute zählen, weil ein Marktwert bestimmbar ist.
- Stellt eine Firma einen Carve-out nach dem 1. Januar 2010 ein, den sie zuvor mit Cash-Allokation geführt hat, weil sie danach keine Methode zur Erfassung der Cash-Position anwendet, muss der vergangene Performance-Record in denselben Composites unverändert bleiben.
- Doppelte Zählung stellt die Assets nicht fair dar. Im Beispiel eines Europaanleihenfonds mit Nettovermögen 20, eines Länderfonds mit 30 und eines Privatportfolios mit 10, das nur in diese beiden Fonds investiert, hat das Composite drei Portfolios und Nettoassets von 50. Ohne weitere Assets betragen die Firm-Assets 50.
- War eine Abteilung schon als eigene Firma compliant, ohne die Mutter in dieser Definition, kann der Compliance-Anspruch nach einem Buy-out fortbestehen, wenn sie eine eigenständige Geschäftseinheit bleibt. Waren Abteilung und Mutter zuvor eine gemeinsame Firmendefinition, hat sich die Definition geändert und der Compliance-Anspruch ist neu zu prüfen. Wesentliche Ereignisse, die den Performance-Record verständlich machen, sind gegebenenfalls offenzulegen.
- Performance ist der Record der Firma, nicht der einzelnen Person.
- Änderungen in der Organisation dürfen die historischen Composite-Ergebnisse nicht verändern.
- Ein Composite muss alle Konten enthalten, die ein Mitglied der Firma verwaltet hat, auch wenn die für die früheren Ergebnisse verantwortliche Person die Firma verlassen hat.
- Portfolios, die Mitglieder der Firma verwaltet haben, bevor sie zur Firma kamen, dürfen nicht enthalten sein, außer die Voraussetzungen von Provision 5.A.4 sind erfüllt.
- Sind alle Portabilitätsvoraussetzungen erfüllt und gehört die übernommene Firma zur Definition der neuen Firma, muss deren historische Performance verwendet werden; sie wegzulassen wäre Cherry-Picking und widerspräche der fairen Darstellung der GIPS.
- Verknüpft werden darf nur die vollständige Composite-Historie der alten Firma einschließlich aller Portfolios, nicht ein nur aus den Portfolios neu gebauter Record, die zur neuen Firma wechseln; die Firma muss alle Unterlagen haben, die diese Historie belegen.
- Ein surviving Composite ist das Composite, das die Kontinuität von Anlagestrategie, Prozess und Personal abbildet; Personal und Entscheidungsprozess müssen in der neuen Firma intakt und unabhängig bleiben.
- Die Performancehistorie des surviving Composite darf dargestellt und mit der laufenden Performance des verschmolzenen Composites verknüpft werden.
- Sind die Composites C und D zu CD verbunden und ist C das surviving Composite, gehen die Assets von D in CD ein, die Performancehistorie von D wird nicht verknüpft und soll auf Anfrage als Supplemental Information verfügbar sein.
- Behält keines der beiden Composites alle Elemente der Kontinuität, hat keine Verschmelzung der Composites stattgefunden, keine der historischen Reihen darf mit dem laufenden Record verknüpft werden, und beide sollen als Supplemental Information gezeigt werden.
- Ändert sich der Anlageprozess oder das Anlagepersonal, darf die historische Reihe des Managers nur als Supplemental Information gezeigt und nicht mit dem laufenden Record der Firma verknüpft werden.
- Survivorship Bias trifft das Backtesting von Mean-Reversion-Strategien überproportional, wie in Kapitel 3 besprochen.
- Aktien mit extremen Kursverläufen werden wahrscheinlich entweder übernommen, die Kurse liefen sehr hoch, oder gehen in Konkurs, die Kurse gehen auf null.
- Eine Mean-Reversion-Strategie leerverkauft die übernommenen Titel und kauft die konkursreifen und verliert in beiden Fällen.
- Diese Aktien fehlen in einer historischen Datenbank mit Survivorship Bias vollständig. Die Backtest-Performance wird dadurch künstlich aufgebläht.
- Tabelle 3.1 weist aus, welche Datenbank Survivorship Bias hat.
- Der Fokus auf Überzeugung als Erfolgstreiber spiegelt zum Teil die kognitiven Folgen von Survivorship Bias.
- In jeder Tradergruppe sind die Spitzenreiter der absoluten Rendite fast sicher hohe Risikonehmer. Die Kohorte der schlechtesten Trader enthält die hohen Risikonehmer ebenfalls, denn wenige sprengen ihre Bücher mit kleinen Einsätzen und Trades niedriger Überzeugung.
- Sucht man die erfolgreichen Market Wizards, identifiziert man gewöhnlich die, die das meiste Geld gemacht haben, und im Gespräch stellt sich im Allgemeinen heraus, dass sie bei mindestens einigen Trades alles gesetzt haben.
- Diese Rückschau führt leicht zu der Annahme, ein definierendes Element des Handelserfolgs seien höchste Zuversicht und Risikobereitschaft.
- Höchste Zuversicht erlaubt selten höchste Flexibilität.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Überlebensbereinigte historische Daten zu vernünftigen Preisen gibt es bei csidata.com, das eine Liste delisteter Aktien liefert. Weitere Anbieter sind kibot.com, tickdata.com und crsp.com.
- Eigene bereinigte Daten entstehen, indem jeden Tag die historischen Preise aller Aktien eines Index gespeichert werden.
- Fehlen solche Daten, lässt sich der Schaden begrenzen, indem nur etwa die jüngsten drei Jahre Historie gebacktestet werden.

## Regeln und Kriterien

- Die erste Frage an eine solche Strategie ist, ob die Aktiendatenbank frei von Survivorship Bias ist, also Aktien enthält, die seither delisted wurden.
- Erwähnt der Autor nicht ausdrücklich, dass die Daten delistete Aktien enthalten, ist von Survivorship Bias auszugehen, und die Rendite ist wahrscheinlich aufgebläht.
- Bei einem reinen Long-Modell ist zu prüfen, ob die Daten frei von Survivorship Bias sind.
- Deshalb wird der Stop-Loss größer gewählt als der maximale Intraday-Drawdown des Backtests.
- Nach 5.A.4 muss die Performancehistorie der früheren Firma verknüpft oder als Historie der neuen Firma verwendet werden, wenn im Wesentlichen alle Anlageentscheider, also Research, Portfoliomanager und anderes relevantes Personal, in der neuen Firma beschäftigt sind, Personal und Entscheidungsprozess dort intakt und unabhängig bleiben und Unterlagen die ausgewiesene Performance belegen.
- Die neue Firma muss offenlegen, dass die Performanceergebnisse der früheren Firma mit dem Performance-Record der neuen Firma verknüpft sind.
- Tritt eine Firma einer bestehenden Firma bei, muss zusätzlich die Performance der Composites beider Firmen mit den laufenden Renditen verknüpft werden, wenn im Wesentlichen alle Assets aus dem Composite der früheren Firma übergehen.
- Sind nicht alle Voraussetzungen erfüllt, darf der frühere Performance-Record nicht mit dem laufenden Record der neuen Firma verknüpft werden; als Supplemental Information ist er zulässig, wenn er relevant ist und klar als Record der früheren Firma gekennzeichnet wird.
- Über die zulässige Portabilität entscheidet nicht die frühere Einhaltung der GIPS, sondern ob die übernehmende Firma die ursprüngliche Strategie des Composites mit allen fortbestehenden Faktoren weiterführt.
- Eine Performancehistorie kann nie selbst GIPS-konform werden; Compliance mit den Standards ist nur für die Firma als Ganzes möglich.
- Erfüllt der Manager alle Regeln der Portabilität und bringt er die stützenden Unterlagen in die neue Firma mit, darf diese daraus eine Composite-Historie aufbauen, die verwendet werden kann.
- Nicht portable Performance einer früheren Firma, die mit der laufenden Performance verknüpft ist, dürfen GIPS-konforme Firmen nicht ausweisen, außer ein aktueller oder potenzieller Kunde verlangt das ausdrücklich in einer Eins-zu-eins-Präsentation.
- Ob ein Portfolio wegen eines Significant Cash Flow aus dem Composite genommen wird, darf nicht nachträglich neu entschieden werden, sobald erkennbar ist, ob der Cashflow der Performance genutzt oder geschadet hat.
- Bei einer günstig kaufenden Strategie mit starker veröffentlichter Performance ist zu fragen, ob sie auf biasfreien Daten getestet wurde; sonst sind die Ergebnisse skeptisch zu sehen. Eine Spielzeugstrategie steht in Beispiel 3.3.
- Bei niedrigem Kapital bleiben oft tägliche Daten mit Survivorship Bias, eine Nachrichtenquelle mit geringer Abdeckung oder Verzögerung und keine historische Nachrichten- oder Fundamentaldatenbank.
- Bei hohem Kapital werden hochfrequente historische Daten ohne Survivorship Bias, eine Echtzeit-Nachrichtenquelle mit hoher Abdeckung sowie biasfreie historische Nachrichten- und Fundamentaldaten erschwinglich.
- Ein Rücktest muss Token berücksichtigen, die von der Börse genommen wurden, und Token, die abverkauft wurden.
- Bei Copy-Tradern ist zu fragen, ob sie die letzten zwei Bärenmärkte durchlaufen haben oder das Konto erst kürzlich eröffnet haben und die größeren kurzfristigen Gewinne daher kommen, dass sie mehr riskieren.
- Beim Test in verschiedenen Märkten ist einzurechnen, dass Tokens delisted oder abverkauft werden können.
- Ein Filter kann das berücksichtigen, indem zum Beispiel nur Large Caps gehandelt werden.

## Risiken und Grenzen

- Survivorship Bias ist die erste der sieben Sünden des quantitativen Investierens bei Luo et al. 2014, und die meisten in Zeitschriften veröffentlichten Arbeiten begehen solche Grundfehler routinemäßig.
- Der Bias ist für mean-revertierende Long-only-Aktienstrategien gefährlicher als für mean-revertierende Long-Short- oder Short-only-Strategien.
- Er bläht den Backtest einer Long-only-Strategie auf, die erst tief kauft und dann hoch verkauft, und er drückt den Backtest einer Short-only-Strategie, die erst hoch verkauft und dann tief kauft. Aktien, die auf null fielen, hätten short sehr gut abgeschnitten, fehlen in den verzerrten Daten aber.
- Bei mean-revertierenden Long-Short-Strategien haben die beiden Effekte entgegengesetzte Vorzeichen. Die Aufblähung der Long-Seite überwiegt meist die Abwertung der Short-Seite, sodass die Gefahr kleiner, aber nicht beseitigt ist.
- Für Momentum-Modelle ist der Bias weniger gefährlich. Der profitable Short-Momentum-Trade fehlt in den verzerrten Daten tendenziell, und die Backtest-Rendite wird dadurch gedrückt.
- Die Aktienmodelle in diesem Buch nutzen Daten mit Survivorship Bias, weil Daten ohne diesen Bias umständlicher und teurer zusammenzustellen sind.
- Die Hoffnung ist, dass die Ergebnisse zumindest für das letzte Jahr oder die letzten zwei nicht zu unrealistisch sind.
- Ein Neu-Backtest auf biasfreien Daten muss beachten, dass der gewählte Index, typischerweise der S&P 500, seine Zusammensetzung über die Historie ändert; nötig ist eine Datenbank der historischen täglichen Indexzusammensetzungen.
- Das im Buy-on-Gap-Backtest verwendete Universum ist der S&P 500, aber eines mit Survivorship Bias.
- Survivorship Bias gehört zu den Backtest-Fallstricken, die Live-Handelsergebnisse deutlich von den Backtests abweichen lassen.
- Survivorship Bias ist für mean-revertierende Long-only-Aktienstrategien gefährlicher als für Long-Short oder Short-only: er bläht den Long-only-Backtest, der tief kauft und hoch verkauft, und drückt den Short-only-Backtest, weil die auf null gelaufenen Titel fehlen.
- Bei mean-revertierenden Long-Short-Strategien wirken die Effekte entgegengesetzt, die Aufblähung der Long-Seite überwiegt aber meist die Drückung der Short-Seite, die Gefahr ist kleiner, aber nicht beseitigt.
- Die Aktien-Backtests dieses Kapitels verwenden Daten mit Survivorship Bias, weil biasfreie Daten umständlicher und teurer zu beschaffen sind.
- Ein Nachbau auf biasfreien Daten muss die wechselnde Zusammensetzung des Index abbilden, typisch des S&P 500, und braucht die historischen täglichen Indexzusammensetzungen.
- Die historische Prämienmethode unterstellt zusätzlich, dass die Risikoprämien der Anleger sich über die Zeit nicht geändert haben und das durchschnittliche Risiko der Marktanlage stabil blieb. Diese Annahme hält Damodaran für schwer haltbar. Der Ausweg über einen kürzeren Zeitraum scheitert an den dann unannehmbar hohen Standardfehlern.
- Ein Backtest auf solchen Daten kann die historische Performance aufblähen und ist besonders gefährlich bei Value-Strategien, die billige Aktien kaufen.
- Manche Aktien waren billig, weil die Insolvenz nahte; zählt der Backtest nur die sehr billigen Titel, die überlebten und vielleicht gediehen, und lässt die später delisteten aus, fällt er viel besser aus, als ein Händler damals erlitten hätte.
- Der Bias bläht vor allem die frühe Periode auf, weil weiter zurück mehr Aktien fehlen; eine Long-only-Strategie sieht dort besser aus als die damalige tatsächliche P&L.
- Daten ohne Survivorship Bias sind viel teurer als Daten mit diesem Bias, und mit Bias kann das Backtest-Ergebnis unzuverlässig sein.
- Ob die Historie frei von Survivorship Bias ist, kann wichtiger sein als ihre Frequenz.
- Datenbanken ohne Survivorship Bias sind teuer und für ein Start-up oft unerschwinglich.
- Ein Ausweg ist, selbst Point-in-Time-Daten zu sammeln: täglich die Preise aller Aktien des eigenen Universums speichern. Daraus wird eine für spätere Backtests von Survivorship Bias freie Datenbank.
- Ein anderer Ausweg ist, Strategien auf jüngeren Daten zu testen, damit das Ergebnis nicht durch zu viele fehlende Titel verzerrt wird.
- Survivorship Bias in den für den Backtest genutzten Daten bläht die historische Performance auf.
- Im Backtest der Ein-Tages-Umkehr wird Survivorship Bias beiseitegelegt, weil solche Daten teuer sind. Die gewonnenen Performanceschätzungen sind Obergrenzen der tatsächlichen Performance der Strategie.

## Beispiele

- Im Extremfall kauft das Modell die eine Aktie, die am Vortag am stärksten gefallen ist, und hält sie für immer. Live läuft das meist schlecht, weil das Unternehmen oft in die Insolvenz geht und die Position zu 100 Prozent verloren ist.
- Enthält die Historie nur Aktien, die bis heute überlebt haben, kann der Backtest ausgezeichnet aussehen: Gekauft wurde eine stark geschlagene Aktie, die danach überlebte, obwohl dieses Überleben im Live-Handel nicht vorhersehbar war.
- Eine einfache Buy-low-sell-high-Strategie kauft zu Jahresbeginn die zehn am niedrigsten bepreisten Aktien und hält sie ein Jahr. Der Backtest für 2001 zeigt 388 Prozent Rendite.
- Enthält die Datenbank nur Aktien, die bis heute überlebt haben, wählt die Strategie wahrscheinlich genau die glücklichen Überlebenden, die Anfang 2001 sehr billig waren. Mit diesem Rückblick sind 388 Prozent erreichbar.
- Enthält die Datenbank delistete Aktien, wählt die Strategie wahrscheinlich diese Titel, mit einem Verlust von fast 100 Prozent. Dieser Verlust wäre die realisierte Rendite gewesen, hätte man die Strategie 2001 gehandelt. Die 388 Prozent sind eine aufgeblähte Backtest-Rendite, die sich nie realisieren lässt.
- Kauft ein Modell die Aktie mit dem größten Vortagesverlust und hält sie für immer, führt das live oft in den Bankrott und zu 100 Prozent Verlust; ohne delistete Titel kauft der Backtest nur spätere Überlebende und kann exzellent aussehen, obwohl das Überleben live nicht vorhersehbar war.
- Eine Strategie, die zu Jahresbeginn die 10 billigsten Aktien kauft und ein Jahr hält, zeigt für 2001 einen Backtest von 388 Prozent; ohne delistete Titel sind das die glücklichen Überlebenden, mit ihnen entstünde fast 100 Prozent Verlust, und die 388 Prozent sind nie realisierbar.
- Empfiehlt das Schema Aktien mit sehr negativen Gewinnen, weil sie am ehesten von einer Wende profitieren, gehen manche dieser Firmen pleite, und wer sie weglässt, überzeichnet die Rendite der Strategie.
- Im Kurs-Gewinn-Portfoliotest 1988 bis 1992 wurde Aktien, die pleitegingen oder delisted wurden, eine Rendite von minus 100 Prozent zugewiesen.
- Die Spielstrategie kauft aus den 1.000 größten Aktien nach Marktkapitalisierung die 10 mit dem niedrigsten Schluss zum Jahresanfang und hält sie ein Jahr mit gleichem Startkapital.
- Die abgedruckte Auswahl ohne Survivorship Bias zum 2. Januar 2001 nennt ETYS zu 0,2188, MDM zu 0,3125, INTW zu 0,4063, FDHG zu 0,5, OGNC zu 0,6875, MPLX zu 0,7188, GTS zu 0,75, BUYX zu 0,75 und PSIX zu 0,75. Alle außer MDM wurden bis zum 2. Januar 2002 delisted. Die Terminalpreise, der letzte Kurs an oder vor diesem Tag, sind ETYS 0,125, MDM 0,49, INTW 0,11, FDHG 0,33, OGNC 0,2, MPLX 0,8, GTS 0,35, BUYX 0,17 und PSIX 0,2188. Die Portfoliorendite beträgt minus 42 Prozent.
- Dieselbe Regel auf einer Datenbank, die alle in dem Jahr delisteten Titel auslässt, wählt MDM von 0,3125 auf 0,49, ENGA von 0,8438 auf 0,44, NEOF von 0,875 auf 27,9, ENP von 0,875 auf 0,05, MVL von 0,9583 auf 2,5, URBN von 1,0156 auf 3,0688, FNV von 1,0625 auf 0,81, APT von 1,125 auf 0,88, FLIR von 1,2813 auf 9,475 und RAZF von 1,3438 auf 0,25. Die Portfoliorendite beträgt 388 Prozent.
- Minus 42 Prozent ist die Rendite, die ein Händler mit dieser Strategie erlebt hätte. 388 Prozent sind eine wegen des Survivorship Bias fiktive Rendite.
- Die Mitgliederliste des S&P 500 wechselt ständig. Die im Beispiel gespeicherte Liste ist die vom 21. November 2007. Eine später geladene Liste unterscheidet sich davon.
- Dieselben Copy-Trader, die vor dem Terra-Crash an der Spitze der Plattform gestanden hätten, zeigen danach schlechte Gesamtergebnisse.

## Unterschiedliche Quellenpositionen

- Genauer senkt der Stop-Loss die Performance nur, solange die Preise mean-reverting bleiben, und verbessert sie, wenn ein Regimewechsel zum Trend einsetzt.
- Zufallsportfolios aus einer Monte-Carlo-Simulation unter den Mandatsrestriktionen haben dieses Survivorship-Problem nicht, ebenso wenig eine Verzerrung durch die Konstruktion der Wettbewerber.
- Finance.yahoo.com ist gratis, split- und dividendenbereinigt und hat Survivorship Bias. Es lässt sich nur ein Symbol auf einmal laden.
- HQuotes.com ist günstig, liefert dieselben Daten wie finance.yahoo.com, kann mehrere Symbole laden, hat Survivorship Bias und ist split-, aber nicht dividendenbereinigt.
- CSIdata.com ist günstig, Quelle der historischen Daten von Yahoo! und Google, kann mehrere Symbole laden und hat Survivorship Bias.
- TrackData.com ist günstig, split- und dividendenbereinigt, kann mehrere Symbole laden, bietet Fundamentaldaten und hat Survivorship Bias.
- CRSP.com ist frei von Survivorship Bias, aber teuer und wird nur einmal im Monat aktualisiert.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 172–191 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-010-p172-p191|S. 172–191]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 187–206 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-014-p187-p206|S. 187–206]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 1–13 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-001-p001-p013|S. 1–13]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 14–33 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-002-p014-p033|S. 14–33]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 180–199 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-014-p180-p199|S. 180–199]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 58–77 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-004-p058-p077|S. 58–77]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 77–96 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-005-p077-p096|S. 77–96]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 191–210 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-010-p172-p191|S. 172–191]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 58–77 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-004-p058-p077|S. 58–77]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 248–267 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-014-p248-p267|S. 248–267]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 305–324 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-017-p305-p324|S. 305–324]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 324–343 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-018-p324-p343|S. 324–343]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 343–362 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-019-p343-p362|S. 343–362]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 362–381 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-020-p362-p381|S. 362–381]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 50–52 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-004-p050-p052|S. 50–52]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 53–72 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-005-p053-p072|S. 53–72]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 72–90 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-006-p072-p090|S. 72–90]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- Trading Psychology 2_0 -- Brett N_ Steenbarger -- 2015 -- 80b6bbb23f92ae593b7e670d90b3bdf3 -- Anna’s Archive.pdf, S. 40–59 → [[Trading/Pilot/blocks/trading-psychology-2/trading-psychology-2-block-003-p040-p059|S. 40–59]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 20–39 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-002-p020-p039|S. 20–39]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 191–210 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-011-p191-p210|S. 191–210]]

## Verwandte Themen
