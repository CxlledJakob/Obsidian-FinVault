---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/17 - Risikomanagement/17 - Risikomanagement|17 - Risikomanagement]]"
weitere_hauptthemen: []
unterthema: "Portfoliorisiko"
priorität: B
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-01
---

# Hedging


## Kurzdefinition

- Arbitrage ist ein risikoloses Geschäft, das Gewinne aus vorübergehenden Preisunterschieden zwischen Märkten zieht; Risk Arbitrage investiert dagegen in keineswegs risikolose Übernahmetransaktionen.
- Spin-offs, Liquidationen und Unternehmensrestrukturierungen, manchmal als langfristige Arbitrage bezeichnet, fallen ebenfalls unter Risk Arbitrage.
- Ein Hedge ist eine Anlage, die sich gegenläufig zu einer anderen aufwertet oder abwertet und dadurch deren Kursänderungen abfedert.

## Kernaussagen

- Die Gewinne trendfolgender Spekulanten lassen sich ökonomisch damit rechtfertigen, dass ihre Tätigkeit kommerziellen Hedgern eine Dienstleistung bietet: die Übertragung des Preisrisikos vom Hedger auf den Spekulanten.
- Die Profitabilität technischer Trendfolgesysteme in Rohstoff-Futures lässt sich als Kompensation, also als Risikoprämie, dafür erklären, dass sie kommerziellen Hedgern den Dienst der Risikoübertragung leisten.
- Die ökonomische Theorie sagt voraus, dass Futures-Märkte genug profitable Trends zeigen sollten, um Trendfolger zu motivieren, die Preisrisiken zu übernehmen, die Hedger abgeben wollen.
- Die ökonomische Funktion der Futures-Märkte hat nichts mit Kapitalaufnahme zu tun und alles mit Preisrisiko. Preisänderungen, besonders große, sind Risiko für Betriebe, die Rohstoffe erzeugen oder verbrauchen.
- Die Futures-Märkte geben diesen Betrieben, den Commercial Hedgern, ein Mittel, Preisrisiko auf Anleger, die Spekulanten, zu übertragen.
- Die Risikotransfer-Prämie für Rohstoff- und Währungs-Hedges entschädigt Spekulanten, die Long- und Short-Positionen in Futures übernehmen, damit kommerzielle Nutzer und Produzenten das Preisänderungsrisiko abgeben können. Die Entschädigung sind profitable Trends, die mit relativ einfachen Trendfolge-Strategien erfasst werden.
- Hedger könnten auch untereinander kontrahieren, der Weizenfarmer mit der Bäckerei. Oft ist der Hedge-Bedarf aber unausgeglichen, manchmal liegt mehr Verkaufsbedarf der Farmer vor als Kaufbedarf der Nutzer, manchmal umgekehrt.
- Diese Lücke zwischen Angebot und Nachfrage braucht eine dritte Gruppe, die zu kaufen oder zu verkaufen bereit ist.
- Die CFTC erfasst Kauf und Verkauf der Commercial Hedger. In steigenden Preistrends übersteigt der Hedge-Verkauf den Hedge-Kauf, die Hedger sind netto Verkäufer. In fallenden Trends übersteigt der Hedge-Kauf den Hedge-Verkauf, die Hedger sind netto Käufer.
- Verkaufte und gekaufte Menge müssen gleich sein. Im steigenden Trend braucht der überschießende Hedge-Verkauf zusätzliche Käufer, im fallenden Trend der überschießende Hedge-Kauf zusätzliche Verkäufer.
- Die Futures-Märkte brauchen Spekulanten, die Trendfolger sind. Die unsichtbare Hand des Marktes erzeugt die Trends, die sie dafür entschädigen, dass sie diese Lücke schließen.
- Trendfolger sind erheblichen Risiken ausgesetzt. Die meisten Trendfolge-Systeme erzeugen in 50 bis 65 Prozent der Fälle unprofitable Signale. Das geschieht in trendlosen Märkten, und das ist die Mehrheit der Zeit.
- In Drawdowns ist es für erfolgreiche Trendfolger nicht ungewöhnlich, bis zu 30 Prozent ihres Handelskapitals zu verlieren. Das Motiv, dieses Risiko zu tragen, ist die Gelegenheit, nicht die Garantie, an Trends zu verdienen, wenn sie auftreten.
- Großräumige Trends bieten eine Gewinngelegenheit für Trendfolger, die ausreichend kapitalisiert sind und den Hebel richtig steuern.
- Ist die Risikotransfer-Prämie eine gültige Erklärung der Trendfolge-Renditen, sollte Trendfolge in Aktien nicht so lohnend sein wie an den Rohstoff-Futures, weil ein Aktien-Trendfolger keine Risikotransfer-Leistung erbringt. Es gibt Daten, die nahelegen, dass Trendfolge in Aktien tatsächlich weniger lohnend ist.
- Aktien- und Anleihemärkte beschaffen Unternehmen Eigen- und Fremdkapital. Weil Aktien und Unternehmensanleihen Risiken über den risikofreien Satz der Staatspapiere hinaus tragen, werden Anleger mit der Aktienrisikoprämie und der Unternehmensanleihe-Risikoprämie entschädigt.
- Die Hedge Ratio eines Assets ist die Zahl der Einheiten, die im Portfolio long oder short gehalten werden. Bei einer Aktie ist das die Aktienzahl, und eine negative Hedge Ratio bedeutet eine Short-Position.
- Die passenden Hedge Ratios sind vor dem Test nicht bekannt, und nicht jede Linearkombination kointegrierender Reihen bildet ein stationäres Portfolio.
- Engle und Granger (1987) schätzen die Hedge Ratio zuerst per linearer Regression zweier Preisreihen und prüfen danach die Stationarität des Portfolios. Die Funktion cadf bündelt diese Schritte.
- Die CADF-Hedge-Ratio ist reihenfolgeabhängig und beim Tausch von abhängiger und unabhängiger Variable nicht der genaue Kehrwert. Oft führt nur eine der beiden Ordnungen zu einem stationären Portfolio; gewählt wird die Ordnung mit der negativsten t-Statistik.
- Die Eigenvektoren des Johansen-Tests dienen als Hedge Ratios und sind nach fallenden Eigenwerten geordnet. Der erste Eigenvektor hat die kürzeste Halbwertszeit, und der Test hängt nicht von der Reihenfolge der Preisreihen ab.
- Für EWA, EWC und IGE lautet der erste Eigenvektor minus 1,0460, 0,7600 und 0,2233. Er bestimmt die Stückzahlen des stationären Portfolios.
- Von den Johansen-Eigenvektoren bildet derjenige mit dem größten Eigenwert das stationäre Portfolio mit der kürzesten Halbwertszeit. Er bestimmt die Stückzahlen je ETF.
- Der Nettomarktwert yport ist die Summe aus Stückzahl mal Preis über alle ETFs und ersetzt in der Halbwertszeitregression die Einzelpreisreihe.
- Im Preisspread y = h1 y1 + … + hn yn sind die Hedge Ratios die Stückzahlen. Für zwei Reihen wird y = y1 minus h y2 geschrieben, damit h bei der üblichen Long-short-Kombination positiv ist.
- Für ein wirklich kointegrierendes Paar genügen OLS oder der Johansen-Eigenvektor auf möglichst langer Historie. Für reale Reihen, die das Ideal verfehlen, wird die Hedge Ratio dynamisch geschätzt.
- Ein kurzes gleitendes Fenster ändert die Hedge Ratio sprunghaft, sobald der älteste Bar heraus- und der neueste hineinfällt. Der Kalman-Filter liefert eine dynamische Hedge Ratio ohne willkürlichen Gewichts-Cutoff.
- Im GLD-USO-Beispiel wird die Hedge Ratio täglich per OLS über 20 Handelstage neu geschätzt. Der erste Johansen-Eigenvektor wäre eine Alternative. Der Spread ist minus Hedge-Ratio mal GLD plus USO.
- Bei Logpreisen sind die h Kapitalgewichte, nicht Stückzahlen. Die Ratio y1/y2 ist nur stationär, wenn die Hedge Ratios gleichen Betrag haben, nach Normierung also minus 1. Das ist nicht der Normalfall.
- Für nicht wirklich kointegrierte Paare braucht der Spread oft eine laufend neue Hedge Ratio; die Ratio als Signal erspart das. Im GLD-USO-Vergleich ist der adaptive Preisspread der Ratio dennoch deutlich überlegen.
- EUR.GBP ist selbst eine Ratio, nämlich EUR.USD geteilt durch GBP.USD. Für ein nicht fertig notiertes Kreuz wie MXN.NOK kann die Ratio wirksamer sein als der Spread, auch wenn USD.NOK und USD.MXN gehandelt werden müssen. Deren P&L fällt in NOK und in MXN an, der direkte MXN.NOK-P&L nur in NOK; die Wege sind nicht identisch.
- Im Kalman-Filter auf EWC gegen EWA ist die Steigung die dynamische Hedge Ratio und schwankt bei δ gleich 0,0001 um 1. Im anschließenden Handel ersetzt diese Steigung die Hedge Ratio des Bollinger-Codes.
- Der Crack Spread ist long drei Kontrakte CL, short zwei Kontrakte RB und short einen Kontrakt HO.
- Die 3:2:1-Ratios folgen daraus, dass drei Barrel CL ungefähr zwei Barrel Benzin und ein Barrel Heizöl ergeben; das gilt nicht für alle Raffinerien.
- Die NYMEX bietet für den Crack Spread einen fertigen Korb mit deutlich niedrigerer Margin, als wenn die Kontrakte getrennt gehandelt werden.
- Ein ADF-Test vom 20. Mai 2002 bis zum 4. Mai 2012 zeigt, dass dieser Crack Spread nicht mean-reverting ist.
- Damit die Hedge Ratio das Verhältnis der Kontraktzahlen trifft, werden die VX-Preise mit 1.000 und die ES-Preise mit 50 multipliziert, weil ein Punkt VX 1.000 Dollar und ein Punkt ES 50 Dollar entspricht.
- Aus der Regression folgt ein Portfolio, das long 0,3906 Kontrakte VX und long einen Kontrakt ES stationär sein soll.
- Rohstoffe werden oft als Inflationshedge gehalten, doch auch Aktien auf lange Sicht, Treasury Inflation-Protected Securities und selbst Treasury Bills können gegen Inflation sichern.
- Rohstoff-Futures sind ein versicherungsartiger Markt, in dem Hedger und Spekulanten Risiken tauschen.
- Kommerzielle Hedger sind in der Regel Short-Verkäufer, die unbekannte Risiken ihres kapitalintensiven Geschäfts abgeben.
- In den 1980er Jahren erhielten Käufer von Rohstoff-Futures eine systematische positive Rendite, Roll Yield oder Roll Premium genannt, die von den Hedgern zu den Spekulanten floss.
- Hedger zahlten den Spekulanten damit eine Versicherungsprämie, um Risiken abzugeben, die sie nicht tragen wollten oder konnten.
- Die Rollprämie ist verschwunden und negativ, seit die Spekulanten gegenüber den Hedgern sehr zahlreich wurden und tendenziell unabhängig vom Preis long gehen.
- Die Rollrendite lag von 1969 bis 1992 im Schnitt bei 11 Prozent pro Jahr und seit 2001 im Schnitt bei minus 6,6 Prozent.
- Lombardi und Ravazzolo (2013) halten die verbreitete Ansicht, Rohstoffe gehörten als Hedging-Instrument ins Portfolio, nicht mehr für gültig.
- Rohstoffe können Angebotsschocks wie das Ölembargo 1973 bis 1974 absichern, gewöhnlich aber nicht gesamtwirtschaftliche Schocks wie die Rezessionen 1981 und 2001.
- Im Crash 1929 und in der Krise 2008 stieg die Korrelation von Aktien und Rohstoffen auf über 80 Prozent, der Hedge fehlte also, als er am nötigsten war.
- Alfred Winslow Jones startete 1949 den ersten Hedged Fund, indem er das Risiko langer Aktienpositionen durch Leerverkäufe anderer Aktien steuerte und die Portfoliorendite mit Hebel steigerte.
- Viele spätere Hedgefonds gaben die Long-Short-Absicherung von Jones auf und behielten nur den Hebel.
- Das Wegfallen der Hedge-Eigenschaft führte in jedem Bärenmarkt zu sehr großen Verlusten und vielen Schließungen.
- Der Crash 1973 bis 1974 löschte die meisten Hedgefonds aus.
- Nach Tremont Partners gab es 1984 nur noch 84 Hedgefonds.
- FASB Statement No. 133 verlangt, die meisten Derivate zum Fair Value in der Bilanz anzusetzen, als Aktivum oder als Verbindlichkeit.
- Ein Fair-Value-Hedge sichert einen bestehenden Vermögenswert, eine bestehende Schuld oder eine feste Verpflichtung der Firma. Der Erfolg aus der Marktbewertung des Instruments geht ins Nettoergebnis und wird unter bestimmten Bedingungen dort mit dem Erfolg des gesicherten Postens verrechnet.
- Ein Cashflow-Hedge sichert den Zahlungsstrom eines erwarteten künftigen Geschäfts. Der Erfolg wird in der Eigenkapitalrechnung erfasst und bei Ablauf des Hedges ins Nettoergebnis umgegliedert, wenn das gesicherte Geschäft den Gewinn berührt.
- Sicherungsgewinne und -verluste werden in späteren Gewinnrechnungen mit den realisierten Erfolgen der gesicherten Posten verrechnet. Sie sind eher latente Erträge oder latente Abgrenzungen und stellen Einkommen dar, das bei Beendigung des Hedges voraussichtlich umgekehrt wird. Sie bleiben in der Eigenkapitalrechnung, damit die ausgewiesene Zahl für das Comprehensive Income erhalten bleibt.
- Umrechnungsgewinne und -verluste entstehen, wenn Vermögenswerte und Schulden in fremder Währung bei geändertem Kurs in US-Dollar konsolidiert werden. Sie sind von Erfolgen aus Fremdwährungstransaktionen zu trennen. Die meisten Transaktionserfolge stehen im Nettoergebnis, die Umrechnungserfolge im Other Comprehensive Income.
- Eine Fluggesellschaft kann Ölpreise hedgen, um den Aufwandsschock zu dämpfen, und Währungsrisiko hedgen. Die Gesellschaftsform begrenzt die Haftung.
- Hedgt eine Goldfirma die Reserven gegen den Goldpreis, kauft der Anleger ein Fördergeschäft mit Kostenrisiko statt ein Förder- und Handelsgeschäft mit Kosten- und Preisrisiko. Hedgt ein nachgelagerter Ölkonzern den Ölpreis, ähnelt die Firma eher einem Vermarktungsunternehmen als einem Ölunternehmen.
- Eine Firma, die Währungsrisiko hedgt, hat entschieden, dass sie nicht im Devisenhandel ist. Hedgt eine Firma alle Risiken, ähnelt die Anlage eher dem risikofreien Aktivum als einer Aktie.
- Firmen mit variablem Zins haben höheres Risiko der Fremdkapitalkosten als Firmen mit Festzins. Zinshedges senken dieses Risiko.
- Der Anleger kann Finanz- und Rohstoffhedges nutzen, um einzelne Expositionen zu schließen, etwa das Zinsrisiko einer hoch gehebelten Ölfirma, während er das Ölpreisrisiko behält.
- Manche argumentieren, Manager müssten Aktionäre nicht vor Risiko schützen, weil diese sich am Markt selbst schützen und diversifizieren können. Soweit Firmen Risiko steuern, muss der Anleger die Mechanismen kennen und seine eigene Strategie damit mischen.
- Schlechte Offenlegung der Risikoexposition erzeugt Offenlegungsrisiko. Zu lesen sind die Angaben zu Derivaten und Finanzinstrumenten und die Diskussion im Lagebericht.
- Risiken zu hedgen ist eine der Strategien, mit denen die Firma Ausfallszenarien verändern kann.
- Hedging ist kostspielig, und offene Kreditlinien verlangen Gebühren. Der Nutzen niedrigerer Fremdkapitalkosten durch eine geringere Ausfallwahrscheinlichkeit wird gegen diese Kosten abgewogen.
- Strategieindifferenz: In gut funktionierenden Kapitalmärkten können die Arrangements zur Ausfallvermeidung so bepreist sein, dass sie den Nutzen gleichen. Hedgt die Treasurerin das Ausfallrisiko mit einem Finanzinstrument, spiegelt der Preis des Hedges die Ausfallwahrscheinlichkeit und die Fremdkapitalkosten der Firma.
- Aktionärsindifferenz: Aktionäre können sich an den Finanzmärkten selbst gegen die Folgen des Ausfalls hedgen und sind dann indifferent dagegen, dass die Firma es für sie tut.
- Jede Strategie, auch das Hedging, erzeugt eine andere Menge von Ausfallszenarien, ein anderes Value-at-Risk-Profil, eine andere Ausfallwahrscheinlichkeit und damit andere Fremdkapitalkosten.
- Manche Strategien sind in manchen Szenarien nicht machbar, genannt werden neue Schuld, neues Eigenkapital und das Verlängern einer Kreditlinie.
- Devisentermingeschäfte sind OTC-Kontrakte zum Kauf oder Verkauf einer bestimmten Währung zu einem künftigen Datum. Sie werden eher von echten Hedgern genutzt als von Spekulanten, die ihr Währungsrisiko absichern müssen.
- Ein Beispiel ist ein multinationales Unternehmen mit lokalen Währungsverpflichtungen in einer Periode, das das Wechselkursrisiko nicht tragen will. Ist das Projekt bei T0 noch nicht abgeschlossen, sichert ein Devisentermin die künftige Verpflichtung oder Investitionsausgabe ab.
- Die Projektkosten werden im Budget festgelegt. Unternehmen unterstellen den heutigen Kurs und betreiben kein Devisengeschäft.
- Wer long britisches Pfund bleiben muss und bärisch wird, kann aus dem Geld liegende Puts kaufen und den Hedge finanzieren, indem er aus dem Geld liegende Calls verkauft.
- Bei großen Marktverkäufen kann der VIX in wenigen Tagen von den mittleren Zehnern auf 30 steigen. VIX-Optionen sind deshalb starke Hedges, und viele Händler nutzen den VIX als asymmetrischen Hedge, besonders in Optionen.
- VIX-Futures und VIX-Optionen sind mit äußerster Vorsicht zu nutzen, weil große Verluste drohen, wenn man das Produkt nicht kennt. Wer Optionen und besonders VIX-Optionen nutzt, sollte einen Optionshintergrund haben.
- VIX-Optionen sind sehr liquide geworden und dienen als Sicht oder als Hedge. Sie sind effektiv die implizite Volatilität des gehandelten Abschnitts der VIX-Kurve.
- Variance Swaps sind OTC-Produkte für reines Varianz-Exposure. Wie eine Long-Position in Volatilität oder im VIX sichern sie Long-Aktienportfolios ab.
- Bei Optionen ist die Volatilität nicht die einzige Variable. Der Anleger trägt Zinsrisiko, Dividendenrisiko und weitere Risiken. Wer mit Optionen Volatilitätsschutz will, muss delta-hedgen, was umständlich und teuer sein kann.
- Variance Swaps berücksichtigen die realisierte Volatilität. Beim Optionskauf zahlt man implizit die implizite Volatilität, die meist über der realisierten liegt. Variance Swaps werden mit der realisierten Volatilität bepreist und geben dem Käufer unter den meisten Marktbedingungen etwas mehr Edge.
- Die größten Nachteile sind, dass Variance Swaps OTC sind, Margin verlangen und Händler beim Auflösen eines Gewinns einen sehr großzügigen Spread nehmen, besonders wenn der Trade zugunsten des Anlegers läuft.
- Die Auszahlung ist konvex und nichtlinear. Wer long Varianz ist, profitiert von Gewinnen und Verlusten relativ zur realisierten Volatilität, Abbildung 8.6.
- Abbildung 9.1 ordnet FRAs, Futures, Swaps und CDS der Hedging-Spalte des Festzinsuniversums zu. Die gestrichelte Hervorhebung markiert das Universum des Makrohandels.
- Marktteilnehmer nutzen Eurodollar-Futures, um ihr LIBOR-Exposure und die kurzen Sätze abzusichern.
- Die häufigsten Zinsswaps tauschen fest gegen variabel. Ein Receiver glaubt, dass der variable Teil fällt; ein Payer glaubt, dass der Satz dieser Laufzeit steigt. Die Masse der Nutzer sichert das Zinsrisiko ab und will einen bestimmten Spread festschreiben.
- Ein Overnight Index Swap ist ein Fixed-for-Floating-Swap gegen einen Overnight-Satz, in den USA den Fed Effective. Er sichert Zentralbankhandlungen ab oder spekuliert darauf, typischerweise mit Laufzeit unter zwei Jahren. Nominal und Fälligkeit sind frei wählbar. Der OIS ist die geometrisch gemittelte Differenz aus dem aufgelaufenen Zins des variablen und des festen Beins.
- Vorteile des OIS sind frei wählbare Termine unter zwei Jahren, eine Sicht auf die Zentralbank und eine geringere Volatilität als LIBOR, besonders in unsicheren Phasen. Nachteile sind geringe Liquidität in den vorangegangenen zwei Jahren, schwer zu überwachende mehrere Fixings und eine weite Geld-Brief-Spanne je nach gehandeltem OIS.
- Ein CDS sichert wie eine Versicherung ab, ohne dass man den Referenzwert besitzen muss, und mehrere Parteien können denselben Ausfall versichern. Übersteigt das CDS-Nominal das Nominal der Referenzverbindlichkeit, steht das zu Recht unter Prüfung.
- Die meisten Händler rollen Treasury-Futures, schließen den Frontkontrakt und eröffnen dieselbe Position im nächsten Kontrakt, um die physische Lieferung zu vermeiden.
- Die meisten Zinsswaps werden noch außerbörslich gehandelt, zunehmend aber an der Börse.
- CDS wird häufiger gekauft, um eine lange Festzinsposition abzusichern, einen Index, Staats- oder Unternehmensanleihen, und um das Risiko und den Spread zwischen dem Underlying und dem CDS zu verringern. Dieser Spread heißt Basis.
- Im Erdgas wollen Produzenten wie Chesapeake kein Preisrisiko tragen und sichern deshalb einen großen Teil ihres Exposures am langen Ende der Futures-Kurve ab.
- Nach Sharpe und Alexander (1990) ist Arbitrage der gleichzeitige Kauf und Verkauf desselben oder im Wesentlichen ähnlichen Wertpapiers auf zwei Märkten zu vorteilhaft verschiedenen Preisen; der Arbitrageur verkauft oder leerverkauft das teure Papier und kauft zugleich nicht überteuerte Ersatzpapiere, um das Risiko abzusichern.
- Bei einem unterbewerteten Papier kauft er das billige und leerverkauft im Wesentlichen ähnliche Papiere, um das Risiko abzusichern, und verhindert so, dass die Unterbewertung groß oder lange anhaltend wird.
- Diese Absicherung setzt voraus, dass enge Substitute verfügbar sind und gehandelt werden können; ist die Arbitrage schnell genug und konkurrieren die Arbitrageure, entfernt sich der Preis nie weit vom Fundamentalwert, und die Arbitrageure selbst verdienen kaum eine anormale Rendite.
- Mit unendlichem Horizont und ohne Transaktionskosten einschließlich Leerverkaufskosten könnte ein Arbitrageur die billigen Royal-Dutch-Aktien kaufen, dieselbe Zahl teurer Shell-Aktien verkaufen, den Nettoerlös einstecken und die abgesicherte Position ewig halten; die beobachteten Abweichungen könnten dann nicht bestehen.
- Die optimale Stückzahl ist nicht offensichtlich gleich groß auf beiden Seiten; Rashes (1998b) leitet die optimale Arbitragestrategie her und wendet sie unter anderem auf Royal Dutch gegen Shell an.
- Ein längerer Horizont macht die Absicherung aggressiver. Ein Arbitrageur mit mehr als zwei Perioden trägt dasselbe Wiederverkaufsrisiko wie ein Zwei-Perioden-Agent, erhält aber Dividendenversicherung und mehrere Zeitpunkte, an denen er liquidieren kann, falls der Preis irgendwann vor seinem Tod zum Mittel zurückkehrt.
- Nach der Indexaufnahme schwächt sich der Zusammenhang zwischen der Aktie und dem Ersatzportfolio, und der Hedge wird offensichtlich schlechter.
- Aktien, deren Renditen schwerer zu replizieren sind, haben größere Ankündigungsrenditen; kontrolliert wird dabei die Größe des Nachfrageschocks der Indexfonds, und der Marktindex ist das einzige Hedge-Asset (Abbildung 2.4, Wurgler und Zhuravskaya 1999).
- Der Kauf eines unterbewerteten Closed-End-Fonds bei gleichzeitigem Leerverkauf des zugrunde liegenden Portfolios ist selbst bei Machbarkeit und Kostenlosigkeit keine reine Arbitrage, außer die Arbitrageure haben einen unendlichen Zeithorizont und müssen nie liquidieren.
- Weitet sich der Abschlag seit Aufbau dieses Hedges, entsteht ein Verlust. Arbitrageure müssten nie liquidieren, wenn sie den vollen Erlös der anfänglichen Leerverkäufe erhielten, denn die Anfangsinvestition wäre negativ und alle künftigen Cashflows null; weil sie den vollen Erlös nicht erhalten, brauchen sie unter Umständen liquide Mittel.
- Weitere Kosten dieses Hedges sind die schwierige exakte Replikation des Fondsportfolios und die Zinsen auf geliehene Wertpapiere. Pontiff (1996) zeigt im Querschnitt von Closed-End-Fonds, dass höhere Kosten dieser Art mit größerer Fehlbewertung gegenüber dem Portfolio einhergehen.
- Bei zwei Schuldtiteln desselben Staates, deren Cashflows nach Währungshedge identisch sind, bleibt die Frage, wie gut diese Hedges sind und ob die Gegenpartei ausfällt; der russische Inlandsschuldenausfall vom August 1998 hat den Ausfall solcher Hedge-Gegenparteien gezeigt.
- Wie aggressiv Arbitrageure einer Fehlbewertung entgegentreten, hängt davon ab, wie gut sie ihre Risiken absichern können.
- Fortlaufender Handel, billiger Handel und Derivate wie Futures und Optionen erleichtern dieses Absichern und machen die Arbitrageure deshalb aggressiver in der Wette gegen die Noise Trader.
- Märkte zu öffnen macht Arbitrage billiger und wirksamer, sie zu schließen hält Arbitrageure draußen oder vertreibt sie in andere Märkte und senkt die Markteffizienz.
- Die rasche Entwicklung der Finanzmärkte weltweit, einschließlich neuer Derivate- und anderer Märkte, ging mit erheblichen Kapitalströmen in ärmere Länder einher, zum Teil weil Investoren ihre Risiken besser absichern konnten.
- Unerwartete Inflation wirkt historisch negativ auf Finanzaktiva und positiv auf Realaktiva; in der Untersuchung von Fama und Schwert war Wohnimmobilie die einzige verfolgte Anlageklasse mit positivem Effekt unerwarteter Inflation.
- Als Gründe für Immobilien als Hedge gegen Inflation nennt Damodaran die günstigere steuerliche Behandlung der Abschreibung und die Möglichkeit, dass Anleger bei ausufernder Inflation das Vertrauen in Finanzaktiva verlieren und Realaktiva vorziehen.
- Die auseinanderlaufende Inflationsreaktion von Immobilien und Finanzaktiva bedeutet, dass das Risiko von Immobilien in einem Portfolio mit Finanzaktiva anders ist als bei isolierter Betrachtung.
- Firmen können Derivate und Swaps einsetzen, um Mismatches zwischen den Cashflows der Schuld und den Cashflows der Assets zu verringern, und dadurch den Firmenwert erhöhen. Alternativ ersetzen sie bestehende Schuld durch besser passende oder nutzen Papiere, die das Zahlungsprofil der Investitionen nachbilden.
- Die Mismatches, die so verringert werden, sind kurzfristige Schuld für langfristige Assets, Schuld in einer Währung gegen Cashflows in einer anderen und variabel verzinsliche Schuld gegen Assets, deren Cashflows unter höherer Inflation leiden. Catastrophe Bonds von Versicherern und Commodity Bonds von Rohstofffirmen sind Beispiele für solche Papiere.
- Ein Hedge ist eine Anlage, die sich voraussichtlich gegenläufig zu einem anderen Bestand bewegt, um einen Kursrückgang abzufedern.
- Wird der Hedge wertvoll, kann er verkauft werden und Mittel liefern, um neu entstandene Gelegenheiten zu nutzen. So lassen sich Opportunitätskosten begrenzen.
- Neben ausreichender Diversifikation und einer Sicherheitsmarge gehört Hedging, wo es angemessen ist, zu dem Wenigen, das Anleger gegen Risiko tun können.
- Zum Portfoliomanagement gehören neben dem Handel die regelmäßige Prüfung der Bestände, eine angemessene Diversifikation, Hedging-Entscheidungen und die Steuerung von Portfolio-Cashflow und Liquidität.
- Marktrisiko lässt sich nicht durch Diversifikation senken, aber durch Hedging begrenzen; die Wahl unter vielen Hedge-Strategien hängt von der Art der Bestände ab.
- Ein diversifiziertes Portfolio großer Aktien lässt sich durch den Verkauf einer passenden Menge S&P-500-Index-Futures effektiv hedgen; Gewinne und Verluste aus breiten Marktschwankungen entfallen, und der Erfolg hängt danach von der Performance gegenüber dem Markt ab.
- Ein Portfolio zinsempfindlicher Aktien lässt sich durch den Verkauf von Zins-Futures oder durch Kauf oder Verkauf passender Zinsoptionen hedgen, ein Goldminenportfolio durch den Verkauf von Gold-Futures, ein Portfolio import- oder exportempfindlicher Aktien teilweise über passende Devisengeschäfte.
- Es ist nicht immer klug zu hedgen: Ist die verfügbare Rendite ausreichend, sollten Anleger das Risiko tragen und ungesichert bleiben.
- Hedges können teuer im Kauf und zeitaufwendig in der Pflege sein, und für einen Hedge zu viel zu zahlen ist ebenso schlecht wie für eine Anlage zu viel zu zahlen.
- Ist der Preis vernünftig, kann ein Hedge eine Gelegenheit nutzbar machen, die sonst übermäßig riskant wäre; im besten Fall ist eine Anlage mit wertvollen Hedge-Eigenschaften zugleich aus eigenen Meriten attraktiv.
- Umsichtiges Hedging ist neben soliden Kauf- und Verkaufsstrategien und angemessener Diversifikation für alle Anleger wichtig.
- Das Portfoliorisiko lässt sich durch Diversifikation, durch Hedging oder durch Anlage in vorrangige Wertpapiere senken.
- Dynamic Hedging wirkt sehr ähnlich wie Portfolio Insurance und verlangt den Verkauf steigender Mengen an Futures-Kontrakten, wenn die Marktpreise fallen.
- Die Wall Street trat zeitweise als Prinzipal beim Verkauf von Puts auf den japanischen Aktienmarkt auf, setzte für die geschriebenen Puts Optionspreismodelle an und schützte sich mit Dynamic-Hedging-Strategien vor Verlust.
- Portfolio Insurance ist der periodische Verkauf von Aktienindex-Futures, angelegt, das Abwärtsrisiko eines Portfolios zu geringen Vorabkosten zu beseitigen.
- Covered-Call-Writing ist der Kauf von Stammaktien und der Verkauf von Call-Optionen dagegen.

## Funktionsweise

- Der Eigenvektor des Johansen-Tests bestimmt die Stücke jedes ETF im stationären Portfolio und dient damit als Hedge Ratio.
- Der Eigenvektor zum größten Eigenwert hat die kürzeste Halbwertszeit und wird für das stationäre Portfolio gewählt.
- Der Nettomarktwert ist die Summe aus Stückzahl mal Kurs über alle ETFs.
- Der Preis des Einheitsportfolios ist y gleich h1 y1 plus h2 y2 bis hn yn, mit Hedge Ratios aus der linearen Regression oder aus den Johansen-Eigenvektoren; hi ist die Stückzahl.
- Für zwei Aktien wird der Spread als y gleich y1 minus h mal y2 geschrieben, damit h in der üblichen Long-short-Kombination positiv ist.
- Kointegrieren die Logpreise, sind die hi Kapitalgewichte und nicht Stückzahlen, und im Portfolio ist implizit Kasse enthalten, weil sich der Marktwert bei konstanten Gewichten sonst nicht ändern könnte.
- Für ein wirklich kointegrierendes Paar wird die Hedge Ratio einmal aus möglichst langer Historie mit OLS oder mit dem Johansen-Test geschätzt.
- Für reale, nicht ideal kointegrierte Reihen wird die Hedge Ratio über ein gleitendes Fenster neu geschätzt, im GLD-USO-Beispiel täglich mit OLS über 20 Handelstage, ersatzweise mit dem ersten Johansen-Eigenvektor.
- Die hier beschriebene Kalman-Filter-Anwendung auf eine einzelne mean-reverting Preisreihe sucht nicht die Hedge Ratio zwischen zwei kointegrierenden Preisreihen.
- Keynes und Hicks argumentierten, dass die Besitzer physischer Ware, die Hedger wie Farmer oder Ölproduzenten, sich durch Short-Futures absichern und auf diesen Hedges Verlust erwarten, während die Spekulanten netto long sind und für dieses Risiko entschädigt werden müssen.
- Spekulanten kaufen deshalb nur Futures mit positiver Roll-Rendite, gleichbedeutend mit Futures, die billiger sind als der erwartete künftige Spot; das ist die normale Backwardation.
- Die Merkregel lautet, Backwardation mit normal zu verbinden, und normal heißt, der Future-Preis liegt stets unter dem Spot.
- Das Argument ist nicht vollständig richtig: Rohöl, eine völlig normale Ware, ist über verschiedene Zeiträume in Contango.
- Der Crack Spread ist long drei Kontrakte CL, short zwei Kontrakte RB und short einen Kontrakt HO.
- Die Hedge-Ratios 3:2:1 entstehen, weil drei Barrel CL ungefähr zwei Barrel RB und ein Barrel Heizöl ergeben; das gilt nicht für alle Raffinerien.
- Der Name Crack Spread kommt daher, dass Benzin und Heizöl durch das Cracken der langen Kohlenwasserstoffketten von Rohöl entstehen.
- NYMEX bietet für den Crack Spread einen fertigen Korb mit deutlich niedrigerer Margin, als wenn die Kontrakte einzeln gehandelt werden.
- Ein Punkt Bewegung in VX entspricht 1.000 Dollar, ein Punkt Bewegung in ES entspricht 50 Dollar.
- Damit die Hedge Ratio das Verhältnis der Kontraktzahlen trifft, werden die VX-Preise mit 1.000 und die ES-Preise mit 50 multipliziert.
- Die lineare Beziehung lautet ES mal 50 gleich minus 0,3906 mal VX mal 1.000 plus 77.150 Dollar, wobei ES und VX die jeweiligen Futures-Settlement-Preise sind.
- Ein Portfolio, das 0,3906 Kontrakte VX long und einen Kontrakt ES long hält, soll stationär sein.
- Ein Portfolio, das den Wiener-Prozess eliminiert, ist short im Derivat und long ∂Gt/∂Pt Aktien; sein Wert ist Vt = −Gt + (∂Gt/∂Pt) Pt.
- Die Änderung dieses Portfolios in einem kleinen Intervall Δt enthält den Wiener-Prozess nicht mehr und beträgt [−∂Gt/∂t − (1/2) ∂²Gt/∂Pt² σ² Pt²] Δt.
- Unter Arbitragefreiheit muss das Portfolio im Intervall Δt dieselbe Rendite verdienen wie andere kurzfristige risikofreie Titel, also ΔVt = r Vt Δt; sonst besteht eine Arbitragemöglichkeit.
- Daraus folgt die Black-Scholes-Differenzialgleichung ∂Gt/∂t + r Pt ∂Gt/∂Pt + (1/2) σ² Pt² ∂²Gt/∂Pt² = r Gt.
- Φ(h+) = ∂Gt/∂Pt ist die Zahl der Aktien im Portfolio ohne Unsicherheit und heißt Delta des Hedges.
- In der Callformel ist Pt Φ(h+) der in der Aktie angelegte Betrag und K exp[−r(T − t)] Φ(h−) der aufgenommene Betrag; der Bondanteil ist Bt = −K exp[−r(T − t)] Φ(h−), mit ct = Pt Φ(h+) + Bt.
- Die Put-Call-Parität lautet pt − ct = K exp[−r(T − t)] − Pt; ein europäischer Call plus K exp[−r(T − t)] in bar und ein europäischer Put plus eine Aktie haben bei Verfall beide die Auszahlung max(PT, K) und deshalb heute denselben Wert.
- Bei zufälligen Sprüngen ist der Markt unvollständig, und ein vollkommener Hedge von Optionen existiert nicht.
- Im Fama-French-Ansatz wird für ein gegebenes Fundamental, zum Beispiel das Verhältnis von Buchwert zu Marktwert, ein Hedgeportfolio gebildet: long im obersten Quintil der sortierten Assets, im Text mit der Klammer 1/3, und short im untersten Quintil. Die Rendite dieses Portfolios zur Zeit t ist die beobachtete Faktorrealisation. Das Verfahren wird für jedes Fundamental wiederholt.
- Im Einfaktor-BARRA-Modell ist die geschätzte Faktorrealisation die Rendite des Portfolios, das ein Halb ω′ D ω unter ω′β = 1 minimiert. Summieren sich die Gewichte zu eins, heißt es Factor-Mimicking-Portfolio. Bei mehreren Faktoren wird dasselbe je Faktor angewendet.
- Scholes nennt die Substitutionshypothese: Haben Aktien nahe Substitute, sind Anleger indifferent, welche Aktie mit gegebenen Risikomerkmalen sie halten, und der Verkauf großer Blöcke, besonders durch uninformierte Verkäufer, sollte den Kurs kaum bewegen, weil der Preis relativ zu den Substituten und nicht durch das Angebot bestimmt wird.
- Bei einem Blockverkauf erhöhen andere Investoren ihre Bestände gegen ein allenfalls triviales Preiszugeständnis und reduzieren vielleicht die Substitute, um das Portfoliorisiko konstant zu halten; der Wettbewerb der potenziellen Käufer hält das Zugeständnis klein.
- Scholes (1972) findet relativ kleine Kursreaktionen auf Blockverkäufe und schreibt sie der möglichen, aber kleinen nachteiligen Nachricht zu, die der Verkaufsentschluss großer Blockhalter offenbart; das ist mit der Substitutionshypothese vereinbar.
- Eine herkömmliche hypothekenbesicherte Anleihe schwankt aus zwei Gründen gegenläufig zu den Zinsen. Erstens ist sie bei höherem Zins weniger wert, weil die Cashflows mit dem neuen Satz abgezinst werden. Zweitens verlängert sich die erwartete Laufzeit, weil freiwillige Tilgungen nachlassen und die dann unattraktiven Zinszahlungen länger laufen.
- IOs, die aus einem Hypothekenpool herausgelösten Zinszahlungen, schwanken bei einer Zinsänderung entgegengesetzt zu gewöhnlichen Hypotheken. Steigen die Zinsen, laufen die Zahlungen länger. Der Barwert der größeren Zahl von Zahlungen übersteigt nach der Erfahrung den Barwert der kleineren Zahl, selbst bei etwas höherem Diskontsatz. Sparinstitute und Versicherer ziehen IOs deshalb als möglichen Hedge gegen Zinsänderungen an.
- POs, die herausgelösten Tilgungen, bewegen sich bei Zinsänderungen in dieselbe Richtung wie herkömmliche Hypotheken, aber mit größerer Volatilität, und eignen sich damit zur Zinsspekulation.
- Die Wall Street verdiente an der Erzeugung dieser Hybridpapiere erhebliche Gebühren und Handelsgewinne. Ob Käufer nach Provisionen, Gebühren und Händleraufschlägen bessergestellt waren, bleibt die Frage. Sie wetteten darauf, ein neues Papier besser zu verstehen als andere Marktteilnehmer und mindestens so gut wie die Wall Street.

## Voraussetzungen

- Ein exaktes Substitut hat in allen Zuständen der Welt identische Cashflows, ein nahes Substitut sehr ähnliche Cashflows und damit ähnliche Risikomerkmale.
- Die Verfügbarkeit naher Substitute, eng verbunden mit der Annahme vollständiger Märkte, ist für die Arbitrage wesentlich, weil sie mehr als einen Weg zu einem gegebenen Cashflow-Muster in verschiedenen Zuständen eröffnet.

## Anwendung im Trading

- Ein langfristiger Hedge bleibt im Ziel langfristig, doch ein Teil davon wird gehandelt, wenn der Day-Timeframe eine Gelegenheit gibt.
- Eine gehedgte Variante des Gap-Modells ist long Aktien und short Aktienindex-Futures.
- Nach bestätigter Kointegration wird ein long-short-stationäres Portfolio aus den ausgewählten Aktien und SPY gebildet; der Johansen-Eigenvektor mit dem größten Eigenwert, die erste Spalte der Eigenmatrix, bestimmt die Gewichte.
- Weil der Johansen-Test auf Logpreisen lief, sind die Hedge Ratios eine Dollar-Kapitalallokation und keine Stückzahl; das Gewicht jeder einzelnen Aktie ist gleich, unterscheidet sich aber vom Gewicht von SPY.
- Das lineare Long-Short-Modell ist fast vollkommen dollarneutral, und einzelne Aktien dienen an manchen Tagen nur als Hedges, sodass Gewinne nur über alle Aktien aggregiert entstehen.
- Beim SPY-Beispiel bestimmt der Johansen-Eigenvektor die Gewichte von SPY gegen das Aktienportfolio. Weil der Test auf Log-Preisen lief, sind die Hedge Ratios Dollarkapital und nicht Stückzahlen.
- Das Gewicht jeder einzelnen Aktie ist wegen der gleichen Kapitalzuteilung dasselbe, es unterscheidet sich aber vom Gewicht auf SPY.
- Es gibt zwei kointegrierende Relationen. Genommen wird die mit dem größten Eigenwert, die erste Spalte der Eigenmatrix.
- Ein Test auf allen 500 Aktien plus SPY scheitert daran, dass die bekannte Johansen-Implementierung höchstens 12 Symbole nimmt und die Eigenvektoren gewöhnlich Long- und Short-Aktien mischen.
- Long- und Short-Aktien im Korb verhindern einen sauberen Hedge aus Long-only-Aktien gegen Short-SPY oder umgekehrt. Short-Aktien zusammen mit Short-SPY sind bei einzelnen Titeln doppelt short und erhöhen das spezifische Risiko.
- Als Ausweg werden die Hedge Ratios der vorausgewählten Aktien per genetischem Algorithmus oder Simulated Annealing so bestimmt, dass der durchschnittliche absolute Abstand der Aktienreihe zur SPY-Reihe minimal wird und alle Hedge Ratios positiv bleiben.
- Das lineare Long-Short-Modell ist nahezu perfekt dollarneutral und setzt jeden Tag dasselbe Bruttokapital von 1 Dollar ein.
- Liegt der Wert in manchen Szenarien deutlich niedriger als in anderen, können Anleger nach Absicherungen gegen genau diese Szenarien suchen.
- Ein Entscheidungsbaum zeigt, welche Risiken sich zu sichern lohnen. Entfaltet sich der schlechteste Fall bei einem schwachen Dollar gegenüber dem Euro, werden die Kosten der Absicherung mit dem Cashflow-Verlust dieses Falls verglichen.
- Anleger im City Investing Liquidating Trust konnten das Risiko weiter senken, indem sie öffentlich gehandelte General-Development-Corporation-Aktien in derselben Stückzahl leerverkauften, die ihrem GDV-Anteil im Trust entsprach, und so den Wert der GDV-Bestände festschrieben.
- Ende 1988 gliederte Burlington Northern die Beteiligung an Burlington Resources aus, die etwa zwei Drittel des Dollarwerts der kombinierten Gesellschaft ausmachte.
- Viele Anleger hielten Burlington Northern vor allem wegen Burlington Resources, verkauften die Mutter vor Abschluss des Spin-offs und kauften die neue Gesellschaft, sodass die Mutter relativ zur Tochter im Kurs fiel.
- Andere konnten die Mutter vor dem Spin-off kaufen und Burlington Resources leerverkaufen und so Kosten von etwa 19 Dollar je Aktie für das abgetrennte Bahngeschäft festschreiben.
- Analysten erwarteten für die Bahn 3,50 Dollar Gewinn je Aktie und 1,20 Dollar Jahresdividende; ein Einstieg zu 19 Dollar erschien attraktiv gegen absolute Wertmaßstäbe und gegen die Kurse vergleichbarer Gesellschaften, und bis 1990 hatten sich die Aktien gegenüber 1988 etwa verdoppelt.

## Regeln und Kriterien

- Hedges werden gesetzt, wenn ein Titel zu hoch steht.
- Bei Übernahmen, Fusionen und Abspaltungen, nachdem der Preis zu tief getrieben wurde, werden diese Hedges abgebaut.
- Genannte Formen sind mehr Cash, defensive Titel, der Verkauf von Optionen auf Indizes oder Einzeltitel und der Kauf von Index-Puts auf den Gesamtmarkt, auf Branchen oder Sektoren.
- Steigt der Preis, wird der Hedge gegen das Inventar schrittweise durch den Verkauf von Futures aufgebaut.
- Öffnet der Markt weit über der Value des Vortags und zeigt die frühe Struktur Schwäche, wird der Hedge an diesem höheren Open vergrößert.
- Auktioniert der Preis im Tagesverlauf tiefer, kann ein Teil der Shorts geschlossen und später zu höheren Preisen wieder aufgesetzt werden.
- Das Verhältnis y1/y2 ist nur im Sonderfall h1 gleich minus h2 stationär; normalerweise sind die Hedge Ratios nicht betragsgleich und nach Normierung nicht gleich minus 1.
- Ist das Paar nicht wirklich kointegriert, erspart das Verhältnis als Signal die fortlaufend angepasste Hedge Ratio.
- Ein gleitendes Fenster ändert die Hedge Ratio abrupt, wenn der älteste Bar herausfällt und der neueste hinzukommt; der Kalman-Filter aktualisiert die Hedge Ratio ohne willkürlichen Gewichtsschnitt.
- Im Kalman-Filter ist β ein Vektor aus Achsenabschnitt und Steigung, und die beobachtende Reihe wird um eine Spalte aus Einsen erweitert, damit der Spread einen von null verschiedenen Mittelwert haben darf.
- Für ein Mean-Reversion-Portfolio mit fester Stückzahl während der Trade-Dauer werden die Hedge Ratios aus der Preisreihe bestimmt.
- Für ein Mean-Reversion-Portfolio mit festen Marktwerten je Bestandteil während der Trade-Dauer werden die Hedge Ratios aus der Log-Preisreihe bestimmt.
- Können Hedge Ratio, Mittel und Standardabweichung eines Spreads künftig variieren, werden ein gleitender Look-back oder der Kalman-Filter verwendet.
- Eine Alternative minimiert nach dem Einzeltest gegen SPY per genetischem Algorithmus oder Simulated Annealing die mittlere absolute Differenz zwischen Aktienportfolio und SPY-Preisreihe; alle Hedge Ratios müssen positiv sein, und MATLABs Global Optimization Toolbox stellt beide Verfahren bereit.
- Der Johansen-Test liefert die Hedge Ratio des Kapitals zwischen AUD.USD und CAD.USD; ist diese Ratio nicht eins, kann das Paar nicht als ein Cross AUD.CAD gehandelt werden.
- Damit der Eigenvektor Kapitalgewichte ist, müssen beide Preisreihen dieselbe Quotierungswährung haben, sonst haben Punktbewegungen nicht denselben Wert und der Johansen-Test ist bedeutungslos.
- Soll ein mean-revertierendes Portfolio während des Trades eine feste Stückzahl halten, werden die Hedge Ratios aus den Preisreihen bestimmt.
- Sollen die Marktwerte der Bestandteile während des Trades fest bleiben, werden die Hedge Ratios aus den Log-Preisreihen bestimmt.
- Können Hedge Ratio, Mittel und Standardabweichung eines Spreads künftig variieren, helfen ein gleitender Lookback oder der Kalman-Filter.
- Der Johansen-Eigenvektor ist nur als Kapitalgewichte lesbar, wenn beide Reihen dieselbe Kurswährung haben. Sonst hat eine Punktbewegung nicht denselben Wert, und der Test ist bedeutungslos. Deshalb werden AUD.USD und CAD.USD verwendet.
- Die Hedge Ratio ist hier nicht eins, das Paar ist also kein fertiger Kreuzkurs AUD.CAD. Live wird der Kauf einer Einheit CAD.USD zum Verkauf von 1/y Einheiten USD.CAD.
- Ein Kalenderspread ist long einen Future und short einen anderen auf denselben Basiswert mit anderer Fälligkeit. Bei gleichen Marktwerten ist der Spread die Differenz der Log-Preise, und sein Log-Marktwert ist γ mal (T1 − T2).
- Der Preis eines europäischen Calls auf eine dividendenlose Aktie erfüllt ct ≥ max(Pt − K exp[−r(T − t)], 0).
- Der Preis des zugehörigen europäischen Puts erfüllt pt ≥ max{K exp[−r(T − t)] − Pt, 0}.

## Risiken und Grenzen

- Log-Preis-Spreads verlangen ständiges Rebalancing, um die Kapitalgewichte konstant zu halten; Preis-Spreads sind einfacher, beide sind aber theoretisch gerechtfertigt, wenn Preise und Logpreise kointegrieren.
- Eigenvektoren mit zugleich langen und kurzen Aktien verhindern ein nur longes Aktienportfolio, das mit kurzem SPY gehedgt ist: kurze Aktien und kurzes SPY wären bei einzelnen Titeln doppelt short und erhöhen das spezifische Risiko.
- Wer eine in den Index aufgenommene Aktie leerverkauft und ein Ersatzportfolio kauft, ist nicht risikolos abgesichert: Indexer können die Aktie weiter relativ kaufen, und das Ersatzportfolio kann sich aus fundamentalen Gründen verschlechtern.
- Die Furcht vor Short Squeezes hindert in vielen Emerging Markets die Arbitrage und kann indirekt auch den Kauf unterbewerteter Papiere begrenzen, soweit der Arbitrageur fundamentales Risiko über einen Leerverkauf abgeben will.
- Leerverkäufe sind kein wirksames Mittel, eine Überbewertung zu korrigieren. Viele Institute, darunter alle Publikumsfonds, dürfen nicht leerverkaufen. Börsennotierte Aktien müssen physisch geliehen und auf einem Uptick verkauft werden. Überbewertung ist schwerer zu beheben als Unterbewertung, bei der ein Value-Investor Anteile kaufen kann, bis er die Kontrolle oder die ganze Firma zu einem Schnäppchenpreis hat.

## Beispiele

- Für EWA, EWC und IGE wird der erste Eigenvektor verwendet; die Halbwertszeit dieses gehedgten Portfolios beträgt 23 Tage.
- Für GLD und USO arbeitet der Preis-Spread mit adaptiver Hedge Ratio deutlich besser als das Verhältnis.
- Bei δ gleich 0,0001 schwankt die Kalman-Steigung zwischen EWC und EWA um 1, und im weiteren Code tritt diese Steigung an die Stelle der Hedge Ratio.
- EUR.GBP ist selbst ein Verhältnis, weil es EUR.USD geteilt durch GBP.USD entspricht.
- Ein Forward auf eine dividendenlose Aktie, Gt = Pt − K exp[−r(T − t)], erfüllt die Black-Scholes-Differenzialgleichung, weil die Ableitungen ∂Gt/∂t = −r K exp[−r(T − t)], ∂Gt/∂Pt = 1 und ∂²Gt/∂Pt² = 0 die Gleichung identisch machen.
- Bei Pt = 30 Dollar, K = 28 Dollar, r = 6 Prozent und Restlaufzeit 0,5 liegt die Untergrenze des Calls bei etwa 2,83 Dollar; ein Call zu 2,50 Dollar wird gekauft und die Aktie geshortet, der Zufluss 27,50 Dollar wächst in sechs Monaten auf 28,34 Dollar, und der Mindestgewinn bei Ausübung ist 0,34 Dollar.
- Nike, Geschäftsjahr bis 31. Mai 2010, nach Steuern: Nettogewinn aus Cashflow-Hedges 87,1 Millionen Dollar bei einem Steueraufwand von 27,8 Millionen; Nettogewinn aus Net-Investment-Hedges 44,8 Millionen bei einem Steueraufwand von 21,2 Millionen; Umgliederung zuvor abgegrenzter Nettogewinne ins Nettoergebnis minus 121,6 Millionen bei einem Steueraufwand von 41,7 Millionen; Umgliederung ineffektiver Hedge-Gewinne minus 3,8 Millionen bei einem Steueraufwand von 1,4 Millionen. In der umgeformten Rechnung bleibt ein Netto-Sicherungsgewinn von 6,5 Millionen Dollar.
- Am 16. August 1998 stellte Russland die meisten rubeldenominierten Schulden ein und wertete den Rubel scharf ab, setzte aber die Fremdwährungsschulden nicht aus.
- Viele Hedgefonds hatten den Ausfall der Inlandsschuld erwartet und sich abgesichert, indem sie Russlands Fremdwährungsschuld leerverkauften, in der Annahme, ein Inlandsmoratorium ohne Ausfall der Auslandsschuld sei unwahrscheinlich, und indem sie Rubel per Termin an russische Banken verkauften, um von einer Abwertung zu profitieren.
- Zusätzlich verhängte Russland ein Moratorium, das die Konten westlicher Anleger mit diesen rubeldenominierten Anleihen einfror und russische Banken daran hinderte, ihre privaten Schulden an westliche Gläubiger zu bedienen; deshalb funktionierte keiner der beiden Hedges, und die meisten in Russland investierten Hedgefonds erlitten schwere Verluste.
- Fama und Schwert berichten, dass ein Anstieg der Inflationsrate um 1 Prozent die Anleihekurse um 1,54 Prozent und die Aktienkurse um 4,23 Prozent fallen lässt.
- Von Mitte 1988 bis Anfang 1990 stieg der japanische Aktienmarkt wiederholt auf Rekordhöhen; japanische Finanzinstitute, an große und wachsende jährliche Mittelzuflüsse gewöhnt, verkauften Puts auf den japanischen Markt zu sehr niedrigen Preisen, weil sie sofortigen Ertrag brachten und nach ihrer Sicht wertlos verfallen würden.
- Wall-Street-Broker zeichneten diese Puts in Japan und verkauften sie in Privatgeschäften an US-Anleger; sie waren theoretisch ein attraktiver, ungenauer Hedge für jedes Aktienportfolio, viel billiger als Puts auf den US-Markt, mit deutlich mehr Potenzial, falls Japan auf historische Bewertungen fiel.
- Bis Mitte 1990 fiel der japanische Markt um 40 Prozent, und die Halter verdienten je nach Kontrakt ein Vielfaches des Einsatzes; der Rückgang ging nicht mit einem wesentlichen Fall der US-Kurse einher, die Puts waren also kein nötiger Hedge, sondern eine gute Anlage, die unter anderen Umständen als Hedge hätte dienen können.
- Bei der Bank of New England kauften Anleger Nachranganleihen zu 10 bis 13 und leerverkauften die Aktie zu etwa 3,50 Dollar in gleichem Dollarbetrag: 1 Million Dollar Nennwert zu 10 1/2 kostete 105.000 Dollar und entsprach dem Erlös aus 30.000 leerverkauften Aktien.
- Wurde die Bank insolvent, wie Anfang 1991 geschehen, verloren die Anleihen im schlimmsten Fall den Einsatz und konnten etwas zurückerhalten, die Aktie wurde sicher wertlos, und der Leerverkauf glich den Verlust mindestens aus, dazu kamen Zinsen auf den Leerverkaufserlös und Kupons, tatsächlich zwei halbjährliche.
- Überlebte die Bank und verdreifachte sich die Aktie auf 10,50 Dollar, schienen die Anleihen deutlich über das Break-even-Niveau von 30 bis 40 zu steigen; ein geprüfter, letztlich undurchführbarer Tausch in Aktien wäre für die Long-Anleihe und die Short-Aktie hoch günstig gewesen, weil die Anleihe eine Prämie brauchte und die Aktie unter Verwässerung und Verkaufsdruck gelitten hätte.

## Unterschiedliche Quellenpositionen

- Nach Keynes und Hicks shorten die Besitzer der physischen Ware, die Hedger, Futures und erwarten, auf dem Hedge zu verlieren. Die Spekulanten sind netto long und kaufen nur Futures mit positiver Rollrendite, also mit einem Preis unter dem erwarteten künftigen Spot. Das ist die normale Backwardation.
- Die Eselsbrücke lautet, Backwardation gehöre zu normal, und normal heiße, der Future liege immer unter dem Spot. Das ist nicht vollständig richtig: Rohöl, eine normale Ware, liegt über verschiedene Zeiträume in Contango.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Markets in Profile_ Profiting from the Auction Process.pdf, S. 214–225 → [[Trading/Pilot/blocks/markets-in-profile/markets-in-profile-block-016-p214-p225|S. 214–225]]
- Mind Over Markets_ Power Trading with Market Generated Information, Updated Edition.pdf, S. 53–72 → [[Trading/Pilot/blocks/mind-over-markets/mind-over-markets-block-005-p053-p072|S. 53–72]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 76–80 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-005-p076-p080|S. 76–80]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 81–100 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-006-p081-p100|S. 81–100]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 100–104 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-007-p100-p104|S. 100–104]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 105–124 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-008-p105-p124|S. 105–124]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 125–144 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-009-p125-p144|S. 125–144]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 144–150 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-010-p144-p150|S. 144–150]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 1–20 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-001-p001-p020|S. 1–20]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 324–343 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-018-p324-p343|S. 324–343]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 362–381 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-020-p362-p381|S. 362–381]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 52–71 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-004-p052-p071|S. 52–71]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 71–75 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-005-p071-p075|S. 71–75]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 76–95 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-006-p076-p095|S. 76–95]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 95–98 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-007-p095-p098|S. 95–98]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 119–138 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-009-p119-p138|S. 119–138]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 138–143 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-010-p138-p143|S. 138–143]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 324–343 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-018-p324-p343|S. 324–343]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 495–514 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-027-p495-p514|S. 495–514]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 58–77 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-004-p058-p077|S. 58–77]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 286–305 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-016-p286-p305|S. 286–305]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 666–685 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-036-p666-p685|S. 666–685]]
- Financial Statement Analysis and Security Valuation 5e -- Stephen H_ Penman, Professor -- 5_ ed, New York, NY, 2012 -- McGraw-Hill School Education -- isbn13 9780071326407 -- 1bc02ca6faf08795dfa9eb150972f92a -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/financial-statement-analysis-and-security-valuation-5e-stephen-h/financial-statement-analysis-and-security-valuation-5e-stephen-h-block-039-p723-p742|S. 723–742]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-007-p115-p134|S. 115–134]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-009-p153-p172|S. 153–172]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-010-p172-p191|S. 172–191]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-011-p191-p210|S. 191–210]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 1–20 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-001-p001-p020|S. 1–20]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 39–58 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-003-p039-p058|S. 39–58]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 58–77 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-004-p058-p077|S. 58–77]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 115–134 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-007-p115-p134|S. 115–134]]
- Inefficient Markets_ An Introduction to Behavioral Finance -- Andrei Shleifer -- Oxford University Press USA, Oxford, 2000 -- Oxford University Press, -- isbn13 9780191521928 -- d0878a2a107a74bb53d441ea1bcc5fbb -- A.pdf, S. 191–210 → [[Trading/Pilot/blocks/inefficient-markets/inefficient-markets-block-011-p191-p210|S. 191–210]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 742–761 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-040-p742-p761|S. 742–761]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 875–894 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-047-p875-p894|S. 875–894]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 913–932 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-049-p913-p932|S. 913–932]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 39–58 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-003-p039-p058|S. 39–58]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-007-p115-p134|S. 115–134]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 172–191 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-010-p172-p191|S. 172–191]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 191–210 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-011-p191-p210|S. 191–210]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 210–229 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-012-p210-p229|S. 210–229]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 229–248 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-013-p229-p248|S. 229–248]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 1–20 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-001-p001-p020|S. 1–20]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 20–39 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-002-p020-p039|S. 20–39]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-003-p039-p058|S. 39–58]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-005-p077-p096|S. 77–96]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 115–134 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-007-p115-p134|S. 115–134]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-008-p134-p153|S. 134–153]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 153–172 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-009-p153-p172|S. 153–172]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 191–210 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-011-p191-p210|S. 191–210]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 267–286 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-015-p267-p286|S. 267–286]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 286–305 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-016-p286-p305|S. 286–305]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 324–343 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-018-p324-p343|S. 324–343]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 343–362 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-019-p343-p362|S. 343–362]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 381–400 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-021-p381-p400|S. 381–400]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 419–438 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-023-p419-p438|S. 419–438]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 457–476 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-025-p457-p476|S. 457–476]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 476–495 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-026-p476-p495|S. 476–495]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 495–514 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-027-p495-p514|S. 495–514]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 514–533 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-028-p514-p533|S. 514–533]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]

## Verwandte Themen

- Diversifikation
