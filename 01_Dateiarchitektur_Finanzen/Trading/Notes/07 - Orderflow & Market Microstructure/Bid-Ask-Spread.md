---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/07 - Orderflow & Market Microstructure/07 - Orderflow & Market Microstructure|07 - Orderflow & Market Microstructure]]"
weitere_hauptthemen: []
unterthema: "Orderbuch"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Bid-Ask-Spread


## Kurzdefinition

- Der Bid-Ask-Spread ist die Spanne zwischen Offer und Bid; im Roll-Modell ist c die Hälfte dieser Spanne.
- Ein illiquides Wertpapier wird selten gehandelt und hat gewöhnlich eine große Spanne zwischen Bid und Asked.
- Ein liquides Wertpapier wird häufig und innerhalb einer engen Spanne zwischen Bid und Asked gehandelt.
- Der Asked Price, auch Offer, ist der Preis, zu dem ein Wertpapier zum Verkauf angeboten wird.
- Der Bid Price ist der Preis, den ein potenzieller Käufer für ein Wertpapier zu zahlen bereit ist.
- Making a Market heißt, als Wertpapierhändler gleichzeitig für ein Papier zu bieten und es anzubieten.

## Kernaussagen

- Die erste Modellgeneration schätzt Spread und Volatilität als Proxies für Illiquidität, ohne dem Handelsprozess eine strategische oder sequenzielle Struktur zu geben.
- Zwei Grundbausteine dieser Generation sind Handelsklassifikationen wie die Tick Rule und das Modell von Roll (1984).
- In der PIN-Theorie ist der Spread die Prämie dafür, dass Market Maker die Option verkaufen, von informierten Händlern advers selektiert zu werden.
- Im Standardfall δt = 1/2 ist der Break-even-Spread (αt μ) / (αt μ + 2ε) mal (SG − SB).
- Dieser Bruch ist PINt und bestimmt die Preisspanne, in der Market Maker Liquidität stellen.
- Der Spread ist eine Funktion der Liquidität, deshalb ist Rolls Modell ein früher Versuch, die Liquidität eines Titels zu messen.
- Corwin und Schultz (2012) schätzen den Spread als Prozentsatz des Preises aus Hoch- und Tiefkursen.
- Hochs werden fast immer gegen das Offer und Tiefs fast immer gegen das Bid gematcht, daher enthält das Hoch-Tief-Verhältnis fundamentale Volatilität und den Spread.
- Der Volatilitätsanteil dieses Verhältnisses wächst proportional zur Zeit zwischen zwei Beobachtungen.
- In den Endgleichungen von Corwin und Schultz erscheint die Volatilität nicht mehr, weil sie durch den Hoch-Tief-Schätzer ersetzt ist.
- Eisler et al. (2012) finden, dass kleine Aktien auf Market Orders, Limit Orders und Stornierungen anders reagieren als große Aktien, und dass diese Größen für die Dynamik des Spreads relevant sind.
- Hasbrouck (2009) findet eine hohe Rangkorrelation zwischen täglichen Schätzungen von Amihuds Lambda und Intraday-Schätzungen des effektiven Spreads.
- Ob der Bid, der Ask oder der letzte Preis einen Trade auslöst, ist ein Umsetzungsdetail, das veröffentlichte Artikel oft übergehen und das die Profitabilität einer live gehandelten Strategie erheblich beeinflussen kann.
- Für Forex-Strategien wird der Backtest mit Bid-Ask-Quotes empfohlen, weil die Bid-Ask-Spreads desselben Währungspaars zwischen Venues erheblich variieren können.
- Die Transaktionskosten sind dadurch stark venue-abhängig und im Backtest zu berücksichtigen.
- Handelspreise und Handelsgrößen sind bei Währungen im Gegensatz zu Bid- und Ask-Quotes im Allgemeinen nicht verfügbar, zumindest nicht ohne kleine Verzögerung, weil Händler oder ECNs den Handelspreis nicht allen Teilnehmern melden müssen.
- Die Dezimalisierung der US-Aktienkurse am 9. April 2001 senkte die Bid-Ask-Spreads und zugleich die angezeigte Liquidität an den besten Bid- und Ask-Preisen, nach Arnuk und Saluzzi 2012.
- Die meisten Spezial-Backtesting-Plattformen sind nicht dafür ausgerüstet, Daten mit sämtlichen Bid-, Ask- und Last-Tick-Preisen und -Größen zu backtesten.
- Slippage entsteht durch den Bid-Ask-Spread und dadurch, dass die Order des Anlegers den Marktpreis beim Kauf nach oben und beim Verkauf nach unten schiebt.
- Die Dezimalisierung der US-Aktienquotes am 9. April 2001 senkte die Bid-Ask-Spreads und zugleich die angezeigte Liquidität am besten Bid und Ask.
- Vor diesem Datum wurden US-Aktien in Achteln oder Sechzehnteln eines Penny quotiert.
- Die Dezimalisierung der US-Aktienkurse hat die Bid-Ask-Spreads drastisch verengt. Paarhändler, die wie Market Maker auftreten, sehen deshalb auch ihre Market-Making-Gewinne sinken (Serge, 2008).
- Ticking verlangt einen ursprünglichen Bid-Ask-Spread von mehr als zwei Ticks.
- Ticking ist nur profitabel, wenn die Round-Trip-Kommission je Stück kleiner ist als der Bid-Ask-Spread minus zwei Ticks.
- Nach der Kauf-Füllung einen Tick über dem Best Bid wird ein Verkauf einen Tick unter dem Best Ask mit Gewinn von mindestens einem Tick versucht; scheitert er, wird zum ursprünglichen Best Bid mit Verlust von einem Tick verkauft.
- Ist das Zeitintervall zwischen den Intraday-Renditen klein, unterliegen die Renditen Mikrostruktureffekten wie dem Bid-Ask-Bounce, der oft eine verzerrte Volatilitätsschätzung erzeugt.
- Für stark gehandelte US-Assets wird zur Konstruktion der realisierten Volatilität oft ein Intervall von 4 bis 15 Minuten gewählt, weil kürzere Intervalle den Bid-Ask-Bounce verstärken.
- Market Maker stellen Liquidität, indem sie bereitstehen, zu kaufen oder zu verkaufen, wann immer das Publikum handeln will; als Gegenleistung erhalten sie das Monopol, unterschiedliche Kauf- und Verkaufspreise zu stellen.
- Sie kaufen zum Bid P_b und verkaufen zum höheren Ask P_a; P_a − P_b ist der Bid-Ask-Spread und die primäre Vergütung. Typischerweise beträgt er ein oder zwei Cent.
- Liquidität meint hier die Möglichkeit, beträchtliche Stücke schnell, anonym und mit geringem Preiseinfluss zu kaufen oder zu verkaufen.
- Im Modell von Roll (1984) gilt P_t = P*_t + I_t S/2 mit S = P_a − P_b und einem unabhängigen Auftragsindikator I_t = ±1 mit gleichen Wahrscheinlichkeiten.
- Ohne Änderung von P*_t folgt Var(ΔP_t) = S²/2, Cov(ΔP_t, ΔP_{t−1}) = −S²/4 und Cov(ΔP_t, ΔP_{t−j}) = 0 für j > 1, also ρ1 = −0,5 und ρ_j = 0 für j > 1.
- Diese negative Lag-1-Korrelation der beobachteten Preisänderungen heißt Bid-Ask-Bounce; über Lag 1 hinaus erzeugt der Spread keine serielle Korrelation.
- Folgt P*_t einem Random Walk mit Varianz σ² und ist diese Innovation unabhängig von I_t, wird Var(ΔP_t) = σ² + S²/2, während die Autokovarianzen unverändert bleiben, sodass ρ1 = (−S²/4) / (S²/2 + σ²) ≤ 0.
- Der Effekt des Spreads bleibt in Portfoliorenditen und in multivariaten Finanzzeitreihen erhalten; kontemporär positiv korrelierte Auftragsindikatoren können negative Lag-1-Kreuzkorrelationen erzeugen.
- An der NYSE betrug die Tick-Größe vor dem 24. Juni 1997 ein Achtel Dollar und vor dem 29. Januar 2001 ein Sechzehntel Dollar; seit dem Dezimalsystem treten Preisänderungen aufeinanderfolgender Trades tendenziell in Vielfachen von einem Cent auf und lassen sich näherungsweise als diskret behandeln.
- Die Seltenheit aufeinanderfolgender gleichgerichteter Preisänderungen in den IBM-Intraday-Daten ist eine klare Demonstration des Bid-Ask-Bounce und zeigt Preisumkehr.
- Die Autokorrelation der Richtungsreihe beträgt bei Lag 1 gleich −0,389 und ist bei 59.837 Beobachtungen hoch signifikant.
- Für IBM im Dezember 1999 war die Tick-Größe ein Sechzehntel Dollar = 0,0625 Dollar statt zuvor ein Achtel; diese Verkleinerung soll den Bid-Ask-Spread senken.
- Im Ordered Probit der 206.794 IBM-Trades von 1988 beträgt der mittlere Spread 1,9470 Ticks bei einer Standardabweichung von 1,4625, und der Spread zum Zeitpunkt t_{i−1} beeinflusst die bedingte Varianz signifikant.
- Der Varianzkoeffizient des Spreads ist γ2 = 0,52 mit t-Wert 71,1 in σ²_i = 1,0 + γ1² Δt*_i + γ2² AB_{i−1}.
- Im ADS-Modell für IBM vom 1. November 1990 bis 31. Januar 1991 ist der geltende Bid-Ask-Spread dagegen statistisch nicht signifikant und wird nicht verwendet.
- Die Zerlegung der Preisänderung zeigt den Bounce zusätzlich in den Richtungswahrscheinlichkeiten: nach einem Anstieg beträgt die Wahrscheinlichkeit eines erneuten Anstiegs nur 0,085, nach einem Rückgang 0,904, jeweils gegeben dass sich der Preis ändert.
- Die US-Aktienmärkte stellten am 29. Januar 2001 von der Tickgröße 1/16 Dollar auf das Dezimalsystem um; diese Änderung betraf den Bid-Ask-Spread der Aktienkurse.
- Eine größere Tickgröße erhöht tendenziell die beobachtete tägliche Preisspanne.
- Für Apple ist der Interventionszeitpunkt t0 = 522 der 26. Januar 2001, der letzte Handelstag vor der Tickgrößenänderung; die Indikatorvariable ist 1 für i ≤ t0 und 0 sonst.
- Im Interventionsmodell ψi = α0 + γ I(t0)i + α1 xi−1 + β1 ψi−1 bezeichnet γ den Rückgang der erwarteten Duration durch die Dezimalisierung; erwartet wird γ > 0.
- Die Schätzung lautet ψi = 0,0021 + 0,0011 I(522)i + 0,1595 xi−1 + 0,7828 ψi−1, mit Standardfehlern 0,0004, 0,0003, 0,0177 und 0,0264; γ̂ ist auf dem 1-Prozent-Niveau signifikant und positiv.
- Die erwartete Duration vor der Intervention ist (α0 + γ)/(1 − α1 − β1) und danach α0/(1 − α1 − β1).
- Weil γ̂ > 0 ist, senkt die Dezimalisierung den erwarteten Wert der täglichen Range und damit die Volatilität der Apple-Aktie.
- Die negative Abhängigkeit der Future-Logrendite vom eigenen Lag 1 in allen drei Regimen des Schwellenmodells stimmt mit dem Bid-Ask-Bounce aus Kapitel 5 überein.
- Wie groß die Spreadabweichung für ein profitables Pairs-Geschäft sein muss, hängt von Handelskosten, Grenzzinssätzen und den Bid-Ask-Spreads der beiden Aktien ab.
- Die Kostenschwelle η des Pairs-Handels hängt voraussichtlich von Transaktionsgebühren und den Bid-Ask-Spreads der beiden Aktien ab.
- Vor dem elektronischen Marktplatz musste man für Kauf oder Verkauf von OTC-Papieren verschiedene Brokerhäuser anrufen und die Bid/Offer-Spreads vergleichen, die jeder ihrer Market Maker stellte.
- Die Bid/Offer-Spreads von OTC-Papieren waren manchmal so groß, dass ein kleines Fahrzeug hindurchgepasst hätte, und machten einen erstklassigen OTC-Market-Maker zum Profitcenter.
- Unabhängig davon, was das Modell als Position vorschlägt, soll der Bid-Offer-Spread modelliert werden.
- Bei liquideren Assets ist das ein kleineres Risiko; in manchen Schwellenländern kann der Bid-Offer die Renditen auffressen, besonders bei High-Frequency-Strategien.
- Beim Modellieren des Downside wird das Illiquiditätsrisiko komplexer: fallen die Märkte scharf wie in der Finanzkrise, weiten sich die Bid-Offers und das Volumen fällt.
- Dieses zusätzliche Risiko fängt ein Backtest womöglich nicht.
- Die Bank of England und Citigroup veröffentlichen nützliche Liquiditätsindizes.
- Crashes lassen sich nicht vorhersagen, und in Krisen schadet die Illiquidität stärker.
- Auch ein börsennotierter Vermögenswert ist nicht vollständig liquide. Eine kleine außerbörsliche Firma ist viel weniger liquide als eine an der New York Stock Exchange notierte, und diese weniger als eine weit gehaltene Large-Cap-Firma.
- Die Differenz zwischen Bid und Ask misst die Kosten sofortiger Liquidität. Wer kauft, es sich anders überlegt und sofort verkauft, zahlt den Spread.
- Als Prozentsatz des Preises wird ein kleiner Spread groß. Bei einem Kurs von 2 Dollar und einem Spread von einem Viertel Dollar betragen die Kosten 12,5 Prozent. Bei teuren und sehr liquiden Aktien kann der Illiquiditätsabschlag unter 0,5 Prozent des Preises liegen, er ist aber nicht null.
- Eigenkapital einer Privatfirma ist wie eine Aktie, die nie handelt. Auf diesem Kontinuum ist ein hoher Bid-Ask-Spread zu erwarten, und er misst im Wesentlichen den Illiquiditätsabschlag.
- Geschätzt wird der Spread, indem der Bid-Ask-Spread börsennotierter Aktien auf Größen regressiert wird, die auch für ein Privatgeschäft messbar sind, etwa Umsatz und eine Dummy für Profitabilität. Das Handelsvolumen kann aufgenommen und für die Privatfirma auf null gesetzt werden.
- Die größte Grenze der Restricted-Stock-Studien sind kleine Stichproben. Der Bid-Ask-Spread liefert eine viel größere Stichprobe von Illiquidität.
- Manche Teilnehmer treten als Mittler auf, kaufen und verkaufen als Entgegenkommen für andere und wollen an der Differenz zwischen Bid-Preis und Ask-Preis verdienen.
- Die Optionsprämie entsteht durch Angebot und Nachfrage. Käufer und Verkäufer stellen konkurrierende Bids und Offers; fallen Bid und Offer zusammen, kommt ein Geschäft zustande.
- Zu jedem Zeitpunkt gibt es einen Bid und einen Ask. Für das Preismodell kann unklar sein, ob der Bid, der Ask oder ein Preis dazwischen eingeht. Im Beispiel ist der letzte Handel 75,25, der Spread 75,20 bis 75,40 und die Mitte 75,30.
- Der Underlying-Preis im Modell soll der Preis sein, zu dem die gegenläufige Hedge-Transaktion voraussichtlich möglich ist. Beim Verkauf des Underlyings liegt er nahe am Bid, beim Kauf nahe am Ask.
- Ist der Markt sehr liquide, der Spread eng und liegen auf jedem Preis viele Kontrakte, ist die Mitte bei einem schnellen Entschluss eine brauchbare Schätzung des ausführbaren Preises.
- Ist der Markt illiquide, der Spread sehr weit und liegen nur wenige Kontrakte auf jedem Preis, braucht der eingegebene Preis besondere Überlegung. Bei schnellen Änderungen ist selbst eine kleine Order zu den quotierten Preisen schwer ausführbar.
- Bei den meisten aktiv gehandelten Underlyings ist der Spread zu eng, um eine Differenz von 0,66 im Wert eines 105-Calls zu erklären. Für einen Modellwert von 3,60 müsste der Kurs von 98,50 auf 100,16 steigen, fast sicher außerhalb des Spreads.
- Bid-Ask-Spread und Liquidität des Optionsmarkts können eine große Lambda-Position gegenüber einer vergleichbaren Position im Basiswert unpraktisch machen.
- Aus den Einzelquotes A 128/131, B 47/49 und C 68/70 folgt für den Spread Kauf A und Verkauf B und C ein Markt von 9 Bid und 16 Ask. Ein Market Maker quotet oft enger, im Beispiel 11 Bid und 14 Offer.
- Ein Scalper quotet einen Bid-Ask-Spread um einen Gleichgewichtspreis, der das Gleichgewicht von Käufern und Verkäufern abbildet, und versucht, zum Bid zu kaufen und zum Offer zu verkaufen. Scalping braucht einen hochliquiden Markt, und Optionsmärkte sind selten liquide genug dafür.
- Options-Spreads werden mit einem einzigen Bid und einem einzigen Offer quotiert. Im Straddle-Beispiel ist der Markt 6,25 zu 6,75, Verkauf zum Bid 6,25 und Kauf zum Ask 6,75.
- Elektronische Börsen nehmen Gebote und Offerten für die häufigsten Spreads an: einfache Call- oder Put-Spreads, Straddles, Strangles und Kalender. Butterflies, Christmas Trees und ungewöhnliche Verhältnisse werden stückweise ausgeführt oder einem Broker für den Präsenzhandel gegeben, wo die Beschreibung direkt an Market Maker gehen kann.
- Ein dreiseitiger Spread wie der Butterfly kann im Markt schwerer auszuführen sein als ein zweiseitiger und über den Bid-Ask-Spread mehr kosten.
- Lässt sich der ganze Spread nicht auf einmal zu den Zielpreisen handeln und wird Bein für Bein ausgeführt, besteht bis zu den übrigen Beinen das Risiko adverser Marktänderungen.
- Mit wachsender Größe können die Preise ungünstiger werden. Für einen Retail-Kunden kann die größere Stückzahl höhere Transaktionskosten bedeuten.
- Neben dem Risikoprofil gehen die Leichtigkeit der Ausführung und ihre Kosten in die Spreadwahl ein.
- Die engste Geld-Brief-Spanne haben gewöhnlich kurzfristige Optionen, die am Geld oder leicht aus dem Geld liegen. In diesen Kontrakten wollen meist viele Händler kaufen oder verkaufen.
- Zur längeren Laufzeit oder tiefer ins Geld weitet sich die Spanne, und immer weniger Händler sind interessiert. Tief im Geld liegende langfristige Optionen können wochenlang nicht gehandelt werden, während kurzfristige Optionen am Geld ständig aktiv sind.
- In weniger liquiden Märkten ist weniger Handelsaktivität, die Spanne aber viel weiter. Daraus entsteht bei jedem Abschluss ein größerer Theoretical Edge.
- Im Beispiel eines limitierten Futures streuen die äquivalenten synthetischen Futurespreise von 133,20 bis 133,30. Mögliche Gründe sind, dass die Preise den Bid-Ask-Spread nicht abbilden oder dass die Optionspreise nicht zeitgleich quotiert wurden.
- Die Auflösung einer am Geld liegenden Conversion oder Reversal zum geltenden Markt zwingt dazu, jeden Kontrakt ungünstig zu handeln, zum Offer zu kaufen oder zum Bid zu verkaufen, und führt wahrscheinlich zu einem Verlust.
- An Optionsbörsen suchen Händler Gegenparteien für Conversions oder Reversals zu Even Money, also zu einem für alle fairen Preis, damit beide Seiten das Pin-Risiko loswerden, ohne die Spanne zu kreuzen. Der erwartete Gewinn stammt aus dem Eröffnungsgeschäft, nicht aus dem Schließen.
- Ist der Juni-90/100-Call-Spread bei 6,00 handelbar und die Box bei drei Monaten und 8 Prozent 9,80 wert, muss der Put-Spread 3,80 sein. Der Händler stellt den Markt um diesen Wert, zum Beispiel 3,70 Bid und 3,90 Ask. Kauf des Put-Spreads zu 3,70 plus Call-Spread zu 6,00 kostet 9,70 für eine Box mit theoretischem Wert 9,80. Verkauf des Put-Spreads zu 3,90 plus Call-Spread zu 6,00 verkauft die Box zu 9,90.
- Im Beispiel sind die Spannen Aktie 51,45/51,50, 50-Call 4,10/4,20 und 50-Put 2,35/2,40, bei drei Monaten, 4,00 Prozent und 0,25 Dividende. Wer zum Bid verkauft und zum Offer kauft, zahlt für den 50-Straddle outright 6,60 und synthetisch 6,55.
- Die Spannen erlauben den synthetischen Straddle um 0,05 günstiger und lassen trotzdem keine Arbitrage. Die Conversion verkauft die Aktie synthetisch bei 1,70 und kauft bei 1,75. Die Reverse Conversion kauft synthetisch bei 1,85 und verkauft bei 1,70.
- Ein synthetisch besserer Preis als der echte Preis sieht nach Arbitrage aus. Im Beispiel gibt es keine, weil auf der ungünstigen Seite der Spanne gekauft und verkauft werden muss. Das Ziel war ein Volatilitätsspread, und die Spannen machten den synthetischen Straddle um 0,05 billiger.
- Ob eine Ersparnis von 0,05 zählt, hängt von der Größe, der Liquidität sowie den Ausführungs- und Brokerkosten ab. Ein Berufshändler mit sehr niedrigen Kosten und großem Volumen nimmt 0,05 gern mit. Ein Privatkunde kann den outright-Straddle aus zwei statt drei Kontrakten günstiger und leichter ausführen und die 0,05 aufgeben.
- Der Put-Butterfly kostet 1,30, der Call-Butterfly 1,35. Der Iron Butterfly ist zu 3,70 verkaufbar, 0,05 besser als die zum Put-Butterfly äquivalente Gutschrift von 3,65. Butterfly und Iron Butterfly müssen sich zu 5,00 / (1 + 0,04 × 3/12) = 4,95 addieren.
- Leichte Ausführung und Transaktionskosten können den theoretisch besten Weg überwiegen, hier den Verkauf des Iron Butterfly zu 3,70. Bei sonst gleichen Bedingungen ist das der beste Weg, den 45/50/55-Butterfly zu kaufen.
- Synthetische Beziehungen sind gewöhnlich sehr effizient, deshalb lässt sich eine Strategie meist nicht synthetisch verbessern. Gelegentlich ist die synthetische Seite leicht günstiger, und über eine Handelskarriere summieren sich auch kleine Ersparnisse.
- Ist eine Option tief genug im Geld, um frühes Ausüben zu rechtfertigen, ist ihr Markt relativ illiquide. Der Bid-Ask-Spread ist dann voraussichtlich so weit, dass ein Verkauf fast sicher zu einem Preis geschehen muss, der nicht über dem inneren Wert liegt.
- Liegt der Optionspreis genau auf dem inneren Wert, besteht kein Unterschied zwischen Ausüben und dem Verkauf plus Ersatz durch eine Basisposition. Liegt er darüber und spielen Transaktionskosten keine Rolle, ist Verkaufen immer besser. Praktisch ist der Verkauf eines Early-Exercise-Kandidaten meist keine brauchbare Alternative.
- Sollen der 85-Call und der 90-Call beide aus Dividendengründen ausgeübt werden, ist der 85/90-Call-Spread genau 5,00 wert, die Differenz der Strikes. Statt etwa 4,90 Bid und 5,10 Ask kann ein Market Maker Bid und Ask identisch bei 5,00 stellen. Er gibt die Spanne ab, weil nicht ausgeübte Short-Optionen einen Gewinn ungefähr in Höhe der Dividende lassen. Kauf des Spreads mit sofortigem Ausüben des 85-Calls und Verkauf des Spreads mit sofortigem Ausüben des 90-Calls sind beide dieses Dividend Play.
- Der Market Maker ist Käufer oder Verkäufer letzter Instanz, weil er ständig einen Bid-Ask-Spread quotiert. Der Kunde handelt zum besseren Preis, wenn andere höher kaufen oder tiefer verkaufen.
- Die Börse setzt Höchstweite und Mindestgröße. Bei Höchstweite 2,00 folgt aus Bid 63,00 ein Offer von höchstens 65,00 und aus Offer 47,00 ein Bid von mindestens 45,00.
- Enger ist erlaubt, weiter nicht. Die Weitenregel gilt in der Regel nur für die Mindestgröße.
- Für 1.000 Kontrakte darf der Spread wegen des höheren Risikos auf beispielsweise 62,00 bis 66,00 geweitet werden.
- Die quotierte Größe darf unbalanciert sein, etwa 500 zum Bid und 200 zum Offer.
- Als Gegenleistung kann er sehr niedrige Börsengebühren oder Vorrang erhalten, etwa 50 Prozent einer Order gegen je 25 Prozent für zwei Mitbieter auf derselben Bid-Seite.
- Durch Verschieben des Spreads steuert er, welche Seite er eher handelt. Hebt er bei einem Wert von 64,00 die Quote von 63,00 bis 65,00 auf 63,50 bis 65,50, wird ein Kauf wahrscheinlicher.
- Ein Scalper verdient nur den Spread und ignoriert den theoretischen Wert. Das ist im Open Outcry üblich.
- Kurz zu Tagesbeginn bei wenig Information können Market-Maker-Quotes den Preis bestimmen. Danach spiegeln sie die aktuelle Aktivität. Ein Market Maker setzt Preise so wenig, wie ein Thermometer die Temperatur setzt.
- In der VIX-Rechnung ist der Optionswert an jedem Ausübungspreis der Durchschnitt aus gestelltem Bid und Ask.
- Für das Settlement wird der Verfallswert des VIX nicht aus dem Mittel von Bid und Ask gerechnet, sondern aus den tatsächlichen Eröffnungspreisen der SPX-Optionen am Verfalls-Mittwoch. Die Preise entstehen in einer besonderen Eröffnungsrotation, in der vorliegende Kauf- und Verkaufsorders automatisch zu einem Eröffnungspreis je Option zusammengeführt werden.
- Kommt in einer Option kein Handel zustande, fällt der Preis auf den Durchschnitt von Bid und Ask zurück. Unmittelbar nach der Feststellung des Verfallswerts kehrt die Rechnung zur normalen Methode mit dem Mittel des Bid-Ask-Spreads zurück.
- Handeln alle Optionen zur Eröffnung am Ask, ein Buy-Print, liegt der Verfallswert tendenziell höher als erwartet. Handeln alle am Bid, ein Sell-Print, liegt er tendenziell niedriger. Das Verfahren kann am Verfall ungewöhnliche Sprünge im VIX erzeugen.
- Wer die kurze Optionsstrip einer VIX-Nachbildung am Verfalls-Mittwoch selbst schließt, muss an jeder Option den Bid-Ask-Spread abgeben. Das kann teuer sein.
- Die Kosten eines periodischen Rebalancings sind typischerweise höher in Zeiten hoher Volatilität, weil sich die Bid-Ask-Spreads dann weiten.
- Ein Cabinet Bid ist ein Optionspreis unter dem normalerweise zulässigen Mindestpreis. An manchen Börsen ist er zwischen Händlern zulässig, die sehr weit aus dem Geld liegende Positionen schließen wollen.
- Transaktionsbasierte Attribution misst alle Renditequellen einschließlich der Timing-Effekte innerhalb der Messperiode, des Bid-Offer-Spreads und der Transaktionskosten, weil der Transaktionspreis direkt vorliegt.
- Auf Einzeltitelebene enthält der Timing-Effekt die Transaktionskosten, die Wirkung des Bid-Offer-Spreads und Gewinn oder Verlust daraus, dass zu anderen Preisen als zum Periodenende gehandelt wird, typischerweise untertägig.
- Ein positiver Handels- oder Timing-Effekt setzt einen hinreichend vorteilhaften Preis voraus, der Transaktionskosten und Bid-Offer-Spread deckt. Typischerweise sind Timing-Effekte deshalb negativ.
- Zwischen Bid und Ask liegt typischerweise ein Spread, der diejenigen entschädigt, die in dem Papier einen Markt machen. Je nach Markttiefe reicht er von 1 oder 2 Prozent bis zu 5 Prozent.
- Früher wurde in Achteln und Vierteln gehandelt, 12,5 Cent und 25 Cent. Bei „10 1/2 bid, 10 5/8 asked“ betrug der Spread 0,125 Dollar und floss oft den Brokern zu, die das Geschäft machten.
- Heute wird in Pennies notiert, die Spreads sind viel niedriger. Mit ausgehandelten Kommissionen und Preiswettbewerb kommen Geschäfte bei Discount-Brokern oft fast ohne Spread und mit weniger als einem Penny Kommission je Aktie zustande.
- Geringere Einnahmen bei höheren Geschäftskosten haben weniger effiziente Brokerhäuser scheitern, fusionieren oder freiwillig liquidieren lassen. Mehrere große Investmentbanken brachen 2008 bis 2009 zusammen, darunter Lehman Brothers und Bear Stearns. Der stärkere Wettbewerb hat die Effizienz des Aktienmarkts erhöht.
- Treasury Bills gelten wegen des großen Umlaufs, der engen Spanne zwischen Bid und Asked und des fehlenden Kreditrisikos als sehr begehrte Liquiditätsinstrumente.
- Dem Kapitalmarkt fehlt im technischen Sinn meist die Breite und Tiefe des Geldmarkts: die Spanne zwischen Bid und Asked ist größer, und die Preisänderung von Geschäft zu Geschäft ist ebenfalls in der Regel größer.
- Wer zu Marktpreisen kauft und verkauft, zahlt den Bid-Ask-Spread als Liquiditätskosten.
- Die Transaktionskosten lassen sich schätzen als die Hälfte des durchschnittlichen Bid-Ask-Spreads plus Kommission, sofern die Ordergröße nicht viel größer ist als die durchschnittliche Größe von Best Bid und Best Offer.
- Bei Aktien des S&P 500 liegen die durchschnittlichen Transaktionskosten ohne Kommissionen bei etwa 5 Basispunkten.
- Ein Roundtrip aus Kauf und Verkauf zählt als zwei Transaktionen und kostet in diesem Beispiel etwa 10 Basispunkte.
- Beim ES, dem E-mini S&P 500, liegen die Transaktionskosten bei etwa 1 Basispunkt.
- Vor zehn Jahren waren die Bid-Ask-Spreads viel weiter; heutige Transaktionskosten über den ganzen Backtest zu legen macht die frühe Periode unrealistisch renditestark.
- Aktien mit niedrigem Kurs haben prozentual einen weiteren Bid-Ask-Spread und erhöhen damit die Liquiditätskosten.
- Institutionelle Händler lassen Aktien unter 5 Dollar typischerweise aus. Für ein festes Kapital sind mehr Stücke nötig, die Provisionen steigen, und der prozentuale Bid-Ask-Spread ist weiter.
- Zu den mechanischen Nachteilen der Spekulation, die den Nutzen analytischer Studie aufwiegen können, gehören Provisionen, Zinslasten und der sogenannte Turn of the Market, also die Spanne zwischen Bid und Asked. Am wichtigsten ist die Neigung, dass der durchschnittliche Verlust den durchschnittlichen Gewinn übersteigt, sofern nicht eine bestimmte Handelstechnik befolgt wird, die dem analytischen Ansatz entgegensteht.
- Ab Mitte 2000 hatten Hochfrequenz-Statistical-Arbitrageure allgemein eine schlechte Rendite, in vielen Fällen über weite Teile von 2000 und 2001 eine negative; der sinkende Bid-Ask-Spread von Achteln über Sechzehntel zu Cents hatte darauf eine enorme negative Wirkung.
- Bei einer Aktie von durchschnittlich 40 Dollar, einem Ziel von 12 Prozent im Jahr oder 1 Prozent im Monat und einer Haltedauer von zwei Monaten wird von einer Reversionswette im Mittel 2 Prozent oder 80 Cent erwartet.
- Der Wegfall des lange üblichen Spreads von einem Viertel, der nach der Dezimalisierung auf ein paar Cent schrumpfte, kann höchstens ein Drittel des erwarteten Gewinns einer solchen Wette beseitigt haben.
- Im Worst Case sinkt die Jahresrendite dadurch von 12 Prozent auf 8 Prozent; Timing über mehrere Tage, das höherfrequenten Strategien nicht offensteht, mildert die Wirkung, und für die längerfristige Strategie bleibt der Effekt der Dezimalisierung eher marginal.
- Der Beitrag längerfristiger Wetten aus Bid-Ask-Spreads zum Gewinn war nur ein Bruchteil; schlechtere Ausführung konnte die Performance verschlechtern, sie aber nicht beseitigen.
- Die europäischen Märkte sind seit Jahrzehnten dezimalisiert, und die Hochfrequenz-Statistical-Arbitrage hat sich dort im selben Zeitraum erfolgreich entwickelt; die Dezimalisierung selbst ist damit keine Schranke für die Gewinnchance.
- Der Konsumentenüberschuss aus dem Sprung über die Handelsschwelle plus Preisverbesserung ist der Bid-Ask-Spread aus dem Sprung plus die Preisverbesserung.
- War die Preisverbesserung kein Hauptbestandteil der Strategierendite, fällt das Argument auf das Spread-Argument zurück.
- Der Text hält es für viel wahrscheinlicher, dass die Dezimalisierung in der Erklärung des Renditerückgangs der Statistical Arbitrage nur eine Nebenrolle spielte.
- Solange der Markt offen ist, gibt es für jedes Papier stets einen Bid und einen Ask; der Bid liegt immer darunter, der Ask darüber, und die Spanne dazwischen ändert sich laufend.
- Die Bid-Ask-Spreads unterscheiden sich zwischen Märkten und auch im selben Markt zu verschiedenen Zeiten.
- An einem ruhigen Tag in einer aktiv gehandelten Aktie, einem Future oder einer Option ist der Spread oft hauchdünn, vielleicht nur ein Tick.
- Die Spreads werden breiter, wenn die Preise nach oben oder unten beschleunigen, und können nach einem schweren Einbruch oder einer sehr scharfen Rally Dutzende Ticks betragen.
- In dünn gehandelten Papieren sind die Spreads höher, weil die Profis, die solche Märkte beherrschen, von denen, die mitmachen wollen, hohe Gebühren verlangen.
- Market Orders werden auf der schlechten Seite des Spreads gefüllt: Kauf zum Ask, Verkauf zum Bid.
- Der Dauerkonflikt, dass Käufer so wenig wie möglich zahlen und Verkäufer so viel wie möglich verlangen, zeigt sich im Bid-Ask-Spread.
- Ein Trade ist ein kurzes Zusammentreffen zweier Willen: ein eifriger Bulle zahlt die Forderung des Verkäufers, oder ein eifriger Bär verkauft zum Gebot des Käufers etwas billiger.
- Die Menge der Unentschiedenen erzeugt Dringlichkeit, weil sie den Abschluss jederzeit wegschnappen kann, und macht beide Seiten bereiter, mit dem Gegner zu handeln.
- Jeder Tick ist ein Geschäft zwischen einem Käufer, der steigende Preise erwartet, und einem Verkäufer, der fallende Preise erwartet.
- Market Maker versuchen, eine ankommende Order mit Slippage zu treffen und beim Ausstieg noch einmal vom Konto abzubeißen; bevor man einen Cent verdient, sind Kommission und Slippage zu überspringen.
- Die meisten Forex-Häuser verschieben den Bid-Ask-Spread von Anfang an zu ihrem Vorteil und buchen die Kundenorders nur elektronisch, ohne sie an den Markt zu geben.
- Der Retail-Händler zahlt im Devisenhandel immer den Bid-Ask-Spread, und das senkt seine Gewinnchance.
- Manche Forex-Häuser verlangen eine tägliche Resettlement-Gebühr in Höhe des vollen Bid-Ask-Spreads für jeden Tag, an dem die Position gehalten wird.
- Futures-Spreads sind enger als die Spreads der Forex-Häuser. Die Kommissionen sind maßvoller, und für das Halten einer Position werden keine Zinsen berechnet.
- Ausführungskosten jenseits der Brokerkommission sind typischerweise die Differenz zwischen Bid und Ask, also der Vorteil des Market Makers, und die Kosten hoher Volatilität.
- Ist der Market Maker nicht sicher, die Position mit Gewinn weiterzugeben, weil der Markt läuft, steigen die Ausführungskosten typischerweise, um sein Risiko zu decken.
- Der Market Maker versucht, auf jedem Trade den Bid-Ask-Spread zu verdienen. Im Beispiel ist der Spread ein Gewinn von etwa 8 Cent, den er in etwa 90 Prozent der Fälle bekommt. Weitere 5 Prozent sind kleine Verluste von etwa 8 Cent. Die letzten 5 Prozent sind die großen Verluste von etwa 1 Dollar je Trade, wenn der Markt ihn mitreißt.
- Market Maker verdienen gewöhnlich am Spread, der Differenz zwischen Bid- und Ask-Preis.
- Der Spread ist die Differenz zwischen BID und ASK zu einem beliebigen Zeitpunkt und ein Indikator der Liquidität: je niedriger der Spread, desto liquider das Asset.
- Den Spread unter Kontrolle zu halten ist entscheidend, weil er die Rendite stark beeinflussen kann.
- Kurz vor wichtigen Nachrichten kann die Liquidität sinken und der Spread deutlich steigen, sodass der vor der Ausführung beobachtete Preis nicht dem tatsächlichen Handelspreis entspricht; dieser Faktor heißt Slippage.
- Der Spread, die Differenz zwischen dem besten verfügbaren Kauf- und Verkaufspreis, ist einer der Vorteile, die der Broker als Gegenleistung für seine Dienste erhält.
- Spreads können je nach Broker fest oder variabel sein: feste bleiben konstant, variable schwanken mit den Marktbedingungen.
- Variable Spreads sind in Schlüsselphasen hoher Volatilität gefährlich, etwa vor und nach relevanten Nachrichten oder Wirtschaftsdaten; deshalb ist der Nachrichtenstand nötig, um nicht in diese Momente zu geraten.
- Zinssätze haben einen Bid-Ask-Spread. Die Erlöse eines Verkaufs lassen sich nicht zu dem Satz anlegen, zu dem geliehen wird. Der BSM-Formalismus lässt sich darauf erweitern (Bergman 1995), die Gleichungen werden unhandlich.
- Der Handel des Basiswerts verursacht immer Kosten, Brokerage, Clearing oder Bid-Ask-Spreads. Diese Kosten dämpfen den Wunsch, stetig zu hedgen, weil die Risikosenkung gegen die Kosten abgewogen werden muss.
- Sieht man vom Bid-Ask-Spread ab, ist der Aktienkurs eine exakte Zahl und die historische Volatilität ebenfalls. Messunsicherheit gibt es dann nicht. Unsicher ist nur, ob die Zahl die unbeobachtbare wahre Volatilität trifft.
- Bei einer wahren Volatilität von 30 Prozent kann ein Bid-Ask-Spread von 0,1 Prozent auf 15-Minuten-Kursen die Volatilitätsmessung um etwa 2 Prozent verändern, weil der wahre Preis bis zu 0,1 Prozent neben der Beobachtung liegen kann. Das wird mit höherer Abtastfrequenz schärfer.
- Der Schätzer aus der ersten Austrittszeit lässt sich an den Bid-Ask-Spread der Aktie und an diskreten Handel anpassen.
- Wer auf sehr hohen Frequenzen abtastet, muss die Mikrostruktur ernsthaft behandeln. Der Bid-Ask-Bounce ist ein wichtiges Merkmal, das die Preise beeinflusst.
- Der Bid-Ask-Bounce ist ein wichtiges Mikrostrukturmerkmal, das die Preise beeinflusst, aber nicht zur langfristigen Volatilität beitragen sollte.
- Händler, die bei sehr hohen Frequenzen sampeln, müssen die Mikrostruktur ernsthaft behandeln; der Bid-Ask-Bounce ist das genannte Beispiel.
- Diese Mikrostruktureffekte liegen außerhalb des Rahmens von Sinclairs Buch; als Einstieg nennt er Gencay et al. (2001) und Lequex (1999).
- Transaktionskosten des Volatilitätshandels umfassen Courtage, Bid-Ask-Spreads, Steuern, Börsengebühren und Clearingkosten und sind weit größer als die Kosten des Handels von Aktien oder Futures.
- Wer Volatilität über Optionen handelt, muss dynamisch hedgen; das kostet Transaktionskosten und erzeugt erheblichen Overhead bei der Risikoüberwachung.
- Market Maker verdienen den Großteil ihres Geldes mit dem Bid-Ask-Spread der Optionen und setzen ihre Quotierungen bereitwillig etwas zu hoch, also mit einem leichten Long-Volatilitäts-Exposure besonders auf der Unterseite.
- Diese Mikrostruktur drängt die implizite Volatilität nach oben.
- Varianzswaps handeln nur bilateral im OTC-Markt; diese Märkte sind tendenziell weiter als börsennotierte Märkte, und die Händler sind auf wenige Gegenparteien beschränkt.
- Jeder Hedge-Trade kostet Kommissionen und die Geld-Brief-Spanne. Deshalb ist stetiges Nachführen des Deltas unpraktisch, selbst wenn der Gewinn dann nur noch von der Differenz zwischen impliziter und realisierter Volatilität abhinge.
- Bei einer diskreten Geld-Brief-Spanne gibt es keine flache Deltaposition. Das Gamma erzeugt unterschiedliche Deltas, je nachdem ob gegen den Bid oder gegen den Offer bewertet wird. Das Delta ändert sich also, auch wenn der Basiswert sich nicht bewegt. Diesen Bid-Ask-Bounce zu hedgen, kostet und beseitigt kein Risiko.
- Beweise über Eigenschaften der geometrischen Brownschen Bewegung zeigen, dass die vom BSM-Modell verlangte stetige Replikation über jeden Zeitraum, wie klein auch immer, unendliche Transaktionskosten erzeugt.
- Beispiel: short 1.000 Vega am Geld liegender Optionen, Aktie anfangs 100 Dollar, ein Jahr Restlaufzeit, tatsächliche Volatilität 40 Prozent, verkauft zu 50 Prozent implizit. Vor Kosten wird ein Gewinn von 10.000 Dollar erwartet, wenn bis zum Verfall gehalten wird. Die Geld-Brief-Spanne des Basiswerts ist 0,1 Dollar.
- Eine Monte-Carlo-Simulation mit 10.000 Pfaden liefert den durchschnittlichen realisierten Gewinn je Hedge-Frequenz: wöchentlich 9.791 Dollar, täglich 9.220, zweimal täglich 8.830, fünfmal täglich 7.952. In einer perfekten BSM-Welt wären es 10.000 Dollar. Tabelle 6.1.
- Leland passt die Volatilität um die proportionalen Transaktionskosten an. Für eine lange Option ist die angepasste Volatilität σ mal der Wurzel aus 1 minus (λ/σ) mal der Wurzel aus 8 geteilt durch (π Δt), für eine kurze Option steht ein Plus statt des Minus. λ ist die proportionale Transaktionskost, Δt die Zeit zwischen den Rebalances.
- Ist die faire Volatilität 10 Prozent und die Geld-Brief-Spanne 1 Prozent, müsste eine täglich nachgehedgte Option zu mehr als 15,9 Prozent impliziter Volatilität verkauft werden, um diese Kosten zu decken. Der Effekt ist beträchtlich, besonders bei niedrigvolatilen, illiquiden Aktien.
- Wird der Basiswert unruhig, ist nicht offensichtlich, ob die Geld-Brief-Spanne oder die Volatilität anzuheben ist. Beides erschwert das Hedging, in Hodges-Neuberger und Whalley-Wilmott aber gegensätzlich. Höhere Volatilität senkt bei einer am Geld liegenden Option das Gamma und verengt das Hedge-Band. Eine weitere proportionale Geld-Brief-Spanne verbreitert das Band.
- Volatilität ist nicht dasselbe wie Transaktionskosten. Auch ein reibungsfreier Markt hat Volatilität. Die Spanne ist reine Kosten ohne Ertrag, hohe Volatilität enthält Risiko und Ertrag. Bei weiter Spanne sagen die Modelle, mit dem Hedge zu warten, um mehrfache Whipsaw-Verluste zu vermeiden. Bei hoher Volatilität sagen sie, oft zu hedgen.
- Handelt man klein genug, entsprechen die proportionalen Kosten der halben quotierten Geld-Brief-Spanne. Das dürfte für einzelne Händler in Zinsprodukten oder Indizes gelten. Ab einer bestimmten Größe verändert der Market Impact den erzielten Preis deutlich gegenüber dem Quote beim Beginn des Hedges.
- Transaktionskosten lassen sich schätzen als Differenz zwischen eigenem Ausführungskurs und dem vorangegangenen Trade. Das ist eine Frage der Mikrostruktur. Was Mikrostruktur ist, unterscheidet sich: Fidelity sieht Transaktionskosten anders als ein Market Maker in der Rohöl-Pit an der NYMEX.
- Ob die Geld-Brief-Spanne, der dominante Kostenblock, proportional zur Aktienzahl oder zum Aktienwert modelliert werden soll, ist umstritten. Whalley und Wilmott können beide Strukturen, dazu die meist unrealistische einzelne Fixgebühr, die einen Retail-Kunden treffen kann, einen Halbprofi aber nicht.
- Jedes Hedge verursacht Ticketgebühren und den Bid-Ask-Spread. Jede einzelne Belastung ist klein, über die Laufzeit eines Trades summieren sie sich aber so weit, dass eine kostenminimierende Hedging-Strategie der wichtigste Teil des erfolgreichen Volatilitätshandels über Optionen sein kann.
- Der Spread ist die Differenz zwischen BID und ASK und ein Indikator, an dem die Liquidität des Assets beurteilt wird: Je niedriger der Spread, desto liquider ist das Asset.
- Es gibt nicht einen einzigen Marktpreis; wer in den Markt geht, findet einen Kaufpreis und einen Verkaufspreis, und der Ausführungsmechanismus bestimmt den Preis.
- Eine Market-Order wird zum besten verfügbaren Kauf- und Verkaufspreis, Best BID/ASK, ausgeführt, garantiert den Einstieg, aber nicht den konkreten Preis, weil die Notierung ständig wechselt und der Spread angewendet wird.
- Der Spread ist die Differenz zwischen dem höchsten Bid, der letzten grünen Kauforder, und dem niedrigsten Ask, der ersten roten Verkaufsorder.
- Viele klassische Broker verdienen am Bid-Ask-Spread, indem Market Maker die Liquidität stellen; im Krypto-Handel haben die Kunden meist direkten Zugang zum Orderbuch, die Börsen verdienen den Spread gewöhnlich nicht und nehmen stattdessen Handelsgebühren.
- Bei sehr großen Kauforders kann der Spread so groß werden, dass ein Spike viele Limit-Sell-Orders mitnimmt und den eigenen Stop trotzdem verfehlt.
- Das ist selten, kommt aber vor.
- Der Spike, der viele Limit-Sell-Orders traf und den Stop verfehlte, dauerte weniger als eine Minute.

## Funktionsweise

- Der beobachtete Preis ist pt = mt + bt c, wobei mt der Mid-Price und bt die Aggressorseite in {−1, 1} ist.
- Das Roll-Modell nimmt gleich wahrscheinliche Käufe und Verkäufe an, die seriell unabhängig und unabhängig vom Mid-Price-Rauschen sind.
- Daraus folgt σ²[Δpt] = 2c² + σ²u und die serielle Kovarianz σ[Δpt, Δpt−1] = −c².
- Die halbe Spanne ergibt sich als c = √max{0, −σ[Δpt, Δpt−1]}.
- Der Corwin-Schultz-Spread ist St = 2(e^{αt} − 1) / (1 + e^{αt}).
- Das Spread-Feature S lässt sich über ein rollierendes Fenster fortlaufend schätzen und mit einem Kalman-Filter glätten.
- Market Maker setzen die Bid-Ask-Preise nach dem Orderflow, weil sie daraus fundamentale Information ziehen.
- Werden Renditen aus Transaktionspreisen berechnet, verzerrt der Bid-Ask-Spread die serielle Korrelation, weil der Preis mit gleicher Chance am Bid oder am Ask schließt.
- Der dadurch erzeugte Bounce von Bid zu Ask und wieder zum Bid führt zu negativen seriellen Korrelationen der Renditen.
- Roll (1984) gibt ein einfaches Maß für diesen Zusammenhang von Bid-Ask-Spread und serieller Kovarianz der Renditen; die serielle Kovarianz ist die Kovarianz der Renditeänderungen aufeinanderfolgender Perioden.
- Mit Daten von Ende 2000 für Nasdaq-Aktien lautet die Regression: Spread gleich 0,145 minus 0,0022 mal ln des Jahresumsatzes minus 0,015 mal der Dummy für positiven Gewinn minus 0,016 mal Kasse zu Firmenwert minus 0,11 mal monatliches Handelsvolumen in Dollar zu Firmenwert. Einsetzen der Werte der Privatfirma, mit Handelsvolumen null, schätzt ihren Spread.

## Voraussetzungen


## Anwendung im Trading

- Roll bleibt nützlich bei selten gehandelten Titeln und dort, wo veröffentlichte Quotes nicht die Niveaus zeigen, zu denen Market Maker Liquidität stellen wollen, etwa bei Corporate-, Municipal- und Agency-Bonds.
- Der Hoch-Tief-Schätzer hilft besonders im Corporate-Bond-Markt, wo kein zentrales Orderbuch besteht und über Bids Wanted in Competition gehandelt wird.
- Für eine Intraday-Spread-Strategie werden historische Bid- und Ask-Preise beider Kontrakte gebraucht oder die Intraday-Daten des Spreads selbst, wenn er an der Börse nativ ist.
- Bei Intermarket-Spreads mit unterschiedlichen Schlusszeiten sind Intraday-Bid-Ask-Daten das naheliegende Mittel, damit die Gleichzeitigkeit der Preise gesichert ist.
- Ein großer Optionshändler schneidet den Bid-Ask-Spread, indem er ein niedriges Bid oder ein hohes Ask stellt und dann jeweils einen Cent nachgibt, bis jemand zubeißt.
- Bei einem Ask von 1,30 Dollar und einem Bid von 1,18 Dollar verkaufte er nicht zum Bid. Er bot eine große Zahl Kontrakte zu 1,29 Dollar an, einen Cent unter dem Ask, ohne Reaktion, senkte wenige Minuten später auf 1,28 Dollar, und ein Käufer nahm die Kontrakte. Danach sprang der Spread auf 1,18 zu 1,30 Dollar zurück.
- Große Händler beobachten vom Rand, zeigen ihre Hand nicht und sind bereit, innerhalb des Spreads zu handeln.
- Bei CFDs sind große Bid-Ask-Spreads, Kommissionen und Overnight-Finanzierung einzuplanen. Die Spreads kontrollieren die CFD-Emittenten, die auch die Kontraktpreise kontrollieren. Diese Preise können von den Kursen der Basiswerte abweichen.

## Regeln und Kriterien

- Corwin und Schultz empfehlen, negative Alphas auf 0 zu setzen, weil ein negatives Alpha einen negativen Spread ergäbe.
- Ticking setzt einen ursprünglichen Spread von mehr als zwei Ticks voraus.
- Ticking ist nur profitabel, wenn die Round-Trip-Kommission pro Aktie kleiner ist als der Bid-Ask-Spread minus zwei Ticks.
- Nach dem Kauf zum Best Bid plus einem Tick wird zum Best Ask minus einem Tick verkauft; der angestrebte Gewinn beträgt mindestens einen Tick.
- Bleibt dieser Verkauf ungefüllt, beträgt der Verlust die Kommission plus einen Tick, bei Verkauf zum ursprünglichen Best Bid.
- Am Best Ask kann nach einem Uptick verkauft werden, wenn der Spread größer ist als die Round-Trip-Kommission pro Aktie.
- Viele Börsen verlangen, dass bei einem als ein Trade ausgeführten Spread die Preise der Einzelkontrakte gemeldet werden. Für die Parteien zählt, dass diese Preise den vereinbarten Spreadpreis ergeben, im Beispiel 14. Die Börse will Preise, die den aktuellen Markt widerspiegeln. Meldungen wie 200, 86 und 100, die sich ebenfalls zu 14 addieren, können wie unethische oder illegale Marktaktivität wirken.

## Risiken und Grenzen

- Die Random-Walk-Annahmen des Roll-Modells stehen gegen die empirischen Eigenschaften Drift, Heteroskedastie, serielle Abhängigkeit und nicht normale Renditen.
- Mit einem geeigneten Sampling, wie in Kapitel 2, können diese Annahmen weniger unrealistisch sein.
- Ein weiterer Spread hätte im Beispiel des Flash Crash den Orderflow-Imbalance beenden können, weil Verkäufer zu diesen Abschlägen nicht mehr verkauft hätten.
- Bei Verliereraktien, die in einer früheren Periode sehr schlecht gelaufen sind, wird der Bid-Ask-Spread als beim Kauf gezahlte Transaktionskosten ein viel höherer Anteil des gezahlten Gesamtpreises.
- Bei sehr kurzen Renditeintervallen kann diese Verzerrung dominieren und fälschlich den Eindruck erzeugen, aufeinanderfolgende Preisänderungen seien negativ korreliert.
- Ein vollständiger Strategietest muss neben Ausführungsgebühren und Preiseinfluss auch die Bid-Ask-Spreads berücksichtigen, bevor er urteilt.
- Welche Transaktionskosten der Test ansetzen soll, ist unklar, weil Anleger unterschiedliche Kosten haben; wer sie weglässt, überlässt dem Einzelnen die Entscheidung, ob die Überschussrenditen seine Kosten tragen.
- Manche Forex-Broker werben mit sehr niedrigen oder sogar null Spreads und verlangen dafür deutlich höhere Gebühren; andere werben mit null Gebühren und bieten extrem hohe Spreads.

## Beispiele

- Bei IBM vom 1. November 1990 bis 31. Januar 1991, Tick-Größe 1/8 Dollar = 0,125 Dollar, liegen die Häufigkeiten der Intraday-Preisänderung bei 0,66, 1,33, 14,53, 67,06, 14,53, 1,27 und 0,63 Prozent für ≤ −3, −2, −1, 0, 1, 2 und ≥ 3 Ticks.
- Rund zwei Drittel der Intraday-Transaktionen hatten keine Preisänderung, etwa 29 Prozent änderten sich um einen Tick, 2,6 Prozent um zwei Ticks und etwa 1,3 Prozent um drei oder mehr Ticks; positive und negative Änderungen sind näherungsweise symmetrisch.
- Für Chez Pierre nennt der Text die Kasse mit 1 Prozent der Umsätze und setzt in der Rechnung 0,03 für Kasse zu Firmenwert ein, dazu Umsatz 1,2 Millionen, positiven Gewinn und Volumen null. Der Spread ist 0,145 minus 0,0022 mal ln(1,2) minus 0,015 minus 0,016 mal 0,03 gleich 0,1294, also 12,94 Prozent Illiquiditätsabschlag.
- Abbildung 13-17 zeigt Schluss-Spannen und Volumen der S&P-500-Indexoptionen an der CBOE am 1. März 2010 bei einem Indexstand von 1115,71, nur als Teilliste. Im Allgemeinen sind die Volumen niedriger und die Spannen weiter bei späteren Fälligkeiten oder tief im Geld liegenden Optionen als bei der vorderen Fälligkeit oder bei Optionen am Geld und aus dem Geld. Die März-1150-Calls notierten 2,80 bis 3,00 bei Volumen 12350, die März-1200-Calls 0,20 bis 0,30 bei Volumen 22595, die März-600-Calls 513,40 bis 515,70 bei Volumen 0, die März-1100-Calls 24,00 bis 25,50 bei Volumen 21 und die Dezember-1100-Calls 50,60 bis 52,90 bei Volumen 3881.
- Bei Weetabix waren die Spannen zwischen Bid und Offer enorm, und obendrauf waren die Transaktionskosten hoch.
- Zwei Broker teilten den Handel in Weetabix-Anteilen unter sich, sodass sich kein besserer Preis einholen ließ.
- Die stimmberechtigten Weetabix-Anteile wurden selten oder nie gehandelt. Die stimmrechtslosen Zertifikate liefen über OFEX, keine der Hauptbörsen, und wurden nur nach Vereinbarung gehandelt.
- Auf die Erwartungswertformel angewandt ergeben diese Daten etwa 1,8 Cent je riskiertem Dollar, nach Transaktionskosten etwa 1,2 Cent.
- Der Market Maker muss seinen Vorteil bekommen, der Broker seine Kosten. Der eigene Gewinn ist das, was danach übrig bleibt, wenn überhaupt etwas übrig bleibt.
- Hat EUR/USD einen Kaufpreis von 1,3105 und einen Verkaufspreis von 1,3100, kostet der Markteintritt 5 Pips, die der Broker als Zahlung für die Vermittlung behält.
- Beim Öffnen steht die Position deshalb schon im Verlust; der Preis muss sich um diese 5 Pips in die eigene Richtung bewegen, bis der Breakeven erreicht ist, also eine neutrale Position ohne Gewinn und ohne Verlust.

## Unterschiedliche Quellenpositionen

- Der Einzeiler, der Bid-Ask-Spread von einem Viertel auf zwei Cent habe den Statistical-Arbitrage-Vorteil beseitigt, wird zurückgewiesen: der Vorteil wurde nicht beseitigt, die Hochfrequenz-Gelegenheit aber rasch aus dem öffentlichen Bereich entfernt und von wenigen Bevorzugten monopolisiert.

## Eigene Erkenntnisse


## Quellen und Fundstellen

- Advances in Financial Machine Learning.pdf, S. 305–324 → [[Trading/Pilot/blocks/advances-in-financial-machine-learning-pdf/advances-in-financial-machine-learning-pdf-block-017-p305-p324|S. 305–324]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 19–38 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-002-p019-p038|S. 19–38]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 38–56 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-003-p038-p056|S. 38–56]]
- Algorithmic Trading_ Winning Strategies and Their Rationale.pdf, S. 173–186 → [[Trading/Pilot/blocks/algorithmic-trading/algorithmic-trading-block-013-p173-p186|S. 173–186]]
- Evidence-based Technical Analysis_ Applying the Scientific Method and Statistical Inference to Trading Signals.pdf, S. 20–39 → [[Trading/Pilot/blocks/evidence-based-technical-analysis/evidence-based-technical-analysis-block-002-p020-p039|S. 20–39]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 33–51 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-003-p033-p051|S. 33–51]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 99–118 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-008-p099-p118|S. 99–118]]
- Algorithmic Trading (Winning Strategies and Their Rationale) -- Chan, Ernest P_ -- 2013 may 22 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781118676998 -- e374e4354dcd660c7bc666e0297a580b -- Anna’s Archive.pdf, S. 166–179 → [[Trading/Pilot/blocks/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p/algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p-block-013-p166-p179|S. 166–179]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-010-p172-p191|S. 172–191]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 267–286 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-015-p267-p286|S. 267–286]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 286–305 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-016-p286-p305|S. 286–305]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 305–324 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-017-p305-p324|S. 305–324]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 457–476 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-025-p457-p476|S. 457–476]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 476–495 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-026-p476-p495|S. 476–495]]
- Dual momentum investing _ an innovative strategy for higher -- Gary Antonacci -- 1st, FR, 2014 -- Mc Graw Hill Education -- isbn13 9780071849449 -- 07bd1b85af6f099eed2d06d3ca3689b2 -- Anna’s Arch.pdf, S. 1–20 → [[Trading/Pilot/blocks/dual-momentum-investing/dual-momentum-investing-block-001-p001-p020|S. 1–20]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 96–115 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-006-p096-p115|S. 96–115]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 115–134 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-007-p115-p134|S. 115–134]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 134–153 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-008-p134-p153|S. 134–153]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 704–723 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-038-p704-p723|S. 704–723]]
- Margin of safety _ risk-averse value investing strategies -- Seth A_ Klarman -- 1st, First Edition, PS, 1991 -- HarperCollins -- isbn13 9780887305108 -- f0d928a3e232d80c61139c66c2f66c6a -- Anna’s.pdf, S. 229–248 → [[Trading/Pilot/blocks/margin-of-safety/margin-of-safety-block-013-p229-p248|S. 229–248]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 39–58 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-003-p039-p058|S. 39–58]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 77–96 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-005-p077-p096|S. 77–96]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 172–191 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-010-p172-p191|S. 172–191]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 210–229 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-012-p210-p229|S. 210–229]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 248–267 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-014-p248-p267|S. 248–267]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 267–286 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-015-p267-p286|S. 267–286]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 286–305 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-016-p286-p305|S. 286–305]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 305–324 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-017-p305-p324|S. 305–324]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 324–343 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-018-p324-p343|S. 324–343]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 438–457 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-024-p438-p457|S. 438–457]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 533–552 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-029-p533-p552|S. 533–552]]
- Option Volatility and Pricing_ Advanced Trading Strategies -- Sheldon Natenberg -- 2nd ed, 2014 -- McGraw Hill Professional -- isbn13 9780071818773 -- 6a48d008bd9beef283debf7bad0b2e4a -- Anna’s Archive.pdf, S. 552–571 → [[Trading/Pilot/blocks/option-volatility-and-pricing/option-volatility-and-pricing-block-030-p552-p571|S. 552–571]]
- Practical Portfolio Performance Measurement and Attribution -- Bacon, Carl R_ -- 10_1002_9781119206309, 2012 jan 02 -- John Wiley & Sons, Inc_ -- doi 10_1002_9781119206309 -- bc9440f8ca87cf4e34d9c3fda66edb46 -- Anna.pdf, S. 210–229 → [[Trading/Pilot/blocks/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r/practical-portfolio-performance-measurement-and-attribution-bacon-carl-r-block-012-p210-p229|S. 210–229]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 39–58 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-003-p039-p058|S. 39–58]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 77–96 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-005-p077-p096|S. 77–96]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 31–50 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-003-p031-p050|S. 31–50]]
- Quantitative Trading_ How to Build Your Own Algorithmic -- Ernest P_ Chan -- Wiley Trading, 1, 2008 -- John Wiley & Sons, Ltd_ -- isbn13 9780470284889 -- e4d660df1c1a75e8676a28ff4f852fa7 -- Anna’s Archive.pdf, S. 101–116 → [[Trading/Pilot/blocks/quantitative-trading/quantitative-trading-block-008-p101-p116|S. 101–116]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 115–134 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-007-p115-p134|S. 115–134]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 761–780 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-041-p761-p780|S. 761–780]]
- Statistical Arbitrage_ Algorithmic Trading Insights and -- Karen M_ Sowers; Andrew Pole -- Wiley Finance, 1, 2007 -- Wiley & Sons, Incorporated, John -- isbn13 9780470138441 -- 6b0138550172e24db7f13c932e054fb9 -- An.pdf, S. 172–191 → [[Trading/Pilot/blocks/statistical-arbitrage/statistical-arbitrage-block-010-p172-p191|S. 172–191]]
- The New Trading For a Living.pdf, S. 1–20 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-001-p001-p020|S. 1–20]]
- The New Trading For a Living.pdf, S. 39–58 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-003-p039-p058|S. 39–58]]
- The New Trading For a Living.pdf, S. 267–286 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-015-p267-p286|S. 267–286]]
- The New Trading For a Living.pdf, S. 286–305 → [[Trading/Pilot/blocks/the-new-trading-for-a-living-pdf/the-new-trading-for-a-living-pdf-block-016-p286-p305|S. 286–305]]
- Trade Your Way to Financial Freedom -- Van K Tharp -- c8eb492bdcb0cbf6cc9b2bc4d6e00976 -- Anna’s Archive.pdf, S. 146–158 → [[Trading/Pilot/blocks/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf/trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf-block-012-p146-p158|S. 146–158]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 96–115 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-006-p096-p115|S. 96–115]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 153–172 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-009-p153-p172|S. 153–172]]
- Trading and Investing for Beginners_ Stock Trading Basics, High level Technical Analysis, Risk Management and Trading Psychology.pdf, S. 172–191 → [[Trading/Pilot/blocks/trading-and-investing-for-beginners/trading-and-investing-for-beginners-block-010-p172-p191|S. 172–191]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 20–31 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-002-p020-p031|S. 20–31]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 32–51 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-003-p032-p051|S. 32–51]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 51–52 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-004-p051-p052|S. 51–52]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 66–82 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-006-p066-p082|S. 66–82]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 108–127 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-009-p108-p127|S. 108–127]]
- Volatility Trading_ Sinclair_Volatility Trading -- Euan Sinclair(auth_) -- Wiley Trading, 1, 2013 -- John Wiley & Sons, Incorporated -- isbn13 9781118347133 -- 2634a86bfed8248fa7ba3fb72595bbbc -- Anna’s Archive.pdf, S. 199–218 → [[Trading/Pilot/blocks/volatility-trading/volatility-trading-block-016-p199-p218|S. 199–218]]
- Wyckoff 2.0_ Structures, Volume Profile and Order Flow (Trading and Investing Course_ Advanced Te...{Rubén Villahermosa}{94095402} libgen.li.pdf, S. 134–153 → [[Trading/Pilot/blocks/wyckoff-2-0/wyckoff-2-0-block-008-p134-p153|S. 134–153]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 134–153 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-008-p134-p153|S. 134–153]]
- Zero to Hero in Cryptocurrency Trading.pdf, S. 248–267 → [[Trading/Pilot/blocks/zero-to-hero-in-cryptocurrency-trading-pdf/zero-to-hero-in-cryptocurrency-trading-pdf-block-014-p248-p267|S. 248–267]]

## Verwandte Themen
