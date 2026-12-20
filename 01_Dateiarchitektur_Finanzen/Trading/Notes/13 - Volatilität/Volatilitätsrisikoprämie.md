---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/13 - Volatilität/13 - Volatilität|13 - Volatilität]]"
weitere_hauptthemen: []
unterthema: "Optionsvolatilität"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Volatilitätsrisikoprämie


## Kurzdefinition


## Kernaussagen

- Die implizite Volatilität einer Anlagerendite liegt erfahrungsgemäß über der Volatilität aus einem GARCH-artigen Modell.
- Als Gründe nennt der Text eine Risikoprämie für Volatilität oder die Art, wie Tagesrenditen berechnet werden.
- Ein bekanntes Beispiel für Risikoprämien ist neben der Aktienrisikoprämie der Verkauf von Aktienvolatilität auf lange Sicht.
- Risikoprämien im Makro gelten für Währungen, Aktien, Festzins, Rohstoffe und weitere Strategien wie Volatilität und Kreditrisiko.
- Viele diskretionäre Makrostrategien, darunter Foreign-Exchange-Carry und der Verkauf von Volatilität, haben Risikoprämien eingebettet.
- Risk-Parity-Portfolios wurden um den Verkauf der Volatilitätsprämie ergänzt, neben Foreign-Exchange-Carry.
- Währungs-Carry ist in vieler Hinsicht wie short Volatilität und long Risikoassets, weil die Korrelation zu Risikoassets hoch ist, und läuft in Abverkäufen schlecht.
- Die Prämie ist die Vergütung für das Risiko möglichen Verlusts jenseits des Markt-Beta.
- Vorteile sind liquide und skalierbare Strategien, leicht identifizierbare Risiken, zusätzliche Überschussrendite mit positiver erwarteter Sharpe und eine einfache Systematisierung.
- Der Nachteil sind große Drawdowns; seit die Strategien voller sind, ist wahrscheinlich größeres Tail Risk vorhanden, das Backtests nicht erfassen.
- Komponenten systematisierter Modelle haben solche Risikoprämien eingebettet.
- Wer eine Option kauft, zahlt implizit die implizite Volatilität, die meist über der realisierten Volatilität liegt.
- Variance Swaps werden mit der realisierten Volatilität bepreist und geben dem Käufer unter den meisten Marktbedingungen etwas mehr Edge als der Kauf der impliziten Volatilität über Optionen.
- Sie sind OTC, verlangen Margin und sichern wie ein Long-VIX ein Long-Aktienportfolio ab. Beim Auflösen eines Gewinns nehmen Händler einen sehr großzügigen Spread, besonders wenn der Trade zugunsten des Anlegers läuft.
- Unter normalen Bedingungen scheint die implizite Volatilität zu hoch. Käufer zahlen die Extra-Prämie für die seltenen Fälle, in denen sie dramatisch zu tief liegt und die Volatilität explodiert.
- Ein vernünftiger Versicherungskäufer weiß, dass der Preis fast sicher über dem Wert liegt, sonst hätte der Versicherer keinen Gewinnerwartungswert, und zahlt ihn für den seltenen Schadenfall.
- Der Verkäufer, etwa ein Market Maker, kann die Kosten der Replikation durch dynamisches Hedging an den Kunden weitergeben.
- Schwächen des Modells, aus dem die implizite Volatilität stammt, können die aufgeblähten Preise zusätzlich tragen.
- Am S&P 500 von 2002 bis 2010 lag die implizite über weite Strecken um bis zu 10 Prozentpunkte über der später realisierten Volatilität.
- 2008 war die Ausnahme: einmal lag die Dreimonatsimplizite um fast 50 Prozentpunkte zu tief, einmal um 20 Prozentpunkte zu hoch.
- Am 8. September 2008 standen 72 Prozent künftige Volatilität gegen 22 Prozent implizite, am 20. November 2008 standen 45 gegen 65 Prozent.
- Was den VIX treibt, ist möglicherweise nicht die Erwartung der künftigen realisierten Volatilität, sondern der Wunsch, in einem fallenden Aktienmarkt Schutz zu kaufen. Mehr Hedger kommen in den Markt und zahlen oft höhere Preise für schützende Optionen, ohne die realisierte Volatilität zu berücksichtigen. Sie werden von der Furcht vor weiteren Rückgängen getrieben.
- Deshalb wird der VIX manchmal Fear Index genannt.
- Die Daten stützen keine verlässliche Vorhersage der realisierten Volatilität durch den VIX. Die Korrelation zwischen der täglichen VIX-Änderung und der Änderung der realisierten Volatilität über die nächsten gegen die vorherigen 30 Tage beträgt plus 0,1561 und ist sehr klein und wahrscheinlich bedeutungslos.
- Die Varianzprämie ist die Tendenz, dass die implizite Volatilität von Indizes höher liegt als die anschließend realisierte Volatilität.
- Die Varianzprämie lässt sich als eigene Strategie handeln oder als Grundlage einer Relative-Value-Idee wie Dispersion Trading.
- Auch ohne Short-Volatilität muss der Effekt verstanden werden, einschließlich der Hürden, die Long-Volatilitätsstrategien nehmen müssen.
- Die Profitabilität von Long-Short-Portfolios auf Aktienvolatilität ist über die fünf Jahre vor dieser Auflage deutlich gesunken. Weitere Prognoseverbesserungen sind für einen Optionshändler inzwischen marginal. Wichtiger werden Lagen, in denen die Chancen günstig sind, auch wenn sich die Volatilität nicht genau messen und prognostizieren lässt.
- Die Black-Scholes-Merton-Implizite ist im Allgemeinen eine nach oben verzerrte Schätzung; Prognosen liegen nicht selten 30 Prozent unter der aktuellen Impliziten, und der umgekehrte Fall kommt praktisch nicht vor.
- Der Verkauf der Impliziten ist der Verkauf von Versicherung und trägt deshalb eine Risikoprämie; hinzu kommen nie beobachtete, aber vernünftige Ereignisse, die eine historische Prognose auslässt, und Market Maker, die ihre Quotes etwas zu hoch setzen und damit selbst Versicherung kaufen, besonders auf der Unterseite.
- Bakshi und Madan (2006) erwarten positive Spannen zwischen risikoneutraler und physischer Volatilität, wenn die Händler risikoavers sind und die physische Verteilung negativ schief und fettsschwänzig ist.
- Die Näherung mit U(W) proportional zu exp(−γ W) lautet (σ²_rn − σ²) / σ² ≈ −γ σ × Schiefe + (γ² / 2) σ² × (Kurtosis − 3).
- Von Januar 1990 bis Mai 2012 sinkt die durchschnittliche prozentuale Prämie mit dem VIX von 27,75 Prozent unter 20 über 19,78, 13,73 und 9,26 Prozent in den Zwischenbändern bis auf minus 11,52 Prozent bei VIX über 50, an 3.102, 1.925, 407, 111 und 56 Tagen.
- Für den S&P 500 beträgt der Durchschnitt der Prämie, gelesen als VIX minus rollierende 30-Tage-Schluss-zu-Schluss-Volatilität, 3,09; der VIX liegt fast immer darüber.
- Die falsche Folgerung aus der Prämie ist, dass der Verkauf der impliziten Volatilität immer Gewinn bringt; Kapitel 11 behandelt einzelne Fälle, in denen der Verkauf profitabel ist.
- Im Durchschnitt verdient ein Geschäft nicht, außer die implizite Volatilität wird über der realisierten verkauft oder unter der realisierten gekauft. Das ist der Punkt des Hedgings: Risiko mildern, damit diese Prognose verdienen kann.
- Wer Volatilität verkauft, erhält einen Teil der Prämie als Versicherungsprämie für Ereignisse, die noch nie eingetreten sind. Den schlimmsten Fall nicht am schlimmsten historischen Ereignis messen.
- Die Streuung der Handelsergebnisse um dieses Mittel lässt genug Geschäfte mit falscher Volatilitätsprognose gewinnen, dass manche Händler die Durchschnittsbedingung für falsch halten. Der Text hält das für einen Irrtum.
- Selbst eine richtig verkaufte Prämie wird von den Hedge-Kosten aufgezehrt. Short 1.000 Vega, verkauft zu 50 Prozent bei 40 Prozent tatsächlicher Volatilität, erwartete 10.000 Dollar vor Kosten, nach einer Spanne von 0,1 Dollar im Basiswert je nach Hedge-Frequenz im Mittel nur noch 9.791 bis 7.952 Dollar.
- Bei 10 Prozent fairer Volatilität und 1 Prozent Spanne muss die Short-Option bei täglichem Hedge zu mehr als 15,9 Prozent implizit verkauft werden, bevor nach kumuliertem Delta-Hedging Edge übrig bleibt. Besonders bei niedriger Volatilität und illiquiden Aktien.
- Ist man kurz am Geld, werden Flügel gekauft, um die verkaufte Prämie gegen Sprünge zu impfen. Ist man lang Volatilität, ist das Sprungexposure erwünscht, weil es zur gekauften Seite gehört.
- Die Prämie Vega mal implizite minus realisierte Volatilität wird nur im Mittel verdient. Einzelne Hedge-Pfade streuen weit darum, Gleichung 7.1.
- Wer teure implizite Volatilität verkauft und zur impliziten Volatilität hedgt, erhält je Zeitschritt den deterministischen Betrag ein halb mal (σi quadrat minus σr quadrat) mal S quadrat mal Gamma mal dt, Gleichung 7.15. Das geht auch ohne Volatilitätsprognose, wenn die einzige Meinung ist, dass die implizite Volatilität zu hoch ist.
- Der Gesamtbetrag, Gleichung 7.16, hängt über das Gamma vom Pfad ab. Drift, die den Kurs vom Strike entfernt, verkleinert die vereinnahmte Prämie.
- Sind implizite und realisierte Volatilität gleich, im Beispiel je 30 Prozent beim Kauf von 1.000 Dollar Vega, liegt der erwartete Gewinn nahe null. Die Streuung bleibt, im Zehnerbeispiel von minus 1.741 bis plus 1.984 Dollar.
- Diskretes Hedgen verhindert, dass die Differenz von impliziter und realisierter Volatilität sauber vereinnahmt wird. Unendlich häufiges Hedgen würde die Streuung beseitigen und unendliche Handelskosten erzeugen.
- In Kapitel 4 liegt die prognostizierte Volatilität im Allgemeinen unter der impliziten. Ein Teil des Grunds ist, dass der Verkauf impliziter Volatilität eine Versicherung gegen Ereignisse verkauft, die noch nie eingetreten sind.
- Dieselbe Versicherungslage gilt, wenn in einen beliebigen mean-reverting Wert hineinskaliert wird. Das Aufstocken muss gestoppt werden können, auch wenn der Trade besser aussieht als je zuvor.
- Der Verkauf aus dem Geld liegender Index-Puts ist laut Bakshi und Kapadia (2003), Coval und Shumway (2001), Bondarenko (2003) und den Karrieren guter Trader langfristig beständig profitabel. Zwei Edge-Quellen sind die Prämie der impliziten Volatilität und der langfristige Aufwärtsdrift der Aktienmärkte (Dimson, Marsh und Staunton 2002). Vorsichtig und in passender Größe ist der Trade sinnvoll, er hat aber positiven Erwartungswert und extremes Abwärtsrisiko.
- Verlustaversion ist wahrscheinlich der wichtigste psychologische Grund für das Fortbestehen der Prämie der impliziten Volatilität. Stützende Evidenz gibt Low (2004).
- Nassim Taleb (2004) sieht in der Bevorzugung kurzfristiger Gewinne die Grundlage dafür, dass die meisten Trader Short-Gamma-Positionen vorziehen. Sie ziehen die mögliche Illusion stetiger Gewinne Long-Gamma-Positionen vor, die einen höheren positiven Erwartungswert haben, aber stetig Geld verlieren, bevor ein spektakulärer Gewinn kommt.
- Short-Volatilitäts-Trades lassen sich dagegen verteidigen, vernünftig bewertbar zu sein. Der psychologische Bias bleibt trotzdem sehr mächtig: eine Long-Volatilitäts-Position, die jeden Tag Geld verliert, ist schwer zu halten, auch wenn der Trade am Ende profitabel wird.
- Käufer weit aus dem Geld liegender Optionen verlieren im Allgemeinen Geld, gezeigt von Bakshi und Kapadia (2003), Coval und Shumway (2001), Bondarenko (2003) sowie Hodges, Tompkins und Ziemba (2003). Im Einzelfall übertrumpft eine Geschichte, etwa der Krach von 1987, finanzielle Black Swans oder der Hindenburg Omen, die statistische Analyse.
- Long-Volatilitäts-Positionen verlieren an den meisten Tagen Geld, auch wenn sie sich am Ende als profitabel erweisen.
- Trades meiden, bei denen man absolut richtig liegen muss, um zu gewinnen.
- Die größte Quelle von Beta im Volatilitätshandel ist die Varianzprämie. Beta ist dabei die Rendite aus dem Eingehen eines Risikos, die steigende Flut, die alle Boote hebt.
- Indexvolatilität ist ein Fall, in dem man fast immer short sein will.
- Dass die implizite Volatilität im Allgemeinen höher ist als die realisierte, bedeutet nicht, dass Short-Volatilität immer eine gute Idee ist.
- Die allgemeine Idee, Indexvolatilität zu verkaufen, ist gegenüber der genauen Wahl der Handelsstrategie ziemlich robust.
- Die Volatilitätsprämie ist proportional größer, wenn die implizite Volatilität niedrig ist.
- Einfache Abwandlungen erlauben eine ansehnliche Rendite bei zugleich geringerer Volatilität.
- Der Verkauf von Optionen läuft in stabilen oder fallenden VIX-Umgebungen besser.
- Die Varianzprämie scheint weitgehend ein Indexeffekt zu sein.
- Die Ergebnisse des Verkaufs von Optionen auf Einzelaktien sind nicht eindeutig; dieselbe anhaltende Varianzprämie scheint es in diesem Fall nicht zu geben.
- Tabelle 11.1 zeigt die Ergebnisse des Verkaufs von 30-Delta-Strangles im zweiten Verfall, delta-gehedgt, auf die meisten Bestandteile des Dow Jones Industrial Average von 2002 bis 2010.
- Es wäre lohnend, die Aktien nach den Fundamentalfaktoren zu trennen, die laut Kapitel 4 die künftige Volatilität beeinflussen; die Dow-Bestandteile unterscheiden sich dafür aber wahrscheinlich nicht genug, um einen signifikanten Effekt zu sehen.
- Ein Großteil der Varianzprämie stammt aus dem Verkauf aus dem Geld liegender Puts, die zu Volatilitäten handeln, die deutlich über dem Niveau am Geld liegen.
- Indizes haben typischerweise einen deutlich steileren impliziten Volatilitätsskew als Einzelaktien, teilweise ebenfalls infolge eines Korrelationseffekts.
- Durch den Verkauf von Indexvolatilität und den Kauf von Komponentenvolatilität lässt sich effektiv eine Short-Korrelationsposition aufbauen; diese Strategie heißt Dispersion Trading.
- Viele Studien zeigen, dass Dispersion Trading profitabel ist, mit Sharpe Ratios vergleichbar denen, die hier für den Verkauf von Strangles ausgewiesen werden (Driessen, Maenhout und Vilkov 2009).
- Der Skew Swap ist ein modellfreier Schiefe-Kontrakt, dessen Auszahlung der Differenz zwischen realisierter Schiefe und impliziter Schiefe entspricht.
- Kozhan, Neuberger und Schneider (2011) untersuchten die Profitabilität des Verkaufs von Skew Swaps.
- Vor den gezeigten Ergebnissen wäre theoretisch nicht offensichtlich, ob der Kauf oder der Verkauf von Optionen die profitablere Strategie ist.
- Optionsverkäufer stellen Versicherung bereit und sollten dafür entschädigt werden.
- Der Optionsverkauf erzeugt Renditen mit deutlich negativer Schiefe und Exzess-Kurtosis.
- Bei S&P-500-Optionen von 1996 bis 2009 geht etwa die Hälfte der Überschussrendite aus dem Verkauf aus dem Geld liegender Puts auf die Korrelation zwischen Renditen und Volatilität zurück, also auf die realisierte Schiefe.
- Ein Kontrakt, der sich ähnlich wie Variance Swaps aus einem Portfolio von Vanilla-Optionen replizieren lässt, ermöglicht es, die in der impliziten Schiefe enthaltene Risikoprämie zu untersuchen, ohne die Fehlspezifikation eines bestimmten Optionspreismodells berücksichtigen zu müssen.
- Die gezeigte Evidenz spricht dafür, dass Verkäufer von Indexoptionen im Vorteil sind.
- Für die genaueren Gründe sind drei Fälle zu trennen: die Varianzprämie am Geld, die Varianzprämie aus dem Geld liegender Puts und die Varianzprämie aus dem Geld liegender Calls.
- Short-Volatilität führt zu Verlusten zur selben Zeit, in der die Aktienmärkte verlieren, und das verlangt eine Entschädigung für die Short-Volatilität-Händler.
- Die Varianzprämie am Geld ist eine Entschädigung für systematisches Risiko.
- Carr und Wu (2009) zeigten, dass Aktien mit höheren Varianz-Betas höhere Varianzprämien hatten.
- Der Effekt ließ sich nicht über das Beta zur Bewegung des Basiswerts erklären, Varianz scheint daher ein eigener Risikofaktor zu sein, wobei es sich tatsächlich um eine Korrelationsprämie handeln kann.
- Bei der Varianzprämie aus dem Geld liegender Puts begünstigt die für den Abwärtsschutz verlangte Versicherungsprämie die Volatilitätsverkäufer.
- Aktionäre verkaufen Calls, um Ertrag zu erzeugen, und sind dabei preisunempfindlich; das drückt den Preis dieser Optionen.
- Anleger können wegen Agency-Effekten eine Präferenz für negative Schiefe entwickelt haben (Taleb 2004).
- Das Verlangen nach regelmäßigen Gewinnen und damit regelmäßigen Boni kann Fondsmanager und Hedgefonds-Händler dazu bringen, die normale Präferenz für Long Skewness umzukehren.
- Das Peso-Problem ist die Idee, dass die Renditen künftig schlecht ausfallen, weil seltene, schlimme Ereignisse in der Stichprobe nicht vorkamen.
- Die implizite Volatilität breiter Indizes ist im Allgemeinen zu hoch; das bedeutet nicht, stets short Indexoptionen zu sein, der Effekt ist aber real.
- Die implizite Indexvolatilität liegt im Allgemeinen über der realisierten Volatilität, und diese Prämie ist bei Einzelaktien nicht vorhanden.
- Die Prämie beruht wahrscheinlich auf einer Kombination aus Schiefe- und Korrelationsprämien.
- Es gibt mehrere behaviorale Erklärungen; der Effekt könnte auch ein Peso-Problem sein.
- Spekulanten überschätzen möglicherweise das Auftreten von Crashs.
- Als Analogie gleicht der Handel der Aktienvolatilität dem Stock-Picking, die Index-Varianzprämie dagegen der Tendenz, dass Aktienindizes über die Zeit steigen.
- Die implizite Volatilität des VIX liegt durchgehend über der anschließenden realisierten Volatilität; Barnea und Hogan (2012) finden an synthetischen Varianzswaps von Oktober 2006 bis November 2010 eine mittlere Prämie von 3,26 Prozent.
- Der größte Teil des Gewinns im Basishandel stammt aus der erwarteten Rollprämie, weil die Futures im erwarteten Tempo auf den Cash-Index zulaufen.
- Im Contango zahlt die Long-Seite in VXX diese Rollprämie über den täglichen Roll.
- Bei Apple ergaben eine mit 41 gebotene implizite Juli-Volatilität und eine Konsensprognose der realisierten Volatilität von 29 über drei Wochen einen Edge von 41 Prozent.
- Der normale Spread bei Apple lag bei etwa 20 bis 25 Prozent.
- Eine Lage, in der Directional Trader auf große Bewegungen setzen und Puts wie Calls hochbieten, kann leicht zu überteuerten Optionen führen.
- Gegenüber dem Gesamtmarkt ergaben ein VIX von 16,5 und eine Prognose von 12,6 Prozent einen Edge von 31 Prozent; dieser Spread lag etwas höher als üblich, aber nicht dramatisch.
- Man war hinreichend zuversichtlich, einen Edge im Spread zwischen impliziter und realisierter Volatilität zu haben, sowohl auf absolutem als auch auf relativem Niveau.
- Ein klarer Katalysator hatte diesen Spread verursacht und wurde nach eigener Einschätzung von den populären Medien übertrieben.
- Daraufhin wurde entschieden, die implizite Volatilität von Apple short zu gehen.
- Die Prämisse lautet, dass die implizite Volatilität über die Laufzeit der Option falsch ist und die durchschnittliche Volatilität zählt.
- Verkauf auf einem durchschnittlichen Niveau von etwa 41,6 Prozent, realisierte Close-to-Close-Volatilität von 30,1 Prozent und anfängliches Vega von etwa 1.900 Dollar ergeben eine erwartete Einnahme von 1.900 × (41,6 − 30,1) = 21.850 Dollar.
- Obwohl diese Rechnung 21.850 Dollar erwarten ließ, nennt der Text das Ergebnis tatsächlich unglücklich.

## Funktionsweise


## Voraussetzungen


## Anwendung im Trading

- Für den Verkauf verschiedener Straddles und Strangles auf QQQ von Januar 2000 bis April 2010 wurden die Second-Month-Optionen gewählt.
- Die Second-Month-Optionen dieser QQQ-Straddles und Strangles von Januar 2000 bis April 2010 wurden delta-gehedgt.
- Das Portfolio aus verkauften Straddles und Strangles auf QQQ, Second-Month-Optionen von Januar 2000 bis April 2010, wurde wöchentlich rebalanced.
- Für alle Strike-Wahlen der QQQ-Straddles und Strangles von Januar 2000 bis April 2010 ergaben sich breit ähnliche Ergebnisse, ob delta-gehedgt wurde oder nicht.
- Für diese QQQ-Beispiele wurde strategy-based Margining angenommen, das konservativer ist als das Portfolio-Margining, das die meisten Profis erhalten könnten.
- Das angenommene Anfangskapital für diese QQQ-Beispiele betrug 100.000 Dollar.
- Die Ergebnisse lassen sich etwas glätten, indem der 20-Delta-Strangle nur bei einem VIX unter 35 verkauft wird; Abbildung 11.6 zeigt das.
- Dieser Verkauf des 20-Delta-Strangle in den QQQ-Optionen der zweiten Fälligkeit nur bei einem VIX unter 35 erzielte eine annualisierte durchschnittliche Wochenrendite von 17,8 Prozent.
- Die Sharpe Ratio dieses Verkaufs des 20-Delta-Strangle nur bei einem VIX unter 35 betrug 1,30.
- Das Ergebnis, den 20-Delta-Strangle nur bei einem VIX unter 35 zu verkaufen, ist gegenüber dem gewählten VIX-Niveau und gegenüber dem Instrument, das die implizite Volatilität misst, ziemlich robust.
- Eine weitere Variante verkauft Optionen nur, wenn der VIX unter einem exponentiell gewichteten gleitenden Durchschnitt mit Decay-Faktor 0,95 liegt.
- Die Variante mit dem VIX unter seinem EWMA mit Decay-Faktor 0,95 schneidet deutlich besser ab; die Ergebnisse zeigt Abbildung 11.7.
- Der Verkauf des 20-Delta-Strangle im zweiten Verfall der QQQ-Optionen, wenn der VIX unter seinem gleitenden Durchschnitt liegt, erbrachte eine annualisierte durchschnittliche Wochenrendite von 21,8 Prozent, eine annualisierte Gesamtrendite von 69,8 Prozent, eine Sharpe Ratio von 1,68 und einen größten prozentualen Drawdown von 10,3 Prozent.
- Der Verkauf des 30-Delta-Risk-Reversal auf QQQ, also Put verkaufen, Call kaufen und delta-hedgen, wird in Abbildung 11.8 gezeigt.
- Die Prämie lässt sich durch den Verkauf von Straddles oder Strangles vereinnahmen.
- Diese Strategie funktioniert am besten, wenn die Gesamtvolatilität niedrig ist.
- Die Prämie lässt sich durch Short-Straddles oder Short-Strangles auf den VIX vereinnahmen, mit einem ähnlichen Chance-Risiko-Profil wie der Short der Aktienindex-Varianz aus Kapitel 11.
- One-by-Two-Put-Spreads verbinden die Varianzprämie mit dem Basiseffekt: sie sind short Varianz und direktional short, außer bei einem Abwärts-Spike des VIX, der besonders unwahrscheinlich ist, wenn die Futures niedrig und in Contango sind.
- Der Basis-Trade verlangt eine erwartete tägliche Konvergenz von mehr als 0,1 VIX-Punkten und wird fünf Tage gehalten.

## Regeln und Kriterien

- Jede Volatilitätsprognose wird um die übliche Spanne zwischen Impliziter und Prognose gekürzt, damit erkennbar ist, ob eine Option wirklich zu teuer ist; am S&P 500 ist 3,09 der entscheidende Durchschnitt dieser Prämie.

## Risiken und Grenzen

- Versicherer verdienen großteils an der Wiederanlage der Prämie; Optionshändler mit geliehenen Mitteln haben diese Wiederanlage nicht, und die Optionsprämie allein ist kein hinreichender Verkaufsgrund.
- Spannen sollten dort größer sein, wo die Optionsverkäufer risikoaverser sind, und sie sollten mit den höheren Momenten wachsen, weil jede Option allen Momenten der physischen Verteilung ausgesetzt ist.
- Schiefe und Kurtosis sind zu verrauscht, um damit subtil zu entscheiden, welcher Index reicher ist; die Theorie zeigt aber, welche großen künftigen Bewegungen der Optionsmarkt einpreist, die in der historischen Renditereihe fehlen.
- Das Modell erklärt nicht, dass die prozentuale Prämie bei hohem VIX enger wird und über 50 negativ ist; Mean Reversion bei hoher Volatilität oder eine Korrelation des Volatilitätsniveaus mit den höheren Momenten können dagegen arbeiten, und Sinclair hält das Modell für unvollständig, die Tabelle 4.3 aber für eindeutig.
- Die Drawdowns einer reinen Varianz-Verkaufsstrategie machen sie für eine Trading-Firma wegen der dort üblichen hohen Hebel wahrscheinlich ungeeignet.
- Für einen Hedgefonds ist sie wahrscheinlich ebenfalls ungeeignet, weil große Drawdowns zu Anteilrückgaben und Rechtsstreitigkeiten führen.
- Der größte prozentuale Drawdown des Verkaufs des 10-Delta-Strangle in den QQQ-Optionen der zweiten Fälligkeit betrug 20,6 Prozent.
- Die rohen Kennzahlen des Verkaufs nur bei einem VIX unter 35 wirken nicht stark verbessert.
- Der Gewinn-Verlust-Verlauf des Verkaufs nur bei einem VIX unter 35 ist deutlich glatter.
- Der Verkauf des 20-Delta-Strangle nur bei einem VIX unter 35 vermeidet die furchtbare Volatilität von 2008.
- Das Ergebnis des Moving-Average-Filters ist erheblich weniger robust als der Filter über das Niveau des VIX.
- Beim Filter, der Optionen nur verkauft, wenn der VIX unter seinem gleitenden Durchschnitt liegt, ist das Potenzial für Curve Fitting erheblich.
- Der Moving-Average-Filter übertrifft den Niveaufilter vor allem wegen der Ergebnisse vor 2004.
- Nach 2004 verdoppeln beide Strategien ihr Equity-Niveau.
- Die Turbulenz von 2008 lässt sich mit fast jeder Wahl des gleitenden Durchschnitts vergleichsweise einfach vermeiden.
- Der Umgang mit Phasen, in denen der VIX in einer Spanne oszilliert, etwa von 2000 bis 2003, ist nicht einfach.
- Dispersion Trading leidet in Marktturbulenzen, wenn die Korrelationen steigen, also in denselben Perioden, in denen der Verkauf von Indexvarianz leidet.
- Diese besondere Wahl des gleitenden Durchschnitts funktionierte gut im oszillierenden VIX-Regime; es ist nicht sicher, ob das allgemein gilt.

## Beispiele

- Am 3. August 2012 impliziert die SPY-Spanne bei physischer Volatilität 0,136, Schiefe −0,1, Kurtosis 3,6 und September-ATM-Impliziter 0,156 eine Risikoaversion von etwa 6,4; für EEM mit 0,186, −0,05, 3,5 und einer Markt-Impliziten von 0,225 läge die modellgerechte Implizite bei 0,221.
- Im April 2007 wurde die S&P-500-Prämie negativ, weil die 30-Tage-Schluss-zu-Schluss-Volatilität durch einen rückwärts schauenden Spike nach oben sprang.
- Coval und Shumway (2001) zeigten, dass der Verkauf von Straddles auf Aktienindizes eine Wochenrendite von 3 Prozent lieferte.
- Dieser Straddle-Verkauf hatte in der Studie von Coval und Shumway (2001) eine Sharpe Ratio von 1,2.
- Hodges et al. (2003) zeigten, dass der Kauf von Calls auf den S&P 500 und den FTSE 100 von 1985 bis 2002 unprofitabel war.
- Broadie, Chernov und Johannes (2009) zeigten, dass selbst die Einbeziehung des Crashs von 1987 den Kauf von Puts nicht profitabel machte.
- Die Abbildungen 11.2 bis 11.5 zeigen die Handelsgewinne aus dem Verkauf verschiedener Straddles und Strangles auf QQQ von Januar 2000 bis April 2010.
- Abbildung 11.2 zeigt die Gewinne aus dem Verkauf des 10-Delta-Strangle in den QQQ-Optionen der zweiten Fälligkeit.
- Dieser Verkauf des 10-Delta-Strangle erzielte eine annualisierte durchschnittliche Wochenrendite von 19,9 Prozent.
- Dieser Verkauf des 10-Delta-Strangle erzielte eine annualisierte Gesamtrendite von 41,6 Prozent.
- Die Sharpe Ratio dieses Verkaufs des 10-Delta-Strangle betrug 1,32.
- Bei der Prämie aus dem Geld liegender Calls werden die Renditen long Calls nach Ni (2009) sowie Hodges, Tompkins und Ziemba (2003) umso schlechter, je weiter aus dem Geld der Strike liegt, weil die schiefesuchende Nachfrage die Preise hebt.
- Ungehedgt betrug der mittlere Gewinn der Shorts 656 Dollar bei 53 Gewinnern und 29 Verlierern, der der Longs 1040 Dollar bei 22 Gewinnern und 20 Verlierern; mit S&P-500-Hedge waren es 539 Dollar bei 55 zu 27 und 908 Dollar bei 27 zu 15.
- Am 1. Juni 2011 kostete das Contango den Halter von VXX 0,05 Punkte am Tag, bei einem Front-Future von 17,9 und einem zweiten Future von 19,5.
- Der Kalender-Put-Spread auf den VIX brachte von 2009 bis Ende 2011 im Mittel 15,2 Prozent annualisiert, bei einer Sharpe Ratio von 1,2 und einem größten Drawdown von 18 Prozent.
- Die Shorts wurden zu einer durchschnittlichen impliziten Volatilität von 29 zurückgekauft.
- In sieben Tagen wurden 18.390 Dollar verdient, fast genau das erhoffte Ergebnis, statt die Position wie geplant bis zum Verfall zu halten.
- Der bis zum Verfall gehaltene Papiertrade endete am 20. Juli 2007 mit einem Gesamt-P/L von 6.718 Dollar und blieb ein solider Gewinner.

## Unterschiedliche Quellenpositionen

- Keines der Argumente für Kauf oder Verkauf ist an sich abwegig.
- Der Text nennt die untersuchte Stichprobe unrepräsentativ und die Ergebnisse bloßes Glück und wertet diese Lesart nicht als echte Erklärung, sondern nur als Rechtfertigung der Options-Käufer für ihre Strategie.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 134–153 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 400–419 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-022-p400-p419|S. 400–419]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 1–19 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-001-p001-p019|S. 1–19]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 131–143 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-011-p131-p143|S. 131–143]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 163–175 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-013-p163-p175|S. 163–175]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 199–218 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-016-p199-p218|S. 199–218]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 218–224 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-017-p218-p224|S. 218–224]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 225 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-018-p225-p225|S. 225]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 226 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-019-p226-p226|S. 226]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 227 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-020-p227-p227|S. 227]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 229 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-022-p229-p229|S. 229]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 230–231 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-023-p230-p231|S. 230–231]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 232 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-024-p232-p232|S. 232]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 233 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-025-p233-p233|S. 233]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 234 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-026-p234-p234|S. 234]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 235–242 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-027-p235-p242|S. 235–242]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 251 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-036-p251-p251|S. 251]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 253 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-038-p253-p253|S. 253]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 256–257 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-041-p256-p257|S. 256–257]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 258 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-042-p258-p258|S. 258]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 259–262 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-043-p259-p262|S. 259–262]]

## Verwandte Themen
