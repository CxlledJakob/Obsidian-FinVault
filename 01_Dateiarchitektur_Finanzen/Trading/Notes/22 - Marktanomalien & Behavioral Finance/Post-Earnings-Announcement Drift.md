---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/22 - Marktanomalien & Behavioral Finance/22 - Marktanomalien & Behavioral Finance|22 - Marktanomalien & Behavioral Finance]]"
weitere_hauptthemen: []
unterthema: "Renditeanomalien"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Post-Earnings-Announcement Drift


## Kurzdefinition

- Post-Earnings-Announcement Drift ist das Anhalten der Kursbewegung nach einer Gewinnmeldung in derselben Richtung.
- Unterreaktion auf eine Nachricht Z_t, gut oder schlecht, bedeutet E(r_{t+1} | Z_t = G) > E(r_{t+1} | Z_t = B): nach der ersten Kursreaktion ist die durchschnittliche Folgerendite nach guten Nachrichten höher als nach schlechten, der Effekt verteilt sich über die Zeit.

## Kernaussagen

- Von Gewinnmeldungen getriebenes Preismomentum dauerte früher mehrere Tage und hält inzwischen kaum bis zum Börsenschluss.
- Das betrifft vor allem das kürzerfristige nachrichtengetriebene Momentum, das im nächsten Kapitel behandelt wird.
- Die Wirkungsdauer von Momentum wird immer kürzer, je mehr Händler es aufgreifen.
- Als langsame Diffusion von Information verstanden, endet das Momentum früher, wenn mehr Händler die Information schneller und früher lernen.
- Die Haltedauer muss deshalb womöglich ständig verkürzt werden, ohne dass es dafür einen vorhersagbaren Zeitplan gibt.
- Der Effekt ist seit 1968 bekannt, Bernard und Thomas fassen ihn 1989, und er war nach dem Text noch 2011 nicht vollständig wegarbitriert, auch wenn die Dauer kürzer geworden sein kann.
- Die Strategie kauft zur Eröffnung, wenn die Rendite sehr positiv ist, und leerverkauft, wenn sie sehr negativ ist, und schließt am selben Tag.
- Sie braucht weder die Deutung der Meldung als gut oder schlecht noch den Vergleich mit den Analystenerwartungen; der Markt zeigt das über die Rendite.
- Overnight-Halten bringt keine zusätzlichen Gewinne, weil die Overnight-Renditen im Mittel negativ sind.
- Für ein Universum von S&P-500-Aktien beträgt die APR vom 3. Januar 2011 bis 24. April 2012 6,7 Prozent und die Sharpe Ratio 1,5.
- Die Rendite wird durch 30 geteilt, die maximale Zahl von Positionen an einem Tag in diesem Backtest; das enthält einen gewissen Look-ahead-Bias, der begrenzt bleibt, weil die tägliche Höchstzahl der Meldungen recht vorhersagbar ist.
- Weil die Strategie intraday ist, lässt sie sich mindestens vierfach hebeln, was eine annualisierte Durchschnittsrendite nahe 27 Prozent ergibt.
- Viele veröffentlichte Ergebnisse von vor zehn oder zwanzig Jahren zeigten, dass der Drift länger als einen Tag dauerte; das kann ein Beispiel dafür sein, dass die Dauer durch größere Bekanntheit kürzer geworden ist.
- Ob eine noch kürzere Haltedauer bessere Renditen bringt, bleibt zu testen.
- Ein rein technisches Modell derselben Art zieht aus Fusionen und Übernahmen eine APR von etwa 3 Prozent.
- Hafez fand entgegen der üblichen Annahme, dass der Kurs des Übernahmeziels nach der ersten Ankündigung stärker fällt als der des Käufers.
- Die Meldungszeiten für etwa ein Jahr lassen sich für ein durch allsyms gegebenes Universum von earnings.com holen; prevDate und todayDate stehen im Format yyyymmdd, und nur Meldungen nach dem vorigen Schluss und vor der heutigen Eröffnung werden als Auslöser gesetzt.
- Ist die Nachricht gut, läuft der Kurs nach der ersten positiven Reaktion weiter nach oben; ist sie schlecht, weiter nach unten. Die aktuelle Nachricht sagt auch spätere Renditen voraus, wenn sie schon veraltet ist.
- Handel nach der Bekanntgabe kann Gewinne erzielen und verletzt die halbstrenge Markteffizienz. In diesem Kapitel sind die Nachrichten Gewinnmeldungen; Unterreaktion auf andere Nachrichten wird zusätzlich besprochen.
- Ein naives Maß der Gewinnüberraschung ist das standardisierte unerwartete Ergebnis: Quartalsgewinn minus dem Gewinn desselben Quartals ein Jahr zuvor, skaliert mit der Standardabweichung der Unternehmensgewinne.
- Bernard (1992) wertet 84.792 Gewinnmeldungen US-Firmen von 1974 bis 1986 aus. Aktien mit positiver Überraschung haben schon vor der Meldung relativ hohe Renditen, und sie verdienen am Meldungstag positive Renditen, wenn ein Teil der Nachricht in den Kurs geht.
- Zusätzlich verdienen Aktien mit höherer Gewinnüberraschung auch nach der Meldung und nach der tatsächlichen Portfoliobildung höhere Renditen: über die 60 Handelstage nach der Bildung liegt das Dezil mit dem höchsten standardisierten unerwarteten Ergebnis kumuliert und risikoadjustiert 4,2 Prozent über dem Dezil mit dem niedrigsten.
- Veraltete Information, das standardisierte unerwartete Ergebnis oder die vergangene Ankündigungsrendite, hat Vorhersagekraft für künftige risikoadjustierte Renditen; Information über Gewinne geht nur langsam in die Kurse ein.
- Bernard und Thomas (1990) finden 1974 bis 1986 bei 2.626 Firmen Autokorrelationen der Quartalsgewinnänderung gegenüber dem Vorjahresquartal von etwa 0,34, 0,19, 0,06 und −0,24 bei einem bis vier Quartalen Lag.
- Bernard vermutet, die Teilnehmer erkennten die positiven Autokorrelationen der Gewinnänderungen nicht und glaubten, die Gewinne folgten einem Random Walk; dieser Glaube verursache die Unterreaktion.
- Das Modell erzeugt Unterreaktion verwandt, aber anders: die Gewinne folgen einem Random Walk, die Anleger nehmen typischerweise an, sie seien mean-reverting. Gemeinsam ist, dass die Anleger die Gewinne gewöhnlich für stationärer halten, als sie sind.
- Bei Chan et al. (1996) hat das Verliererdezil der Sechsmonatsrendite im Mittel negative Gewinnüberraschungen vor und nach der Portfoliobildung; Momentum und der Drift nach Gewinnmeldungen werden als dieselbe Unterreaktion gelesen.
- Die Simulation setzt eine Periode ungefähr einem Jahr gleich und erhält für einen einzelnen Gewinnschock eine Renditedifferenz von 0,0391 zugunsten des positiven Schocks, in der Konstruktion analog zu Bernard und Thomas (1989); nach zwei gleichgerichteten Schocks beträgt sie noch 0,0131.
- Die Sortierung nach der Überraschung relativ zur Anlegerprognose statt nach der rohen Gewinnänderung ergibt sehr ähnliche Differenzen.
- Dreman und Berry (1995): Glamour-Aktien erzielen bei positiven Gewinnüberraschungen kleine positive und bei negativen große negative Event-Renditen; bei Value-Aktien ist es umgekehrt. Das entspricht der Modellmechanik nach einer Serie gleichgerichteter Schocks.
- La Porta et al. (1997) finden über 1971 bis 1992, dass Glamour-Aktien an späteren Gewinnmeldungstagen negative und Value-Aktien positive Renditen verdienen; die Differenz bleibt über fünf Jahre nach der Bildung signifikant. Der Markt lernt bei der Meldung, dass die Bewertung zu extrem war.
- Michaely, Thaler und Womack (1995): nach einer Dividendensenkung fallen die Kurse weiter. Das passt zur Unterreaktion, widerspricht aber möglicherweise dem vollen Modell, weil Senkungen meist auf eine Serie schlechter Gewinne folgen und dann eher Überreaktion erzeugen würden.
- Ikenberry, Rankine und Stice (1996): nach der positiven Reaktion auf einen Aktiensplit folgt über mehrere Jahre ein erheblicher Drift in dieselbe Richtung, obwohl dem Split oft ein langer Kursanstieg vorausging.
- Das Modell sagt Überreaktion voraus, wenn die neue Zahl Teil einer langen Serie ähnlicher Gewinn- oder Umsatzzahlen ist, und kann ein isoliertes Ereignis anderen Typs, das kurz danach kommt, untergewichten.
- Mit der Markteffizienz vereinbar ist eine sofortige und unverzerrte Reaktion auf neue Information; nur dieses von drei gezeichneten Mustern ist effizient.
- In einem langsamen Lernmarkt folgt auf eine positive Meldung ein allmählicher Kursanstieg, sodass Anleger nach der Ankündigung Überschussrenditen erzielen können.
- In einem effizienten Markt steigen die Kurse nach positiven Gewinnüberraschungen und fallen nach negativen, und die Reaktion auf eine überraschende Meldung ist sofort.
- Die Größe der Reaktion hängt davon ab, wie weit der berichtete Gewinn die Erwartungen übertrifft oder verfehlt.
- Frühere Studien nahmen den Gewinn desselben Quartals im Vorjahr als erwarteten Gewinn; neuere Studien nutzen Analystenschätzungen als Proxy und vergleichen sie mit dem tatsächlichen Gewinn.
- Es gibt, wenn auch schwache, Evidenz für einen Preisdrift in den Tagen nach der Gewinnmeldung: eine positive Meldung löst am Meldungstag eine positive Reaktion aus, und in den Folgetagen bleiben leicht positive Überschussrenditen; bei negativen Meldungen gilt das Entsprechende.
- PEAD entsteht, wenn sich die Gewinnerwartungen durch die Quartalszahlen ändern. Anleger werden erst allmählich auf die Meldung aufmerksam oder setzen eine große Order schrittweise um, um den Market Impact zu begrenzen, und der Kurs läuft in dieselbe Richtung weiter.
- Die Strategie kauft die Aktie, wenn der Gewinn die Erwartungen übertrifft, und leerverkauft sie, wenn der Gewinn die Erwartungen verfehlt.
- Ein besonders nützlicher Artikel mit vielen Verweisen steht unter quantlogic.blogspot.com/2006/03/pocket-phdpost-earning-announcment.html.
- Allgemeiner können viele Nachrichten die erwarteten künftigen Gewinne ändern und eine Trendphase auslösen. Welche Nachricht das tut und wie lange der Trend anhält, ist im Einzelfall zu klären.
- Wettbewerb verkürzt den Horizont, über den der Trend nach der Nachricht weiterläuft. Je schneller die Verbreitung und je früher andere Händler einsteigen, desto früher ist der Gleichgewichtspreis erreicht. Ein Trade danach ist unprofitabel.
- Die schrittweise Ausführung großer Orders aus Liquiditätsbedarf oder privaten Entscheidungen erklärt wahrscheinlich mehr kurzfristiges Momentum als andere Ursachen und ist von der gewinngetriebenen Drift zu unterscheiden. Ausführungsalgorithmen verschleiern, ob eine solche Order dahintersteht.
- Das klassische Finanzbeispiel für Konservatismus ist der Post-Earnings-Announcement Drift (Bernard 1993): Analysten aktualisieren ihre Meinung zu einer Aktie zu langsam, nachdem neue Fundamentalinformation veröffentlicht wurde (Amir und Ganzach 1998; Helbok und Walker 2004).
- Dieselbe langsame Aktualisierung steht wahrscheinlich auch hinter der Renditepersistenz in Branchensektoren (Chan, Jegadeesh und Lakonishok 1996).

## Funktionsweise

- Konservatismus nach Edwards: Personen ändern die Meinung in die richtige Richtung, aber zu wenig; zwei bis fünf Beobachtungen leisten ungefähr so viel wie eine Beobachtung beim rationalen Bayesianer, und die Unteranpassung ist stärker, wenn die neue Evidenz objektiv nützlicher ist.
- Auf eine Gewinnmeldung übertragen verwerfen die Anleger den vollen Informationsgehalt, vielleicht weil sie einen großen vorübergehenden Anteil vermuten, bleiben teilweise bei der alten Gewinnschätzung und passen die Bewertung nur teilweise an.
- Unterreaktion tritt im Modell auf, solange im Mittel mehr Gewicht auf dem mean-reverting Modell 1 liegt: die durchschnittliche realisierte Rendite nach einem positiven Gewinnschock ist dann größer als nach einem negativen.
- Dieselbe konservative Anpassung kann die Information einer Dividendenkürzung oder eines Aktienrückkaufs untergewichten.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Auslöser sind nur Meldungen nach 16:00 Uhr ET des vorigen Handelstags und vor 9:30 Uhr ET der Eröffnung.
- Die Meldung gilt als überraschend genug, wenn die Rendite vom vorigen Schluss zum Open mindestens eine halbe 90-Tage-Standardabweichung dieser Rendite beträgt; Short bei höchstens minus einer halben.
- Die Tagesrendite des Tests wird durch 30 geteilt, weil höchstens 30 Positionen an einem Tag vorkamen.
- Das Management hat Ermessen über den Meldezeitpunkt; eine Studie von 1989 zeigt, dass Gewinn- und Dividendenberichte an Freitagen viel eher negative Information enthalten als Meldungen an anderen Wochentagen.
- Chambers und Penman (1984): gegenüber dem erwarteten Termin verspätete Gewinnmeldungen enthalten viel eher schlechte Nachrichten als frühe oder pünktliche.
- Meldungen, die mehr als sechs Tage zu spät sind, enthalten viel eher schlechte Nachrichten und lösen negative Marktreaktionen aus als pünktliche oder frühe Meldungen.

## Risiken und Grenzen

- Die Division durch 30 enthält einen gewissen Look-ahead-Bias, den der Text für nicht schwerwiegend hält, weil die Höchstzahl der Meldungen pro Tag recht vorhersehbar ist.
- Weitere Ereignisse mit möglichem Drift sind Earnings Guidance, Analystenratings und Empfehlungsänderungen, Same-Store-Sales sowie Airline Load Factors; Hafez (2011) untersucht sie umfassend.
- Michaely, Thaler und Womack (1995) finden, dass die Kurse nach der Ankündigung einer Dividendensenkung weiter fallen. Das passt zur Unterreaktion auf die neue Information, aber Dividendensenkungen folgen meist einer Serie schlechter Gewinnnachrichten; hat diese Serie die Anleger schon in das trendende Regime versetzt, würde eine weitere schlechte Nachricht im Modell eher eine Überreaktion erzeugen.
- Ikenberry, Rankine und Stice (1996): die positive Kursreaktion auf einen Aktiensplit wird von einem erheblichen Drift in dieselbe Richtung über die nächsten Jahre gefolgt, obwohl dem Split oft ein anhaltender Kursanstieg vorausging, der eine später umzukehrende Überreaktion nahelegt.
- Das Modell sagt Überreaktion voraus, wenn die neue Information Teil einer langen Serie ähnlicher Zahlen wie Gewinne oder Umsätze ist. Eine isolierte Nachricht anderen Typs, Dividendensenkung, Insiderverkauf oder Erstemission, muss der Anleger nicht als Fortsetzung dieser Serie behandeln.
- Ein Modell mit verschiedenen Nachrichtentypen kann eine Überreaktion auf eine lange Serie schlechter Gewinne mit der Untergewichtung einer kurz danach eintreffenden informativen schlechten Nachricht anderen Typs vereinbaren.
- Preisblasen mit positiver Autokorrelation bis zum Crash, in denen Noise Trader auf vergangene Preise statt auf Nachrichten reagieren, werden durch Unterreaktion auf Fundamentalnachrichten schlecht beschrieben.

## Beispiele

- Im S&P-500-Universum vom 3. Januar 2011 bis 24. April 2012 beträgt die APR 6,7 Prozent und die Sharpe Ratio 1,5.
- Als Intraday-Strategie lässt sie sich mindestens vierfach hebeln und kommt dann auf eine annualisierte Durchschnittsrendite nahe 27 Prozent.
- Ein analoges technisches Modell zieht bei Fusionen und Übernahmen noch etwa 3 Prozent APR.
- Abbildung 6.6, aktualisierte Fassung von Rendleman, Jones und Latané (1982), zeigt für US-Firmen 1988 bis 2002 positive kumulative abnormale Renditen um positive Gewinnüberraschungen und negative um negative, geordnet von der negativsten Gruppe 1 bis zur positivsten Gruppe 10.
- In den Tagen unmittelbar vor der Meldung läuft die Reaktion schon in Richtung der Meldung: die Kurse steigen am Tag vor positiven und fallen am Tag vor negativen Meldungen.
- Das kann Insiderhandel, ein Informationsleck oder ein falsch bestimmtes Meldedatum sein; das Wall Street Journal liefert oft das Datum, die Nachricht kann aber schon am Vortag über den Ticker gehen.

## Unterschiedliche Quellenpositionen

- Veröffentlichungen von vor zehn oder zwanzig Jahren zeigten einen Drift über mehr als einen Tag; der Text sieht darin ein Beispiel, dass die Dauer durch größere Bekanntheit kürzer wird.
- Ob eine noch kürzere Haltedauer bessere Renditen liefert, bleibt zu testen.
- Hafez findet entgegen verbreiteter Annahme, dass die Aktie des Übernahmeziels nach der ersten Ankündigung stärker fällt als die des Käufers.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 170–172 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-012-p170-p172|S. 170–172]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 163–165 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-012-p163-p165|S. 163–165]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 115–134 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-007-p115-p134|S. 115–134]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 134–153 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-008-p134-p153|S. 134–153]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 153–172 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-009-p153-p172|S. 153–172]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 137–156 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-010-p137-p156|S. 137–156]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 199–218 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-016-p199-p218|S. 199–218]]

## Verwandte Themen

- Dieselbe Drift nach anderen Ereignissen: die Kurse steigen bei der Ankündigung von Aktienrückkäufen und laufen danach über die nächsten Jahre weiter, Ikenberry, Lakonishok und Vermaelen (1995); ähnlicher Drift nach Aufnahme und Aussetzung von Dividenden, Michaely, Thaler und Womack (1995), und nach Aktiensplits, Ikenberry, Rankine und Stice (1996).
- Loughran und Ritter (1995) sowie Spiess und Affleck-Graves (1995) finden einen Drift nach Kapitalerhöhungen aus bestehendem Eigenkapital. Eine Theorie der Anlegerstimmung soll diese breite Unterreaktion erfassen.
